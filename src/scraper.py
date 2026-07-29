# src/scraper.py

import pandas as pd
import requests
from bs4 import BeautifulSoup
from os import mkdir
from pathlib import Path
from urllib.parse import urljoin
import time

def get_rating(rating_class) -> int:
    mapping = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
    for word in rating_class:
        if word in mapping:
            return mapping[word]
    return 0

def scraper(base_url: str, verbose: bool) -> None:
    data = []
    current_url = base_url
    
    while current_url:
        if verbose:
            print(f"Scraping: {current_url}")
        
        response = requests.get(current_url)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        objects = soup.find_all('article', class_='product_pod')
        for obj in objects:
            title = str(obj.h3.a['title'])
            price = float(obj.find('p', class_='price_color').text.removeprefix('Â').removeprefix('£'))
            rating_classes = obj.find('p', class_='star-rating')['class']
            rating = get_rating(rating_classes)
            data.append({'Title': title, 'Price': price, 'Rating': rating})
        
        next_button = soup.select_one('li.next > a')
        if next_button:
            next_url = next_button['href']
            current_url = urljoin(current_url, next_url)
            time.sleep(1)
        else:
            current_url = None

    df: pd.DataFrame = pd.DataFrame(data)
    
    data_path = Path('data/')
    if not data_path.is_dir():
        mkdir('data/')
    
    df.to_csv('data/data.csv', index=False)
    
    if verbose:
        print(f"Done! Scraped {len(df)} total rows.")