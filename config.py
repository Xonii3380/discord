from pathlib import Path
import os

from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

COLORS = {
    "amber": 0xFF9A1F,
    "green": 0x3FD07A,
    "red": 0xFF4D4D,
}

WATCHLIST_FILE = Path("data/watchlist.json")
