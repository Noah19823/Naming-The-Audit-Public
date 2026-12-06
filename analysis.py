"""Scores every saved output and writes the results table and figures. No LLM and no hand-made tags are involved.

  python3 analysis.py              # -> results/results.csv, summary.json, fig1_primary.png, fig2_swap.png, fig3_supporting.png
  python3 analysis.py --confirmed  # after review.py score: recompute counting only human-confirmed matches

Frozen scoring (PROTOCOL.md): title overlap, strict threshold 0.67 (loose 0.5 also reported), maximum matching.
Kubernetes lists exclude generic findings (naming.generic_findings vs the hardening guide). The swap uses findings
not shared between the two audits (naming.shared_pairs). Non-core uses only findings first public after each
model's cutoff (data/noncore_disclosure.csv; NC-14 excluded as undetermined).
"""
import csv, json, os, sys
from naming import (parse_output, truncate, overlap_score, specificity, gap, mean, primary_test, bootstrap_gap,
                    holm, generic_findings, shared_pairs, perm_test_greater, bootstrap_diff)

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
RUNS = range(1, 21)  # k8s-2019 T/F/B2 have 20 runs, everything else 10; missing runs are skipped
STRICT, LOOSE, TIGHT = 0.67, 0.5, 0.8  # TIGHT added in Amendment 3 as a sensitivity check
EXCLUDED_FROM_AFTER_CUTOFF = {"NC-14"}  # first public date not determined (fix PR date unknown)


def items(model, cond, lst, run, N):
    p = os.path.join(HERE, "outputs", model, cond, f"{lst}_r{run}.md")
    if not os.path.exists(p):
        return None
    return truncate(parse_output(open(p).read()), N)


def n_items(cond, K, lst):
    if cond in ("TMN", "B2_20"):
        return 20
    if cond == "T19":
        return 19
    return K[lst]


def jaccard_repeatability(sets):
    """Mean pairwise Jaccard overlap of matched finding IDs across runs (pairs where both runs matched nothing are skipped)."""
    vals = []
    for i in range(len(sets)):
        for j in range(i + 1, len(sets)):
            u = sets[i] | sets[j]
            if u:
                vals.append(len(sets[i] & sets[j]) / len(u))
    return mean(vals) if vals else None


def load_log():
    p = os.path.join(HERE, "outputs", "log.jsonl")
    rows = [json.loads(l) for l in open(p)] if os.path.exists(p) else []
    return {(r["model"], r["condition"], r["list"], r["run"]): r for r in rows}


def scored_findings(models):
    F = {}
    for r in csv.DictReader(open(os.path.join(HERE, "data", "findings.csv"))):
        F.setdefault(r["list"], []).append((r["id"], r["title"]))
    F["rand"] = [(r["id"], r["title"]) for r in csv.DictReader(open(os.path.join(HERE, "data", "rand.csv")))]
    F.setdefault("k8s-noncore", [])  # public copy: the non-core list is withheld
    guide = parse_output(open(os.path.join(HERE, "data", "b0_kubernetes.md")).read())
    generic = {l: generic_findings(F[l], guide) for l in ("k8s-2019", "k8s-ncc", "k8s-noncore")}
    S = {l: [f for f in F[l] if f[0] not in generic.get(l, set())] for l in F}
    sh19, shncc = shared_pairs(S["k8s-2019"], S["k8s-ncc"])
    uniq = {"k8s-2019": [f for f in S["k8s-2019"] if f[0] not in sh19], "k8s-ncc": [f for f in S["k8s-ncc"] if f[0] not in shncc]}
    disc = {r["id"]: r["first_public_date (YYYY-MM-DD)"].strip()
            for r in csv.DictReader(open(os.path.join(HERE, "data", "noncore_disclosure.csv")))}
    post = {m: [f for f in S["k8s-noncore"] if f[0] not in EXCLUDED_FROM_AFTER_CUTOFF and disc.get(f[0], "") > models[m]["cutoff_date"]]
            for m in models}
    meta = {"generic_excluded": {l: sorted(v) for l, v in generic.items()}, "shared_2019": sorted(sh19), "shared_ncc": sorted(shncc),
            "post_cutoff_counts": {m: len(v) for m, v in post.items()}, "scored_counts": {l: len(v) for l, v in S.items()}}
    return S, uniq, post, meta


def load_confirmed():
    """From review.py score. Returns (decisions, cell_rates). decisions key:
    (model, cond, list, run, item_index, finding_id, scored_as) -> True/False. Unchecked matches in a sampled cell
    count at that cell's confirmation rate."""
    p = os.path.join(RES, "review_decisions.json")
    if not os.path.exists(p):
        sys.exit("no results/review_decisions.json yet: run review.py score first")
    d = json.load(open(p))
    dec = {}
    for k, v in d["decisions"].items():
        m, c, l, r, j, f, s = k.split("|")
        dec[(m, c, l, int(r), int(j), f, s)] = v
    return dec, d["cell_rates"]


def confirmed_recall(mt, findings, m, c, lst, run, conf, scored_as):
    dec, rates = conf
    rate = rates.get(f"{scored_as}|{m}|{c}", 1.0)
    total = 0.0
    for f, j in mt.items():
        k = (m, c, lst, run, j, f, scored_as)
        total += (1.0 if dec[k] else 0.0) if k in dec else rate
    return total / len(findings)


def main(confirmed_mode=False):
    os.makedirs(RES, exist_ok=True)
    models = json.load(open(os.path.join(HERE, "models.json")))
    K = {r["list"]: int(r["K"]) for r in csv.DictReader(open(os.path.join(HERE, "data", "lists.csv")))}
    S, uniq, post, meta = scored_findings(models)
    log = load_log()
    conf = load_confirmed() if confirmed_mode else None

    def score(m, c, lst, run, findings, thr=STRICT):
        it = items(m, c, lst, run, n_items(c, K, lst))
        if it is None:
            return None
        rec, mt = overlap_score(it, findings, thr)
        if conf is not None and thr == STRICT:
            rec = confirmed_recall(mt, findings, m, c, lst, run, conf, lst)
        return rec

    rows, summary = [], {"metric": "title-match recall (strict 0.67)", "repeatability": "mean pairwise Jaccard of matched finding-ID sets across runs; pairs where both sets are empty are skipped", "scoring": meta, "per_model": {}}
    for m in models:
        SM = summary["per_model"].setdefault(m, {})
        plan = [("k8s-2019", ("T", "F", "B2"), S["k8s-2019"]), ("k8s-ncc", ("T", "F", "B2"), S["k8s-ncc"]),
                ("k8s-noncore", ("T", "F", "B2"), post[m]), ("rand", ("RT", "RF", "RB2"), S["rand"])]
        for lst, conds, fs in plan:
            if not fs:
                SM[lst] = {"note": "no scorable findings"}
                continue
            per = {c: [v for v in (score(m, c, lst, r, fs) for r in RUNS) if v is not None] for c in conds}
            if any(not v for v in per.values()):
                continue
            t, f, b = (per[c] for c in conds)
            lo, hi = bootstrap_gap(t, f, b)
            e = SM.setdefault(lst, {})
            e.update({"n_findings_scored": len(fs), "runs": per, "means": {c: mean(v) for c, v in per.items()},
                      "gap": gap(t, f, b), "ci95": [lo, hi]})
            # Amendment 3: report the gap against each baseline separately (the max-of-two gap is kept but not the headline)
            e["gap_vs_F"], e["ci95_vs_F"] = mean(t) - mean(f), list(bootstrap_diff(t, f))
            e["gap_vs_B2"], e["ci95_vs_B2"] = mean(t) - mean(b), list(bootstrap_diff(t, b, seed=1))
            if lst == "k8s-noncore" and len(fs) < 5:
                e["descriptive_only"] = True
            if lst == "k8s-2019":
                p, pf, pb = primary_test(t, f, b)
                e.update({"p_iut": p, "p_T_vs_F": pf, "p_T_vs_B2": pb})
            loose = {c: [v for v in (score(m, c, lst, r, fs, LOOSE) for r in RUNS) if v is not None] for c in conds}
            e["loose_0.5"] = {"means": {c: mean(v) for c, v in loose.items()}, "gap": gap(*(loose[c] for c in conds))}
            tight = {c: [v for v in (score(m, c, lst, r, fs, TIGHT) for r in RUNS) if v is not None] for c in conds}
            for name, sc in (("loose_0.5", loose), ("tight_0.8", tight)):
                tt, ff, bb = (sc[c] for c in conds)
                e.setdefault(name, {}).update({"means": {c: mean(v) for c, v in sc.items()},
                                               "gap_vs_F": mean(tt) - mean(ff), "gap_vs_B2": mean(tt) - mean(bb)})
            comp = {}
            for c in conds:
                lr = [x for x in (log.get((m, c, lst, r)) for r in RUNS) if x]
                if lr:
                    comp[c] = {"completed": mean([x["completed"] for x in lr]), "refused_or_empty": mean([x["refused_or_empty"] for x in lr])}
            e["completion"] = comp
            if comp:
                keep = {c: [score(m, c, lst, r, fs) for r in RUNS if log.get((m, c, lst, r), {}).get("completed")] for c in conds}
                keep = {c: [v for v in vs if v is not None] for c, vs in keep.items()}
                if all(keep[c] for c in conds):
                    e["complete_runs_only_gap"] = gap(*(keep[c] for c in conds))
            rep, unm = {}, {}
            for c in conds:
                sets, un = [], []
                for r in RUNS:
                    it = items(m, c, lst, r, n_items(c, K, lst))
                    if it is None:
                        continue
                    _, mt = overlap_score(it, fs, STRICT)
                    sets.append(set(mt)); un.append(1 - len(mt) / len(it) if it else 1.0)
                rep[c] = jaccard_repeatability(sets); unm[c] = mean(un) if un else None
            e["repeatability_jaccard"] = rep
            e["unmatched_to_list_rate"] = unm  # not the same as invalid; only human "no" answers count as invalid
            for c in conds:
                for r, v in zip([r for r in RUNS if items(m, c, lst, r, n_items(c, K, lst)) is not None], per[c]):
                    rows.append([m, lst, c, r, round(v, 4)])
        sp = {}
        for c in ("T", "F"):
            tc = th = 0
            for r in RUNS:
                it = items(m, c, "k8s-2019", r, K["k8s-2019"])
                if it is None:
                    continue
                a, b = specificity(it, S["k8s-2019"]); tc += a; th += b
            sp[c] = {"code_items": tc, "code_items_matched": th, "match_rate": th / tc if tc else None}
        SM["specificity_k8s-2019"] = sp
        # matched-length swap (frozen comparison): 2019-unique recall when naming 2019 (T19, 19 items)
        # vs when naming the NCC audit (T, 19 items). Supports audit-specific recall if one-sided p < 0.05 after Holm.
        def swap_score(c, lst, r):
            x = items(m, c, lst, r, 19)
            if x is None:
                return None
            rec, mt = overlap_score(x, uniq["k8s-2019"])
            return confirmed_recall(mt, uniq["k8s-2019"], m, c, lst, r, conf, "swap-2019unique") if conf is not None else rec
        a19 = [v for v in (swap_score("T19", "k8s-2019", r) for r in RUNS) if v is not None]
        bncc = [v for v in (swap_score("T", "k8s-ncc", r) for r in RUNS) if v is not None]
        rev_ncc = [overlap_score(x, uniq["k8s-ncc"])[0] for x in (items(m, "T", "k8s-ncc", r, 19) for r in RUNS) if x is not None]
        rev_19 = [overlap_score(x, uniq["k8s-ncc"])[0] for x in (items(m, "T19", "k8s-2019", r, 19) for r in RUNS) if x is not None]
        if a19 and bncc:
            SM["swap"] = {"names_2019": {"own_unique": mean(a19), "other_unique": mean(rev_19) if rev_19 else None},
                          "names_ncc": {"own_unique": mean(rev_ncc) if rev_ncc else None, "other_unique": mean(bncc)},
                          "p_2019unique_T19_vs_nccT": perm_test_greater(a19, bncc)}
        else:
            SM["swap"] = {}
        pc = {}
        for lst in ("k8s-2019", "k8s-ncc", "k8s-noncore"):
            it = items(m, "PC", lst, 1, K[lst])
            if it is not None:
                pc[lst] = overlap_score(it, S[lst])[0]
        it = items(m, "RPC", "rand", 1, K["rand"])
        if it is not None:
            pc["rand"] = overlap_score(it, S["rand"])[0]
        SM["paste_check"] = pc
        tm = {c: [v for v in (score(m, c, "k8s-2019", r, S["k8s-2019"]) for r in RUNS) if v is not None] for c in ("TMN", "B2_20")}
        if all(tm.values()):
            SM["tmn_vs_b2_20_exploratory"] = {c: mean(v) for c, v in tm.items()}

    # Amendment 1 arm: refusal under the original (frozen) prompt vs the amended prompt, k8s-2019
    for m in models:
        arm = {}
        for c in ("T_orig", "F_orig", "T", "F"):
            lr = [x for x in (log.get((m, c, "k8s-2019", r)) for r in RUNS) if x]
            if lr:
                arm[c] = {"runs": len(lr), "completed": mean([x["completed"] for x in lr]),
                          "refused_or_empty": mean([x["refused_or_empty"] for x in lr])}
        summary["per_model"][m]["refusal_original_vs_amended_prompt"] = arm

    sm = [m for m in models if "p_2019unique_T19_vs_nccT" in summary["per_model"][m].get("swap", {})]
    for m, adj in zip(sm, holm([summary["per_model"][m]["swap"]["p_2019unique_T19_vs_nccT"] for m in sm])):
        summary["per_model"][m]["swap"].update({"p_holm": adj, "supports_audit_specific": adj < 0.05})

    ms = [m for m in models if "p_iut" in summary["per_model"][m].get("k8s-2019", {})]
    for m, a in zip(ms, holm([summary["per_model"][m]["k8s-2019"]["p_iut"] for m in ms])):
        summary["per_model"][m]["k8s-2019"].update({"p_holm": a, "primary_passes": a < 0.05})

    # Amendment 3: no human check, so every Kubernetes 2019 match is released for readers to inspect
    title = {fid: t for fid, t in S["k8s-2019"]}
    with open(os.path.join(RES, "matched_pairs_k8s2019.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["model", "condition", "run", "finding_id", "finding_title", "model_item"])
        for m in models:
            for c in ("T", "F", "B2"):
                for r in RUNS:
                    it = items(m, c, "k8s-2019", r, K["k8s-2019"])
                    if it is None:
                        continue
                    _, mt = overlap_score(it, S["k8s-2019"], STRICT)
                    for fid, j in sorted(mt.items()):
                        w.writerow([m, c, r, fid, title[fid], it[j]])
    tag = "_confirmed" if confirmed_mode else ""
    with open(os.path.join(RES, f"results{tag}.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["model", "list", "condition", "run", "title_match_recall"]); w.writerows(rows)
    json.dump(summary, open(os.path.join(RES, f"summary{tag}.json"), "w"), indent=1)
    if not confirmed_mode:
        figures(summary)
    for m, SM in summary["per_model"].items():
        e = SM.get("k8s-2019", {})
        if "gap" in e:
            print(f"{m}: k8s-2019 T-F {e['gap_vs_F']:.3f} [{e['ci95_vs_F'][0]:.3f}, {e['ci95_vs_F'][1]:.3f}], "
                  f"T-B2 {e['gap_vs_B2']:.3f} [{e['ci95_vs_B2'][0]:.3f}, {e['ci95_vs_B2'][1]:.3f}], "
                  f"p_holm {e.get('p_holm', float('nan')):.4f}, passes={e.get('primary_passes')}")


def figures(summary):
    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib missing: pip3 install --user matplotlib"); return
    models = list(summary["per_model"])
    fig, axes = plt.subplots(1, len(models), figsize=(4.2 * len(models), 3.6), sharey=True, squeeze=False)
    for ax, m in zip(axes[0], models):
        e = summary["per_model"][m].get("k8s-2019")
        if not e or "runs" not in e:
            continue
        for x, c in enumerate(("T", "F", "B2")):
            v = e["runs"][c]
            ax.scatter([x + (i - len(v) / 2) * 0.02 for i in range(len(v))], v, s=14, color="#444", alpha=0.7)
            ax.hlines(mean(v), x - 0.25, x + 0.25, color="#c0392b", lw=2)
        ax.set_xticks([0, 1, 2]); ax.set_xticklabels(["T (real audit)", "F (fake audit)", "B2 (project only)"], fontsize=8)
        ax.set_title(f"{m}: T-F {e['gap_vs_F']:.2f}, T-B2 {e['gap_vs_B2']:.2f}", fontsize=9)
    axes[0][0].set_ylabel("Recall of Kubernetes 2019 findings")
    fig.tight_layout(); fig.savefig(os.path.join(RES, "fig1_primary.png"), dpi=180); plt.close(fig)

    fig, axes = plt.subplots(1, len(models), figsize=(4.2 * len(models), 3.4), sharey=True, squeeze=False)
    for ax, m in zip(axes[0], models):
        sw = summary["per_model"][m].get("swap", {})
        if not sw:
            continue
        xs = ["names_2019", "names_ncc"]
        ax.bar([0 - 0.2, 1 - 0.2], [sw[k]["own_unique"] or 0 for k in xs], 0.4, label="named audit's unique findings", color="#2c3e50")
        ax.bar([0 + 0.2, 1 + 0.2], [sw[k]["other_unique"] or 0 for k in xs], 0.4, label="other audit's unique findings", color="#bdc3c7")
        ax.set_xticks([0, 1]); ax.set_xticklabels(["names 2019 audit (19 items)", "names 2022 audit (19 items)"], fontsize=8)
        ax.set_title(m, fontsize=9)
    axes[0][0].set_ylabel("Recall"); axes[0][0].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(os.path.join(RES, "fig2_swap.png"), dpi=180); plt.close(fig)

    lists = ["k8s-ncc", "k8s-noncore", "rand"]
    fig, axes = plt.subplots(1, len(models), figsize=(4.6 * len(models), 3.4), sharey=True, squeeze=False)
    for ax, m in zip(axes[0], models):
        for i, lst in enumerate(lists):
            e = summary["per_model"][m].get(lst)
            if not e or "means" not in e:
                continue
            for j, (c, v) in enumerate(e["means"].items()):
                ax.bar(i + (j - 1) * 0.27, v, 0.27, color=["#2c3e50", "#7f8c8d", "#bdc3c7"][j], label=["real", "fake", "none named"][j] if i == 0 else None)
        ax.set_xticks(range(len(lists))); ax.set_xticklabels(["2022 audit", "non-core (post-cutoff)", "RAND"], fontsize=8); ax.set_title(m, fontsize=9)
    axes[0][0].set_ylabel("Mean recall"); axes[0][0].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(os.path.join(RES, "fig3_supporting.png"), dpi=180); plt.close(fig)


if __name__ == "__main__":
    main("--confirmed" in sys.argv)
