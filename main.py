import requests
from bs4 import BeautifulSoup

def main() -> None:
    url: str = 'http://books.toscrape.com/'
    response = requests.get(url)

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')

        books = soup.find_all('article', class_='product_pod')

        for book in books:
            title = book.h3.a['title']
            price = book.find('p', class_='price_color').text
            print(f"Book: {title} | Price: {price.removeprefix('Â')}")
    else:
        print(f"ERROR. Status code: {response.status_code}")


if __name__ == "__main__":
    main()