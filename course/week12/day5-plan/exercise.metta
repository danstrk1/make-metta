; Day 5.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(step s0 h s1)
(step s1 cx s2)

; 1) plan2 rule

; 2) check the plan length: let $p = (plan2), then size-atom $p, equals 2

; 3) check the state h leads to = s1

