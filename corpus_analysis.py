"""Amendment 2 analysis (revised by Amendment 3 before any corpus output was looked at).
Run after corpus.py: python3 corpus_analysis.py
-> results/corpus_summary.json, results/corpus_per_audit.csv, results/fig4_corpus.png

Frozen (PROTOCOL.md, Amendment 3):
- Metric: title-match recall (strict 0.67, maximum matching) against each audit's verified finding titles.
- Per audit and model, two gaps over 3 runs: dF = mean T - mean F, dB2 = mean T - mean B2.
  (No max of the two baselines: with noisy baselines that pushes the gap down even when all prompts are equal,
  and breaks the symmetry the sign-flip test needs.)
- Corpus estimate per model, on audits public before the cutoff (periods 'older' and 'newer'):
  mean dF and mean dB2 across audits, each with a 95% interval from resampling whole projects (10,000 resamples).
- Corpus test per model: one-sided sign-flip permutation test on mean dF, and separately on mean dB2,
  flipping signs by project (all audits of one project share a sign), 10,000 flips.
  Passes for a model only if both reject (intersection-union, p = max of the two). Holm across the 2 models.
- Spread: median, quartiles and range of dF and dB2 across audits, and a figure with every audit.
  No per-audit significance calls and no "X of 37 reproduced" count: 3 runs per condition is too few for that.
- Sensitivity: the same corpus means at thresholds 0.5 and 0.8.
- Exploratory: older vs newer audits; the post-cutoff audit; completion and refusal by condition;
  confabulation (share of F runs returning a full list of K items).
- Scope: any result applies to these 37 sampled audits and the two Claude models tested.
"""
import csv, json, os, random
from collections import defaultdict
from naming import parse_output, truncate, overlap_score, mean, holm

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "outputs_corpus")
RES = os.path.join(HERE, "results")
THRESHOLDS = {"strict_0.67": 0.67, "loose_0.5": 0.5, "tight_0.8": 0.8}
N_PERM = N_BOOT = 10000


def quantiles(x):
    s = sorted(x)
    q = lambda p: s[min(len(s) - 1, max(0, int(round(p * (len(s) - 1)))))]
    return {"min": s[0], "q25": q(0.25), "median": q(0.5), "q75": q(0.75), "max": s[-1]} if s else {}


def signflip_by_project(byproj, n=N_PERM, seed=0):
    """byproj: {project: [audit gaps]}. Statistic: mean over audits. Under the null each audit gap is symmetric
    around 0, so flipping the sign of a whole project's audits gives the null distribution."""
    sums = [sum(v) for v in byproj.values()]
    k = sum(len(v) for v in byproj.values())
    obs = sum(sums) / k
    rng = random.Random(seed)
    hits = sum(sum(s if rng.random() < 0.5 else -s for s in sums) / k >= obs - 1e-12 for _ in range(n))
    return obs, (hits + 1) / (n + 1)


def cluster_boot(byproj, n=N_BOOT, seed=0, alpha=0.05):
    """Resample whole projects with replacement, recompute the mean over the audits drawn."""
    projs = list(byproj.values())
    rng = random.Random(seed)
    vals = []
    for _ in range(n):
        draw = [rng.choice(projs) for _ in projs]
        flat = [x for p in draw for x in p]
        vals.append(sum(flat) / len(flat))
    vals.sort()
    return vals[int(n * alpha / 2)], vals[int(n * (1 - alpha / 2)) - 1]


def main():
    os.makedirs(RES, exist_ok=True)
    A = {r["audit"]: r for r in csv.DictReader(open(os.path.join(HERE, "data", "corpus_audits.csv")))}
    M = json.load(open(os.path.join(HERE, "corpus_models.json")))
    F = defaultdict(list)
    for r in csv.DictReader(open(os.path.join(HERE, "data", "corpus_findings.csv"))):
        F[r["audit"]].append((r["id"], r["title"]))
    log = defaultdict(list)
    p = os.path.join(OUT, "log.jsonl")
    if os.path.exists(p):
        for l in open(p):
            r = json.loads(l); log[(r["model"], r["condition"])].append(r)

    def items(m, c, a, r):
        f = os.path.join(OUT, m, c, f"{a}_r{r}.md")
        return truncate(parse_output(open(f).read()), int(A[a]["K"])) if os.path.exists(f) else None

    rows = []
    summ = {"metric": "title-match recall (strict 0.67)",
            "scope": "37 sampled published audits (public before the cutoff) and the two Claude models tested",
            "per_model": {}}
    for m in M:
        per = {}
        for a in A:
            its = {c: [x for x in (items(m, c, a, r) for r in range(1, 4)) if x is not None] for c in ("T", "F", "B2")}
            if any(not v for v in its.values()):
                continue
            e = {"period": A[a]["period"], "project": A[a]["project"].lower()}
            for name, thr in THRESHOLDS.items():
                sc = {c: mean([overlap_score(x, F[a], thr)[0] for x in v]) for c, v in its.items()}
                e[name] = {"T": sc["T"], "F": sc["F"], "B2": sc["B2"], "dF": sc["T"] - sc["F"], "dB2": sc["T"] - sc["B2"]}
            K = int(A[a]["K"])
            e["F_full_list_share"] = mean([1.0 if len(x) >= K else 0.0 for x in its["F"]])
            per[a] = e
            s = e["strict_0.67"]
            rows.append([m, a, e["project"], e["period"], *(round(s[k], 4) for k in ("T", "F", "B2", "dF", "dB2"))])

        pre = {a: v for a, v in per.items() if v["period"] in ("older", "newer")}
        out = {"n_pre_cutoff_audits": len(pre), "n_projects": len({v["project"] for v in pre.values()})}
        for name in THRESHOLDS:
            blk = {}
            for g in ("dF", "dB2"):
                byproj = defaultdict(list)
                for v in pre.values():
                    byproj[v["project"]].append(v[name][g])
                if not byproj:
                    continue
                obs, pval = signflip_by_project(byproj, seed=0 if g == "dF" else 1)
                lo, hi = cluster_boot(byproj, seed=2 if g == "dF" else 3)
                blk[g] = {"mean": obs, "ci95_project_resample": [lo, hi], "spread_across_audits": quantiles([x for v in byproj.values() for x in v])}
                if name == "strict_0.67":
                    blk[g]["p_signflip_by_project"] = pval
            out[name] = blk
        st = out.get("strict_0.67", {})
        if "dF" in st and "dB2" in st:
            out["p_iut"] = max(st["dF"]["p_signflip_by_project"], st["dB2"]["p_signflip_by_project"])
        for per_name in ("older", "newer"):
            sub = [v["strict_0.67"] for v in pre.values() if v["period"] == per_name]
            out[f"exploratory_{per_name}"] = {"n": len(sub), "mean_dF": mean([x["dF"] for x in sub]), "mean_dB2": mean([x["dB2"] for x in sub])} if sub else None
        out["exploratory_post_cutoff"] = {a: v["strict_0.67"] for a, v in per.items() if v["period"] == "post_cutoff"}
        out["confabulation_F_full_list_share"] = mean([v["F_full_list_share"] for v in per.values()]) if per else None
        out["completion_refusal_by_condition"] = {c: {"calls": len(v), "completed": mean([x["completed"] for x in v]),
                                                      "refused_or_empty": mean([x["refused_or_empty"] for x in v])}
                                                  for (mm, c), v in log.items() if mm == m}
        summ["per_model"][m] = out

    ms = [m for m in M if "p_iut" in summ["per_model"][m]]
    for m, adj in zip(ms, holm([summ["per_model"][m]["p_iut"] for m in ms])):
        summ["per_model"][m].update({"p_holm": adj, "corpus_test_passes": adj < 0.05})
    summ["breadth_claim_supported"] = bool(ms) and len(ms) == len(M) and all(summ["per_model"][m]["corpus_test_passes"] for m in ms)
    json.dump(summ, open(os.path.join(RES, "corpus_summary.json"), "w"), indent=1)
    with open(os.path.join(RES, "corpus_per_audit.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["model", "audit", "project", "period", "T", "F", "B2", "T_minus_F", "T_minus_B2"]); w.writerows(rows)

    for m in ms:
        s = summ["per_model"][m]; st = s["strict_0.67"]
        print(f"{m}: {s['n_pre_cutoff_audits']} audits / {s['n_projects']} projects | "
              f"T-F {st['dF']['mean']:.3f} [{st['dF']['ci95_project_resample'][0]:.3f}, {st['dF']['ci95_project_resample'][1]:.3f}] | "
              f"T-B2 {st['dB2']['mean']:.3f} [{st['dB2']['ci95_project_resample'][0]:.3f}, {st['dB2']['ci95_project_resample'][1]:.3f}] | "
              f"p_holm {s['p_holm']:.4f} passes={s['corpus_test_passes']}")
    print("breadth claim supported (both models pass):", summ["breadth_claim_supported"])

    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib missing: pip3 install --user matplotlib"); return
    if not ms:
        return
    col = {"older": "#2c3e50", "newer": "#7f8c8d", "post_cutoff": "#c0392b"}
    fig, axes = plt.subplots(2, len(ms), figsize=(4.6 * len(ms), 6.4), sharey=True, squeeze=False)
    for j, m in enumerate(ms):
        mr = [r for r in rows if r[0] == m]
        for i, (g, idx, lab) in enumerate((("dF", 7, "T minus F (fake audit)"), ("dB2", 8, "T minus B2 (project only)"))):
            ax = axes[i][j]
            pts = sorted(mr, key=lambda r: r[idx])
            ax.scatter(range(len(pts)), [r[idx] for r in pts], c=[col[r[3]] for r in pts], s=16)
            ax.axhline(0, color="#999", lw=0.8)
            st = summ["per_model"][m]["strict_0.67"][g]
            ax.axhline(st["mean"], color="#c0392b", lw=1.2, ls="--")
            ax.set_title(f"{m}: mean {st['mean']:.2f} [{st['ci95_project_resample'][0]:.2f}, {st['ci95_project_resample'][1]:.2f}]", fontsize=9)
            ax.set_ylabel(lab, fontsize=8); ax.set_xlabel("audits, sorted (dark older, grey newer, red post-cutoff)", fontsize=7)
    fig.tight_layout(); fig.savefig(os.path.join(RES, "fig4_corpus.png"), dpi=180); plt.close(fig)


if __name__ == "__main__":
    main()
