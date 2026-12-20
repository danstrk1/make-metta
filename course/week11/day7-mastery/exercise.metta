; Day 7.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(likes amina mango)
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))
(: mango Fruit)

; 1) check fac 6 = 720

; 2) check get-metatype of mango = Symbol

; 3) check the match for who likes mango = amina

; 4) check py-inc 9 = 10

; 5) py-inc of bare bell

