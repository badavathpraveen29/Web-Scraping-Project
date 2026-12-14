from bs4 import BeautifulSoup
import requests
import pandas as pd

url = 'https://books.toscrape.com/index.html'

page = requests.get(url)
page.encoding = 'utf-8'
#print(page)
#print(page.status_code)
soup = BeautifulSoup(page.text, 'html.parser')
#print(soup)
articles = soup.find_all('article')
#print(articles)

books_data = []

for article in articles:
     title = article.h3.a['title']
     details = article.find('div',class_='product_price')
     price=details.find('p',class_='price_color').text
     availability=details.find('p',class_='instock availability').text
     #print(f"Title:{title.strip()}, Price:{price.strip()}, Availability:{availability.strip()}")
     
     books_data.append({
        'Title': title.strip(),
        'Price': price.strip(),
        'Availability': availability.strip()
     })
    #print(article.h3.a['title'])
#print(books_data)

df = pd.DataFrame(books_data)
df.to_excel('books.xlsx', index=False)
