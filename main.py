
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/index.html"

books_data = []
current_url = BASE_URL

try:
    while current_url:
        response = requests.get(current_url, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        articles = soup.find_all("article", class_="product_pod")

        for article in articles:
            title = article.h3.a.get("title", "Unknown")

            price_tag = article.select_one(".price_color")
            stock_tag = article.select_one(".availability")

            price = price_tag.get_text(strip=True) if price_tag else "N/A"
            availability = stock_tag.get_text(" ", strip=True) if stock_tag else "N/A"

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
        print(f"Successfully scraped {len(books_data)} books!")
        print("Data saved to books.xlsx")
    else:
        print("No books were found.")

except requests.exceptions.RequestException as error:
    print("Website connection error:", error)

except Exception as error:
    print("An unexpected error occurred:", error)
