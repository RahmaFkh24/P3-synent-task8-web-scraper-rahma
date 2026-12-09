
from src.scraper import fetch_page, parse_html, extract_books
from src.exporter import export_to_csv, export_to_json


URL = "https://books.toscrape.com/"

CSV_PATH = "output/books.csv"
JSON_PATH = "output/books.json"


def main():
    print("=" * 50)
    print("          SYNENT WEB SCRAPER")
    print("=" * 50)

    try:
        print("\nConnecting to website...")

        html = fetch_page(URL)

        print("Website connection successful!")

        print("\nParsing HTML content...")

        soup = parse_html(html)

        print("HTML parsing successful!")

        print("\nExtracting book information...")

        books = extract_books(soup)

        if not books:
            print("No books were found.")
            return

        print(f"Successfully extracted {len(books)} books.")

        print("\nExporting data...")

        export_to_csv(books, CSV_PATH)
        export_to_json(books, JSON_PATH)

        print("\nExport completed successfully!")
        print(f"CSV file: {CSV_PATH}")
        print(f"JSON file: {JSON_PATH}")

        print("\nFirst extracted book:")
        print(books[0])

    except (RuntimeError, ValueError, TypeError, OSError) as error:
        print(f"\nAn error occurred: {error}")


if __name__ == "__main__":
    main()
