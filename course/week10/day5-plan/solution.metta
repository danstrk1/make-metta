(step s0 h s1)
(step s1 cx s2)
(= (plan2) (match &self (, (step $s0 $g1 $s1) (step $s1 $g2 $s2)) ($g1 $g2)))

!(plan2)
!(match &self (step $s h $t) $t)
