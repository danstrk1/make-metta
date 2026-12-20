#!/usr/bin/env python3
"""add_week11.py -- Week 11: read the engine by reproducing interpreter behaviors."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent
F = {}

F["tools/check.py"] = r'''#!/usr/bin/env python3
"""The grader. Runs your sheet, compares the answers it prints.
Usage: python3 tools/check.py week01 [--day N] [--solution] [--root PATH]
Answers compared as a sorted multiset. probes_only days grade space state.
week06/07/08/11 get a host-side Python bridge (register_atom + OperationAtom).
--solution grades the answer key (CI). It never unlocks your week.
"""
import argparse, json, sys, time
from pathlib import Path

def flat(m, src):
    out = m.run(src)
    return sorted(str(a) for interp in out for a in interp)

def bridge(m, week):
    from hyperon import OperationAtom
    if week in ("week06", "week11"):
        m.register_atom("py-inc", OperationAtom("py-inc", lambda x: x + 1))
        m.register_atom("py-add", OperationAtom("py-add", lambda a, b: a + b))
        m.register_atom("py-square", OperationAtom("py-square", lambda x: x * x))
        def _fib(n):
            a, b = 0, 1
            for _ in range(int(n)):
                a, b = b, a + b
            return a
        m.register_atom("py-fib", OperationAtom("py-fib", _fib))
    if week in ("week07", "week08"):
        m.register_atom("qml-bell-00", OperationAtom("qml-bell-00", lambda name: 0.5))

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
      - run: python3 tools/check.py week07 --solution
      - run: python3 tools/check.py week08 --solution
      - run: python3 tools/check.py week09 --solution
      - run: python3 tools/check.py week10 --solution
      - run: python3 tools/check.py week11 --solution
      - run: python3 tools/prove_checker.py
'''

F["course/week11/README.md"] = r'''# Week 11 -- Under the hood: read the engine

The interpreter's own test suite drives MeTTa().run(...) and asserts the
result -- exactly the shape of our check.py. This week you reproduce core
interpreter behaviors as your own tests. Read alongside:
https://github.com/trueagi-io/hyperon-experimental (its Python test suite).
These exercises are MODELED ON that suite's shape, not verbatim copies.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | how match binds variables | day1-matchbind |
| 2 | how grounded ops reduce (and when they don't) | day2-grounded |
| 3 | how types are read | day3-types |
| 4 | how non-determinism spreads | day4-nondet |
| 5 | mini-project: your own interpreter test file | day5-selftest |
| 6 | review | day6-review |
| 7 | mastery check (unlocks week 12) | day7-mastery |

Check one day:  python3 tools/check.py week11 --day 3
Check the week: python3 tools/check.py week11
'''

F["course/week11/checks.json"] = json.dumps({
    "week": "week11",
    "days": {
        "day1-matchbind": {"expect": ["pass","pass"]},
        "day2-grounded":  {"expect": ["pass","(py-inc bell)"]},
        "day3-types":     {"expect": ["pass","pass","pass"]},
        "day4-nondet":    {"expect": ["pass","a","b"]},
        "day5-selftest":  {"expect": ["pass","pass","pass","pass"]},
        "day6-review":    {"expect": ["pass","pass","(py-inc bell)","a","b"]},
        "day7-mastery":   {"expect": ["pass","pass","pass","pass","(py-inc bell)"]},
    }
}, indent=2) + "\n"

CHECK = "(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))\n"

def day(folder, readme, ex, sol):
    b = f"course/week11/{folder}/"
    F[b+"README.md"] = readme; F[b+"exercise.metta"] = ex; F[b+"solution.metta"] = sol

day("day1-matchbind",
r'''# Day 1 -- how match binds

match replaces template holes with the bindings it found. Assert both
directions: food of amina, and person who likes mango. Self-test them.

## Your turn
check and fact given. Write the two self-tests.
Then:  python3 tools/check.py week11 --day 1
''',
r'''; Day 1.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(likes amina mango)

; 1) check the match for amina's food equals mango

; 2) check the match for who likes mango equals amina

''',
CHECK + "(likes amina mango)\n\n!(check (match &self (likes amina $f) $f) mango)\n!(check (match &self (likes $p mango) $p) amina)\n")

day("day2-grounded",
r'''# Day 2 -- how grounded ops reduce

A grounded op runs only with grounded args. (py-inc 41) reduces to 42;
(py-inc bell) with a bare SYMBOL stays unevaluated. Assert both: the pass
and the literal unevaluated expression. This is interpreter behavior.

## Your turn
check given. Write the two queries.
Then:  python3 tools/check.py week11 --day 2
''',
r'''; Day 2.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))

; 1) check that py-inc of 41 equals 42

; 2) ask py-inc of the bare symbol bell (watch it stay unevaluated)

''',
CHECK + "\n!(check (py-inc 41) 42)\n!(py-inc bell)\n")

day("day3-types",
r'''# Day 3 -- how types are read

get-metatype names the atom kind; get-type reads a : assertion. Self-test
Grounded for a number, Fruit for an asserted symbol, Expression for a list.

## Your turn
check and assertion given. Write the three self-tests.
Then:  python3 tools/check.py week11 --day 3
''',
r'''; Day 3.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(: mango Fruit)

; 1) check get-metatype of 5 = Grounded

; 2) check get-type of mango = Fruit

; 3) check get-metatype of (a b) = Expression

''',
CHECK + "(: mango Fruit)\n\n!(check (get-metatype 5) Grounded)\n!(check (get-type mango) Fruit)\n!(check (get-metatype (a b)) Expression)\n")

day("day4-nondet",
r'''# Day 4 -- how non-determinism spreads

superpose turns a list into separate answers. Self-test a size, then
spread a list and watch two answers come back.

## Your turn
check given. Write the self-test and the superpose.
Then:  python3 tools/check.py week11 --day 4
''',
r'''; Day 4.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))

; 1) check size-atom of (a b) = 2

; 2) superpose the list (a b)

''',
CHECK + "\n!(check (size-atom (a b)) 2)\n!(superpose (a b))\n")

day("day5-selftest",
r'''# Day 5 -- mini-project: your own interpreter test file

Combine four behaviors into one self-testing file, the way the engine's
suite does: a match, a recursion, a type read, a grounded call.

## Your turn
Everything given except the four self-tests. Write them.
Then:  python3 tools/check.py week11 --day 5
''',
r'''; Day 5.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(likes amina mango)
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))
(: mango Fruit)

; 1) check the match for amina's food = mango

; 2) check fac 5 = 120

; 3) check get-type of mango = Fruit

; 4) check py-inc 41 = 42

''',
CHECK + "(likes amina mango)\n(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))\n(: mango Fruit)\n\n"
"!(check (match &self (likes amina $f) $f) mango)\n!(check (fac 5) 120)\n!(check (get-type mango) Fruit)\n!(check (py-inc 41) 42)\n")

day("day6-review",
r'''# Day 6 -- review

Two self-tests, the unevaluated grounded call, and a spread. No hints.

## Your turn
Then:  python3 tools/check.py week11 --day 6
''',
r'''; Day 6.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(likes amina mango)
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))

; 1) check the match for amina's food = mango

; 2) check fac 4 = 24

; 3) py-inc of bare bell

; 4) superpose (a b)

''',
CHECK + "(likes amina mango)\n(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))\n\n"
"!(check (match &self (likes amina $f) $f) mango)\n!(check (fac 4) 24)\n!(py-inc bell)\n!(superpose (a b))\n")

day("day7-mastery",
r'''# Day 7 -- mastery check

Four self-tests plus the unevaluated grounded call. All green unlocks the
week-12 capstone.

## Your turn
Then:  python3 tools/check.py week11 --day 7
''',
r'''; Day 7.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(likes amina mango)
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))
(: mango Fruit)

; 1) check fac 6 = 720

; 2) check get-metatype of mango = Symbol

; 3) check the match for who likes mango = amina

; 4) check py-inc 9 = 10

; 5) py-inc of bare bell

''',
CHECK + "(likes amina mango)\n(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))\n(: mango Fruit)\n\n"
"!(check (fac 6) 720)\n!(check (get-metatype mango) Symbol)\n!(check (match &self (likes $p mango) $p) amina)\n!(check (py-inc 9) 10)\n!(py-inc bell)\n")

def main():
    for rel, c in F.items():
        p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c)
    rp = R / "ROADMAP.md"
    if rp.exists():
        rp.write_text(rp.read_text().replace(
            "Weeks 1-10 are authored; CI proves each key on every push.",
            "Weeks 1-11 are authored; CI proves each key on every push."))
    print(f"Added {len(F)} files (week 11 + bridge + CI).")
    print("Prove it:  python3 tools/check.py week11 --solution")

if __name__ == "__main__":
    main()