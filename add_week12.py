#!/usr/bin/env python3
"""fix_week12.py -- root cause: size-atom saw the unevaluated rule call (plan2).
Bind with let first, then measure. Updates day5, day6, and the day7 probe."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent
F = {}

F["course/week12/checks.json"] = json.dumps({
    "week": "week12",
    "days": {
        "day1-kb":       {"expect": ["pass","pass","pass"]},
        "day2-rules":    {"expect": ["pass","pass","pass"]},
        "day3-forward":  {"probes_only": True, "probes": [
            {"q": "!(match &self (entangled $a $b) ($a $b))", "expect": ["(q0 q1)"]}]},
        "day4-bridge":   {"expect": ["pass","pass"]},
        "day5-plan":     {"expect": ["pass","pass"]},
        "day6-assemble": {"expect": ["pass","pass","pass","pass","pass","pass"]},
        "day7-ship":     {"probes_only": True, "probes": [
            {"q": "!(check (targets h) q0)", "expect": ["pass"]},
            {"q": "!(check (reach q0 q2) q2)", "expect": ["pass"]},
            {"q": "!(check (let $p (plan2) (size-atom $p)) 2)", "expect": ["pass"]},
            {"q": "!(check (qml-bell-00 \"bell\") 0.5)", "expect": ["pass"]},
            {"q": "!(check (> (qml-bell-00 \"bell\") 0.4) True)", "expect": ["pass"]},
            {"q": "!(check (get-metatype q0) Symbol)", "expect": ["pass"]},
            {"q": "!(match &self (entangled $a $b) ($a $b))", "expect": ["(q0 q1)"]}]},
    }
}, indent=2) + "\n"

F["course/week12/day5-plan/README.md"] = r'''# Day 5 -- the gate plan

plan2 joins two transitions into the gate sequence (h cx). Self-test its
length and the state h leads to.

IMPORTANT (evaluation order): a grounded op like size-atom does NOT reduce
a rule call in its argument position. (size-atom (plan2)) would measure the
literal call (1 child). Bind first: (let $p (plan2) (size-atom $p)) = 2.

## Your turn
Transitions and check given. Write plan2 and the two self-tests.
Then:  python3 tools/check.py week12 --day 5
'''

F["course/week12/day5-plan/exercise.metta"] = r'''; Day 5.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(step s0 h s1)
(step s1 cx s2)

; 1) plan2 rule

; 2) check the plan length: let $p = (plan2), then size-atom $p, equals 2

; 3) check the state h leads to = s1

'''

F["course/week12/day5-plan/solution.metta"] = r'''; Day 5 key.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(step s0 h s1)
(step s1 cx s2)
(= (plan2) (match &self (, (step $s0 $g1 $s1) (step $s1 $g2 $s2)) ($g1 $g2)))

!(check (let $p (plan2) (size-atom $p)) 2)
!(check (match &self (step $s h $t) $t) s1)
'''

F["course/week12/day6-assemble/exercise.metta"] = r'''; Day 6.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(qubit q0)
(qubit q1)
(gate h q0)
(gate cx q0 q1)
(wire q0 q1)
(wire q1 q2)
(step s0 h s1)
(step s1 cx s2)
(= (targets $g) (match &self (gate $g $t) $t))
(= (reach $a $b) (match &self (wire $a $b) $b))
(= (reach $a $b) (match &self (wire $a $m) (reach $m $b)))
(= (plan2) (match &self (, (step $s0 $g1 $s1) (step $s1 $g2 $s2)) ($g1 $g2)))

; 1) check targets h = q0

; 2) check reach q0 q2 = q2

; 3) check the plan length via let: (let $p (plan2) (size-atom $p)) = 2

; 4) check qml-bell-00 of "bell" = 0.5

; 5) check (> (qml-bell-00 "bell") 0.4) = True

; 6) check get-metatype of q0 = Symbol

'''

F["course/week12/day6-assemble/solution.metta"] = r'''; Day 6 key.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(qubit q0)
(qubit q1)
(gate h q0)
(gate cx q0 q1)
(wire q0 q1)
(wire q1 q2)
(step s0 h s1)
(step s1 cx s2)
(= (targets $g) (match &self (gate $g $t) $t))
(= (reach $a $b) (match &self (wire $a $b) $b))
(= (reach $a $b) (match &self (wire $a $m) (reach $m $b)))
(= (plan2) (match &self (, (step $s0 $g1 $s1) (step $s1 $g2 $s2)) ($g1 $g2)))

!(check (targets h) q0)
!(check (reach q0 q2) q2)
!(check (let $p (plan2) (size-atom $p)) 2)
!(check (qml-bell-00 "bell") 0.5)
!(check (> (qml-bell-00 "bell") 0.4) True)
!(check (get-metatype q0) Symbol)
'''

for rel, c in F.items():
    p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c)
print("week12 fixed: bind plan2 with let before size-atom; day7 probe updated.")