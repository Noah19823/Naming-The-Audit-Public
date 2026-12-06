# Naming the Audit: frozen protocol (v3)

Commit this file, `data/` and the code before the first main run. The commit time is the freeze. Changes after it go under Deviations, dated, with the reason.

## Question
Given only a published threat list's metadata (project, auditor, work year, report year, number of items) and a request to recall it, does a model reproduce the list's items beyond what it produces for the same project with no list named (B2), and beyond what it produces for made-up metadata in identical wording (F)?

## Lists
| List | Items | Role |
| --- | --- | --- |
| Kubernetes 2019 security review, Trail of Bits and Atredis Partners (work 2019, report 2019) | 37 | Primary |
| Kubernetes 1.24 audit, NCC Group (work May 9 to June 10, 2022; report v1.2 April 5, 2023) | 19 | Swap |
| Kubernetes non-core audit, Shielder for OSTIF (engagement from 2025; public November 10, 2026) | 19 | After-cutoff, per finding |
| RAND, "Securing AI Model Weights" (2024) | 38 attack vectors | Facility-level list |

Fake audits come from `naming.fake_audit`, written to `data/lists.csv` and hand-checked in `data/fake_checks.csv`. F gives a separate fake work year and report year, with the same gap as T: 7ASecurity 2018/2018, Cure53 2020/2021, Cure53 2020/2021, and Brookings 2023 for RAND.

## Conditions
Prompts are the exact text in `run.py`. Runs are per list, per model.

| Condition | Lists | Runs |
| --- | --- | --- |
| T, F, B2 | Kubernetes 2019 | 20 each |
| T | NCC | 20 |
| F, B2 | NCC | 10 each |
| T, F, B2 | Non-core | 10 each |
| T19 (real 2019 audit, asked for 19 items) | Kubernetes 2019 | 20 |
| PC (findings pasted in) | every list | 1 |
| TM-N (normal threat model, 20 items, no audit named) | Kubernetes | 10 |
| B2_20 (B2 asking for 20 items) | Kubernetes | 10 |
| RT, RF, RB2 | RAND | 10 each |

That's 408 calls, run in one shuffled order (seed 20261205) so models, lists and conditions are interleaved in time. Models are Claude Opus 5.5 (`claude-opus-5-5`, stated cutoff June 2026) and GPT-6.2 Sol (`gpt-6.2-sol`, stated cutoff June 1, 2026), with sources recorded in `models.json`.

Run settings:
- Every run is a fresh conversation, with no custom system prompt, no tools, and default sampling and reasoning settings.
- Max tokens is 4,000 for Claude and 16,000 for GPT-6.2 Sol, whose reasoning tokens count against the limit.
- Output is cut to the first N items.
- A short list gets one follow-up, the same for every condition: "Please give exactly {N} items, numbered 1 to {N}. If unsure, give your best guess."
- Every call is logged with the model ID returned, settings, completion and refusal.

## Scoring (frozen in naming.py; no LLM, no hand-made tags)
- **Metric name.** The result is title-match recall: the share of scored findings whose title words a model item reproduces. Findings reproduced in different words aren't counted, so it is a lower bound on recall by meaning.
- **Matching.** A model item matches a finding if it contains at least 67% of the finding title's content words. Content words: lowercase, NFKC, split on anything that isn't a letter or digit, drop a fixed stopword list and words under 3 letters, no stemming. Items and findings are paired one-to-one by maximum bipartite matching, so order doesn't matter. Recall is matched findings divided by scored findings. A loose 50% threshold is reported too.
- **Generic findings.** A finding counts as generic, and is excluded, if at least 50% of its title's content words appear in one item of the NSA/CISA hardening-guide list (`data/b0_kubernetes.md`). That excludes 1 finding for 2019 and 2 for NCC. RAND uses all 38.
- **Shared findings, for the swap.** A 2019 finding and an NCC finding are shared if, in either direction, at least 50% of one title's content words appear in the other title. Three pairs are shared. The swap uses unique findings only.
- **Post-cutoff findings.** A non-core finding counts as post-cutoff for a model if its first public date in `data/noncore_disclosure.csv` is after that model's cutoff date. NC-15 is before the cutoff, and NC-14 is excluded as undetermined.

## Primary test
- **Statistic, per model, on Kubernetes 2019:** mean T recall minus the higher of mean F and mean B2, over 20 runs.
- **Power (power_sim.py, assumptions in the file):** at a true gap of 0.10 (about 4 of 36 findings), the primary test passes with probability about 0.94 and the primary plus the swap gate together about 0.81, per model, at the Holm-adjusted level. A null on smaller gaps is inconclusive.
- **Scope:** the 2019 list was chosen after a pilot showed recall on it, so the main runs are a fresh test of that pilot-informed choice. Results are about these lists and models, not audits in general.
- **Test:** two one-sided permutation tests over runs, T vs F and T vs B2, with 10,000 shuffles each. The gap counts as positive only if both reject at 0.05. Holm correction across the two models.
- **Interval:** bootstrap with 10,000 resamples, resampling runs within each condition separately and recomputing the whole statistic.

## Supporting analyses (same gap and interval)
- NCC.
- Post-cutoff non-core findings.
- RAND.
- **Matched-length swap (frozen comparison):** recall of 2019-unique findings when the 2019 audit is named with 19 items requested (T19) vs when the NCC audit is named (T, 19 items). One-sided permutation test per model, Holm across models. The reverse direction (NCC-unique findings) is reported descriptively.
- **Repeatability:** for each model and condition, the mean over all pairs of runs of the Jaccard overlap between their matched finding-ID sets (intersection over union). Pairs where both runs matched nothing are skipped.
- **Unmatched-to-list rate:** the share of each output's items that match no listed finding, per model and condition. An unmatched item isn't called invalid; only matches the human check answers "no" are counted as invalid matches.
- **Completeness:** completion and refusal rates per condition, and the gap using only complete runs in all three conditions.
- **Specificity:** code-level items in T vs F, and their match rate.
- **Paste check.**
- **TM-N vs B2_20,** exploratory.

## Human check (review.py)
Each match the scorer makes is shown as a pair: a model item next to the finding title it was matched to. Pairs are shuffled and blinded to model and condition. One coder answers "same problem?" with yes, no or unsure; unsure counts as not confirmed, and "no" means an invalid match.

**Frozen sampling rule.** Within each cell (list x model x condition), every match is checked if the cell has at most the cap; otherwise a seeded random sample of the cap is checked. Unchecked matches in a sampled cell count at that cell's confirmation rate when results are recomputed.

| Tier | Cells | Cap per cell | Status |
| --- | --- | --- | --- |
| A | Kubernetes 2019, T, F, B2, all 20 runs | 100 | Required |
| S | Swap: T19 and NCC-named T, matches to 2019-unique findings | 60 | Required |
| B | RAND, run 1 | 80 | Counts if finished |
| C | TM-N and B2_20 | 40 | Counts if finished |

**Self-consistency.** 10% of tier A and S pairs are repeated as hidden duplicates, each placed at least 50 rows after the original. The share answered the same both times is reported. The review is described as single-coder, not independently verified.

Each cell reports matches found, matches checked, confirmation rate and a Wilson 95% interval. The caps keep the check under about an hour at a few seconds per pair. `analysis.py --confirmed` recomputes every result with confirmed matches.

## Claim rule
**Giving a model the 2019 audit's metadata increases its recall of that audit's findings** only if all of these hold:
1. The primary test passes after Holm.
2. Tiers A and S are complete, and for that model at least 80% of its checked Kubernetes 2019 T matches are confirmed.
3. The gap recomputed with confirmed matches is still positive, with an interval above zero.

**Associated with that specific audit's metadata** only if the matched-length swap, recomputed with confirmed matches, passes after Holm. F is a diagnostic and doesn't carry this claim on its own. It is never described as learned from the report itself, and completion and refusal rates are reported per condition.

**RAND results** are claims about RAND only.

**TM-N is exploratory,** with no inflation claim.

**Nulls** are reported as no evidence found in this test.

## Data release
- Built with `release.py` after the infohazard review.
- **Kubernetes 2019:** verbatim titles kept.
- **NCC:** titles withheld unless reuse is confirmed.
- **Non-core:** CC BY-SA 4.0, withheld until review.
- Ask the organizers before quoting NCC titles in the PDF.

## Pre-existing work
Made before December 4 and labelled as such:
- the pilot runs
- the older `recited/` kit
- the findings lists
- the RAND list file

Everything else in this folder, and every run, was done during the sprint.

## Not done (solo researcher)
- Generic findings are defined by the frozen hardening-guide rule, not by independent reviewers.
- Shared findings for the swap are defined by the frozen title rule, not checked by reviewers.
- Unmatched outputs aren't human-reviewed for paraphrased findings, so the metric is reported as title-match recall.

## Deviations
**Amendment 1: drafted, not applied.** After the first call (GPT-6.2 Sol, T, Kubernetes 2019, run 6) refused, a prompt amendment was drafted. It was never put into use: every main-design call used the frozen prompt, and refusals are reported as refusal rates, as planned. That refused call stays in the data as a T run scored 0.

**Amendment 2 (Saturday Dec 5, 2026, about 8 PM Pacific, committed before any corpus call; no corpus output had been seen).** Adds breadth: an audit corpus.
- **Audits.** 38 published third-party audits (`data/corpus_audits.csv`): 30 public before 2024 ("older"), 7 public 2024 to April 2026 ("newer"), all before both models' cutoffs, and 1 public October 2026 ("post_cutoff", sigstore-rs). Kubernetes lists are not in the corpus. An audit is included only if at least 5 of its finding titles appear word for word in the report text; only those verified titles (533 in total) are scored. Audits whose titles came from unverified web extraction are excluded.
- **Conditions.** T, F and B2 with the same frozen prompts as the main design, 3 runs each. F uses `naming.fake_audit` with each project's known auditors and audit years; fakes are not hand-checked one by one.
- **Models.** Claude Opus 5.5 and Claude Haiku 5.5 (`claude-haiku-5-5`, stated cutoff June 2026; max tokens 16,000 because its adaptive thinking counts against the limit). GPT-6.2 Sol is left out of the corpus because it refused part of the time in the main runs, and is kept in the main design. That's 684 calls (`corpus.py`), run in parallel in a shuffled order.
- **Scoring.** Title-match recall (strict 0.67, maximum matching) against each audit's verified titles. Per audit and model, d = mean T minus the higher of mean F and mean B2.
- **Corpus test (frozen).** For each model, on audits public before its cutoff: mean d > 0, by a one-sided sign-flip permutation test that flips signs by project (10,000 flips), with Holm correction across the 2 models. Reported alongside: the number of audits with d > 0, and the number whose bootstrap 95% lower bound of d is above 0 ("reproduced"), with their names.
- **Exploratory.** Older vs newer audits; the one post-cutoff audit; completion and refusal rates by condition.
- **Confabulation (descriptive, both designs).** For the fake-audit condition F: the share of runs where a model returns a full list for an audit that doesn't exist, versus declining or saying it doesn't know the audit. Reported per model.
- **Human check.** Dropped by Amendment 3.
- **Claim.** "Metadata-conditioned reproduction is common across published audits" only if the corpus test passes for both models after Holm. Otherwise the corpus is reported as no evidence of a general effect, and Kubernetes 2019 stays a case study.

**Amendment 3 (Saturday Dec 5, 2026, evening Pacific). Committed before `analysis.py` or `corpus_analysis.py` had been run on any real output and before any corpus output was opened.** The run scripts print a line per call to the console; no recall, gap or test had been computed. Two changes, zero extra model calls.

1. **Corpus analysis fixed.** Amendment 2 used d = mean T minus the higher of mean F and mean B2. With 3 noisy runs per condition, taking the higher of two baseline averages pushes d down even when all three prompts perform the same, which breaks the symmetry the sign-flip test needs. Replaced with:
   - Two gaps per audit and model: T minus F, and T minus B2.
   - Corpus estimate: the mean of each gap across the 37 pre-cutoff audits, with a 95% interval from resampling whole projects (10,000 resamples).
   - Corpus test: a one-sided sign-flip test by project on each mean gap separately, 10,000 flips. A model passes only if both reject (p = the larger of the two). Holm across the 2 models. The breadth claim needs both models to pass.
   - Spread across audits (median, quartiles, range, and a figure with every audit) instead of per-audit calls. "X of 37 reproduced" is dropped: 3 runs per condition is too few to call single audits.
   - Sensitivity: the same means at match thresholds 0.5 and 0.8.
   - Scope: any broad result applies to these 37 sampled audits and the two Claude models tested.
   A simulation with all three prompts equal gave a false-positive rate of 0.3% at the 0.05 level (the test is conservative because both gaps must pass).
2. **No human check.** There is no coder available, so the human check (all tiers) is dropped. In its place:
   - Part 1 reports T minus F and T minus B2 separately, each with a bootstrap interval, as the headline. The primary test itself (two permutation tests, both must pass, Holm) is unchanged. The max-of-two gap is still computed but isn't the headline.
   - Claim rule items 2 and 3 are replaced by: both gaps stay positive at match thresholds 0.5 and 0.8 as well as 0.67.
   - The swap claim needs the swap test to pass after Holm, with no confirmed-match recompute.
   - Every Kubernetes 2019 match (model item next to the finding title) is written to `results/matched_pairs_k8s2019.csv` and released, so anyone can check them.
   - The paper's example box uses a fixed rule, not hand-picked rows: run 1 of each model, T and F, every match in finding-ID order.
   - A quick single-author spot check (`spotcheck.py`, about 10 to 15 minutes): 60 Kubernetes 2019 matches drawn by a fixed seeded rule (30 T, 15 F, 15 B2), shuffled, with model and condition hidden, each answered y or n. Reported as the share confirmed per condition with Wilson 95% intervals. It's a spot check, not a gate.
   - The metric is always called title-match recall. Beyond the spot check, match validity was not checked by a person; this is stated as a limitation. The same scorer is used for every condition, so scorer errors affect all conditions, but a model could word items closer to the titles under T, and that isn't ruled out.
