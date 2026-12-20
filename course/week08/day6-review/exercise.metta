; Day 6.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(= (double $x) (* 2 $x))
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))

; 1) check double 5 = 10

; 2) check fac 4 = 24

; 3) check 1 = 2 (deliberate mismatch)

; 4) check size-atom of (a b) = 2

