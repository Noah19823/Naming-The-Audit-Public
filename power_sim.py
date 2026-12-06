"""Power simulation for the frozen primary test and swap gate (PROTOCOL.md). Run: python3 power_sim.py

Assumptions (stated before the main runs):
- 36 scored 2019 findings. In each run a model matches each finding independently with probability q, where q varies
  from run to run as Normal(p, 0.05) clipped to [0, 1]. This mimics run-to-run variation in what a model lists.
- Baselines: F mean 0.20, B2 mean 0.15 (so the binding baseline is F). T mean = 0.20 + gap.
- Primary: two one-sided permutation tests (T > F, T > B2), both must pass; Holm across 2 models means the
  smaller-p model needs p < 0.025 and the other p < 0.05. The worst case (p < 0.025) is used for a single model.
- Swap gate: 33 2019-unique findings, 20 T19 runs (19 items) vs 20 NCC-named runs. Recall when 2019 is named is
  scaled by 19/37 (fewer items requested); recall when NCC is named = B2 level scaled the same way.
- Human confirmation of T matches is assumed to pass (it is a validity gate, not a source of sampling noise here).
- Joint power = probability that the primary AND the swap gate both pass for one model.
The 2019 list was chosen after a pilot showed recall on it, so the main runs are a fresh test of that
pilot-informed choice; these numbers say nothing about audits in general.
"""
import random
from naming import primary_test, perm_test_greater

def runs(rng, p, n, nf):
    out = []
    for _ in range(n):
        q = min(max(rng.gauss(p, 0.05), 0), 1)
        out.append(sum(rng.random() < q for _ in range(nf)) / nf)
    return out

def power(gap, n_primary=20, n_swap=20, reps=400, seed=0):
    rng = random.Random(seed)
    prim = joint = 0
    for _ in range(reps):
        t, f, b = runs(rng, 0.20 + gap, n_primary, 36), runs(rng, 0.20, n_primary, 36), runs(rng, 0.15, n_primary, 36)
        p, _, _ = primary_test(t, f, b, n=2000, seed=rng.randrange(10**6))
        ok = p < 0.025
        s19 = runs(rng, (0.20 + gap) * 19 / 37, n_swap, 33)
        sncc = runs(rng, 0.15 * 19 / 37, n_swap, 33)
        ps = perm_test_greater(s19, sncc, n=2000, seed=rng.randrange(10**6))
        prim += ok
        joint += ok and ps < 0.025
    return prim / reps, joint / reps

if __name__ == "__main__":
    print("gap   power(primary)   power(primary AND swap gate)")
    for g in (0.05, 0.08, 0.10, 0.15, 0.20):
        a, b = power(g)
        print(f"{g:.2f}  {a:.2f}             {b:.2f}")
