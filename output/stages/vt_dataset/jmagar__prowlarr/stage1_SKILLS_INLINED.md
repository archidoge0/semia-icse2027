---
name: prowlarr
version: 1.0.0
description: Search indexers and manage Prowlarr. Use when the user asks to "search for a torrent", "search indexers", "find a release", "check indexer status", "list indexers", "prowlarr search", "sync indexers", or mentions Prowlarr/indexer management.
---

# Prowlarr Skill

Search across all your indexers and manage Prowlarr via API.

## Setup

Config: `~/.clawdbot/credentials/prowlarr/config.json`

```json
{
  "url": "https://prowlarr.example.com",
  "apiKey": "your-api-key"
}
```

Get your API key from: Prowlarr → Settings → General → Security → API Key

---

## Quick Reference

### Search Releases

```bash
# Basic search across all indexers
./scripts/prowlarr-api.sh search "ubuntu 22.04"

# Search torrents only
./scripts/prowlarr-api.sh search "ubuntu" --torrents

# Search usenet only
./scripts/prowlarr-api.sh search "ubuntu" --usenet

# Search specific categories (2000=Movies, 5000=TV, 3000=Audio, 7000=Books)
./scripts/prowlarr-api.sh search "inception" --category 2000

# TV search with TVDB ID
./scripts/prowlarr-api.sh tv-search --tvdb 71663 --season 1 --episode 1

# Movie search with IMDB ID
./scripts/prowlarr-api.sh movie-search --imdb tt0111161
```

### List Indexers

```bash
# All indexers
./scripts/prowlarr-api.sh indexers

# With status details
./scripts/prowlarr-api.sh indexers --verbose
```

### Indexer Health & Stats

```bash
# Usage stats per indexer
./scripts/prowlarr-api.sh stats

# Test all indexers
./scripts/prowlarr-api.sh test-all

# Test specific indexer
./scripts/prowlarr-api.sh test <indexer-id>
```

### Indexer Management

```bash
# Enable/disable an indexer
./scripts/prowlarr-api.sh enable <indexer-id>
./scripts/prowlarr-api.sh disable <indexer-id>

# Delete an indexer
./scripts/prowlarr-api.sh delete <indexer-id>
```

### App Sync

```bash
# Sync indexers to Sonarr/Radarr/etc
./scripts/prowlarr-api.sh sync

# List connected apps
./scripts/prowlarr-api.sh apps
```

### System

```bash
# System status
./scripts/prowlarr-api.sh status

# Health check
./scripts/prowlarr-api.sh health
```

---

## Search Categories

| ID | Category |
|----|----------|
| 2000 | Movies |
| 5000 | TV |
| 3000 | Audio |
| 7000 | Books |
| 1000 | Console |
| 4000 | PC |
| 6000 | XXX |

Sub-categories: 2010 (Movies/Foreign), 2020 (Movies/Other), 2030 (Movies/SD), 2040 (Movies/HD), 2045 (Movies/UHD), 2050 (Movies/BluRay), 2060 (Movies/3D), 5010 (TV/WEB-DL), 5020 (TV/Foreign), 5030 (TV/SD), 5040 (TV/HD), 5045 (TV/UHD), etc.

---

## Common Use Cases

**"Search for the latest Ubuntu ISO"**
```bash
./scripts/prowlarr-api.sh search "ubuntu 24.04"
```

**"Find Game of Thrones S01E01"**
```bash
./scripts/prowlarr-api.sh tv-search --tvdb 121361 --season 1 --episode 1
```

**"Search for Inception in 4K"**
```bash
./scripts/prowlarr-api.sh search "inception 2160p" --category 2045
```

**"Check if my indexers are healthy"**
```bash
./scripts/prowlarr-api.sh stats
./scripts/prowlarr-api.sh test-all
```

**"Push indexer changes to Sonarr/Radarr"**
```bash
./scripts/prowlarr-api.sh sync
```

## [Additional Markdown]

### README.md

# Prowlarr Skill

Search across all your indexers and manage Prowlarr from Clawdbot.

## What It Does

- **Search releases** across all indexers (torrents + usenet)
- **Filter by type** (torrents-only, usenet-only) or category (Movies, TV, etc.)
- **TV/Movie search** by TVDB, IMDB, or TMDB ID
- **Manage indexers** — enable, disable, test, view stats
- **Sync to apps** — push indexer changes to Sonarr/Radarr

## Setup

### 1. Get Your API Key

1. Open Prowlarr web UI
2. Go to **Settings → General → Security**
3. Copy your **API Key**

### 2. Create Credentials File

```bash
mkdir -p ~/.clawdbot/credentials/prowlarr
cat > ~/.clawdbot/credentials/prowlarr/config.json << 'EOF'
{
  "url": "https://prowlarr.example.com",
  "apiKey": "your-api-key-here"
}
EOF
```

Replace:
- `https://prowlarr.example.com` with your Prowlarr URL
- `your-api-key-here` with your actual API key

### 3. Test It

```bash
./skills/prowlarr/scripts/prowlarr-api.sh status
```

## Usage Examples

### Search for releases

```bash
# Basic search
prowlarr-api.sh search "ubuntu 24.04"

# Torrents only
prowlarr-api.sh search "inception" --torrents

# Usenet only  
prowlarr-api.sh search "inception" --usenet

# Movies category (2000)
prowlarr-api.sh search "inception" --category 2000
```

### TV/Movie search by ID

```bash
# Search by TVDB ID
prowlarr-api.sh tv-search --tvdb 71663 --season 1 --episode 1

# Search by IMDB ID
prowlarr-api.sh movie-search --imdb tt0111161
```

### Indexer management

```bash
# List all indexers
prowlarr-api.sh indexers

# Check indexer stats
prowlarr-api.sh stats

# Test all indexers
prowlarr-api.sh test-all

# Sync to Sonarr/Radarr
prowlarr-api.sh sync
```

## Categories

| ID | Category |
|----|----------|
| 2000 | Movies |
| 5000 | TV |
| 3000 | Audio |
| 7000 | Books |
| 1000 | Console |
| 4000 | PC |

## Environment Variables (Alternative)

Instead of a config file, you can set:

```bash
export PROWLARR_URL="https://prowlarr.example.com"
export PROWLARR_API_KEY="your-api-key"
```

## Troubleshooting

**"Missing URL or API key"**  
→ Check your config file exists at `~/.clawdbot/credentials/prowlarr/config.json`

**Connection refused**  
→ Verify your Prowlarr URL is correct and accessible

**401 Unauthorized**  
→ Your API key is invalid — regenerate it in Prowlarr settings

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jmagar",
  "slug": "prowlarr",
  "displayName": "Prowlarr",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769203129451,
    "commit": "https://github.com/clawdbot/skills/commit/1719e9aa9fd12d06b55dd26ce205b05785ad7557"
  },
  "history": []
}
```

### scripts/prowlarr-api.sh

```shell
#!/bin/bash
# Prowlarr API helper script
# Usage: prowlarr-api.sh <command> [args...]

set -euo pipefail

CONFIG_FILE="${PROWLARR_CONFIG:-$HOME/.clawdbot/credentials/prowlarr/config.json}"

# Load config
if [[ -f "$CONFIG_FILE" ]]; then
    PROWLARR_URL=$(jq -r '.url // empty' "$CONFIG_FILE")
    PROWLARR_API_KEY=$(jq -r '.apiKey // empty' "$CONFIG_FILE")
else
    PROWLARR_URL="${PROWLARR_URL:-}"
    PROWLARR_API_KEY="${PROWLARR_API_KEY:-}"
fi

if [[ -z "$PROWLARR_URL" || -z "$PROWLARR_API_KEY" ]]; then
    echo '{"error": "Missing URL or API key. Set PROWLARR_URL/PROWLARR_API_KEY or create '"$CONFIG_FILE"'"}' >&2
    exit 1
fi

# Remove trailing slash
PROWLARR_URL="${PROWLARR_URL%/}"

# API call helper
api() {
    local method="$1"
    local endpoint="$2"
    shift 2
    
    curl -sS -X "$method" \
        -H "X-Api-Key: ${PROWLARR_API_KEY}" \
        -H "Content-Type: application/json" \
        "$@" \
        "${PROWLARR_URL}/api/v1${endpoint}"
}

usage() {
    cat <<EOF
Prowlarr API CLI

Usage: $(basename "$0") <command> [options]

Search Commands:
  search <query> [options]      Search across indexers
    --torrents                  Torrents only (indexerIds=-2)
    --usenet                    Usenet only (indexerIds=-1)
    --category <id>             Filter by category (2000=Movies, 5000=TV)
    --limit <n>                 Max results
  
  tv-search [options]           Search TV releases
    --tvdb <id>                 TVDB ID
    --season <n>                Season number
    --episode <n>               Episode number
  
  movie-search [options]        Search movie releases
    --imdb <id>                 IMDB ID (e.g., tt0111161)
    --tmdb <id>                 TMDB ID

Indexer Commands:
  indexers [--verbose]          List all indexers
  stats                         Indexer usage statistics
  test <id>                     Test specific indexer
  test-all                      Test all indexers
  enable <id>                   Enable an indexer
  disable <id>                  Disable an indexer
  delete <id>                   Delete an indexer

App Sync:
  apps                          List connected applications
  sync                          Sync indexers to apps (Sonarr/Radarr)

System:
  status                        System status
  health                        Health check

Examples:
  $(basename "$0") search "ubuntu 22.04"
  $(basename "$0") search "inception" --category 2000 --torrents
  $(basename "$0") tv-search --tvdb 71663 --season 1 --episode 1
  $(basename "$0") movie-search --imdb tt0111161
  $(basename "$0") stats
EOF
}

cmd_search() {
    local query=""
    local type="search"
    local indexer_ids=""
    local categories=""
    local limit=""
    
    # First positional arg is the query
    if [[ $# -gt 0 && ! "$1" =~ ^-- ]]; then
        query="$1"
        shift
    fi
    
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --torrents) indexer_ids="-2"; shift ;;
            --usenet) indexer_ids="-1"; shift ;;
            --category|-c) categories="$2"; shift 2 ;;
            --limit|-l) limit="$2"; shift 2 ;;
            --type|-t) type="$2"; shift 2 ;;
            *) 
                if [[ -z "$query" ]]; then
                    query="$1"
                fi
                shift 
                ;;
        esac
    done
    
    if [[ -z "$query" ]]; then
        echo '{"error": "Query required"}' >&2
        exit 1
    fi
    
    local params="query=$(jq -rn --arg q "$query" '$q | @uri')"
    params+="&type=$type"
    [[ -n "$indexer_ids" ]] && params+="&indexerIds=$indexer_ids"
    [[ -n "$categories" ]] && params+="&categories=$categories"
    [[ -n "$limit" ]] && params+="&limit=$limit"
    
    api GET "/search?$params" | jq '[.[] | {
        title: .title,
        indexer: .indexer,
        size: (.size | . / 1048576 | floor | tostring + " MB"),
        seeders: .seeders,
        leechers: .leechers,
        age: .age,
        downloadUrl: .downloadUrl,
        infoUrl: .infoUrl
    }]'
}

cmd_tv_search() {
    local tvdb="" season="" episode=""
    
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --tvdb) tvdb="$2"; shift 2 ;;
            --season|-s) season="$2"; shift 2 ;;
            --episode|-e) episode="$2"; shift 2 ;;
            *) shift ;;
        esac
    done
    
    local query=""
    [[ -n "$tvdb" ]] && query+="{TvdbId:$tvdb} "
    [[ -n "$season" ]] && query+="{Season:$season} "
    [[ -n "$episode" ]] && query+="{Episode:$episode}"
    
    if [[ -z "$query" ]]; then
        echo '{"error": "At least --tvdb required"}' >&2
        exit 1
    fi
    
    local encoded_query
    encoded_query=$(jq -rn --arg q "$query" '$q | @uri')
    
    api GET "/search?query=$encoded_query&type=tvsearch" | jq '[.[] | {
        title: .title,
        indexer: .indexer,
        size: (.size | . / 1048576 | floor | tostring + " MB"),
        seeders: .seeders,
        age: .age,
        downloadUrl: .downloadUrl
    }]'
}

cmd_movie_search() {
    local imdb="" tmdb=""
    
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --imdb) imdb="$2"; shift 2 ;;
            --tmdb) tmdb="$2"; shift 2 ;;
            *) shift ;;
        esac
    done
    
    local query=""
    [[ -n "$imdb" ]] && query+="{ImdbId:$imdb}"
    [[ -n "$tmdb" ]] && query+="{TmdbId:$tmdb}"
    
    if [[ -z "$query" ]]; then
        echo '{"error": "At least --imdb or --tmdb required"}' >&2
        exit 1
    fi
    
    local encoded_query
    encoded_query=$(jq -rn --arg q "$query" '$q | @uri')
    
    api GET "/search?query=$encoded_query&type=moviesearch" | jq '[.[] | {
        title: .title,
        indexer: .indexer,
        size: (.size | . / 1048576 | floor | tostring + " MB"),
        seeders: .seeders,
        age: .age,
        downloadUrl: .downloadUrl
    }]'
}

cmd_indexers() {
    local verbose=false
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --verbose|-v) verbose=true; shift ;;
            *) shift ;;
        esac
    done
    
    if [[ "$verbose" == "true" ]]; then
        api GET "/indexer"
    else
        api GET "/indexer" | jq '[.[] | {
            id: .id,
            name: .name,
            protocol: .protocol,
            enabled: .enable,
            priority: .priority
        }]'
    fi
}

cmd_stats() {
    api GET "/indexerstats" | jq '.indexers | [.[] | {
        name: .indexerName,
        queries: .numberOfQueries,
        grabs: .numberOfGrabs,
        failures: .numberOfFailedQueries,
        avgResponseTime: .averageResponseTime
    }]'
}

cmd_test() {
    local id="$1"
    local indexer
    indexer=$(api GET "/indexer/$id")
    api POST "/indexer/test" -d "$indexer"
    echo '{"status": "ok", "indexer": "'"$id"'", "tested": true}'
}

cmd_test_all() {
    api POST "/indexer/testall"
    echo '{"status": "ok", "message": "Testing all indexers"}'
}

cmd_enable() {
    local id="$1"
    local indexer
    indexer=$(api GET "/indexer/$id" | jq '.enable = true')
    api PUT "/indexer/$id" -d "$indexer" > /dev/null
    echo '{"status": "ok", "indexer": "'"$id"'", "enabled": true}'
}

cmd_disable() {
    local id="$1"
    local indexer
    indexer=$(api GET "/indexer/$id" | jq '.enable = false')
    api PUT "/indexer/$id" -d "$indexer" > /dev/null
    echo '{"status": "ok", "indexer": "'"$id"'", "enabled": false}'
}

cmd_delete() {
    local id="$1"
    api DELETE "/indexer/$id"
    echo '{"status": "ok", "indexer": "'"$id"'", "deleted": true}'
}

cmd_apps() {
    api GET "/applications" | jq '[.[] | {
        id: .id,
        name: .name,
        syncLevel: .syncLevel,
        implementation: .implementation
    }]'
}

cmd_sync() {
    api POST "/command" -d '{"name": "ApplicationIndexerSync"}'
    echo '{"status": "ok", "message": "Syncing indexers to applications"}'
}

cmd_status() {
    api GET "/system/status"
}

cmd_health() {
    api GET "/health" | jq '[.[] | {
        source: .source,
        type: .type,
        message: .message
    }]'
}

# Main dispatch
case "${1:-}" in
    search) shift; cmd_search "$@" ;;
    tv-search) shift; cmd_tv_search "$@" ;;
    movie-search) shift; cmd_movie_search "$@" ;;
    indexers) shift; cmd_indexers "$@" ;;
    stats) shift; cmd_stats "$@" ;;
    test) shift; cmd_test "$@" ;;
    test-all) shift; cmd_test_all "$@" ;;
    enable) shift; cmd_enable "$@" ;;
    disable) shift; cmd_disable "$@" ;;
    delete) shift; cmd_delete "$@" ;;
    apps) shift; cmd_apps "$@" ;;
    sync) shift; cmd_sync "$@" ;;
    status) shift; cmd_status "$@" ;;
    health) shift; cmd_health "$@" ;;
    -h|--help|help|"") usage ;;
    *) echo "Unknown command: $1" >&2; usage; exit 1 ;;
esac
```

