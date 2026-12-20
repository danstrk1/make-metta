; Day 6 key.
(likes amina mango)
(likes amina banana)
(likes amina chapati)
(= (mood) happy)
(= (mood) tired)
(parent tom bob)
(parent bob ann)
(parent ann kim)

!(match &self (likes amina $f) $f)
!(mood)
!(match &self (, (parent $a $b) (parent $b $c)) ($a $c))
