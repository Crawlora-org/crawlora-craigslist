import { CraigslistClient } from "../src/index.js";

const client = new CraigslistClient({ apiKey: "test-key" });
void client.categoryCounts({"area": "sample", "q": "sample"});
void client.request("craigslist-category-counts", {"area": "sample", "q": "sample"});
const streamResponse: Promise<Response> = client.request("craigslist-category-counts", {"area": "sample", "q": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("craigslist-category-counts", {"area": "sample", "q": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.categoryCounts({"area": "sample", "q": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("craigslist-category-counts", {"area": "sample", "q": "sample", "postal": "sample", "lat": 1, "lon": 1, "search_distance": 1, "subarea": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("craigslist-category-counts", {"area": "sample", "q": "sample"}, { responseType: "text" });
void rawText;


void client.areas();
void client.request("craigslist-areas");
// @ts-expect-error The selected operation requires its documented params.
void client.categoryCounts();
