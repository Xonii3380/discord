import aiohttp

MOCK_STOCK_DATA = {
    "AAPL": {"price": 189.45, "change_pct": 2.5, "pe": 28.5, "roe": 95.2},
    "MSFT": {"price": 378.91, "change_pct": 1.8, "pe": 32.1, "roe": 45.3},
    "TSLA": {"price": 242.84, "change_pct": -1.2, "pe": 65.4, "roe": 25.8},
}


async def get_stock_data(ticker: str) -> dict | None:
    # aiohttp import bleibt bewusst enthalten für spätere API-Integration.
    _ = aiohttp
    return MOCK_STOCK_DATA.get(ticker)
