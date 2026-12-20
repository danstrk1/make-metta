; Day 3.
(wire q0 q1)
(wire q1 q2)
(= (reach $a $b) (match &self (wire $a $b) $b))

; 1) recursive reach: one wire to $m, then (reach $m $b)

; 2) ask reach q0 q2

; 3) ask reach q0 q1

; 4) ask reach q1 q2

