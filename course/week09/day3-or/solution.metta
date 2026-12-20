; Day 3 key.
(parent tom bob)
(parent tom liz)
(parent bob ann)
(parent ann kim)
(= (related $a $b) (match &self (parent $a $b) $b))
(= (related $a $b) (match &self (parent $b $a) $b))

!(related tom $x)
!(related ann $x)
