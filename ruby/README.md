# Crawlora Craigslist API client for Ruby (`crawlora-craigslist`)

This Ruby gem calls Crawlora's hosted Craigslist API at `https://api.crawlora.net/api/v1`. It exposes 13 endpoints covering classified listings, geographic discovery, category filters, and recent postings; it does not call or scrape Craigslist directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-ruby-pricing)

## Install

```ruby
gem "crawlora-craigslist"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/craigslist"

client = Crawlora::Craigslist::Client.new
result = client.request("craigslist-categories", JSON.parse("{\"area\": \"sfbay\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 13 API operations.

```ruby
client = Crawlora::Craigslist::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Craigslist API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-craigslist/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-craigslist) for account setup, the API operation reference, and release history.
