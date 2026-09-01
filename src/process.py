"""Processes the fetched and scraped data."""
"""Merges price data with company info and computes analysis metrics."""
import pandas as pd
# Load the price data and company info
price_data = pd.read_csv("data/raw/price_data.csv")
company_info = pd.read_csv("data/raw/company_info.csv")
# Merge the data on the Ticker column
merged_data = pd.merge(price_data, company_info, on="Ticker", how="left")
merged_data["Date"] = pd.to_datetime(merged_data["Date"], utc=True)
merged_data = merged_data.sort_values(["Ticker", "Date"])

# Compute analysis metrics 
merged_data["Daily Return"] = merged_data.groupby("Ticker")["Close"].pct_change()
# 20-Day Moving Average
merged_data["20-Day MA"] = merged_data.groupby("Ticker")["Close"].transform(lambda x: x.rolling(20).mean())
# Volatility 
merged_data["Volatility"] = merged_data.groupby("Ticker")["Daily Return"].transform(lambda x: x.rolling(20).std())
merged_data = merged_data.dropna(subset=["20-Day MA", "Volatility"])
# Save the processed data
merged_data.to_csv("data/processed/merged_data.csv", index=False)
print("Saved to data/processed/merged_data.csv")
