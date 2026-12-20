(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))

!(check (size-atom (a b c)) 3)
!(check (get-metatype 5) Grounded)
!(superpose (a b))
