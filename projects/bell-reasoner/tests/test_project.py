import unittest
from contextlib import redirect_stdout
from pathlib import Path
from io import StringIO
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from qiskit_backend import circuit_from_space, measurement_probabilities, probability_from_space
from run import MODEL, create_space, main, run_checks, validate_model


class BellReasonerChecks(unittest.TestCase):
    def test_named_checks_pass(self):
        results = run_checks()
        self.assertTrue(all(result.status == "PASS" for result in results), results)
        self.assertIn("Bell P(00) is one half", [result.name for result in results])

    def test_broken_model_makes_the_checker_fail_loudly(self):
        source = MODEL.read_text().replace("(qubit q2)\n", "")
        output = StringIO()
        with redirect_stdout(output):
            status = main(source)
        self.assertEqual(status, 1)
        self.assertIn("[FAIL] wire endpoints are declared qubits", output.getvalue())

    def test_qiskit_returns_the_bell_distribution(self):
        probabilities = measurement_probabilities(circuit_from_space(create_space()))
        self.assertEqual(set(probabilities), {"00", "11"})
        self.assertAlmostEqual(probabilities["00"], 0.5)
        self.assertAlmostEqual(probabilities["11"], 0.5)

    def test_adding_a_gate_changes_the_computed_distribution(self):
        source = MODEL.read_text().replace(
            "(step s1 cx0 s2)\n",
            "(step s1 cx0 s2)\n(gate x0 x (q0))\n(step s2 x0 s3)\n",
        )
        space = create_space(source)
        self.assertTrue(all(result.status == "PASS" for result in validate_model(space)))
        probabilities = measurement_probabilities(circuit_from_space(space))
        self.assertAlmostEqual(probability_from_space(space, "00"), 0.0)
        self.assertEqual(set(probabilities), {"01", "10"})

    def test_readme_commands_and_local_files_stay_in_sync(self):
        project = Path(__file__).resolve().parents[1]
        readme = (project / "README.md").read_text()
        self.assertIn("python3 projects/bell-reasoner/run.py", readme)
        self.assertIn("projects/bell-reasoner/requirements.txt", readme)
        self.assertIn("[learner path](LEARNER_PATH.md)", readme)
        self.assertTrue(MODEL.is_file())
        self.assertTrue((project / "requirements.txt").is_file())
        self.assertTrue((project / "LEARNER_PATH.md").is_file())
        self.assertIn("[Circuit Inspector](../circuit-inspector/README.md)", readme)
        self.assertTrue((project.parent / "circuit-inspector/README.md").is_file())


class ModelInvariantChecks(unittest.TestCase):
    def result_for_mutation(self, old, new, check_name):
        source = MODEL.read_text().replace(old, new)
        result = {item.name: item for item in validate_model(create_space(source))}[check_name]
        self.assertEqual(result.status, "FAIL", result)
        return result

    def test_undeclared_wire_endpoint_fails(self):
        result = self.result_for_mutation("(qubit q2)\n", "", "wire endpoints are declared qubits")
        self.assertIn("q2", result.detail)

    def test_undeclared_gate_target_fails(self):
        result = self.result_for_mutation("(gate cx0 cx (q0 q1))", "(gate cx0 cx (q0 q9))", "gate targets are declared qubits")
        self.assertIn("q9", result.detail)

    def test_step_with_unknown_gate_fails(self):
        result = self.result_for_mutation("(step s1 cx0 s2)", "(step s1 cz0 s2)", "steps reference declared gates")
        self.assertIn("cz", result.detail)

    def test_unsupported_gate_operation_fails(self):
        result = self.result_for_mutation("(gate h0 h (q0))", "(gate h0 rz (q0))", "gate operations are supported")
        self.assertIn("rz", result.detail)

    def test_wrong_gate_arity_fails(self):
        result = self.result_for_mutation("(gate h0 h (q0))", "(gate h0 h (q0 q1))", "gate arity matches the operation")
        self.assertIn("2 targets", result.detail)

    def test_disconnected_steps_fail(self):
        result = self.result_for_mutation("(step s1 cx0 s2)", "(step s9 cx0 s2)", "ordered steps form one connected path")
        self.assertIn("one start", result.detail)


if __name__ == "__main__":
    unittest.main()