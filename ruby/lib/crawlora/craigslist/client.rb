require "json"
require "net/http"
require "uri"

module Crawlora
  module Craigslist
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"craigslist-areas": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-areas", "method": "GET", "params": [{"description": "Geographic group", "enum": ["US", "Canada", "Europe", "Asia/Pacific/Middle East", "Oceania", "Latin America", "Africa"], "in": "query", "name": "group", "type": "string"}, {"description": "State, province or country heading, case-insensitive", "in": "query", "name": "region", "type": "string", "x-example": "California"}, {"description": "Text that must appear in the area name or slug", "in": "query", "name": "q", "type": "string", "x-example": "york"}], "path": "/craigslist/areas", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["US", "Canada", "Europe", "Asia/Pacific/Middle East", "Oceania", "Latin America", "Africa"], "in": "query", "name": "group", "type": "string"}, {"in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "q", "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-categories": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-categories", "method": "GET", "params": [{"default": "sfbay", "description": "Area slug from craigslist_areas", "in": "query", "name": "area", "type": "string"}], "path": "/craigslist/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "area", "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-category-counts": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-category-counts", "method": "GET", "params": [{"description": "Area slug from craigslist_areas", "in": "query", "name": "area", "required": true, "type": "string", "x-example": "sfbay"}, {"description": "Search text to count matches for", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "bicycle"}, {"description": "Postal or ZIP code to count around", "in": "query", "name": "postal", "type": "string", "x-example": "10001"}, {"description": "Latitude to count around; requires lon", "in": "query", "name": "lat", "type": "number"}, {"description": "Longitude to count around; requires lat", "in": "query", "name": "lon", "type": "number"}, {"description": "Radius in miles around postal or lat and lon", "in": "query", "maximum": 10000, "minimum": 1, "name": "search_distance", "type": "integer"}, {"description": "Subarea abbreviation from the subarea filter of craigslist_category_filters", "in": "query", "name": "subarea", "type": "string", "x-example": "nby"}], "path": "/craigslist/category-counts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "area", "required": true, "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "postal", "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}, {"in": "query", "name": "search_distance", "type": "integer"}, {"in": "query", "name": "subarea", "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-category-filters": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-category-filters", "method": "GET", "params": [{"description": "Category id from craigslist_categories or a hub name", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "bia"}, {"default": "sfbay", "description": "Area slug from craigslist_areas", "in": "query", "name": "area", "type": "string"}], "path": "/craigslist/category-filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "area", "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-hubs": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-hubs", "method": "GET", "params": [{"description": "Area slug from craigslist_areas", "in": "query", "name": "area", "required": true, "type": "string", "x-example": "sfbay"}], "path": "/craigslist/hubs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "area", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-likely-categories": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-likely-categories", "method": "GET", "params": [{"description": "Area slug from craigslist_areas", "in": "query", "name": "area", "required": true, "type": "string", "x-example": "sfbay"}, {"description": "Search text to classify", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "bicycle"}], "path": "/craigslist/likely-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "area", "required": true, "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-locations": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-locations", "method": "GET", "params": [{"description": "Latitude", "in": "query", "maximum": 90, "minimum": -90, "name": "lat", "required": true, "type": "number", "x-example": 40.7}, {"description": "Longitude", "in": "query", "maximum": 180, "minimum": -180, "name": "lon", "required": true, "type": "number", "x-example": -74}], "path": "/craigslist/locations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}], "security": ["ApiKeyAuth"]}, "craigslist-nearby-postal": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-nearby-postal", "method": "GET", "params": [{"description": "Latitude, -90 to 90", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Longitude, -180 to 180", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": -122.4194}], "path": "/craigslist/nearby-postal", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}], "security": ["ApiKeyAuth"]}, "craigslist-new-postings": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-new-postings", "method": "GET", "params": [{"description": "Area slug from craigslist_areas", "in": "query", "name": "area", "required": true, "type": "string", "x-example": "sfbay"}, {"description": "Feed section: bbb services, ccc community, eee event calendar, ggg gigs, hhh housing, jjj jobs, rrr resumes, sss for sale", "enum": ["bbb", "ccc", "eee", "ggg", "hhh", "jjj", "rrr", "sss"], "in": "query", "name": "section", "required": true, "type": "string", "x-example": "sss"}, {"description": "Feed day, YYYY-MM-DD (UTC), within the window craigslist_new_postings_index returns; required unless days_ago is set", "in": "query", "name": "date", "type": "string", "x-example": "2026-11-28"}, {"description": "Alternative to date: the UTC day this many days ago (0 is today and still filling); pass date or days_ago, not both", "in": "query", "maximum": 29, "minimum": 0, "name": "days_ago", "type": "integer"}, {"default": 100, "description": "Postings to return", "in": "query", "maximum": 1000, "minimum": 1, "name": "limit", "type": "integer"}, {"default": 0, "description": "Postings to skip; use next_offset to page", "in": "query", "maximum": 24999, "minimum": 0, "name": "offset", "type": "integer"}], "path": "/craigslist/new-postings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "area", "required": true, "type": "string"}, {"enum": ["bbb", "ccc", "eee", "ggg", "hhh", "jjj", "rrr", "sss"], "in": "query", "name": "section", "required": true, "type": "string"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "days_ago", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "craigslist-new-postings-index": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-new-postings-index", "method": "GET", "params": [{"default": 0, "description": "Daily index to read, 0 (today) to 29", "in": "query", "maximum": 29, "minimum": 0, "name": "days_ago", "type": "integer"}, {"description": "Area slug from craigslist_areas; keeps only that area's files", "in": "query", "name": "area", "type": "string", "x-example": "sfbay"}, {"description": "Feed section; keeps only that section's files", "enum": ["bbb", "ccc", "eee", "ggg", "hhh", "jjj", "rrr", "sss"], "in": "query", "name": "section", "type": "string"}], "path": "/craigslist/new-postings/index", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "days_ago", "type": "integer"}, {"in": "query", "name": "area", "type": "string"}, {"enum": ["bbb", "ccc", "eee", "ggg", "hhh", "jjj", "rrr", "sss"], "in": "query", "name": "section", "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-posting": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-posting", "method": "GET", "params": [{"description": "A craigslist.org posting URL from craigslist_search; use this or slug and uuid", "in": "query", "name": "url", "type": "string", "x-example": "https://www.craigslist.org/view/d/santa-rosa-vintage-stumpjumper/57NdefX5WqR5MLB4YfdWWU"}, {"description": "Posting slug from craigslist_search; give with uuid", "in": "query", "name": "slug", "type": "string"}, {"description": "Posting uuid from craigslist_search; give with slug", "in": "query", "name": "uuid", "type": "string"}], "path": "/craigslist/posting", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "uuid", "type": "string"}], "security": ["ApiKeyAuth"]}, "craigslist-search": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-search", "method": "GET", "params": [{"description": "Area slug from craigslist_areas", "in": "query", "name": "area", "required": true, "type": "string", "x-example": "sfbay"}, {"description": "Category id from craigslist_categories or a hub name from craigslist_category_filters", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "bia"}, {"description": "Search text", "in": "query", "name": "q", "type": "string", "x-example": "road bike"}, {"description": "Sort order", "enum": ["date", "dateoldest", "rel", "priceasc", "pricedsc", "dist"], "in": "query", "name": "sort", "type": "string"}, {"description": "Minimum price", "in": "query", "minimum": 0, "name": "min_price", "type": "integer"}, {"description": "Maximum price", "in": "query", "minimum": 0, "name": "max_price", "type": "integer"}, {"description": "Only postings with images", "in": "query", "name": "has_pic", "type": "boolean"}, {"description": "Only postings from today", "in": "query", "name": "posted_today", "type": "boolean"}, {"description": "Search titles only", "in": "query", "name": "title_only", "type": "boolean"}, {"description": "Postal or ZIP code to search around", "in": "query", "name": "postal", "type": "string", "x-example": "10001"}, {"description": "Radius in miles around postal or lat and lon", "in": "query", "maximum": 10000, "minimum": 1, "name": "search_distance", "type": "integer"}, {"description": "Latitude to search around; requires lon", "in": "query", "name": "lat", "type": "number"}, {"description": "Longitude to search around; requires lat", "in": "query", "name": "lon", "type": "number"}], "path": "/craigslist/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "area", "required": true, "type": "string"}, {"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"enum": ["date", "dateoldest", "rel", "priceasc", "pricedsc", "dist"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "min_price", "type": "integer"}, {"in": "query", "name": "max_price", "type": "integer"}, {"in": "query", "name": "has_pic", "type": "boolean"}, {"in": "query", "name": "posted_today", "type": "boolean"}, {"in": "query", "name": "title_only", "type": "boolean"}, {"in": "query", "name": "postal", "type": "string"}, {"in": "query", "name": "search_distance", "type": "integer"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}], "security": ["ApiKeyAuth"]}, "craigslist-suggest": {"bodyParam": null, "bodyRequired": false, "id": "craigslist-suggest", "method": "GET", "params": [{"description": "Suggestion type", "enum": ["search", "makemodel", "location"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "makemodel"}, {"description": "Partial text, 1 to 100 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "hon"}, {"description": "Area slug from craigslist_areas to bias search and makemodel", "in": "query", "name": "area", "type": "string", "x-example": "sfbay"}, {"description": "Category id from craigslist_categories to bias search and makemodel", "in": "query", "name": "category", "type": "string", "x-example": "cta"}, {"description": "Latitude to bias location suggestions; requires lon", "in": "query", "name": "lat", "type": "number"}, {"description": "Longitude to bias location suggestions; requires lat", "in": "query", "name": "lon", "type": "number"}], "path": "/craigslist/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["search", "makemodel", "location"], "in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "area", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["craigslist-areas", "craigslist-categories", "craigslist-category-counts", "craigslist-category-filters", "craigslist-hubs", "craigslist-likely-categories", "craigslist-locations", "craigslist-nearby-postal", "craigslist-new-postings", "craigslist-new-postings-index", "craigslist-posting", "craigslist-search", "craigslist-suggest"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-craigslist-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('areas') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('craigslist-areas', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('craigslist-categories', params, response_type: response_type)
      end
      define_method('category_counts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('craigslist-category-counts', params, response_type: response_type)
      end
      define_method('category_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('craigslist-category-filters', params, response_type: response_type)
      end
      define_method('hubs') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('craigslist-hubs', params, response_type: response_type)
      end
      define_method('likely_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('craigslist-likely-categories', params, response_type: response_type)
      end
      define_method('locations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('craigslist-locations', params, response_type: response_type)
      end
      define_method('nearby_postal') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('craigslist-nearby-postal', params, response_type: response_type)
      end
      define_method('new_postings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('craigslist-new-postings', params, response_type: response_type)
      end
      define_method('new_postings_index') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('craigslist-new-postings-index', params, response_type: response_type)
      end
      define_method('posting') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('craigslist-posting', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('craigslist-search', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('craigslist-suggest', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
