# Day 3 -- reachability, recursively

reach has two rules: one wire hop, or one wire hop then reach again. The
second rule's body calls reach, so the walk recurses to any depth.

## Your turn
Wires and the first reach rule are given. Write the recursive rule + queries.
Then:  python3 tools/check.py week07 --day 3
