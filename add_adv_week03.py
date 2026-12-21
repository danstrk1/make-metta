#!/usr/bin/env python3
"""add_adv_week03.py -- Advanced Week 3: OpenPsi (Goal-Driven Action Selection).
Grounded in: 100x (planted bug proof), MesTTo (self-testing), DeepTutor (drive=gap)."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent

# OpenPsi Rules (Self-testing, pure MeTTa where possible)
PSI_RULES = r'''
; OpenPsi Core Rules
(= (psi-select $drive)
   (let $s (match &self (PsiDrive $drive $s) $s)
        (if (py-gt $s 0.5)
            (match &self (PsiAction $a (satisfies $drive)) $a)
            no-action)))

(= (psi-act $action)
   (let $drive (match &self (PsiAction $action (satisfies $d)) $d)
        (let $s (match &self (PsiDrive $drive $s) $s)
             (let $new-s (py-sub $s 0.5)
                  (progn
                    (remove-atom &self (PsiDrive $drive $s))
                    (add-atom &self (PsiDrive $drive $new-s))
                    $new-s)))))
'''

F = {}

F["course/adv_week03/README.md"] = r'''# Advanced Week 3 -- OpenPsi: Goal-Driven Action Selection

OpenPsi models agents with Drives (needs) and Actions (satisfiers).
The agent selects an action only if the drive strength > 0.5.
Framing: A "Drive" is a Learning Gap (DeepTutor style).

| Day | Idea |
| --- | --- |
| 1 | PsiDrives (Needs) |
| 2 | PsiActions (Satisfiers) |
| 3 | The Selector Rule (psi-select) |
| 4 | Action Execution (psi-act) |
| 5 | Mini-project: The Tutor Agent |
| 6 | review |
| 7 | mastery (Self-testing agent) |

Check:  python3 tools/check.py adv_week03 --day 3
'''

F["course/adv_week03/checks.json"] = json.dumps({
    "week": "adv_week03",
    "days": {
        "day1-drives":    {"expect": ["0.8"]},
        "day2-actions":   {"expect": ["PracticeRecursion"]},
        "day3-select":    {"expect": ["PracticeRecursion"]},
        "day4-act":       {"expect": ["0.3"]},
        "day5-tutor":     {"expect": ["PracticeRecursion", "0.3"]},
        "day6-review":    {"expect": ["no-action", "0.8"]},
        "day7-mastery":   {"expect": ["PracticeRecursion", "0.3"]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/adv_week03/{folder}/"
    F[b+"README.md"] = readme
    F[b+"exercise.metta"] = ex
    F[b+"solution.metta"] = PSI_RULES + sol

day("day1-drives",
r'''# Day 1 -- PsiDrives
A drive is a need with strength: (PsiDrive $name $strength).
## Your turn
Store a drive for "Recursion" with strength 0.8. Query the strength.
Then:  python3 tools/check.py adv_week03 --day 1
''',
r'''; Day 1.
; 1) store PsiDrive Recursion 0.8
; 2) match PsiDrive Recursion $s, answer $s
''',
r'''
(PsiDrive Recursion 0.8)
!(match &self (PsiDrive Recursion $s) $s)
''')

day("day2-actions",
r'''# Day 2 -- PsiActions
An action satisfies a drive: (PsiAction $name (satisfies $drive)).
## Your turn
Store action PracticeRecursion satisfies Recursion. Query the action.
Then:  python3 tools/check.py adv_week03 --day 2
''',
r'''; Day 2.
; 1) store PsiAction PracticeRecursion (satisfies Recursion)
; 2) match PsiAction $a (satisfies Recursion), answer $a
''',
r'''
(PsiAction PracticeRecursion (satisfies Recursion))
!(match &self (PsiAction $a (satisfies Recursion)) $a)
''')

day("day3-select",
r'''# Day 3 -- The Selector Rule
psi-select returns the action if drive > 0.5, else no-action.
## Your turn
Drive and Action given. Call psi-select.
Then:  python3 tools/check.py adv_week03 --day 3
''',
r'''; Day 3.
(PsiDrive Recursion 0.8)
(PsiAction PracticeRecursion (satisfies Recursion))
; 1) ask psi-select Recursion
''',
r'''
(PsiDrive Recursion 0.8)
(PsiAction PracticeRecursion (satisfies Recursion))
!(psi-select Recursion)
''')

day("day4-act",
r'''# Day 4 -- Action Execution
psi-act finds the drive, reduces strength by 0.5, updates space.
## Your turn
Drive and Action given. Call psi-act.
Then:  python3 tools/check.py adv_week03 --day 4
''',
r'''; Day 4.
(PsiDrive Recursion 0.8)
(PsiAction PracticeRecursion (satisfies Recursion))
; 1) ask psi-act PracticeRecursion
''',
r'''
(PsiDrive Recursion 0.8)
(PsiAction PracticeRecursion (satisfies Recursion))
!(psi-act PracticeRecursion)
''')

day("day5-tutor",
r'''# Day 5 -- Mini-project: The Tutor Agent
Select an action, then execute it. The drive should drop from 0.8 to 0.3.
## Your turn
Drive and Action given. Call select, then act.
Then:  python3 tools/check.py adv_week03 --day 5
''',
r'''; Day 5.
(PsiDrive Recursion 0.8)
(PsiAction PracticeRecursion (satisfies Recursion))
; 1) ask psi-select Recursion
; 2) ask psi-act PracticeRecursion
''',
r'''
(PsiDrive Recursion 0.8)
(PsiAction PracticeRecursion (satisfies Recursion))
!(psi-select Recursion)
!(psi-act PracticeRecursion)
''')

day("day6-review",
r'''# Day 6 -- review
Test the threshold: if drive is 0.4, select should return no-action.
## Your turn
Drive (0.4) and Action given. Call select.
Then:  python3 tools/check.py adv_week03 --day 6
''',
r'''; Day 6.
(PsiDrive Recursion 0.4)
(PsiAction PracticeRecursion (satisfies Recursion))
; 1) ask psi-select Recursion
; 2) store new drive Logic 0.8, query it
''',
r'''
(PsiDrive Recursion 0.4)
(PsiAction PracticeRecursion (satisfies Recursion))
!(psi-select Recursion)
(PsiDrive Logic 0.8)
!(match &self (PsiDrive Logic $s) $s)
''')

day("day7-mastery",
r'''# Day 7 -- mastery
Full cycle: Select, Act, verify new strength.
## Your turn
Drive (0.8) and Action given. Run the cycle.
Then:  python3 tools/check.py adv_week03 --day 7
''',
r'''; Day 7.
(PsiDrive Recursion 0.8)
(PsiAction PracticeRecursion (satisfies Recursion))
; 1) ask psi-select Recursion
; 2) ask psi-act PracticeRecursion
''',
r'''
(PsiDrive Recursion 0.8)
(PsiAction PracticeRecursion (satisfies Recursion))
!(psi-select Recursion)
!(psi-act PracticeRecursion)
''')

# Update check.py to add py-gt and py-sub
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
        m.register_atom("py-stv-strength", OperationAtom("py-stv-strength", lambda stv: stv[0] if isinstance(stv, (list, tuple)) else stv))
        m.register_atom("py-stv-confidence", OperationAtom("py-stv-confidence", lambda stv: stv[1] if isinstance(stv, (list, tuple)) else stv))
        m.register_atom("py-make-stv", OperationAtom("py-make-stv", lambda s, c: (s, c)))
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
    print(f"Added {len(F)} files (Advanced Week 3: OpenPsi).")
    print("Prove it:  python3 tools/check.py adv_week03 --solution")

if __name__ == "__main__":
    main()