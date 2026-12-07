"""Independent second-coder check (added after the results; reported as post hoc).

  python3 second_coder.py make     # writes review/coder_sheet.csv (send to each coder) and review/coder_key.csv (keep private)
  python3 second_coder.py score review/coder_A.csv review/coder_B.csv   # after coders return their sheets

Sheet: 100 shuffled pairs from Kubernetes 2019, Opus outputs, with model and condition hidden:
  60 = the same pairs as the author's spot check (scorer said match)
  20 = near misses: the scorer said no match, but the item shares 40-66% of the finding title's words
  20 = random mismatches: an item paired with a different, unrelated finding title
Each coder answers y or n: does the model item describe the same specific problem as the finding title?
"""
import csv, json, os, random, sys
import analysis, naming

HERE = os.path.dirname(os.path.abspath(__file__))
REV = os.path.join(HERE, "review")


def make():
    rng = random.Random(20261206)
    S = analysis.scored_findings(json.load(open(os.path.join(HERE, "models.json"))))[0]["k8s-2019"]
    title = dict(S)
    sc_sheet = {r["row"]: r for r in csv.DictReader(open(os.path.join(REV, "spotcheck.csv")))}
    rows = [("spotcheck", r["finding_title"], r["model_item"]) for r in sc_sheet.values()]
    near, rand_pool = [], []
    for c in ("T", "F", "B2"):
        for run in range(1, 21):
            it = analysis.items("claude", c, "k8s-2019", run, 37)
            if not it:
                continue
            _, mt = naming.overlap_score(it, S, 0.67)
            matched_items = set(mt.values())
            for j, x in enumerate(it):
                xw = naming.content_words(x)
                for fid, t in S:
                    if fid in mt:
                        continue
                    fw = naming.content_words(t)
                    if fw and 0.4 <= len(fw & xw) / len(fw) < 0.67:
                        near.append(("near_miss", t, x))
                rand_pool.append(x)
    near = list({(a, b, c) for a, b, c in near}); rng.shuffle(near); near = near[:20]
    rnd = []
    while len(rnd) < 20:
        x = rng.choice(rand_pool); fid, t = rng.choice(S)
        xw, fw = naming.content_words(x), naming.content_words(t)
        if fw and len(fw & xw) / len(fw) < 0.2:
            rnd.append(("random", t, x))
    allrows = rows + near + rnd
    rng.shuffle(allrows)
    with open(os.path.join(REV, "coder_sheet.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["row", "finding_title", "model_item", "same"])
        for i, (_, t, x) in enumerate(allrows, 1):
            w.writerow([i, t, x, ""])
    with open(os.path.join(REV, "coder_key.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["row", "type"])
        for i, (typ, _, _) in enumerate(allrows, 1):
            w.writerow([i, typ])
    print(f"wrote {len(allrows)} rows: {len(rows)} spot-check, {len(near)} near misses, {len(rnd)} random")


def load(p):
    return {r["row"]: (r.get("same") or "").strip().lower()[:1] for r in csv.DictReader(open(p))}


def score(paths):
    key = {r["row"]: r["type"] for r in csv.DictReader(open(os.path.join(REV, "coder_key.csv")))}
    coders = [load(p) for p in paths]
    out = {}
    for k, (p, a) in enumerate(zip(paths, coders)):
        res = {}
        for typ in ("spotcheck", "near_miss", "random"):
            rs = [r for r in key if key[r] == typ and a.get(r) in ("y", "n")]
            res[typ] = {"answered": len(rs), "said_same": sum(a[r] == "y" for r in rs)}
        out[os.path.basename(p)] = res
    if len(coders) >= 2:
        a, b = coders[0], coders[1]
        rs = [r for r in key if a.get(r) in ("y", "n") and b.get(r) in ("y", "n")]
        agree = sum(a[r] == b[r] for r in rs) / len(rs)
        pa = sum(a[r] == "y" for r in rs) / len(rs); pb = sum(b[r] == "y" for r in rs) / len(rs)
        pe = pa * pb + (1 - pa) * (1 - pb)
        out["agreement"] = {"rows": len(rs), "percent_agree": round(agree, 3), "cohens_kappa": round((agree - pe) / (1 - pe), 3) if pe < 1 else None}
    json.dump(out, open(os.path.join(HERE, "results", "second_coder.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    make() if sys.argv[1] == "make" else score(sys.argv[2:])
