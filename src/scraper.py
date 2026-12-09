from bs4 import BeautifulSoup
import requests


DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; SynentWebScraper/1.0)"
}


def fetch_page(url: str) -> str:
    """
    Download the HTML content of a webpage.

    Args:
        url: The webpage URL.

    Returns:
        The HTML content as a string.

    Raises:
        ValueError: If the URL is empty or invalid.
        RuntimeError: If the HTTP request fails.
    """

    if not isinstance(url, str) or not url.strip():
        raise ValueError("A valid URL must be provided.")

    try:
        response = requests.get(
            url,
            headers=DEFAULT_HEADERS,
            timeout=10
        )

        response.raise_for_status()
        response.encoding = "utf-8"

        return response.text

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"Failed to fetch webpage: {error}"
        ) from error
def parse_html(html: str) -> BeautifulSoup:
    """
    Parse HTML content using BeautifulSoup.
    """

    if not isinstance(html, str) or not html.strip():
        raise ValueError("HTML content cannot be empty.")

    return BeautifulSoup(html, "html.parser")

def extract_books(soup: BeautifulSoup) -> list:
    """
    Extract book information from a parsed Books to Scrape page.
    """

    if not isinstance(soup, BeautifulSoup):
        raise TypeError("Expected a BeautifulSoup object.")

    books = []

    book_elements = soup.select("article.product_pod")

    for book in book_elements:
        title_element = book.select_one("h3 a")
        price_element = book.select_one(".price_color")
        availability_element = book.select_one(
            ".availability"
        )
        rating_element = book.select_one("p.star-rating")

        title = (
            title_element.get("title", "").strip()
            if title_element else "Unknown"
        )

        price = (
            price_element.get_text(strip=True)
            if price_element else "Unknown"
        )

        availability = (
            availability_element.get_text(strip=True)
            if availability_element else "Unknown"
        )

        rating = (
            rating_element.get("class", ["Unknown"])[1]
            if rating_element and len(rating_element.get("class", [])) > 1
            else "Unknown"
        )

        books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "availability": availability
        })

    return books
