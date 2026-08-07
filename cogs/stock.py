import discord
from discord import app_commands
from discord.ext import commands

from utils.embeds import create_stock_embed
from utils.tradingview import get_stock_data


class StockCog(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="stock", description="Zeigt Stock-Daten inkl. TradingView-Link")
    @app_commands.describe(ticker="Ticker, z.B. AAPL")
    async def stock(self, interaction: discord.Interaction, ticker: str) -> None:
        await interaction.response.defer()
        symbol = ticker.upper().strip()
        try:
            data = await get_stock_data(symbol)
            if not data:
                await interaction.followup.send(
                    embed=discord.Embed(
                        title="Ticker nicht gefunden",
                        description=f"`{symbol}` ist nicht verfügbar.",
                        color=0xFF4D4D,
                    ),
                    ephemeral=True,
                )
                return

            chart_url = f"https://www.tradingview.com/chart/?symbol={symbol}"
            view = discord.ui.View()
            view.add_item(discord.ui.Button(label="TradingView Chart", url=chart_url))
            await interaction.followup.send(embed=create_stock_embed(symbol, data), view=view)
        except Exception:
            await interaction.followup.send(
                embed=discord.Embed(
                    title="Fehler",
                    description="Stock-Daten konnten nicht geladen werden.",
                    color=0xFF4D4D,
                ),
                ephemeral=True,
            )


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(StockCog(bot))
