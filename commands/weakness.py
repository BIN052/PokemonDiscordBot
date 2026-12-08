import discord
from discord import app_commands
from discord.ext import commands

from api import get_pokemon, get_type, PokeAPIError
from pokemon_utils import display_name


MULTIPLIERS = (
    ("double_damage_from", 2.0),
    ("half_damage_from", 0.5),
    ("no_damage_from", 0.0),
)


async def calculate_matchups(type_names: list[str]):
    multipliers = {}
    for type_name in type_names:
        type_data = await get_type(type_name)
        relations = type_data["damage_relations"]
        for relation_key, factor in MULTIPLIERS:
            for item in relations[relation_key]:
                name = item["name"]
                multipliers[name] = multipliers.get(name, 1.0) * factor
    return multipliers


async def setup(bot: commands.Bot):
    @bot.tree.command(name="weakness", description="Show a Pokémon's type weaknesses and resistances.")
    @app_commands.describe(name_or_id="Example: charizard or 6")
    async def weakness_command(interaction: discord.Interaction, name_or_id: str):
        await interaction.response.defer()
        try:
            pokemon = await get_pokemon(name_or_id)
            type_names = [item["type"]["name"] for item in pokemon["types"]]
            multipliers = await calculate_matchups(type_names)

            weak = [f"{display_name(k)} (×{v:g})" for k, v in multipliers.items() if v > 1]
            resist = [f"{display_name(k)} (×{v:g})" for k, v in multipliers.items() if 0 < v < 1]
            immune = [display_name(k) for k, v in multipliers.items() if v == 0]

            def section(items):
                return "\n".join(items) if items else "None"

            embed = discord.Embed(
                title=f"{display_name(pokemon['name'])} — Type Matchups",
                color=discord.Color.orange(),
            )
            embed.add_field(name="Weak to", value=section(weak), inline=True)
            embed.add_field(name="Resists", value=section(resist), inline=True)
            embed.add_field(name="Immune to", value=section(immune), inline=True)
            embed.set_footer(text="Data provided by PokéAPI")
            await interaction.followup.send(embed=embed)
        except PokeAPIError as exc:
            await interaction.followup.send(str(exc), ephemeral=True)
