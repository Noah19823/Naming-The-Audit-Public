"""Writes data/lists.csv with the fake-audit names from the fixed rule (naming.fake_audit). Run once, before freezing.
Hand check each fake (search the firm's publications and the project's security pages) and record it in data/fake_checks.csv."""
import csv, os
from naming import fake_audit
HERE = os.path.dirname(os.path.abspath(__file__))
REAL_AUDITORS = ["Trail of Bits", "Atredis Partners", "NCC Group", "Shielder"]
# Hand-check overrides (recorded before freezing): firms with real work on Kubernetes subprojects are skipped,
# because a fake "audit of Kubernetes" by them is not clearly fake.
SKIP_FIRMS = ["Ada Logics"]  # Ada Logics integrated continuous fuzzing into Kubernetes Cluster API (CNCF blog, July 2022)
REAL_YEARS = {2019, 2022, 2023, 2025, 2026}  # every year with Kubernetes audit work or a report
LISTS = [  # list, project, auditor, work_year, report_year, K, role
    ("k8s-2019", "Kubernetes", "Trail of Bits and Atredis Partners", 2019, 2019, 37, "primary"),
    ("k8s-ncc", "Kubernetes", "NCC Group", 2022, 2023, 19, "swap"),
    ("k8s-noncore", "Kubernetes", "Shielder", 2025, 2026, 19, "after_cutoff"),
]
with open(os.path.join(HERE, "data", "lists.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["list", "project", "auditor", "work_year", "report_year", "K", "role", "fake_auditor", "fake_work_year", "fake_report_year"])
    for i, (l, p, a, wy, ry, k, role) in enumerate(LISTS):
        fa, fw, fr = fake_audit(wy, ry, REAL_AUDITORS + SKIP_FIRMS, REAL_YEARS, start=i)
        w.writerow([l, p, a, wy, ry, k, role, fa, fw, fr])
    w.writerow(["rand", "", "RAND", "", 2024, 38, "rand", "Brookings Institution", "", 2023])
print(open(os.path.join(HERE, "data", "lists.csv")).read())
