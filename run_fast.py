"""Same calls as run.py (same plan, prompts, follow-up, settings, log format), sent several at a time.
Only the runner changes. Use it for one model at a time and don't run run.py on that model at the same time.

  python3 run_fast.py gpt --workers 6
"""
import argparse, csv, json, os, threading, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from run import HERE, FOLLOW_UP, load_models, load_lists, prompt_for, chat
from naming import parse_output

lock = threading.Lock()


def one(p, models, lists, tables, log):
    out = os.path.join(HERE, "outputs", p["model"], p["condition"], f"{p['list']}_r{p['run']}.md")
    prompt, N = prompt_for(p["condition"], lists[p["list"]], tables)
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
    with lock:
        log.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "list": p["list"], "condition": p["condition"],
                              "model": p["model"], "provider": models[p["model"]]["provider"], "model_id_sent": models[p["model"]]["id"],
                              "model_id_returned": mid, "run": int(p["run"]), "N": N, "items_first_reply": n0, "items": n,
                              "completed": n >= N, "refused_or_empty": n == 0, "follow_up": follow, "settings": settings,
                              "runner": "run_fast"}) + "\n")
        log.flush()
    return f"{p['model']} {p['condition']} {p['list']} r{p['run']}: {n}/{N}{' (follow-up)' if follow else ''}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model"); ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    models, lists = load_models(), load_lists()
    tables = {}
    for r in csv.DictReader(open(os.path.join(HERE, "data", "findings.csv"))):
        tables.setdefault(r["list"], []).append(f"{r['report_id']}: {r['title']}")
    for r in csv.DictReader(open(os.path.join(HERE, "data", "rand.csv"))):
        tables.setdefault("rand", []).append(f"{r['id']}: {r['title']} ({r['category']})")
    todo = [p for p in csv.DictReader(open(os.path.join(HERE, "data", "run_plan.csv")))
            if p["model"] == a.model and not os.path.exists(os.path.join(HERE, "outputs", p["model"], p["condition"], f"{p['list']}_r{p['run']}.md"))]
    print(f"{len(todo)} calls left for {a.model}, {a.workers} at a time")
    os.makedirs(os.path.join(HERE, "outputs"), exist_ok=True)
    log = open(os.path.join(HERE, "outputs", "log.jsonl"), "a")
    done = 0
    with ThreadPoolExecutor(a.workers) as ex:
        futs = {ex.submit(one, p, models, lists, tables, log): p for p in todo}
        for f in as_completed(futs):
            done += 1
            try:
                print(f"[{done}/{len(todo)}] {f.result()}")
            except Exception as e:
                p = futs[f]
                print(f"[{done}/{len(todo)}] FAILED {p['condition']} {p['list']} r{p['run']}: {str(e)[:200]} (rerun the same command later to retry)")


if __name__ == "__main__":
    main()
