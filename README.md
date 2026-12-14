# Python Web Scraping Project

A Python-based web scraping project that collects book information from the Books to Scrape website and exports the data into Excel and CSV files.

## Project Overview

This project automates the collection of book information using Python web scraping libraries.

### Features

- Scrapes all 50 pages of the website.
- Collects 1,000 book records.
- Extracts book titles, prices and availability.
- Uses pagination to navigate multiple pages.
- Handles HTTP and connection errors.
- Handles missing book information.
- Exports results to Excel and CSV files.
- Displays scraping progress in the terminal.

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas
- OpenPyXL

## Project Structure

```text
Web-Scraping-Project/
│
├── main.py
├── requirements.txt
├── books.xlsx
├── books.csv
├── README.md
└── CREDITS.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/badavathpraveen29/Web-Scraping-Project.git
```

### 2. Navigate to the project folder

```bash
cd Web-Scraping-Project
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

## Output Files

| File | Description |
|---|---|
| books.xlsx | Scraped book information in Excel format |
| books.csv | Scraped book information in CSV format |

## Data Fields

- Title
- Price
- Availability

## Data Source

[Books to Scrape](https://books.toscrape.com/)

## Future Enhancements

- Book price analysis.
- Data visualization.
- Advanced filtering.
- Automated data reports.

## Attribution

This project is based on an existing project. See [CREDITS.md](CREDITS.md) for original author attribution and details of additional improvements.
