"""Trade calendar API methods."""

from __future__ import annotations

from typing import Any

from .base import BaseAPIMixin


class CalendarAPIMixin(BaseAPIMixin):
    def get_trade_calendar(self, start: str, end: str) -> Any:
        return self._get_json("/trade/calendar", {"start": start, "end": end})

    def is_trade_day(self, date: str) -> bool:
        return bool(self._get_json("/trade/is-day", {"date": date}).get("is_trade_day"))

    def next_trade_day(self, date: str) -> str:
        payload = self._get_json("/trade/next-day", {"date": date})
        return str(payload.get("trade_day") or payload.get("date"))

    def prev_trade_day(self, date: str) -> str:
        payload = self._get_json("/trade/prev-day", {"date": date})
        return str(payload.get("trade_day") or payload.get("date"))
