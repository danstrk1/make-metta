; Day 2 key.
(wire q0 q1)
(wire q1 q2)

!(match &self (wire q0 $x) $x)
!(match &self (, (wire $a $b) (wire $b $c)) ($a $c))
