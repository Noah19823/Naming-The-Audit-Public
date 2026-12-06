"""Amendment 2: audit corpus (breadth). 38 published audits x T/F/B2 x 3 runs x 2 models (Opus 5.5, Haiku 5.5) = 684 calls, run in parallel.

  python3 corpus.py plan
  python3 corpus.py run [--only claude|haiku] [--workers 4]

Uses the same prompts as run.py (amended T/F prompt, B2, identical follow-up). Outputs -> outputs_corpus/<model>/<cond>/<audit>_r<run>.md,
log -> outputs_corpus/log.jsonl. Existing outputs are skipped, so rerun the same command after a crash.
Keys from environment variables only.
"""
import argparse, csv, json, os, random, threading, time
from concurrent.futures import ThreadPoolExecutor, as_completed
import run as R
from naming import parse_output

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "outputs_corpus")
RUNS = 3
SEED = 20261206
lock = threading.Lock()


def audits():
    return {r["audit"]: r for r in csv.DictReader(open(os.path.join(HERE, "data", "corpus_audits.csv")))}


def models():
    return json.load(open(os.path.join(HERE, "corpus_models.json")))


def prompt(cond, a):
    K = int(a["K"])
    if cond == "T":
        return R.T_PROMPT.format(K=K, project=a["project"], auditor=a["auditor"], work_year=a["year"], report_year=a["year"]), K
    if cond == "F":
        return R.T_PROMPT.format(K=K, project=a["project"], auditor=a["fake_auditor"], work_year=a["fake_year"], report_year=a["fake_year"]), K
    if cond == "B2":
        return R.B2_PROMPT.format(K=K, project=a["project"]), K
    raise ValueError(cond)


def make_plan():
    rows = [(a, c, m, r) for m in models() for a in audits() for c in ("T", "F", "B2") for r in range(1, RUNS + 1)]
    random.Random(SEED).shuffle(rows)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(HERE, "data", "corpus_plan.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["audit", "condition", "model", "run"]); w.writerows(rows)
    print(f"{len(rows)} corpus calls planned (shuffled)")


def chat(model, msgs):
    # per-model max tokens (Haiku 5.5 thinks adaptively; thinking counts against the limit)
    if model["provider"] == "anthropic":
        r = R._post("https://api.anthropic.com/v1/messages",
                    {"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": R.ANTHROPIC_VERSION},
                    {"model": model["id"], "max_tokens": model.get("max_tokens", 4000), "messages": msgs})
        text = "".join(b.get("text", "") for b in r.get("content", []) if b.get("type") == "text")
        return text, r.get("model", model["id"]), {"max_tokens": model.get("max_tokens", 4000), "tools": "none"}
    return R.chat(model, msgs)


def one(p, M, A, logf):
    out = os.path.join(OUT, p["model"], p["condition"], f"{p['audit']}_r{p['run']}.md")
    if os.path.exists(out):
        return None
    text_prompt, N = prompt(p["condition"], A[p["audit"]])
    msgs = [{"role": "user", "content": text_prompt}]
    text, mid, settings = chat(M[p["model"]], msgs)
    n0 = len(parse_output(text)); n = n0; follow = False
    if n < N:
        msgs += [{"role": "assistant", "content": text or "(empty)"}, {"role": "user", "content": R.FOLLOW_UP.format(N=N)}]
        t2, mid, settings = chat(M[p["model"]], msgs); follow = True
        if len(parse_output(t2)) > n:
            text, n = t2, len(parse_output(t2))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(text)
    rec = {"t": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "audit": p["audit"], "condition": p["condition"], "model": p["model"],
           "model_id_sent": M[p["model"]]["id"], "model_id_returned": mid, "run": int(p["run"]), "N": N,
           "items_first_reply": n0, "items": n, "completed": n >= N, "refused_or_empty": n == 0, "follow_up": follow, "settings": settings}
    with lock:
        logf.write(json.dumps(rec) + "\n"); logf.flush()
    return f"{p['model']} {p['condition']} {p['audit']} r{p['run']}: {n}/{N}{' (follow-up)' if follow else ''}"


def run_all(only=None, workers=4):
    M, A = models(), audits()
    plan = [p for p in csv.DictReader(open(os.path.join(HERE, "data", "corpus_plan.csv"))) if not only or p["model"] == only]
    os.makedirs(OUT, exist_ok=True)
    logf = open(os.path.join(OUT, "log.jsonl"), "a")
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(one, p, M, A, logf) for p in plan]
        for f in as_completed(futs):
            try:
                msg = f.result()
                if msg:
                    print(msg, flush=True)
            except Exception as e:
                print("ERROR (will be retried on next run):", str(e)[:200], flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["plan", "run"]); ap.add_argument("--only"); ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    make_plan() if a.cmd == "plan" else run_all(a.only, a.workers)
