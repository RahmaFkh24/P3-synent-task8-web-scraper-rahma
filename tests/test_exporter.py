
import csv
import json
import pytest

from src.exporter import export_to_csv, export_to_json


@pytest.fixture
def sample_books():
    return [
        {
            "title": "Test Book",
            "price": "£20.00",
            "rating": "Three",
            "availability": "In stock"
        }
    ]


def test_export_to_csv(tmp_path, sample_books):
    filepath = tmp_path / "books.csv"

    export_to_csv(sample_books, str(filepath))

    assert filepath.exists()

    with open(filepath, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert len(rows) == 1
    assert rows[0]["title"] == "Test Book"
    assert rows[0]["price"] == "£20.00"


def test_export_to_json(tmp_path, sample_books):
    filepath = tmp_path / "books.json"

    export_to_json(sample_books, str(filepath))

    assert filepath.exists()

    with open(filepath, encoding="utf-8") as file:
        data = json.load(file)

    assert len(data) == 1
    assert data[0]["title"] == "Test Book"
    assert data[0]["price"] == "£20.00"


def test_csv_rejects_empty_list(tmp_path):
    with pytest.raises(ValueError):
        export_to_csv([], str(tmp_path / "empty.csv"))


def test_json_rejects_empty_list(tmp_path):
    with pytest.raises(ValueError):
        export_to_json([], str(tmp_path / "empty.json"))


def test_csv_rejects_invalid_input(tmp_path):
    with pytest.raises(TypeError):
        export_to_csv("invalid", str(tmp_path / "invalid.csv"))


def test_json_rejects_invalid_input(tmp_path):
    with pytest.raises(TypeError):
        export_to_json("invalid", str(tmp_path / "invalid.json"))
