#!/usr/bin/env python3
"""add_adv_week01.py -- Advanced Week 1: Standard Library (import!, lib_string, lib_memo)."""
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
      - run: python3 tools/check.py week11 --solution
      - run: python3 tools/check.py week12 --solution
      - run: python3 tools/check.py adv_week01 --solution
      - run: python3 tools/prove_checker.py
'''

F["course/adv_week01/README.md"] = r'''# Advanced Week 1 -- The Standard Library

Real MeTTa projects use `import!` to load shipped libraries. This week
covers `lib_string` (string operations) and `lib_memo` (memoization for
performance). We also re-test `collapse` here; if a library provides it,
we use it. If not, it stays deferred.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | `import!` and `lib_string` | day1-import |
| 2 | `format-time` and string length | day2-time |
| 3 | `lib_memo` and `memoize` | day3-memo |
| 4 | memoizing recursion | day4-memorec |
| 5 | mini-project: a memoized string processor | day5-proj |
| 6 | review | day6-review |
| 7 | mastery check | day7-mastery |

Check one day:  python3 tools/check.py adv_week01 --day 3
Check the week: python3 tools/check.py adv_week01
'''

F["course/adv_week01/checks.json"] = json.dumps({
    "week": "adv_week01",
    "days": {
        "day1-import": {"probes_only": True, "probes": [
            {"q": "!(string-length \"hello\")", "expect": ["5"]}]},
        "day2-time":    {"probes_only": True, "probes": [
            {"q": "!(string-length (format-time \"%Y\"))", "expect": ["4"]}]},
        "day3-memo":    {"probes_only": True, "probes": [
            {"q": "!(double 5)", "expect": ["10"]}]},
        "day4-memorec": {"probes_only": True, "probes": [
            {"q": "!(fib 10)", "expect": ["55"]}]},
        "day5-proj":    {"probes_only": True, "probes": [
            {"q": "!(process \"hi\")", "expect": ["2"]}]},
        "day6-review":  {"probes_only": True, "probes": [
            {"q": "!(string-length \"abc\")", "expect": ["3"]},
            {"q": "!(double 6)", "expect": ["12"]}]},
        "day7-mastery": {"probes_only": True, "probes": [
            {"q": "!(string-length (format-time \"%Y\"))", "expect": ["4"]},
            {"q": "!(fib 6)", "expect": ["8"]}]},
    }
}, indent=2) + "\n"

def day(folder, readme, ex, sol):
    b = f"course/adv_week01/{folder}/"
    F[b+"README.md"] = readme; F[b+"exercise.metta"] = ex; F[b+"solution.metta"] = sol

day("day1-import",
r'''# Day 1 -- import! and lib_string

`import!` loads a library into the current space. `lib_string` provides
string operations like `string-length`. The import returns `()` but
modifies the space so subsequent calls work.

## Your turn
Write the import and the query.
Then:  python3 tools/check.py adv_week01 --day 1
''',
r'''; Day 1.
; 1) import lib_string

; 2) ask string-length of "hello"

''',
r'''; Day 1 key.
!(import! &self (library lib_string))
!(string-length "hello")
''')

day("day2-time",
r'''# Day 2 -- format-time

`lib_string` also provides `format-time`, which formats the current time.
`"%Y"` gives the 4-digit year. `string-length` of that is 4.

## Your turn
Import is given. Write the query.
Then:  python3 tools/check.py adv_week01 --day 2
''',
r'''; Day 2.
!(import! &self (library lib_string))

; 1) ask string-length of (format-time "%Y")

''',
r'''; Day 2 key.
!(import! &self (library lib_string))
!(string-length (format-time "%Y"))
''')

day("day3-memo",
r'''# Day 3 -- lib_memo and memoize

`lib_memo` provides `memoize`. After `!(memoize double)`, calls to
`(double $x)` cache their results. This is critical for performance.

## Your turn
Import, rule, and memoize call given. Write the query.
Then:  python3 tools/check.py adv_week01 --day 3
''',
r'''; Day 3.
!(import! &self (library lib_memo))
(= (double $x) (+ $x $x))
!(memoize double)

; 1) ask double of 5

''',
r'''; Day 3 key.
!(import! &self (library lib_memo))
(= (double $x) (+ $x $x))
!(memoize double)
!(double 5)
''')

day("day4-memorec",
r'''# Day 4 -- memoizing recursion

Memoize a recursive rule like `fib`. The first call is slow; subsequent
calls with the same argument are instant. The answer is the same.

## Your turn
Import, rule, memoize call given. Write the query.
Then:  python3 tools/check.py adv_week01 --day 4
''',
r'''; Day 4.
!(import! &self (library lib_memo))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))
!(memoize fib)

; 1) ask fib of 10

''',
r'''; Day 4 key.
!(import! &self (library lib_memo))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))
!(memoize fib)
!(fib 10)
''')

day("day5-proj",
r'''# Day 5 -- mini-project: memoized string processor

Combine `lib_string` and `lib_memo`. Define a rule that computes the
length of a string, memoize it, then call it.

## Your turn
Imports given. Write the rule, memoize call, and query.
Then:  python3 tools/check.py adv_week01 --day 5
''',
r'''; Day 5.
!(import! &self (library lib_string))
!(import! &self (library lib_memo))

; 1) teach process $s = string-length $s

; 2) memoize process

; 3) ask process of "hi"

''',
r'''; Day 5 key.
!(import! &self (library lib_string))
!(import! &self (library lib_memo))
(= (process $s) (string-length $s))
!(memoize process)
!(process "hi")
''')

day("day6-review",
r'''# Day 6 -- review

Mixed: string length and a memoized double. No hints.

## Your turn
Then:  python3 tools/check.py adv_week01 --day 6
''',
r'''; Day 6.
!(import! &self (library lib_string))
!(import! &self (library lib_memo))
(= (double $x) (+ $x $x))
!(memoize double)

; 1) string-length of "abc"

; 2) double of 6

''',
r'''; Day 6 key.
!(import! &self (library lib_string))
!(import! &self (library lib_memo))
(= (double $x) (+ $x $x))
!(memoize double)
!(string-length "abc")
!(double 6)
''')

day("day7-mastery",
r'''# Day 7 -- mastery check

Format-time length and a memoized fib. All green completes Advanced Week 1.

## Your turn
Then:  python3 tools/check.py adv_week01 --day 7
''',
r'''; Day 7.
!(import! &self (library lib_string))
!(import! &self (library lib_memo))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))
!(memoize fib)

; 1) string-length of (format-time "%Y")

; 2) fib of 6

''',
r'''; Day 7 key.
!(import! &self (library lib_string))
!(import! &self (library lib_memo))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))
!(memoize fib)
!(string-length (format-time "%Y"))
!(fib 6)
''')

def main():
    for rel, c in F.items():
        p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c)
    rp = R / "ROADMAP.md"
    if rp.exists():
        t = rp.read_text()
        if "Advanced track" not in t:
            t += "\n## Advanced track (optional, post-spine)\n- Week A1: Standard library (import!, lib_string, lib_memo)\n- Week A2: PLN probabilistic logic\n- Week A3: Distributed atomspace\n- Week A4: MORK backend\n- Week A5: Performance tuning\n"
        rp.write_text(t)
    print(f"Added {len(F)} files (Advanced Week 1 + CI).")
    print("Prove it:  python3 tools/check.py adv_week01 --solution")

if __name__ == "__main__":
    main()