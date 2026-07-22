import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

books = []

for book in soup.find_all("article", class_="product_pod"):
    title = book.h3.a["title"]

    price = book.find("p",
                       class_="price_color").text.strip()
    price = ''.join(c for c in price if 
                    c.isdigit() or c =='.')
    gbp = float(price)

    inr = round(gbp * 115, 2)   # GBP to INR

    books.append([title, gbp, inr])

df = pd.DataFrame(books, columns=["Book Title", "Price (GBP)", "Price (INR)"])

df.to_csv("books_data.csv", index=False)

print(df.head())
print("Data saved successfully!")