"""Shared helpers for API mixins."""

from __future__ import annotations

import hashlib
import json
from typing import Any

import requests


class BaseAPIMixin:
    """Common HTTP response handling for API mixins."""

    client: Any
    settings: Any
    memory_cache: Any
    file_cache: Any

    def _make_cache_key(
        self,
        method: str,
        path: str,
        params: dict[str, Any] | None = None,
        json_body: dict[str, Any] | None = None,
    ) -> str:
        payload = json.dumps(
            {
                "method": method.upper(),
                "path": path,
                "params": params or {},
                "json_body": json_body or {},
            },
            sort_keys=True,
            default=str,
        )
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    @staticmethod
    def _is_http_status(exc: Exception, status_code: int) -> bool:
        response = getattr(exc, "response", None)
        return bool(response is not None and response.status_code == status_code)

    def _request_json(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json_body: dict[str, Any] | None = None,
        use_cache: bool = True,
    ) -> Any:
        cache_enabled = self.settings.enable_cache and use_cache
        cache_key = ""
        if cache_enabled:
            cache_key = self._make_cache_key(method, path, params=params, json_body=json_body)
            data = self.memory_cache.get(cache_key)
            if data is not None:
                return data

            data = self.file_cache.get(cache_key)
            if data is not None:
                self.memory_cache.set(cache_key, data)
                return data

        if method.upper() == "GET":
            response = self.client.get(path=path, params=params)
        elif method.upper() == "POST":
            response = self.client.post(path=path, json_body=json_body)
        else:
            raise ValueError(f"unsupported method: {method}")

        if response.status_code == 501:
            raise NotImplementedError(f"{path} not implemented in backend service")

        response.raise_for_status()
        data = response.json()

        if cache_enabled:
            self.memory_cache.set(cache_key, data)
            self.file_cache.set(cache_key, data)

        return data

    def _get_json(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        *,
        use_cache: bool = True,
    ) -> Any:
        return self._request_json("GET", path, params=params, use_cache=use_cache)

    def _post_json(
        self,
        path: str,
        json_body: dict[str, Any] | None = None,
        *,
        use_cache: bool = True,
    ) -> Any:
        return self._request_json("POST", path, json_body=json_body, use_cache=use_cache)
