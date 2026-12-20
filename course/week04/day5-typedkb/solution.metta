; Day 5 key.
(: rex Dog)
(: whitie Cat)
(sound dog woof)
(sound cat meow)
(: sound-of (-> Symbol Symbol))
(= (sound-of $k) (match &self (sound $k $s) $s))

!(get-type sound-of)
!(sound-of dog)
!(get-type rex)
!(get-metatype rex)
