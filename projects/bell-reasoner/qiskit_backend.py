from dataclasses import dataclass

from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector


OPERATION_ARITY = {"cx": 2, "h": 1, "x": 1}


@dataclass(frozen=True)
class GateFact:
    identifier: str
    operation: str
    targets: tuple[str, ...]


@dataclass(frozen=True)
class CircuitFacts:
    qubits: tuple[str, ...]
    wires: tuple[tuple[str, str], ...]
    gates: tuple[GateFact, ...]
    steps: tuple[tuple[str, str, str], ...]


def _rows(space, pattern, output):
    answers = space.run(f"!(match &self {pattern} {output})")
    return [atom for result in answers for atom in result]


def _tuples(space, pattern, output):
    return [tuple(str(child) for child in row.get_children()) for row in _rows(space, pattern, output)]


def read_model(space):
    qubits = tuple(str(atom) for atom in _rows(space, "(qubit $name)", "$name"))
    wires = tuple(_tuples(space, "(wire $source $target)", "($source $target)"))
    gates = []
    for row in _rows(space, "(gate $id $operation $targets)", "($id $operation $targets)"):
        identifier, operation, targets = row.get_children()
        gates.append(GateFact(str(identifier), str(operation), tuple(str(target) for target in targets.get_children())))
    steps = tuple(_tuples(space, "(step $before $gate $after)", "($before $gate $after)"))
    return CircuitFacts(qubits, wires, tuple(gates), steps)


def ordered_steps(steps):
    outgoing = {}
    incoming = set()
    for before, gate, after in steps:
        outgoing.setdefault(before, []).append((gate, after))
        incoming.add(after)
    if any(len(next_steps) != 1 for next_steps in outgoing.values()):
        raise ValueError("step facts must not branch")
    starts = set(outgoing) - incoming
    if len(starts) != 1:
        raise ValueError("step facts must have one start and no cycle")

    ordered = []
    visited = set()
    current = next(iter(starts))
    while current in outgoing:
        if current in visited:
            raise ValueError("step facts contain a cycle")
        visited.add(current)
        gate, current = outgoing[current][0]
        ordered.append(gate)
    if len(ordered) != len(steps):
        raise ValueError("step facts must form one connected path")
    return ordered


def circuit_from_space(space):
    facts = read_model(space)
    gates = {gate.identifier: gate for gate in facts.gates}
    steps = ordered_steps(facts.steps)
    used_qubits = sorted({target for gate in facts.gates for target in gate.targets})
    qubit_index = {name: index for index, name in enumerate(used_qubits)}
    circuit = QuantumCircuit(len(used_qubits))

    for identifier in steps:
        gate = gates[identifier]
        targets = [qubit_index[target] for target in gate.targets]
        if gate.operation == "h":
            circuit.h(targets[0])
        elif gate.operation == "x":
            circuit.x(targets[0])
        elif gate.operation == "cx":
            circuit.cx(targets[0], targets[1])
        else:
            raise ValueError(f"unsupported gate operation: {gate.operation}")
    return circuit


def measurement_probabilities(circuit):
    state = Statevector.from_circuit(circuit)
    return {str(outcome): round(float(probability), 12) for outcome, probability in state.probabilities_dict().items()}


def probability_from_space(space, outcome):
    return measurement_probabilities(circuit_from_space(space)).get(outcome, 0.0)