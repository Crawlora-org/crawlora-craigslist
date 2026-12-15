package net.crawlora.craigslist;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Craigslist endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 13;
    public static final List<String> OPERATION_IDS = List.of(
            "craigslist-areas",
            "craigslist-categories",
            "craigslist-category-counts",
            "craigslist-category-filters",
            "craigslist-hubs",
            "craigslist-likely-categories",
            "craigslist-locations",
            "craigslist-nearby-postal",
            "craigslist-new-postings",
            "craigslist-new-postings-index",
            "craigslist-posting",
            "craigslist-search",
            "craigslist-suggest"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("craigslist-areas", new Operation("craigslist-areas", "GET", "/craigslist/areas", Map.ofEntries(Map.entry("group", new Param("group", "query", false, "string", List.of("US", "Canada", "Europe", "Asia/Pacific/Middle East", "Oceania", "Latin America", "Africa"), "csv")), Map.entry("region", new Param("region", "query", false, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("craigslist-categories", new Operation("craigslist-categories", "GET", "/craigslist/categories", Map.ofEntries(Map.entry("area", new Param("area", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("craigslist-category-counts", new Operation("craigslist-category-counts", "GET", "/craigslist/category-counts", Map.ofEntries(Map.entry("area", new Param("area", "query", true, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("postal", new Param("postal", "query", false, "string", List.of(), "csv")), Map.entry("lat", new Param("lat", "query", false, "number", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", false, "number", List.of(), "csv")), Map.entry("search_distance", new Param("search_distance", "query", false, "integer", List.of(), "csv")), Map.entry("subarea", new Param("subarea", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("craigslist-category-filters", new Operation("craigslist-category-filters", "GET", "/craigslist/category-filters", Map.ofEntries(Map.entry("category", new Param("category", "query", true, "string", List.of(), "csv")), Map.entry("area", new Param("area", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("craigslist-hubs", new Operation("craigslist-hubs", "GET", "/craigslist/hubs", Map.ofEntries(Map.entry("area", new Param("area", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("craigslist-likely-categories", new Operation("craigslist-likely-categories", "GET", "/craigslist/likely-categories", Map.ofEntries(Map.entry("area", new Param("area", "query", true, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("craigslist-locations", new Operation("craigslist-locations", "GET", "/craigslist/locations", Map.ofEntries(Map.entry("lat", new Param("lat", "query", true, "number", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", true, "number", List.of(), "csv"))), List.of("application/json")));
        operations.put("craigslist-nearby-postal", new Operation("craigslist-nearby-postal", "GET", "/craigslist/nearby-postal", Map.ofEntries(Map.entry("lat", new Param("lat", "query", true, "number", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", true, "number", List.of(), "csv"))), List.of("application/json")));
        operations.put("craigslist-new-postings", new Operation("craigslist-new-postings", "GET", "/craigslist/new-postings", Map.ofEntries(Map.entry("area", new Param("area", "query", true, "string", List.of(), "csv")), Map.entry("section", new Param("section", "query", true, "string", List.of("bbb", "ccc", "eee", "ggg", "hhh", "jjj", "rrr", "sss"), "csv")), Map.entry("date", new Param("date", "query", false, "string", List.of(), "csv")), Map.entry("days_ago", new Param("days_ago", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("craigslist-new-postings-index", new Operation("craigslist-new-postings-index", "GET", "/craigslist/new-postings/index", Map.ofEntries(Map.entry("days_ago", new Param("days_ago", "query", false, "integer", List.of(), "csv")), Map.entry("area", new Param("area", "query", false, "string", List.of(), "csv")), Map.entry("section", new Param("section", "query", false, "string", List.of("bbb", "ccc", "eee", "ggg", "hhh", "jjj", "rrr", "sss"), "csv"))), List.of("application/json")));
        operations.put("craigslist-posting", new Operation("craigslist-posting", "GET", "/craigslist/posting", Map.ofEntries(Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("uuid", new Param("uuid", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("craigslist-search", new Operation("craigslist-search", "GET", "/craigslist/search", Map.ofEntries(Map.entry("area", new Param("area", "query", true, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", true, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("date", "dateoldest", "rel", "priceasc", "pricedsc", "dist"), "csv")), Map.entry("min_price", new Param("min_price", "query", false, "integer", List.of(), "csv")), Map.entry("max_price", new Param("max_price", "query", false, "integer", List.of(), "csv")), Map.entry("has_pic", new Param("has_pic", "query", false, "boolean", List.of(), "csv")), Map.entry("posted_today", new Param("posted_today", "query", false, "boolean", List.of(), "csv")), Map.entry("title_only", new Param("title_only", "query", false, "boolean", List.of(), "csv")), Map.entry("postal", new Param("postal", "query", false, "string", List.of(), "csv")), Map.entry("search_distance", new Param("search_distance", "query", false, "integer", List.of(), "csv")), Map.entry("lat", new Param("lat", "query", false, "number", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", false, "number", List.of(), "csv"))), List.of("application/json")));
        operations.put("craigslist-suggest", new Operation("craigslist-suggest", "GET", "/craigslist/suggest", Map.ofEntries(Map.entry("type", new Param("type", "query", true, "string", List.of("search", "makemodel", "location"), "csv")), Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("area", new Param("area", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv")), Map.entry("lat", new Param("lat", "query", false, "number", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", false, "number", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Craigslist operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object areas(Map<String, ?> params) { return request("craigslist-areas", params); }
    public Object categories(Map<String, ?> params) { return request("craigslist-categories", params); }
    public Object categoryCounts(Map<String, ?> params) { return request("craigslist-category-counts", params); }
    public Object categoryFilters(Map<String, ?> params) { return request("craigslist-category-filters", params); }
    public Object hubs(Map<String, ?> params) { return request("craigslist-hubs", params); }
    public Object likelyCategories(Map<String, ?> params) { return request("craigslist-likely-categories", params); }
    public Object locations(Map<String, ?> params) { return request("craigslist-locations", params); }
    public Object nearbyPostal(Map<String, ?> params) { return request("craigslist-nearby-postal", params); }
    public Object newPostings(Map<String, ?> params) { return request("craigslist-new-postings", params); }
    public Object newPostingsIndex(Map<String, ?> params) { return request("craigslist-new-postings-index", params); }
    public Object posting(Map<String, ?> params) { return request("craigslist-posting", params); }
    public Object search(Map<String, ?> params) { return request("craigslist-search", params); }
    public Object suggest(Map<String, ?> params) { return request("craigslist-suggest", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
