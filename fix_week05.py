#!/usr/bin/env python3
"""fix_week05.py -- root-cause fix: collapse is not a default builtin in 0.2.10.
Rebuild days 3,4,6,7 on superpose/match/add/remove; defer collapse to week 8."""
import json, shutil
from pathlib import Path
R = Path(__file__).resolve().parent
W = R / "course/week05"
for old in ["day3-collapse", "day4-superpose"]:
    shutil.rmtree(W / old, ignore_errors=True)
F = {}

F["course/week05/README.md"] = r'''# Week 5 -- A space you can change

&self is a space: a bag of atoms you can grow and shrink at runtime.
add-atom puts a fact in; remove-atom takes one out; superpose spreads a
list into many answers; match returns many answers. (collapse, the
many->list direction, lives in the stdlib and arrives in week 8.)
The grader checks what the space HOLDS after your changes.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | add-atom: grow the space | day1-add |
| 2 | remove-atom: shrink the space | day2-remove |
| 3 | superpose: one list -> many answers | day3-superpose |
| 4 | many answers: match and a rule that returns them | day4-many |
| 5 | mini-project: a knowledge base that grows | day5-grow |
| 6 | review | day6-review |
| 7 | mastery check (unlocks week 6) | day7-mastery |

Check one day:  python3 tools/check.py week05 --day 3
Check the week: python3 tools/check.py week05
'''

F["course/week05/checks.json"] = json.dumps({
    "week": "week05",
    "days": {
        "day1-add": {"probes_only": True, "probes": [
            {"q": "!(match &self (likes amina $f) $f)", "expect": ["banana","mango"]},
            {"q": "!(match &self (likes joseph $f) $f)", "expect": ["chapati"]}]},
        "day2-remove": {"probes_only": True, "probes": [
            {"q": "!(match &self (color grass $c) $c)", "expect": []},
            {"q": "!(match &self (color sky $c) $c)", "expect": ["blue"]},
            {"q": "!(match &self (color $t red) $t)", "expect": ["blood"]}]},
        "day3-superpose": {"probes_only": True, "probes": [
            {"q": "!(spread)", "expect": ["banana","mango"]}]},
        "day4-many": {"probes_only": True, "probes": [
            {"q": "!(foods)", "expect": ["banana","chapati","mango"]},
            {"q": "!(spread-list)", "expect": ["banana","mango"]}]},
        "day5-grow": {"probes_only": True, "probes": [
            {"q": "!(grandparent-of ann)", "expect": ["tom"]},
            {"q": "!(match &self (parent tom $x) $x)", "expect": ["bob"]}]},
        "day6-review": {"probes_only": True, "probes": [
            {"q": "!(match &self (pet $p $k) $p)", "expect": ["rex"]},
            {"q": "!(pet-names)", "expect": ["rex"]}]},
        "day7-mastery": {"probes_only": True, "probes": [
            {"q": "!(amina-foods)", "expect": ["mango"]},
            {"q": "!(superpose (mango))", "expect": ["mango"]}]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/week05/{folder}/"
    F[b+"README.md"] = readme; F[b+"exercise.metta"] = ex; F[b+"solution.metta"] = sol

day("day3-superpose",
r'''# Day 3 -- superpose

superpose takes ONE list and spreads it into MANY answers.
(superpose (mango banana)) answers mango AND banana, separately. It is how
a rule returns several items one at a time. (The reverse, gathering many
answers into one list, is collapse; it ships with the stdlib in week 8.)

## Your turn
Write the spread rule and ask it.
Then:  python3 tools/check.py week05 --day 3
''',
r'''; Day 3.
; 1) teach spread = superpose of the list (mango banana)

; 2) ask spread

''',
r'''; Day 3 key.
(= (spread) (superpose (mango banana)))
!(spread)
''')

day("day4-many",
r'''# Day 4 -- many answers

match already returns many answers when many facts fit. A rule whose body
is a match returns them all: !(foods) answers every food amina likes.
Combine that with superpose of a literal list and you control both
directions of "many".

## Your turn
Facts, foods rule and its query are given. Write spread-list and ask it.
Then:  python3 tools/check.py week05 --day 4
''',
r'''; Day 4.
(likes amina mango)
(likes amina banana)
(likes amina chapati)
(= (foods) (match &self (likes amina $f) $f))
!(foods)

; 1) teach spread-list = superpose of (mango banana)

; 2) ask spread-list

''',
r'''; Day 4 key.
(likes amina mango)
(likes amina banana)
(likes amina chapati)
(= (foods) (match &self (likes amina $f) $f))
(= (spread-list) (superpose (mango banana)))

!(foods)
!(spread-list)
''')

day("day6-review",
r'''# Day 6 -- review

Add two pets, name them via a match rule, then remove one. The grader
checks what remains.

## Your turn
Then:  python3 tools/check.py week05 --day 6
''',
r'''; Day 6.
; 1) add: rex is a dog (pet fact)

; 2) add: whitie is a cat (pet fact)

; 3) teach pet-names = match for pet names

; 4) ask pet-names

; 5) remove: whitie is a cat

''',
r'''; Day 6 key.
!(add-atom &self (pet rex dog))
!(add-atom &self (pet whitie cat))
(= (pet-names) (match &self (pet $p $k) $p))
!(pet-names)
!(remove-atom &self (pet whitie cat))
''')

day("day7-mastery",
r'''# Day 7 -- mastery check

Grow, query, shrink, query again, then superpose a single-item list.
All green unlocks week 6.

## Your turn
Then:  python3 tools/check.py week05 --day 7
''',
r'''; Day 7.
; 1) add: amina likes mango

; 2) add: amina likes banana

; 3) teach amina-foods = match for amina's foods

; 4) ask amina-foods

; 5) remove: amina likes banana

; 6) ask amina-foods again

; 7) superpose the list (mango)

''',
r'''; Day 7 key.
!(add-atom &self (likes amina mango))
!(add-atom &self (likes amina banana))
(= (amina-foods) (match &self (likes amina $f) $f))
!(amina-foods)
!(remove-atom &self (likes amina banana))
!(amina-foods)
!(superpose (mango))
''')

for rel, c in F.items():
    p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c)
rp = R / "ROADMAP.md"
if rp.exists():
    t = rp.read_text()
    t = t.replace("| 5 | spaces, add/remove atoms, collapse/superpose | grow and shrink the space at runtime |",
                  "| 5 | spaces, add/remove atoms, superpose | grow and shrink the space at runtime |")
    t = t.replace("| 8 | the standard library, imports/modules, self-testing files |",
                  "| 8 | the standard library, imports/modules, collapse, self-testing files |")
    rp.write_text(t)
print("week05 rebuilt on proven constructs; collapse deferred to week 8.")