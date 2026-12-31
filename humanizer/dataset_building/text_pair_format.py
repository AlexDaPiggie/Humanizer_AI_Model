"""The text-pair format that every stage reads and writes."""

from dataclasses import dataclass, fields

ALLOWED_VALUES = {
    "content_type": ("blog", "essay", "email"),
    "tone": ("warm", "formal", "casual", "persuasive"),
    "split": ("train", "validation", "test"),
}


@dataclass(frozen=True)
class TextPair:
    """One human paragraph and the AI version generated from it.

    Attributes:
        pair_id: Unique ID of the pair.
        source_document_id: Document the human paragraph came from.
        writer_id: Person who wrote it, as an anonymous ID.
        ai_text: Model input.
        human_text: Model target.
        content_type: Kind of writing, see ALLOWED_VALUES.
        tone: Style preset the human text matches, see ALLOWED_VALUES.
        ai_model: LLM that generated ai_text.
        source_dataset: Dataset the human paragraph came from.
        license: Usage terms of the source dataset.
        split: Dataset split, see ALLOWED_VALUES.
    """

    pair_id: str
    source_document_id: str
    writer_id: str
    ai_text: str
    human_text: str
    content_type: str
    tone: str
    ai_model: str
    source_dataset: str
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
            missing, unknown = sorted(names - row.keys()), sorted(row.keys() - names)
            raise ValueError(f"missing fields {missing}, unknown fields {unknown}")
        for name, value in row.items():
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be non-empty text")
        for name, allowed in ALLOWED_VALUES.items():
            if row[name] not in allowed:
                raise ValueError(f"{name} must be one of {allowed}")
        return cls(**row)
