# Learner Path

Work one stage at a time. Make a prediction before each run, then use the
named check output to decide what to inspect next.

## 1. Predict the model

Read `bell_reasoner.metta` without running it. Write down:

- Which qubit does `h` target?
- Is there a directed wire path from `q0` to `q2`?
- How many gates are in `plan2`?
- Which outcomes can the Bell circuit produce?

Run `python3 projects/bell-reasoner/run.py` and compare your predictions with
the named checks. Hint: follow the `step` facts in order; the wire facts are
directed.

## 2. Make one check fail

Temporarily remove `(qubit q2)` from the model, then run:

```sh
python3 -m unittest discover -s projects/bell-reasoner/tests
```

Find the failing invariant and explain why the wire facts no longer describe
a well-formed graph. Restore the qubit before continuing. Hint: every wire
endpoint must be declared, even when it is not a gate target.

## 3. Change the circuit

Add an `x` gate on `q0` after the `cx` step. Predict the new measurement
outcomes before running the checks. Then update the expected probability
check to describe the changed circuit. Hint: `x` flips the measured value of
`q0`; the statevector backend computes probabilities from the ordered gate
facts, so changing the model changes the result.

## 4. Explain a route

Run `python3 projects/circuit-inspector/run.py q0 q2` to report the route,
the facts that justify each hop, and the gates in the execution plan. Add a
declared qubit with no wire to the model and inspect it as a target. The
inspector should make a missing route visible rather than returning only a
bare yes/no.