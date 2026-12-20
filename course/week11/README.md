# Week 11 -- Under the hood: read the engine

The interpreter's own test suite drives MeTTa().run(...) and asserts the
result -- exactly the shape of our check.py. This week you reproduce core
interpreter behaviors as your own tests. Read alongside:
https://github.com/trueagi-io/hyperon-experimental (its Python test suite).
These exercises are MODELED ON that suite's shape, not verbatim copies.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | how match binds variables | day1-matchbind |
| 2 | how grounded ops reduce (and when they don't) | day2-grounded |
| 3 | how types are read | day3-types |
| 4 | how non-determinism spreads | day4-nondet |
| 5 | mini-project: your own interpreter test file | day5-selftest |
| 6 | review | day6-review |
| 7 | mastery check (unlocks week 12) | day7-mastery |

Check one day:  python3 tools/check.py week11 --day 3
Check the week: python3 tools/check.py week11
