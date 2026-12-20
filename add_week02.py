#!/usr/bin/env python3
"""add_week06.py -- Week 6: MeTTa <-> Python interop via a host bridge."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent
F = {}

F["tools/check.py"] = r'''#!/usr/bin/env python3
"""The grader. Runs your sheet, compares the answers it prints.
Usage: python3 tools/check.py week01 [--day N] [--solution] [--root PATH]
Answers compared as a sorted multiset. probes_only days grade space state.
week06 gets a host-side Python bridge (register_atom + OperationAtom).
--solution grades the answer key (CI). It never unlocks your week.
"""
import argparse, json, sys, time
from pathlib import Path

def flat(m, src):
    out = m.run(src)
    return sorted(str(a) for interp in out for a in interp)

def bridge(m, week):
    if week == "week06":
        from hyperon import OperationAtom
        m.register_atom("py-inc", OperationAtom("py-inc", lambda x: x + 1))
        m.register_atom("py-add", OperationAtom("py-add", lambda a, b: a + b))
        m.register_atom("py-square", OperationAtom("py-square", lambda x: x * x))
        def _fib(n):
            a, b = 0, 1
            for _ in range(int(n)):
                a, b = b, a + b
            return a
        m.register_atom("py-fib", OperationAtom("py-fib", _fib))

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

    if args.week != "week01" and not args.solution:
        prev = "week%02d" % (int(args.week[4:]) - 1)
        ok = progress.get(prev, {}).get("day7-mastery") == "pass"
        if not ok:
            print(f"LOCKED: pass {prev} day7-mastery first. That is the Kumon contract.")
            sys.exit(2)

    selected = [days[args.day - 1]] if args.day else days
    from hyperon import MeTTa
    failed = []
    for day in selected:
        spec = checks["days"][day]
        fname = "solution.metta" if args.solution else "exercise.metta"
        src = (wdir / day / fname).read_text()
        m = MeTTa()
        bridge(m, args.week)
        got = flat(m, src)
        problems = []
        if not spec.get("probes_only"):
            want = sorted(spec.get("expect", []))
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
            n = len(spec.get("probes", [])) if spec.get("probes_only") else len(spec.get("expect", []))
            print(f"{day}: PASS ({n} checks)")
        if not args.solution:
            progress.setdefault(args.week, {})[day] = "fail" if problems else "pass"

    if not args.solution:
        progress.setdefault("_meta", {})["updated"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        progress_path.write_text(json.dumps(progress, indent=2))

    if failed:
        print("\nFix your sheet and run me again. Repeating until right is the method.")
        sys.exit(1)
    if not args.day and not args.solution and "day7-mastery" in selected:
        print(f"\n{args.week.upper()} COMPLETE. Next week unlocks when it exists. Well done.")

if __name__ == "__main__":
    main()
'''

F[".github/workflows/verify.yml"] = r'''name: verify
on: [push, pull_request]
jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install -r requirements.txt
      - run: python3 tools/doctor.py
      - run: python3 tools/check.py week01 --solution
      - run: python3 tools/check.py week02 --solution
      - run: python3 tools/check.py week03 --solution
      - run: python3 tools/check.py week04 --solution
      - run: python3 tools/check.py week05 --solution
      - run: python3 tools/check.py week06 --solution
      - run: python3 tools/prove_checker.py
'''

F["course/week06/README.md"] = r'''# Week 6 -- MeTTa meets Python

The host registers Python functions as atoms (py-inc, py-add, py-square,
py-fib). MeTTa calls them like any rule: !(py-inc 41). This is the bridge
that will later let MeTTa orchestrate real libraries (e.g. OpenQML).

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | call Python from MeTTa | day1-call |
| 2 | nest Python calls | day2-nest |
| 3 | MeTTa rules over Python results | day3-rule |
| 4 | Python recursion, exposed | day4-pyfib |
| 5 | mini-project: a MeTTa->Python pipeline | day5-pipeline |
| 6 | review | day6-review |
| 7 | mastery check (unlocks week 7) | day7-mastery |

Check one day:  python3 tools/check.py week06 --day 3
Check the week: python3 tools/check.py week06
'''

F["course/week06/checks.json"] = json.dumps({
    "week": "week06",
    "days": {
        "day1-call":     {"expect": ["42","5"]},
        "day2-nest":     {"expect": ["81","4"]},
        "day3-rule":     {"expect": ["12","20"]},
        "day4-pyfib":    {"expect": ["55","1"]},
        "day5-pipeline": {"expect": ["10","17","13"]},
        "day6-review":   {"expect": ["10","9","36","6","8"]},
        "day7-mastery":  {"expect": ["42","42","144","26","13","30"]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/week06/{folder}/"
    F[b+"README.md"] = readme; F[b+"exercise.metta"] = ex; F[b+"solution.metta"] = sol

day("day1-call",
r'''# Day 1 -- call Python

The host has registered py-inc (x+1) and py-add (a+b). Call them with !:
!(py-inc 41) answers 42. MeTTa asks; Python computes.

## Your turn
First call given. Write the second.
Then:  python3 tools/check.py week06 --day 1
''',
r'''; Day 1.
!(py-inc 41)

; 1) ask py-add of 2 and 3

''',
r'''; Day 1 key.
!(py-inc 41)
!(py-add 2 3)
''')

day("day2-nest",
r'''# Day 2 -- nest Python calls

Python calls nest like any MeTTa expression: !(py-inc (py-add 1 2))
computes 1+2=3 then +1=4. py-square squares its argument.

## Your turn
Write both queries.
Then:  python3 tools/check.py week06 --day 2
''',
r'''; Day 2.
; 1) py-square of 9

; 2) py-inc of (py-add 1 2)

''',
r'''; Day 2 key.
!(py-square 9)
!(py-inc (py-add 1 2))
''')

day("day3-rule",
r'''# Day 3 -- MeTTa rules over Python results

A MeTTa rule can call Python in its body: triple-plus squares x (Python)
then adds x (Python). The rule is MeTTa; the arithmetic is Python.

## Your turn
Write the rule and both queries.
Then:  python3 tools/check.py week06 --day 3
''',
r'''; Day 3.
; 1) teach triple-plus $x = py-add (py-square $x) $x

; 2) ask triple-plus of 3

; 3) ask triple-plus of 4

''',
r'''; Day 3 key.
(= (triple-plus $x) (py-add (py-square $x) $x))

!(triple-plus 3)
!(triple-plus 4)
''')

day("day4-pyfib",
r'''# Day 4 -- Python recursion, exposed

py-fib is an iterative Python fibonacci registered as an atom. Compare it
with your MeTTa fib from week 3: same answers, different engine.

## Your turn
Write both queries.
Then:  python3 tools/check.py week06 --day 4
''',
r'''; Day 4.
; 1) py-fib of 10

; 2) py-fib of 1

''',
r'''; Day 4 key.
!(py-fib 10)
!(py-fib 1)
''')

day("day5-pipeline",
r'''# Day 5 -- mini-project: a pipeline

pipeline squares then increments, all in Python, wrapped by one MeTTa
rule. Then add two squares directly. MeTTa orchestrates; Python executes.

## Your turn
Write the rule and the three queries.
Then:  python3 tools/check.py week06 --day 5
''',
r'''; Day 5.
; 1) teach pipeline $x = py-inc (py-square $x)

; 2) ask pipeline of 3

; 3) ask pipeline of 4

; 4) py-add of (py-square 2) and (py-square 3)

''',
r'''; Day 5 key.
(= (pipeline $x) (py-inc (py-square $x)))

!(pipeline 3)
!(pipeline 4)
!(py-add (py-square 2) (py-square 3))
''')

day("day6-review",
r'''# Day 6 -- review

Mixed Python calls and one MeTTa rule. No hints.

## Your turn
Then:  python3 tools/check.py week06 --day 6
''',
r'''; Day 6.
(= (triple-plus $x) (py-add (py-square $x) $x))

; 1) py-inc of 9

; 2) py-add of 4 and 5

; 3) py-square of 6

; 4) triple-plus of 2

; 5) py-fib of 6

''',
r'''; Day 6 key.
(= (triple-plus $x) (py-add (py-square $x) $x))

!(py-inc 9)
!(py-add 4 5)
!(py-square 6)
!(triple-plus 2)
!(py-fib 6)
''')

day("day7-mastery",
r'''# Day 7 -- mastery check

Everything from week 6. All green unlocks week 7.

## Your turn
Then:  python3 tools/check.py week06 --day 7
''',
r'''; Day 7.
(= (triple-plus $x) (py-add (py-square $x) $x))
(= (pipeline $x) (py-inc (py-square $x)))

; 1) py-inc of 41

; 2) py-add of 19 and 23

; 3) py-square of 12

; 4) pipeline of 5

; 5) py-fib of 7

; 6) triple-plus of 5

''',
r'''; Day 7 key.
(= (triple-plus $x) (py-add (py-square $x) $x))
(= (pipeline $x) (py-inc (py-square $x)))

!(py-inc 41)
!(py-add 19 23)
!(py-square 12)
!(pipeline 5)
!(py-fib 7)
!(triple-plus 5)
''')

def main():
    for rel, c in F.items():
        p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c)
    rp = R / "ROADMAP.md"
    if rp.exists():
        rp.write_text(rp.read_text().replace(
            "Weeks 1-5 are authored; CI proves each key on every push.",
            "Weeks 1-6 are authored; CI proves each key on every push."))
    print(f"Added {len(F)} files (week 6 + bridge + CI).")
    print("Prove it:  python3 tools/check.py week06 --solution")

if __name__ == "__main__":
    main()