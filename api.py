"""Small asynchronous client for the public PokéAPI."""
import aiohttp

BASE_URL = "https://pokeapi.co/api/v2"
TIMEOUT = aiohttp.ClientTimeout(total=20)


class PokeAPIError(Exception):
    """Raised when PokéAPI cannot return the requested data."""


async def get_json(path: str):
    url = path if path.startswith("http") else f"{BASE_URL}/{path.lstrip('/')}"
    try:
        async with aiohttp.ClientSession(timeout=TIMEOUT) as session:
            async with session.get(url) as response:
                if response.status == 404:
                    raise PokeAPIError("I couldn't find that Pokémon.")
                if response.status != 200:
                    raise PokeAPIError(f"PokéAPI returned HTTP {response.status}.")
                return await response.json()
    except aiohttp.ClientError as exc:
        raise PokeAPIError("I couldn't connect to PokéAPI. Please try again.") from exc


async def get_pokemon(name_or_id: str):
    return await get_json(f"pokemon/{name_or_id.lower().strip()}")


async def get_species(name_or_id: str):
    return await get_json(f"pokemon-species/{name_or_id.lower().strip()}")


async def get_type(type_name: str):
    return await get_json(f"type/{type_name.lower().strip()}")


async def get_evolution_chain(url: str):
    return await get_json(url)
