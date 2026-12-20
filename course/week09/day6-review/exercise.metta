; Day 6.
(parent tom bob)
(parent tom liz)
(parent bob ann)
(parent ann kim)
(= (ancestor $a $b) (match &self (parent $a $b) $b))
(= (ancestor $a $b) (match &self (parent $a $m) (ancestor $m $b)))
(= (related $a $b) (match &self (parent $a $b) $b))
(= (related $a $b) (match &self (parent $b $a) $b))

; 1) every child of tom

; 2) every grandparent pair

; 3) ancestor tom kim

; 4) related ann $x

