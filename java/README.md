# Crawlora Craigslist API client for Java

The official Java client for Crawlora's hosted Craigslist API. It exposes 13 endpoints covering classified listings, geographic discovery, category filters, and recent postings. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-craigslist</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-java-console) to get an API key.

```java
import net.crawlora.craigslist.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.categories(Map.ofEntries(Map.entry("area", "sfbay")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Craigslist API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-craigslist/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-craigslist)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=craigslist-java-api-docs)
