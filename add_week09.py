#!/usr/bin/env python3
"""add_week09.py -- Week 9: relational logic, conjunction/disjunction, unification-as-binding."""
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
      - run: python3 tools/prove_checker.py
'''

F["course/week09/README.md"] = r'''# Week 9 -- Thinking in relations

Prolog-style logic in MeTTa. Facts are relations; queries are goals.
Conjunction = the comma-join (AND), where a shared variable must unify
(bind to the same value in both patterns). Disjunction = two rules for
one predicate (OR). Recursion = relations like ancestor.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | relations and goals | day1-goals |
| 2 | conjunction: AND, and unification as shared binding | day2-and |
| 3 | disjunction: OR via two rules | day3-or |
| 4 | recursive relations: ancestor | day4-ancestor |
| 5 | mini-project: deduce by joining | day5-deduce |
| 6 | review | day6-review |
| 7 | mastery check (unlocks week 10) | day7-mastery |

Check one day:  python3 tools/check.py week09 --day 3
Check the week: python3 tools/check.py week09
'''

F["course/week09/checks.json"] = json.dumps({
    "week": "week09",
    "days": {
        "day1-goals":    {"expect": ["bob","liz","bob"]},
        "day2-and":      {"expect": ["(tom ann)","(bob kim)","ann"]},
        "day3-or":       {"expect": ["bob","liz","kim","bob"]},
        "day4-ancestor": {"expect": ["ann","kim","kim"]},
        "day5-deduce":   {"expect": ["(amina yellow)","amina"]},
        "day6-review":   {"expect": ["bob","liz","(tom ann)","(bob kim)","kim","kim","bob"]},
        "day7-mastery":  {"expect": ["bob","ann","ann","bob","liz","amina"]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/week09/{folder}/"
    F[b+"README.md"] = readme; F[b+"exercise.metta"] = ex; F[b+"solution.metta"] = sol

day("day1-goals",
r'''# Day 1 -- relations and goals

A fact (parent tom bob) is a relation. A query is a goal: "find c such
that parent tom c". Holes can sit in any argument; match fills them.

## Your turn
Facts given. Write the two goals.
Then:  python3 tools/check.py week09 --day 1
''',
r'''; Day 1.
(parent tom bob)
(parent bob ann)
(parent tom liz)

; 1) every child of tom

; 2) who is a parent of ann?

''',
r'''; Day 1 key.
(parent tom bob)
(parent bob ann)
(parent tom liz)

!(match &self (parent tom $c) $c)
!(match &self (parent $p ann) $p)
''')

day("day2-and",
r'''# Day 2 -- AND, and unification

(, A B) means A AND B. The shared $b must be the SAME person in both
patterns -- that consistent binding is unification. It is what makes a
join a join and not two independent searches.

## Your turn
Facts given. Write the two joins.
Then:  python3 tools/check.py week09 --day 2
''',
r'''; Day 2.
(parent tom bob)
(parent bob ann)
(parent ann kim)

; 1) every grandparent pair ($a $c)

; 2) tom's grandchild: (, (parent tom $b) (parent $b $c)) answer $c

''',
r'''; Day 2 key.
(parent tom bob)
(parent bob ann)
(parent ann kim)

!(match &self (, (parent $a $b) (parent $b $c)) ($a $c))
!(match &self (, (parent tom $b) (parent $b $c)) $c)
''')

day("day3-or",
r'''# Day 3 -- OR via two rules

Two = rules for one predicate mean OR: related holds if a is parent of b,
OR b is parent of a. MeTTa keeps both and answers with each.

## Your turn
Facts and the first related rule are given. Write the second rule + goals.
Then:  python3 tools/check.py week09 --day 3
''',
r'''; Day 3.
(parent tom bob)
(parent tom liz)
(parent bob ann)
(parent ann kim)
(= (related $a $b) (match &self (parent $a $b) $b))

; 1) second related rule: b is parent of a

; 2) ask related tom $x

; 3) ask related ann $x

''',
r'''; Day 3 key.
(parent tom bob)
(parent tom liz)
(parent bob ann)
(parent ann kim)
(= (related $a $b) (match &self (parent $a $b) $b))
(= (related $a $b) (match &self (parent $b $a) $b))

!(related tom $x)
!(related ann $x)
''')

day("day4-ancestor",
r'''# Day 4 -- recursive relations

ancestor = parent, OR parent of an ancestor. Two rules, one recursive.
This is the relational way to say "reachable by parent hops".

## Your turn
Facts and the base rule given. Write the recursive rule + three goals.
Then:  python3 tools/check.py week09 --day 4
''',
r'''; Day 4.
(parent tom bob)
(parent bob ann)
(parent ann kim)
(= (ancestor $a $b) (match &self (parent $a $b) $b))

; 1) recursive ancestor: parent $a $m then (ancestor $m $b)

; 2) ask ancestor tom ann

; 3) ask ancestor tom kim

; 4) ask ancestor bob kim

''',
r'''; Day 4 key.
(parent tom bob)
(parent bob ann)
(parent ann kim)
(= (ancestor $a $b) (match &self (parent $a $b) $b))
(= (ancestor $a $b) (match &self (parent $a $m) (ancestor $m $b)))

!(ancestor tom ann)
!(ancestor tom kim)
!(ancestor bob kim)
''')

day("day5-deduce",
r'''# Day 5 -- mini-project: deduce by joining

Join two relations to deduce a new one: food-color links a person to the
color of the food they like. Then ask who likes a yellow food. The KB
deduces; you never stored food-color as a fact.

## Your turn
Facts given. Write food-color and the two goals.
Then:  python3 tools/check.py week09 --day 5
''',
r'''; Day 5.
(likes amina mango)
(likes joseph chapati)
(color mango yellow)
(color chapati brown)

; 1) teach food-color $p $c = join (likes $p $f) (color $f $c) answer ($p $c)

; 2) ask food-color amina $c

; 3) who likes a yellow food? join and answer $p

''',
r'''; Day 5 key.
(likes amina mango)
(likes joseph chapati)
(color mango yellow)
(color chapati brown)
(= (food-color $p $c) (match &self (, (likes $p $f) (color $f $c)) ($p $c)))

!(food-color amina $c)
!(match &self (, (likes $p $f) (color $f yellow)) $p)
''')

day("day6-review",
r'''# Day 6 -- review

Goals, a join, a recursive ancestor, and an OR predicate. No hints.

## Your turn
Then:  python3 tools/check.py week09 --day 6
''',
r'''; Day 6.
(parent tom bob)
(parent tom liz)
(parent bob ann)
(parent ann kim)
(= (ancestor $a $b) (match &self (parent $a $b) $b))
(= (ancestor $a $b) (match &self (parent $a $m) (ancestor $m $b)))
(= (related $a $b) (match &self (parent $a $b) $b))
(= (related $a $b) (match &self (parent $b $a) $b))

; 1) every child of tom

; 2) every grandparent pair

; 3) ancestor tom kim

; 4) related ann $x

''',
r'''; Day 6 key.
(parent tom bob)
(parent tom liz)
(parent bob ann)
(parent ann kim)
(= (ancestor $a $b) (match &self (parent $a $b) $b))
(= (ancestor $a $b) (match &self (parent $a $m) (ancestor $m $b)))
(= (related $a $b) (match &self (parent $a $b) $b))
(= (related $a $b) (match &self (parent $b $a) $b))

!(match &self (parent tom $c) $c)
!(match &self (, (parent $a $b) (parent $b $c)) ($a $c))
!(ancestor tom kim)
!(related ann $x)
''')

day("day7-mastery",
r'''# Day 7 -- mastery check

A goal, a join, an ancestor, an OR predicate, and a deduction join.
All green unlocks week 10.

## Your turn
Then:  python3 tools/check.py week09 --day 7
''',
r'''; Day 7.
(parent tom bob)
(parent tom liz)
(parent bob ann)
(parent ann kim)
(likes amina mango)
(color mango yellow)
(= (ancestor $a $b) (match &self (parent $a $b) $b))
(= (ancestor $a $b) (match &self (parent $a $m) (ancestor $m $b)))
(= (related $a $b) (match &self (parent $a $b) $b))
(= (related $a $b) (match &self (parent $b $a) $b))

; 1) who is a parent of ann?

; 2) tom's grandchild

; 3) ancestor bob ann

; 4) related tom $x

; 5) who likes a yellow food?

''',
r'''; Day 7 key.
(parent tom bob)
(parent tom liz)
(parent bob ann)
(parent ann kim)
(likes amina mango)
(color mango yellow)
(= (ancestor $a $b) (match &self (parent $a $b) $b))
(= (ancestor $a $b) (match &self (parent $a $m) (ancestor $m $b)))
(= (related $a $b) (match &self (parent $a $b) $b))
(= (related $a $b) (match &self (parent $b $a) $b))

!(match &self (parent $p ann) $p)
!(match &self (, (parent tom $b) (parent $b $c)) $c)
!(ancestor bob ann)
!(related tom $x)
!(match &self (, (likes $p $f) (color $f yellow)) $p)
''')

def main():
    for rel, c in F.items():
        p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c)
    rp = R / "ROADMAP.md"
    if rp.exists():
        rp.write_text(rp.read_text().replace(
            "Weeks 1-8 are authored; CI proves each key on every push.",
            "Weeks 1-9 are authored; CI proves each key on every push."))
    print(f"Added {len(F)} files (week 9 + CI).")
    print("Prove it:  python3 tools/check.py week09 --solution")

if __name__ == "__main__":
    main()