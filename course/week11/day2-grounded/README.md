# Day 2 -- how grounded ops reduce

A grounded op runs only with grounded args. (py-inc 41) reduces to 42;
(py-inc bell) with a bare SYMBOL stays unevaluated. Assert both: the pass
and the literal unevaluated expression. This is interpreter behavior.

## Your turn
check given. Write the two queries.
Then:  python3 tools/check.py week11 --day 2
