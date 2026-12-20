# Day 5 -- the gate plan

plan2 joins two transitions into the gate sequence (h cx). Self-test its
length and the state h leads to.

IMPORTANT (evaluation order): a grounded op like size-atom does NOT reduce
a rule call in its argument position. (size-atom (plan2)) would measure the
literal call (1 child). Bind first: (let $p (plan2) (size-atom $p)) = 2.

## Your turn
Transitions and check given. Write plan2 and the two self-tests.
Then:  python3 tools/check.py week12 --day 5
