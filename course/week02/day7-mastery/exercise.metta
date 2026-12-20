; Day 7. Mastery.
(likes joseph chapati)
(= (mood) happy)
(= (mood) tired)
(= (next $n) (+ $n 1))
(parent tom bob)
(parent bob ann)
(parent ann kim)
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))

; 1) what joseph likes

; 2) ask mood

; 3) every grandparent pair

; 4) ask grandparent-of kim

; 5) ask next of 9

