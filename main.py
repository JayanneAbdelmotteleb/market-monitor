"""Main entry point for the market monitor application."""
import subprocess
import sys
steps = [
    ("Fetching price data...", "src/fetch_data.py"),
    ("Scraping company info...", "src/scrape_data.py"),
    ("Processing and merging data...", "src/process.py"),
    ("Generating visualization...", "src/visualize.py"),
]
for description, script in steps:
    print(description)
    subprocess.run([sys.executable, script],check=True)