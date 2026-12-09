# Python Web Scraper

A Python-based web scraping application that extracts structured book information from [Books to Scrape](https://books.toscrape.com/) using Requests and BeautifulSoup, then exports the collected data into CSV and JSON formats.

## Features

- **Website Connection:** Fetch webpage content using the Requests library.
- **HTML Parsing:** Parse HTML documents using BeautifulSoup.
- **Data Extraction:** Extract book titles, prices, ratings, and availability.
- **CSV Export:** Save extracted information in CSV format.
- **JSON Export:** Store structured data in JSON format.
- **Input Validation:** Validate input data before exporting.
- **Error Handling:** Handle HTTP, connection, and file-related errors.
- **Automated Testing:** Verify core functionality using Pytest.

## Technologies Used

- Python
- Requests
- BeautifulSoup4
- CSV
- JSON
- Pytest

## Project Structure

```text
P3-synent-task8-web-scraper-rahma/
│
├── src/
│   ├── __init__.py
│   ├── scraper.py
│   ├── exporter.py
│   └── main.py
│
├── tests/
│   ├── test_scraper.py
│   └── test_exporter.py
│
├── output/
│   └── .gitkeep
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/RahmaFkh24/P3-synent-task8-web-scraper-rahma
cd web-scraper
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application from the project root:

```bash
python -m src.main
```

The application will:

1. Connect to Books to Scrape.
2. Retrieve the webpage HTML.
3. Parse the HTML content.
4. Extract book information.
5. Export the collected data into CSV and JSON files.

## Output

Generated files are saved in the `output/` directory:

- `books.csv`
- `books.json`

Each extracted book contains:

| Field | Description |
|---|---|
| title | Book title |
| price | Book price |
| rating | Book rating |
| availability | Stock availability |

## Running Tests

Execute the automated test suite:

```bash
python -m pytest -v
```

The tests cover webpage fetching, HTML parsing, data extraction, input validation, and CSV/JSON export functionality.

## Learning Objectives

This project demonstrates practical Python development skills, including:

- HTTP requests and response handling.
- HTML parsing and web data extraction.
- Structured data processing.
- File handling and data serialization.
- Exception handling and input validation.
- Modular application architecture.
- Automated testing with Pytest.

## Internship Project

**Program:** Python Development Internship  
**Organization:** Synent Technologies  
**Task:** Task 8 – Web Scraper

---

Developed as part of the Synent Technologies Python Development Internship.
