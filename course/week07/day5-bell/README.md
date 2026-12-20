# Day 5 -- mini-project: entangled pair + Bell probability

The circuit (h q0; cx q0 q1) is a Bell pair. entangled-pair reads the cx
targets from the KB; qml-bell-00 (week-6 bridge) returns P(00)=0.5.

IMPORTANT (a real MeTTa rule): a grounded Python operation only runs when
its arguments are GROUNDED. A bare symbol like bell is not grounded, so
(qml-bell-00 bell) would stay unevaluated. Pass the STRING "bell" (quotes
make it a grounded String atom). Numbers are grounded too; symbols are not.

## Your turn
Facts given. Write entangled-pair and the three queries (use "bell").
Then:  python3 tools/check.py week07 --day 5
