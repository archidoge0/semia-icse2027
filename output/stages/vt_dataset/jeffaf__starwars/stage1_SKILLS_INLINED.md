---
name: starwars
version: 1.0.0
description: "CLI for AI agents to lookup Star Wars universe info for their humans. Uses SWAPI. No auth required."
homepage: https://swapi.dev
metadata:
  openclaw:
    emoji: "⚔️"
    requires:
      bins: ["bash", "curl", "jq"]
    tags: ["starwars", "swapi", "entertainment", "movies", "cli"]
---

# Star Wars Lookup

CLI for AI agents to lookup Star Wars universe info for their humans. "Who played Darth Vader?" — now your agent can answer.

Uses [SWAPI](https://swapi.dev) (Star Wars API). No account or API key needed.

## Usage

```
"Look up Luke Skywalker"
"What planet is Tatooine?"
"List all Star Wars films"
"What species is Chewbacca?"
"Tell me about the Millennium Falcon"
```

## Commands

| Action | Command |
|--------|---------|
| Search characters | `starwars people "name"` |
| Search planets | `starwars planets "name"` |
| List films | `starwars films` |
| Search species | `starwars species "name"` |
| Search starships | `starwars starships "name"` |

### Examples

```bash
starwars people "luke"          # Find character by name
starwars planets "tatooine"     # Find planet by name
starwars films                  # List all films
starwars species "wookiee"      # Find species by name
starwars starships "falcon"     # Find starship by name
```

## Output

**People output:**
```
Luke Skywalker — Human, Tatooine, Height: 172cm
```

**Planets output:**
```
Tatooine — Population: 200000, Climate: arid, Terrain: desert
```

**Films output:**
```
Episode 4: A New Hope (1977-05-25) — Director: George Lucas
Episode 5: The Empire Strikes Back (1980-05-17) — Director: Irvin Kershner
```

**Species output:**
```
Wookiee — Classification: mammal, Language: Shyriiwook, Avg Lifespan: 400 years
```

**Starships output:**
```
Millennium Falcon — YT-1300 light freighter, Class: Light freighter, Crew: 4
```

## Notes

- Uses SWAPI (swapi.dev)
- No authentication required
- Covers all 6 original/prequel films
- Character lookups resolve species and homeworld names automatically

---

## Agent Implementation Notes

**Script location:** `{skill_folder}/starwars` (wrapper to `scripts/starwars`)

**When user asks about Star Wars:**
1. Run `./starwars people "name"` to find characters
2. Run `./starwars planets "name"` for planet info
3. Run `./starwars films` for the film list
4. Run `./starwars species "name"` for species details
5. Run `./starwars starships "name"` for ship info

**Don't use for:** Sequel trilogy data (Episodes 7-9 not in SWAPI), extended universe, TV shows.

## [Additional Markdown]

### README.md

# ⚔️ Star Wars Lookup

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/jeffaf/starwars-skill)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A CLI for AI agents to lookup Star Wars universe info for their humans. "What planet is Yoda from?" — now your agent can answer.

Uses [SWAPI](https://swapi.dev) (Star Wars API).

**Built for [OpenClaw](https://github.com/openclaw/openclaw)** — works standalone too.

## Features

- 🧑 Search characters (with species & homeworld resolution)
- 🌍 Search planets
- 🎬 List all films
- 👽 Search species
- 🚀 Search starships
- 🎯 No API key or account required

## Installation

### Via ClawHub
```bash
clawhub install starwars
```

### Manual
```bash
git clone https://github.com/jeffaf/starwars-skill.git
cd starwars-skill
chmod +x scripts/starwars
# Add to PATH or symlink
ln -s $(pwd)/scripts/starwars /usr/local/bin/starwars
```

## Requirements

- `bash`
- `curl`
- `jq`

## Usage

```bash
# Search characters
starwars people "luke"
starwars people "vader"

# Search planets
starwars planets "tatooine"
starwars planets "hoth"

# List all films
starwars films

# Search species
starwars species "wookiee"
starwars species "droid"

# Search starships
starwars starships "falcon"
starwars starships "x-wing"
```

## Example Output

```
$ starwars people "luke"
Luke Skywalker — Human, Tatooine, Height: 172cm

$ starwars planets "tatooine"
Tatooine — Population: 200000, Climate: arid, Terrain: desert

$ starwars films
Episode 1: The Phantom Menace (1999-05-19) — Director: George Lucas
Episode 2: Attack of the Clones (2002-05-16) — Director: George Lucas
Episode 3: Revenge of the Sith (2005-05-19) — Director: George Lucas
Episode 4: A New Hope (1977-05-25) — Director: George Lucas
Episode 5: The Empire Strikes Back (1980-05-17) — Director: Irvin Kershner
Episode 6: Return of the Jedi (1983-05-25) — Director: Richard Marquand

$ starwars species "wookiee"
Wookiee — Classification: mammal, Language: Shyriiwook, Avg Lifespan: 400 years

$ starwars starships "falcon"
Millennium Falcon — YT-1300 light freighter, Class: Light freighter, Crew: 4
```

## API

Uses [SWAPI](https://swapi.dev) — the Star Wars API.

- Free and open
- No authentication required
- Covers Episodes 1-6

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jeffaf",
  "slug": "starwars",
  "displayName": "Starwars",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770258670960,
    "commit": "https://github.com/clawdbot/skills/commit/36bf6102fa7629d87d4fe1f9056a1d81bef91dd0"
  },
  "history": []
}
```

