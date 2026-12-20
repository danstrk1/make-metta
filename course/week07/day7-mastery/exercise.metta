; Day 7.
(gate h q0)
(gate x q1)
(gate cx q0 q1)
(wire q0 q1)
(wire q1 q2)
(= (reach $a $b) (match &self (wire $a $b) $b))
(= (reach $a $b) (match &self (wire $a $m) (reach $m $b)))
(= (targets $g) (match &self (gate $g $t) $t))

; 1) the cx pair ($a $b)

; 2) reach q1 q2

; 3) targets h

; 4) qml-bell-00 of the STRING "bell"

; 5) is it > 0.4?

; 6) every single-qubit gate name

