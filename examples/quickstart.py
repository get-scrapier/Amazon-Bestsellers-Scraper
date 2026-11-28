"""Amazon Best Sellers Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_amazon_bestsellers import AmazonBestsellers

category_url = "https://www.amazon.com/Best-Sellers/zgbs/electronics/"

client = AmazonBestsellers()  # reads SCRAPIER_API_KEY

top = client.bestsellers(category_url, max_items=100)
for item in top:
    print(item["position"], item["name"], item["price"])
