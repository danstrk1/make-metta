#!/usr/bin/env python3
"""add_week10.py -- Week 10: forward/backward chaining + a tiny planner (quantum gate plan)."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent
F = {}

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
      - run: python3 tools/prove_checker.py
'''

F["course/week10/README.md"] = r'''# Week 10 -- Chaining and a tiny planner

Forward chaining derives new facts and asserts them (match whose template
calls add-atom). Backward chaining reduces a goal to subgoals (recursive
rules). A tiny planner joins state transitions into an action sequence --
here, the gate plan (h cx) that reaches the Bell state.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | forward chaining: derive + assert | day1-forward |
| 2 | backward chaining: goals to subgoals | day2-backward |
| 3 | applicable actions: preconditions as joins | day3-applicable |
| 4 | applying an action: remove + add state | day4-apply |
| 5 | mini-project: a two-step quantum gate plan | day5-plan |
| 6 | review | day6-review |
| 7 | mastery check (unlocks week 11) | day7-mastery |

Check one day:  python3 tools/check.py week10 --day 3
Check the week: python3 tools/check.py week10
'''

F["course/week10/checks.json"] = json.dumps({
    "week": "week10",
    "days": {
        "day1-forward": {"probes_only": True, "probes": [
            {"q": "!(match &self (grandparent $a $c) ($a $c))", "expect": ["(tom ann)","(bob kim)"]}]},
        "day2-backward": {"expect": ["ann","kim","kim"]},
        "day3-applicable": {"expect": ["roomB"]},
        "day4-apply": {"probes_only": True, "probes": [
            {"q": "!(match &self (at robot $s) $s)", "expect": ["roomB"]}]},
        "day5-plan": {"expect": ["(h cx)","s1"]},
        "day6-review": {"probes_only": True, "probes": [
            {"q": "!(match &self (grandparent $a $c) ($a $c))", "expect": ["(tom ann)","(bob kim)"]},
            {"q": "!(ancestor tom kim)", "expect": ["kim"]},
            {"q": "!(applicable $d)", "expect": ["roomB"]},
            {"q": "!(plan2)", "expect": ["(h cx)"]}]},
        "day7-mastery": {"probes_only": True, "probes": [
            {"q": "!(match &self (grandparent $a $c) ($a $c))", "expect": ["(tom ann)","(bob kim)"]},
            {"q": "!(ancestor bob ann)", "expect": ["ann"]},
            {"q": "!(plan2)", "expect": ["(h cx)"]},
            {"q": "!(match &self (at robot $s) $s)", "expect": ["roomB"]}]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/week10/{folder}/"
    F[b+"README.md"] = readme; F[b+"exercise.metta"] = ex; F[b+"solution.metta"] = sol

PARENT = "(parent tom bob)\n(parent bob ann)\n(parent ann kim)\n"
FWD = "(= (forward-grandparent) (match &self (, (parent $a $b) (parent $b $c)) (add-atom &self (grandparent $a $c))))\n"
ANC = ("(= (ancestor $a $b) (match &self (parent $a $b) $b))\n"
       "(= (ancestor $a $b) (match &self (parent $a $m) (ancestor $m $b)))\n")
STEP = "(step s0 h s1)\n(step s1 cx s2)\n"
PLAN = "(= (plan2) (match &self (, (step $s0 $g1 $s1) (step $s1 $g2 $s2)) ($g1 $g2)))\n"

day("day1-forward",
r'''# Day 1 -- forward chaining

Derive then assert: match finds every (parent a b; parent b c) and its
template ADDS (grandparent a c) to the space. After one call, grandparent
is a fact you can match. Data flows forward from rules into the KB.

## Your turn
Facts given. Write forward-grandparent and call it.
Then:  python3 tools/check.py week10 --day 1
''',
r'''; Day 1.
(parent tom bob)
(parent bob ann)
(parent ann kim)

; 1) teach forward-grandparent: match the two-parent join, template adds (grandparent $a $c)

; 2) call forward-grandparent

''',
PARENT + FWD + "\n!(forward-grandparent)\n")

day("day2-backward",
r'''# Day 2 -- backward chaining

A goal reduces to subgoals: ancestor tom kim asks parent tom ?m then
ancestor ?m kim, recursing until a base fact answers. The query drives
the search backwards from the goal.

## Your turn
Facts and base rule given. Write the recursive rule + three goals.
Then:  python3 tools/check.py week10 --day 2
''',
r'''; Day 2.
(parent tom bob)
(parent bob ann)
(parent ann kim)
(= (ancestor $a $b) (match &self (parent $a $b) $b))

; 1) recursive ancestor rule

; 2) ancestor tom ann

; 3) ancestor tom kim

; 4) ancestor bob kim

''',
PARENT + ANC + "\n!(ancestor tom ann)\n!(ancestor tom kim)\n!(ancestor bob kim)\n")

day("day3-applicable",
r'''# Day 3 -- applicable actions

An action is applicable when its precondition holds: join (at robot s)
with (action move s d). The join IS the precondition check.

## Your turn
Facts given. Write applicable and ask it.
Then:  python3 tools/check.py week10 --day 3
''',
r'''; Day 3.
(at robot roomA)
(action move roomA roomB)
(action move roomB roomC)

; 1) teach applicable $d = join (at robot $s) (action move $s $d) answer $d

; 2) ask applicable $d

''',
r'''; Day 3 key.
(at robot roomA)
(action move roomA roomB)
(action move roomB roomC)
(= (applicable $d) (match &self (, (at robot $s) (action move $s $d)) $d))

!(applicable $d)
''')

day("day4-apply",
r'''# Day 4 -- applying an action

Apply move: remove the old (at robot roomA), add (at robot roomB). The
state fact changes; the next applicable query will see the new state.

## Your turn
Old state given. Write the remove and the add.
Then:  python3 tools/check.py week10 --day 4
''',
r'''; Day 4.
(at robot roomA)

; 1) remove (at robot roomA)

; 2) add (at robot roomB)

''',
r'''; Day 4 key.
(at robot roomA)
!(remove-atom &self (at robot roomA))
!(add-atom &self (at robot roomB))
''')

day("day5-plan",
r'''# Day 5 -- mini-project: a two-step gate plan

Transitions (step s0 h s1) and (step s1 cx s2) describe applying H then
CNOT. plan2 joins two transitions sharing the middle state and answers
the gate sequence (h cx): the plan that reaches the Bell state s2.

## Your turn
Transitions given. Write plan2 and the two queries.
Then:  python3 tools/check.py week10 --day 5
''',
r'''; Day 5.
(step s0 h s1)
(step s1 cx s2)

; 1) teach plan2 = join two steps sharing middle state, answer ($g1 $g2)

; 2) ask plan2

; 3) which state does h lead to from any state? (step $s h $t) answer $t

''',
STEP + PLAN + "\n!(plan2)\n!(match &self (step $s h $t) $t)\n")

day("day6-review",
r'''# Day 6 -- review

Forward-derive grandparent, backward ancestor, applicable action, and the
gate plan. The grader checks the resulting space and answers.

## Your turn
Then:  python3 tools/check.py week10 --day 6
''',
r'''; Day 6.
(parent tom bob)
(parent bob ann)
(parent ann kim)
(at robot roomA)
(action move roomA roomB)
(step s0 h s1)
(step s1 cx s2)

; 1) forward-grandparent rule + call

; 2) ancestor rules (base + recursive)

; 3) applicable rule

; 4) plan2 rule

''',
PARENT + "(at robot roomA)\n(action move roomA roomB)\n" + STEP + FWD + ANC +
"(= (applicable $d) (match &self (, (at robot $s) (action move $s $d)) $d))\n" + PLAN +
"\n!(forward-grandparent)\n")

day("day7-mastery",
r'''# Day 7 -- mastery check

Forward derivation, backward ancestor, the gate plan, and an applied
state change. All green unlocks week 11.

## Your turn
Then:  python3 tools/check.py week10 --day 7
''',
r'''; Day 7.
(parent tom bob)
(parent bob ann)
(parent ann kim)
(at robot roomA)
(step s0 h s1)
(step s1 cx s2)

; 1) forward-grandparent rule + call

; 2) ancestor rules

; 3) plan2 rule

; 4) remove (at robot roomA)

; 5) add (at robot roomB)

''',
PARENT + "(at robot roomA)\n" + STEP + FWD + ANC + PLAN +
"\n!(forward-grandparent)\n!(remove-atom &self (at robot roomA))\n!(add-atom &self (at robot roomB))\n")

def main():
    for rel, c in F.items():
        p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c)
    rp = R / "ROADMAP.md"
    if rp.exists():
        rp.write_text(rp.read_text().replace(
            "Weeks 1-9 are authored; CI proves each key on every push.",
            "Weeks 1-10 are authored; CI proves each key on every push."))
    print(f"Added {len(F)} files (week 10 + CI).")
    print("Prove it:  python3 tools/check.py week10 --solution")

if __name__ == "__main__":
    main()