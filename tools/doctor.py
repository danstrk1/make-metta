#!/usr/bin/env python3
"""Preflight: is this machine ready to learn MeTTa? Run me first."""
import shutil, sys

def fail(msg, fix):
    print(f"FAIL: {msg}\n  fix: {fix}")
    sys.exit(1)

v = sys.version_info
if not ((3, 8) <= (v.major, v.minor) <= (3, 12)):
    fail(f"Python {v.major}.{v.minor} is outside hyperon's prebuilt wheels (3.8-3.12).",
         "In Codespaces: Cmd/Ctrl+Shift+P -> 'Codespaces: Rebuild Container'. "
         "The .devcontainer pins Python 3.11 and installs hyperon for you. Then run me again.")
try:
    from hyperon import MeTTa
except ImportError:
    fail("hyperon is not installed", "pip install hyperon")

try:
    from importlib.metadata import version
    print("hyperon", version("hyperon"))
except Exception:
    print("hyperon (version unknown)")

def flat(src):
    out = MeTTa().run(src)
    return sorted(str(a) for interp in out for a in interp)

smokes = [
    ("arithmetic", "(fact a b)\n!(+ 1 2)", ["3"]),
    ("match", "(pet rex dog)\n!(match &self (pet rex $k) $k)", ["dog"]),
]
for name, src, want in smokes:
    got = flat(src)
    if got != want:
        fail(f"smoke '{name}' returned {got}, expected {want}",
             "open an issue with this output -- the runner's answer shape changed")
    print(f"smoke {name}: OK {got}")

cli = shutil.which("metta") or shutil.which("metta-py")
print("file runner:", cli if cli else "none found -- use tools/check.py, it uses the Python API")
print("READY. Start: python3 tools/check.py week01 --day 1")
