"""
 Challenge: Scrape Books To Scrape (70 Books)

Goal:
- Visit https://books.toscrape.com/
- Scrape each book's:
  • Title 
  • Price 

You must:
- Crawl through multiple pages using the "next" button until you collect 70 books.
- Save the data to a JSON file: books_data.json
- Handle network errors gracefully.

Bonus:
- Track how many books scraped
- Print progress as you collect pages
"""


import requests
import json
from bs4 import BeautifulSoup
from urllib.parse import urljoin


BASE_URL = "https://books.toscrape.com/"
START_PAGE = "catalogue/page-1.html"
TARGET_COUNT =70
SCRAPED_BOOKS = "scraped_books.json"


def scrape_page(url):
    try:
        response = requests.get(url, timeout= 10 )
        response.raise_for_status
    except requests.RequestException as e :
        print("Exception :",e)
    
    soup = BeautifulSoup(response.text,"html.parser")
    books = []
    for article in soup.select("article.product_pod"):
        title_tag = article.select_one("h3 >a")
        title = title_tag.get("title")
        price = article.select_one("p.price_color").text.strip()
        books.append({"title": title,"price" : price})

    next_link = soup.select_one("li.next > a")
    next_url = urljoin(url, next_link.get("href") if next_link else None)
    return books,next_url

def main():
    collected = []
    current_url = urljoin(BASE_URL, START_PAGE)
    while len(collected)< TARGET_COUNT and current_url:
        books, next_url = scrape_page(current_url)
        collected.extend(books)
        current_url = next_url

    collected = collected[:70]

    print(f"Scrapped {TARGET_COUNT} books: ")
    # print(collected)
    with open(SCRAPED_BOOKS,'w',encoding='utf-8') as f:
       json.dump(collected ,f , indent=2)
    print("Scraped successfully")


if __name__ == "__main__":
    main()

    





        

