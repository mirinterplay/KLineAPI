"""KLineAPI 最小 DataFrame 示例（pandas 可选）。

运行：
    python examples/minimal_demo_dataframe.py

可选环境变量：
    KLINE_API_BASE_URL=http://127.0.0.1:8000
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from kline_api import KLineAPI
from kline_api.utils.dataframe import to_dataframe


def _show(name: str, data: Any) -> None:
    print(f"\n[{name}] raw_type={type(data).__name__}")
    converted = to_dataframe(data)

    if converted is data:
        print("converted=raw (pandas 不可用或数据不适配)")
        if isinstance(data, dict):
            print(f"keys={list(data.keys())[:8]}")
            if "data" in data and isinstance(data["data"], list):
                print(f"rows={len(data['data'])}")
        elif isinstance(data, list):
            print(f"rows={len(data)}")
        return

    # pandas DataFrame
    print(f"converted_type={type(converted).__name__}")
    print(f"shape={converted.shape}")
    print(converted.head(3).to_string(index=False))


def main() -> int:
    api = KLineAPI()

    print("KLineAPI minimal DataFrame demo")
    print(f"base_url={api.settings.base_url}")

    kline_multi = api.get_kline_multi(
        symbols=["000001", "000002"],
        start="2024-01-01",
        end="2024-01-10",
        freq="1d",
    )
    _show("get_kline_multi", kline_multi)

    by_date = api.get_kline_by_date("2024-01-15", freq="1d")
    _show("get_kline_by_date", by_date)

    calendar = api.get_trade_calendar(start="2024-01-01", end="2024-01-10")
    _show("get_trade_calendar", calendar)

    print("\nDemo finished.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
