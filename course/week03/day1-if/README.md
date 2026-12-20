# Day 1 -- if chooses

(if cond then else) evaluates cond; if it is True you get then, else else.
Comparisons give True/False: (< $x 0), (> $a $b), (== $n 0).
So (if (< $x 0) (- 0 $x) $x) is absolute value.

## Your turn
abs and its first query are given. Write max2 and the rest.
Then:  python3 tools/check.py week03 --day 1
