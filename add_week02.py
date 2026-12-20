#!/usr/bin/env python3
"""add_week05.py -- Week 5: spaces, add/remove, collapse, superpose.
Adds probes_only grading (checks observable space state, not return shapes)."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent
F = {}

F["tools/check.py"] = r'''#!/usr/bin/env python3
"""The grader. Runs your sheet, compares the answers it prints.
Usage: python3 tools/check.py week01 [--day N] [--solution] [--root PATH]
Answers compared as a sorted multiset. probes_only days ignore the sheet's
direct output and grade observable space state via probes instead.
--solution grades the answer key (CI). It never unlocks your week.
"""
import argparse, json, sys, time
from pathlib import Path

def flat(m, src):
    out = m.run(src)
    return sorted(str(a) for interp in out for a in interp)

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
      - run: python3 tools/prove_checker.py
'''

F["course/week05/README.md"] = r'''# Week 5 -- A space you can change

&self is a space: a bag of atoms you can grow and shrink at runtime.
add-atom puts a fact in; remove-atom takes one out; collapse gathers many
answers into one list; superpose spreads a list back into many answers.
This week the grader checks what the space HOLDS after your changes.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | add-atom: grow the space | day1-add |
| 2 | remove-atom: shrink the space | day2-remove |
| 3 | collapse: many answers -> one list | day3-collapse |
| 4 | superpose: one list -> many answers | day4-superpose |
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
        "day3-collapse": {"probes_only": True, "probes": [
            {"q": "!(size-atom (all-likes))", "expect": ["3"]},
            {"q": "!(match &self (likes amina $f) $f)", "expect": ["banana","chapati","mango"]}]},
        "day4-superpose": {"probes_only": True, "probes": [
            {"q": "!(spread)", "expect": ["banana","mango"]}]},
        "day5-grow": {"probes_only": True, "probes": [
            {"q": "!(grandparent-of ann)", "expect": ["tom"]},
            {"q": "!(match &self (parent tom $x) $x)", "expect": ["bob"]}]},
        "day6-review": {"probes_only": True, "probes": [
            {"q": "!(match &self (pet $p $k) $p)", "expect": ["rex"]},
            {"q": "!(size-atom (collapse (match &self (pet $p $k) $p)))", "expect": ["1"]}]},
        "day7-mastery": {"probes_only": True, "probes": [
            {"q": "!(count-likes)", "expect": ["1"]},
            {"q": "!(match &self (likes amina $f) $f)", "expect": ["mango"]}]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/week05/{folder}/"
    F[b+"README.md"] = readme; F[b+"exercise.metta"] = ex; F[b+"solution.metta"] = sol

day("day1-add",
r'''# Day 1 -- add-atom

A bare (likes amina mango) adds a fact when the file loads. add-atom adds
one at RUNTIME, from inside a computation: !(add-atom &self (likes amina
banana)). After it runs, the space really holds the new fact.

## Your turn
One add is given. Write the second.
Then:  python3 tools/check.py week05 --day 1
''',
r'''; Day 1.
(likes amina mango)
!(add-atom &self (likes amina banana))

; 1) add: joseph likes chapati

''',
r'''; Day 1 key.
(likes amina mango)
!(add-atom &self (likes amina banana))
!(add-atom &self (likes joseph chapati))
''')

day("day2-remove",
r'''# Day 2 -- remove-atom

remove-atom takes a fact OUT of the space: !(remove-atom &self (color grass
green)). After it runs, matching for that fact finds nothing, while the
other facts stay. Removing is how a knowledge base forgets.

## Your turn
Facts given. Write the remove.
Then:  python3 tools/check.py week05 --day 2
''',
r'''; Day 2.
(color sky blue)
(color grass green)
(color blood red)

; 1) remove the fact that grass is green

''',
r'''; Day 2 key.
(color sky blue)
(color grass green)
(color blood red)

!(remove-atom &self (color grass green))
''')

day("day3-collapse",
r'''# Day 3 -- collapse

match can answer many times. collapse gathers ALL those answers into ONE
list atom: (collapse (match ...)) -> (mango banana chapati). Order is not
guaranteed, so we measure with size-atom, not by reading the list.

## Your turn
Facts given. Write the all-likes rule and ask it.
Then:  python3 tools/check.py week05 --day 3
''',
r'''; Day 3.
(likes amina mango)
(likes amina banana)
(likes amina chapati)

; 1) teach all-likes = collapse of the match for amina's foods

; 2) ask all-likes

''',
r'''; Day 3 key.
(likes amina mango)
(likes amina banana)
(likes amina chapati)

(= (all-likes) (collapse (match &self (likes amina $f) $f)))
!(all-likes)
''')

day("day4-superpose",
r'''# Day 4 -- superpose

superpose is collapse's mirror: it takes ONE list and spreads it into MANY
answers. (superpose (collapse (match ...))) turns the gathered list back
into separate answers, so a rule can return each item individually.

## Your turn
Facts given. Write the spread rule and ask it.
Then:  python3 tools/check.py week05 --day 4
''',
r'''; Day 4.
(likes amina mango)
(likes amina banana)

; 1) teach spread = superpose of collapse of the match for amina's foods

; 2) ask spread

''',
r'''; Day 4 key.
(likes amina mango)
(likes amina banana)

(= (spread) (superpose (collapse (match &self (likes amina $f) $f))))
!(spread)
''')

day("day5-grow",
r'''# Day 5 -- mini-project: a knowledge base that grows

Build the family tree AT RUNTIME with add-atom, then reuse week 2's join
rule to reason over it. The space starts empty; your adds fill it; the
rule chains what you added. This is a living knowledge base.

## Your turn
The join rule is given. Write the two adds and the query.
Then:  python3 tools/check.py week05 --day 5
''',
r'''; Day 5.
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))

; 1) add: tom is parent of bob

; 2) add: bob is parent of ann

; 3) ask grandparent-of ann

''',
r'''; Day 5 key.
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))

!(add-atom &self (parent tom bob))
!(add-atom &self (parent bob ann))
!(grandparent-of ann)
''')

day("day6-review",
r'''# Day 6 -- review

Redo any FAILed day, then this mixed sheet: add two pets, spread them,
remove one. The grader checks what remains.

## Your turn
Then:  python3 tools/check.py week05 --day 6
''',
r'''; Day 6.
; 1) add: rex is a dog (pet fact)

; 2) add: whitie is a cat (pet fact)

; 3) teach pets = superpose of collapse of match for pet names

; 4) ask pets

; 5) remove: whitie is a cat

''',
r'''; Day 6 key.
!(add-atom &self (pet rex dog))
!(add-atom &self (pet whitie cat))
(= (pets) (superpose (collapse (match &self (pet $p $k) $p))))
!(pets)
!(remove-atom &self (pet whitie cat))
''')

day("day7-mastery",
r'''# Day 7 -- mastery check

Grow, measure, shrink, measure again. All green unlocks week 6.

## Your turn
Then:  python3 tools/check.py week05 --day 7
''',
r'''; Day 7.
; 1) add: amina likes mango

; 2) add: amina likes banana

; 3) teach count-likes = size-atom of collapse of match for amina's foods

; 4) ask count-likes

; 5) remove: amina likes banana

; 6) ask count-likes again

''',
r'''; Day 7 key.
!(add-atom &self (likes amina mango))
!(add-atom &self (likes amina banana))
(= (count-likes) (size-atom (collapse (match &self (likes amina $f) $f))))
!(count-likes)
!(remove-atom &self (likes amina banana))
!(count-likes)
''')

def main():
    for rel, c in F.items():
        p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c)
    rp = R / "ROADMAP.md"
    if rp.exists():
        t = rp.read_text()
        t = t.replace("Weeks 1-4 are authored; CI proves each key on every push.",
                      "Weeks 1-5 are authored; CI proves each key on every push.")
        t = t.replace("| 5 | spaces, add/remove atoms, collapse/superpose, imports | grow the space at runtime, organize a program |",
                      "| 5 | spaces, add/remove atoms, collapse/superpose | grow and shrink the space at runtime |")
        t = t.replace("| 8 | the standard library, self-testing files | test your own code like the MesTTo corpus |",
                      "| 8 | the standard library, imports/modules, self-testing files | test your own code like the MesTTo corpus |")
        rp.write_text(t)
    print(f"Added {len(F)} files (week 5 + probes_only grader + CI).")
    print("Prove it:  python3 tools/check.py week05 --solution")

if __name__ == "__main__":
    main()