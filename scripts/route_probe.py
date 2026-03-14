"""Probe KLineDB routes and methods to help align SDK paths.

Usage:
    python scripts/route_probe.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from kline_api.config.settings import Settings  # noqa: E402


def main() -> int:
    settings = Settings.from_env()
    base = settings.base_url.rstrip("/")

    routes = [
        "/docs",
        "/openapi.json",
        "/health",
        "/kline",
        "/kline/multi",
        "/kline/by-date",
        "/kline/panel",
        "/kline/latest",
        "/calendar",
        "/calendar/is-trade-day",
        "/calendar/next",
        "/calendar/prev",
        "/stock/list",
        "/stock/info",
        "/stock/basic",
        "/index/list",
        "/index/kline",
    ]

    print(f"base_url={base}")

    for path in routes:
        url = f"{base}{path}"
        statuses: list[str] = []
        for method in ("GET", "POST"):
            try:
                resp = requests.request(method=method, url=url, timeout=5)
                statuses.append(f"{method}:{resp.status_code}")
            except Exception as exc:  # noqa: BLE001
                statuses.append(f"{method}:ERR({exc.__class__.__name__})")
        print(f"{path:<26} {' | '.join(statuses)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
