"""Typed Craigslist client for the Crawlora hosted API."""

from .platform import CraigslistClient, AsyncCraigslistClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = CraigslistClient
AsyncClient = AsyncCraigslistClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Craigslist'
PLATFORM = 'craigslist'
CONTRACT_REVISION = 'sha256:9203ee8dfa678a1e710c84cbcb09ec0367df5bd118f07bbb253db79334f7c9d8'

__all__ = [
    "CraigslistClient", "AsyncCraigslistClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
