"""Check a JSONL dataset: python -m humanizer.data.validate FILE"""

import argparse
import json
from collections.abc import Iterable
from pathlib import Path

from humanizer.data.schema import TextPair


def find_errors(lines: Iterable[str]) -> list[str]:
    """Return every format, duplicate-ID and split-leak error in the lines."""
    errors = []
    seen_ids = set()
    group_splits = {}
    number = 0
    for number, line in enumerate(lines, start=1):
        try:
            pair = TextPair.from_dict(json.loads(line))
        except ValueError as error:
            errors.append(f"line {number}: {error}")
            continue
        if pair.id in seen_ids:
            errors.append(f"line {number}: duplicate id {pair.id!r}")
        seen_ids.add(pair.id)
        first_split = group_splits.setdefault(pair.group_id, pair.split)
        if first_split != pair.split:
            errors.append(
                f"line {number}: group {pair.group_id!r} is in both {first_split} and {pair.split}"
            )
    return errors if number else ["file is empty"]


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a text-pair JSONL file.")
    parser.add_argument("path", type=Path)
    path = parser.parse_args().path
    with path.open(encoding="utf-8") as file:
        errors = find_errors(file)
    print("\n".join(errors) if errors else f"OK: {path}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
