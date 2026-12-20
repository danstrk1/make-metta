; Day 4 key.
(: sum (-> Number Number Number))
(= (sum $x $y) (+ $x $y))

!(get-type sum)
!(sum 2 3)
!(get-metatype (sum 2 3))
