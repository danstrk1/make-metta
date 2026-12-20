#!/usr/bin/env python3
"""make_metta_repo.py -- generates the course into the CURRENT repo root. Run once."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent   # write into the repo root, no subfolder
FILES = {}

FILES["README.md"] = r'''# MeTTa from Zero

Awesome MeTTa resources + a Kumon-style course that takes a total beginner
(a curious Grade 12 student is our reader) to writing real MeTTa programs.
MeTTa is the language of OpenCog Hyperon: programs are facts and rules,
and running them means finding patterns and rewriting them.

- Resources: [AWESOME.md](AWESOME.md)
- The 12-week map: [ROADMAP.md](ROADMAP.md)
- Week 1 starts here: [course/week01](course/week01/README.md)

## Quickstart (GitHub Codespaces)

Open this repo in a Codespace, then REBUILD the container so it uses our
.devcontainer (Python 3.11). hyperon ships prebuilt wheels only for Python
3.8-3.12; on a newer Python pip says 'from versions: none'. The rebuild
installs MeTTa for you. Then, from the repo root:

    python3 tools/doctor.py                 # is MeTTa ready?
    python3 tools/check.py week01 --day 1   # grade day 1

Open course/week01/day1-atoms/README.md and do the sheet.

## The Kumon contract (the rules of this course)

1. One small sheet a day. 15-25 minutes. No skipping ahead.
2. Run the checker. If it says FAIL, fix your sheet and run it again.
   Repeating until it is right is the method, not a punishment.
3. Day 6 is review. Day 7 is the mastery check. All green unlocks next week.
   The checker enforces this, not your willpower.
4. Your progress lives in progress.json on your machine. It is not committed.
5. Answers are in solution.metta. Try first. Peek only after two honest
   attempts, then redo the sheet from blank the next day.

## Proof, not promises

This repo checks itself. On every push, CI:
- runs tools/doctor.py (interpreter alive, answers sane),
- grades the answer key (tools/check.py week01 --solution),
- plants a wrong answer and requires the grader to FAIL
  (tools/prove_checker.py). A grader that cannot fail is not trusted.

The trail lands in verify/ledger.md. What is not claimed: the grader
compares the answers your sheet prints; it does not judge style.

## Repo map

    course/week01/dayN-name/   README.md (lesson) + exercise.metta + solution.metta
    course/week01/checks.json  the expected answers, written by hand from the lesson
    tools/                     doctor.py, check.py, prove_checker.py
    AWESOME.md  ROADMAP.md  verify/

Original exercises. We link to other people's courses, we do not copy them.
MIT license.
'''

FILES["AWESOME.md"] = r'''# Awesome MeTTa

Curated resources for developers who want to code in MeTTa, the language of
OpenCog Hyperon. Like awesome-embedded-rust, but for MeTTa. Every link was
checked when added. Licenses noted where known. PRs welcome: link, don't copy.

## Start here
- [metta-lang.dev](https://metta-lang.dev) -- the official MeTTa site.
- [trueagi-io/hyperon-experimental](https://github.com/trueagi-io/hyperon-experimental) -- the interpreter (Rust + Python). Its Python test suite is full of small .metta programs: reading tests is an underrated way to learn.

## Courses and daily drills
- [course/](course/week01/README.md) -- this repo. Kumon-style, gated, plain English.
- [chapi1420/metta_learning](https://github.com/chapi1420/metta_learning) (MIT) -- 9 day-by-day topics: match, recursion, types, a binary search tree.
- [MesTTo/MeTTa-Examples](https://github.com/MesTTo/MeTTa-Examples) (Apache-2.0) -- 361 self-testing programs in 22 chapters. Each file uses only what earlier files taught. [Reading guide](https://mestto.github.io/MeTTa/guide/getting-started).
- [BGI-Foundry/metta-examples](https://github.com/BGI-Foundry/metta-examples) (MIT, formerly trueagi-io/metta-examples) -- sudoku, logic puzzles, fizzbuzz, SICP, calling Python from MeTTa. Its README warns examples may not be maintained: read, run, expect some dust.

## Other implementations (same language, different engines)
- [trueagi-io/PeTTa](https://github.com/trueagi-io/PeTTa) -- MeTTa compiled to Prolog.
- [trueagi-io/metta-wam](https://github.com/trueagi-io/metta-wam) -- MeTTaLog, targets the Warren Abstract Machine.
- [trueagi-io/metta-morph](https://github.com/trueagi-io/metta-morph) -- macro-based MeTTa.

## Reasoning and applications
- [trueagi-io/chaining](https://github.com/trueagi-io/chaining) -- forward and backward chaining in MeTTa.
- [iCog-Labs-Dev/metta-moses](https://github.com/iCog-Labs-Dev/metta-moses) -- the MOSES optimizer in MeTTaLog.
- [F1R3FLY-io/MeTTaIL](https://github.com/F1R3FLY-io/MeTTaIL) -- a MeTTa intermediate language.

## Learn with a tutor
- [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) (Apache-2.0) -- personalized tutoring workspace. Recipe for this course: create a Knowledge Base that tracks this repo (glob course/**/*.md), make a Mastery Path named "MeTTa from zero", and paste your checker failures into Practice. The tutor then teaches from THIS course, not from generic web text.

## Community
- [TrueAGI](https://github.com/trueagi-io) -- the org behind Hyperon.
- [SingularityNET](https://github.com/singnet) -- the wider ecosystem.
'''

FILES["ROADMAP.md"] = r'''# The 12-week map

One week = 5 learning days + 1 review day + 1 mastery check.
You unlock week N+1 only when week N's mastery check is green.
Week 1 is built. The rest are promises with dates TBD -- we build them
one at a time, the same way: lesson, sheet, checker, planted-bug proof.

| Week | You learn | You can then |
| --- | --- | --- |
| 1 | atoms, !, match, = | write facts, ask questions, teach simple rules |
| 2 | many answers, collapse, add/remove atoms | handle non-determinism, grow the space at runtime |
| 3 | recursion, if, case, let | write rules that call themselves |
| 4 | types: (: ...), arrows, get-type | say what a thing IS, catch mistakes early |
| 5 | spaces beyond &self, imports, modules | organize a real program |
| 6 | MeTTa + Python | call Python from MeTTa and back |
| 7 | knowledge bases, graph walks | chain facts automatically (the day-5 dream) |
| 8 | the standard library, self-testing files | test your own code like the MesTTo corpus does |
| 9 | logic patterns, unification | think in relations, Prolog-style |
| 10 | chaining and a tiny planner | build a reasoner, not just queries |
| 11 | under the hood: hyperon-experimental | read the interpreter's own tests |
| 12 | capstone | ship your own self-testing MeTTa project |

After week 12: publish your project, add it to AWESOME.md, and (optional)
wire this course into DeepTutor as a Mastery Path.
'''

FILES["LICENSE"] = r'''MIT License

Copyright (c) 2026 MeTTa from Zero contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
'''

FILES[".gitignore"] = "progress.json\n__pycache__/\n*.pyc\n"

FILES[".devcontainer/devcontainer.json"] = r'''{
  "name": "MeTTa from Zero",
  "image": "mcr.microsoft.com/devcontainers/python:3.11",
  "postCreateCommand": "pip install hyperon && python3 tools/doctor.py",
  "customizations": {"vscode": {"extensions": ["ms-python.python"]}}
}
'''

FILES[".github/workflows/verify.yml"] = r'''name: verify
on: [push, pull_request]
jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install hyperon
      - run: python3 tools/doctor.py
      - run: python3 tools/check.py week01 --solution
      - run: python3 tools/prove_checker.py
'''

FILES["tools/doctor.py"] = r'''#!/usr/bin/env python3
"""Preflight: is this machine ready to learn MeTTa? Run me first."""
import shutil, sys

def fail(msg, fix):
    print(f"FAIL: {msg}\n  fix: {fix}")
    sys.exit(1)

v = sys.version_info
if not ((3, 8) <= (v.major, v.minor) <= (3, 12)):
    fail(f"Python {v.major}.{v.minor} is outside hyperon's prebuilt wheels (3.8-3.12).",
         "In Codespaces: Cmd/Ctrl+Shift+P -> 'Codespaces: Rebuild Container'. "
         "The .devcontainer pins Python 3.11 and installs hyperon for you. Then run me again.")
try:
    from hyperon import MeTTa
except ImportError:
    fail("hyperon is not installed", "pip install hyperon")

try:
    from importlib.metadata import version
    print("hyperon", version("hyperon"))
except Exception:
    print("hyperon (version unknown)")

def flat(src):
    out = MeTTa().run(src)
    return sorted(str(a) for interp in out for a in interp)

smokes = [
    ("arithmetic", "(fact a b)\n!(+ 1 2)", ["3"]),
    ("match", "(pet rex dog)\n!(match &self (pet rex $k) $k)", ["dog"]),
]
for name, src, want in smokes:
    got = flat(src)
    if got != want:
        fail(f"smoke '{name}' returned {got}, expected {want}",
             "open an issue with this output -- the runner's answer shape changed")
    print(f"smoke {name}: OK {got}")

cli = shutil.which("metta") or shutil.which("metta-py")
print("file runner:", cli if cli else "none found -- use tools/check.py, it uses the Python API")
print("READY. Start: python3 tools/check.py week01 --day 1")
'''

FILES["tools/check.py"] = r'''#!/usr/bin/env python3
"""The grader. Runs your sheet, compares the answers it prints.
Usage: python3 tools/check.py week01 [--day N] [--solution] [--root PATH]
Answers are compared as a sorted multiset: order does not matter in week 1.
--solution grades the answer key (CI does this). It never unlocks your week.
"""
import argparse, json, sys, time
from pathlib import Path

def flat(m, src):
    out = m.run(src)
    return sorted(str(a) for interp in out for a in interp)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("week")
    ap.add_argument("--day", type=int)
    ap.add_argument("--solution", action="store_true")
    ap.add_argument("--root")
    args = ap.parse_args()
    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    wdir = root / "course" / args.week
    checks = json.loads((wdir / "checks.json").read_text())
    days = sorted(checks["days"])
    if args.day is not None and not (1 <= args.day <= len(days)):
        print(f"--day must be 1..{len(days)}")
        sys.exit(2)

    progress_path = root / "progress.json"
    progress = json.loads(progress_path.read_text()) if progress_path.exists() else {}

    # Mastery gate: later weeks need week01 day7 green. The rule lives in code.
    if args.week != "week01":
        ok = progress.get("week01", {}).get("day7-mastery") == "pass"
        if not ok:
            print("LOCKED: pass week01 day7-mastery first. That is the Kumon contract.")
            sys.exit(2)

    selected = [days[args.day - 1]] if args.day else days
    from hyperon import MeTTa
    failed = []
    for day in selected:
        spec = checks["days"][day]
        fname = "solution.metta" if args.solution else "exercise.metta"
        src = (wdir / day / fname).read_text()
        m = MeTTa()
        got = flat(m, src)
        want = sorted(spec["expect"])
        problems = []
        if got != want:
            problems.append(f"answers: expected {want}, got {got}")
        for probe in spec.get("probes", []):
            pgot = flat(m, probe["q"])
            if pgot != sorted(probe["expect"]):
                problems.append(f"probe {probe['q']}: expected {sorted(probe['expect'])}, got {pgot}")
        if problems:
            failed.append(day)
            print(f"{day}: FAIL")
            for p in problems:
                print("   " + p)
        else:
            print(f"{day}: PASS ({len(want)} answers)")
        if not args.solution:
            progress.setdefault(args.week, {})[day] = "fail" if problems else "pass"

    if not args.solution:
        progress.setdefault("_meta", {})["updated"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        progress_path.write_text(json.dumps(progress, indent=2))

    if failed:
        print("\nFix your sheet and run me again. Repeating until right is the method.")
        sys.exit(1)
    if not args.day and not args.solution and "day7-mastery" in selected:
        print("\nWEEK 1 COMPLETE. Week 2 is unlocked when it exists. Well done.")

if __name__ == "__main__":
    main()
'''

FILES["tools/prove_checker.py"] = r'''#!/usr/bin/env python3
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
'''

FILES["verify/ledger.md"] = "# Verification ledger\n\nFilled by tools/prove_checker.py on your machine and in CI.\nNo entries yet: the first real run happens in your Codespace.\n"

FILES["course/week01/README.md"] = r'''# Week 1 -- Everything is an atom

One idea a day. Do the sheet, run the checker, fix until green.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | atoms: words, numbers, (lists of things) | day1-atoms |
| 2 | ! means "work this out" | day2-ask |
| 3 | match: find facts by shape, $x is a hole | day3-match |
| 4 | = teaches the machine a rule | day4-rules |
| 5 | mini-project: a pet club that answers questions | day5-mini-project |
| 6 | review: redo what you missed | day6-review |
| 7 | mastery check: all green unlocks week 2 | day7-mastery |

Check one day:  python3 tools/check.py week01 --day 3
Check the week: python3 tools/check.py week01
'''

FILES["course/week01/checks.json"] = json.dumps({
    "week": "week01",
    "days": {
        "day1-atoms": {"expect": ["42", "42"], "probes": [
            {"q": "!(match &self (likes amina $f) $f)", "expect": ["banana", "mango"]},
            {"q": "!(match &self (likes joseph $f) $f)", "expect": ["chapati"]}]},
        "day2-ask": {"expect": ["5", "6", "42", "12", "25"]},
        "day3-match": {"expect": ["blue", "green", "blood"]},
        "day4-rules": {"expect": ["42", "100", "42"]},
        "day5-mini-project": {"expect": ["dog", "woof", "meow"]},
        "day6-review": {"expect": ["15", "12", "orange", "27", "sunset"]},
        "day7-mastery": {"expect": ["42", "35", "friday", "81", "144", "cat"], "probes": [
            {"q": "!(match &self (pet nala $k) $k)", "expect": ["cat"]}]},
    }
}, indent=2) + "\n"

def day(folder, readme, exercise, solution):
    base = f"course/week01/{folder}/"
    FILES[base + "README.md"] = readme
    FILES[base + "exercise.metta"] = exercise
    FILES[base + "solution.metta"] = solution

day("day1-atoms",
r'''# Day 1 -- Atoms

In MeTTa everything is an atom. A word is an atom: mango. A number is an
atom: 42. Things in brackets make one bigger atom: (likes amina mango).
Read that as "amina likes mango". A line starting with ; is a comment.

A bare line like (likes amina mango) tells the machine a fact. It remembers it.
A line starting with ! asks the machine to work something out. Try !(+ 40 2).

## Your turn
Open exercise.metta. Two facts are missing. Write them under the comments.
Then run:  python3 tools/check.py week01 --day 1
''',
r'''; Day 1. Write the two missing facts. A fact is (likes person food).
(likes amina mango)

; 1) amina also likes banana

; 2) joseph likes chapati

; These two ! lines are done for you. They both answer 42.
!(+ 40 2)
!(+ 2 (* 2 20))
''',
r'''; Day 1 answer key.
(likes amina mango)
(likes amina banana)
(likes joseph chapati)

!(+ 40 2)
!(+ 2 (* 2 20))
''')

day("day2-ask",
r'''# Day 2 -- ! means "work this out"

! is how you ask. (+ 2 3) on its own is just data. !(+ 2 3) is a question,
and the machine answers 5. The operator comes first: (+ 2 3), (* 6 7).
Questions can nest: !(* 4 (+ 1 2)) asks "4 times (1 plus 2)".

## Your turn
Write the five ! lines in exercise.metta. Question 1 is done for you.
Then run:  python3 tools/check.py week01 --day 2
''',
r'''; Day 2. Write one ! line per question.
; 1) two plus three
!(+ 2 3)
; 2) ten minus four

; 3) six times seven

; 4) four times (one plus two)

; 5) (three times three) plus (four times four)

''',
r'''; Day 2 answer key.
!(+ 2 3)
!(- 10 4)
!(* 6 7)
!(* 4 (+ 1 2))
!(+ (* 3 3) (* 4 4))
''')

day("day3-match",
r'''# Day 3 -- Find facts with match

The machine keeps your facts in a space called &self. match looks for facts
that fit a shape. $c is a hole: "anything, and call it c".

    !(match &self (color sky $c) $c)

means: find (color sky something), and answer with that something.
The last part says what to answer. Holes can go anywhere:
(match &self (color $thing red) $thing) asks "what is red?"

## Your turn
The facts are written. Write the three questions in exercise.metta.
Then run:  python3 tools/check.py week01 --day 3
''',
r'''; Day 3. The facts:
(color sky blue)
(color grass green)
(color blood red)

; 1) what color is the sky? (use $c)

; 2) what color is grass?

; 3) what thing is red? (put the hole in a different place)

''',
r'''; Day 3 answer key.
(color sky blue)
(color grass green)
(color blood red)

!(match &self (color sky $c) $c)
!(match &self (color grass $c) $c)
!(match &self (color $thing red) $thing)
''')

day("day4-rules",
r'''# Day 4 -- Teach a rule with =

Facts are things that are true. Rules are how to work things out.
= teaches a rule:

    (= (double $x) (* 2 $x))

Read: "to work out (double anything), compute 2 times that thing."
Now !(double 21) answers 42. Rules can take two holes:
(= (plus $a $b) (+ $a $b)). This is how programs grow: one small rule at a time.

## Your turn
double is taught for you. Write the plus rule and the missing questions.
Then run:  python3 tools/check.py week01 --day 4
''',
r'''; Day 4.
(= (double $x) (* 2 $x))
!(double 21)

; 1) ask double of 50

; 2) teach plus: (plus $a $b) works out a + b

; 3) ask plus of 19 and 23

''',
r'''; Day 4 answer key.
(= (double $x) (* 2 $x))
(= (plus $a $b) (+ $a $b))

!(double 21)
!(double 50)
!(plus 19 23)
''')

day("day5-mini-project",
r'''# Day 5 -- Mini-project: the pet club

Combine the week. Facts about pets, facts about sounds, and one rule
that looks things up (this is the match-inside-a-rule pattern from the
MesTTo corpus, chapter 4):

    (= (sound-of $kind) (match &self (sound $kind $s) $s))

To find what Rex says, you chain two facts BY HAND:
first ask what kind Rex is, then ask what that kind says.
Next week the machine learns to chain on its own. Today, you are the reasoner.

## Your turn
Facts and the rule are given. Write the three questions.
Then run:  python3 tools/check.py week01 --day 5
''',
r'''; Day 5. The pet club knows:
(pet rex dog)
(pet whitie cat)
(sound dog woof)
(sound cat meow)

(= (sound-of $kind) (match &self (sound $kind $s) $s))

; 1) what kind of animal is rex? (match the pet fact)

; 2) what does a dog say? (use sound-of)

; 3) what does a cat say?

''',
r'''; Day 5 answer key.
(pet rex dog)
(pet whitie cat)
(sound dog woof)
(sound cat meow)

(= (sound-of $kind) (match &self (sound $kind $s) $s))

!(match &self (pet rex $kind) $kind)
!(sound-of dog)
!(sound-of cat)
''')

day("day6-review",
r'''# Day 6 -- Review

Kumon rule: you review what you missed. Look at your checker output from
days 1-5. Any FAIL? Redo that day's sheet first. Then do this mixed sheet
with NO hints. Everything here was taught this week.

## Your turn
Six questions, nothing given. Then run:  python3 tools/check.py week01 --day 6
''',
r'''; Day 6. No hints today.
; 1) seven plus eight

; 2) three times (two plus two)

; 3) tell the machine: the sunset is orange (a color fact)

; 4) ask: what color is the sunset?

; 5) teach triple, then ask triple of 9

; 6) ask: what thing is orange?

''',
r'''; Day 6 answer key.
!(+ 7 8)
!(* 3 (+ 2 2))
(color sunset orange)
!(match &self (color sunset $c) $c)
(= (triple $x) (* 3 $x))
!(triple 9)
!(match &self (color $thing orange) $thing)
''')

day("day7-mastery",
r'''# Day 7 -- Mastery check

Eight questions. Everything from week 1, no hints, no peeking.
All green unlocks week 2. If you fail, the checker tells you what missed.
Review that day, then try again tomorrow. That is the contract.

## Your turn
Then run:  python3 tools/check.py week01 --day 7
''',
r'''; Day 7. Mastery check. You know all of this.
; 1) twelve plus thirty

; 2) five times (ten minus three)

; 3) tell the machine: school likes friday (a likes fact)

; 4) ask: what day does school like?

; 5) teach square (a number times itself)

; 6) ask square of 9

; 7) ask square of 12

; 8) tell the machine nala is a cat (a pet fact), then ask what kind nala is

''',
r'''; Day 7 answer key.
!(+ 12 30)
!(* 5 (- 10 3))
(likes school friday)
!(match &self (likes school $day) $day)
(= (square $x) (* $x $x))
!(square 9)
!(square 12)
(pet nala cat)
!(match &self (pet nala $kind) $kind)
''')

def main():
    for rel, content in FILES.items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content)
    print(f"Created {len(FILES)} files in {ROOT}")
    print("Next: rebuild the container (Python 3.11), then:")
    print("  python3 tools/doctor.py")
    print("  python3 tools/check.py week01 --solution   # prove the key")
    print("  python3 tools/prove_checker.py             # prove the grader")
    print("  python3 tools/check.py week01 --day 1      # start learning")

if __name__ == "__main__":
    main()