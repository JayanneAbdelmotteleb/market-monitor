"""Fetches historical daily price data for a set of tickers using yfinance."""
import yfinance as yf
import pandas as pd
def fetch_price_data(tickers, start_date, end_date):
    """Fetch historical daily price data for the given tickers between start_date and end_date."""
    all_data = []
    for ticker in tickers:
        # Fetch historical data for the current ticker.
        stock=yf.Ticker(ticker)
        data= stock.history(start=start_date, end=end_date)
        # Add the ticker column and append the data to the list.
        data['Ticker'] = ticker
        all_data.append(data)
    # Concatenate all the individual ticker data into a single DataFrame and return it.
    return pd.concat(all_data)
tickers = ["AAPL", "TSLA", "MSFT"]
start_date = "2024-01-01"
end_date = "2026-09-01"
data = fetch_price_data(tickers, start_date, end_date)
# Reset the index of the DataFrame.
data = data.reset_index()
print(data.head())
# Save the fetched data to a CSV file.
data.to_csv("data/raw/price_data.csv", index=False)
print("Saved to data/raw/price_data.csv")
