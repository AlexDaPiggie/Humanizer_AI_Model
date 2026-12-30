"""The text-pair format shared by every stage. See docs/handoffs.md."""

from dataclasses import dataclass, fields

SPLITS = ("train", "val", "test")


@dataclass(frozen=True)
class TextPair:
    """One AI text and its human-sounding version.

    Attributes:
        id: Unique ID of the pair.
        group_id: Source document ID. A group must stay in one split.
        ai_text: Model input.
        human_text: Model target.
        source: Where the text came from.
        license: Usage terms of the source.
        split: One of "train", "val" or "test".
    """

    id: str
    group_id: str
    ai_text: str
    human_text: str
    source: str
    license: str
    split: str

    @classmethod
    def from_dict(cls, row: object) -> "TextPair":
        """Build a pair from a decoded JSON row.

        Raises:
            ValueError: If the row does not match the format.
        """
        if not isinstance(row, dict):
            raise ValueError("row must be a JSON object")  # noqa: TRY004 - callers catch one type
        names = {field.name for field in fields(cls)}
        if row.keys() != names:
            missing, extra = sorted(names - row.keys()), sorted(row.keys() - names)
            raise ValueError(f"missing fields {missing}, unknown fields {extra}")
        for name, value in row.items():
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be non-empty text")
        if row["split"] not in SPLITS:
            raise ValueError(f"split must be one of {SPLITS}")
        return cls(**row)
