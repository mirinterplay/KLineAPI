from kline_api import KLineAPI


def test_api_has_required_methods() -> None:
    api = KLineAPI()

    required = [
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

    for name in required:
        assert hasattr(api, name)
