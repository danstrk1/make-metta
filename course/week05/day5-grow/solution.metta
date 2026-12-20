; Day 5 key.
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))

!(add-atom &self (parent tom bob))
!(add-atom &self (parent bob ann))
!(grandparent-of ann)
