
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/index.html"

books_data = []
current_url = BASE_URL
page_count = 0

try:
    while current_url:
        page_count += 1

        print(f"Scraping page {page_count}...")

        response = requests.get(current_url, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        articles = soup.find_all("article", class_="product_pod")

        for article in articles:
            title_tag = article.select_one("h3 a")
            price_tag = article.select_one(".price_color")
            stock_tag = article.select_one(".availability")

            title = (
                title_tag.get("title", title_tag.get_text(strip=True))
                if title_tag else "Unknown"
            )

            price = (
                price_tag.get_text(strip=True)
                if price_tag else "N/A"
            )

            availability = (
                stock_tag.get_text(" ", strip=True)
                if stock_tag else "N/A"
            )

            books_data.append({
                "Title": title,
                "Price": price,
                "Availability": availability
            })

        next_page = soup.select_one("li.next a")

        if next_page:
            current_url = urljoin(current_url, next_page["href"])
        else:
            current_url = None

    if books_data:
        df = pd.DataFrame(books_data)

        df.to_excel("books.xlsx", index=False)
        df.to_csv("books.csv", index=False)

        print("\n========== SCRAPING COMPLETED ==========")
        print(f"Total pages scraped: {page_count}")
        print(f"Total books scraped: {len(books_data)}")
        print("Excel file saved: books.xlsx")
        print("CSV file saved: books.csv")
        print("========================================")

    else:
        print("No books were found.")

except requests.exceptions.RequestException as error:
    print("Website connection error:", error)

except Exception as error:
    print("An unexpected error occurred:", error)
