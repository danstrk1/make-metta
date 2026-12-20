# Week 8 -- Self-testing programs

The MesTTo corpus's big idea: every file checks itself. You write a check
rule in pure MeTTa, then assert your own answers. A self-testing file says
pass when it is right and shows (mismatch got want) when it is wrong.
Plus a tour of the proven core library, and a self-test on the Bell bridge.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | write your own check rule | day1-check |
| 2 | check rules and matches | day2-checkmatch |
| 3 | core-library tour: size-atom, metatype, superpose | day3-tour |
| 4 | self-testing recursion | day4-checkrec |
| 5 | mini-project: a self-testing knowledge base | day5-selfkb |
| 6 | review (including a deliberate mismatch) | day6-review |
| 7 | mastery check (unlocks week 9) | day7-mastery |

Check one day:  python3 tools/check.py week08 --day 3
Check the week: python3 tools/check.py week08
