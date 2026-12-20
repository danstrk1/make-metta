# Day 2 -- wires as edges

(wire q0 q1) is a directed edge. A 1-hop walk matches one wire; a 2-hop
walk joins two wires sharing a middle qubit: (, (wire $a $b) (wire $b $c)).

## Your turn
Wires given. Write the two walks.
Then:  python3 tools/check.py week07 --day 2
