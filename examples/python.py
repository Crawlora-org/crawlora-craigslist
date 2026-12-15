import os

from crawlora_craigslist import CraigslistClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CraigslistClient(api_key=api_key) as client:
    categories = client.categories(area='sfbay')
    print('categories', categories)
    search = client.search(area='sfbay', category='bia', q='bicycle')
    print('search', search)
