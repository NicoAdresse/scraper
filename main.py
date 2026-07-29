# main.py

from src.scraper import scraper
from src.model import execute_model

if __name__ == "__main__":
    scraper('http://books.toscrape.com/', verbose=False)
    execute_model(rating=3)