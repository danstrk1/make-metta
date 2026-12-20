# Day 2 -- recursion

A rule may call itself. Give it a BASE case (stop) and a STEP case (shrink).
factorial: if n is 0 answer 1, else n * factorial(n-1). The if is what stops
the recursion. sum-to-n is the same shape with + instead of *.

## Your turn
fac and fac(5) are given. Write sumto and the rest.
Then:  python3 tools/check.py week03 --day 2
