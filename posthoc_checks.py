"""Post hoc checks reported in the paper (run after results were seen, on saved outputs, no model calls).

  python3 posthoc_checks.py

1. Trail of Bits exclusion (Section 4.5): Opus corpus T-F and T-B2 without / with only Trail of Bits audits,
   sign-flip by project and project-resampled 95% intervals, same method as corpus_analysis.py.
2. First-20 rescoring (Section 4.2): first 20 items of each 37-item B2 run vs the 20-item B2 runs,
   Kubernetes 2019, at thresholds 0.5, 0.67 and 0.8, with a run-bootstrap 95% interval.
"""
import csv, json, os, random
from collections import defaultdict
import analysis, naming

HERE = os.path.dirname(os.path.abspath(__file__))
A = {a["audit"]: a for a in csv.DictReader(open(os.path.join(HERE, "data", "corpus_audits.csv")))}
rows = [r for r in csv.DictReader(open(os.path.join(HERE, "results", "corpus_per_audit.csv"))) if r["period"] != "post_cutoff"]


def signflip(byp, n=10000, seed=0):
    sums = [sum(v) for v in byp.values()]; k = sum(len(v) for v in byp.values()); obs = sum(sums) / k
    rng = random.Random(seed)
    hits = sum(sum(s if rng.random() < 0.5 else -s for s in sums) / k >= obs - 1e-12 for _ in range(n))
    return obs, (hits + 1) / (n + 1)


def cluster_boot(byp, n=10000, seed=0):
    P = list(byp.values()); rng = random.Random(seed); v = []
    for _ in range(n):
        d = [rng.choice(P) for _ in P]; f = [x for p in d for x in p]; v.append(sum(f) / len(f))
    v.sort(); return v[int(n * .025)], v[int(n * .975) - 1]


print("1. Trail of Bits exclusion, Opus 5.5 corpus (percentage points)")
for label, keep in (("without Trail of Bits", lambda a: A[a]["auditor"] != "Trail of Bits"), ("Trail of Bits only", lambda a: A[a]["auditor"] == "Trail of Bits")):
    sel = [r for r in rows if r["model"] == "claude" and keep(r["audit"])]
    out = []
    for g, col, sd in (("T-F", "T_minus_F", 0), ("T-B2", "T_minus_B2", 1)):
        byp = defaultdict(list)
        for r in sel:
            byp[r["project"]].append(float(r[col]))
        o, p = signflip(byp, seed=sd); lo, hi = cluster_boot(byp, seed=sd + 2)
        out.append(f"{g} {o*100:.1f} [{lo*100:.1f}, {hi*100:.1f}] p={p:.4f}")
    print(f"  {label} ({len(sel)} audits): " + " | ".join(out))

print("2. First-20 rescoring, Opus 5.5, Kubernetes 2019")
S = analysis.scored_findings(json.load(open(os.path.join(HERE, "models.json"))))[0]["k8s-2019"]
rec = lambda c, r, n, t: naming.overlap_score(analysis.items("claude", c, "k8s-2019", r, n), S, t)[0]
for thr in (0.5, 0.67, 0.8):
    a = [rec("B2", r, 20, thr) for r in range(1, 21)]; b = [rec("B2_20", r, 20, thr) for r in range(1, 11)]
    m = lambda x: sum(x) / len(x)
    g = random.Random(0); v = sorted(m([g.choice(a) for _ in a]) - m([g.choice(b) for _ in b]) for _ in range(10000))
    print(f"  threshold {thr}: 37-item prompt, first 20 = {m(a)*100:.1f}% | 20-item prompt = {m(b)*100:.1f}% | difference {(m(a)-m(b))*100:.1f} [{v[250]*100:.1f}, {v[9749]*100:.1f}]")
