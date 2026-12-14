# Python Web Scraping Project

A beginner-friendly Python web scraping project that extracts book information from the Books to Scrape website and exports the collected data into an Excel spreadsheet.

## Project Overview

This project uses Python libraries to collect structured information from a website.

### Features
- Extracts book titles.
- Collects book prices.
- Retrieves availability information.
- Stores extracted information in an Excel file.
- Uses Pandas for data organization and export.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas
- OpenPyXL

## Project Structure

```text
Web-Scraping-Project/
├── main.py
├── books.xlsx
├── requirements.txt
├── Readme.md
└── CREDITS.md
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/badavathpraveen29/Web-Scraping-Project.git
cd Web-Scraping-Project
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the project

```bash
python main.py
```

### 4. View the output

After successful execution, the extracted book information is saved in `books.xlsx`.

## Data Collected

| Field | Description |
|---|---|
| Title | Book title |
| Price | Listed book price |
| Availability | Stock availability |

## Data Source

[Books to Scrape](https://books.toscrape.com/)

## Attribution

This project is based on an existing project. Please refer to [CREDITS.md](CREDITS.md) for original author attribution and permission details.

## Future Improvements
- Scrape multiple pages automatically.
- Add error handling.
- Support CSV export.
- Add data filtering and analysis.
