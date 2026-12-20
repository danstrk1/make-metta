; Day 7.
(parent tom bob)
(parent tom liz)
(parent bob ann)
(parent ann kim)
(likes amina mango)
(color mango yellow)
(= (ancestor $a $b) (match &self (parent $a $b) $b))
(= (ancestor $a $b) (match &self (parent $a $m) (ancestor $m $b)))
(= (related $a $b) (match &self (parent $a $b) $b))
(= (related $a $b) (match &self (parent $b $a) $b))

; 1) who is a parent of ann?

; 2) tom's grandchild

; 3) ancestor bob ann

; 4) related tom $x

; 5) who likes a yellow food?

