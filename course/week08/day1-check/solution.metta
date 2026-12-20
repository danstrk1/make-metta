(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))

!(check (+ 1 2) 3)
!(check 5 5)
!(check 1 2)
