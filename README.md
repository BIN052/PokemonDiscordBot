# Pokémon Information Discord Bot

A beginner-friendly Discord bot built with Python, `discord.py`, and the public [PokéAPI](https://pokeapi.co/).

## Features

- `/pokemon name_or_id` — show Pokédex number, types, abilities, base stats, height, weight, and artwork.
- `/evolution name_or_id` — show the Pokémon's evolution family.
- `/weakness name_or_id` — show type weaknesses, resistances, and immunities.
- `/randompokemon` — show a random Pokémon.

## 1. Requirements

- Python 3.10 or newer
- A Discord account and a bot application in the Discord Developer Portal
- VS Code (recommended)

## 2. Install dependencies

Open a terminal in this project folder:

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

If PowerShell blocks activation, run this once in the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

## 3. Create and configure your Discord bot

1. Open https://discord.com/developers/applications
2. Create an application and open its **Bot** page.
3. Add a bot if one has not been created.
4. Reset/copy the bot token. Keep it private.
5. In the project folder, make a copy of `.env.example` and name it `.env`.
6. Paste your token after `DISCORD_TOKEN=`.
7. Optional: paste your test server ID after `GUILD_ID=` for faster slash-command updates.

When creating an invite link, select the `bot` and `applications.commands` scopes. Give it the permissions it needs to send messages and embed links. Do not share your token with anyone.

## 4. Run the bot

```powershell
py main.py
```

Keep the terminal open while testing. In your Discord server, try:

```text
/pokemon pikachu
/evolution eevee
/weakness charizard
/randompokemon
```

Global slash commands can take a while to appear. For development, setting `GUILD_ID` to your test server ID makes commands sync to that server.

## Project structure

```text
PokemonDiscordBot/
├── main.py
├── api.py
├── pokemon_utils.py
├── config.py                 # Optional future configuration module
├── commands/
│   ├── __init__.py
│   ├── info.py
│   ├── evolution.py
│   ├── weakness.py
│   └── random_pokemon.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Notes and current limitations

- PokéAPI is a public service. The bot needs an internet connection.
- The random command currently selects a National Pokédex ID from 1 to 1025; availability can change as the API adds data.
- Evolution output lists the family in chain order. Branching evolution families are shown as a simple ordered list, not a full branching diagram.
- This is a starter project. Add more validation, caching, tests, and logging as you develop it.

## Troubleshooting

- **`DISCORD_TOKEN is missing`**: make sure the file is named `.env` (not `.env.example`) and contains your token.
- **Slash commands do not appear**: confirm the bot was invited with `applications.commands`; set `GUILD_ID` to your test server ID and restart.
- **`PrivilegedIntentsRequired`**: this project uses only default intents; do not enable privileged intents unless you add a feature that needs them.
- **Pokémon not found**: use an English Pokémon name (for example, `pikachu`) or its Pokédex number.
- **Connection error**: check your internet connection and try again later.

## Data source

Pokémon data is retrieved from https://pokeapi.co/.
