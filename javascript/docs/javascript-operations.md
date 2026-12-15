# Crawlora Craigslist JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `13`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| craigslist | `craigslist.areas` | `craigslist-areas` | `GET /craigslist/areas` | `group` (query "US" \| "Canada" \| "Europe" \| "Asia/Pacific/Middle East" \| "Oceania" \| "Latin America" \| "Africa")<br>`region` (query string)<br>`q` (query string) | `ApiKeyAuth` | `CraigslistAreasResponse` |  |
| craigslist | `craigslist.categories` | `craigslist-categories` | `GET /craigslist/categories` | `area` (query string) | `ApiKeyAuth` | `CraigslistCategoriesResponse` |  |
| craigslist | `craigslist.categoryCounts` | `craigslist-category-counts` | `GET /craigslist/category-counts` | `area` (query string required)<br>`q` (query string required)<br>`postal` (query string)<br>`lat` (query number)<br>`lon` (query number)<br>`search_distance` (query number)<br>`subarea` (query string) | `ApiKeyAuth` | `CraigslistCategoryCountsResponse` |  |
| craigslist | `craigslist.categoryFilters` | `craigslist-category-filters` | `GET /craigslist/category-filters` | `category` (query string required)<br>`area` (query string) | `ApiKeyAuth` | `CraigslistCategoryFiltersResponse` |  |
| craigslist | `craigslist.hubs` | `craigslist-hubs` | `GET /craigslist/hubs` | `area` (query string required) | `ApiKeyAuth` | `CraigslistHubsResponse` |  |
| craigslist | `craigslist.likelyCategories` | `craigslist-likely-categories` | `GET /craigslist/likely-categories` | `area` (query string required)<br>`q` (query string required) | `ApiKeyAuth` | `CraigslistLikelyCategoriesResponse` |  |
| craigslist | `craigslist.locations` | `craigslist-locations` | `GET /craigslist/locations` | `lat` (query number required)<br>`lon` (query number required) | `ApiKeyAuth` | `CraigslistLocationsResponse` |  |
| craigslist | `craigslist.nearbyPostal` | `craigslist-nearby-postal` | `GET /craigslist/nearby-postal` | `lat` (query number required)<br>`lon` (query number required) | `ApiKeyAuth` | `CraigslistNearbyPostalResponse` |  |
| craigslist | `craigslist.newPostings` | `craigslist-new-postings` | `GET /craigslist/new-postings` | `area` (query string required)<br>`section` (query "bbb" \| "ccc" \| "eee" \| "ggg" \| "hhh" \| "jjj" \| "rrr" \| "sss" required)<br>`date` (query string)<br>`days_ago` (query number)<br>`limit` (query number)<br>`offset` (query number) | `ApiKeyAuth` | `CraigslistNewPostingsResponse` |  |
| craigslist | `craigslist.newPostingsIndex` | `craigslist-new-postings-index` | `GET /craigslist/new-postings/index` | `days_ago` (query number)<br>`area` (query string)<br>`section` (query "bbb" \| "ccc" \| "eee" \| "ggg" \| "hhh" \| "jjj" \| "rrr" \| "sss") | `ApiKeyAuth` | `CraigslistNewPostingsIndexResponse` |  |
| craigslist | `craigslist.posting` | `craigslist-posting` | `GET /craigslist/posting` | `url` (query string)<br>`slug` (query string)<br>`uuid` (query string) | `ApiKeyAuth` | `CraigslistPostingResponse` |  |
| craigslist | `craigslist.search` | `craigslist-search` | `GET /craigslist/search` | `area` (query string required)<br>`category` (query string required)<br>`q` (query string)<br>`sort` (query "date" \| "dateoldest" \| "rel" \| "priceasc" \| "pricedsc" \| "dist")<br>`min_price` (query number)<br>`max_price` (query number)<br>`has_pic` (query boolean)<br>`posted_today` (query boolean)<br>`title_only` (query boolean)<br>`postal` (query string)<br>`search_distance` (query number)<br>`lat` (query number)<br>`lon` (query number) | `ApiKeyAuth` | `CraigslistSearchResponse` |  |
| craigslist | `craigslist.suggest` | `craigslist-suggest` | `GET /craigslist/suggest` | `type` (query "search" \| "makemodel" \| "location" required)<br>`q` (query string required)<br>`area` (query string)<br>`category` (query string)<br>`lat` (query number)<br>`lon` (query number) | `ApiKeyAuth` | `CraigslistSuggestResponse` |  |
