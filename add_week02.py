#!/usr/bin/env python3
"""fix_week07.py -- root cause: grounded ops need grounded args.
Use the grounded string "bell", not the bare symbol bell. Re-assert the bridge."""
from pathlib import Path
R = Path(__file__).resolve().parent
F = {}

F["tools/check.py"] = r'''#!/usr/bin/env python3
"""The grader. Runs your sheet, compares the answers it prints.
Usage: python3 tools/check.py week01 [--day N] [--solution] [--root PATH]
Answers compared as a sorted multiset. probes_only days grade space state.
week06/week07 get a host-side Python bridge (register_atom + OperationAtom).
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
    if week == "week07":
        # Bell circuit (H q0; CNOT q0->q1): P(00) = 0.5. Stand-in for OpenQML.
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

F["course/week07/day5-bell/README.md"] = r'''# Day 5 -- mini-project: entangled pair + Bell probability

The circuit (h q0; cx q0 q1) is a Bell pair. entangled-pair reads the cx
targets from the KB; qml-bell-00 (week-6 bridge) returns P(00)=0.5.

IMPORTANT (a real MeTTa rule): a grounded Python operation only runs when
its arguments are GROUNDED. A bare symbol like bell is not grounded, so
(qml-bell-00 bell) would stay unevaluated. Pass the STRING "bell" (quotes
make it a grounded String atom). Numbers are grounded too; symbols are not.

## Your turn
Facts given. Write entangled-pair and the three queries (use "bell").
Then:  python3 tools/check.py week07 --day 5
'''

F["course/week07/day5-bell/exercise.metta"] = r'''; Day 5.
(gate h q0)
(gate cx q0 q1)

; 1) teach entangled-pair = match (gate cx $a $b) answer ($a $b)

; 2) ask entangled-pair

; 3) ask qml-bell-00 of the STRING "bell" (grounded, not bare bell)

; 4) is (qml-bell-00 "bell") greater than 0.4?

'''

F["course/week07/day5-bell/solution.metta"] = r'''; Day 5 key.
(gate h q0)
(gate cx q0 q1)
(= (entangled-pair) (match &self (gate cx $a $b) ($a $b)))

!(entangled-pair)
!(qml-bell-00 "bell")
!(> (qml-bell-00 "bell") 0.4)
'''

F["course/week07/day7-mastery/exercise.metta"] = r'''; Day 7.
(gate h q0)
(gate x q1)
(gate cx q0 q1)
(wire q0 q1)
(wire q1 q2)
(= (reach $a $b) (match &self (wire $a $b) $b))
(= (reach $a $b) (match &self (wire $a $m) (reach $m $b)))
(= (targets $g) (match &self (gate $g $t) $t))

; 1) the cx pair ($a $b)

; 2) reach q1 q2

; 3) targets h

; 4) qml-bell-00 of the STRING "bell"

; 5) is it > 0.4?

; 6) every single-qubit gate name

'''

F["course/week07/day7-mastery/solution.metta"] = r'''; Day 7 key.
(gate h q0)
(gate x q1)
(gate cx q0 q1)
(wire q0 q1)
(wire q1 q2)
(= (reach $a $b) (match &self (wire $a $b) $b))
(= (reach $a $b) (match &self (wire $a $m) (reach $m $b)))
(= (targets $g) (match &self (gate $g $t) $t))

!(match &self (gate cx $a $b) ($a $b))
!(reach q1 q2)
!(targets h)
!(qml-bell-00 "bell")
!(> (qml-bell-00 "bell") 0.4)
!(match &self (gate $g $t) $g)
'''

for rel, c in F.items():
    p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c)
print("week07 fixed: grounded string arg + bridge re-asserted.")