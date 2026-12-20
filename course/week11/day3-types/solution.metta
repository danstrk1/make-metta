(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(: mango Fruit)

!(check (get-metatype 5) Grounded)
!(check (get-type mango) Fruit)
!(check (get-metatype (a b)) Expression)
