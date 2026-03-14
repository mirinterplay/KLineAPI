"""Data conversion utilities."""

from __future__ import annotations

from typing import Any


def to_dataframe(data: Any) -> Any:
    """Convert payload to pandas DataFrame if pandas is available."""
    try:
        import pandas as pd
    except ImportError:
        return data

    if isinstance(data, dict):
        # Preferred backend payload: {"columns": [...], "data": [...]}.
        columns = data.get("columns")
        rows = data.get("data")
        if isinstance(columns, list) and isinstance(rows, list):
            return pd.DataFrame(rows, columns=columns)

        # Alternative list payload under "items".
        items = data.get("items")
        if isinstance(items, list):
            return pd.DataFrame(items)

    if isinstance(data, list):
        return pd.DataFrame(data)

    if isinstance(data, dict) and "data" in data and isinstance(data["data"], list):
        return pd.DataFrame(data["data"])

    return data
