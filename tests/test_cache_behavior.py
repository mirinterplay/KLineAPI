from __future__ import annotations

from typing import Any

from kline_api import KLineAPI
from kline_api.config.settings import Settings


class _FakeResponse:
    def __init__(self, payload: dict[str, Any], status_code: int = 200) -> None:
        self._payload = payload
        self.status_code = status_code

    def json(self) -> dict[str, Any]:
        return self._payload

    def raise_for_status(self) -> None:
        if self.status_code >= 400:
            raise RuntimeError(f"http error {self.status_code}")


class _FakeClient:
    def __init__(self, payload: dict[str, Any]) -> None:
        self.payload = payload
        self.calls = 0

    def get(self, path: str, params: dict[str, Any] | None = None) -> _FakeResponse:
        self.calls += 1
        return _FakeResponse({"path": path, "params": params, "data": self.payload})


def test_in_memory_cache_reuses_result() -> None:
    settings = Settings(enable_cache=True, file_cache_dir=".cache/test-cache")
    api = KLineAPI(settings=settings)
    fake = _FakeClient(payload={"ok": 1})
    api.client = fake

    first = api.get_stock_list()
    second = api.get_stock_list()

    assert first == second
    assert fake.calls == 1


def test_no_cache_hits_client_every_time() -> None:
    settings = Settings(enable_cache=False)
    api = KLineAPI(settings=settings)
    fake = _FakeClient(payload={"ok": 1})
    api.client = fake

    api.get_stock_list()
    api.get_stock_list()

    assert fake.calls == 2
