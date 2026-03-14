"""Factor-related API methods (optional extension)."""

from __future__ import annotations

from typing import Any

from .base import BaseAPIMixin


class FactorAPIMixin(BaseAPIMixin):
    def get_factor(
        self,
        factor_name: str,
        symbol: str,
        start: str,
        end: str,
    ) -> Any:
        return self._get_json(
            "/factor",
            {
                "factor_name": factor_name,
                "symbol": symbol,
                "start": start,
                "end": end,
            },
        )

    def get_factor_batch(self, factor_name: str, symbols: list[str], start: str, end: str) -> Any:
        return self._get_json(
            "/factor/batch",
            {
                "factor_name": factor_name,
                "symbols": ",".join(symbols),
                "start": start,
                "end": end,
            },
        )
