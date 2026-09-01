"""Scrapes company info from wikipedia."""
import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_company_info():
    # Scrape company info from Wikipedia for the given ticker.
    url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    # Find the table containing the list of S&P 500 companies.
    table = soup.find("table", {"id": "constituents"})
    data = []
    # Initialize an empty list to store the scraped data.
    if table:
        rows = table.find_all("tr")[1:]  # Skip the header row
        for row in rows:
            cols = row.find_all("td")
            if cols:
                # Extract the ticker, company name, and sector from the table columns.
                ticker=cols[0].text.strip()
                company=cols[1].text.strip()
                sector=cols[2].text.strip()
                data.append([ticker, company, sector])
    return pd.DataFrame(data,columns=["Ticker", "Company", "Sector"])
df=scrape_company_info()
our_tickers = ["AAPL", "TSLA", "MSFT"]
# Filter the scraped data to include only the tickers of interest.
df=df[df["Ticker"].isin(our_tickers)]
print(df)
df.to_csv("data/raw/company_info.csv", index=False)
print("Saved to data/raw/company_info.csv")