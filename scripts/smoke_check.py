"""KLineAPI smoke integration checks without external test dependencies.

Usage:
    python scripts/smoke_check.py

Optional env:
    KLINE_API_BASE_URL (default: http://127.0.0.1:8000)
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from kline_api import KLineAPI


REQUIRED_METHODS = [
    "get_kline",
    "get_kline_multi",
    "get_kline_by_date",
    "get_kline_panel",
    "get_latest_kline",
    "get_trade_calendar",
    "is_trade_day",
    "next_trade_day",
    "prev_trade_day",
    "get_stock_list",
    "get_stock_info",
    "get_stock_basic",
    "get_index_list",
    "get_index_kline",
]


def _check_api_surface(api: KLineAPI) -> list[str]:
    errors: list[str] = []
    for name in REQUIRED_METHODS:
        if not hasattr(api, name):
            errors.append(f"missing method: {name}")
    return errors


def _safe_call(name: str, fn: Any, *args: Any, **kwargs: Any) -> tuple[bool, str]:
    try:
        result = fn(*args, **kwargs)
        kind = type(result).__name__
        return True, f"ok type={kind}"
    except NotImplementedError as exc:
        return True, f"backend not implemented (501/contract): {exc}"
    except Exception as exc:  # noqa: BLE001
        return False, f"error: {exc.__class__.__name__}: {exc}"


def main() -> int:
    api = KLineAPI()

    print("[1/3] checking API surface...")
    surface_errors = _check_api_surface(api)
    if surface_errors:
        for item in surface_errors:
            print(f"  - FAIL {item}")
        return 1
    print("  - PASS all required methods exist")

    print("[2/3] checking connectivity and endpoints...")
    checks: list[tuple[str, Any, tuple[Any, ...], dict[str, Any]]] = [
        ("get_stock_list", api.get_stock_list, (), {}),
        ("get_stock_info", api.get_stock_info, ("000001",), {}),
        ("get_trade_calendar", api.get_trade_calendar, (), {"start": "2024-01-01", "end": "2024-01-31"}),
        ("get_kline", api.get_kline, (), {"symbol": "000001", "start": "2024-01-01", "end": "2024-01-31", "freq": "1d"}),
        ("get_kline_multi", api.get_kline_multi, (), {"symbols": ["000001", "000002"], "start": "2024-01-01", "end": "2024-01-31", "freq": "1d"}),
        ("get_kline_by_date", api.get_kline_by_date, ("2024-01-15",), {"freq": "1d"}),
        ("get_kline_panel", api.get_kline_panel, (), {"symbols": ["000001", "000002"], "start": "2024-01-01", "end": "2024-01-31", "freq": "1d"}),
        ("get_latest_kline", api.get_latest_kline, ("000001",), {"freq": "1d"}),
        ("is_trade_day", api.is_trade_day, ("2024-01-15",), {}),
        ("next_trade_day", api.next_trade_day, ("2024-01-15",), {}),
        ("prev_trade_day", api.prev_trade_day, ("2024-01-15",), {}),
        ("get_stock_basic", api.get_stock_basic, (), {}),
        ("get_index_list", api.get_index_list, (), {}),
        ("get_index_kline", api.get_index_kline, ("000300", "2024-01-01", "2024-01-31"), {"freq": "1d"}),
    ]

    failed = 0
    for name, fn, args, kwargs in checks:
        ok, message = _safe_call(name, fn, *args, **kwargs)
        flag = "PASS" if ok else "FAIL"
        print(f"  - {flag:<4} {name}: {message}")
        if not ok:
            failed += 1

    print("[3/3] summary")
    print(f"  - base_url: {api.settings.base_url}")
    print(f"  - cache_enabled: {api.settings.enable_cache}")
    print(f"  - failed_checks: {failed}")

    if failed > 0:
        print("联调未通过：请根据 FAIL 项检查 KLineDB 服务路由与返回格式。")
        return 2

    print("联调通过：KLineAPI 与后端接口可连通（含未实现接口）。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
