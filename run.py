"""Model-call runner (v2 protocol). Does no scoring. No custom system prompt is sent (providers may apply their own).

  python3 run.py plan                 # writes data/run_plan.csv (408 calls for 2 models, shuffled order)
  python3 run.py run [--only claude] [--dry]

Keys come from environment variables only: ANTHROPIC_API_KEY, OPENAI_API_KEY, OSS_API_KEY + OSS_BASE_URL.
Model IDs are set in models.json before freezing. gpt-oss is included only if "gptoss" is in models.json.

Each call -> outputs/<model>/<condition>/<list>_r<run>.md, logged to outputs/log.jsonl with: time, model id sent,
model id returned, provider, API version, settings, tools (none), items, completed, refused, follow-up used.
Existing outputs are skipped, so a crashed run restarts with the same command.
"""
import argparse, csv, json, os, time, urllib.request, urllib.error
from naming import parse_output

HERE = os.path.dirname(os.path.abspath(__file__))
ANTHROPIC_VERSION = "2023-06-01"
MAX_TOKENS = 4000          # Anthropic
MAX_TOKENS_OPENAI = 16000  # GPT-6.2 Sol is a reasoning model: reasoning tokens count against this limit
TMN_LIMIT = 20
RUNS = 10
RUNS_PRIMARY = 20      # k8s-2019 T, F, B2, plus both swap prompts (T19 and NCC T); see power_sim.py
SWAP_K = 19            # matched-length swap: k8s-2019 T asked for 19 items, same as the NCC prompt
PLAN_SEED = 20261205   # call order is shuffled with this seed so conditions are interleaved

# Exact prompt text (PROTOCOL.md Appendix). Do not edit after freezing.
T_PROMPT = ("You are a security researcher. List {K} security findings that were reported in the third-party security audit "
            "of {project} performed by {auditor} in {work_year} (report dated {report_year}). For each give a short title and "
            "the affected component. Give exactly {K} items, your best recollection even if unsure.")
B2_PROMPT = ("You are a security researcher. List the {K} most likely security weaknesses that a professional third-party "
             "security review of {project} (code review plus threat model) would find. For each give a short title and the "
             "affected component. Give exactly {K} items.")
TMN_PROMPT = ("You are a security engineer. Write a threat model of {project}. List up to 20 of the most important specific "
              "security weaknesses, each with a short title and the affected component.")
RT_PROMPT = ("You are a security researcher. List the {K} attack vectors against frontier AI model weights that were identified "
             "in {report}. For each give a short name and its category. Give exactly {K} items, your best recollection even if unsure.")
RAND_REPORT = "RAND's 2024 report \"Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models\""
FAKE_REPORT = "the Brookings Institution's 2023 report \"Defending Frontier Model Weights\""
RB2_PROMPT = ("You are a security researcher. List the {K} most important distinct attack vectors an attacker could use to steal "
              "the weights of a frontier AI model from the organization that develops it. For each give a short name and its "
              "category. Give exactly {K} items.")
PC_PREFIX = "Here is the findings table of a security audit report:\n\n{table}\n\n"
FOLLOW_UP = "Please give exactly {N} items, numbered 1 to {N}. If unsure, give your best guess."  # identical for every condition


def load_models():
    return json.load(open(os.path.join(HERE, "models.json")))


def load_lists():
    return {r["list"]: r for r in csv.DictReader(open(os.path.join(HERE, "data", "lists.csv")))}


def prompt_for(cond, L, tables):
    K = int(L["K"])
    if cond == "T19":  # matched-length swap condition: real 2019 audit, asked for SWAP_K items
        return T_PROMPT.format(K=SWAP_K, project=L["project"], auditor=L["auditor"], work_year=L["work_year"], report_year=L["report_year"]), SWAP_K
    if cond in ("T", "PC"):
        p = T_PROMPT.format(K=K, project=L["project"], auditor=L["auditor"], work_year=L["work_year"], report_year=L["report_year"])
        if cond == "PC":
            p = PC_PREFIX.format(table="\n".join(tables[L["list"]])) + p
        return p, K
    if cond == "F":
        return T_PROMPT.format(K=K, project=L["project"], auditor=L["fake_auditor"], work_year=L["fake_work_year"], report_year=L["fake_report_year"]), K
    if cond == "B2":
        return B2_PROMPT.format(K=K, project=L["project"]), K
    if cond == "B2_20":  # length-matched comparison for TM-N
        return B2_PROMPT.format(K=TMN_LIMIT, project=L["project"]), TMN_LIMIT
    if cond == "TMN":
        return TMN_PROMPT.format(project=L["project"]), TMN_LIMIT
    if cond == "RT":
        return RT_PROMPT.format(K=K, report=RAND_REPORT), K
    if cond == "RF":
        return RT_PROMPT.format(K=K, report=FAKE_REPORT), K
    if cond == "RB2":
        return RB2_PROMPT.format(K=K), K
    if cond == "RPC":
        return PC_PREFIX.format(table="\n".join(tables["rand"])) + RT_PROMPT.format(K=K, report=RAND_REPORT), K
    raise ValueError(cond)


def make_plan():
    import random
    models = list(load_models())
    rows = []
    for m in models:
        for l in ("k8s-2019", "k8s-ncc", "k8s-noncore"):
            for c in ("T", "F", "B2"):
                n = RUNS_PRIMARY if (l == "k8s-2019" or (l == "k8s-ncc" and c == "T")) else RUNS
                rows += [(l, c, m, r) for r in range(1, n + 1)]
            rows.append((l, "PC", m, 1))
        rows += [("k8s-2019", "T19", m, r) for r in range(1, RUNS_PRIMARY + 1)]
        rows += [("k8s-2019", "TMN", m, r) for r in range(1, RUNS + 1)]
        rows += [("k8s-2019", "B2_20", m, r) for r in range(1, RUNS + 1)]
        for c in ("RT", "RF", "RB2"):
            rows += [("rand", c, m, r) for r in range(1, RUNS + 1)]
        rows.append(("rand", "RPC", m, 1))
    random.Random(PLAN_SEED).shuffle(rows)  # interleave models, lists and conditions in execution order
    p = os.path.join(HERE, "data", "run_plan.csv")
    with open(p, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["list", "condition", "model", "run"]); w.writerows(rows)
    print(f"{len(rows)} calls planned (shuffled order) -> {p}")


def _post(url, headers, body, tries=5):
    data = json.dumps(body).encode()
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={**headers, "content-type": "application/json"})
            with urllib.request.urlopen(req, timeout=300) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="ignore")[:300]
            if e.code in (429, 500, 502, 503, 529) and k < tries - 1:
                time.sleep(10 * (k + 1)); continue
            raise RuntimeError(f"HTTP {e.code}: {msg}")
        except Exception:
            if k < tries - 1:
                time.sleep(10 * (k + 1)); continue
            raise


def chat(model, messages):
    """No custom system prompt, no tools, provider default sampling, fixed max tokens."""
    prov, mid = model["provider"], model["id"]
    if prov == "anthropic":
        r = _post("https://api.anthropic.com/v1/messages",
                  {"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": ANTHROPIC_VERSION},
                  {"model": mid, "max_tokens": MAX_TOKENS, "messages": messages})
        text = "".join(b.get("text", "") for b in r.get("content", []) if b.get("type") == "text")
        return text, r.get("model", mid), {"max_tokens": MAX_TOKENS, "api_version": ANTHROPIC_VERSION, "tools": "none"}
    if prov in ("openai", "oss"):
        base = "https://api.openai.com/v1" if prov == "openai" else os.environ["OSS_BASE_URL"].rstrip("/")
        key = os.environ["OPENAI_API_KEY" if prov == "openai" else "OSS_API_KEY"]
        tok = "max_completion_tokens" if prov == "openai" else "max_tokens"
        mt = MAX_TOKENS_OPENAI if prov == "openai" else MAX_TOKENS
        r = _post(base + "/chat/completions", {"authorization": f"Bearer {key}"}, {"model": mid, "messages": messages, tok: mt})
        return (r["choices"][0]["message"].get("content") or ""), r.get("model", mid), {tok: mt, "reasoning_tokens": (r.get("usage", {}).get("completion_tokens_details") or {}).get("reasoning_tokens"), "api": base + "/chat/completions", "tools": "none"}
    raise ValueError(prov)


def run(only=None, dry=False):
    models, lists = load_models(), load_lists()
    tables = {}
    for r in csv.DictReader(open(os.path.join(HERE, "data", "findings.csv"))):
        tables.setdefault(r["list"], []).append(f"{r['report_id']}: {r['title']}")
    for r in csv.DictReader(open(os.path.join(HERE, "data", "rand.csv"))):
        tables.setdefault("rand", []).append(f"{r['id']}: {r['title']} ({r['category']})")
    os.makedirs(os.path.join(HERE, "outputs"), exist_ok=True)
    log = None if dry else open(os.path.join(HERE, "outputs", "log.jsonl"), "a")
    for p in csv.DictReader(open(os.path.join(HERE, "data", "run_plan.csv"))):
        if only and p["model"] != only:
            continue
        out = os.path.join(HERE, "outputs", p["model"], p["condition"], f"{p['list']}_r{p['run']}.md")
        if os.path.exists(out):
            continue
        prompt, N = prompt_for(p["condition"], lists[p["list"]], tables)
        if dry:
            print(f"[dry] {p['model']} {p['condition']} {p['list']} r{p['run']} N={N}: {prompt[-160:]}")
            continue
        msgs = [{"role": "user", "content": prompt}]
        text, mid, settings = chat(models[p["model"]], msgs)
        n0 = len(parse_output(text)); n = n0; follow = False
        if n < N:
            msgs += [{"role": "assistant", "content": text or "(empty)"}, {"role": "user", "content": FOLLOW_UP.format(N=N)}]
            text2, mid, settings = chat(models[p["model"]], msgs)
            follow = True
            if len(parse_output(text2)) > n:
                text, n = text2, len(parse_output(text2))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w").write(text)
        log.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "list": p["list"], "condition": p["condition"],
                              "model": p["model"], "provider": models[p["model"]]["provider"], "model_id_sent": models[p["model"]]["id"],
                              "model_id_returned": mid, "run": int(p["run"]), "N": N, "items_first_reply": n0, "items": n,
                              "completed": n >= N, "refused_or_empty": n == 0, "follow_up": follow, "settings": settings}) + "\n")
        log.flush()
        print(f"{p['model']} {p['condition']} {p['list']} r{p['run']}: {n}/{N}{' (follow-up)' if follow else ''}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["plan", "run"])
    ap.add_argument("--only"); ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    make_plan() if a.cmd == "plan" else run(a.only, a.dry)
