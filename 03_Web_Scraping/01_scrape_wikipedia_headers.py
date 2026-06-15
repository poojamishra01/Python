"""
 Challenge: Scrape Wikipedia h2 Headers

Use the `requests` and `BeautifulSoup` libraries to fetch the Wikipedia page on Python (programming language).

Your task is to:
1. Download the HTML of the page.
2. Parse all `<h2>` section headers.
3. Store the clean header titles in a list.
4. Print the total count and display the first 10 section titles.

Bonus:
- Remove any trailing "[edit]" from the headers.
- Handle network errors gracefully.
"""

import requests
from bs4 import BeautifulSoup

URL = "https://www.woodledoodledesigns.com"

def get_headers(url):
    try:
        response = requests.get(url)
        response.raise_for_status()

    except requests.RequestException as e: 
        print("Exception occured : ",e)
    
    soup = BeautifulSoup(response.text,"html.parser")
    h2_tags = soup.find_all("h2")

    # print(h2_tags)
    headers = []
    for tag in h2_tags:
        header = tag.get_text(strip = True)
        if header.lower() != 'contents'.lower():
            headers.append(header)
    print(headers)

    
get_headers(URL)
    