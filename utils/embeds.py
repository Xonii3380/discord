import discord

from config import COLORS


def create_stock_embed(ticker: str, data: dict) -> discord.Embed:
    change_pct = float(data.get("change_pct", 0))
    color = COLORS["green"] if change_pct >= 0 else COLORS["red"]
    embed = discord.Embed(
        title=f"📊 {ticker}",
        description=f"Preis: **${data.get('price', '—')}**\nChange: **{change_pct:+.2f}%**",
        color=color,
    )
    embed.add_field(name="KGV", value=f"`{data.get('pe', '—')}`", inline=True)
    embed.add_field(name="ROE", value=f"`{data.get('roe', '—')}%`", inline=True)
    embed.set_footer(text="Powered by TradingView")
    return embed


def create_macro_embed(data: dict) -> discord.Embed:
    embed = discord.Embed(
        title="🌍 Makro-Daten",
        description="Aktuelle Marktindikatoren",
        color=COLORS["amber"],
    )
    embed.add_field(name="VIX", value=f"`{data.get('vix', '—')}`", inline=True)
    embed.add_field(name="Oil", value=f"`${data.get('oil', '—')}`", inline=True)
    embed.add_field(name="Gold", value=f"`${data.get('gold', '—')}`", inline=True)
    embed.add_field(name="USD/CHF", value=f"`{data.get('usdchf', '—')}`", inline=True)
    embed.add_field(name="Inflation", value=f"`{data.get('inflation', '—')}%`", inline=True)
    embed.set_footer(text="Powered by TradingView")
    return embed
