# Week 1 Hooks

Each hook is a graded Break example with no result. The next day's Observe
example contains the same query after adding the missing fact or evaluation
request. `python3 tools/check_hooks.py` checks the ledger against the example
files and `checks.json`; CI also grades every example output.

| From | Query | Today | Resolves in | Then |
| --- | --- | --- | --- | --- |
| [day1-atoms/example3.metta](course/week01/day1-atoms/example3.metta) | `(+ 40 2)` | no result | [day2-ask/example1.metta](course/week01/day2-ask/example1.metta) | `42` |
| [day2-ask/example3.metta](course/week01/day2-ask/example3.metta) | `(* 4 (+ 1 2))` | no result | [day3-match/example1.metta](course/week01/day3-match/example1.metta) | `12` |
| [day3-match/example3.metta](course/week01/day3-match/example3.metta) | `!(match &self (color ocean $c) $c)` | no result | [day4-rules/example1.metta](course/week01/day4-rules/example1.metta) | `blue` |
| [day4-rules/example3.metta](course/week01/day4-rules/example3.metta) | `!(match &self (sound dog $s) $s)` | no result | [day5-mini-project/example1.metta](course/week01/day5-mini-project/example1.metta) | `woof` |
| [day5-mini-project/example3.metta](course/week01/day5-mini-project/example3.metta) | `!(match &self (sound fish $s) $s)` | no result | [day6-review/example1.metta](course/week01/day6-review/example1.metta) | `splash` |
| [day6-review/example3.metta](course/week01/day6-review/example3.metta) | `!(match &self (pet nala $kind) $kind)` | no result | [day7-mastery/example1.metta](course/week01/day7-mastery/example1.metta) | `cat` |