import discord
from discord import app_commands
from discord.ext import commands

from api import get_pokemon, PokeAPIError
from pokemon_utils import make_pokemon_embed


async def setup(bot: commands.Bot):
    @bot.tree.command(name="pokemon", description="Look up a Pokémon by name or Pokédex number.")
    @app_commands.describe(name_or_id="Example: pikachu or 25")
    async def pokemon_command(interaction: discord.Interaction, name_or_id: str):
        await interaction.response.defer()
        try:
            data = await get_pokemon(name_or_id)
            await interaction.followup.send(embed=make_pokemon_embed(data))
        except PokeAPIError as exc:
            await interaction.followup.send(str(exc), ephemeral=True)
