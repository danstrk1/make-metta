; Day 7 key.
(= (triple-plus $x) (py-add (py-square $x) $x))
(= (pipeline $x) (py-inc (py-square $x)))

!(py-inc 41)
!(py-add 19 23)
!(py-square 12)
!(pipeline 5)
!(py-fib 7)
!(triple-plus 5)
