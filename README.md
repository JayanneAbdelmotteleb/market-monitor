# market-monitor
# Tech Stock Market Monitor

An automated Python pipeline that fetches historical stock data via API, scrapes company info from Wikipedia, computes key financial metrics, and generates a price trend comparison chart.

## What it does

- Fetches daily historical price data (Open, High, Low, Close, Volume) for AAPL, TSLA, and MSFT using the `yfinance` API
- Scrapes company name and sector info from Wikipedia's S&P 500 companies table using `BeautifulSoup`
- Merges both data sources and computes:
  - Daily % return
  - 20-day moving average
  - 20-day rolling volatility
- Exports the final cleaned dataset to CSV
- Generates a price trend comparison chart (PNG)

## Tools used

Python, Pandas, yfinance, BeautifulSoup, Requests, Matplotlib

## Project structure

\`\`\`
market-monitor/
├── src/
│   ├── fetch_data.py      # API data collection
│   ├── scrape_data.py     # Web scraping
│   ├── process.py         # Merging + metrics
│   └── visualize.py       # Chart generation
├── data/
│   ├── raw/                # Unprocessed data
│   └── processed/          # Final CSV + chart
├── main.py                 # Runs the full pipeline
└── requirements.txt
\`\`\`

## How to run it

\`\`\`bash
pip install -r requirements.txt
python main.py
\`\`\`

This runs the entire pipeline end-to-end: fetch → scrape → process → visualize.

## Sample output

![Price trend chart](data/processed/price_trend_chart.png)

## What I'd add next

- Predictive modeling (e.g. next-day price direction) using scikit-learn
- Automated daily runs via GitHub Actions
- Interactive dashboard (Streamlit)