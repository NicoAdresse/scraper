# src/scraper.py

import pandas as pd
import requests
from bs4 import BeautifulSoup
import os
from pathlib import Path

def get_rating(rating_class) -> int:
    mapping = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
    for word in rating_class:
        if word in mapping:
            return mapping[word]
    return 0

def scraper(url: str, verbose: bool) -> None:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    objects = soup.find_all('article', class_='product_pod')
    data = []

    for object in objects:
        title: str = str(object.h3.a['title'])
        price: float = float(object.find('p', class_='price_color').text.removeprefix('Â').removeprefix('£'))
        
        rating_classes = object.find('p', class_='star-rating')['class']
        rating: int = get_rating(rating_classes)
        data.append({'Title': title, 'Price': price, 'Rating': rating})

    df = pd.DataFrame(data)

    if verbose:
        print("--- First 5 Rows ---")
        print(df.head())

        print("\n--- Data Info ---")
        print(df.info())

        print("Creating csv file for data...")
        print("Done!")

    data_path: Path = Path('data/')

    if data_path.is_dir():
        df.to_csv('data/data.csv', index=False)
    else:
        os.mkdir('data/')
        df.to_csv('data/data.csv', index=False)