#!/usr/bin/env python3
import argparse, json, sys, time
from pathlib import Path

def flat(m, src):
    out = m.run(src)
    return sorted(str(a) for interp in out for a in interp)

def bridge(m, week):
    from hyperon import OperationAtom
    if week in ("week06", "week11"):
        m.register_atom("py-inc", OperationAtom("py-inc", lambda x: x + 1))
        m.register_atom("py-add", OperationAtom("py-add", lambda a, b: a + b))
        m.register_atom("py-square", OperationAtom("py-square", lambda x: x * x))
        def _fib(n):
            a, b = 0, 1
            for _ in range(int(n)): a, b = b, a + b
            return a
        m.register_atom("py-fib", OperationAtom("py-fib", _fib))
    if week in ("week07", "week08", "week12"):
        m.register_atom("qml-bell-00", OperationAtom("qml-bell-00", lambda name: 0.5))
    if week == "adv_week01":
        m.register_atom("py-len", OperationAtom("py-len", lambda s: len(s)))
    if week == "adv_week02":
        m.register_atom("py-mul", OperationAtom("py-mul", lambda a, b: round(a * b, 2)))
    if week == "adv_week03":
        m.register_atom("py-gt", OperationAtom("py-gt", lambda a, b: a > b))
        m.register_atom("py-sub", OperationAtom("py-sub", lambda a, b: round(a - b, 2)))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("week")
    ap.add_argument("--day", type=int)
    ap.add_argument("--solution", action="store_true")
    ap.add_argument("--examples", action="store_true")
    ap.add_argument("--root")
    args = ap.parse_args()
    if args.solution and args.examples:
        ap.error("--solution and --examples cannot be used together")
    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    wdir = root / "course" / args.week
    checks = json.loads((wdir / "checks.json").read_text())
    days = sorted(checks["days"])
    if args.day is not None and not (1 <= args.day <= len(days)):
        print(f"--day must be 1..{len(days)}"); sys.exit(2)
    progress_path = root / "progress.json"
    progress = json.loads(progress_path.read_text()) if progress_path.exists() else {}
    if args.week != "week01" and not args.solution and not args.examples:
        prev = "week%02d" % (int(args.week[4:]) - 1)
        ok = progress.get(prev, {}).get("day7-mastery") == "pass"
        if not ok:
            print(f"LOCKED: pass {prev} day7-mastery first."); sys.exit(2)
    selected = [days[args.day - 1]] if args.day else days
    from hyperon import MeTTa
    failed = []
    for day in selected:
        spec = checks["days"][day]
        if args.examples:
            cases = spec.get("examples", [])
            if not cases:
                failed.append(day)
                print(f"{day}: FAIL (no graded examples declared)")
                continue
            declared = {case["file"] for case in cases}
            present = {path.name for path in (wdir / day).glob("example*.metta")}
            ungraded = sorted(present - declared)
            missing = sorted(declared - present)
            if ungraded or missing:
                failed.append(day)
                print(f"{day}: FAIL (example manifest mismatch)")
                for fname in ungraded: print(f"   ungraded example: {fname}")
                for fname in missing: print(f"   missing declared example: {fname}")
                continue
        else:
            fname = "solution.metta" if args.solution else "exercise.metta"
            cases = [{**spec, "file": fname}]
        for case in cases:
            fname = case["file"]
            src = (wdir / day / fname).read_text()
            m = MeTTa()
            bridge(m, args.week)
            got = flat(m, src)
            problems = []
            if not case.get("probes_only"):
                want = sorted(case.get("expect", []))
                if got != want: problems.append(f"answers: expected {want}, got {got}")
            for probe in case.get("probes", []):
                pgot = flat(m, probe["q"])
                if pgot != sorted(probe["expect"]):
                    problems.append(f"probe {probe['q']}: expected {sorted(probe['expect'])}, got {pgot}")
            label = f"{day}/{fname}" if args.examples else day
            if problems:
                failed.append(label); print(f"{label}: FAIL")
                for p in problems: print("   " + p)
            else:
                n = len(case.get("probes", [])) if case.get("probes_only") else max(1, len(case.get("expect", [])))
                print(f"{label}: PASS ({n} checks)")
        if not args.solution and not args.examples:
            progress.setdefault(args.week, {})[day] = "fail" if problems else "pass"
    if not args.solution and not args.examples:
        progress.setdefault("_meta", {})["updated"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        progress_path.write_text(json.dumps(progress, indent=2))
    if failed:
        print("\nFix your sheet and run me again."); sys.exit(1)
    if not args.day and not args.solution and not args.examples and "day7-mastery" in selected:
        print(f"\n{args.week.upper()} COMPLETE.")

if __name__ == "__main__":
    main()
