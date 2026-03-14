"""Settings for KLineAPI."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(slots=True)
class Settings:
    base_url: str = "http://127.0.0.1:8000"
    timeout: float = 10.0
    retries: int = 2
    enable_cache: bool = True
    memory_cache_ttl: int = 300
    file_cache_dir: str = ".cache/kline_api"

    @classmethod
    def defaults(cls) -> "Settings":
        return cls()

    @classmethod
    def from_env(cls) -> "Settings":
        defaults = cls.defaults()
        return cls(
            base_url=os.getenv("KLINE_API_BASE_URL", defaults.base_url),
            timeout=float(os.getenv("KLINE_API_TIMEOUT", str(defaults.timeout))),
            retries=int(os.getenv("KLINE_API_RETRIES", str(defaults.retries))),
            enable_cache=os.getenv("KLINE_API_ENABLE_CACHE", "1") == "1",
            memory_cache_ttl=int(
                os.getenv("KLINE_API_MEMORY_CACHE_TTL", str(defaults.memory_cache_ttl))
            ),
            file_cache_dir=os.getenv("KLINE_API_FILE_CACHE_DIR", defaults.file_cache_dir),
        )
