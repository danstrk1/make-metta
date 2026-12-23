from collections import deque
from dataclasses import dataclass
import argparse
import importlib.util
from pathlib import Path
import re
import sys


PROJECT = Path(__file__).resolve().parent
REASONER = PROJECT.parent / "bell-reasoner"
sys.path.insert(0, str(REASONER))

from qiskit_backend import ordered_steps, read_model

MODEL = REASONER / "bell_reasoner.metta"


def create_reasoner_space(source=None):
    module_name = "bell_reasoner_runner"
    module = sys.modules.get(module_name)
    if module is None:
        spec = importlib.util.spec_from_file_location(module_name, REASONER / "run.py")
        if spec is None or spec.loader is None:
            raise RuntimeError("could not load Bell Reasoner runner")
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)
    return module.create_space(source)


@dataclass(frozen=True)
class Inspection:
    reachable: bool
    route: tuple[str, ...]
    wire_facts: tuple[str, ...]
    gate_plan: tuple[str, ...]


def inspect_route(space, source, target):
    for name in (source, target):
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", name):
            raise ValueError(f"invalid qubit name: {name}")

    facts = read_model(space)
    qubits = set(facts.qubits)
    unknown = [name for name in (source, target) if name not in qubits]
    if unknown:
        raise ValueError(f"unknown qubit: {', '.join(unknown)}")
    if source == target:
        raise ValueError("source and target must differ; reachability requires a wire hop")

    neighbors = {}
    for start, end in facts.wires:
        neighbors.setdefault(start, []).append(end)

    parent = {source: None}
    pending = deque([source])
    while pending and target not in parent:
        current = pending.popleft()
        for neighbor in neighbors.get(current, ()):
            if neighbor not in parent:
                parent[neighbor] = current
                pending.append(neighbor)

    route = []
    if target in parent:
        current = target
        while current is not None:
            route.append(current)
            current = parent[current]
        route.reverse()

    metta_reachable = bool(
        [atom for result in space.run(f"!(reach {source} {target})") for atom in result]
    )
    reachable = bool(route)
    if reachable != metta_reachable:
        raise RuntimeError(
            f"route explanation disagrees with MeTTa: path={reachable}, reach={metta_reachable}"
        )

    wire_facts = tuple(f"(wire {start} {end})" for start, end in zip(route, route[1:]))
    gates = {gate.identifier: gate for gate in facts.gates}
    gate_plan = tuple(
        f"{identifier}:{gates[identifier].operation}({', '.join(gates[identifier].targets)})"
        for identifier in ordered_steps(facts.steps)
    )
    return Inspection(reachable, tuple(route), wire_facts, gate_plan)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Explain a directed wire route in the Bell Reasoner model.")
    parser.add_argument("source", nargs="?", default="q0")
    parser.add_argument("target", nargs="?", default="q2")
    args = parser.parse_args(argv)

    try:
        result = inspect_route(create_reasoner_space(), args.source, args.target)
    except (RuntimeError, ValueError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 2

    if not result.reachable:
        print(f"No directed wire route from {args.source} to {args.target}.")
        return 0
    print(f"Route: {' -> '.join(result.route)}")
    print(f"Wire evidence: {'; '.join(result.wire_facts)}")
    print(f"Gate plan: {' -> '.join(result.gate_plan)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())