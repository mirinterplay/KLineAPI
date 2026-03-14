"""HTTP request parameter helpers."""

from __future__ import annotations

from typing import Any


def clean_params(params: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in params.items() if v is not None}
