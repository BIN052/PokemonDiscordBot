import random
import discord
from discord import app_commands
from discord.ext import commands

from api import get_pokemon, PokeAPIError
from pokemon_utils import make_pokemon_embed


async def setup(bot: commands.Bot):
    @bot.tree.command(name="randompokemon", description="Discover a random Pokémon.")
    async def random_pokemon_command(interaction: discord.Interaction):
        await interaction.response.defer()
        try:
            # National Pokédex currently has more than 1,000 entries.
            data = await get_pokemon(str(random.randint(1, 1025)))
            await interaction.followup.send(embed=make_pokemon_embed(data))
        except PokeAPIError as exc:
            await interaction.followup.send(str(exc), ephemeral=True)
