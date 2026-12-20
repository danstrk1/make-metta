#!/usr/bin/env python3
"""add_week08.py -- Week 8: self-testing programs + core-library tour.
collapse/imports/stdlib-modules move to the advanced track."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent
F = {}

F["tools/check.py"] = r'''#!/usr/bin/env python3
"""The grader. Runs your sheet, compares the answers it prints.
Usage: python3 tools/check.py week01 [--day N] [--solution] [--root PATH]
Answers compared as a sorted multiset. probes_only days grade space state.
week06/07/08 get a host-side Python bridge (register_atom + OperationAtom).
--solution grades the answer key (CI). It never unlocks your week.
"""
import argparse, json, sys, time
from pathlib import Path

def flat(m, src):
    out = m.run(src)
    return sorted(str(a) for interp in out for a in interp)

def bridge(m, week):
    from hyperon import OperationAtom
    if week == "week06":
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
      - run: python3 tools/prove_checker.py
'''

F["course/week08/README.md"] = r'''# Week 8 -- Self-testing programs

The MesTTo corpus's big idea: every file checks itself. You write a check
rule in pure MeTTa, then assert your own answers. A self-testing file says
pass when it is right and shows (mismatch got want) when it is wrong.
Plus a tour of the proven core library, and a self-test on the Bell bridge.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | write your own check rule | day1-check |
| 2 | check rules and matches | day2-checkmatch |
| 3 | core-library tour: size-atom, metatype, superpose | day3-tour |
| 4 | self-testing recursion | day4-checkrec |
| 5 | mini-project: a self-testing knowledge base | day5-selfkb |
| 6 | review (including a deliberate mismatch) | day6-review |
| 7 | mastery check (unlocks week 9) | day7-mastery |

Check one day:  python3 tools/check.py week08 --day 3
Check the week: python3 tools/check.py week08
'''

F["course/week08/checks.json"] = json.dumps({
    "week": "week08",
    "days": {
        "day1-check":      {"expect": ["pass","pass","(mismatch 1 2)"]},
        "day2-checkmatch": {"expect": ["pass","pass"]},
        "day3-tour":       {"expect": ["pass","pass","a","b"]},
        "day4-checkrec":   {"expect": ["pass","pass","pass"]},
        "day5-selfkb":     {"expect": ["pass","pass","pass"]},
        "day6-review":     {"expect": ["pass","pass","(mismatch 1 2)","pass"]},
        "day7-mastery":    {"expect": ["pass","pass","pass","pass","a","b"]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/week08/{folder}/"
    F[b+"README.md"] = readme; F[b+"exercise.metta"] = ex; F[b+"solution.metta"] = sol

CHECK = "(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))\n"

day("day1-check",
r'''# Day 1 -- your own check rule

(check a b) answers pass when a equals b, else (mismatch a b). This is a
self-test in pure MeTTa. A file that checks itself cannot silently rot.

## Your turn
check and the first test are given. Write the other two.
Then:  python3 tools/check.py week08 --day 1
''',
r'''; Day 1.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
!(check (+ 1 2) 3)

; 1) check that 5 equals 5

; 2) check that 1 equals 2 (watch it report the mismatch)

''',
CHECK + r'''
!(check (+ 1 2) 3)
!(check 5 5)
!(check 1 2)
''')

day("day2-checkmatch",
r'''# Day 2 -- check rules and matches

Self-test a rule: (check (double 21) 42). Self-test a match over a
single-fact space: (check (match ...) mango). Your tests read like claims.

## Your turn
check, double, the fact, and the first test are given. Write the match test.
Then:  python3 tools/check.py week08 --day 2
''',
r'''; Day 2.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(= (double $x) (* 2 $x))
(likes amina mango)
!(check (double 21) 42)

; 1) check that the match for amina's food equals mango

''',
CHECK + r'''(= (double $x) (* 2 $x))
(likes amina mango)

!(check (double 21) 42)
!(check (match &self (likes amina $f) $f) mango)
''')

day("day3-tour",
r'''# Day 3 -- core-library tour

size-atom counts an expression's children; get-metatype names an atom's
kind; superpose spreads a list. Self-test each, then spread a list.

## Your turn
check given. Write the two self-tests and the superpose.
Then:  python3 tools/check.py week08 --day 3
''',
r'''; Day 3.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))

; 1) check that size-atom of (a b c) equals 3

; 2) check that get-metatype of 5 equals Grounded

; 3) superpose the list (a b)

''',
CHECK + r'''
!(check (size-atom (a b c)) 3)
!(check (get-metatype 5) Grounded)
!(superpose (a b))
''')

day("day4-checkrec",
r'''# Day 4 -- self-testing recursion

Assert your recursive rules: fac 5 is 120, fac 0 is 1, fib 6 is 8. A
self-testing recursive file is how the corpus keeps 361 programs honest.

## Your turn
check, fac, fib given. Write the three self-tests.
Then:  python3 tools/check.py week08 --day 4
''',
r'''; Day 4.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))

; 1) check fac 5 = 120

; 2) check fac 0 = 1

; 3) check fib 6 = 8

''',
CHECK + r'''(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))

!(check (fac 5) 120)
!(check (fac 0) 1)
!(check (fib 6) 8)
''')

day("day5-selfkb",
r'''# Day 5 -- mini-project: a self-testing knowledge base

A KB plus rules plus self-tests, including the quantum bridge: check that
grandparent-of ann is tom, targets h is q0, and the Bell P(00) is 0.5.
Your knowledge base now certifies itself.

## Your turn
Everything given except the three self-tests. Write them.
Then:  python3 tools/check.py week08 --day 5
''',
r'''; Day 5.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(parent tom bob)
(parent bob ann)
(gate h q0)
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))
(= (targets $g) (match &self (gate $g $t) $t))

; 1) check grandparent-of ann = tom

; 2) check targets h = q0

; 3) check qml-bell-00 of "bell" = 0.5

''',
CHECK + r'''(parent tom bob)
(parent bob ann)
(gate h q0)
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))
(= (targets $g) (match &self (gate $g $t) $t))

!(check (grandparent-of ann) tom)
!(check (targets h) q0)
!(check (qml-bell-00 "bell") 0.5)
''')

day("day6-review",
r'''# Day 6 -- review

Self-test a rule, a recursion, a size; then a DELIBERATE mismatch to see
the failure report. A good self-testing file shows both outcomes.

## Your turn
Then:  python3 tools/check.py week08 --day 6
''',
r'''; Day 6.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(= (double $x) (* 2 $x))
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))

; 1) check double 5 = 10

; 2) check fac 4 = 24

; 3) check 1 = 2 (deliberate mismatch)

; 4) check size-atom of (a b) = 2

''',
CHECK + r'''(= (double $x) (* 2 $x))
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))

!(check (double 5) 10)
!(check (fac 4) 24)
!(check 1 2)
!(check (size-atom (a b)) 2)
''')

day("day7-mastery",
r'''# Day 7 -- mastery check

Self-test a rule, a recursion, a metatype, and the Bell bridge; then
superpose a list. All green unlocks week 9.

## Your turn
Then:  python3 tools/check.py week08 --day 7
''',
r'''; Day 7.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(= (double $x) (* 2 $x))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))

; 1) check double 6 = 12

; 2) check fib 7 = 13

; 3) check get-metatype of mango = Symbol

; 4) check qml-bell-00 of "bell" = 0.5

; 5) superpose the list (a b)

''',
CHECK + r'''(= (double $x) (* 2 $x))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))

!(check (double 6) 12)
!(check (fib 7) 13)
!(check (get-metatype mango) Symbol)
!(check (qml-bell-00 "bell") 0.5)
!(superpose (a b))
''')

def main():
    for rel, c in F.items():
        p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c)
    rp = R / "ROADMAP.md"
    if rp.exists():
        t = rp.read_text()
        t = t.replace("Weeks 1-7 are authored; CI proves each key on every push.",
                      "Weeks 1-8 are authored; CI proves each key on every push.")
        t = t.replace("| 8 | the standard library, imports/modules, collapse, self-testing files |",
                      "| 8 | self-testing files + a tour of the core library |")
        t = t.replace("(PLN, distributed atomspace, MORK, performance)",
                      "(PLN, collapse/imports/stdlib modules, distributed atomspace, MORK, performance)")
        rp.write_text(t)
    print(f"Added {len(F)} files (week 8 + bridge + CI; collapse to advanced track).")
    print("Prove it:  python3 tools/check.py week08 --solution")

if __name__ == "__main__":
    main()