"""
Forge County  Business Management Bot
Main entry point. Run this file to start the bot.

Usage:
    python bot.py
    """

import discord
from discord.ext import commands
import asyncio
import os

from config import BOT_TOKEN, PREFIX
from database import init_db


intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True


bot = commands.Bot(
      command_prefix=PREFIX,
      intents=intents,
      help_command=None,
      case_insensitive=True,
      activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="over Forge County's commerce"
      ),
)


@bot.event
async def on_ready():
      print("=" * 50)
      print(f"  Forge County Business Bot")
      print(f"  Logged in as {bot.user} (ID: {bot.user.id})")
      print(f"  Servers: {len(bot.guilds)}")
      print(f"  Prefix:  {PREFIX}")
      print("=" * 50)


async def load_extensions():
      cog_files = ["cogs.player", "cogs.admin", "cogs.automation"]
      for cog in cog_files:
                try:
                              await bot.load_extension(cog)
                              print(f"  [OK]  Loaded {cog}")
except Exception as e:
            print(f"  [ERR] Failed to load {cog}: {e}")


async def main():
      init_db()
      print("  [OK]  Database initialised")
      await load_extensions()
      token = BOT_TOKEN
      if token == "YOUR_TOKEN_HERE" or not token:
                print("\n  ERROR: No bot token found!")
                print("  1. Create a .env file with:  DISCORD_BOT_TOKEN=your_token")
                print("  2. Or edit config.py directly.")
                return
            await bot.start(token)


if __name__ == "__main__":
      asyncio.run(main())
