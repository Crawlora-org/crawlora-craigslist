# Craigslist API endpoint reference and client usage

This reference lists all 13 public Craigslist API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/craigslist`, `crawlora-craigslist`, and `crawlora-craigslist` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Craigslist locally; Crawlora is independent from and not endorsed by Craigslist or its owners.

The package tracks the public API contract revision `sha256:9203ee8dfa678a1e710c84cbcb09ec0367df5bd118f07bbb253db79334f7c9d8` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `craigslist`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `areas` | `areas` | `craigslist.areas` | `GET /craigslist/areas` | `group` (query, optional; values: `US`, `Canada`, `Europe`, `Asia/Pacific/Middle East`, `Oceania`, `Latin America`, `Africa`), `region` (query, optional), `q` (query, optional) | List Craigslist areas |
| `categories` | `categories` | `craigslist.categories` | `GET /craigslist/categories` | `area` (query, optional) | List Craigslist categories |
| `categoryCounts` | `category_counts` | `craigslist.category_counts` | `GET /craigslist/category-counts` | `area` (query, required), `q` (query, required), `postal` (query, optional), `lat` (query, optional), `lon` (query, optional), `search_distance` (query, optional), `subarea` (query, optional) | Count Craigslist matches per category |
| `categoryFilters` | `category_filters` | `craigslist.category_filters` | `GET /craigslist/category-filters` | `category` (query, required), `area` (query, optional) | List a Craigslist category's filters |
| `hubs` | `hubs` | `craigslist.hubs` | `GET /craigslist/hubs` | `area` (query, required) | List every category and hub of one Craigslist area |
| `likelyCategories` | `likely_categories` | `craigslist.likely_categories` | `GET /craigslist/likely-categories` | `area` (query, required), `q` (query, required) | Find likely Craigslist categories for a query |
| `locations` | `locations` | `craigslist.locations` | `GET /craigslist/locations` | `lat` (query, required), `lon` (query, required) | Resolve a point to a Craigslist area |
| `nearbyPostal` | `nearby_postal` | `craigslist.nearby_postal` | `GET /craigslist/nearby-postal` | `lat` (query, required), `lon` (query, required) | List the postal codes nearest a point on Craigslist |
| `newPostings` | `new_postings` | `craigslist.new_postings` | `GET /craigslist/new-postings` | `area` (query, required), `section` (query, required; values: `bbb`, `ccc`, `eee`, `ggg`, `hhh`, `jjj`, `rrr`, `sss`), `date` (query, optional), `days_ago` (query, optional), `limit` (query, optional), `offset` (query, optional) | List one day's new Craigslist postings for an area and section |
| `newPostingsIndex` | `new_postings_index` | `craigslist.new_postings_index` | `GET /craigslist/new-postings/index` | `days_ago` (query, optional), `area` (query, optional), `section` (query, optional; values: `bbb`, `ccc`, `eee`, `ggg`, `hhh`, `jjj`, `rrr`, `sss`) | List the files of one day of the Craigslist postings feed |
| `posting` | `posting` | `craigslist.posting` | `GET /craigslist/posting` | `url` (query, optional), `slug` (query, optional), `uuid` (query, optional) | Get a Craigslist posting |
| `search` | `search` | `craigslist.search` | `GET /craigslist/search` | `area` (query, required), `category` (query, required), `q` (query, optional), `sort` (query, optional; values: `date`, `dateoldest`, `rel`, `priceasc`, `pricedsc`, `dist`), `min_price` (query, optional), `max_price` (query, optional), `has_pic` (query, optional), `posted_today` (query, optional), `title_only` (query, optional), `postal` (query, optional), `search_distance` (query, optional), `lat` (query, optional), `lon` (query, optional) | Search Craigslist |
| `suggest` | `suggest` | `craigslist.suggest` | `GET /craigslist/suggest` | `type` (query, required; values: `search`, `makemodel`, `location`), `q` (query, required), `area` (query, optional), `category` (query, optional), `lat` (query, optional), `lon` (query, optional) | Complete a Craigslist search term, vehicle or place |

## Client forms

- JavaScript: import `CraigslistClient` (also exported as `Client`) from `@crawlora-org/craigslist`; use `new CraigslistClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `CraigslistClient` (also exported as `Client`) from `crawlora_craigslist`; use `with CraigslistClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncCraigslistClient`, used with `async with` and `await`.
- Rust: add `crawlora-craigslist` with Cargo; import `Client` and the generated operation parameter struct, then call `client.craigslist.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-craigslist/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
