; Day 6.
(qubit q0)
(qubit q1)
(gate h q0)
(gate x q1)
(wire q0 q1)
(wire q1 q2)
(= (reach $a $b) (match &self (wire $a $b) $b))
(= (reach $a $b) (match &self (wire $a $m) (reach $m $b)))
(= (targets $g) (match &self (gate $g $t) $t))

; 1) which qubit does h act on?

; 2) reach q0 q2

; 3) targets x

; 4) every qubit

