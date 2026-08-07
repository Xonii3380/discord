import discord
from discord import app_commands
from discord.ext import commands

from utils.embeds import create_macro_embed


class MacroCog(commands.Cog):
    @app_commands.command(name="makro", description="Zeigt aktuelle Makro-Daten")
    async def makro(self, interaction: discord.Interaction) -> None:
        await interaction.response.defer()
        try:
            macro_data = {
                "vix": 18.5,
                "oil": 75.32,
                "gold": 1950.50,
                "usdchf": 0.92,
                "inflation": 3.2,
            }
            view = discord.ui.View()
            view.add_item(
                discord.ui.Button(
                    label="TradingView Economic Calendar",
                    url="https://www.tradingview.com/economic-calendar/",
                )
            )
            await interaction.followup.send(embed=create_macro_embed(macro_data), view=view)
        except Exception:
            await interaction.followup.send(
                embed=discord.Embed(
                    title="Fehler",
                    description="Makro-Daten konnten nicht geladen werden.",
                    color=0xFF4D4D,
                ),
                ephemeral=True,
            )


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(MacroCog())
