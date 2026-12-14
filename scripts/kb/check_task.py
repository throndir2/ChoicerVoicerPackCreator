"""Check a local task contract and its recorded results. Never execute commands."""

import argparse
import json
from pathlib import Path


def text(value):
    return isinstance(value, str) and bool(value.strip())


def validate(task, *, plan=False):
    if not isinstance(task, dict):
        raise ValueError("Expected a JSON object")
    for field in ("goal", "inputs", "output", "constraints"):
        if not text(task.get(field)):
            raise ValueError(f"Missing or empty text: {field}")
    targets = task.get("done_when")
    if not isinstance(targets, dict) or not targets:
        raise ValueError("done_when needs at least one named expected result")
    for name, expected in targets.items():
        if not text(name) or not text(expected):
            raise ValueError("done_when names and results must be nonempty text")
    if plan:
        return

    evidence = task.get("evidence")
    if not isinstance(evidence, dict):
        raise ValueError("Expected an evidence object")
    for name, expected in targets.items():
        result = evidence.get(name)
        if not isinstance(result, dict) or not text(result.get("command")):
            raise ValueError(f"{name}: missing evidence or command")
        observed = result.get("observed")
        if observed != expected:
            raise ValueError(f"{name}: expected {expected!r}, observed {observed!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--plan", action="store_true", help="Check only the pre-edit contract")
    args = parser.parse_args()
    try:
        task = json.loads(args.record.read_text(encoding="utf-8-sig"))
        validate(task, plan=args.plan)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print("Task contract OK" if args.plan else "Recorded evidence matches all task criteria")


if __name__ == "__main__":
    main()
