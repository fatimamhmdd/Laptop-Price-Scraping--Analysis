import requests
import pandas as pd
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt

url = "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops"
response = requests.get(url)

s = BeautifulSoup(response.text, "html.parser")

products = s.find_all("div", class_="thumbnail")

data = []

for product in products:
    data.append({
        "Model": product.find("a", class_="title").text.strip(),
        "Price": float(
            product.find("h4", class_="price").text.replace("$", "")
        ),
        "Description": product.find("p", class_="description").text.strip()
    })

df = pd.DataFrame(data)

dfsorted = df.sort_values("Price")
dfsorted.to_excel("cheap_laptops_analysis.xlsx")

print("total number of products =", len(dfsorted))
print("Average =", df["Price"].mean())
print("Highest =", df["Price"].max())
print("Lowest =", df["Price"].min())

cheapest = dfsorted.head(6)
print(cheapest)

plt.figure(figsize=(8,5))
plt.title("Cheapest Laptops")
plt.bar(cheapest["Model"], cheapest["Price"])
plt.xlabel("Model")
plt.ylabel("Price")
plt.tight_layout()
plt.show()