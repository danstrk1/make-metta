# MeTTa Troubleshooting

These probes were run with Python 3.11 and Hyperon 0.2.10. The result shapes
below are the actual `MeTTa.run` results, not claims about every Hyperon
version.

## Data and evaluation

A bare expression is data; `!` requests evaluation:

```python
from hyperon import MeTTa
metta = MeTTa()
print(metta.run("(+ 40 2)"))   # []
print(metta.run("!(+ 40 2)"))  # [[42]]
```

## Grounded Python arguments

A registered Python operation reduces when its arguments are grounded. With
an unbound variable, the operation remains an expression and the Python
function is not called:

```python
from hyperon import MeTTa, OperationAtom
metta = MeTTa()
metta.register_atom("py-add", OperationAtom("py-add", lambda a, b: a + b))
print(metta.run("!(py-add 1 2)"))   # [[3]]
print(metta.run("!(py-add 1 $x)"))  # [[(py-add 1 $x)]]
```

Make sure a match or rule has produced concrete arguments before passing them
to a grounded Python operation.

## Rule calls in arguments

The broad claim that rule calls never reduce in argument position did not
reproduce in these probes. A MeTTa rule reduced both inside arithmetic and
as an argument to a grounded Python operation:

```python
source = "(= (double $n) (* 2 $n))\n!(+ (double 2) 1)"
print(MeTTa().run(source))  # [[5]]
```

If a particular rule remains unevaluated, reduce the case to its exact rule,
space, and argument values before treating it as a general engine limitation.

## `progn` and `collapse`

`progn` evaluated its children but remained around their results; it did not
act as a sequence that returns only the last answer:

```python
print(MeTTa().run("!(progn (+ 1 2) (+ 3 4))"))  # [[(progn 3 7)]]
```

The Week 5 history moved `collapse` out of the core sequence and deferred it
to the stdlib. However, this runtime probe did evaluate a direct collapse
without an explicit import:

```python
source = "(color sky blue)\n(color grass green)\n!(collapse (match &self (color $place $shade) ($place $shade)))"
print(MeTTa().run(source))  # [[((sky blue) (grass green))]]
```

So “collapse is not a builtin” is not an accurate description of the result
observed here. Keep it out of a lesson until that lesson intentionally
introduces the relevant library behavior; do not promise a failure that the
course's tested runtime does not produce.