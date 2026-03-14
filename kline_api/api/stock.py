"""Stock metadata API methods."""

from __future__ import annotations

from typing import Any

from .base import BaseAPIMixin


class StockAPIMixin(BaseAPIMixin):
    def get_stock_list(self) -> Any:
        return self._get_json("/stocks")

    def get_stock_info(self, symbol: str) -> Any:
        return self._get_json(f"/stocks/{symbol}")

    def get_stock_basic(self) -> Any:
        return self.get_stock_list()
