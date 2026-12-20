(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))

!(check (size-atom (a b)) 2)
!(superpose (a b))
