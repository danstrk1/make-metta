import sys
import unittest
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT))

from run import MODEL, create_reasoner_space, inspect_route

REASONER = PROJECT.parent / "bell-reasoner"
sys.path.insert(0, str(REASONER))

class CircuitInspectorTests(unittest.TestCase):
    def test_reports_route_wire_evidence_and_gate_plan(self):
        result = inspect_route(create_reasoner_space(), "q0", "q2")
        self.assertTrue(result.reachable)
        self.assertEqual(result.route, ("q0", "q1", "q2"))
        self.assertEqual(result.wire_facts, ("(wire q0 q1)", "(wire q1 q2)"))
        self.assertEqual(result.gate_plan, ("h0:h(q0)", "cx0:cx(q0, q1)"))

    def test_reports_a_valid_but_unreachable_target(self):
        source = MODEL.read_text().replace("(qubit q2)\n", "(qubit q2)\n(qubit q3)\n")
        result = inspect_route(create_reasoner_space(source), "q0", "q3")
        self.assertFalse(result.reachable)
        self.assertEqual(result.route, ())
        self.assertEqual(result.wire_facts, ())

    def test_unknown_qubit_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "unknown qubit: q9"):
            inspect_route(create_reasoner_space(), "q0", "q9")

    def test_readme_documents_the_runnable_entry_points(self):
        readme = (PROJECT / "README.md").read_text()
        self.assertIn("projects/circuit-inspector/run.py q0 q2", readme)
        self.assertTrue((PROJECT / "requirements.txt").is_file())
        self.assertTrue((PROJECT / "run.py").is_file())


if __name__ == "__main__":
    unittest.main()