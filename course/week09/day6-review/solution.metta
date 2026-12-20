; Day 6 key.
(parent tom bob)
(parent tom liz)
(parent bob ann)
(parent ann kim)
(= (ancestor $a $b) (match &self (parent $a $b) $b))
(= (ancestor $a $b) (match &self (parent $a $m) (ancestor $m $b)))
(= (related $a $b) (match &self (parent $a $b) $b))
(= (related $a $b) (match &self (parent $b $a) $b))

!(match &self (parent tom $c) $c)
!(match &self (, (parent $a $b) (parent $b $c)) ($a $c))
!(ancestor tom kim)
!(related ann $x)
