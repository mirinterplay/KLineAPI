"""Facade API class exposed to upper-layer modules."""

from __future__ import annotations

from .api.calendar import CalendarAPIMixin
from .api.factor import FactorAPIMixin
from .api.index import IndexAPIMixin
from .api.kline import KLineAPIMixin
from .api.stock import StockAPIMixin
from .cache.file import FileCache
from .cache.memory import MemoryCache
from .cache.null import NullCache
from .client.http_client import HTTPClient
from .config.settings import Settings


class KLineAPI(
    KLineAPIMixin,
    CalendarAPIMixin,
    StockAPIMixin,
    IndexAPIMixin,
    FactorAPIMixin,
):
    """Unified data access interface for KLine upstream modules."""

    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or Settings.from_env()
        self.client = HTTPClient(
            base_url=self.settings.base_url,
            timeout=self.settings.timeout,
            retries=self.settings.retries,
        )

        if self.settings.enable_cache:
            self.memory_cache = MemoryCache(ttl_seconds=self.settings.memory_cache_ttl)
            self.file_cache = FileCache(directory=self.settings.file_cache_dir)
        else:
            self.memory_cache = NullCache()
            self.file_cache = NullCache()
