(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(likes amina mango)

!(check (match &self (likes amina $f) $f) mango)
!(check (match &self (likes $p mango) $p) amina)
