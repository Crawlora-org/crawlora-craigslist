# crawlora-craigslist — Craigslist API client for Python

Python client for Crawlora's hosted Craigslist API. It exposes 13 API endpoints covering classified listings, geographic discovery, category filters, and recent postings. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-python-homepage); the package does not run a browser or scrape
Craigslist locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Craigslist or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-python-pricing)

## Install

```sh
python -m pip install crawlora-craigslist
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_craigslist import CraigslistClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CraigslistClient(api_key=api_key) as client:
    result_1 = client.categories(area='sfbay')
    print(result_1)
    result_2 = client.search(area='sfbay', category='bia', q='bicycle')
    print(result_2)
```

The package also exports `Client` as an alias for `CraigslistClient`. Operation
methods are available directly in snake_case and through the `craigslist`
group. The async package client is `AsyncCraigslistClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-craigslist/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-craigslist/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_craigslist import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.categories(area='sfbay')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-craigslist/blob/main/examples/python.py) for a complete usage example.

## Supported Craigslist API endpoints

This package exposes every route below through direct snake_case methods and the `craigslist` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-craigslist/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/craigslist/areas` | `craigslist-areas` | List Craigslist areas |
| `GET` | `/craigslist/categories` | `craigslist-categories` | List Craigslist categories |
| `GET` | `/craigslist/category-counts` | `craigslist-category-counts` | Count Craigslist matches per category |
| `GET` | `/craigslist/category-filters` | `craigslist-category-filters` | List a Craigslist category's filters |
| `GET` | `/craigslist/hubs` | `craigslist-hubs` | List every category and hub of one Craigslist area |
| `GET` | `/craigslist/likely-categories` | `craigslist-likely-categories` | Find likely Craigslist categories for a query |
| `GET` | `/craigslist/locations` | `craigslist-locations` | Resolve a point to a Craigslist area |
| `GET` | `/craigslist/nearby-postal` | `craigslist-nearby-postal` | List the postal codes nearest a point on Craigslist |
| `GET` | `/craigslist/new-postings` | `craigslist-new-postings` | List one day's new Craigslist postings for an area and section |
| `GET` | `/craigslist/new-postings/index` | `craigslist-new-postings-index` | List the files of one day of the Craigslist postings feed |
| `GET` | `/craigslist/posting` | `craigslist-posting` | Get a Craigslist posting |
| `GET` | `/craigslist/search` | `craigslist-search` | Search Craigslist |
| `GET` | `/craigslist/suggest` | `craigslist-suggest` | Complete a Craigslist search term, vehicle or place |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
