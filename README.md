# Naming the Audit: code and data (v2 protocol)

The full design is in PROTOCOL.md and the project breakdown doc. Everything here runs with plain Python 3, plus matplotlib for the figures.

## Order of work
1. Set your API keys in the terminal (never in files).
2. Freeze: `git init` (first time only), then `git add -A && git commit -m "Freeze protocol v3"`.
3. Run: `python3 run.py plan`, then `python3 run.py run`. That's 408 calls, in shuffled order. If it crashes, rerun the same command.
4. Score: `python3 analysis.py`.
5. No human check (dropped in Amendment 3). `analysis.py` writes every Kubernetes 2019 match to `results/matched_pairs_k8s2019.csv`. Then `python3 spotcheck.py make`, fill `review/spotcheck.csv` with y or n (60 rows), and `python3 spotcheck.py score`.
6. Corpus (Amendment 2): `python3 corpus.py plan`, then `python3 corpus.py run --workers 8`, then `python3 corpus_analysis.py`.
7. Post hoc checks reported in the paper: `python3 posthoc_checks.py` (no model calls).
8. The paper is in `paper/Naming_the_Audit_FINAL_submission.pdf`.

## Files
| File | What it is |
| --- | --- |
| naming.py | Scorer (title overlap, maximum matching, generic and shared rules) and statistics |
| run.py | Prompts and the API runner. Logs model IDs, API version, settings, completion and refusal |
| analysis.py | Results table, primary test with Holm, bootstrap within condition, swap on unique findings, completeness check, specificity check, paste check, hardening-guide overlap, figures |
| review.py | Yes/no match check (not used: dropped in Amendment 3) |
| corpus.py, corpus_analysis.py | Audit corpus runner and analysis (Amendments 2 and 3) |
| release.py | Builds the public release: withholds NCC titles and non-core data unless cleared |
| posthoc_checks.py | Post hoc checks: Trail of Bits exclusion and first-20 rescoring (Sections 4.2 and 4.5) |
| run_fast.py | Same calls as run.py, several at a time (used for GPT's remaining calls) |
| spotcheck.py | 60-pair single-author spot check of scorer matches |
| second_coder.py | Two independent blind coders on 100 pairs (post hoc) |
| power_sim.py | Power simulation for the primary test and swap gate, with assumptions |
| make_lists.py | Generates the fake audits (already run) |
| pre_existing/ | Pilot tags from before the sprint (not used) |
| reports/ | The three audit report PDFs |

## Pre-existing vs sprint
Made before Dec 4 and labelled pre-existing: the pilot outputs and pilot tags, the older `recited/` kit, the findings titles, and the RAND list file. Everything in this folder apart from `pre_existing/` was written during the sprint.

## What this public copy leaves out
To respect report licences and the sprint's infohazard review, this repository does not include:
- the three audit report PDFs (sources: Kubernetes 2019 audit, https://github.com/kubernetes/sig-security/tree/main/sig-security-external-audit/security-audit-2019/findings ; NCC Group 2023 report, https://www.nccgroup.com/media/nebmzkao/_ncc_group_cloudnativecomputingfoundation_e003660_report_v12.pdf ; Shielder 2026 non-core report, https://ostif.org/wp-content/uploads/2026/11/OSTIF-Kubernetes-Non-Core-Report-v1.2.pdf),
- the NCC finding titles (replaced with "(see source report)" in `data/findings.csv`) and the Shielder non-core list (titles marked "(withheld)" in `data/noncore_disclosure.csv`),
- the two paste-check outputs that echo those lists.
Results for the NCC and non-core lists in `results/` were computed on the full data. Rerunning `analysis.py` on this copy reproduces the Kubernetes 2019, corpus and post hoc results; the NCC, non-core and swap numbers need the withheld titles.
