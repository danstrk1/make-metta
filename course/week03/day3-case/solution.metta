; Day 3 key.
(= (grade $s) (case $s ((a excellent) (b good) ($other keep-going))))
(= (pick $n) (case $n ((1 one) (2 two) ($o many))))

!(grade a)
!(grade b)
!(grade c)
!(pick 2)
!(pick 9)
