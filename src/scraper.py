# src/scraper.py

import pandas as pd
import requests
from bs4 import BeautifulSoup

def scraper(url: str) -> None:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    books = soup.find_all('article', class_='product_pod')
    data = []

    for book in books:
        title = book.h3.a['title']
        price = book.find('p', class_='price_color').text.removeprefix('Â')
        data.append({'Title': title, 'Price': price})

    df = pd.DataFrame(data)

    print("--- First 5 Rows ---")
    print(df.head())

    print("\n--- Data Info ---")
    print(df.info())

    print("Creating csv file for data...")
    df.to_csv('data.csv', index=False)
    print("Done!")