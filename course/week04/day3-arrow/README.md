# Day 3 -- function types

(-> Number Number) means "takes a Number, returns a Number". Assert it on
the function NAME: (: double (-> Number Number)). The rule still does the
work; the type is the contract. get-type double reads the contract back.

## Your turn
Assertion, rule, and get-type are given. Ask double of 21.
Then:  python3 tools/check.py week04 --day 3
