"""Typed NHL client for the Crawlora hosted API."""

from .platform import NHLClient, AsyncNHLClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = NHLClient
AsyncClient = AsyncNHLClient
__version__ = '0.1.0'
DISPLAY_NAME = 'NHL'
PLATFORM = 'nhl'
CONTRACT_REVISION = 'sha256:d100ca5e78a1fb44924936601e86b97f37c90165b7b4ccd759fa1beef194601d'

__all__ = [
    "NHLClient", "AsyncNHLClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
