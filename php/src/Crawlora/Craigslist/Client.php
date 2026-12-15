<?php

declare(strict_types=1);

namespace Crawlora\Craigslist;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'craigslist';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 13;
    public const OPERATION_IDS = ["craigslist-areas", "craigslist-categories", "craigslist-category-counts", "craigslist-category-filters", "craigslist-hubs", "craigslist-likely-categories", "craigslist-locations", "craigslist-nearby-postal", "craigslist-new-postings", "craigslist-new-postings-index", "craigslist-posting", "craigslist-search", "craigslist-suggest"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"craigslist-areas": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-areas", "method": "GET", "params": [{"description": "Geographic group", "enum": ["US", "Canada", "Europe", "Asia/Pacific/Middle East", "Oceania", "Latin America", "Africa"], "in": "query", "name": "group", "type": "string"}, {"description": "State, province or country heading, case-insensitive", "in": "query", "name": "region", "type": "string", "x-example": "California"}, {"description": "Text that must appear in the area name or slug", "in": "query", "name": "q", "type": "string", "x-example": "york"}], "path": "/craigslist/areas", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["US", "Canada", "Europe", "Asia/Pacific/Middle East", "Oceania", "Latin America", "Africa"], "in": "query", "name": "group", "type": "string"}, {"in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "q", "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-categories": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-categories", "method": "GET", "params": [{"default": "sfbay", "description": "Area slug from craigslist_areas", "in": "query", "name": "area", "type": "string"}], "path": "/craigslist/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "area", "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-category-counts": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-category-counts", "method": "GET", "params": [{"description": "Area slug from craigslist_areas", "in": "query", "name": "area", "required": true, "type": "string", "x-example": "sfbay"}, {"description": "Search text to count matches for", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "bicycle"}, {"description": "Postal or ZIP code to count around", "in": "query", "name": "postal", "type": "string", "x-example": "10001"}, {"description": "Latitude to count around; requires lon", "in": "query", "name": "lat", "type": "number"}, {"description": "Longitude to count around; requires lat", "in": "query", "name": "lon", "type": "number"}, {"description": "Radius in miles around postal or lat and lon", "in": "query", "maximum": 10000, "minimum": 1, "name": "search_distance", "type": "integer"}, {"description": "Subarea abbreviation from the subarea filter of craigslist_category_filters", "in": "query", "name": "subarea", "type": "string", "x-example": "nby"}], "path": "/craigslist/category-counts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "area", "required": true, "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "postal", "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}, {"in": "query", "name": "search_distance", "type": "integer"}, {"in": "query", "name": "subarea", "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-category-filters": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-category-filters", "method": "GET", "params": [{"description": "Category id from craigslist_categories or a hub name", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "bia"}, {"default": "sfbay", "description": "Area slug from craigslist_areas", "in": "query", "name": "area", "type": "string"}], "path": "/craigslist/category-filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "area", "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-hubs": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-hubs", "method": "GET", "params": [{"description": "Area slug from craigslist_areas", "in": "query", "name": "area", "required": true, "type": "string", "x-example": "sfbay"}], "path": "/craigslist/hubs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "area", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-likely-categories": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-likely-categories", "method": "GET", "params": [{"description": "Area slug from craigslist_areas", "in": "query", "name": "area", "required": true, "type": "string", "x-example": "sfbay"}, {"description": "Search text to classify", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "bicycle"}], "path": "/craigslist/likely-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "area", "required": true, "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-locations": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-locations", "method": "GET", "params": [{"description": "Latitude", "in": "query", "maximum": 90, "minimum": -90, "name": "lat", "required": true, "type": "number", "x-example": 40.7}, {"description": "Longitude", "in": "query", "maximum": 180, "minimum": -180, "name": "lon", "required": true, "type": "number", "x-example": -74}], "path": "/craigslist/locations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}], "security": ["ApiKeyAuth"]}, "craigslist-nearby-postal": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-nearby-postal", "method": "GET", "params": [{"description": "Latitude, -90 to 90", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Longitude, -180 to 180", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": -122.4194}], "path": "/craigslist/nearby-postal", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}], "security": ["ApiKeyAuth"]}, "craigslist-new-postings": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-new-postings", "method": "GET", "params": [{"description": "Area slug from craigslist_areas", "in": "query", "name": "area", "required": true, "type": "string", "x-example": "sfbay"}, {"description": "Feed section: bbb services, ccc community, eee event calendar, ggg gigs, hhh housing, jjj jobs, rrr resumes, sss for sale", "enum": ["bbb", "ccc", "eee", "ggg", "hhh", "jjj", "rrr", "sss"], "in": "query", "name": "section", "required": true, "type": "string", "x-example": "sss"}, {"description": "Feed day, YYYY-MM-DD (UTC), within the window craigslist_new_postings_index returns; required unless days_ago is set", "in": "query", "name": "date", "type": "string", "x-example": "2026-11-28"}, {"description": "Alternative to date: the UTC day this many days ago (0 is today and still filling); pass date or days_ago, not both", "in": "query", "maximum": 29, "minimum": 0, "name": "days_ago", "type": "integer"}, {"default": 100, "description": "Postings to return", "in": "query", "maximum": 1000, "minimum": 1, "name": "limit", "type": "integer"}, {"default": 0, "description": "Postings to skip; use next_offset to page", "in": "query", "maximum": 24999, "minimum": 0, "name": "offset", "type": "integer"}], "path": "/craigslist/new-postings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "area", "required": true, "type": "string"}, {"enum": ["bbb", "ccc", "eee", "ggg", "hhh", "jjj", "rrr", "sss"], "in": "query", "name": "section", "required": true, "type": "string"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "days_ago", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "craigslist-new-postings-index": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-new-postings-index", "method": "GET", "params": [{"default": 0, "description": "Daily index to read, 0 (today) to 29", "in": "query", "maximum": 29, "minimum": 0, "name": "days_ago", "type": "integer"}, {"description": "Area slug from craigslist_areas; keeps only that area's files", "in": "query", "name": "area", "type": "string", "x-example": "sfbay"}, {"description": "Feed section; keeps only that section's files", "enum": ["bbb", "ccc", "eee", "ggg", "hhh", "jjj", "rrr", "sss"], "in": "query", "name": "section", "type": "string"}], "path": "/craigslist/new-postings/index", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "days_ago", "type": "integer"}, {"in": "query", "name": "area", "type": "string"}, {"enum": ["bbb", "ccc", "eee", "ggg", "hhh", "jjj", "rrr", "sss"], "in": "query", "name": "section", "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-posting": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-posting", "method": "GET", "params": [{"description": "A craigslist.org posting URL from craigslist_search; use this or slug and uuid", "in": "query", "name": "url", "type": "string", "x-example": "https://www.craigslist.org/view/d/santa-rosa-vintage-stumpjumper/57NdefX5WqR5MLB4YfdWWU"}, {"description": "Posting slug from craigslist_search; give with uuid", "in": "query", "name": "slug", "type": "string"}, {"description": "Posting uuid from craigslist_search; give with slug", "in": "query", "name": "uuid", "type": "string"}], "path": "/craigslist/posting", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "uuid", "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-search": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-search", "method": "GET", "params": [{"description": "Area slug from craigslist_areas", "in": "query", "name": "area", "required": true, "type": "string", "x-example": "sfbay"}, {"description": "Category id from craigslist_categories or a hub name from craigslist_category_filters", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "bia"}, {"description": "Search text", "in": "query", "name": "q", "type": "string", "x-example": "road bike"}, {"description": "Sort order", "enum": ["date", "dateoldest", "rel", "priceasc", "pricedsc", "dist"], "in": "query", "name": "sort", "type": "string"}, {"description": "Minimum price", "in": "query", "minimum": 0, "name": "min_price", "type": "integer"}, {"description": "Maximum price", "in": "query", "minimum": 0, "name": "max_price", "type": "integer"}, {"description": "Only postings with images", "in": "query", "name": "has_pic", "type": "boolean"}, {"description": "Only postings from today", "in": "query", "name": "posted_today", "type": "boolean"}, {"description": "Search titles only", "in": "query", "name": "title_only", "type": "boolean"}, {"description": "Postal or ZIP code to search around", "in": "query", "name": "postal", "type": "string", "x-example": "10001"}, {"description": "Radius in miles around postal or lat and lon", "in": "query", "maximum": 10000, "minimum": 1, "name": "search_distance", "type": "integer"}, {"description": "Latitude to search around; requires lon", "in": "query", "name": "lat", "type": "number"}, {"description": "Longitude to search around; requires lat", "in": "query", "name": "lon", "type": "number"}], "path": "/craigslist/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "area", "required": true, "type": "string"}, {"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"enum": ["date", "dateoldest", "rel", "priceasc", "pricedsc", "dist"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "min_price", "type": "integer"}, {"in": "query", "name": "max_price", "type": "integer"}, {"in": "query", "name": "has_pic", "type": "boolean"}, {"in": "query", "name": "posted_today", "type": "boolean"}, {"in": "query", "name": "title_only", "type": "boolean"}, {"in": "query", "name": "postal", "type": "string"}, {"in": "query", "name": "search_distance", "type": "integer"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}], "security": ["ApiKeyAuth"]}, "craigslist-suggest": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-suggest", "method": "GET", "params": [{"description": "Suggestion type", "enum": ["search", "makemodel", "location"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "makemodel"}, {"description": "Partial text, 1 to 100 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "hon"}, {"description": "Area slug from craigslist_areas to bias search and makemodel", "in": "query", "name": "area", "type": "string", "x-example": "sfbay"}, {"description": "Category id from craigslist_categories to bias search and makemodel", "in": "query", "name": "category", "type": "string", "x-example": "cta"}, {"description": "Latitude to bias location suggestions; requires lon", "in": "query", "name": "lat", "type": "number"}, {"description": "Longitude to bias location suggestions; requires lat", "in": "query", "name": "lon", "type": "number"}], "path": "/craigslist/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["search", "makemodel", "location"], "in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "area", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-craigslist-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function areas(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("craigslist-areas", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("craigslist-categories", $params, $responseType);
    }
    public function category_counts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("craigslist-category-counts", $params, $responseType);
    }
    public function category_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("craigslist-category-filters", $params, $responseType);
    }
    public function hubs(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("craigslist-hubs", $params, $responseType);
    }
    public function likely_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("craigslist-likely-categories", $params, $responseType);
    }
    public function locations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("craigslist-locations", $params, $responseType);
    }
    public function nearby_postal(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("craigslist-nearby-postal", $params, $responseType);
    }
    public function new_postings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("craigslist-new-postings", $params, $responseType);
    }
    public function new_postings_index(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("craigslist-new-postings-index", $params, $responseType);
    }
    public function posting(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("craigslist-posting", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("craigslist-search", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("craigslist-suggest", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
