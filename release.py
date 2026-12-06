"""Builds release/ for the public repo (only after the infohazard review and the organizers' answer on NCC text).
Verbatim finding titles are kept only where redistribution is cleared. NCC titles are withheld by default
(the report restricts copying portions); non-core data is withheld entirely until review clears it."""
import csv, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
CLEARED_TITLES = {"k8s-2019"}  # add "k8s-ncc" only if the organizers / NCC confirm it's allowed
WITHHELD_LISTS = {"k8s-noncore"}
LINKS = {"k8s-2019": "https://github.com/kubernetes/sig-security/tree/main/sig-security-external-audit/security-audit-2019/findings",
         "k8s-ncc": "https://www.nccgroup.com/media/nebmzkao/_ncc_group_cloudnativecomputingfoundation_e003660_report_v12.pdf",
         "k8s-noncore": "https://ostif.org/wp-content/uploads/2026/11/OSTIF-Kubernetes-Non-Core-Report-v1.2.pdf"}
out = os.path.join(HERE, "release"); os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "findings_public.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["list", "id", "report_id", "title", "source"])
    for r in csv.DictReader(open(os.path.join(HERE, "data", "findings.csv"))):
        if r["list"] in WITHHELD_LISTS:
            continue
        w.writerow([r["list"], r["id"], r["report_id"], r["title"] if r["list"] in CLEARED_TITLES else "(see source)", LINKS[r["list"]]])
for name in ("naming.py", "run.py", "analysis.py", "review.py", "PROTOCOL.md", "README.md"):
    shutil.copy(os.path.join(HERE, name), out)
print("release/ written. Model outputs and review files are NOT copied; add them by hand after review.")
