---
name: anime
version: 1.0.1
description: "CLI for AI agents to search and lookup anime info for their humans. Uses Jikan (unofficial MyAnimeList API). No auth required."
homepage: https://jikan.moe
metadata:
  openclaw:
    emoji: "🎌"
    requires:
      bins: ["bash", "curl", "jq"]
    tags: ["anime", "myanimelist", "jikan", "entertainment", "cli"]
---

# Anime Lookup

CLI for AI agents to search and lookup anime for their humans. "What's that anime about the elf mage?" — now your agent can answer.

Uses Jikan (unofficial MyAnimeList API). No account or API key needed.

## Usage

```
"Search for anime called Frieren"
"What's the top anime right now?"
"What anime is airing this season?"
"Tell me about anime ID 52991"
```

## Commands

| Action | Command |
|--------|---------|
| Search | `anime search "query"` |
| Get details | `anime info <mal_id>` |
| Current season | `anime season` |
| Top ranked | `anime top [limit]` |
| Upcoming | `anime upcoming [limit]` |
| Specific season | `anime season <year> <season>` |

### Examples

```bash
anime search "one punch man"      # Find anime by title
anime info 30276                  # Get full details by MAL ID
anime top 10                      # Top 10 anime
anime season                      # Currently airing
anime season 2024 fall            # Fall 2024 season
anime upcoming 5                  # Next 5 upcoming anime
```

## Output

**Search/list output:**
```
[52991] Sousou no Frieren — 28 eps, Finished Airing, ⭐ 9.28
```

**Info output:**
```
🎬 Sousou no Frieren
   English: Frieren: Beyond Journey's End
   MAL ID: 52991 | Score: 9.28 | Rank: #1
   Episodes: 28 | Status: Finished Airing
   Genres: Adventure, Drama, Fantasy
   Studios: Madhouse

📖 Synopsis:
[Full synopsis text]

🎥 Trailer: [YouTube URL if available]
```

## Notes

- Uses Jikan v4 API (api.jikan.moe)
- Rate limit: 3 req/sec, 60 req/min
- No authentication required
- MAL ID is the MyAnimeList database ID
- Seasons: winter, spring, summer, fall

---

## Agent Implementation Notes

**Script location:** `{skill_folder}/anime` (symlink to `scripts/anime`)

**When user asks about anime:**
1. Run `./anime search "title"` to find MAL ID
2. Run `./anime info <id>` for full details
3. Run `./anime season` or `./anime top` for recommendations

**Don't use for:** Non-anime media (manga, movies unless anime films).

## [Additional Markdown]

### README.md

# 🎌 Anime Lookup

[![Version](https://img.shields.io/badge/version-1.0.1-blue.svg)](https://github.com/jeffaf/anime-skill)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A CLI for AI agents to search and lookup anime for their humans. "What's that anime about the elf mage?" — now your agent can answer.

Uses [Jikan](https://jikan.moe) (unofficial MyAnimeList API).

**Built for [OpenClaw](https://github.com/openclaw/openclaw)** — works standalone too.

## Features

- 🔍 Search anime by title
- 📊 Get detailed info (synopsis, score, episodes, genres, studios)
- 📺 Browse current season
- 🏆 View top ranked anime
- 📅 Check upcoming releases
- 🎯 No API key or account required

## Installation

### Via ClawHub
```bash
clawhub install anime
```

### Manual
```bash
git clone https://github.com/jeffaf/anime-skill.git
cd anime-skill
chmod +x scripts/anime
# Add to PATH or symlink
ln -s $(pwd)/scripts/anime /usr/local/bin/anime
```

## Requirements

- `bash`
- `curl`
- `jq`

## Usage

```bash
# Search
anime search "frieren"
anime search "one punch man"

# Get details by MAL ID
anime info 52991

# Current season
anime season

# Top anime
anime top 10

# Upcoming
anime upcoming

# Specific season
anime season 2024 fall
```

## Example Output

```
$ anime search "frieren"
[52991] Sousou no Frieren — 28 eps, Finished Airing, ⭐ 9.28
[59978] Sousou no Frieren 2nd Season — 10 eps, Currently Airing, ⭐ 9.25

$ anime info 52991
🎬 Sousou no Frieren
   English: Frieren: Beyond Journey's End
   MAL ID: 52991 | Score: 9.28 | Rank: #1
   Episodes: 28 | Status: Finished Airing
   Aired: Sep 29, 2023 to Mar 22, 2024
   Genres: Adventure, Drama, Fantasy
   Studios: Madhouse

📖 Synopsis:
During their decade-long quest to defeat the Demon King...
```

## API

Uses [Jikan v4](https://docs.api.jikan.moe/) — an open, free MyAnimeList API.

- Rate limit: 3 requests/second
- No authentication required
- Data sourced from MyAnimeList

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jeffaf",
  "slug": "anime",
  "displayName": "Anime",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770257637279,
    "commit": "https://github.com/clawdbot/skills/commit/e46dc6d4faea0686e7ae80d1354ddf3fef2f7209"
  },
  "history": []
}
```

