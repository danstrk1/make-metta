(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(= (double $x) (* 2 $x))
(likes amina mango)

!(check (double 21) 42)
!(check (match &self (likes amina $f) $f) mango)
