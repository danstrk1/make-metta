#!/usr/bin/env python3
"""Check the repo layout. Run: python3 tools/verify_structure.py"""
from pathlib import Path
R = Path(__file__).resolve().parent.parent
days = ["day1-atoms","day2-ask","day3-match","day4-rules",
        "day5-mini-project","day6-review","day7-mastery"]
exp = [".devcontainer/devcontainer.json",".github/workflows/verify.yml",
       ".gitignore","AWESOME.md","LICENSE","README.md","ROADMAP.md",
       "tools/doctor.py","tools/check.py","tools/prove_checker.py",
       "verify/ledger.md","course/week01/README.md","course/week01/checks.json"]
for d in days:
    exp += [f"course/week01/{d}/README.md", f"course/week01/{d}/exercise.metta",
            f"course/week01/{d}/solution.metta"]
missing = [f for f in exp if not (R/f).exists()]
dup = (R/"metta-from-zero").exists()
print("expected files:", len(exp))
print("MISSING:", missing if missing else "none")
print("leftover nested copy:", "YES (bad)" if dup else "no (good)")
print("STATUS:", "OK" if not missing and not dup else "NOT OK")