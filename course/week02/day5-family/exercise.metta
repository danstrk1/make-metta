; Day 5.
(parent tom bob)
(parent bob ann)
(parent ann kim)

(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))

; 1) the great-grandparent pair: three joins, answer ($a $d)

; 2) ask grandparent-of kim

