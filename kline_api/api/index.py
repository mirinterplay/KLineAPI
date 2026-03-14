"""Index data API methods."""

from __future__ import annotations

from typing import Any

from .base import BaseAPIMixin


class IndexAPIMixin(BaseAPIMixin):
    def get_index_list(self) -> Any:
        raise NotImplementedError("/index/list not implemented in backend service")

    def get_index_kline(
        self,
        symbol: str,
        start: str,
        end: str,
        freq: str = "1d",
    ) -> Any:
        mapping = {
            "1d": "day",
            "d": "day",
            "day": "day",
            "daily": "day",
            "1m": "1m",
            "5m": "5m",
            "15m": "15m",
            "30m": "30m",
            "60m": "60m",
            "1w": "week",
            "w": "week",
            "1mo": "month",
            "m": "month",
        }
        return self._get_json(
            "/index/kline",
            {
                "code": symbol,
                "start": start,
                "end": end,
                "ktype": mapping.get(freq.lower(), freq),
            },
        )
