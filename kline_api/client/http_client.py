"""Requests-based HTTP client with retry and timeout support."""

from __future__ import annotations

from typing import Any

from requests import Response, Session
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class HTTPClient:
    def __init__(self, base_url: str, timeout: float = 10.0, retries: int = 2) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session: Session = Session()

        retry = Retry(
            total=retries,
            backoff_factor=0.3,
            status_forcelist=(429, 500, 502, 503, 504),
            allowed_methods=("GET", "POST"),
            raise_on_status=False,
        )
        adapter = HTTPAdapter(max_retries=retry)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)

    def get(self, path: str, params: dict[str, Any] | None = None) -> Response:
        cleaned_params = {k: v for k, v in (params or {}).items() if v is not None}
        url = f"{self.base_url}{path}"
        return self.session.get(url, params=cleaned_params, timeout=self.timeout)

    def post(self, path: str, json_body: dict[str, Any] | None = None) -> Response:
        cleaned_body = {k: v for k, v in (json_body or {}).items() if v is not None}
        url = f"{self.base_url}{path}"
        return self.session.post(url, json=cleaned_body, timeout=self.timeout)
