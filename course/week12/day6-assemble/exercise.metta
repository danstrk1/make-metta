; Day 6.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(qubit q0)
(qubit q1)
(gate h q0)
(gate cx q0 q1)
(wire q0 q1)
(wire q1 q2)
(step s0 h s1)
(step s1 cx s2)
(= (targets $g) (match &self (gate $g $t) $t))
(= (reach $a $b) (match &self (wire $a $b) $b))
(= (reach $a $b) (match &self (wire $a $m) (reach $m $b)))
(= (plan2) (match &self (, (step $s0 $g1 $s1) (step $s1 $g2 $s2)) ($g1 $g2)))

; 1) check targets h = q0

; 2) check reach q0 q2 = q2

; 3) check the plan length via let: (let $p (plan2) (size-atom $p)) = 2

; 4) check qml-bell-00 of "bell" = 0.5

; 5) check (> (qml-bell-00 "bell") 0.4) = True

; 6) check get-metatype of q0 = Symbol

