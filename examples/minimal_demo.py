"""KLineAPI 最小可运行示例。

运行：
    python examples/minimal_demo.py

可选环境变量：
    KLINE_API_BASE_URL=http://127.0.0.1:8000
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from kline_api import KLineAPI


def _print_preview(name: str, data: Any, limit: int = 1) -> None:
    print(f"\n[{name}] type={type(data).__name__}")

    if isinstance(data, dict):
        keys = list(data.keys())
        print(f"keys={keys[:8]}")
        if "items" in data and isinstance(data["items"], list):
            print(f"items={len(data['items'])}")
            if data["items"]:
                print("sample=", json.dumps(data["items"][0], ensure_ascii=False)[:300])
        if "data" in data and isinstance(data["data"], list):
            print(f"rows={len(data['data'])}")
            if data["data"]:
                print("sample=", json.dumps(data["data"][0], ensure_ascii=False)[:300])
        return

    if isinstance(data, list):
        print(f"rows={len(data)}")
        for row in data[:limit]:
            print("sample=", json.dumps(row, ensure_ascii=False)[:300])
        return

    print("value=", str(data)[:300])


def main() -> int:
    api = KLineAPI()

    print("KLineAPI minimal demo")
    print(f"base_url={api.settings.base_url}")

    # 1) 股票列表
    stocks = api.get_stock_list()
    _print_preview("get_stock_list", stocks)

    # 2) 交易日历
    cal = api.get_trade_calendar(start="2024-01-01", end="2024-01-10")
    _print_preview("get_trade_calendar", cal)

    # 3) 多股票 K 线
    multi = api.get_kline_multi(
        symbols=["000001", "000002"],
        start="2024-01-01",
        end="2024-01-10",
        freq="1d",
    )
    _print_preview("get_kline_multi", multi)

    # 4) 最新 K 线
    latest = api.get_latest_kline(symbol="000001", freq="1d")
    _print_preview("get_latest_kline", latest)

    print("\nDemo finished.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
