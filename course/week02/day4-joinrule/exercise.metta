; Day 4.
(parent tom bob)
(parent bob ann)
(parent ann kim)

(= (grandparents) (match &self (, (parent $a $b) (parent $b $c)) ($a $c)))

; 1) teach grandparent-of: body is the join, answer $a

; 2) ask grandparents

; 3) ask grandparent-of kim

