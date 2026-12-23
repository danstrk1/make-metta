# Circuit Inspector

Explain a directed route through the Bell Reasoner's knowledge base. The
inspector asks MeTTa whether the target is reachable, then shows the wire
facts that support the route and the ordered gate plan.

## Run

From the repository root:

```sh
python3 -m pip install -r projects/circuit-inspector/requirements.txt
python3 projects/circuit-inspector/run.py q0 q2
python3 -m unittest discover -s projects/circuit-inspector/tests
```

Use two declared qubit names as the arguments. A missing route is a valid
answer; an unknown qubit or disagreement between the MeTTa result and the
reported route is an error.

The model is loaded from `projects/bell-reasoner/bell_reasoner.metta`, so the
inspector does not maintain a second copy of the circuit facts. Reachability
is directed and requires at least one wire hop.