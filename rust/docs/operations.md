# Crawlora Craigslist Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `13`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| craigslist | `craigslist.areas` | `craigslist-areas` | `GET /craigslist/areas` | `group` (query String enum{US, Canada, Europe, Asia/Pacific/Middle East, Oceania, Latin America, Africa})<br>`region` (query String)<br>`q` (query String) | `ApiKeyAuth` | `CraigslistAreasResponse` |  |
| craigslist | `craigslist.categories` | `craigslist-categories` | `GET /craigslist/categories` | `area` (query String) | `ApiKeyAuth` | `CraigslistCategoriesResponse` |  |
| craigslist | `craigslist.category_counts` | `craigslist-category-counts` | `GET /craigslist/category-counts` | `area` (query String required)<br>`q` (query String required)<br>`postal` (query String)<br>`lat` (query f64)<br>`lon` (query f64)<br>`search_distance` (query i64)<br>`subarea` (query String) | `ApiKeyAuth` | `CraigslistCategoryCountsResponse` |  |
| craigslist | `craigslist.category_filters` | `craigslist-category-filters` | `GET /craigslist/category-filters` | `category` (query String required)<br>`area` (query String) | `ApiKeyAuth` | `CraigslistCategoryFiltersResponse` |  |
| craigslist | `craigslist.hubs` | `craigslist-hubs` | `GET /craigslist/hubs` | `area` (query String required) | `ApiKeyAuth` | `CraigslistHubsResponse` |  |
| craigslist | `craigslist.likely_categories` | `craigslist-likely-categories` | `GET /craigslist/likely-categories` | `area` (query String required)<br>`q` (query String required) | `ApiKeyAuth` | `CraigslistLikelyCategoriesResponse` |  |
| craigslist | `craigslist.locations` | `craigslist-locations` | `GET /craigslist/locations` | `lat` (query f64 required)<br>`lon` (query f64 required) | `ApiKeyAuth` | `CraigslistLocationsResponse` |  |
| craigslist | `craigslist.nearby_postal` | `craigslist-nearby-postal` | `GET /craigslist/nearby-postal` | `lat` (query f64 required)<br>`lon` (query f64 required) | `ApiKeyAuth` | `CraigslistNearbyPostalResponse` |  |
| craigslist | `craigslist.new_postings` | `craigslist-new-postings` | `GET /craigslist/new-postings` | `area` (query String required)<br>`section` (query String enum{bbb, ccc, eee, ggg, hhh, jjj, rrr, sss} required)<br>`date` (query String)<br>`days_ago` (query i64)<br>`limit` (query i64)<br>`offset` (query i64) | `ApiKeyAuth` | `CraigslistNewPostingsResponse` |  |
| craigslist | `craigslist.new_postings_index` | `craigslist-new-postings-index` | `GET /craigslist/new-postings/index` | `days_ago` (query i64)<br>`area` (query String)<br>`section` (query String enum{bbb, ccc, eee, ggg, hhh, jjj, rrr, sss}) | `ApiKeyAuth` | `CraigslistNewPostingsIndexResponse` |  |
| craigslist | `craigslist.posting` | `craigslist-posting` | `GET /craigslist/posting` | `url` (query String)<br>`slug` (query String)<br>`uuid` (query String) | `ApiKeyAuth` | `CraigslistPostingResponse` |  |
| craigslist | `craigslist.search` | `craigslist-search` | `GET /craigslist/search` | `area` (query String required)<br>`category` (query String required)<br>`q` (query String)<br>`sort` (query String enum{date, dateoldest, rel, priceasc, pricedsc, dist})<br>`min_price` (query i64)<br>`max_price` (query i64)<br>`has_pic` (query bool)<br>`posted_today` (query bool)<br>`title_only` (query bool)<br>`postal` (query String)<br>`search_distance` (query i64)<br>`lat` (query f64)<br>`lon` (query f64) | `ApiKeyAuth` | `CraigslistSearchResponse` |  |
| craigslist | `craigslist.suggest` | `craigslist-suggest` | `GET /craigslist/suggest` | `type` (query String enum{search, makemodel, location} required)<br>`q` (query String required)<br>`area` (query String)<br>`category` (query String)<br>`lat` (query f64)<br>`lon` (query f64) | `ApiKeyAuth` | `CraigslistSuggestResponse` |  |
