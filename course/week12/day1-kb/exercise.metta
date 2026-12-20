; Day 1.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(qubit q0)
(qubit q1)
(gate h q0)
(gate cx q0 q1)
(: q0 Qubit)
(: q1 Qubit)

; 1) check the h target = q0

; 2) check get-metatype of q0 = Symbol

; 3) check size-atom of (q0 q1) = 2

