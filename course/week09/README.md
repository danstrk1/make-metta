# Week 9 -- Thinking in relations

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
