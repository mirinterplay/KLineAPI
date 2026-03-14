"""No-op cache implementation."""

from __future__ import annotations

from typing import Any


class NullCache:
    def get(self, key: str) -> Any | None:
        return None

    def set(self, key: str, value: Any) -> None:
        return None
