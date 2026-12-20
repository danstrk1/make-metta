; Day 3.
(parent tom bob)
(parent tom liz)
(parent bob ann)
(parent ann kim)
(= (related $a $b) (match &self (parent $a $b) $b))

; 1) second related rule: b is parent of a

; 2) ask related tom $x

; 3) ask related ann $x

