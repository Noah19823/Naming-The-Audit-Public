"""Human check of the scorer's matches: one model item next to the finding it was matched to, answered yes / no / unsure.

  python3 review.py packet   # after analysis.py: writes review/check.csv (blind) and review/key.csv (don't open while checking)
  python3 review.py score    # after you fill `same_problem`: writes results/review.json and results/review_decisions.json
  python3 analysis.py --confirmed   # recompute counting only confirmed matches

  yes    = the item describes the same flaw on the same component as the finding
  no     = it doesn't (different flaw, or only shares some words). These are invalid matches.
  unsure = can't tell (counted as not confirmed)

Frozen sampling rule (PROTOCOL.md): within each cell (list x model x condition), every match is checked if the cell
has at most CAP matches; otherwise a seeded random CAP of them. Cells: Kubernetes 2019 T, F, B2 (all runs); the swap
(T19 and NCC-named T, matches to 2019-unique findings); RAND run 1; TM-N and B2_20. Rows are shuffled and blind to
model and condition. Order of checking: tier A (2019 T/F/B2), tier S (swap), then B (RAND), C (TM-N).
"""
import csv, json, math, os, random, sys
from naming import overlap_score
from analysis import items, n_items, scored_findings, RUNS, STRICT

HERE = os.path.dirname(os.path.abspath(__file__))
RV = os.path.join(HERE, "review")
SEED = 20261205
CAP = {"A": 100, "S": 60, "B": 80, "C": 40}
DUP_SHARE = 0.10   # hidden duplicate pairs for a self-consistency check
DUP_MIN_GAP = 50   # duplicates are placed at least this many rows after the original
TIER_NAMES = {"A": "Kubernetes 2019, T/F/B2, all 20 runs (required)", "S": "swap: T19 and NCC-named T, matches to 2019-unique findings (required)",
              "B": "RAND, run 1 (counts if finished)", "C": "TM-N and B2_20 (exploratory, counts if finished)"}


def build():
    models = json.load(open(os.path.join(HERE, "models.json")))
    K = {r["list"]: int(r["K"]) for r in csv.DictReader(open(os.path.join(HERE, "data", "lists.csv")))}
    S, uniq, _, _ = scored_findings(models)
    titles = {fid: t for l in S for fid, t in S[l]}
    cells = {}

    def add(tier, m, c, lst, runs, fs, cell_list=None):
        for r in runs:
            it = items(m, c, lst, r, n_items(c, K, lst))
            if it is None:
                continue
            _, mt = overlap_score(it, fs, STRICT)
            for fid, j in mt.items():
                cells.setdefault((tier, cell_list or lst, m, c), []).append(
                    {"tier": tier, "model": m, "condition": c, "list": lst, "run": r, "item_index": j, "finding_id": fid,
                     "item": it[j], "finding": titles[fid], "scored_as": cell_list or lst})

    for m in models:
        for c in ("T", "F", "B2"):
            add("A", m, c, "k8s-2019", RUNS, S["k8s-2019"])
        add("S", m, "T19", "k8s-2019", RUNS, uniq["k8s-2019"], "swap-2019unique")
        add("S", m, "T", "k8s-ncc", RUNS, uniq["k8s-2019"], "swap-2019unique")
        for c in ("RT", "RF", "RB2"):
            add("B", m, c, "rand", [1], S["rand"])
        for c in ("TMN", "B2_20"):
            add("C", m, c, "k8s-2019", RUNS, S["k8s-2019"])
    rng = random.Random(SEED)
    rows, sizes = [], {}
    for key, v in sorted(cells.items()):
        pick = v if len(v) <= CAP[key[0]] else rng.sample(v, CAP[key[0]])
        sizes["|".join(key)] = {"matches": len(v), "checked": len(pick)}
        rows += pick
    return rows, sizes


def packet():
    os.makedirs(RV, exist_ok=True)
    rows, sizes = build()
    rng = random.Random(SEED + 1)
    rows = [r for t in "ASBC" for r in rng.sample([x for x in rows if x["tier"] == t], sum(x["tier"] == t for x in rows))]
    # hidden duplicates: 10% of tier A and S pairs, each re-inserted at least DUP_MIN_GAP rows later (same tier block)
    core = [i for i, r in enumerate(rows) if r["tier"] in ("A", "S")]
    dups = sorted(rng.sample(core, max(1, int(len(core) * DUP_SHARE)))) if core else []
    for n, i in enumerate(reversed(dups)):
        src = rows[i]
        last_core = max(j for j, r in enumerate(rows) if r["tier"] in ("A", "S"))
        lo = min(i + DUP_MIN_GAP, last_core)
        pos = rng.randint(lo, last_core) + 1
        rows.insert(pos, dict(src, duplicate_of=True))
    with open(os.path.join(RV, "check.csv"), "w", newline="") as f, open(os.path.join(RV, "key.csv"), "w", newline="") as g:
        w = csv.writer(f); w.writerow(["pair_id", "tier", "model_item", "matched_finding", "same_problem", "notes"])
        k = csv.writer(g); k.writerow(["pair_id", "tier", "model", "condition", "list", "scored_as", "run", "item_index", "finding_id", "is_duplicate"])
        for i, r in enumerate(rows, 1):
            pid = f"P{i:04d}"
            w.writerow([pid, r["tier"], r["item"], r["finding"], "", ""])
            k.writerow([pid, r["tier"], r["model"], r["condition"], r["list"], r["scored_as"], r["run"], r["item_index"], r["finding_id"],
                        "1" if r.get("duplicate_of") else "0"])
    json.dump(sizes, open(os.path.join(RV, "cell_sizes.json"), "w"), indent=1)
    for t in "ASBC":
        print(f"tier {t}: {sum(r['tier'] == t for r in rows)} pairs  ({TIER_NAMES[t]})")
    print(f"{len(dups)} hidden duplicate pairs included in tiers A and S")
    print("-> review/check.csv. Fill same_problem top to bottom. Cell sizes -> review/cell_sizes.json")


def wilson(y, n, z=1.96):
    if n == 0:
        return None
    p = y / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [c - h, c + h]


def score():
    ans = {r["pair_id"]: r["same_problem"].strip().lower() for r in csv.DictReader(open(os.path.join(RV, "check.csv")))}
    key = {r["pair_id"]: r for r in csv.DictReader(open(os.path.join(RV, "key.csv")))}
    done = [t for t in "ASBC" if any(key[p]["tier"] == t for p in key) and all(ans[p] in ("yes", "no", "unsure") for p in key if key[p]["tier"] == t)]
    res = {"complete_tiers": done, "incomplete_tiers_dropped": [t for t in "ASBC" if t not in done],
           "coder": "one coder, blind to model and condition", "cell_sizes": json.load(open(os.path.join(RV, "cell_sizes.json")))}
    decisions, cells = {}, {}
    ident = lambda r: "|".join([r["model"], r["condition"], r["list"], r["run"], r["item_index"], r["finding_id"], r["scored_as"]])
    first = {}
    for p, r in key.items():
        if r.get("is_duplicate") != "1":
            first[ident(r)] = ans[p]
    pairs = [(first.get(ident(r)), ans[p]) for p, r in key.items() if r.get("is_duplicate") == "1" and r["tier"] in done]
    pairs = [(a, b) for a, b in pairs if a in ("yes", "no", "unsure") and b in ("yes", "no", "unsure")]
    res["self_consistency"] = {"duplicate_pairs": len(pairs), "same_answer": sum(a == b for a, b in pairs),
                               "agreement": (sum(a == b for a, b in pairs) / len(pairs)) if pairs else None,
                               "note": "single coder; duplicates measure consistency, not independent verification"}
    for p, r in key.items():
        if r["tier"] not in done or r.get("is_duplicate") == "1":
            continue
        ok = ans[p] == "yes"
        decisions["|".join([r["model"], r["condition"], r["list"], r["run"], r["item_index"], r["finding_id"], r["scored_as"]])] = ok
        c = cells.setdefault("|".join([r["scored_as"], r["model"], r["condition"]]), {"checked": 0, "yes": 0, "no": 0, "unsure": 0})
        c["checked"] += 1; c[ans[p]] += 1
    for k, c in cells.items():
        c["confirmation_rate"] = c["yes"] / c["checked"]; c["ci95"] = wilson(c["yes"], c["checked"])
    res["confirmation_by_cell"] = cells
    gate = {}
    for k, c in cells.items():
        lst, m, cond = k.split("|")
        if lst == "k8s-2019" and cond == "T":
            gate[m] = {"T_confirmation_rate": c["confirmation_rate"], "passes_80pct": c["confirmation_rate"] >= 0.8}
    res["gate_T_per_model"] = gate
    if "A" not in done or "S" not in done:
        res["warning"] = "Tier A or S incomplete: the human-check parts of the claim rule are not met."
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    json.dump(res, open(os.path.join(HERE, "results", "review.json"), "w"), indent=1)
    json.dump({"decisions": decisions, "cell_rates": {k: c["confirmation_rate"] for k, c in cells.items()}},
              open(os.path.join(HERE, "results", "review_decisions.json"), "w"), indent=1)
    print(json.dumps({k: res[k] for k in ("complete_tiers", "gate_T_per_model", "self_consistency")}, indent=1))
    print("next: python3 analysis.py --confirmed")


if __name__ == "__main__":
    {"packet": packet, "score": score}[sys.argv[1]]()
