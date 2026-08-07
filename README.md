# 🤖 Discord Stock Trading Bot

Production-ready Discord Bot für Aktien- und Makro-Daten mit Watchlist-Persistenz.

## Features

- `/stock [TICKER]` – Preis, KGV, ROE, Change% + TradingView-Link
- `/makro` – VIX, Oil, Gold, USD/CHF, Inflation
- `/watchlist add [TICKER]`
- `/watchlist show`
- `/watchlist remove [TICKER]`
- Error Handling, JSON Persistence, Dark-Theme Embeds

## Installation

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

`.env`:

```env
DISCORD_TOKEN=xxx
```

Bot starten:

```bash
python main.py
```

## Command Übersicht

- `/stock ticker:AAPL`
- `/makro`
- `/watchlist add ticker:AAPL`
- `/watchlist show`
- `/watchlist remove ticker:AAPL`

## Projektstruktur

```text
discord/
├── main.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── cogs/
│   ├── stock.py
│   ├── macro.py
│   └── watchlist.py
├── utils/
│   ├── embeds.py
│   └── tradingview.py
└── data/
    └── watchlist.json
```
