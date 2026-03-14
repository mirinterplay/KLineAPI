"""Abstract client protocol for transport implementations."""

from __future__ import annotations

from typing import Any, Protocol


class ResponseLike(Protocol):
    status_code: int

    def json(self) -> Any: ...

    def raise_for_status(self) -> None: ...


class BaseClient(Protocol):
    def get(self, path: str, params: dict[str, Any] | None = None) -> ResponseLike: ...
