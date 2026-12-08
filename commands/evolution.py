import discord
from discord import app_commands
from discord.ext import commands

from api import get_species, get_evolution_chain, PokeAPIError
from pokemon_utils import flatten_evolution_chain, display_name


async def setup(bot: commands.Bot):
    @bot.tree.command(name="evolution", description="Show a Pokémon's evolution family.")
    @app_commands.describe(name_or_id="Example: eevee or 133")
    async def evolution_command(interaction: discord.Interaction, name_or_id: str):
        await interaction.response.defer()
        try:
            species = await get_species(name_or_id)
            chain_data = await get_evolution_chain(species["evolution_chain"]["url"])
            names = flatten_evolution_chain(chain_data["chain"])
            requested = display_name(species["name"])
            result = " → ".join(names)
            if requested not in names:
                result += f"\n\nRequested Pokémon: **{requested}**"
            embed = discord.Embed(
                title=f"{requested} — Evolution Family",
                description=result,
                color=discord.Color.green(),
            )
            embed.set_footer(text="Data provided by PokéAPI")
            await interaction.followup.send(embed=embed)
        except PokeAPIError as exc:
            await interaction.followup.send(str(exc), ephemeral=True)
