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

def grade_examples():
    r = subprocess.run([sys.executable, str(tmp / "tools" / "check.py"),
                        "week01", "--day", "1", "--examples", "--root", str(tmp)],
                       capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()

def grade_vocabulary():
    r = subprocess.run([sys.executable, str(tmp / "tools" / "check_vocabulary.py"),
                        "week01", "--root", str(tmp)],
                       capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()

base_rc, base_out = grade()
key = tmp / "course" / "week01" / "day2-ask" / "solution.metta"
original = key.read_text()
key.write_text(original.replace("!(+ 2 3)", "!(+ 2 4)"))  # the planted bug
bug_rc, bug_out = grade()
key.write_text(original)
fix_rc, _ = grade()

examples_base_rc, examples_base_out = grade_examples()
example = tmp / "course" / "week01" / "day1-atoms" / "example1.metta"
example_original = example.read_text()
example.write_text(example_original.replace("!(+ 40 2)", "!(+ 40 3)"))
examples_bug_rc, examples_bug_out = grade_examples()
example.write_text(example_original)
examples_fix_rc, _ = grade_examples()

unlisted_example = tmp / "course" / "week01" / "day1-atoms" / "example4.metta"
unlisted_example.write_text("!(+ 1 1)\n")
unlisted_example_rc, unlisted_example_out = grade_examples()
unlisted_example.unlink()

vocabulary_base_rc, vocabulary_base_out = grade_vocabulary()
vocabulary_file = tmp / "course" / "week01" / "day2-ask" / "example2.metta"
vocabulary_original = vocabulary_file.read_text()
vocabulary_file.write_text(vocabulary_original + "\n!(match &self (color sky $c) $c)\n")
vocabulary_bug_rc, vocabulary_bug_out = grade_vocabulary()
vocabulary_file.write_text(vocabulary_original)
vocabulary_fix_rc, _ = grade_vocabulary()

fence = chr(96) * 3
lines = [
    "", f"## {time.strftime('%Y-%m-%dT%H:%M:%S')} (local run)",
    f"- baseline day2 key: rc={base_rc}",
    fence, base_out, fence,
    "- planted bug: !(+ 2 3) changed to !(+ 2 4) in day2-ask/solution.metta",
    f"- grader on planted bug: rc={bug_rc} (must be nonzero)",
    fence, bug_out, fence,
    f"- restored key: rc={fix_rc}",
    f"- baseline day1 examples: rc={examples_base_rc}",
    fence, examples_base_out, fence,
    "- planted bug: example1.metta changed from !(+ 40 2) to !(+ 40 3)",
    f"- grader on planted example bug: rc={examples_bug_rc} (must be nonzero)",
    fence, examples_bug_out, fence,
    f"- restored examples: rc={examples_fix_rc}",
    "- planted manifest bug: unlisted example4.metta added",
    f"- examples grader on unlisted file: rc={unlisted_example_rc} (must be nonzero)",
    fence, unlisted_example_out, fence,
    f"- baseline vocabulary lint: rc={vocabulary_base_rc}",
    fence, vocabulary_base_out, fence,
    "- planted bounds bug: match added to day2-ask/example2.metta",
    f"- linter on out-of-bounds syntax: rc={vocabulary_bug_rc} (must be nonzero)",
    fence, vocabulary_bug_out, fence,
    f"- restored vocabulary: rc={vocabulary_fix_rc}",
]
ledger = root / "verify" / "ledger.md"
ledger.parent.mkdir(exist_ok=True)
if not ledger.exists():
    ledger.write_text("# Verification ledger\n\nReal outputs from prove_checker.py. A grader that cannot fail is not trusted.\n")
ledger.write_text(ledger.read_text() + "\n".join(lines) + "\n")
shutil.rmtree(tmp)

if (base_rc == 0 and bug_rc != 0 and fix_rc == 0 and
        examples_base_rc == 0 and examples_bug_rc != 0 and examples_fix_rc == 0 and
        unlisted_example_rc != 0 and vocabulary_base_rc == 0 and
        vocabulary_bug_rc != 0 and vocabulary_fix_rc == 0):
    print("PROVEN: grader catches key/example/manifest bugs and vocabulary drift; ledger updated.")
else:
        print("GRADER NOT TRUSTWORTHY: key=%d/%d/%d examples=%d/%d/%d unlisted=%d vocab=%d/%d/%d" %
          (base_rc, bug_rc, fix_rc, examples_base_rc, examples_bug_rc, examples_fix_rc,
           unlisted_example_rc, vocabulary_base_rc, vocabulary_bug_rc, vocabulary_fix_rc))
    sys.exit(1)
