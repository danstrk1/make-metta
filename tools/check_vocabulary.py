#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path

from hyperon import AtomKind, MeTTa


KNOWN_SYNTAX = {
    "!", "+", "-", "*", "/", "%", "==", "!=", ">", "<", "and", "or", "not",
    "if", "case", "let", "match", "&self", "=", "get-type", "get-metatype",
    "assert", "add-atom", "remove-atom", "superpose", "collapse", "progn",
    "size-atom", "import!", "eval", "cons", "car", "cdr", "map", "filter",
    "foldl", "max", "min",
}


def symbols(atom):
    kind = atom.get_metatype()
    if kind != AtomKind.EXPR:
        return {str(atom)}
    return set().union(*(symbols(child) for child in atom.get_children()))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check course syntax against each day's taught vocabulary.")
    parser.add_argument("week")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args(argv)
    week_dir = args.root / "course" / args.week
    checks = json.loads((week_dir / "checks.json").read_text())
    metta = MeTTa()
    learned = set()
    errors = []
    checked = 0

    for day, spec in checks["days"].items():
        allowed = set(spec.get("allowed_symbols", []))
        if not learned <= allowed:
            errors.append(f"{day}: allowed_symbols must include prior vocabulary {sorted(learned - allowed)}")
        learned |= allowed
        day_dir = week_dir / day
        for path in sorted(day_dir.glob("*.metta")):
            try:
                source_symbols = set().union(*(symbols(atom) for atom in metta.parse_all(path.read_text())))
            except Exception as error:
                errors.append(f"{path.relative_to(args.root)}: cannot parse MeTTa: {error}")
                continue
            future = sorted((source_symbols & KNOWN_SYNTAX) - allowed)
            if future:
                errors.append(f"{path.relative_to(args.root)}: syntax not taught yet: {', '.join(future)}")
            checked += 1

    if errors:
        print("VOCABULARY FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"VOCABULARY PASS ({checked} MeTTa files, {len(learned)} syntax symbols)")
    return 0


if __name__ == "__main__":
    sys.exit(main())