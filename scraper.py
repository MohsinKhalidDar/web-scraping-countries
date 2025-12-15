import requests
import pandas as pd
from bs4 import BeautifulSoup

URL = "https://www.scrapethissite.com/pages/simple/"
res = requests.get(URL)

if res.status_code != 200:
    raise Exception("Failed to fetch webpage")

soup = BeautifulSoup(res.text, "html.parser")

countries = []

for h3 in soup.find_all("h3", class_="country-name"):
    name = h3.get_text(strip=True)
    
    population = h3.find_parent("div", class_="country").select_one(
        "span.country-population"
    ).get_text(strip=True)

    countries.append([name, int(population.replace(",", ""))])

df = pd.DataFrame(countries, columns=["Country", "Population"])

df.to_csv("data/cleaned/countries.csv", index=False)

print("Scraping completed successfully!")
