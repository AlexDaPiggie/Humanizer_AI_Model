import json

import pytest

from humanizer.dataset_building.validate_text_pairs import find_errors

VALID_ROW = {
    "pair_id": "pair1",
    "source_document_id": "document1",
    "writer_id": "writer1",
    "ai_text": "a",
    "human_text": "b",
    "content_type": "blog",
    "tone": "casual",
    "ai_model": "test",
    "source_dataset": "test",
    "license": "test",
    "split": "train",
}


def errors_for(*rows):
    return find_errors(json.dumps(row) for row in rows)


def test_valid_rows_pass():
    assert errors_for(VALID_ROW, VALID_ROW | {"pair_id": "pair2"}) == []


@pytest.mark.parametrize(
    "row",
    [
        VALID_ROW | {"ai_text": " "},
        VALID_ROW | {"split": "dev"},
        VALID_ROW | {"tone": "angry"},
        VALID_ROW | {"content_type": "poem"},
        VALID_ROW | {"extra": "x"},
        {key: value for key, value in VALID_ROW.items() if key != "license"},
        [],
    ],
)
def test_bad_row_is_reported(row):
    assert len(errors_for(row)) == 1


def test_duplicate_pair_id_is_reported():
    assert "duplicate pair_id" in errors_for(VALID_ROW, VALID_ROW)[0]


@pytest.mark.parametrize("shared", ["source_document_id", "writer_id"])
def test_leak_between_splits_is_reported(shared):
    other = VALID_ROW | {
        "pair_id": "pair2",
        "source_document_id": "document2",
        "writer_id": "writer2",
        "split": "test",
        shared: VALID_ROW[shared],
    }
    errors = errors_for(VALID_ROW, other)
    assert len(errors) == 1
    assert shared in errors[0]


def test_broken_json_and_empty_file_are_reported():
    assert len(find_errors(["{"])) == 1
    assert find_errors([]) == ["file is empty"]
