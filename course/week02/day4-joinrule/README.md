# Day 4 -- a rule whose body is a join

Put the join inside a rule and you get a reusable reasoner:
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))
Now !(grandparent-of kim) answers bob, and you can ask about anyone.
A rule that returns all pairs is just as easy: (= (grandparents) ...).

## Your turn
Facts and grandparents are given. Write grandparent-of and the queries.
Then:  python3 tools/check.py week02 --day 4
