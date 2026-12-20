; Day 5.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(parent tom bob)
(parent bob ann)
(gate h q0)
(= (grandparent-of $c) (match &self (, (parent $a $b) (parent $b $c)) $a))
(= (targets $g) (match &self (gate $g $t) $t))

; 1) check grandparent-of ann = tom

; 2) check targets h = q0

; 3) check qml-bell-00 of "bell" = 0.5

