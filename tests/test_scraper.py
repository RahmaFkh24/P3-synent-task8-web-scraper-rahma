
import pytest
import requests

from src.scraper import fetch_page, parse_html, extract_books


def test_parse_html():
    html = "<html><title>Test Page</title></html>"

    soup = parse_html(html)

    assert soup.title.text == "Test Page"


def test_parse_html_rejects_empty_content():
    with pytest.raises(ValueError):
        parse_html("")


def test_extract_books():
    html = """
    <article class="product_pod">
        <h3>
            <a title="Test Book">Test Book</a>
        </h3>
        <p class="price_color">£20.00</p>
        <p class="star-rating Three"></p>
        <p class="availability">In stock</p>
    </article>
    """

    soup = parse_html(html)
    books = extract_books(soup)

    assert len(books) == 1
    assert books[0]["title"] == "Test Book"
    assert books[0]["price"] == "£20.00"
    assert books[0]["rating"] == "Three"
    assert books[0]["availability"] == "In stock"


def test_extract_books_rejects_invalid_input():
    with pytest.raises(TypeError):
        extract_books("<html></html>")


def test_fetch_page_rejects_empty_url():
    with pytest.raises(ValueError):
        fetch_page("")


def test_fetch_page_success(monkeypatch):
    class FakeResponse:
        encoding = None
        text = "<html>Success</html>"

        def raise_for_status(self):
            pass

    def fake_get(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(
        "src.scraper.requests.get",
        fake_get
    )

    result = fetch_page("https://example.com")

    assert result == "<html>Success</html>"


def test_fetch_page_handles_http_error(monkeypatch):
    def fake_get(*args, **kwargs):
        raise requests.exceptions.ConnectionError(
            "Connection failed"
        )

    monkeypatch.setattr(
        "src.scraper.requests.get",
        fake_get
    )

    with pytest.raises(RuntimeError):
        fetch_page("https://example.com")
