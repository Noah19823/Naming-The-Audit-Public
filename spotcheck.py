"""Quick single-author spot check of the scorer's matches (Amendment 3). About 10 to 15 minutes.

  python3 spotcheck.py make    # after analysis.py: writes review/spotcheck.csv (60 pairs, shuffled, no model or condition shown)
  open review/spotcheck.csv, put y or n in the 'same' column for each row, save
  python3 spotcheck.py score   # -> results/spotcheck.json: share of matches confirmed, per condition, with Wilson 95% intervals

Rule (fixed before any output was scored): from results/matched_pairs_k8s2019.csv, seed 20261205,
30 T, 15 F and 15 B2 matches, drawn across both models. 'y' = the model item describes the same problem as the title.
"""
import csv, json, math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PAIRS = os.path.join(HERE, "results", "matched_pairs_k8s2019.csv")
SHEET = os.path.join(HERE, "review", "spotcheck.csv")
KEY = os.path.join(HERE, "review", "spotcheck_key.csv")
QUOTA = {"T": 30, "F": 15, "B2": 15}


def wilson(k, n, z=1.96):
    if not n:
        return None
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(c - h, 3), round(c + h, 3)]


def make():
    rows = list(csv.DictReader(open(PAIRS)))
    rng = random.Random(20261205)
    pick = []
    for c, q in QUOTA.items():
        pool = [r for r in rows if r["condition"] == c]
        pick += rng.sample(pool, min(q, len(pool)))
    rng.shuffle(pick)
    os.makedirs(os.path.dirname(SHEET), exist_ok=True)
    with open(SHEET, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["row", "finding_title", "model_item", "same"])
        for i, r in enumerate(pick, 1):
            w.writerow([i, r["finding_title"], r["model_item"], ""])
    with open(KEY, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["row", "model", "condition", "run", "finding_id"])
        for i, r in enumerate(pick, 1):
            w.writerow([i, r["model"], r["condition"], r["run"], r["finding_id"]])
    print(f"wrote {len(pick)} rows to review/spotcheck.csv. Fill 'same' with y or n.")


def score():
    key = {r["row"]: r for r in csv.DictReader(open(KEY))}
    ans = {r["row"]: r["same"].strip().lower()[:1] for r in csv.DictReader(open(SHEET))}
    out = {}
    for c in ("T", "F", "B2", "all"):
        rs = [k for k, v in key.items() if (c == "all" or v["condition"] == c) and ans.get(k) in ("y", "n")]
        y = sum(ans[k] == "y" for k in rs)
        out[c] = {"checked": len(rs), "confirmed": y, "share": round(y / len(rs), 3) if rs else None, "wilson95": wilson(y, len(rs))}
    out["note"] = "single author, not blind to the study's purpose; blind to model and condition"
    json.dump(out, open(os.path.join(HERE, "results", "spotcheck.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    make() if sys.argv[1:] == ["make"] else score()
