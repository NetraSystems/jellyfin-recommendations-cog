import discord
from discord.ext import commands
import asyncio

# Intents definieren
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

async def load_extensions():
    # 'meincog' ist der Dateiname ohne .py
    await bot.load_extension("meincog")

async def main():
    async with bot:
        await load_extensions()
        await bot.start("DEIN_TOKEN_HIER")

if __name__ == "__main__":
    asyncio.run(main())