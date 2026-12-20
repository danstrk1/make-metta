#!/usr/bin/env python3
"""add_week02.py -- adds Week 2 and the gate fix. Run once from the repo root."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent
F = {}

# --- gate fix: CI (--solution) may grade any week; learners stay gated ---
F["tools/check.py"] = r'''#!/usr/bin/env python3
"""The grader. Runs your sheet, compares the answers it prints.
Usage: python3 tools/check.py week01 [--day N] [--solution] [--root PATH]
Answers are compared as a sorted multiset: order does not matter.
--solution grades the answer key (CI does this). It never unlocks your week.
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

    # Mastery gate for LEARNERS only. CI (--solution) bypasses it.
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
        want = sorted(spec["expect"])
        problems = []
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
            print(f"{day}: PASS ({len(want)} answers)")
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
      - run: pip install hyperon
      - run: python3 tools/doctor.py
      - run: python3 tools/check.py week01 --solution
      - run: python3 tools/check.py week02 --solution
      - run: python3 tools/prove_checker.py
'''

F["course/week02/README.md"] = r'''# Week 2 -- Many answers, and joining facts

Week 1: you chained facts by hand. This week the machine does it.
One idea a day. Do the sheet, run the checker, fix until green.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | match can return MANY answers | day1-many |
| 2 | two rules for one name = two answers | day2-rules |
| 3 | the comma-join: (, A B) chains two facts | day3-join |
| 4 | a rule whose body is a join | day4-joinrule |
| 5 | mini-project: a family tree that reasons | day5-family |
| 6 | review | day6-review |
| 7 | mastery check (unlocks week 3) | day7-mastery |

Check one day:  python3 tools/check.py week02 --day 3
Check the week: python3 tools/check.py week02
'''

F["course/week02/checks.json"] = json.dumps({
    "week": "week02",
    "days": {
        "day1-many":   {"expect": ["mango","banana","chapati","amina","joseph"]},
        "day2-rules":  {"expect": ["happy","tired","5"]},
        "day3-join":   {"expect": ["(tom ann)","(bob kim)","bob"]},
        "day4-joinrule":{"expect": ["(tom ann)","(bob kim)","bob"]},
        "day5-family": {"expect": ["(tom kim)","bob"]},
        "day6-review": {"expect": ["mango","banana","chapati","happy","tired","(tom ann)","(bob kim)"]},
        "day7-mastery":{"expect": ["chapati","happy","tired","(tom ann)","(bob kim)","bob","10"]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/week02/{folder}/"
    F[b+"README.md"] = readme; F[b+"exercise.metta"] = ex; F[b+"solution.metta"] = sol

day("day1-many",
r'''# Day 1 -- match returns MANY answers

In week 1 each query had one answer. But match finds EVERY fact that fits.
If amina likes three foods, (match &self (likes amina $f) $f) answers all
three. The hole can sit in other places too: (likes $p chapati) asks
"who likes chapati?" and answers every person who does.

## Your turn
Facts are given. Write the two queries.
Then:  python3 tools/check.py week02 --day 1
''',
r'''; Day 1. Facts:
(likes amina mango)
(likes amina banana)
(likes amina chapati)
(likes joseph chapati)

; 1) everything amina likes

; 2) everyone who likes chapati

''',
r'''; Day 1 key.
(likes amina mango)
(likes amina banana)
(likes amina chapati)
(likes joseph chapati)

!(match &self (likes amina $f) $f)
!(match &self (likes $p chapati) $p)
''')

day("day2-rules",
r'''# Day 2 -- two rules, two answers

A name can have MORE THAN ONE = rule. MeTTa keeps them all and answers
with each. (= (mood) happy) and (= (mood) tired) mean !(mood) answers
happy AND tired. This is non-determinism: the machine holds several
truths at once. Ordinary single rules still work: (next $n) = n+1.

## Your turn
mood is taught. Write the next rule and the two queries.
Then:  python3 tools/check.py week02 --day 2
''',
r'''; Day 2.
(= (mood) happy)
(= (mood) tired)

; 1) ask mood

; 2) teach next: (next $n) works out n + 1

; 3) ask next of 4

''',
r'''; Day 2 key.
(= (mood) happy)
(= (mood) tired)
(= (next $n) (+ $n 1))

!(mood)
!(next 4)
''')

day("day3-join",
r'''# Day 3 -- the comma-join

(, A B) inside match means "A AND B must both be true, and they can share
holes." So (, (parent $a $b) (parent $b $c)) finds a parent-of-a-parent:
the $b is the SAME person in both. The template ($a $c) answers the pair.
This is how the machine chains facts -- the thing you did by hand in week 1.

## Your turn
Facts are given. Write the two join queries.
Then:  python3 tools/check.py week02 --day 3
''',
r'''; Day 3. Facts:
(parent tom bob)
(parent bob ann)
(parent ann kim)

; 1) every grandparent pair: (, (parent $a $b) (parent $b $c)) answer ($a $c)

; 2) who is a grandparent of kim? same join but answer $a, and fix $c to kim

''',
r'''; Day 3 key.
(parent tom bob)
(parent bob ann)
(parent ann kim)

!(match &self (, (parent $a $b) (parent $b $c)) ($a $c))
!(match &self (, (parent $a $b) (parent $b kim)) $a)
''')

day("day4-joinrule",
r'''# Day 4 -- a rule whose body is a join

Put the join inside a rule and you get a reusable reasoner:
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))
Now !(grandparent-of kim) answers bob, and you can ask about anyone.
A rule that returns all pairs is just as easy: (= (grandparents) ...).

## Your turn
Facts and grandparents are given. Write grandparent-of and the queries.
Then:  python3 tools/check.py week02 --day 4
''',
r'''; Day 4.
(parent tom bob)
(parent bob ann)
(parent ann kim)

(= (grandparents) (match &self (, (parent $a $b) (parent $b $c)) ($a $c)))

; 1) teach grandparent-of: body is the join, answer $a

; 2) ask grandparents

; 3) ask grandparent-of kim

''',
r'''; Day 4 key.
(parent tom bob)
(parent bob ann)
(parent ann kim)

(= (grandparents) (match &self (, (parent $a $b) (parent $b $c)) ($a $c)))
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))

!(grandparents)
!(grandparent-of kim)
''')

day("day5-family",
r'''# Day 5 -- mini-project: a family tree that reasons

Three joins chain three facts: (, (parent $a $b) (parent $b $c) (parent $c $d))
is a great-grandparent. Combine it with the grandparent-of rule and your
little knowledge base answers real questions about real people.

## Your turn
Facts and grandparent-of are given. Write the two queries.
Then:  python3 tools/check.py week02 --day 5
''',
r'''; Day 5.
(parent tom bob)
(parent bob ann)
(parent ann kim)

(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))

; 1) the great-grandparent pair: three joins, answer ($a $d)

; 2) ask grandparent-of kim

''',
r'''; Day 5 key.
(parent tom bob)
(parent bob ann)
(parent ann kim)

(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))

!(match &self (, (parent $a $b) (parent $b $c) (parent $c $d)) ($a $d))
!(grandparent-of kim)
''')

day("day6-review",
r'''# Day 6 -- review

Redo any day that FAILed, then this mixed sheet with no hints.

## Your turn
Then:  python3 tools/check.py week02 --day 6
''',
r'''; Day 6. No hints.
(likes amina mango)
(likes amina banana)
(likes amina chapati)
(= (mood) happy)
(= (mood) tired)
(parent tom bob)
(parent bob ann)
(parent ann kim)

; 1) everything amina likes

; 2) ask mood

; 3) every grandparent pair

''',
r'''; Day 6 key.
(likes amina mango)
(likes amina banana)
(likes amina chapati)
(= (mood) happy)
(= (mood) tired)
(parent tom bob)
(parent bob ann)
(parent ann kim)

!(match &self (likes amina $f) $f)
!(mood)
!(match &self (, (parent $a $b) (parent $b $c)) ($a $c))
''')

day("day7-mastery",
r'''# Day 7 -- mastery check

Everything from week 2, no hints. All green unlocks week 3.

## Your turn
Then:  python3 tools/check.py week02 --day 7
''',
r'''; Day 7. Mastery.
(likes joseph chapati)
(= (mood) happy)
(= (mood) tired)
(= (next $n) (+ $n 1))
(parent tom bob)
(parent bob ann)
(parent ann kim)
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))

; 1) what joseph likes

; 2) ask mood

; 3) every grandparent pair

; 4) ask grandparent-of kim

; 5) ask next of 9

''',
r'''; Day 7 key.
(likes joseph chapati)
(= (mood) happy)
(= (mood) tired)
(= (next $n) (+ $n 1))
(parent tom bob)
(parent bob ann)
(parent ann kim)
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))

!(match &self (likes joseph $f) $f)
!(mood)
!(match &self (, (parent $a $b) (parent $b $c)) ($a $c))
!(grandparent-of kim)
!(next 9)
''')

def main():
    for rel, content in F.items():
        p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content)
    rp = R / "ROADMAP.md"
    if rp.exists():
        rp.write_text(rp.read_text().replace("Week 1 is built.", "Weeks 1-2 are built."))
    print(f"Added {len(F)} files (week 2 + gate fix + CI).")
    print("Prove it:  python3 tools/check.py week02 --solution")
    print("Learn it:  pass week01 day7 first, then python3 tools/check.py week02 --day 1")

if __name__ == "__main__":
    main()