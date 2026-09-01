"""Creates a comparison chart of stock price trends."""
import pandas as pd
import matplotlib.pyplot as plt
def visualize_price_trends(merged_data, tickers):
    for ticker in tickers:
        ticker_data = merged_data[merged_data["Ticker"] == ticker]
        plt.plot(ticker_data["Date"], ticker_data["Close"], label=ticker)
    plt.xlabel("Date")
    plt.ylabel("Close Price")
    plt.title("Price Trends Comparison")
    plt.legend()
    plt.savefig("data/processed/price_trend_chart.png")
    print("Saved to data/processed/price_trend_chart.png")
    plt.show()
merged_data = pd.read_csv("data/processed/merged_data.csv")
merged_data["Date"] = pd.to_datetime(merged_data["Date"], utc=True)
visualize_price_trends(merged_data, ["AAPL", "TSLA", "MSFT"])