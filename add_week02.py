#!/usr/bin/env python3
"""add_week07.py -- Week 7: knowledge bases + graph walks, quantum-circuit flavored."""
import json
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
      - run: python3 tools/prove_checker.py
'''

F["course/week07/README.md"] = r'''# Week 7 -- Knowledge bases and graph walks (a quantum circuit)

A knowledge base is facts + the rules that read them. This week the knowledge
base IS a quantum circuit: gates and qubits as facts, wires as edges. You
walk the circuit graph, compute reachability recursively, and read a Bell
probability through the week-6 bridge. Quantum lives inside the week.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | a circuit as facts: qubits, gates | day1-circuitkb |
| 2 | wires as edges: 1-hop and 2-hop walks | day2-walk |
| 3 | reachability: a recursive walk | day3-reach |
| 4 | rules that read the circuit | day4-read |
| 5 | mini-project: entangled pair + Bell probability | day5-bell |
| 6 | review | day6-review |
| 7 | mastery check (unlocks week 8) | day7-mastery |

Check one day:  python3 tools/check.py week07 --day 3
Check the week: python3 tools/check.py week07
'''

F["course/week07/checks.json"] = json.dumps({
    "week": "week07",
    "days": {
        "day1-circuitkb": {"expect": ["q0","(q0 q1)","q0","q1"]},
        "day2-walk":      {"expect": ["q1","(q0 q2)"]},
        "day3-reach":     {"expect": ["q2","q1","q2"]},
        "day4-read":      {"expect": ["q0","q1","h","x"]},
        "day5-bell":      {"expect": ["(q0 q1)","0.5","True"]},
        "day6-review":    {"expect": ["q0","q2","q1","q0","q1"]},
        "day7-mastery":   {"expect": ["(q0 q1)","q2","q0","0.5","True","h","x"]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/week07/{folder}/"
    F[b+"README.md"] = readme; F[b+"exercise.metta"] = ex; F[b+"solution.metta"] = sol

day("day1-circuitkb",
r'''# Day 1 -- a circuit as facts

Store the circuit in the space: (qubit q0), (gate h q0), (gate cx q0 q1).
match reads it back. A 2-qubit gate like cx has two target holes.

## Your turn
Facts given. Write the three queries.
Then:  python3 tools/check.py week07 --day 1
''',
r'''; Day 1.
(qubit q0)
(qubit q1)
(gate h q0)
(gate cx q0 q1)

; 1) which qubit does h act on?

; 2) the pair cx acts on: (gate cx $a $b) answer ($a $b)

; 3) every qubit

''',
r'''; Day 1 key.
(qubit q0)
(qubit q1)
(gate h q0)
(gate cx q0 q1)

!(match &self (gate h $q) $q)
!(match &self (gate cx $a $b) ($a $b))
!(match &self (qubit $q) $q)
''')

day("day2-walk",
r'''# Day 2 -- wires as edges

(wire q0 q1) is a directed edge. A 1-hop walk matches one wire; a 2-hop
walk joins two wires sharing a middle qubit: (, (wire $a $b) (wire $b $c)).

## Your turn
Wires given. Write the two walks.
Then:  python3 tools/check.py week07 --day 2
''',
r'''; Day 2.
(wire q0 q1)
(wire q1 q2)

; 1) where does q0 wire to? (1-hop)

; 2) every 2-hop pair ($a $c)

''',
r'''; Day 2 key.
(wire q0 q1)
(wire q1 q2)

!(match &self (wire q0 $x) $x)
!(match &self (, (wire $a $b) (wire $b $c)) ($a $c))
''')

day("day3-reach",
r'''# Day 3 -- reachability, recursively

reach has two rules: one wire hop, or one wire hop then reach again. The
second rule's body calls reach, so the walk recurses to any depth.

## Your turn
Wires and the first reach rule are given. Write the recursive rule + queries.
Then:  python3 tools/check.py week07 --day 3
''',
r'''; Day 3.
(wire q0 q1)
(wire q1 q2)
(= (reach $a $b) (match &self (wire $a $b) $b))

; 1) recursive reach: one wire to $m, then (reach $m $b)

; 2) ask reach q0 q2

; 3) ask reach q0 q1

; 4) ask reach q1 q2

''',
r'''; Day 3 key.
(wire q0 q1)
(wire q1 q2)
(= (reach $a $b) (match &self (wire $a $b) $b))
(= (reach $a $b) (match &self (wire $a $m) (reach $m $b)))

!(reach q0 q2)
!(reach q0 q1)
!(reach q1 q2)
''')

day("day4-read",
r'''# Day 4 -- rules that read the circuit

targets returns the qubit a single-qubit gate acts on. A match over gate
names lists the gates. Rules turn raw facts into answers about the circuit.

## Your turn
Facts given. Write targets and the three queries.
Then:  python3 tools/check.py week07 --day 4
''',
r'''; Day 4.
(gate h q0)
(gate x q1)

; 1) teach targets $g = match (gate $g $t) answer $t

; 2) ask targets h

; 3) ask targets x

; 4) list every single-qubit gate name

''',
r'''; Day 4 key.
(gate h q0)
(gate x q1)
(= (targets $g) (match &self (gate $g $t) $t))

!(targets h)
!(targets x)
!(match &self (gate $g $t) $g)
''')

day("day5-bell",
r'''# Day 5 -- mini-project: entangled pair + Bell probability

The circuit (h q0; cx q0 q1) is a Bell pair. entangled-pair reads the cx
targets from the KB; qml-bell-00 (week-6 bridge) returns P(00)=0.5. MeTTa
reasons over the quantum result: is it above 0.4?

## Your turn
Facts given. Write entangled-pair and the three queries.
Then:  python3 tools/check.py week07 --day 5
''',
r'''; Day 5.
(gate h q0)
(gate cx q0 q1)

; 1) teach entangled-pair = match (gate cx $a $b) answer ($a $b)

; 2) ask entangled-pair

; 3) ask qml-bell-00 of bell

; 4) is (qml-bell-00 bell) greater than 0.4?

''',
r'''; Day 5 key.
(gate h q0)
(gate cx q0 q1)
(= (entangled-pair) (match &self (gate cx $a $b) ($a $b)))

!(entangled-pair)
!(qml-bell-00 bell)
!(> (qml-bell-00 bell) 0.4)
''')

day("day6-review",
r'''# Day 6 -- review

Mixed: read a gate, walk two hops, read a target, list qubits. No hints.

## Your turn
Then:  python3 tools/check.py week07 --day 6
''',
r'''; Day 6.
(qubit q0)
(qubit q1)
(gate h q0)
(gate x q1)
(wire q0 q1)
(wire q1 q2)
(= (reach $a $b) (match &self (wire $a $b) $b))
(= (reach $a $b) (match &self (wire $a $m) (reach $m $b)))
(= (targets $g) (match &self (gate $g $t) $t))

; 1) which qubit does h act on?

; 2) reach q0 q2

; 3) targets x

; 4) every qubit

''',
r'''; Day 6 key.
(qubit q0)
(qubit q1)
(gate h q0)
(gate x q1)
(wire q0 q1)
(wire q1 q2)
(= (reach $a $b) (match &self (wire $a $b) $b))
(= (reach $a $b) (match &self (wire $a $m) (reach $m $b)))
(= (targets $g) (match &self (gate $g $t) $t))

!(match &self (gate h $q) $q)
!(reach q0 q2)
!(targets x)
!(match &self (qubit $q) $q)
''')

day("day7-mastery",
r'''# Day 7 -- mastery check

Read the cx pair, walk, read a target, get the Bell probability, test it,
list gate names. All green unlocks week 8.

## Your turn
Then:  python3 tools/check.py week07 --day 7
''',
r'''; Day 7.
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

; 4) qml-bell-00 of bell

; 5) is it > 0.4?

; 6) every single-qubit gate name

''',
r'''; Day 7 key.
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
!(qml-bell-00 bell)
!(> (qml-bell-00 bell) 0.4)
!(match &self (gate $g $t) $g)
''')

def main():
    for rel, c in F.items():
        p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c)
    rp = R / "ROADMAP.md"
    if rp.exists():
        t = rp.read_text()
        t = t.replace("Weeks 1-6 are authored; CI proves each key on every push.",
                      "Weeks 1-7 are authored; CI proves each key on every push.")
        if "Quantum thread" not in t:
            t += ("\nQuantum thread (inside the weeks, not beside them): week 7 models circuits\n"
                  "as knowledge bases and reads Bell probabilities via the bridge; week 10\n"
                  "plans over circuits; the week-12 capstone may be quantum-flavored.\n")
        rp.write_text(t)
    print(f"Added {len(F)} files (week 7 + bridge + CI + quantum thread).")
    print("Prove it:  python3 tools/check.py week07 --solution")

if __name__ == "__main__":
    main()