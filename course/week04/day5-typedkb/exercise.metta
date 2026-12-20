; Day 5.
(: rex Dog)
(: whitie Cat)
(sound dog woof)
(sound cat meow)
(: sound-of (-> Symbol Symbol))
(= (sound-of $k) (match &self (sound $k $s) $s))
!(get-type sound-of)

; 1) what does a dog say? (sound-of)

; 2) the type of rex

; 3) the KIND of rex

