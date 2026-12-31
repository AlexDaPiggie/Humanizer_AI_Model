"""Check a text-pair file: python -m humanizer.dataset_building.validate_text_pairs FILE"""

import argparse
import json
from collections.abc import Iterable
from pathlib import Path

from humanizer.dataset_building.text_pair_format import TextPair

# Pairs that share one of these must stay in one split, or test scores are inflated.
FIELDS_KEPT_IN_ONE_SPLIT = ("source_document_id", "writer_id")


def find_errors(lines: Iterable[str]) -> list[str]:
    """Return every format, duplicate-ID and split-leak error in the lines."""
    errors = []
    seen_pair_ids = set()
    first_split_seen = {}
    line_number = 0
    for line_number, line in enumerate(lines, start=1):
        try:
            pair = TextPair.from_dict(json.loads(line))
        except ValueError as error:
            errors.append(f"line {line_number}: {error}")
            continue
        if pair.pair_id in seen_pair_ids:
            errors.append(f"line {line_number}: duplicate pair_id {pair.pair_id!r}")
        seen_pair_ids.add(pair.pair_id)
        for field in FIELDS_KEPT_IN_ONE_SPLIT:
            value = getattr(pair, field)
            first_split = first_split_seen.setdefault((field, value), pair.split)
            if first_split != pair.split:
                errors.append(
                    f"line {line_number}: {field} {value!r} is in both {first_split} "
                    f"and {pair.split}"
                )
    return errors if line_number else ["file is empty"]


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
