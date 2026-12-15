import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class CraigslistClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  areas(params?: OperationParamsMap["craigslist-areas"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["craigslist-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categoryCounts(params: OperationParamsMap["craigslist-category-counts"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categoryFilters(params: OperationParamsMap["craigslist-category-filters"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  hubs(params: OperationParamsMap["craigslist-hubs"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  likelyCategories(params: OperationParamsMap["craigslist-likely-categories"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  locations(params: OperationParamsMap["craigslist-locations"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  nearbyPostal(params: OperationParamsMap["craigslist-nearby-postal"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newPostings(params: OperationParamsMap["craigslist-new-postings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newPostingsIndex(params?: OperationParamsMap["craigslist-new-postings-index"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  posting(params?: OperationParamsMap["craigslist-posting"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["craigslist-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  suggest(params: OperationParamsMap["craigslist-suggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  areas(params?: OperationParamsMap["craigslist-areas"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["craigslist-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categoryCounts(params: OperationParamsMap["craigslist-category-counts"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categoryFilters(params: OperationParamsMap["craigslist-category-filters"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  hubs(params: OperationParamsMap["craigslist-hubs"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  likelyCategories(params: OperationParamsMap["craigslist-likely-categories"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  locations(params: OperationParamsMap["craigslist-locations"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  nearbyPostal(params: OperationParamsMap["craigslist-nearby-postal"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newPostings(params: OperationParamsMap["craigslist-new-postings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newPostingsIndex(params?: OperationParamsMap["craigslist-new-postings-index"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  posting(params?: OperationParamsMap["craigslist-posting"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["craigslist-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  suggest(params: OperationParamsMap["craigslist-suggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  areas(...args: OperationRequestArgs<"craigslist-areas">): Promise<OperationResponseMap["craigslist-areas"]>;
  categories(...args: OperationRequestArgs<"craigslist-categories">): Promise<OperationResponseMap["craigslist-categories"]>;
  categoryCounts(...args: OperationRequestArgs<"craigslist-category-counts">): Promise<OperationResponseMap["craigslist-category-counts"]>;
  categoryFilters(...args: OperationRequestArgs<"craigslist-category-filters">): Promise<OperationResponseMap["craigslist-category-filters"]>;
  hubs(...args: OperationRequestArgs<"craigslist-hubs">): Promise<OperationResponseMap["craigslist-hubs"]>;
  likelyCategories(...args: OperationRequestArgs<"craigslist-likely-categories">): Promise<OperationResponseMap["craigslist-likely-categories"]>;
  locations(...args: OperationRequestArgs<"craigslist-locations">): Promise<OperationResponseMap["craigslist-locations"]>;
  nearbyPostal(...args: OperationRequestArgs<"craigslist-nearby-postal">): Promise<OperationResponseMap["craigslist-nearby-postal"]>;
  newPostings(...args: OperationRequestArgs<"craigslist-new-postings">): Promise<OperationResponseMap["craigslist-new-postings"]>;
  newPostingsIndex(...args: OperationRequestArgs<"craigslist-new-postings-index">): Promise<OperationResponseMap["craigslist-new-postings-index"]>;
  posting(...args: OperationRequestArgs<"craigslist-posting">): Promise<OperationResponseMap["craigslist-posting"]>;
  search(...args: OperationRequestArgs<"craigslist-search">): Promise<OperationResponseMap["craigslist-search"]>;
  suggest(...args: OperationRequestArgs<"craigslist-suggest">): Promise<OperationResponseMap["craigslist-suggest"]>;
}
export { CraigslistClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default CraigslistClient;
