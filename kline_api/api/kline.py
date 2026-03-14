"""K-line data API methods."""

from __future__ import annotations

from typing import Any

import requests

from .base import BaseAPIMixin


class KLineAPIMixin(BaseAPIMixin):
    @staticmethod
    def _map_freq_to_ktype(freq: str) -> str:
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
        return mapping.get(freq.lower(), freq)

    @staticmethod
    def _map_adjust_to_fq(adjust: str | None) -> str | None:
        if adjust is None:
            return None
        mapping = {
            "qfq": "qfq",
            "hfq": "hfq",
            "bfq": "bfq",
            "none": None,
        }
        return mapping.get(adjust.lower(), adjust)

    @staticmethod
    def _normalize_kline_payload(payload: Any) -> Any:
        if isinstance(payload, dict) and "items" in payload and isinstance(payload["items"], list):
            return payload["items"]
        return payload

    def get_kline(
        self,
        symbol: str,
        start: str,
        end: str,
        freq: str = "1d",
        adjust: str | None = None,
        fields: list[str] | None = None,
    ) -> Any:
        payload = self._get_json(
            "/kline",
            {
                "code": symbol,
                "start": start,
                "end": end,
                "ktype": self._map_freq_to_ktype(freq),
                "fq": self._map_adjust_to_fq(adjust),
                "fields": ",".join(fields) if fields else None,
            },
        )
        return self._normalize_kline_payload(payload)

    def get_kline_multi(
        self,
        symbols: list[str],
        start: str,
        end: str,
        freq: str = "1d",
        adjust: str | None = None,
        fields: list[str] | None = None,
    ) -> Any:
        return self._get_json(
            "/kline/multi",
            {
                "symbols": ",".join(symbols),
                "start": start,
                "end": end,
                "freq": freq,
                "adjust": adjust,
                "fields": ",".join(fields) if fields else None,
            },
        )

    def get_kline_by_date(
        self,
        date: str,
        freq: str = "1d",
        symbols: list[str] | None = None,
        adjust: str | None = None,
        fields: list[str] | None = None,
    ) -> Any:
        return self._get_json(
            "/kline/by-date",
            {
                "date": date,
                "symbols": ",".join(symbols) if symbols else None,
                "freq": freq,
                "adjust": adjust,
                "fields": ",".join(fields) if fields else None,
            },
        )

    def get_kline_panel(
        self,
        symbols: list[str],
        start: str,
        end: str,
        freq: str = "1d",
        adjust: str | None = None,
        fields: list[str] | None = None,
    ) -> Any:
        return self._post_json(
            "/kline/panel",
            {
                "symbols": symbols,
                "start": start,
                "end": end,
                "freq": freq,
                "adjust": adjust,
                "fields": fields,
            },
        )

    def get_latest_kline(self, symbol: str, freq: str = "1d", adjust: str | None = None) -> Any:
        try:
            payload = self._get_json(
                "/kline",
                {
                    "code": symbol,
                    "ktype": self._map_freq_to_ktype(freq),
                    "fq": self._map_adjust_to_fq(adjust),
                    "page": 1,
                    "page_size": 1,
                },
                use_cache=False,
            )
        except requests.HTTPError as exc:
            if self._is_http_status(exc, 404):
                raise NotImplementedError("latest kline endpoint not implemented") from exc
            raise

        normalized = self._normalize_kline_payload(payload)
        if isinstance(normalized, list):
            return normalized[-1] if normalized else {}
        return normalized
