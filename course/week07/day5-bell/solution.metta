; Day 5 key.
(gate h q0)
(gate cx q0 q1)
(= (entangled-pair) (match &self (gate cx $a $b) ($a $b)))

!(entangled-pair)
!(qml-bell-00 "bell")
!(> (qml-bell-00 "bell") 0.4)
