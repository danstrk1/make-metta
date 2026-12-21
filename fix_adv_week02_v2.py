#!/usr/bin/env python3
"""fix_adv_week02_v2.py -- Use MeTTa pattern matching for STV, not Python ops."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent

# Pure MeTTa rules - no Python ops on MeTTa expressions
PLN_RULES = r'''
(= (stv-strength (STV $s $c)) $s)
(= (stv-confidence (STV $s $c)) $c)
(= (pln-deduce $A $B $C)
   (let $s1 (match &self (InheritanceLink $A $B (STV $s1 $c1)) $s1)
        (let $s2 (match &self (InheritanceLink $B $C (STV $s2 $c2)) $s2)
             (let $c1 (match &self (InheritanceLink $A $B (STV $s1 $c1)) $c1)
                  (let $c2 (match &self (InheritanceLink $B $C (STV $s2 $c2)) $c2)
                       (STV (py-mul $s1 $s2) (py-mul $c1 $c2)))))))
(= (pln-induce $A $B $C)
   (let $s1 (match &self (InheritanceLink $A $B (STV $s1 $c1)) $s1)
        (let $s2 (match &self (InheritanceLink $A $C (STV $s2 $c2)) $s2)
             (let $c1 (match &self (InheritanceLink $A $B (STV $s1 $c1)) $c1)
                  (let $c2 (match &self (InheritanceLink $A $C (STV $s2 $c2)) $c2)
                       (STV (py-mul $s1 $s2) (py-mul $c1 $c2)))))))
'''

F = {}

F["course/adv_week02/README.md"] = r'''# Advanced Week 2 -- PLN: Probabilistic Logic with STV

PLN uses (STV strength confidence). Facts are InheritanceLink with STV.
Rules chain inheritance via deduction/induction.

| Day | Idea |
| --- | --- |
| 1 | STV pairs |
| 2 | InheritanceLink |
| 3 | PLN deduction |
| 4 | PLN induction |
| 5 | Tuffy Smokes |
| 6 | review |
| 7 | mastery |

Check:  python3 tools/check.py adv_week02 --day 3
'''

F["course/adv_week02/checks.json"] = json.dumps({
    "week": "adv_week02",
    "days": {
        "day1-stv":       {"expect": ["0.8"]},
        "day2-inheritance":{"expect": ["(Cat Animal 0.9)"]},
        "day3-deduction": {"expect": ["(STV 0.72 0.81)"]},
        "day4-induction": {"expect": ["(STV 0.72 0.81)"]},
        "day5-tuffy":     {"expect": ["(STV 0.72 0.81)"]},
        "day6-review":    {"expect": ["0.5", "(STV 0.72 0.81)"]},
        "day7-mastery":   {"expect": ["0.4", "(STV 0.72 0.81)"]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/adv_week02/{folder}/"
    F[b+"README.md"] = readme
    F[b+"exercise.metta"] = ex
    F[b+"solution.metta"] = PLN_RULES + sol

day("day1-stv",
r'''# Day 1 -- STV pairs
(STV strength confidence). Extract strength.
## Your turn
Write the query.
Then:  python3 tools/check.py adv_week02 --day 1
''',
r'''; Day 1.
; 1) ask stv-strength of (STV 0.8 0.9)
''',
r'''
!(stv-strength (STV 0.8 0.9))
''')

day("day2-inheritance",
r'''# Day 2 -- InheritanceLink
(InheritanceLink A B (STV s c)). Store and query.
## Your turn
Store Cat→Animal STV 0.9 0.95, query it.
Then:  python3 tools/check.py adv_week02 --day 2
''',
r'''; Day 2.
; 1) store InheritanceLink Cat Animal (STV 0.9 0.95)
; 2) match and answer ($a $b $s)
''',
r'''
(InheritanceLink Cat Animal (STV 0.9 0.95))
!(match &self (InheritanceLink $a $b (STV $s $c)) ($a $b $s))
''')

day("day3-deduction",
r'''# Day 3 -- PLN deduction
Chain: Cat→Animal (s1), Animal→Mammal (s2) ⟹ Cat→Mammal (s1*s2).
## Your turn
Premises given. Call pln-deduce.
Then:  python3 tools/check.py adv_week02 --day 3
''',
r'''; Day 3.
(InheritanceLink Cat Animal (STV 0.9 0.95))
(InheritanceLink Animal Mammal (STV 0.8 0.85))
; 1) ask pln-deduce Cat Animal Mammal
''',
r'''
(InheritanceLink Cat Animal (STV 0.9 0.95))
(InheritanceLink Animal Mammal (STV 0.8 0.85))
!(pln-deduce Cat Animal Mammal)
''')

day("day4-induction",
r'''# Day 4 -- PLN induction
Reverse: Cat→Animal, Cat→Mammal ⟹ Animal→Mammal.
## Your turn
Premises given. Call pln-induce.
Then:  python3 tools/check.py adv_week02 --day 4
''',
r'''; Day 4.
(InheritanceLink Cat Animal (STV 0.9 0.95))
(InheritanceLink Cat Mammal (STV 0.8 0.85))
; 1) ask pln-induce Cat Animal Mammal
''',
r'''
(InheritanceLink Cat Animal (STV 0.9 0.95))
(InheritanceLink Cat Mammal (STV 0.8 0.85))
!(pln-induce Cat Animal Mammal)
''')

day("day5-tuffy",
r'''# Day 5 -- Tuffy Smokes
Tuffy→Bob, Bob→Smokes ⟹ Tuffy→Smokes.
## Your turn
Facts given. Write rule and query.
Then:  python3 tools/check.py adv_week02 --day 5
''',
r'''; Day 5.
(InheritanceLink Tuffy Bob (STV 0.9 0.95))
(InheritanceLink Bob Smokes (STV 0.8 0.85))
; 1) teach tuffy-smokes $x = pln-deduce $x Bob Smokes
; 2) ask tuffy-smokes Tuffy
''',
r'''
(InheritanceLink Tuffy Bob (STV 0.9 0.95))
(InheritanceLink Bob Smokes (STV 0.8 0.85))
(= (tuffy-smokes $x) (pln-deduce $x Bob Smokes))
!(tuffy-smokes Tuffy)
''')

day("day6-review",
r'''# Day 6 -- review
Extract strength, run deduction.
## Your turn
Then:  python3 tools/check.py adv_week02 --day 6
''',
r'''; Day 6.
(InheritanceLink A B (STV 0.9 0.95))
(InheritanceLink B C (STV 0.8 0.85))
; 1) stv-strength of (STV 0.5 0.6)
; 2) pln-deduce A B C
''',
r'''
(InheritanceLink A B (STV 0.9 0.95))
(InheritanceLink B C (STV 0.8 0.85))
!(stv-strength (STV 0.5 0.6))
!(pln-deduce A B C)
''')

day("day7-mastery",
r'''# Day 7 -- mastery
Extract confidence, run deduction.
## Your turn
Then:  python3 tools/check.py adv_week02 --day 7
''',
r'''; Day 7.
(InheritanceLink X Y (STV 0.9 0.95))
(InheritanceLink Y Z (STV 0.8 0.85))
; 1) stv-confidence of (STV 0.3 0.4)
; 2) pln-deduce X Y Z
''',
r'''
(InheritanceLink X Y (STV 0.9 0.95))
(InheritanceLink Y Z (STV 0.8 0.85))
!(stv-confidence (STV 0.3 0.4))
!(pln-deduce X Y Z)
''')

# Simplified bridge - only py-mul needed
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
    print(f"Added {len(F)} files (Advanced Week 2 v2: pure MeTTa STV rules).")
    print("Prove it:  python3 tools/check.py adv_week02 --solution")

if __name__ == "__main__":
    main()