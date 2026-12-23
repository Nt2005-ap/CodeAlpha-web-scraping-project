import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

all_books = []

for page in range(1, 11):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    print(f"Page {page} ka data le raha hu...")
    
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    for book in soup.find_all('article', class_='product_pod'):
        title = book.h3.a['title']
        price = book.find('p', class_='price_color').text
        rating = book.find('p', class_='star-rating')['class'][1]
        availability = book.find('p', class_='instock availability').text.strip()
        all_books.append([title, price, rating, availability])
    time.sleep(1)

df = pd.DataFrame(all_books, columns=['Title', 'Price', 'Rating', 'Availability'])
df.to_csv('books_dataset.csv', index=False)
print(f"COMPLETED! Total {len(df)} generated books data")