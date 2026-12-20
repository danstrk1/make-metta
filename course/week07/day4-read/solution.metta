; Day 4 key.
(gate h q0)
(gate x q1)
(= (targets $g) (match &self (gate $g $t) $t))

!(targets h)
!(targets x)
!(match &self (gate $g $t) $g)
