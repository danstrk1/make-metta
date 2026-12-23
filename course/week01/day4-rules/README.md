# Day 4 -- Teach a rule with =

Previously on: `match` found facts by shape. Cold open: can one rule answer a
whole family of calculations?

Facts are things that are true. Rules are how to work things out.
= teaches a rule:

    (= (double $x) (* 2 $x))

Read: "to work out (double anything), compute 2 times that thing."
Now !(double 21) answers 42. Rules can take two holes:
(= (plus $a $b) (+ $a $b)). This is how programs grow: one small rule at a time.

## Your turn
double is taught for you. Write the plus rule and the missing questions.
Then run:  python3 tools/check.py week01 --day 4
