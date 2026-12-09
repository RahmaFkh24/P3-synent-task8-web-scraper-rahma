
import csv
import json
import os


def export_to_csv(books: list, filepath: str) -> None:
    """Export extracted book data to a CSV file."""

    if not isinstance(books, list):
        raise TypeError("Books must be provided as a list.")

    if not books:
        raise ValueError("Cannot export an empty book list.")

    if not all(isinstance(book, dict) for book in books):
        raise TypeError("Each book must be a dictionary.")

    os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)

    fieldnames = list(books[0].keys())

    with open(filepath, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(books)


def export_to_json(books: list, filepath: str) -> None:
    """Export extracted book data to a JSON file."""

    if not isinstance(books, list):
        raise TypeError("Books must be provided as a list.")

    if not books:
        raise ValueError("Cannot export an empty book list.")

    if not all(isinstance(book, dict) for book in books):
        raise TypeError("Each book must be a dictionary.")

    os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(books, file, indent=4, ensure_ascii=False)
