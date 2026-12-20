; Day 1.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
!(check (+ 1 2) 3)

; 1) check that 5 equals 5

; 2) check that 1 equals 2 (watch it report the mismatch)

