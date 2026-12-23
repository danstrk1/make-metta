# Bell Reasoner

A small MeTTa knowledge base for a two-qubit circuit, with a Python bridge to
Qiskit's exact statevector simulator. The project connects symbolic facts and
rules to an ideal quantum-circuit calculation; it does not model hardware
noise or run on a quantum device.

## Run

From the repository root, install the project dependencies and run the named
self-checks:

```sh
python3 -m pip install -r projects/bell-reasoner/requirements.txt
python3 projects/bell-reasoner/run.py
python3 -m unittest discover -s projects/bell-reasoner/tests
```

The MeTTa space describes qubits, gates, wires, and the ordered gate steps.
The bridge builds the circuit from those facts and asks Qiskit's
`Statevector` for ideal measurement probabilities. For the Bell circuit,
only `00` and `11` occur, each with probability `0.5`.

Follow the [learner path](LEARNER_PATH.md) to predict results, break and repair
an invariant, then change the circuit and investigate the new distribution.
The [Circuit Inspector](../circuit-inspector/README.md) is the follow-on
project: it explains the facts behind a route through the knowledge base.

## Scope

This is an exact, noiseless statevector simulation of the small circuit in
`bell_reasoner.metta`. It is not a hardware result, a noise model, or a
general-purpose circuit compiler. The checks are intended to make the model's
current assumptions visible and to fail with the name of the broken property.

## Resources

- [pstack invariant tests](https://github.com/michael-denyer/pstack-claude/blob/main/tests/invariants.test.mjs) use deliberately broken fixtures to prove validators reject invalid states.
- [pstack README fact tests](https://github.com/michael-denyer/pstack-claude/blob/main/tests/readme-facts.test.mjs) check documented claims against repository data.
- [Qiskit Statevector API](https://quantum.cloud.ibm.com/docs/api/qiskit/qiskit.quantum_info.Statevector) constructs states from circuits and exposes exact probabilities.
- [Qiskit on PyPI](https://pypi.org/project/qiskit/) lists supported Python versions and installation metadata.