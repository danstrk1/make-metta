; Day 4 key.
(parent tom bob)
(parent bob ann)
(parent ann kim)
(= (ancestor $a $b) (match &self (parent $a $b) $b))
(= (ancestor $a $b) (match &self (parent $a $m) (ancestor $m $b)))

!(ancestor tom ann)
!(ancestor tom kim)
!(ancestor bob kim)
