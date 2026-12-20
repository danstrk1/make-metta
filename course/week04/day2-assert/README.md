# Day 2 -- assert a type

A bare line (: mango Fruit) tells the space "mango is a Fruit". It is a
fact about a type, not a computation. get-type reads the claim back:
!(get-type mango) answers Fruit.

## Your turn
mango is asserted and queried. Assert and query chapati.
Then:  python3 tools/check.py week04 --day 2
