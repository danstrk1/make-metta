# MeTTa from Zero

Awesome MeTTa resources + a Kumon-style course that takes a total beginner
(a curious Grade 12 student is our reader) to writing real MeTTa programs.
MeTTa is the language of OpenCog Hyperon: programs are facts and rules,
and running them means finding patterns and rewriting them.

- Resources: [AWESOME.md](AWESOME.md)
- The 12-week map: [ROADMAP.md](ROADMAP.md)
- Week 1 starts here: [course/week01](course/week01/README.md)
- Run the Week 1 examples: `python3 tools/check.py week01 --examples`.
- Week 1's graded Observe/Perturb/Break examples: run `python3 tools/check.py week01 --examples`.
- [Week 1 hook ledger](HOOKS.md) and [engine troubleshooting](TROUBLESHOOTING.md).

## Quickstart (GitHub Codespaces)

Open this repo in a Codespace, then REBUILD the container so it uses our
.devcontainer (Python 3.11). hyperon ships prebuilt wheels only for Python
3.8-3.12; on a newer Python pip says 'from versions: none'. The rebuild
installs MeTTa for you. Then, from the repo root:

    python3 tools/doctor.py                 # is MeTTa ready?
    python3 tools/check.py week01 --day 1   # grade day 1

Open course/week01/day1-atoms/README.md and do the sheet.

## The Kumon contract (the rules of this course)

1. One small sheet a day. 15-25 minutes. No skipping ahead.
2. Run the checker. If it says FAIL, fix your sheet and run it again.
   Repeating until it is right is the method, not a punishment.
3. Day 6 is review. Day 7 is the mastery check. All green unlocks next week.
   The checker enforces this, not your willpower.
4. Your progress lives in progress.json on your machine. It is not committed.
5. Answers are in solution.metta. Try first. Peek only after two honest
   attempts, then redo the sheet from blank the next day.

## Proof, not promises

This repo checks itself. On every push, CI:
- runs tools/doctor.py (interpreter alive, answers sane),
- grades the answer key (tools/check.py week01 --solution),
- plants a wrong answer and requires the grader to FAIL
  (tools/prove_checker.py). A grader that cannot fail is not trusted.

The trail lands in verify/ledger.md. What is not claimed: the grader
compares the answers your sheet prints; it does not judge style.

## Repo map

    course/week01/dayN-name/   README.md (lesson) + exercise.metta + solution.metta
    course/week01/checks.json  the expected answers, written by hand from the lesson
    tools/                     doctor.py, check.py, prove_checker.py
    AWESOME.md  ROADMAP.md  verify/

Original exercises. We link to other people's courses, we do not copy them.
MIT license.
