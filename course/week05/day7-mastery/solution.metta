; Day 7 key.
!(add-atom &self (likes amina mango))
!(add-atom &self (likes amina banana))
(= (count-likes) (size-atom (collapse (match &self (likes amina $f) $f))))
!(count-likes)
!(remove-atom &self (likes amina banana))
!(count-likes)
