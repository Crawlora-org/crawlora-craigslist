from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelCraigslistSuggestResponseDoc = TypedDict('ModelCraigslistSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCraigslistSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCraigslistSuggestResponse = TypedDict('ModelCraigslistSuggestResponse', {
    'locations': NotRequired[list[ModelCraigslistLocation]],
    'query': NotRequired[str],
    'suggestions': NotRequired[list[str]],
    'type': NotRequired[str],
}, total=False)

ModelCraigslistLocation = TypedDict('ModelCraigslistLocation', {
    'area_id': NotRequired[int],
    'area_slug': NotRequired[str],
    'city': NotRequired[str],
    'country': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'postal': NotRequired[str],
    'radius': NotRequired[float],
    'region': NotRequired[str],
    'subarea_id': NotRequired[int],
}, total=False)

ModelCraigslistSearchResponseDoc = TypedDict('ModelCraigslistSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCraigslistSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCraigslistSearchResponse = TypedDict('ModelCraigslistSearchResponse', {
    'applied_params': NotRequired[dict[str, str]],
    'area': NotRequired[ModelCraigslistAppliedArea],
    'canonical_url': NotRequired[str],
    'category': NotRequired[str],
    'ignored_params': NotRequired[list[str]],
    'listings': NotRequired[list[ModelCraigslistListing]],
    'returned': NotRequired[int],
    'sort': NotRequired[str],
    'title': NotRequired[str],
    'total_result_count': NotRequired[int],
}, total=False)

ModelCraigslistListing = TypedDict('ModelCraigslistListing', {
    'category_number': NotRequired[int],
    'compensation': NotRequired[str],
    'employer': NotRequired[str],
    'extra_values': NotRequired[list[Any]],
    'id': NotRequired[str],
    'image_color_code': NotRequired[str],
    'images': NotRequired[list[str]],
    'lat': NotRequired[float],
    'location': NotRequired[str],
    'lon': NotRequired[float],
    'neighborhood': NotRequired[str],
    'odometer': NotRequired[int],
    'posted_at': NotRequired[str],
    'price': NotRequired[float],
    'price_text': NotRequired[str],
    'raw_attributes': NotRequired[dict[str, list[Any]]],
    'subarea': NotRequired[str],
    'subtitle': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'uuid': NotRequired[str],
}, total=False)

ModelCraigslistAppliedArea = TypedDict('ModelCraigslistAppliedArea', {
    'city': NotRequired[str],
    'id': NotRequired[int],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'radius': NotRequired[float],
    'slug': NotRequired[str],
}, total=False)

ModelCraigslistPostingResponseDoc = TypedDict('ModelCraigslistPostingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCraigslistPostingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCraigslistPostingResponse = TypedDict('ModelCraigslistPostingResponse', {
    'address': NotRequired[str],
    'attributes': NotRequired[list[ModelCraigslistAttribute]],
    'breadcrumbs': NotRequired[list[ModelCraigslistCrumb]],
    'currency': NotRequired[str],
    'description': NotRequired[str],
    'id': NotRequired[str],
    'images': NotRequired[list[str]],
    'lat': NotRequired[float],
    'location': NotRequired[str],
    'lon': NotRequired[float],
    'posted_at': NotRequired[str],
    'price': NotRequired[float],
    'price_text': NotRequired[str],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
    'uuid': NotRequired[str],
}, total=False)

ModelCraigslistCrumb = TypedDict('ModelCraigslistCrumb', {
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCraigslistAttribute = TypedDict('ModelCraigslistAttribute', {
    'filter_value': NotRequired[str],
    'label': NotRequired[str],
    'name': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelCraigslistNewPostingsIndexResponseDoc = TypedDict('ModelCraigslistNewPostingsIndexResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCraigslistNewPostingsIndexResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCraigslistNewPostingsIndexResponse = TypedDict('ModelCraigslistNewPostingsIndexResponse', {
    'date': NotRequired[str],
    'days_ago': NotRequired[int],
    'files': NotRequired[list[ModelCraigslistNewPostingsFile]],
    'sections': NotRequired[list[str]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'window_end': NotRequired[str],
    'window_start': NotRequired[str],
}, total=False)

ModelCraigslistNewPostingsFile = TypedDict('ModelCraigslistNewPostingsFile', {
    'area': NotRequired[str],
    'area_abbreviation': NotRequired[str],
    'date': NotRequired[str],
    'last_modified': NotRequired[str],
    'section': NotRequired[str],
    'section_name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCraigslistNewPostingsResponseDoc = TypedDict('ModelCraigslistNewPostingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCraigslistNewPostingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCraigslistNewPostingsResponse = TypedDict('ModelCraigslistNewPostingsResponse', {
    'area': NotRequired[str],
    'area_abbreviation': NotRequired[str],
    'area_id': NotRequired[int],
    'date': NotRequired[str],
    'has_more': NotRequired[bool],
    'limit': NotRequired[int],
    'next_offset': NotRequired[int],
    'offset': NotRequired[int],
    'postings': NotRequired[list[ModelCraigslistNewPosting]],
    'section': NotRequired[str],
    'section_name': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'upstream_cap_reached': NotRequired[bool],
}, total=False)

ModelCraigslistNewPosting = TypedDict('ModelCraigslistNewPosting', {
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCraigslistNearbyPostalResponseDoc = TypedDict('ModelCraigslistNearbyPostalResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCraigslistNearbyPostalResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCraigslistNearbyPostalResponse = TypedDict('ModelCraigslistNearbyPostalResponse', {
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'postals': NotRequired[list[ModelCraigslistNearbyPostal]],
    'total': NotRequired[int],
}, total=False)

ModelCraigslistNearbyPostal = TypedDict('ModelCraigslistNearbyPostal', {
    'area': NotRequired[str],
    'area_id': NotRequired[int],
    'city': NotRequired[str],
    'country': NotRequired[str],
    'distance_miles': NotRequired[float],
    'hostname': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'postal': NotRequired[str],
    'radius_miles': NotRequired[float],
    'region': NotRequired[str],
    'subarea_id': NotRequired[int],
}, total=False)

ModelCraigslistLocationsResponseDoc = TypedDict('ModelCraigslistLocationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCraigslistLocationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCraigslistLocationsResponse = TypedDict('ModelCraigslistLocationsResponse', {
    'locations': NotRequired[list[ModelCraigslistLocation]],
}, total=False)

ModelCraigslistLikelyCategoriesResponseDoc = TypedDict('ModelCraigslistLikelyCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCraigslistLikelyCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCraigslistLikelyCategoriesResponse = TypedDict('ModelCraigslistLikelyCategoriesResponse', {
    'area': NotRequired[str],
    'categories': NotRequired[list[str]],
    'query': NotRequired[str],
}, total=False)

ModelCraigslistHubsResponseDoc = TypedDict('ModelCraigslistHubsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCraigslistHubsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCraigslistHubsResponse = TypedDict('ModelCraigslistHubsResponse', {
    'area': NotRequired[str],
    'area_abbreviation': NotRequired[str],
    'area_id': NotRequired[int],
    'categories': NotRequired[list[str]],
    'hubs': NotRequired[list[str]],
    'other_urls': NotRequired[list[str]],
    'source_url': NotRequired[str],
}, total=False)

ModelCraigslistCategoryFiltersResponseDoc = TypedDict('ModelCraigslistCategoryFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCraigslistCategoryFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCraigslistCategoryFiltersResponse = TypedDict('ModelCraigslistCategoryFiltersResponse', {
    'area': NotRequired[str],
    'category': NotRequired[str],
    'filters': NotRequired[list[ModelCraigslistFilter]],
    'hubs': NotRequired[list[ModelCraigslistHub]],
    'sorts': NotRequired[list[ModelCraigslistChoice]],
    'title': NotRequired[str],
    'total_result_count': NotRequired[int],
}, total=False)

ModelCraigslistChoice = TypedDict('ModelCraigslistChoice', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelCraigslistHub = TypedDict('ModelCraigslistHub', {
    'label': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelCraigslistFilter = TypedDict('ModelCraigslistFilter', {
    'autocomplete': NotRequired[str],
    'children': NotRequired[list[ModelCraigslistFilter]],
    'label': NotRequired[str],
    'max_name': NotRequired[str],
    'min_name': NotRequired[str],
    'name': NotRequired[str],
    'options': NotRequired[list[ModelCraigslistFilterOption]],
    'type': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelCraigslistFilterOption = TypedDict('ModelCraigslistFilterOption', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelCraigslistCategoryCountsResponseDoc = TypedDict('ModelCraigslistCategoryCountsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCraigslistCategoryCountsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCraigslistCategoryCountsResponse = TypedDict('ModelCraigslistCategoryCountsResponse', {
    'area': NotRequired[str],
    'area_id': NotRequired[int],
    'query': NotRequired[str],
    'sections': NotRequired[list[ModelCraigslistCountSection]],
    'total': NotRequired[int],
}, total=False)

ModelCraigslistCountSection = TypedDict('ModelCraigslistCountSection', {
    'categories': NotRequired[list[ModelCraigslistCountCategory]],
    'count': NotRequired[int],
    'id': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelCraigslistCountCategory = TypedDict('ModelCraigslistCountCategory', {
    'count': NotRequired[int],
    'id': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelCraigslistCategoriesResponseDoc = TypedDict('ModelCraigslistCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCraigslistCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCraigslistCategoriesResponse = TypedDict('ModelCraigslistCategoriesResponse', {
    'area': NotRequired[str],
    'excluded': NotRequired[list[ModelCraigslistExcludedSurface]],
    'sections': NotRequired[list[ModelCraigslistSection]],
    'total_categories': NotRequired[int],
}, total=False)

ModelCraigslistSection = TypedDict('ModelCraigslistSection', {
    'categories': NotRequired[list[ModelCraigslistCategory]],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelCraigslistCategory = TypedDict('ModelCraigslistCategory', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelCraigslistExcludedSurface = TypedDict('ModelCraigslistExcludedSurface', {
    'name': NotRequired[str],
    'reason': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCraigslistAreasResponseDoc = TypedDict('ModelCraigslistAreasResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCraigslistAreasResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCraigslistAreasResponse = TypedDict('ModelCraigslistAreasResponse', {
    'areas': NotRequired[list[ModelCraigslistArea]],
    'groups': NotRequired[list[str]],
    'total': NotRequired[int],
}, total=False)

ModelCraigslistArea = TypedDict('ModelCraigslistArea', {
    'group': NotRequired[str],
    'name': NotRequired[str],
    'region': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

CraigslistAreasResponse = ModelCraigslistAreasResponseDoc
CraigslistAreasParams = TypedDict('CraigslistAreasParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group': NotRequired[Literal['US', 'Canada', 'Europe', 'Asia/Pacific/Middle East', 'Oceania', 'Latin America', 'Africa']],
    'region': NotRequired[str],
    'q': NotRequired[str],
}, total=False)

CraigslistCategoriesResponse = ModelCraigslistCategoriesResponseDoc
CraigslistCategoriesParams = TypedDict('CraigslistCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'area': NotRequired[str],
}, total=False)

CraigslistCategoryCountsResponse = ModelCraigslistCategoryCountsResponseDoc
CraigslistCategoryCountsParams = TypedDict('CraigslistCategoryCountsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'area': Required[str],
    'q': Required[str],
    'postal': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'search_distance': NotRequired[int],
    'subarea': NotRequired[str],
}, total=False)

CraigslistCategoryFiltersResponse = ModelCraigslistCategoryFiltersResponseDoc
CraigslistCategoryFiltersParams = TypedDict('CraigslistCategoryFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[str],
    'area': NotRequired[str],
}, total=False)

CraigslistHubsResponse = ModelCraigslistHubsResponseDoc
CraigslistHubsParams = TypedDict('CraigslistHubsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'area': Required[str],
}, total=False)

CraigslistLikelyCategoriesResponse = ModelCraigslistLikelyCategoriesResponseDoc
CraigslistLikelyCategoriesParams = TypedDict('CraigslistLikelyCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'area': Required[str],
    'q': Required[str],
}, total=False)

CraigslistLocationsResponse = ModelCraigslistLocationsResponseDoc
CraigslistLocationsParams = TypedDict('CraigslistLocationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lat': Required[float],
    'lon': Required[float],
}, total=False)

CraigslistNearbyPostalResponse = ModelCraigslistNearbyPostalResponseDoc
CraigslistNearbyPostalParams = TypedDict('CraigslistNearbyPostalParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lat': Required[float],
    'lon': Required[float],
}, total=False)

CraigslistNewPostingsResponse = ModelCraigslistNewPostingsResponseDoc
CraigslistNewPostingsParams = TypedDict('CraigslistNewPostingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'area': Required[str],
    'section': Required[Literal['bbb', 'ccc', 'eee', 'ggg', 'hhh', 'jjj', 'rrr', 'sss']],
    'date': NotRequired[str],
    'days_ago': NotRequired[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

CraigslistNewPostingsIndexResponse = ModelCraigslistNewPostingsIndexResponseDoc
CraigslistNewPostingsIndexParams = TypedDict('CraigslistNewPostingsIndexParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'days_ago': NotRequired[int],
    'area': NotRequired[str],
    'section': NotRequired[Literal['bbb', 'ccc', 'eee', 'ggg', 'hhh', 'jjj', 'rrr', 'sss']],
}, total=False)

CraigslistPostingResponse = ModelCraigslistPostingResponseDoc
CraigslistPostingParams = TypedDict('CraigslistPostingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': NotRequired[str],
    'slug': NotRequired[str],
    'uuid': NotRequired[str],
}, total=False)

CraigslistSearchResponse = ModelCraigslistSearchResponseDoc
CraigslistSearchParams = TypedDict('CraigslistSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'area': Required[str],
    'category': Required[str],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['date', 'dateoldest', 'rel', 'priceasc', 'pricedsc', 'dist']],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'has_pic': NotRequired[bool],
    'posted_today': NotRequired[bool],
    'title_only': NotRequired[bool],
    'postal': NotRequired[str],
    'search_distance': NotRequired[int],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

CraigslistSuggestResponse = ModelCraigslistSuggestResponseDoc
CraigslistSuggestParams = TypedDict('CraigslistSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['search', 'makemodel', 'location']],
    'q': Required[str],
    'area': NotRequired[str],
    'category': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

class CraigslistGroup:
    @overload
    def areas(self, **params: Unpack[CraigslistAreasStreamParams]) -> BinaryIO: ...
    @overload
    def areas(self, **params: Unpack[CraigslistAreasTextResponseParams]) -> str: ...
    @overload
    def areas(self, **params: Unpack[CraigslistAreasDefaultParams]) -> CraigslistAreasResponse: ...
    @overload
    def categories(self, **params: Unpack[CraigslistCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[CraigslistCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[CraigslistCategoriesDefaultParams]) -> CraigslistCategoriesResponse: ...
    @overload
    def category_counts(self, **params: Unpack[CraigslistCategoryCountsStreamParams]) -> BinaryIO: ...
    @overload
    def category_counts(self, **params: Unpack[CraigslistCategoryCountsTextResponseParams]) -> str: ...
    @overload
    def category_counts(self, **params: Unpack[CraigslistCategoryCountsDefaultParams]) -> CraigslistCategoryCountsResponse: ...
    @overload
    def category_filters(self, **params: Unpack[CraigslistCategoryFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def category_filters(self, **params: Unpack[CraigslistCategoryFiltersTextResponseParams]) -> str: ...
    @overload
    def category_filters(self, **params: Unpack[CraigslistCategoryFiltersDefaultParams]) -> CraigslistCategoryFiltersResponse: ...
    @overload
    def hubs(self, **params: Unpack[CraigslistHubsStreamParams]) -> BinaryIO: ...
    @overload
    def hubs(self, **params: Unpack[CraigslistHubsTextResponseParams]) -> str: ...
    @overload
    def hubs(self, **params: Unpack[CraigslistHubsDefaultParams]) -> CraigslistHubsResponse: ...
    @overload
    def likely_categories(self, **params: Unpack[CraigslistLikelyCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def likely_categories(self, **params: Unpack[CraigslistLikelyCategoriesTextResponseParams]) -> str: ...
    @overload
    def likely_categories(self, **params: Unpack[CraigslistLikelyCategoriesDefaultParams]) -> CraigslistLikelyCategoriesResponse: ...
    @overload
    def locations(self, **params: Unpack[CraigslistLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def locations(self, **params: Unpack[CraigslistLocationsTextResponseParams]) -> str: ...
    @overload
    def locations(self, **params: Unpack[CraigslistLocationsDefaultParams]) -> CraigslistLocationsResponse: ...
    @overload
    def nearby_postal(self, **params: Unpack[CraigslistNearbyPostalStreamParams]) -> BinaryIO: ...
    @overload
    def nearby_postal(self, **params: Unpack[CraigslistNearbyPostalTextResponseParams]) -> str: ...
    @overload
    def nearby_postal(self, **params: Unpack[CraigslistNearbyPostalDefaultParams]) -> CraigslistNearbyPostalResponse: ...
    @overload
    def new_postings(self, **params: Unpack[CraigslistNewPostingsStreamParams]) -> BinaryIO: ...
    @overload
    def new_postings(self, **params: Unpack[CraigslistNewPostingsTextResponseParams]) -> str: ...
    @overload
    def new_postings(self, **params: Unpack[CraigslistNewPostingsDefaultParams]) -> CraigslistNewPostingsResponse: ...
    @overload
    def new_postings_index(self, **params: Unpack[CraigslistNewPostingsIndexStreamParams]) -> BinaryIO: ...
    @overload
    def new_postings_index(self, **params: Unpack[CraigslistNewPostingsIndexTextResponseParams]) -> str: ...
    @overload
    def new_postings_index(self, **params: Unpack[CraigslistNewPostingsIndexDefaultParams]) -> CraigslistNewPostingsIndexResponse: ...
    @overload
    def posting(self, **params: Unpack[CraigslistPostingStreamParams]) -> BinaryIO: ...
    @overload
    def posting(self, **params: Unpack[CraigslistPostingTextResponseParams]) -> str: ...
    @overload
    def posting(self, **params: Unpack[CraigslistPostingDefaultParams]) -> CraigslistPostingResponse: ...
    @overload
    def search(self, **params: Unpack[CraigslistSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[CraigslistSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[CraigslistSearchDefaultParams]) -> CraigslistSearchResponse: ...
    @overload
    def suggest(self, **params: Unpack[CraigslistSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[CraigslistSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[CraigslistSuggestDefaultParams]) -> CraigslistSuggestResponse: ...

OperationId = Literal[
    'craigslist-areas',
    'craigslist-categories',
    'craigslist-category-counts',
    'craigslist-category-filters',
    'craigslist-hubs',
    'craigslist-likely-categories',
    'craigslist-locations',
    'craigslist-nearby-postal',
    'craigslist-new-postings',
    'craigslist-new-postings-index',
    'craigslist-posting',
    'craigslist-search',
    'craigslist-suggest',
]

class CrawloraClient:
    craigslist: CraigslistGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['craigslist-areas'],
        params: CraigslistAreasParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistAreasResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['craigslist-categories'],
        params: CraigslistCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['craigslist-category-counts'],
        params: CraigslistCategoryCountsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistCategoryCountsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['craigslist-category-filters'],
        params: CraigslistCategoryFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistCategoryFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['craigslist-hubs'],
        params: CraigslistHubsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistHubsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['craigslist-likely-categories'],
        params: CraigslistLikelyCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistLikelyCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['craigslist-locations'],
        params: CraigslistLocationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistLocationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['craigslist-nearby-postal'],
        params: CraigslistNearbyPostalParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistNearbyPostalResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['craigslist-new-postings'],
        params: CraigslistNewPostingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistNewPostingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['craigslist-new-postings-index'],
        params: CraigslistNewPostingsIndexParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistNewPostingsIndexResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['craigslist-posting'],
        params: CraigslistPostingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistPostingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['craigslist-search'],
        params: CraigslistSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['craigslist-suggest'],
        params: CraigslistSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['craigslist-areas'],
        params: CraigslistAreasParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistAreasResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['craigslist-categories'],
        params: CraigslistCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['craigslist-category-counts'],
        params: CraigslistCategoryCountsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistCategoryCountsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['craigslist-category-filters'],
        params: CraigslistCategoryFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistCategoryFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['craigslist-hubs'],
        params: CraigslistHubsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistHubsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['craigslist-likely-categories'],
        params: CraigslistLikelyCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistLikelyCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['craigslist-locations'],
        params: CraigslistLocationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistLocationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['craigslist-nearby-postal'],
        params: CraigslistNearbyPostalParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistNearbyPostalResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['craigslist-new-postings'],
        params: CraigslistNewPostingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistNewPostingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['craigslist-new-postings-index'],
        params: CraigslistNewPostingsIndexParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistNewPostingsIndexResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['craigslist-posting'],
        params: CraigslistPostingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistPostingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['craigslist-search'],
        params: CraigslistSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['craigslist-suggest'],
        params: CraigslistSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CraigslistSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class CraigslistClient(CrawloraClient):
    def __enter__(self) -> CraigslistClient: ...
    @overload
    def areas(self, **params: Unpack[CraigslistAreasStreamParams]) -> BinaryIO: ...
    @overload
    def areas(self, **params: Unpack[CraigslistAreasTextResponseParams]) -> str: ...
    @overload
    def areas(self, **params: Unpack[CraigslistAreasDefaultParams]) -> CraigslistAreasResponse: ...
    @overload
    def categories(self, **params: Unpack[CraigslistCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[CraigslistCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[CraigslistCategoriesDefaultParams]) -> CraigslistCategoriesResponse: ...
    @overload
    def category_counts(self, **params: Unpack[CraigslistCategoryCountsStreamParams]) -> BinaryIO: ...
    @overload
    def category_counts(self, **params: Unpack[CraigslistCategoryCountsTextResponseParams]) -> str: ...
    @overload
    def category_counts(self, **params: Unpack[CraigslistCategoryCountsDefaultParams]) -> CraigslistCategoryCountsResponse: ...
    @overload
    def category_filters(self, **params: Unpack[CraigslistCategoryFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def category_filters(self, **params: Unpack[CraigslistCategoryFiltersTextResponseParams]) -> str: ...
    @overload
    def category_filters(self, **params: Unpack[CraigslistCategoryFiltersDefaultParams]) -> CraigslistCategoryFiltersResponse: ...
    @overload
    def hubs(self, **params: Unpack[CraigslistHubsStreamParams]) -> BinaryIO: ...
    @overload
    def hubs(self, **params: Unpack[CraigslistHubsTextResponseParams]) -> str: ...
    @overload
    def hubs(self, **params: Unpack[CraigslistHubsDefaultParams]) -> CraigslistHubsResponse: ...
    @overload
    def likely_categories(self, **params: Unpack[CraigslistLikelyCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def likely_categories(self, **params: Unpack[CraigslistLikelyCategoriesTextResponseParams]) -> str: ...
    @overload
    def likely_categories(self, **params: Unpack[CraigslistLikelyCategoriesDefaultParams]) -> CraigslistLikelyCategoriesResponse: ...
    @overload
    def locations(self, **params: Unpack[CraigslistLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def locations(self, **params: Unpack[CraigslistLocationsTextResponseParams]) -> str: ...
    @overload
    def locations(self, **params: Unpack[CraigslistLocationsDefaultParams]) -> CraigslistLocationsResponse: ...
    @overload
    def nearby_postal(self, **params: Unpack[CraigslistNearbyPostalStreamParams]) -> BinaryIO: ...
    @overload
    def nearby_postal(self, **params: Unpack[CraigslistNearbyPostalTextResponseParams]) -> str: ...
    @overload
    def nearby_postal(self, **params: Unpack[CraigslistNearbyPostalDefaultParams]) -> CraigslistNearbyPostalResponse: ...
    @overload
    def new_postings(self, **params: Unpack[CraigslistNewPostingsStreamParams]) -> BinaryIO: ...
    @overload
    def new_postings(self, **params: Unpack[CraigslistNewPostingsTextResponseParams]) -> str: ...
    @overload
    def new_postings(self, **params: Unpack[CraigslistNewPostingsDefaultParams]) -> CraigslistNewPostingsResponse: ...
    @overload
    def new_postings_index(self, **params: Unpack[CraigslistNewPostingsIndexStreamParams]) -> BinaryIO: ...
    @overload
    def new_postings_index(self, **params: Unpack[CraigslistNewPostingsIndexTextResponseParams]) -> str: ...
    @overload
    def new_postings_index(self, **params: Unpack[CraigslistNewPostingsIndexDefaultParams]) -> CraigslistNewPostingsIndexResponse: ...
    @overload
    def posting(self, **params: Unpack[CraigslistPostingStreamParams]) -> BinaryIO: ...
    @overload
    def posting(self, **params: Unpack[CraigslistPostingTextResponseParams]) -> str: ...
    @overload
    def posting(self, **params: Unpack[CraigslistPostingDefaultParams]) -> CraigslistPostingResponse: ...
    @overload
    def search(self, **params: Unpack[CraigslistSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[CraigslistSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[CraigslistSearchDefaultParams]) -> CraigslistSearchResponse: ...
    @overload
    def suggest(self, **params: Unpack[CraigslistSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[CraigslistSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[CraigslistSuggestDefaultParams]) -> CraigslistSuggestResponse: ...

class AsyncCraigslistClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncCraigslistClient: ...
    craigslist: _AsyncCraigslistGroup
    @overload
    async def areas(self, **params: Unpack[CraigslistAreasStreamParams]) -> BinaryIO: ...
    @overload
    async def areas(self, **params: Unpack[CraigslistAreasTextResponseParams]) -> str: ...
    @overload
    async def areas(self, **params: Unpack[CraigslistAreasDefaultParams]) -> CraigslistAreasResponse: ...
    @overload
    async def categories(self, **params: Unpack[CraigslistCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[CraigslistCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[CraigslistCategoriesDefaultParams]) -> CraigslistCategoriesResponse: ...
    @overload
    async def category_counts(self, **params: Unpack[CraigslistCategoryCountsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_counts(self, **params: Unpack[CraigslistCategoryCountsTextResponseParams]) -> str: ...
    @overload
    async def category_counts(self, **params: Unpack[CraigslistCategoryCountsDefaultParams]) -> CraigslistCategoryCountsResponse: ...
    @overload
    async def category_filters(self, **params: Unpack[CraigslistCategoryFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def category_filters(self, **params: Unpack[CraigslistCategoryFiltersTextResponseParams]) -> str: ...
    @overload
    async def category_filters(self, **params: Unpack[CraigslistCategoryFiltersDefaultParams]) -> CraigslistCategoryFiltersResponse: ...
    @overload
    async def hubs(self, **params: Unpack[CraigslistHubsStreamParams]) -> BinaryIO: ...
    @overload
    async def hubs(self, **params: Unpack[CraigslistHubsTextResponseParams]) -> str: ...
    @overload
    async def hubs(self, **params: Unpack[CraigslistHubsDefaultParams]) -> CraigslistHubsResponse: ...
    @overload
    async def likely_categories(self, **params: Unpack[CraigslistLikelyCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def likely_categories(self, **params: Unpack[CraigslistLikelyCategoriesTextResponseParams]) -> str: ...
    @overload
    async def likely_categories(self, **params: Unpack[CraigslistLikelyCategoriesDefaultParams]) -> CraigslistLikelyCategoriesResponse: ...
    @overload
    async def locations(self, **params: Unpack[CraigslistLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def locations(self, **params: Unpack[CraigslistLocationsTextResponseParams]) -> str: ...
    @overload
    async def locations(self, **params: Unpack[CraigslistLocationsDefaultParams]) -> CraigslistLocationsResponse: ...
    @overload
    async def nearby_postal(self, **params: Unpack[CraigslistNearbyPostalStreamParams]) -> BinaryIO: ...
    @overload
    async def nearby_postal(self, **params: Unpack[CraigslistNearbyPostalTextResponseParams]) -> str: ...
    @overload
    async def nearby_postal(self, **params: Unpack[CraigslistNearbyPostalDefaultParams]) -> CraigslistNearbyPostalResponse: ...
    @overload
    async def new_postings(self, **params: Unpack[CraigslistNewPostingsStreamParams]) -> BinaryIO: ...
    @overload
    async def new_postings(self, **params: Unpack[CraigslistNewPostingsTextResponseParams]) -> str: ...
    @overload
    async def new_postings(self, **params: Unpack[CraigslistNewPostingsDefaultParams]) -> CraigslistNewPostingsResponse: ...
    @overload
    async def new_postings_index(self, **params: Unpack[CraigslistNewPostingsIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def new_postings_index(self, **params: Unpack[CraigslistNewPostingsIndexTextResponseParams]) -> str: ...
    @overload
    async def new_postings_index(self, **params: Unpack[CraigslistNewPostingsIndexDefaultParams]) -> CraigslistNewPostingsIndexResponse: ...
    @overload
    async def posting(self, **params: Unpack[CraigslistPostingStreamParams]) -> BinaryIO: ...
    @overload
    async def posting(self, **params: Unpack[CraigslistPostingTextResponseParams]) -> str: ...
    @overload
    async def posting(self, **params: Unpack[CraigslistPostingDefaultParams]) -> CraigslistPostingResponse: ...
    @overload
    async def search(self, **params: Unpack[CraigslistSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[CraigslistSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[CraigslistSearchDefaultParams]) -> CraigslistSearchResponse: ...
    @overload
    async def suggest(self, **params: Unpack[CraigslistSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[CraigslistSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[CraigslistSuggestDefaultParams]) -> CraigslistSuggestResponse: ...

class _AsyncCraigslistGroup:
    @overload
    async def areas(self, **params: Unpack[CraigslistAreasStreamParams]) -> BinaryIO: ...
    @overload
    async def areas(self, **params: Unpack[CraigslistAreasTextResponseParams]) -> str: ...
    @overload
    async def areas(self, **params: Unpack[CraigslistAreasDefaultParams]) -> CraigslistAreasResponse: ...
    @overload
    async def categories(self, **params: Unpack[CraigslistCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[CraigslistCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[CraigslistCategoriesDefaultParams]) -> CraigslistCategoriesResponse: ...
    @overload
    async def category_counts(self, **params: Unpack[CraigslistCategoryCountsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_counts(self, **params: Unpack[CraigslistCategoryCountsTextResponseParams]) -> str: ...
    @overload
    async def category_counts(self, **params: Unpack[CraigslistCategoryCountsDefaultParams]) -> CraigslistCategoryCountsResponse: ...
    @overload
    async def category_filters(self, **params: Unpack[CraigslistCategoryFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def category_filters(self, **params: Unpack[CraigslistCategoryFiltersTextResponseParams]) -> str: ...
    @overload
    async def category_filters(self, **params: Unpack[CraigslistCategoryFiltersDefaultParams]) -> CraigslistCategoryFiltersResponse: ...
    @overload
    async def hubs(self, **params: Unpack[CraigslistHubsStreamParams]) -> BinaryIO: ...
    @overload
    async def hubs(self, **params: Unpack[CraigslistHubsTextResponseParams]) -> str: ...
    @overload
    async def hubs(self, **params: Unpack[CraigslistHubsDefaultParams]) -> CraigslistHubsResponse: ...
    @overload
    async def likely_categories(self, **params: Unpack[CraigslistLikelyCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def likely_categories(self, **params: Unpack[CraigslistLikelyCategoriesTextResponseParams]) -> str: ...
    @overload
    async def likely_categories(self, **params: Unpack[CraigslistLikelyCategoriesDefaultParams]) -> CraigslistLikelyCategoriesResponse: ...
    @overload
    async def locations(self, **params: Unpack[CraigslistLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def locations(self, **params: Unpack[CraigslistLocationsTextResponseParams]) -> str: ...
    @overload
    async def locations(self, **params: Unpack[CraigslistLocationsDefaultParams]) -> CraigslistLocationsResponse: ...
    @overload
    async def nearby_postal(self, **params: Unpack[CraigslistNearbyPostalStreamParams]) -> BinaryIO: ...
    @overload
    async def nearby_postal(self, **params: Unpack[CraigslistNearbyPostalTextResponseParams]) -> str: ...
    @overload
    async def nearby_postal(self, **params: Unpack[CraigslistNearbyPostalDefaultParams]) -> CraigslistNearbyPostalResponse: ...
    @overload
    async def new_postings(self, **params: Unpack[CraigslistNewPostingsStreamParams]) -> BinaryIO: ...
    @overload
    async def new_postings(self, **params: Unpack[CraigslistNewPostingsTextResponseParams]) -> str: ...
    @overload
    async def new_postings(self, **params: Unpack[CraigslistNewPostingsDefaultParams]) -> CraigslistNewPostingsResponse: ...
    @overload
    async def new_postings_index(self, **params: Unpack[CraigslistNewPostingsIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def new_postings_index(self, **params: Unpack[CraigslistNewPostingsIndexTextResponseParams]) -> str: ...
    @overload
    async def new_postings_index(self, **params: Unpack[CraigslistNewPostingsIndexDefaultParams]) -> CraigslistNewPostingsIndexResponse: ...
    @overload
    async def posting(self, **params: Unpack[CraigslistPostingStreamParams]) -> BinaryIO: ...
    @overload
    async def posting(self, **params: Unpack[CraigslistPostingTextResponseParams]) -> str: ...
    @overload
    async def posting(self, **params: Unpack[CraigslistPostingDefaultParams]) -> CraigslistPostingResponse: ...
    @overload
    async def search(self, **params: Unpack[CraigslistSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[CraigslistSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[CraigslistSearchDefaultParams]) -> CraigslistSearchResponse: ...
    @overload
    async def suggest(self, **params: Unpack[CraigslistSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[CraigslistSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[CraigslistSuggestDefaultParams]) -> CraigslistSuggestResponse: ...

CraigslistAreasDefaultParams = TypedDict('CraigslistAreasDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group': NotRequired[Literal['US', 'Canada', 'Europe', 'Asia/Pacific/Middle East', 'Oceania', 'Latin America', 'Africa']],
    'region': NotRequired[str],
    'q': NotRequired[str],
}, total=False)

CraigslistAreasTextResponseParams = TypedDict('CraigslistAreasTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group': NotRequired[Literal['US', 'Canada', 'Europe', 'Asia/Pacific/Middle East', 'Oceania', 'Latin America', 'Africa']],
    'region': NotRequired[str],
    'q': NotRequired[str],
}, total=False)

CraigslistAreasStreamParams = TypedDict('CraigslistAreasStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group': NotRequired[Literal['US', 'Canada', 'Europe', 'Asia/Pacific/Middle East', 'Oceania', 'Latin America', 'Africa']],
    'region': NotRequired[str],
    'q': NotRequired[str],
}, total=False)

CraigslistCategoriesDefaultParams = TypedDict('CraigslistCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'area': NotRequired[str],
}, total=False)

CraigslistCategoriesTextResponseParams = TypedDict('CraigslistCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'area': NotRequired[str],
}, total=False)

CraigslistCategoriesStreamParams = TypedDict('CraigslistCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'area': NotRequired[str],
}, total=False)

CraigslistCategoryCountsDefaultParams = TypedDict('CraigslistCategoryCountsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'area': Required[str],
    'q': Required[str],
    'postal': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'search_distance': NotRequired[int],
    'subarea': NotRequired[str],
}, total=False)

CraigslistCategoryCountsTextResponseParams = TypedDict('CraigslistCategoryCountsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'area': Required[str],
    'q': Required[str],
    'postal': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'search_distance': NotRequired[int],
    'subarea': NotRequired[str],
}, total=False)

CraigslistCategoryCountsStreamParams = TypedDict('CraigslistCategoryCountsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'area': Required[str],
    'q': Required[str],
    'postal': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'search_distance': NotRequired[int],
    'subarea': NotRequired[str],
}, total=False)

CraigslistCategoryFiltersDefaultParams = TypedDict('CraigslistCategoryFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[str],
    'area': NotRequired[str],
}, total=False)

CraigslistCategoryFiltersTextResponseParams = TypedDict('CraigslistCategoryFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[str],
    'area': NotRequired[str],
}, total=False)

CraigslistCategoryFiltersStreamParams = TypedDict('CraigslistCategoryFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[str],
    'area': NotRequired[str],
}, total=False)

CraigslistHubsDefaultParams = TypedDict('CraigslistHubsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'area': Required[str],
}, total=False)

CraigslistHubsTextResponseParams = TypedDict('CraigslistHubsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'area': Required[str],
}, total=False)

CraigslistHubsStreamParams = TypedDict('CraigslistHubsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'area': Required[str],
}, total=False)

CraigslistLikelyCategoriesDefaultParams = TypedDict('CraigslistLikelyCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'area': Required[str],
    'q': Required[str],
}, total=False)

CraigslistLikelyCategoriesTextResponseParams = TypedDict('CraigslistLikelyCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'area': Required[str],
    'q': Required[str],
}, total=False)

CraigslistLikelyCategoriesStreamParams = TypedDict('CraigslistLikelyCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'area': Required[str],
    'q': Required[str],
}, total=False)

CraigslistLocationsDefaultParams = TypedDict('CraigslistLocationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lat': Required[float],
    'lon': Required[float],
}, total=False)

CraigslistLocationsTextResponseParams = TypedDict('CraigslistLocationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lat': Required[float],
    'lon': Required[float],
}, total=False)

CraigslistLocationsStreamParams = TypedDict('CraigslistLocationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lat': Required[float],
    'lon': Required[float],
}, total=False)

CraigslistNearbyPostalDefaultParams = TypedDict('CraigslistNearbyPostalDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lat': Required[float],
    'lon': Required[float],
}, total=False)

CraigslistNearbyPostalTextResponseParams = TypedDict('CraigslistNearbyPostalTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lat': Required[float],
    'lon': Required[float],
}, total=False)

CraigslistNearbyPostalStreamParams = TypedDict('CraigslistNearbyPostalStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lat': Required[float],
    'lon': Required[float],
}, total=False)

CraigslistNewPostingsDefaultParams = TypedDict('CraigslistNewPostingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'area': Required[str],
    'section': Required[Literal['bbb', 'ccc', 'eee', 'ggg', 'hhh', 'jjj', 'rrr', 'sss']],
    'date': NotRequired[str],
    'days_ago': NotRequired[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

CraigslistNewPostingsTextResponseParams = TypedDict('CraigslistNewPostingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'area': Required[str],
    'section': Required[Literal['bbb', 'ccc', 'eee', 'ggg', 'hhh', 'jjj', 'rrr', 'sss']],
    'date': NotRequired[str],
    'days_ago': NotRequired[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

CraigslistNewPostingsStreamParams = TypedDict('CraigslistNewPostingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'area': Required[str],
    'section': Required[Literal['bbb', 'ccc', 'eee', 'ggg', 'hhh', 'jjj', 'rrr', 'sss']],
    'date': NotRequired[str],
    'days_ago': NotRequired[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

CraigslistNewPostingsIndexDefaultParams = TypedDict('CraigslistNewPostingsIndexDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'days_ago': NotRequired[int],
    'area': NotRequired[str],
    'section': NotRequired[Literal['bbb', 'ccc', 'eee', 'ggg', 'hhh', 'jjj', 'rrr', 'sss']],
}, total=False)

CraigslistNewPostingsIndexTextResponseParams = TypedDict('CraigslistNewPostingsIndexTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'days_ago': NotRequired[int],
    'area': NotRequired[str],
    'section': NotRequired[Literal['bbb', 'ccc', 'eee', 'ggg', 'hhh', 'jjj', 'rrr', 'sss']],
}, total=False)

CraigslistNewPostingsIndexStreamParams = TypedDict('CraigslistNewPostingsIndexStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'days_ago': NotRequired[int],
    'area': NotRequired[str],
    'section': NotRequired[Literal['bbb', 'ccc', 'eee', 'ggg', 'hhh', 'jjj', 'rrr', 'sss']],
}, total=False)

CraigslistPostingDefaultParams = TypedDict('CraigslistPostingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': NotRequired[str],
    'slug': NotRequired[str],
    'uuid': NotRequired[str],
}, total=False)

CraigslistPostingTextResponseParams = TypedDict('CraigslistPostingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': NotRequired[str],
    'slug': NotRequired[str],
    'uuid': NotRequired[str],
}, total=False)

CraigslistPostingStreamParams = TypedDict('CraigslistPostingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': NotRequired[str],
    'slug': NotRequired[str],
    'uuid': NotRequired[str],
}, total=False)

CraigslistSearchDefaultParams = TypedDict('CraigslistSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'area': Required[str],
    'category': Required[str],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['date', 'dateoldest', 'rel', 'priceasc', 'pricedsc', 'dist']],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'has_pic': NotRequired[bool],
    'posted_today': NotRequired[bool],
    'title_only': NotRequired[bool],
    'postal': NotRequired[str],
    'search_distance': NotRequired[int],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

CraigslistSearchTextResponseParams = TypedDict('CraigslistSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'area': Required[str],
    'category': Required[str],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['date', 'dateoldest', 'rel', 'priceasc', 'pricedsc', 'dist']],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'has_pic': NotRequired[bool],
    'posted_today': NotRequired[bool],
    'title_only': NotRequired[bool],
    'postal': NotRequired[str],
    'search_distance': NotRequired[int],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

CraigslistSearchStreamParams = TypedDict('CraigslistSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'area': Required[str],
    'category': Required[str],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['date', 'dateoldest', 'rel', 'priceasc', 'pricedsc', 'dist']],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'has_pic': NotRequired[bool],
    'posted_today': NotRequired[bool],
    'title_only': NotRequired[bool],
    'postal': NotRequired[str],
    'search_distance': NotRequired[int],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

CraigslistSuggestDefaultParams = TypedDict('CraigslistSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['search', 'makemodel', 'location']],
    'q': Required[str],
    'area': NotRequired[str],
    'category': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

CraigslistSuggestTextResponseParams = TypedDict('CraigslistSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['search', 'makemodel', 'location']],
    'q': Required[str],
    'area': NotRequired[str],
    'category': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

CraigslistSuggestStreamParams = TypedDict('CraigslistSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['search', 'makemodel', 'location']],
    'q': Required[str],
    'area': NotRequired[str],
    'category': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)
