# Day 4 -- let names a middle result

(let $name expr body) computes expr once, calls it $name, then evaluates
body with that name. It keeps rules readable: square-plus squares x, names
it s, then adds 1. double-double doubles twice using a named middle.

## Your turn
square-plus and its first query are given. Write the rest.
Then:  python3 tools/check.py week03 --day 4
