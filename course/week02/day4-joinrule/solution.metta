; Day 4 key.
(parent tom bob)
(parent bob ann)
(parent ann kim)

(= (grandparents) (match &self (, (parent $a $b) (parent $b $c)) ($a $c)))
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))

!(grandparents)
!(grandparent-of kim)
