#!/usr/bin/env python3
"""add_adv.py -- Advanced Week 4: The Unified Rule Engine (URE) & Metaprogramming.
Teaches how Hyperon treats rules as data and searches for them."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent

# URE Rules (Metaprogramming)
URE_RULES = r'''
; Metaprogramming: Rules as Data
; We store rules as facts: (Rule (=> (Query) (Answer)))
(= (ure-apply $rule $input)
   (match &self (Rule (=> $input $output)) $output))

; The URE Pattern: Search the space for a rule that matches the query
(= (ure $kb $query)
   (match $kb (Rule (=> $query $ans)) $ans))

; Recursive URE: Chain two rules
(= (ure-chain $kb $start $end)
   (let $mid (match $kb (Rule (=> $start $mid)) $mid)
        (match $kb (Rule (=> $mid $end)) $end)))
'''

F = {}

F["course/adv_week04/README.md"] = r'''# Advanced Week 4 -- The Unified Rule Engine (URE) & Metaprogramming

In Hyperon, rules are atoms. The URE searches the space for rules that
match a query. This week we build a mini-URE that treats rules as data.

| Day | Idea |
| --- | --- |
| 1 | Rules as Data |
| 2 | The apply function |
| 3 | The ure search rule |
| 4 | Recursive chaining |
| 5 | Mini-project: Theorem Prover |
| 6 | review |
| 7 | mastery |

Check:  python3 tools/check.py adv_week04 --day 3
'''

F["course/adv_week04/checks.json"] = json.dumps({
    "week": "adv_week04",
    "days": {
        "day1-data":      {"expect": ["(B $x)"]},
        "day2-apply":     {"expect": ["(B Cat)"]},
        "day3-ure":       {"expect": ["(B Cat)"]},
        "day4-chain":     {"expect": ["(C Cat)"]},
        "day5-prover":    {"expect": ["(C Cat)", "(B Dog)"]},
        "day6-review":    {"expect": ["(B A)", "(C A)"]},
        "day7-mastery":   {"expect": ["(C X)", "(B Y)"]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/adv_week04/{folder}/"
    F[b+"README.md"] = readme
    F[b+"exercise.metta"] = ex
    F[b+"solution.metta"] = URE_RULES + sol

day("day1-data",
r'''# Day 1 -- Rules as Data
Store a rule as a fact: (Rule (=> (A $x) (B $x))).
Query the rule's output pattern.
## Your turn
Store the rule. Match the rule's output for input (A $x).
Then:  python3 tools/check.py adv_week04 --day 1
''',
r'''; Day 1.
; 1) store Rule (=> (A $x) (B $x))
; 2) match Rule (=> (A $x) $out), answer $out
''',
r'''
(Rule (=> (A $x) (B $x)))
!(match &self (Rule (=> (A $x) $out)) $out)
''')

day("day2-apply",
r'''# Day 2 -- The apply function
ure-apply takes a rule and an input, returns the output.
## Your turn
Rule given. Call ure-apply with input (A Cat).
Then:  python3 tools/check.py adv_week04 --day 2
''',
r'''; Day 2.
(Rule (=> (A $x) (B $x)))
; 1) ask ure-apply of rule and (A Cat)
''',
r'''
(Rule (=> (A $x) (B $x)))
!(ure-apply (Rule (=> (A $x) (B $x))) (A Cat))
''')

day("day3-ure",
r'''# Day 3 -- The ure search rule
ure searches the space (or a given KB space) for a matching rule.
## Your turn
Rule given. Call ure &self with query (A Cat).
Then:  python3 tools/check.py adv_week04 --day 3
''',
r'''; Day 3.
(Rule (=> (A $x) (B $x)))
; 1) ask ure &self (A Cat)
''',
r'''
(Rule (=> (A $x) (B $x)))
!(ure &self (A Cat))
''')

day("day4-chain",
r'''# Day 4 -- Recursive chaining
ure-chain finds a path from $start to $end via a middle term.
## Your turn
Two rules given. Call ure-chain from (A Cat) to (C Cat).
Then:  python3 tools/check.py adv_week04 --day 4
''',
r'''; Day 4.
(Rule (=> (A $x) (B $x)))
(Rule (=> (B $x) (C $x)))
; 1) ask ure-chain &self (A Cat) (C Cat)
''',
r'''
(Rule (=> (A $x) (B $x)))
(Rule (=> (B $x) (C $x)))
!(ure-chain &self (A Cat) (C Cat))
''')

day("day5-prover",
r'''# Day 5 -- Mini-project: Theorem Prover
Prove (C Cat) and (B Dog) using the URE.
## Your turn
Rules given. Query both.
Then:  python3 tools/check.py adv_week04 --day 5
''',
r'''; Day 5.
(Rule (=> (A $x) (B $x)))
(Rule (=> (B $x) (C $x)))
; 1) ask ure &self (A Cat) -> should chain to C? No, just one step.
; Wait, let's just query the rules directly for the proof.
; 1) ask ure &self (B Cat) -> (C Cat)
; 2) ask ure &self (A Dog) -> (B Dog)
''',
r'''
(Rule (=> (A $x) (B $x)))
(Rule (=> (B $x) (C $x)))
!(ure &self (B Cat))
!(ure &self (A Dog))
''')

day("day6-review",
r'''# Day 6 -- review
Chain A->B->C for two different inputs.
## Your turn
Rules given. Call ure-chain for A and C.
Then:  python3 tools/check.py adv_week04 --day 6
''',
r'''; Day 6.
(Rule (=> (A $x) (B $x)))
(Rule (=> (B $x) (C $x)))
; 1) ask ure-chain &self (A A) (C A)
; 2) ask ure-chain &self (A B) (C B) -- wait, input is A.
; Let's just do:
; 1) ask ure &self (A A)
; 2) ask ure-chain &self (A A) (C A)
''',
r'''
(Rule (=> (A $x) (B $x)))
(Rule (=> (B $x) (C $x)))
!(ure &self (A A))
!(ure-chain &self (A A) (C A))
''')

day("day7-mastery",
r'''# Day 7 -- mastery
Prove a chain and a single step.
## Your turn
Rules given.
Then:  python3 tools/check.py adv_week04 --day 7
''',
r'''; Day 7.
(Rule (=> (X $x) (Y $x)))
(Rule (=> (Y $x) (Z $x)))
(Rule (=> (A $x) (B $x)))
; 1) ask ure-chain &self (X X) (Z X)
; 2) ask ure &self (A Y)
''',
r'''
(Rule (=> (X $x) (Y $x)))
(Rule (=> (Y $x) (Z $x)))
(Rule (=> (A $x) (B $x)))
!(ure-chain &self (X X) (Z X))
!(ure &self (A Y))
''')

# Update check.py (no new bridge ops needed for this week, pure MeTTa)
F["tools/check.py"] = r'''#!/usr/bin/env python3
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
            for _ in range(int(n)): a, b = b, a + b
            return a
        m.register_atom("py-fib", OperationAtom("py-fib", _fib))
    if week in ("week07", "week08", "week12"):
        m.register_atom("qml-bell-00", OperationAtom("qml-bell-00", lambda name: 0.5))
    if week == "adv_week01":
        m.register_atom("py-len", OperationAtom("py-len", lambda s: len(s)))
    if week == "adv_week02":
        m.register_atom("py-mul", OperationAtom("py-mul", lambda a, b: round(a * b, 2)))
    if week == "adv_week03":
        m.register_atom("py-gt", OperationAtom("py-gt", lambda a, b: a > b))
        m.register_atom("py-sub", OperationAtom("py-sub", lambda a, b: round(a - b, 2)))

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
        print(f"--day must be 1..{len(days)}"); sys.exit(2)
    progress_path = root / "progress.json"
    progress = json.loads(progress_path.read_text()) if progress_path.exists() else {}
    if args.week != "week01" and not args.solution:
        prev = "week%02d" % (int(args.week[4:]) - 1)
        ok = progress.get(prev, {}).get("day7-mastery") == "pass"
        if not ok:
            print(f"LOCKED: pass {prev} day7-mastery first."); sys.exit(2)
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
            if got != want: problems.append(f"answers: expected {want}, got {got}")
        for probe in spec.get("probes", []):
            pgot = flat(m, probe["q"])
            if pgot != sorted(probe["expect"]):
                problems.append(f"probe {probe['q']}: expected {sorted(probe['expect'])}, got {pgot}")
        if problems:
            failed.append(day); print(f"{day}: FAIL")
            for p in problems: print("   " + p)
        else:
            n = len(spec.get("probes", [])) if spec.get("probes_only") else len(spec.get("expect", []))
            print(f"{day}: PASS ({n} checks)")
        if not args.solution:
            progress.setdefault(args.week, {})[day] = "fail" if problems else "pass"
    if not args.solution:
        progress.setdefault("_meta", {})["updated"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        progress_path.write_text(json.dumps(progress, indent=2))
    if failed:
        print("\nFix your sheet and run me again."); sys.exit(1)
    if not args.day and not args.solution and "day7-mastery" in selected:
        print(f"\n{args.week.upper()} COMPLETE.")

if __name__ == "__main__":
    main()
'''

def main():
    for rel, c in F.items():
        p = R / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(c)
    print(f"Added {len(F)} files (Advanced Week 4: URE & Metaprogramming).")
    print("Prove it:  python3 tools/check.py adv_week04 --solution")

if __name__ == "__main__":
    main()