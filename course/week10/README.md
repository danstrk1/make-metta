# Week 10 -- Chaining and a tiny planner

Forward chaining derives new facts and asserts them (match whose template
calls add-atom). Backward chaining reduces a goal to subgoals (recursive
rules). A tiny planner joins state transitions into an action sequence --
here, the gate plan (h cx) that reaches the Bell state.

| Day | Idea | Sheet |
| --- | --- | --- |
| 1 | forward chaining: derive + assert | day1-forward |
| 2 | backward chaining: goals to subgoals | day2-backward |
| 3 | applicable actions: preconditions as joins | day3-applicable |
| 4 | applying an action: remove + add state | day4-apply |
| 5 | mini-project: a two-step quantum gate plan | day5-plan |
| 6 | review | day6-review |
| 7 | mastery check (unlocks week 11) | day7-mastery |

Check one day:  python3 tools/check.py week10 --day 3
Check the week: python3 tools/check.py week10
