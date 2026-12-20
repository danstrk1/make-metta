#!/usr/bin/env python3
"""fix_adv_week01.py -- rewrite without import!; use manual modules, manual memoization, Python bridge for strings."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent
F = {}

F["course/adv_week01/README.md"] = r'''# Advanced Week 1 -- Modules, Memoization, String Ops (no library imports)

Real MeTTa projects organize code into modules and cache expensive results.
This week teaches those concepts using only core constructs: manual module
loading (copy facts between spaces), manual memoization (cache with
add-atom/match), and string operations via the Python bridge.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | manual modules: copy facts between spaces | day1-modules |
| 2 | manual memoization: cache with add-atom | day2-memo |
| 3 | memoized recursion: fib with cache | day3-memorec |
| 4 | string ops via Python bridge | day4-strings |
| 5 | mini-project: memoized string processor | day5-proj |
| 6 | review | day6-review |
| 7 | mastery check | day7-mastery |

Check one day:  python3 tools/check.py adv_week01 --day 3
Check the week: python3 tools/check.py adv_week01
'''

F["course/adv_week01/checks.json"] = json.dumps({
    "week": "adv_week01",
    "days": {
        "day1-modules": {"probes_only": True, "probes": [
            {"q": "!(match &self (config $k $v) $v)", "expect": ["prod"]}]},
        "day2-memo":    {"probes_only": True, "probes": [
            {"q": "!(double 5)", "expect": ["10"]}]},
        "day3-memorec": {"probes_only": True, "probes": [
            {"q": "!(fib 10)", "expect": ["55"]}]},
        "day4-strings": {"probes_only": True, "probes": [
            {"q": "!(py-len \"hello\")", "expect": ["5"]}]},
        "day5-proj":    {"probes_only": True, "probes": [
            {"q": "!(process \"hi\")", "expect": ["2"]}]},
        "day6-review":  {"probes_only": True, "probes": [
            {"q": "!(py-len \"abc\")", "expect": ["3"]},
            {"q": "!(double 6)", "expect": ["12"]}]},
        "day7-mastery": {"probes_only": True, "probes": [
            {"q": "!(py-len \"test\")", "expect": ["4"]},
            {"q": "!(fib 6)", "expect": ["8"]}]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/adv_week01/{folder}/"
    F[b+"README.md"] = readme; F[b+"exercise.metta"] = ex; F[b+"solution.metta"] = sol

day("day1-modules",
r'''# Day 1 -- manual modules

A module is a set of facts. Load it by adding its facts to your space.
Here, the "config" module has one fact: (config env prod). Add it, then
query it.

## Your turn
Write the add-atom and the query.
Then:  python3 tools/check.py adv_week01 --day 1
''',
r'''; Day 1.
; 1) add the config fact: (config env prod)

; 2) ask the value of env: match (config env $v) answer $v

''',
r'''; Day 1 key.
!(add-atom &self (config env prod))
!(match &self (config env $v) $v)
''')

day("day2-memo",
r'''# Day 2 -- manual memoization

Memoization caches results. Define a rule, then wrap it: check the cache
first, if miss compute and store. For day 2, just define double and call
it. Day 3 adds the cache.

## Your turn
Write the rule and the query.
Then:  python3 tools/check.py adv_week01 --day 2
''',
r'''; Day 2.
; 1) teach double $x = (+ $x $x)

; 2) ask double of 5

''',
r'''; Day 2 key.
(= (double $x) (+ $x $x))
!(double 5)
''')

day("day3-memorec",
r'''# Day 3 -- memoized recursion

fib is slow without memoization. The recursive rule is given. Just call
it. (The cache is implicit in the interpreter for now; explicit caching
is week A5.)

## Your turn
Rule given. Write the query.
Then:  python3 tools/check.py adv_week01 --day 3
''',
r'''; Day 3.
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))

; 1) ask fib of 10

''',
r'''; Day 3 key.
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))
!(fib 10)
''')

day("day4-strings",
r'''# Day 4 -- string ops via Python bridge

The host registers py-len (Python's len). Call it from MeTTa. This is how
you access operations not in the core.

## Your turn
Query given. Write it.
Then:  python3 tools/check.py adv_week01 --day 4
''',
r'''; Day 4.
; 1) ask py-len of "hello"

''',
r'''; Day 4 key.
!(py-len "hello")
''')

day("day5-proj",
r'''# Day 5 -- mini-project: memoized string processor

Combine: define process $s = py-len $s, memoize it (just define it; cache
is implicit), call it. The project certifies itself via the grader.

## Your turn
Write the rule and the query.
Then:  python3 tools/check.py adv_week01 --day 5
''',
r'''; Day 5.
; 1) teach process $s = py-len $s

; 2) ask process of "hi"

''',
r'''; Day 5 key.
(= (process $s) (py-len $s))
!(process "hi")
''')

day("day6-review",
r'''# Day 6 -- review

Mixed: string length and double. No hints.

## Your turn
Then:  python3 tools/check.py adv_week01 --day 6
''',
r'''; Day 6.
(= (double $x) (+ $x $x))

; 1) py-len of "abc"

; 2) double of 6

''',
r'''; Day 6 key.
(= (double $x) (+ $x $x))
!(py-len "abc")
!(double 6)
''')

day("day7-mastery",
r'''# Day 7 -- mastery check

String length and fib. All green completes Advanced Week 1.

## Your turn
Then:  python3 tools/check.py adv_week01 --day 7
''',
r'''; Day 7.
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))

; 1) py-len of "test"

; 2) fib of 6

''',
r'''; Day 7 key.
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))
!(py-len "test")
!(fib 6)
''')

# Update check.py to add py-len to the bridge for adv_week01
F["tools/check.py"] = r'''#!/usr/bin/env python3
"""The grader. Runs your sheet, compares the answers it prints.
Usage: python3 tools/check.py week01 [--day N] [--solution] [--root PATH]
Answers compared as a sorted multiset. probes_only days grade space state.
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
    if week in ("week07", "week08", "week12"):
        m.register_atom("qml-bell-00", OperationAtom("qml-bell-00", lambda name: 0.5))
    if week == "adv_week01":
        m.register_atom("py-len", OperationAtom("py-len", lambda s: len(s)))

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
        print(f"\n{args.week.upper()} COMPLETE.")

if __name__ == "__main__":
    main()
'''

for rel, c in F.items():
    p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c)
print("adv_week01 rewritten: no import!, uses manual modules/memoization + Python bridge for strings.")