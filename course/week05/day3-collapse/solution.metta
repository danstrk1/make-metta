; Day 3 key.
(likes amina mango)
(likes amina banana)
(likes amina chapati)

(= (all-likes) (collapse (match &self (likes amina $f) $f)))
!(all-likes)
