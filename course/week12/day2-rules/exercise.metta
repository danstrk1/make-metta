; Day 2.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(qubit q0)
(qubit q1)
(gate h q0)
(gate cx q0 q1)
(wire q0 q1)
(wire q1 q2)

; 1) targets rule

; 2) reach rules (base + recursive)

; 3) check targets h = q0

; 4) check reach q0 q2 = q2

; 5) check reach q0 q1 = q1

