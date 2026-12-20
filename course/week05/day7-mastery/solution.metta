; Day 7 key.
!(add-atom &self (likes amina mango))
!(add-atom &self (likes amina banana))
(= (amina-foods) (match &self (likes amina $f) $f))
!(amina-foods)
!(remove-atom &self (likes amina banana))
!(amina-foods)
!(superpose (mango))
