; Day 5 answer key.
(pet rex dog)
(pet whitie cat)
(sound dog woof)
(sound cat meow)

(= (sound-of $kind) (match &self (sound $kind $s) $s))

!(match &self (pet rex $kind) $kind)
!(sound-of dog)
!(sound-of cat)
