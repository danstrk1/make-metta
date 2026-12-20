# Day 5 -- mini-project: a two-step gate plan

Transitions (step s0 h s1) and (step s1 cx s2) describe applying H then
CNOT. plan2 joins two transitions sharing the middle state and answers
the gate sequence (h cx): the plan that reaches the Bell state s2.

## Your turn
Transitions given. Write plan2 and the two queries.
Then:  python3 tools/check.py week10 --day 5
