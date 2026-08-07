import json
from typing import Any

import discord
from discord import app_commands
from discord.ext import commands

from config import COLORS, WATCHLIST_FILE


def _load_watchlist() -> dict[str, list[str]]:
    if not WATCHLIST_FILE.exists():
        return {}
    try:
        return json.loads(WATCHLIST_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def _save_watchlist(data: dict[str, list[str]]) -> None:
    WATCHLIST_FILE.parent.mkdir(parents=True, exist_ok=True)
    WATCHLIST_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


class WatchlistGroup(app_commands.Group):
    def __init__(self) -> None:
        super().__init__(name="watchlist", description="Watchlist verwalten")

    async def _ensure_user_list(self, interaction: discord.Interaction) -> tuple[dict[str, list[str]], str]:
        data = _load_watchlist()
        user_id = str(interaction.user.id)
        data.setdefault(user_id, [])
        return data, user_id

    @app_commands.command(name="add", description="Ticker zur Watchlist hinzufügen")
    @app_commands.describe(ticker="Ticker, z.B. AAPL")
    async def add(self, interaction: discord.Interaction, ticker: str) -> None:
        data, user_id = await self._ensure_user_list(interaction)
        symbol = ticker.upper().strip()
        if symbol in data[user_id]:
            await interaction.response.send_message(
                embed=discord.Embed(
                    title="Bereits vorhanden",
                    description=f"`{symbol}` ist schon in deiner Watchlist.",
                    color=COLORS["amber"],
                ),
                ephemeral=True,
            )
            return
        data[user_id].append(symbol)
        _save_watchlist(data)
        await interaction.response.send_message(
            embed=discord.Embed(
                title="Hinzugefügt",
                description=f"`{symbol}` wurde zur Watchlist hinzugefügt.",
                color=COLORS["green"],
            ),
            ephemeral=True,
        )

    @app_commands.command(name="show", description="Aktuelle Watchlist anzeigen")
    async def show(self, interaction: discord.Interaction) -> None:
        data, user_id = await self._ensure_user_list(interaction)
        symbols = data[user_id]
        content = "\n".join(f"• `{ticker}`" for ticker in symbols) if symbols else "Noch keine Ticker."
        await interaction.response.send_message(
            embed=discord.Embed(
                title="Deine Watchlist",
                description=content,
                color=COLORS["amber"],
            ),
            ephemeral=True,
        )

    @app_commands.command(name="remove", description="Ticker aus Watchlist entfernen")
    @app_commands.describe(ticker="Ticker, z.B. AAPL")
    async def remove(self, interaction: discord.Interaction, ticker: str) -> None:
        data, user_id = await self._ensure_user_list(interaction)
        symbol = ticker.upper().strip()
        if symbol not in data[user_id]:
            await interaction.response.send_message(
                embed=discord.Embed(
                    title="Nicht gefunden",
                    description=f"`{symbol}` ist nicht in deiner Watchlist.",
                    color=COLORS["red"],
                ),
                ephemeral=True,
            )
            return
        data[user_id].remove(symbol)
        _save_watchlist(data)
        await interaction.response.send_message(
            embed=discord.Embed(
                title="Entfernt",
                description=f"`{symbol}` wurde entfernt.",
                color=COLORS["green"],
            ),
            ephemeral=True,
        )


class WatchlistCog(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self.group = WatchlistGroup()
        self.bot.tree.add_command(self.group)

    def cog_unload(self) -> Any:
        self.bot.tree.remove_command(self.group.name, type=self.group.type)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(WatchlistCog(bot))
