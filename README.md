# Craigslist clients for Crawlora

Official Crawlora client packages for the hosted Craigslist API. Access 13 API endpoints covering classified listings, geographic discovery, category filters, and recent postings from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Craigslist locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Craigslist or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/craigslist`](javascript/README.md)
- Python: [`crawlora-craigslist`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-craigslist`](go.mod)
- Ruby: [`crawlora-craigslist`](ruby/README.md)
- Java: [`net.crawlora:crawlora-craigslist:0.1.0`](java/README.md)
- PHP: [`crawlora/craigslist`](php/README.md)
- Rust: [`crawlora-craigslist`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 13 selected public Craigslist API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
