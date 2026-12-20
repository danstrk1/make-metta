; Day 4.
(parent tom bob)
(parent bob ann)
(parent ann kim)
(= (ancestor $a $b) (match &self (parent $a $b) $b))

; 1) recursive ancestor: parent $a $m then (ancestor $m $b)

; 2) ask ancestor tom ann

; 3) ask ancestor tom kim

; 4) ask ancestor bob kim

