import requests
from bs4 import BeautifulSoup
import time

URL = "https://www.pokemoncenter.com/product/10-10407-119/pokemon-tcg-mega-evolution-chaos-rising-booster-display-box-36-packs"

headers = {
    "User-Agent": "Mozilla/5.0"
}

while True:
    response = requests.get(URL, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    page = soup.text.lower()

    if "out of stock" not in page:
        print("🚨 ITEM MAY BE IN STOCK!")
    else:
        print("Still out of stock.")

    time.sleep(30)
