; Day 5.
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))

; 1) add: tom is parent of bob

; 2) add: bob is parent of ann

; 3) ask grandparent-of ann

