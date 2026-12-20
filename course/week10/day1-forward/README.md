# Day 1 -- forward chaining

Derive then assert: match finds every (parent a b; parent b c) and its
template ADDS (grandparent a c) to the space. After one call, grandparent
is a fact you can match. Data flows forward from rules into the KB.

## Your turn
Facts given. Write forward-grandparent and call it.
Then:  python3 tools/check.py week10 --day 1
