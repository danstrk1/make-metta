(parent tom bob)
(parent bob ann)
(parent ann kim)
(= (forward-grandparent) (match &self (, (parent $a $b) (parent $b $c)) (add-atom &self (grandparent $a $c))))

!(forward-grandparent)
