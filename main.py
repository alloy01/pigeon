import requests
from bs4 import BeautifulSoup
import pandas as pd

headers = {
    "User-Agent": "Mozilla/5.0"
}

data_dict = {
    "headline": [],
    "link": []
}

target_url = 'https://www.hindustantimes.com/india-news'

for i in range(1, 100):
    target_page = requests.get(target_url, headers=headers)
    target_html = target_page.text

    target_soup = BeautifulSoup(target_html, 'html.parser')

    target_data = target_soup.find_all('h2', class_='hdg3')

    for news in target_data:
        headline = news.find('a')
        data_dict["headline"].append(headline.text)
        data_dict["link"].append(headline["href"])


df = pd.DataFrame(data_dict)
df.to_json("news.json")