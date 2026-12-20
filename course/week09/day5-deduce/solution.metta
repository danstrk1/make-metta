; Day 5 key.
(likes amina mango)
(likes joseph chapati)
(color mango yellow)
(color chapati brown)
(= (food-color $p $c) (match &self (, (likes $p $f) (color $f $c)) ($p $c)))

!(food-color amina $c)
!(match &self (, (likes $p $f) (color $f yellow)) $p)
