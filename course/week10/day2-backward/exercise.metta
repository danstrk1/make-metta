; Day 2.
(parent tom bob)
(parent bob ann)
(parent ann kim)
(= (ancestor $a $b) (match &self (parent $a $b) $b))

; 1) recursive ancestor rule

; 2) ancestor tom ann

; 3) ancestor tom kim

; 4) ancestor bob kim

