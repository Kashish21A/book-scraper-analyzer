"""
scraper.py
-----------
Yeh script books.toscrape.com (ek practice website, jo scraping ke liye
hi bani hai) se book ka data nikalta hai:
   - Title
   - Price
   - Rating
   - Availability

books.toscrape.com use kar rahe hain kyunki:
  1. Legally scrape kar sakte ho (koi permission issue nahi)
  2. Structure simple hai, beginners ke liye perfect
  3. Multiple pages hain, so pagination bhi practice ho jayega
"""

import re
import requests
from bs4 import BeautifulSoup
import time

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

# Rating word ko number me convert karne ke liye
RATING_MAP = {
    "One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5
}


def get_page_html(url):
    """Ek URL ka HTML content fetch karta hai."""
    headers = {"User-Agent": "Mozilla/5.0"}  # site ko batata hai ki hum browser hain
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()  # agar error aaye to turant pata chal jaye
    response.encoding = "utf-8"  # £ jaise symbols sahi se decode hone ke liye
    return response.text


def parse_books(html):
    """
    Ek page ke HTML se sabhi books ka data nikalta hai.
    Return: list of dictionaries
    """
    soup = BeautifulSoup(html, "html.parser")
    books = []

    # har book <article class="product_pod"> ke andar hoti hai
    for article in soup.find_all("article", class_="product_pod"):
        title = article.h3.a["title"]

        price_text = article.find("p", class_="price_color").text
        # Regex se sirf digits aur dot nikaal rahe hain - currency symbol
        # (£, Â£, $ jo bhi encoding issue se aaye) ignore ho jaayega
        price_match = re.search(r"[\d.]+", price_text)
        price = float(price_match.group()) if price_match else 0.0

        rating_class = article.find("p", class_="star-rating")["class"][1]
        rating = RATING_MAP.get(rating_class, 0)

        availability = article.find("p", class_="instock availability").text.strip()

        books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "availability": availability
        })

    return books


def scrape_all_pages(num_pages=5):
    """
    Multiple pages scrape karta hai aur ek list return karta hai.
    num_pages badha kar zyada data le sakte ho (max ~50 pages hain site pe).
    """
    all_books = []

    for page in range(1, num_pages + 1):
        url = BASE_URL.format(page)
        print(f"Scraping page {page}...")

        try:
            html = get_page_html(url)
            books = parse_books(html)
            all_books.extend(books)
        except requests.exceptions.RequestException as e:
            print(f"Page {page} par error aaya: {e}")
            break

        time.sleep(1)  # server ko overload na karein - polite scraping

    print(f"\nTotal {len(all_books)} books scrape ho gayi!")
    return all_books


if __name__ == "__main__":
    data = scrape_all_pages(num_pages=5)
    for book in data[:3]:  # first 3 books dikhane ke liye
        print(book)
