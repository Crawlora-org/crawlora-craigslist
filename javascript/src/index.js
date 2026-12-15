import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class CraigslistClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-craigslist-js/0.1.0" });
    this["areas"] = (...args) => this.request("craigslist-areas", ...args);
    this["categories"] = (...args) => this.request("craigslist-categories", ...args);
    this["categoryCounts"] = (...args) => this.request("craigslist-category-counts", ...args);
    this["categoryFilters"] = (...args) => this.request("craigslist-category-filters", ...args);
    this["hubs"] = (...args) => this.request("craigslist-hubs", ...args);
    this["likelyCategories"] = (...args) => this.request("craigslist-likely-categories", ...args);
    this["locations"] = (...args) => this.request("craigslist-locations", ...args);
    this["nearbyPostal"] = (...args) => this.request("craigslist-nearby-postal", ...args);
    this["newPostings"] = (...args) => this.request("craigslist-new-postings", ...args);
    this["newPostingsIndex"] = (...args) => this.request("craigslist-new-postings-index", ...args);
    this["posting"] = (...args) => this.request("craigslist-posting", ...args);
    this["search"] = (...args) => this.request("craigslist-search", ...args);
    this["suggest"] = (...args) => this.request("craigslist-suggest", ...args);
  }
}

export { CraigslistClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default CraigslistClient;
