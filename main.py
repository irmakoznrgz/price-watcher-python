import requests 
from bs4 import BeautifulSoup
import json
import time

all_books_json = []

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

for page_no in range(1, 51):
    url = f"https://books.toscrape.com/catalogue/page-{page_no}.html"
    response = requests.get(url)
    response.encoding = response.apparent_encoding
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    books = soup.find_all("article", class_="product_pod")
    
    for book in books:
        name = book.h3.a["title"]
        price = float(book.find("p", class_="price_color").text.strip().replace("£", ""))
        stock = book.find("p", class_ ="instock availability").text.strip()
        rating_text = book.find("p", class_ = "star-rating")["class"][1]
        rating_numeric = rating_map.get(rating_text, 0)

        all_books_json.append({
            "book_name": name, 
            "price": price, 
            "book_stock": stock, 
            "book_rating": rating_numeric
        })

    print(f"Page {page_no} successfully scraped.")

    time.sleep(0.1)

with open ("all_books.json", "w", encoding="utf-8") as f:
    json.dump(all_books_json, f, ensure_ascii=False, indent=4)

print(f"Successfuly! {len(all_books_json)} piece books are JSON save.")

opportunity_books = []

for book in all_books_json:
    if book["book_rating"] == 5 and book["price"] <= 20:
        opportunity_books.append(book)

with open("opportunity_books.json", "w", encoding="utf-8") as f:
    json.dump(opportunity_books, f, ensure_ascii=False, indent=4)

print(f"Filtering Completed! {len(opportunity_books)} piece opportunity book found.")

most_expensive = max(all_books_json, key=lambda x: x["price"])

most_cheap = min(all_books_json, key=lambda x: x["price"])

print("-" * 30)
print(f"Most Expensive Book: {most_expensive['book_name']}, Price: £{most_expensive['price']}")
print("-" * 30)
print(f"Most Cheap Book: {most_cheap['book_name']}, Price: £{most_cheap['price']}")
print("-" * 30)

sum_price = sum(book["price"] for book in all_books_json)
average_price = sum_price / len(all_books_json)

print(f"The average price of 1000 books are £{average_price:.2f} on the site.")
