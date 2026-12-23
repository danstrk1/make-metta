; Observe | Concept and vocabulary: facts, match, and a rule that reads a fact.
; PREDICT: What sound is stored for dog, and what does sound-of return?
; Run: python3 tools/check.py week01 --examples --day 5
; NEXT: example2.metta changes the pet kind to cat.
; RESOLVES: !(match &self (sound dog $s) $s)
(pet rex dog)
(sound dog woof)
(sound cat meow)
(= (sound-of $kind) (match &self (sound $kind $sound) $sound))
!(match &self (sound dog $s) $s)
!(sound-of dog)
; ANSWER: woof twice
; WHY: The hook query matches the sound fact; sound-of uses the same relation.