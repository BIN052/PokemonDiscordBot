"""Formatting helpers shared by the bot commands."""
import discord


def display_name(value: str) -> str:
    return value.replace("-", " ").title()


def pokemon_image(data: dict) -> str | None:
    sprites = data.get("sprites", {})
    return (
        sprites.get("other", {}).get("official-artwork", {}).get("front_default")
        or sprites.get("front_default")
    )


def stat_lines(data: dict) -> str:
    return "\n".join(
        f"**{display_name(item['stat']['name'])}:** {item['base_stat']}"
        for item in data.get("stats", [])
    )


def make_pokemon_embed(data: dict) -> discord.Embed:
    name = display_name(data["name"])
    types = ", ".join(display_name(item["type"]["name"]) for item in data["types"])
    abilities = ", ".join(
        display_name(item["ability"]["name"]) for item in data["abilities"]
    )
    embed = discord.Embed(
        title=f"#{data['id']} — {name}",
        description=f"**Type:** {types}\n**Abilities:** {abilities}",
        color=discord.Color.gold(),
    )
    embed.add_field(name="Base Stats", value=stat_lines(data), inline=True)
    embed.add_field(
        name="Height / Weight",
        value=f"{data['height'] / 10:.1f} m / {data['weight'] / 10:.1f} kg",
        inline=True,
    )
    image = pokemon_image(data)
    if image:
        embed.set_thumbnail(url=image)
    embed.set_footer(text="Data provided by PokéAPI")
    return embed


def flatten_evolution_chain(node: dict) -> list[str]:
    """Return every species name in an evolution chain, in order."""
    names = [display_name(node["species"]["name"])]
    for child in node.get("evolves_to", []):
        names.extend(flatten_evolution_chain(child))
    return names
