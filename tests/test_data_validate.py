import json

import pytest

from humanizer.data.validate import find_errors

ROW = {
    "id": "1",
    "group_id": "doc1",
    "ai_text": "a",
    "human_text": "b",
    "source": "test",
    "license": "test",
    "split": "train",
}


def errors_for(*rows):
    return find_errors(json.dumps(row) for row in rows)


def test_valid_rows_pass():
    assert errors_for(ROW, ROW | {"id": "2"}) == []


@pytest.mark.parametrize(
    "row",
    [
        ROW | {"ai_text": " "},
        ROW | {"split": "dev"},
        ROW | {"extra": "x"},
        {key: value for key, value in ROW.items() if key != "license"},
        [],
    ],
)
def test_bad_row_is_reported(row):
    assert len(errors_for(row)) == 1


def test_duplicate_id_is_reported():
    assert "duplicate id" in errors_for(ROW, ROW)[0]


def test_group_in_two_splits_is_reported():
    assert "both train and test" in errors_for(ROW, ROW | {"id": "2", "split": "test"})[0]


def test_broken_json_and_empty_file_are_reported():
    assert len(find_errors(["{"])) == 1
    assert find_errors([]) == ["file is empty"]
