; Day 3 key.
(wire q0 q1)
(wire q1 q2)
(= (reach $a $b) (match &self (wire $a $b) $b))
(= (reach $a $b) (match &self (wire $a $m) (reach $m $b)))

!(reach q0 q2)
!(reach q0 q1)
!(reach q1 q2)
