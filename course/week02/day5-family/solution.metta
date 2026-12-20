; Day 5 key.
(parent tom bob)
(parent bob ann)
(parent ann kim)

(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))

!(match &self (, (parent $a $b) (parent $b $c) (parent $c $d)) ($a $d))
!(grandparent-of kim)
