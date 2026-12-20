#!/usr/bin/env python3
"""add_week04.py -- Week 4: types. Also repairs the week03 README typo."""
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
      - run: python3 tools/prove_checker.py
'''

# repair the stray word from add_week03.py
F["course/week03/README.md"] = r'''# Week 3 -- Rules that call themselves

Recursion is how MeTTa loops. if chooses, case matches a value against
patterns, let names a middle result so you can reuse it. One idea a day.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | if: choose between two answers | day1-if |
| 2 | recursion: a rule that calls itself | day2-recursion |
| 3 | case: match a value against patterns | day3-case |
| 4 | let: name a middle result | day4-let |
| 5 | mini-project: fib + classify (recursion+let+case) | day5-fib |
| 6 | review | day6-review |
| 7 | mastery check (unlocks week 4) | day7-mastery |

Check one day:  python3 tools/check.py week03 --day 3
Check the week: python3 tools/check.py week03
'''

F["course/week04/README.md"] = r'''# Week 4 -- Saying what a thing IS

Types are claims about atoms. get-metatype tells you the atom KIND
(Symbol, Grounded, Expression, Variable). A bare (: x T) asserts a type;
get-type reads it back. (-> A B R) is a function type. One idea a day.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | the four atom kinds: get-metatype | day1-metatype |
| 2 | assert a type with (: x T) | day2-assert |
| 3 | function types: (-> ...) | day3-arrow |
| 4 | typing a rule, reading its type | day4-ruletype |
| 5 | mini-project: a typed knowledge base | day5-typedkb |
| 6 | review | day6-review |
| 7 | mastery check (unlocks week 5) | day7-mastery |

Check one day:  python3 tools/check.py week04 --day 3
Check the week: python3 tools/check.py week04
'''

F["course/week04/checks.json"] = json.dumps({
    "week": "week04",
    "days": {
        "day1-metatype": {"expect": ["Symbol","Grounded","Expression","Variable"]},
        "day2-assert":   {"expect": ["Fruit","Food"]},
        "day3-arrow":    {"expect": ["(-> Number Number)","42"]},
        "day4-ruletype": {"expect": ["(-> Number Number Number)","5","Expression"]},
        "day5-typedkb":  {"expect": ["(-> Symbol Symbol)","woof","Dog","Symbol"]},
        "day6-review":   {"expect": ["Symbol","Fruit","(-> Number Number)","42","Expression"]},
        "day7-mastery":  {"expect": ["Grounded","Food","(-> Number Number Number)","9","Variable","Expression"]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/week04/{folder}/"
    F[b+"README.md"] = readme; F[b+"exercise.metta"] = ex; F[b+"solution.metta"] = sol

day("day1-metatype",
r'''# Day 1 -- the four atom kinds

Every atom has a KIND, read with get-metatype:
a word is Symbol, a number is Grounded, (things in brackets) is Expression,
and $x is Variable. This is the skeleton of the language.

## Your turn
First query given. Write the other three.
Then:  python3 tools/check.py week04 --day 1
''',
r'''; Day 1.
!(get-metatype mango)

; 1) the kind of the number 5

; 2) the kind of (a b)

; 3) the kind of $x

''',
r'''; Day 1 key.
!(get-metatype mango)
!(get-metatype 5)
!(get-metatype (a b))
!(get-metatype $x)
''')

day("day2-assert",
r'''# Day 2 -- assert a type

A bare line (: mango Fruit) tells the space "mango is a Fruit". It is a
fact about a type, not a computation. get-type reads the claim back:
!(get-type mango) answers Fruit.

## Your turn
mango is asserted and queried. Assert and query chapati.
Then:  python3 tools/check.py week04 --day 2
''',
r'''; Day 2.
(: mango Fruit)
!(get-type mango)

; 1) assert chapati is a Food

; 2) ask the type of chapati

''',
r'''; Day 2 key.
(: mango Fruit)
(: chapati Food)

!(get-type mango)
!(get-type chapati)
''')

day("day3-arrow",
r'''# Day 3 -- function types

(-> Number Number) means "takes a Number, returns a Number". Assert it on
the function NAME: (: double (-> Number Number)). The rule still does the
work; the type is the contract. get-type double reads the contract back.

## Your turn
Assertion, rule, and get-type are given. Ask double of 21.
Then:  python3 tools/check.py week04 --day 3
''',
r'''; Day 3.
(: double (-> Number Number))
(= (double $x) (* 2 $x))
!(get-type double)

; 1) ask double of 21

''',
r'''; Day 3 key.
(: double (-> Number Number))
(= (double $x) (* 2 $x))

!(get-type double)
!(double 21)
''')

day("day4-ruletype",
r'''# Day 4 -- typing a rule

Two inputs, one output: (-> Number Number Number). Assert it on sum, define
sum, then read its type AND its result AND the kind of the call expression.
Three different questions about the same little rule.

## Your turn
Assertion, rule, get-type given. Write the other two queries.
Then:  python3 tools/check.py week04 --day 4
''',
r'''; Day 4.
(: sum (-> Number Number Number))
(= (sum $x $y) (+ $x $y))
!(get-type sum)

; 1) ask sum of 2 and 3

; 2) the KIND of the expression (sum 2 3)

''',
r'''; Day 4 key.
(: sum (-> Number Number Number))
(= (sum $x $y) (+ $x $y))

!(get-type sum)
!(sum 2 3)
!(get-metatype (sum 2 3))
''')

day("day5-typedkb",
r'''# Day 5 -- mini-project: a typed knowledge base

Combine types with week 1-2 lookups. Assert types for the pets and for the
lookup rule, keep the sound facts, then ask: the rule's type, a sound, a
pet's type, and a pet's kind. Types document; match still reasons.

## Your turn
Everything is given except three queries. Write them.
Then:  python3 tools/check.py week04 --day 5
''',
r'''; Day 5.
(: rex Dog)
(: whitie Cat)
(sound dog woof)
(sound cat meow)
(: sound-of (-> Symbol Symbol))
(= (sound-of $k) (match &self (sound $k $s) $s))
!(get-type sound-of)

; 1) what does a dog say? (sound-of)

; 2) the type of rex

; 3) the KIND of rex

''',
r'''; Day 5 key.
(: rex Dog)
(: whitie Cat)
(sound dog woof)
(sound cat meow)
(: sound-of (-> Symbol Symbol))
(= (sound-of $k) (match &self (sound $k $s) $s))

!(get-type sound-of)
!(sound-of dog)
!(get-type rex)
!(get-metatype rex)
''')

day("day6-review",
r'''# Day 6 -- review

Redo any FAILed day, then write the five queries. Claims and rule given.

## Your turn
Then:  python3 tools/check.py week04 --day 6
''',
r'''; Day 6. Given; write the queries.
(: mango Fruit)
(: double (-> Number Number))
(= (double $x) (* 2 $x))

; 1) kind of mango

; 2) type of mango

; 3) type of double

; 4) double of 21

; 5) kind of (a b)

''',
r'''; Day 6 key.
(: mango Fruit)
(: double (-> Number Number))
(= (double $x) (* 2 $x))

!(get-metatype mango)
!(get-type mango)
!(get-type double)
!(double 21)
!(get-metatype (a b))
''')

day("day7-mastery",
r'''# Day 7 -- mastery check

Everything from week 4, no hints. All green unlocks week 5.

## Your turn
Then:  python3 tools/check.py week04 --day 7
''',
r'''; Day 7. Given; write the six queries.
(: chapati Food)
(: sum (-> Number Number Number))
(= (sum $x $y) (+ $x $y))

; 1) kind of 7

; 2) type of chapati

; 3) type of sum

; 4) sum of 4 and 5

; 5) kind of $v

; 6) kind of (sum 4 5)

''',
r'''; Day 7 key.
(: chapati Food)
(: sum (-> Number Number Number))
(= (sum $x $y) (+ $x $y))

!(get-metatype 7)
!(get-type chapati)
!(get-type sum)
!(sum 4 5)
!(get-metatype $v)
!(get-metatype (sum 4 5))
''')

def main():
    for rel, c in F.items():
        p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c)
    rp = R / "ROADMAP.md"
    if rp.exists():
        rp.write_text(rp.read_text().replace(
            "Weeks 1-3 are built.",
            "Weeks 1-4 are authored; CI proves each key on every push."))
    print(f"Added {len(F)} files (week 4 + week03 README repair + CI).")
    print("Prove it:  python3 tools/check.py week03 --solution && python3 tools/check.py week04 --solution")

if __name__ == "__main__":
    main()