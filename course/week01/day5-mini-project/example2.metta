; Perturb | Concept and vocabulary: a rule parameter can select a different fact.
; PREDICT: Change dog to cat. What sound will the rule find?
; Run: python3 tools/check.py week01 --examples --day 5
; NEXT: example3.metta asks for a sound fact that is missing.
(sound dog woof)
(sound cat meow)
(= (sound-of $kind) (match &self (sound $kind $sound) $sound))
!(sound-of cat)
; ANSWER: meow
; WHY: $kind matches cat, then match retrieves its sound.