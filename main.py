import os
import logging
import discord
from discord.ext import commands
from dotenv import load_dotenv

from commands.info import setup as setup_info
from commands.evolution import setup as setup_evolution
from commands.weakness import setup as setup_weakness
from commands.random_pokemon import setup as setup_random

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("GUILD_ID")  # Optional: faster command sync while developing

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("pokemon_bot")


class PokemonBot(commands.Bot):
    async def setup_hook(self):
        await setup_info(self)
        await setup_evolution(self)
        await setup_weakness(self)
        await setup_random(self)

        if GUILD_ID:
            guild = discord.Object(id=int(GUILD_ID))
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
            logger.info("Slash commands synced to test server %s", GUILD_ID)
        else:
            await self.tree.sync()
            logger.info("Global slash commands synced (may take time to appear).")


intents = discord.Intents.default()
bot = PokemonBot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    logger.info("Logged in as %s (ID: %s)", bot.user, bot.user.id)


if __name__ == "__main__":
    if not TOKEN:
        raise RuntimeError(
            "DISCORD_TOKEN is missing. Copy .env.example to .env and add your bot token."
        )
    bot.run(TOKEN)
