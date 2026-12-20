; Day 3 key.
(parent tom bob)
(parent bob ann)
(parent ann kim)

!(match &self (, (parent $a $b) (parent $b $c)) ($a $c))
!(match &self (, (parent $a $b) (parent $b kim)) $a)
