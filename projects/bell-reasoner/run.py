from pathlib import Path
from hyperon import MeTTa, OperationAtom
m = MeTTa()
m.register_atom("qml-bell-00", OperationAtom("qml-bell-00", lambda name: 0.5))
got = sorted(str(a) for i in m.run(Path(__file__).with_name("bell_reasoner.metta").read_text()) for a in i)
assert got == ["pass"] * 6, got
print("BELL REASONER SELF-TESTS: 6/6 pass")