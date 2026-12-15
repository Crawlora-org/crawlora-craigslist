# @crawlora-org/craigslist — Craigslist API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Craigslist API.
It exposes 13 API endpoints for classified listings, geographic discovery, category filters, and recent postings through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-javascript-homepage). It does not run a browser or scrape Craigslist locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Craigslist or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-javascript-pricing)

## Install

```sh
npm install @crawlora-org/craigslist
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { CraigslistClient } from "@crawlora-org/craigslist";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CraigslistClient({ apiKey });
const result1 = await client.categories({ area: "sfbay" });
console.log(result1);
const result2 = await client.search({ area: "sfbay", category: "bia", q: "bicycle" });
console.log(result2);
```

The client also exports `Client` as an alias for `CraigslistClient`. Operation
methods are available directly in camelCase and through the `craigslist`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-craigslist/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-craigslist/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Craigslist API endpoints

This package exposes each route below as a direct method and through the `craigslist` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-craigslist/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
