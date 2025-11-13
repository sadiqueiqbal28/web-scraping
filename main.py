import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all('span',class_="text")
author = soup.find_all('small',class_="author")

for i,j in zip(quotes,author):
    print(i.text)
    print("Author: ",j.text)
    print("-----")