# Day 3 -- the comma-join

(, A B) inside match means "A AND B must both be true, and they can share
holes." So (, (parent $a $b) (parent $b $c)) finds a parent-of-a-parent:
the $b is the SAME person in both. The template ($a $c) answers the pair.
This is how the machine chains facts -- the thing you did by hand in week 1.

## Your turn
Facts are given. Write the two join queries.
Then:  python3 tools/check.py week02 --day 3
