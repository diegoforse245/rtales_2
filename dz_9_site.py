from bs4 import BeautifulSoup
import requests

url = "https://privatbank.ua"
response = requests.get(url)
soup = BeautifulSoup(response.content, features="html.parser")

usd_buy = soup.find("td", {"id": "USD_buy"})
usd_sell = soup.find("td", {"id": "USD_sell"})

print("USD buy:", usd_buy.text.strip())
print("USD sell:", usd_sell.text.strip())