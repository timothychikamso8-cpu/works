import requests
from bs4 import BeautifulSoup


response = requests.get("https://books.toscrape.com")
data = response.text

soup = BeautifulSoup(data,"html.parser")

print(soup)