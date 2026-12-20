; Day 2 key.
(parent tom bob)
(parent bob ann)
(parent ann kim)

!(match &self (, (parent $a $b) (parent $b $c)) ($a $c))
!(match &self (, (parent tom $b) (parent $b $c)) $c)
