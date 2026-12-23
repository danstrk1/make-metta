from dataclasses import dataclass
from pathlib import Path
import sys

from hyperon import MeTTa, OperationAtom
from qiskit_backend import OPERATION_ARITY, probability_from_space, read_model, ordered_steps


PROJECT = Path(__file__).resolve().parent
MODEL = PROJECT / "bell_reasoner.metta"
SUPPORTED_GATES = set(OPERATION_ARITY)


@dataclass(frozen=True)
class CheckResult:
	name: str
	status: str
	detail: str = ""


@dataclass(frozen=True)
class BehaviorCheck:
	name: str
	query: str
	expected: tuple[str, ...]


BEHAVIOR_CHECKS = (
	BehaviorCheck("H targets q0", "!(targets h0)", ("q0",)),
	BehaviorCheck("wire traversal reaches q2", "!(reach q0 q2)", ("q2",)),
	BehaviorCheck("the plan contains two gates", "!(let $plan (plan2) (size-atom $plan))", ("2",)),
	BehaviorCheck("Bell P(00) is one half", '!(qml-bell-00 "bell")', ("0.5",)),
	BehaviorCheck("Bell P(00) exceeds 0.4", '!(> (qml-bell-00 "bell") 0.4)', ("True",)),
	BehaviorCheck("q0 has Symbol metatype", "!(get-metatype q0)", ("Symbol",)),
)


def _answers(space, query):
	return sorted(str(atom) for result in space.run(query) for atom in result)


def _rows(space, pattern, output):
	answers = space.run(f"!(match &self {pattern} {output})")
	return [atom for result in answers for atom in result]


def create_space(source=None):
	space = MeTTa()
	space.register_atom(
		"qml-bell-00",
		OperationAtom("qml-bell-00", lambda _name: probability_from_space(space, "00")),
	)
	space.run(source if source is not None else MODEL.read_text())
	return space


def validate_model(space):
	facts = read_model(space)
	qubits = set(facts.qubits)
	gate_ids = {gate.identifier for gate in facts.gates}
	missing_wire_qubits = sorted({qubit for wire in facts.wires for qubit in wire if qubit not in qubits})
	missing_gate_qubits = sorted({qubit for gate in facts.gates for qubit in gate.targets if qubit not in qubits})
	unknown_step_gates = sorted({gate for _, gate, _ in facts.steps if gate not in gate_ids})
	unsupported_gates = sorted({gate.operation for gate in facts.gates} - SUPPORTED_GATES)
	wrong_arity = sorted(
		f"{gate.identifier}: {len(gate.targets)} targets for {gate.operation}"
		for gate in facts.gates
		if OPERATION_ARITY.get(gate.operation) != len(gate.targets)
	)
	try:
		ordered_steps(facts.steps)
		ordered = True
		path_error = ""
	except ValueError as error:
		ordered = False
		path_error = str(error)

	return [
		CheckResult("wire endpoints are declared qubits", "FAIL" if missing_wire_qubits else "PASS", f"undeclared: {', '.join(missing_wire_qubits)}" if missing_wire_qubits else ""),
		CheckResult("gate targets are declared qubits", "FAIL" if missing_gate_qubits else "PASS", f"undeclared: {', '.join(missing_gate_qubits)}" if missing_gate_qubits else ""),
		CheckResult("steps reference declared gates", "FAIL" if unknown_step_gates else "PASS", f"unknown: {', '.join(unknown_step_gates)}" if unknown_step_gates else ""),
		CheckResult("gate operations are supported", "FAIL" if unsupported_gates else "PASS", f"unsupported: {', '.join(unsupported_gates)}" if unsupported_gates else ""),
		CheckResult("gate arity matches the operation", "FAIL" if wrong_arity else "PASS", "; ".join(wrong_arity)),
		CheckResult("ordered steps form one connected path", "PASS" if ordered else "FAIL", path_error),
	]


def run_checks(source=None):
	space = create_space(source)
	results = validate_model(space)
	invariants_pass = all(result.status == "PASS" for result in results)

	for check in BEHAVIOR_CHECKS:
		if not invariants_pass:
			results.append(CheckResult(check.name, "SKIP", "model invariants failed"))
			continue
		try:
			actual = tuple(_answers(space, check.query))
		except Exception as error:
			results.append(CheckResult(check.name, "FAIL", str(error)))
			continue
		status = "PASS" if actual == check.expected else "FAIL"
		detail = "" if status == "PASS" else f"expected {check.expected}, got {actual}"
		results.append(CheckResult(check.name, status, detail))
	return results


def main(source=None):
	results = run_checks(source)
	for result in results:
		suffix = f": {result.detail}" if result.detail else ""
		print(f"[{result.status}] {result.name}{suffix}")
	counts = {status: sum(result.status == status for result in results) for status in ("PASS", "FAIL", "SKIP")}
	print(f"{counts['PASS']} passed, {counts['FAIL']} failed, {counts['SKIP']} skipped")
	return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
	sys.exit(main())