#!/usr/bin/env python3
"""validate_jsonl.py - the CI gate form of the R-34 evidence check
(addendum 176): every committed answers JSONL parses and carries
the required keys. Exit 1 names the first offenders. The validate
logic is inlined (not imported from the test file) - ty resolves
statically, and the test imports THIS module so the logic is
single-sourced (the test's pin covers this file too).
"""

import json
import sys
from pathlib import Path

REQUIRED = ("window", "grade", "expected", "value", "found", "ok", "answer")


class JsonlValidationError(ValueError):
    """Invalid JSONL input, with every offender from the validated file."""

    def __init__(self, offenders: list[str]) -> None:
        self.offenders = offenders
        super().__init__("; ".join(offenders))


def validate(path: Path) -> None:
    bad: list[str] = []
    with open(path, encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError as e:
                bad.append(f"{path.name}:{i} unparseable: {e}")
                continue
            if not isinstance(rec, dict):
                bad.append(f"{path.name}:{i} expected object, got {type(rec).__name__}")
                continue
            missing = [k for k in REQUIRED if k not in rec]
            if missing:
                bad.append(f"{path.name}:{i} missing keys: {missing}")
    if bad:
        raise JsonlValidationError(bad)


def main() -> int:
    root = Path(__file__).resolve().parent
    files = list((root / "models" / "tournament-results").rglob("*-answers.jsonl"))
    offenders: list[str] = []
    for p in files:
        try:
            validate(p)
        except JsonlValidationError as exc:
            offenders.extend(exc.offenders)
    if offenders:
        for o in offenders[:20]:
            print(f"CORRUPT: {o}")
        return 1
    print(f"validate_jsonl: {len(files)} answers files, all lines valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
