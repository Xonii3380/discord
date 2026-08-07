import asyncio
import logging

import discord
from discord.ext import commands

from config import DISCORD_TOKEN

logging.basicConfig(level=logging.INFO)


class StockBot(commands.Bot):
    def __init__(self) -> None:
        super().__init__(command_prefix="!", intents=discord.Intents.default())

    async def setup_hook(self) -> None:
        await self.load_extension("cogs.stock")
        await self.load_extension("cogs.macro")
        await self.load_extension("cogs.watchlist")
        await self.tree.sync()


bot = StockBot()


@bot.event
async def on_ready() -> None:
    logging.info("Bot online als %s", bot.user)


async def main() -> None:
    if not DISCORD_TOKEN:
        raise RuntimeError("DISCORD_TOKEN fehlt. Bitte .env konfigurieren.")
    async with bot:
        await bot.start(DISCORD_TOKEN)


if __name__ == "__main__":
    asyncio.run(main())
