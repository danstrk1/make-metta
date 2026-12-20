(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))

!(check (py-inc 41) 42)
!(py-inc bell)
