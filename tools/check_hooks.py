#!/usr/bin/env python3
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
COURSE = ROOT / "course" / "week01"
checks = json.loads((COURSE / "checks.json").read_text())
ledger = (ROOT / "HOOKS.md").read_text()
days = checks["days"]
day_order = list(days)
errors = []
seen_from = set()
seen_to = set()


def example(path):
    day, filename = path.split("/", 1)
    entry = next((item for item in days.get(day, {}).get("examples", []) if item["file"] == filename), None)
    if entry is None:
        raise ValueError(f"{path} is not declared as a graded example")
    file_path = COURSE / day / filename
    if not file_path.is_file():
        raise ValueError(f"missing example file: {file_path.relative_to(ROOT)}")
    return entry, file_path


for hook in checks.get("hooks", []):
    source = hook["from"]
    target = hook["to"]
    query = hook["query"]
    try:
        source_spec, source_file = example(source)
        target_spec, target_file = example(target)
    except (KeyError, ValueError) as error:
        errors.append(str(error))
        continue

    if source in seen_from:
        errors.append(f"duplicate hook source: {source}")
    if target in seen_to:
        errors.append(f"duplicate hook resolution: {target}")
    seen_from.add(source)
    seen_to.add(target)

    source_day = source.split("/", 1)[0]
    target_day = target.split("/", 1)[0]
    if source_day not in day_order or target_day not in day_order or day_order.index(target_day) != day_order.index(source_day) + 1:
        errors.append(f"hook must resolve on the next day: {source} -> {target}")
    if source_spec.get("expect") != []:
        errors.append(f"hook source must be graded for no results: {source}")
    if not target_spec.get("expect"):
        errors.append(f"hook resolution must produce an answer: {target}")
    if f"; HOOK: {query}" not in source_file.read_text():
        errors.append(f"hook query marker does not match ledger: {source}")
    if f"; RESOLVES: {query}" not in target_file.read_text():
        errors.append(f"resolution marker does not match ledger: {target}")

    from_link = f"[{source}]({('course/week01/' + source)})"
    to_link = f"[{target}]({('course/week01/' + target)})"
    if from_link not in ledger or to_link not in ledger or f"`{query}`" not in ledger:
        errors.append(f"hook missing from HOOKS.md: {source} -> {target}")

expected_sources = {f"{day}/example3.metta" for day in day_order[:-1]}
if seen_from != expected_sources:
    errors.append(f"hook ledger sources differ from Week 1 Break examples: {sorted(seen_from)}")

if errors:
    print("HOOKS FAIL")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print(f"HOOKS PASS ({len(seen_from)} resolved cliffhangers)")