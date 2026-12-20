#!/usr/bin/env python3
"""100x discipline: a check must FAIL on a planted bug before it counts.
Copies the repo to a temp dir, breaks one answer in day2's key, and requires
the grader to catch it. Writes the real outputs to verify/ledger.md.
"""
import shutil, subprocess, sys, tempfile, time
from pathlib import Path

root = Path(__file__).resolve().parent.parent
tmp = Path(tempfile.mkdtemp(prefix="metta-proof-"))
shutil.copytree(root / "course", tmp / "course")
shutil.copytree(root / "tools", tmp / "tools")

def grade():
    r = subprocess.run([sys.executable, str(tmp / "tools" / "check.py"),
                        "week01", "--day", "2", "--solution", "--root", str(tmp)],
                       capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()

base_rc, base_out = grade()
key = tmp / "course" / "week01" / "day2-ask" / "solution.metta"
original = key.read_text()
key.write_text(original.replace("!(+ 2 3)", "!(+ 2 4)"))  # the planted bug
bug_rc, bug_out = grade()
key.write_text(original)
fix_rc, _ = grade()

fence = chr(96) * 3
lines = [
    "", f"## {time.strftime('%Y-%m-%dT%H:%M:%S')} (local run)",
    f"- baseline day2 key: rc={base_rc}",
    fence, base_out, fence,
    "- planted bug: !(+ 2 3) changed to !(+ 2 4) in day2-ask/solution.metta",
    f"- grader on planted bug: rc={bug_rc} (must be nonzero)",
    fence, bug_out, fence,
    f"- restored key: rc={fix_rc}",
]
ledger = root / "verify" / "ledger.md"
ledger.parent.mkdir(exist_ok=True)
if not ledger.exists():
    ledger.write_text("# Verification ledger\n\nReal outputs from prove_checker.py. A grader that cannot fail is not trusted.\n")
ledger.write_text(ledger.read_text() + "\n".join(lines) + "\n")
shutil.rmtree(tmp)

if base_rc == 0 and bug_rc != 0 and fix_rc == 0:
    print("PROVEN: grader passes the key, fails the planted bug, passes again. Ledger updated.")
else:
    print("GRADER NOT TRUSTWORTHY: baseline=%d planted=%d restored=%d" % (base_rc, bug_rc, fix_rc))
    sys.exit(1)
