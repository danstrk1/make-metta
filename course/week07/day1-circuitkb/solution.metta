; Day 1 key.
(qubit q0)
(qubit q1)
(gate h q0)
(gate cx q0 q1)

!(match &self (gate h $q) $q)
!(match &self (gate cx $a $b) ($a $b))
!(match &self (qubit $q) $q)
