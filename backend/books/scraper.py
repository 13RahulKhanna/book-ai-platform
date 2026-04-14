import requests
from bs4 import BeautifulSoup
from .models import Book

def scrape_books():
    url = "https://books.toscrape.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.select(".product_pod")

    for book in books:
        # ✅ FIXED title
        title = book.h3.a["title"]

        # ✅ FIXED price
        price_text = book.find("p", class_="price_color").text

        # 💱 convert to INR
        price = float(price_text.replace('£', '').replace('Â', '').strip())        
        price_inr = round(price * 105, 2)
        price = f"₹{price_inr}"

        # avoid duplicates
        if not Book.objects.filter(title=title).exists():
            Book.objects.create(
                title=title,
                author="Unknown",
                description=f"{title} is a book available for purchase at price {price}.",
                rating=4.0,
                url=url
            )

    return "Scraping Done"