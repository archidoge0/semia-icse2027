---
name: clawarr-suite
description: >
  Comprehensive management for self-hosted media stacks (Sonarr, Radarr, Lidarr, Readarr,
  Prowlarr, Bazarr, Overseerr, Plex, Tautulli, SABnzbd, Recyclarr, Unpackerr, Notifiarr,
  Maintainerr, Kometa, FlareSolverr). Deep library exploration, analytics, dashboard generation,
  content management, request handling, subtitle management, indexer control, download monitoring,
  quality profile sync, library cleanup automation, notification routing, collection/overlay
  management, and media tracker integration (Trakt, Letterboxd, Simkl).
homepage: https://github.com/omiron33/clawarr-suite
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["bash", "curl", "jq", "bc", "sed"] },
        "security":
          {
            "networkScope": "local-lan-and-user-configured-hosts",
            "secretsPolicy": "api keys loaded from env/user config only; never hardcoded",
            "destructiveActions": "none by default; explicit command required for delete/remove actions"
          },
        "capabilities":
          [
            "arr-api-management",
            "docker-service-observability",
            "dashboard-generation",
            "media-tracker-sync"
          ]
      }
  }
---

# ClawARR Suite

Unified deep-integration control for self-hosted media automation stacks. This skill provides comprehensive agent-executable operations across the entire *arr ecosystem with rich analytics, dashboard generation, and advanced library exploration.

## Security & Scanner Clarity

- Local-first operations: all API calls target user-provided local hosts (typically LAN/NAS).
- No embedded secrets: API keys/tokens are sourced from environment variables or user-owned config files.
- No telemetry/exfiltration paths: scripts do not transmit credentials or library data to third-party endpoints.
- Destructive behavior is opt-in: delete/remove actions require explicit command invocation by the user/agent.
- Setup logic avoids dynamic `eval` and uses explicit variable mapping for scanner-friendly shell behavior.

## Quick Start

**First time setup (recommended):**
```bash
scripts/setup.sh <host-ip-or-hostname>
```
Discovers services, grabs API keys, verifies connections, and outputs your config.

**Common operations:**
```bash
scripts/status.sh              # Health check all services
scripts/library.sh stats all   # Library statistics
scripts/analytics.sh activity  # Current Plex streams
scripts/dashboard.sh           # Generate HTML dashboard
scripts/manage.sh wanted all   # Show missing content
scripts/requests.sh list       # Overseerr requests
```

## Scripts Overview

### Core Operations
- **`setup.sh`** — Guided setup wizard with auto-discovery
- **`discover.sh`** — Scan host for *arr services
- **`status.sh`** — Health check all configured services
- **`diagnose.sh`** — Automated troubleshooting

### Library Exploration (`library.sh`)
Deep statistics and exploration for Radarr/Sonarr/Lidarr:
```bash
library.sh stats [app]          # Overall library stats
library.sh quality [app]        # Quality profile breakdown
library.sh missing [app]        # Missing/wanted content
library.sh unmonitored [app]    # Unmonitored items
library.sh recent [app] [days]  # Recently added (default: 7)
library.sh genres [app]         # Genre distribution
library.sh years [app]          # Year distribution
library.sh studios [app]        # Studio/network breakdown
library.sh nofiles [app]        # Monitored but no files
library.sh disk [app]           # Disk usage by root folder
```

### Analytics (`analytics.sh`)
Rich viewing analytics from Tautulli/Plex:
```bash
analytics.sh activity                 # Currently watching
analytics.sh history [count]          # Watch history
analytics.sh most-watched [period]    # Most watched (week/month/year)
analytics.sh popular-genres [period]  # Popular genres
analytics.sh peak-hours               # Peak watching hours
analytics.sh user-stats [user]        # User activity
analytics.sh library-stats            # Plex library stats
analytics.sh recent-added [count]     # Recently added to Plex
analytics.sh play-totals              # Total play statistics
```

### Content Management (`manage.sh`)
Add, remove, and manage content:
```bash
manage.sh add-movie "<title>" [quality] [root]
manage.sh add-series "<title>" [quality] [root]
manage.sh remove <app> <id>
manage.sh wanted [app]
manage.sh calendar [app] [days]
manage.sh history [app] [count]
manage.sh rename <app> <id>
manage.sh refresh <app> [id]
```

### Request Management (`requests.sh`)
Overseerr request handling:
```bash
requests.sh list [pending|approved|available|all]
requests.sh approve <id>
requests.sh deny <id> [reason]
requests.sh info <id>
requests.sh stats
```

### Subtitle Management (`subtitles.sh`)
Bazarr operations:
```bash
subtitles.sh wanted
subtitles.sh history [count]
subtitles.sh search <series|movie> <id>
subtitles.sh languages
```

### Indexer Management (`indexers.sh`)
Prowlarr operations:
```bash
indexers.sh list
indexers.sh test [id]
indexers.sh stats
```

### Download Client (`downloads.sh`)
SABnzbd operations:
```bash
downloads.sh active
downloads.sh speed
downloads.sh history [count]
downloads.sh pause
downloads.sh resume
downloads.sh queue
```

### Dashboard Generation (`dashboard.sh`)
Generate self-contained HTML dashboard:
```bash
dashboard.sh [output_file]
```
Creates beautiful dark-themed dashboard with:
- System health
- Download activity
- Library statistics
- Recent activity
- Viewing analytics
- Disk usage

Output defaults to `clawarr-dashboard.html` (open in any browser).

### Media Tracker Integration (`trakt.sh`, `trackers.sh`, `letterboxd.sh`, `simkl.sh`)

Track and sync what you watch across services like Trakt.tv, Letterboxd, Simkl, and more.

**Unified Interface (`trackers.sh`):**
```bash
trackers.sh setup              # Interactive setup wizard
trackers.sh status             # Show configured trackers
trackers.sh sync plex trakt    # Sync Plex → Trakt
trackers.sh export trakt json  # Export watch history
trackers.sh import letterboxd file.csv
trackers.sh compare trakt simkl
```

**Trakt.tv Integration (`trakt.sh`):**

*Authentication:*
```bash
trakt.sh auth                  # Device code OAuth flow
trakt.sh auth-status           # Check authentication
```

*Profile & Stats:*
```bash
trakt.sh profile [username]    # Show profile
trakt.sh stats [username]      # Detailed statistics
```

*Watching & History:*
```bash
trakt.sh watching              # Currently watching
trakt.sh history [movies|shows|episodes] [limit]
trakt.sh sync-history export file.json
trakt.sh sync-history import file.json
```

*Scrobbling:*
```bash
trakt.sh scrobble start movie 12345
trakt.sh scrobble stop movie 12345 100
trakt.sh checkin movie "Inception"
```

*Lists & Collections:*
```bash
trakt.sh watchlist [movies|shows]
trakt.sh watchlist-add movie "Dune Part Two"
trakt.sh collection movies
trakt.sh collection-add movie 12345
trakt.sh lists                 # Custom lists
trakt.sh list-items my-favorites
```

*Ratings:*
```bash
trakt.sh ratings movies 8      # Movies rated 8+
trakt.sh rate movie "Inception" 10
```

*Discovery:*
```bash
trakt.sh recommendations movies
trakt.sh trending shows
trakt.sh popular movies
trakt.sh calendar all 7        # Next 7 days
```

*Search:*
```bash
trakt.sh search "Breaking Bad" show
```

*Sync:*
```bash
trakt.sh sync-plex             # Sync Plex watch history to Trakt
```

**Letterboxd Integration (`letterboxd.sh`):**
```bash
letterboxd.sh export           # Export from Plex as Letterboxd CSV
letterboxd.sh import diary.csv # Import Letterboxd diary
letterboxd.sh profile username # View public profile
letterboxd.sh diary username 2024
```

**Simkl Integration (`simkl.sh`):**
```bash
simkl.sh auth                  # OAuth authentication
simkl.sh profile               # Show profile
simkl.sh stats                 # Viewing statistics
simkl.sh history movies        # Watch history
simkl.sh watchlist all         # View watchlist
simkl.sh sync                  # Sync with Plex
```

### Traktarr & Retraktarr Integration

Automate content discovery and library syncing with Trakt lists.

**Traktarr (Trakt → Radarr/Sonarr):**
```bash
# Status and configuration
trakt.sh traktarr-status       # Check if installed
trakt.sh traktarr-config       # Configure Traktarr

# Add content from Trakt lists
trakt.sh traktarr-add movies trending 10
trakt.sh traktarr-add movies anticipated 15
trakt.sh traktarr-add movies popular 5
trakt.sh traktarr-add shows trending 5
trakt.sh traktarr-add movies watchlist 50
```

**Retraktarr (Radarr/Sonarr → Trakt):**
```bash
# Status and configuration
trakt.sh retraktarr-status     # Check if installed
trakt.sh retraktarr-config     # Configure Retraktarr

# Sync library to Trakt lists
trakt.sh retraktarr-sync all   # Sync movies and shows
trakt.sh retraktarr-sync movies
trakt.sh retraktarr-sync shows
```

**Installation via Setup Wizard:**
```bash
trackers.sh setup
# Choose option 5 for Traktarr
# Choose option 6 for Retraktarr
# Offers to install via pip if not found
```

**What They Do:**
- **Traktarr:** Automatically adds content from Trakt lists (trending, anticipated, watchlist, custom) to Radarr/Sonarr for download
- **Retraktarr:** Syncs your Radarr/Sonarr library back to Trakt as public/private lists

See `references/traktarr-retraktarr.md` for complete setup, cron scheduling, and usage patterns.

### Prowlarr Indexer Management (`prowlarr.sh`)
Centralized indexer management across all *arr apps:
```bash
prowlarr.sh indexers              # List all indexers
prowlarr.sh test [id]             # Test indexer(s)
prowlarr.sh stats                 # Indexer & app sync statistics
prowlarr.sh search <query> [type] # Search across all indexers (type: movie|tv|audio|book)
prowlarr.sh apps                  # List sync targets (Sonarr/Radarr/etc)
prowlarr.sh add-app <type> <url> <key>  # Add app sync target
prowlarr.sh sync                  # Trigger sync to all apps
prowlarr.sh status                # Health check
prowlarr.sh logs [count]          # Recent logs
```

### Recyclarr Quality Profiles (`recyclarr.sh`)
Sync TRaSH Guides quality profiles to Sonarr/Radarr:
```bash
recyclarr.sh status               # Check status & config
recyclarr.sh sync [instance]      # Sync profiles (all or specific)
recyclarr.sh diff [instance]      # Preview changes without applying
recyclarr.sh profiles             # List available TRaSH profiles
recyclarr.sh qualities [app]      # List quality definitions
recyclarr.sh config               # Show current config
recyclarr.sh create-config        # Generate config template
recyclarr.sh logs [count]         # View recent logs
```

### Maintainerr Library Cleanup (`maintainerr.sh`)
Automated library cleanup based on rules:
```bash
maintainerr.sh status             # Check status
maintainerr.sh rules              # List cleanup rules
maintainerr.sh collections        # List managed collections
maintainerr.sh run [rule_id]      # Trigger rules (all or specific)
maintainerr.sh media <rule_id>    # Show media matched by a rule
maintainerr.sh exclude <media_id> <rule_id>  # Exclude media from rule
maintainerr.sh logs               # View activity log
```

### Notifiarr Notifications (`notifiarr.sh`)
Unified notification management across *arr services:
```bash
notifiarr.sh status               # Check status & integrations
notifiarr.sh triggers             # List notification triggers
notifiarr.sh services             # Show connected services
notifiarr.sh test [channel]       # Send test notification
notifiarr.sh config               # Configuration summary
notifiarr.sh logs                 # Recent notification log
```

### Kometa Collection Manager (`kometa.sh`)
Plex collection, overlay, and metadata automation:
```bash
kometa.sh status                  # Check container status
kometa.sh run [library]           # Run Kometa (all or specific library)
kometa.sh collections             # Show Plex collections
kometa.sh overlays                # Check overlay config
kometa.sh config                  # Show Kometa config
kometa.sh templates               # List available default collections/overlays
kometa.sh logs [count]            # View recent logs
```

### Unpackerr Archive Extraction (`unpackerr.sh`)
Automatic archive extraction for download clients:
```bash
unpackerr.sh status               # Check status & config
unpackerr.sh activity             # Recent extraction activity
unpackerr.sh errors               # Recent errors/warnings
unpackerr.sh config               # Show configuration
unpackerr.sh logs [count]         # View recent logs
unpackerr.sh restart              # Restart container
```

### Legacy Scripts
- **`queue.sh`** — View download queues (use `manage.sh wanted` or `downloads.sh active` for more detail)
- **`search.sh`** — Search content (use `manage.sh add-*` for full workflow)

## Configuration

### Environment Variables

**Core Services:**
```bash
export CLAWARR_HOST=192.168.1.100
export SONARR_KEY=abc123...
export RADARR_KEY=def456...
export LIDARR_KEY=ghi789...
export READARR_KEY=jkl012...
export PROWLARR_KEY=mno345...
export BAZARR_KEY=pqr678...
export OVERSEERR_KEY=stu901...
export PLEX_TOKEN=vwx234...
export TAUTULLI_KEY=yz567...
export SABNZBD_KEY=abc890...
export NOTIFIARR_KEY=xyz123...

# Companion services (auto-detected, keys optional)
export PROWLARR_KEY=abc123...   # Required for prowlarr.sh

# Docker-based services (SSH access for remote management)
export RECYCLARR_SSH=mynas       # SSH host for recyclarr container
export KOMETA_SSH=mynas          # SSH host for kometa container
export UNPACKERR_SSH=mynas       # SSH host for unpackerr container
export DOCKER_CONFIG_BASE=/opt/docker  # Docker config root (default: /volume1/docker for Synology)
```

**Media Trackers (optional):**
```bash
# Trakt.tv (register app at https://trakt.tv/oauth/applications/new)
export TRAKT_CLIENT_ID=your_client_id
export TRAKT_CLIENT_SECRET=your_client_secret

# Simkl (register at https://simkl.com/settings/developer)
export SIMKL_CLIENT_ID=your_client_id
export SIMKL_CLIENT_SECRET=your_client_secret

# Letterboxd (requires API approval)
export LETTERBOXD_API_KEY=your_api_key  # Optional, uses CSV export if not set
```

**Token Storage:**
- Tokens are automatically saved to `~/.config/clawarr/`
- Files: `trakt_tokens.json`, `simkl_tokens.json`
- Permissions: 600 (user read/write only)

Store in `.env` file and source before running scripts.

### Standard Ports
- Sonarr: 8989
- Radarr: 7878
- Lidarr: 8686
- Readarr: 8787
- Prowlarr: 9696
- Bazarr: 6767
- Overseerr: 5055
- Plex: 32400
- Tautulli: 8181
- SABnzbd: 38080
- Notifiarr: 5454
- Maintainerr: 6246
- FlareSolverr: 8191
- Homarr: 7575

## API Key Discovery

### Method 1: /initialize.json (Easiest)
Most *arr apps expose API key at public endpoint:
```bash
curl -s http://HOST:7878/initialize.json | jq -r '.apiKey'
```

For older versions (v3):
```bash
curl -s http://HOST:7878/initialize.js | grep -o "apiKey: '[^']*'" | cut -d"'" -f2
```

### Method 2: Config Files
**Docker/Unraid/Synology:** `/config/config.xml` (inside container)
```bash
grep '<ApiKey>' /path/to/config.xml | sed 's/.*<ApiKey>\(.*\)<\/ApiKey>.*/\1/'
```

### Method 3: Web UI
Settings → General → Security → API Key

### Plex Token
From Plex Web UI:
1. Open any media item
2. "Get Info" → "View XML"
3. URL contains `X-Plex-Token=...`

Or use:
```bash
curl -u "username:password" -X POST \
  'https://plex.tv/users/sign_in.json' \
  -H "X-Plex-Client-Identifier: <unique-id>"
```

### Tautulli API Key
Settings → Web Interface → API → API Key

### SABnzbd API Key
Config → General → Security → API Key

## Common Workflows

### Library Analysis
```bash
# Get complete library overview
scripts/library.sh stats all

# Find quality upgrade candidates
scripts/library.sh quality radarr

# Show missing content
scripts/library.sh missing all

# Check disk usage
scripts/library.sh disk all
```

### Viewing Analytics
```bash
# Current activity
scripts/analytics.sh activity

# Most watched this month
scripts/analytics.sh most-watched month

# User statistics
scripts/analytics.sh user-stats

# Peak hours
scripts/analytics.sh peak-hours
```

### Request Management
```bash
# Show pending requests
scripts/requests.sh list pending

# Approve request
scripts/requests.sh approve 123

# Request statistics
scripts/requests.sh stats
```

### Content Management
```bash
# Add movie
scripts/manage.sh add-movie "Dune Part Two"

# Show calendar
scripts/manage.sh calendar all 7

# View history
scripts/manage.sh history radarr 30

# Show wanted/missing
scripts/manage.sh wanted all
```

### Indexer Management (Prowlarr)
```bash
# List and test all indexers
scripts/prowlarr.sh indexers
scripts/prowlarr.sh test

# Search across all indexers
scripts/prowlarr.sh search "Dune" movie

# Add Sonarr/Radarr as sync targets
scripts/prowlarr.sh add-app sonarr http://host:8989 <sonarr_key>
scripts/prowlarr.sh add-app radarr http://host:7878 <radarr_key>

# Trigger indexer sync to all apps
scripts/prowlarr.sh sync
```

### Quality Profiles (Recyclarr)
```bash
# Preview changes
scripts/recyclarr.sh diff

# Sync TRaSH Guides profiles
scripts/recyclarr.sh sync

# Check status
scripts/recyclarr.sh status
```

### Library Cleanup (Maintainerr)
```bash
# View rules and matched media
scripts/maintainerr.sh rules
scripts/maintainerr.sh media 1

# Run cleanup
scripts/maintainerr.sh run

# Exclude something from cleanup
scripts/maintainerr.sh exclude 12345 1
```

### Collections & Overlays (Kometa)
```bash
# Run collection/overlay generation
scripts/kometa.sh run

# View existing collections
scripts/kometa.sh collections

# See available templates
scripts/kometa.sh templates
```

### Dashboard
```bash
# Generate dashboard
scripts/dashboard.sh my-dashboard.html

# Open in browser
open my-dashboard.html
```

### Media Tracking Workflows

**Initial Setup:**
```bash
# Set up Trakt.tv
scripts/trackers.sh setup
# Select option 1 (Trakt.tv)
# Follow device auth flow

# Check status
scripts/trackers.sh status
```

**Sync Plex to Trakt:**
```bash
# One-time sync of watch history
scripts/trakt.sh sync-plex

# Or use unified interface
scripts/trackers.sh sync plex trakt
```

**Export for Letterboxd:**
```bash
# Generate Letterboxd-compatible CSV
scripts/letterboxd.sh export

# Upload at letterboxd.com/import/
```

**Cross-Tracker Sync:**
```bash
# Export from Trakt, convert for Letterboxd
scripts/trackers.sh sync trakt letterboxd

# Compare two services
scripts/trackers.sh compare trakt simkl
```

**Discovery & Recommendations:**
```bash
# Get personalized recommendations
scripts/trakt.sh recommendations movies

# See what's trending
scripts/trakt.sh trending shows

# Check upcoming releases
scripts/trakt.sh calendar all 7
```

**Track Viewing:**
```bash
# See what you're currently watching
scripts/trakt.sh watching

# View watch history
scripts/trakt.sh history movies 50

# Rate something you watched
scripts/trakt.sh rate movie "Inception" 10
```

**Automation with Traktarr/Retraktarr:**
```bash
# Set up Traktarr (Trakt → Arr)
scripts/trackers.sh setup  # Option 5

# Add trending movies to Radarr
scripts/trakt.sh traktarr-add movies trending 10

# Add anticipated shows to Sonarr
scripts/trakt.sh traktarr-add shows anticipated 5

# Set up Retraktarr (Arr → Trakt)
scripts/trackers.sh setup  # Option 6

# Sync library to Trakt lists
scripts/trakt.sh retraktarr-sync all

# Schedule automation (cron):
# Traktarr every 6 hours: 0 */6 * * * traktarr run
# Retraktarr daily at 3am: 0 3 * * * retraktarr sync
```

## Troubleshooting

### No Files Eligible for Import

**Diagnosis:**
```bash
scripts/diagnose.sh
```

Common causes:
1. **Stale Docker mounts** — Container restarted but host didn't
2. **Path mapping** — Download client and *arr app see different paths
3. **Permissions** — *arr app can't read download directory
4. **Category mismatch** — Download in wrong category

**Solutions:**
```bash
# Restart containers (fixes stale mounts)
docker restart radarr sonarr

# Check path mappings
# Settings → Download Clients → Remote Path Mappings
```

### Queue Stuck

**Check download client:**
```bash
scripts/downloads.sh active
scripts/downloads.sh speed
```

**Check *arr queues:**
```bash
scripts/manage.sh wanted all
```

**Check indexers:**
```bash
scripts/indexers.sh test
scripts/indexers.sh stats
```

### Missing Subtitles

```bash
scripts/subtitles.sh wanted
scripts/subtitles.sh search series <id>
```

## Reference Documentation

- **`references/api-endpoints.md`** — Complete API reference for all services
- **`references/tracker-apis.md`** — Media tracker API documentation (Trakt, Simkl, Letterboxd)
- **`references/traktarr-retraktarr.md`** — Complete guide to Traktarr & Retraktarr automation
- **`references/companion-services.md`** — Prowlarr, Recyclarr, FlareSolverr, Unpackerr, Notifiarr, Maintainerr, Kometa reference
- **`references/common-issues.md`** — Troubleshooting guide with solutions
- **`references/setup-guide.md`** — Platform-specific installation
- **`references/prompts.md`** — Suggested natural-language prompts for agents
- **`references/dashboard-templates.md`** — HTML/CSS templates for dashboards

## Example Agent Prompts

See `references/prompts.md` for complete list. Examples:

**Library & Downloads:**
- "Show me what's downloading right now"
- "What movies were added this week?"
- "Generate a dashboard of my media library"
- "What are the most watched shows this month?"
- "Find all 720p movies that could be upgraded to 4K"
- "Show missing episodes for all monitored shows"
- "What's coming out this week?"
- "Approve all pending Overseerr requests"
- "How much disk space am I using per library?"
- "Show my Plex viewing stats for the last 30 days"
- "What subtitles are missing?"
- "Test all my indexers"

**Media Tracking:**
- "Set up Trakt tracking for my Plex library"
- "Sync my Plex watch history to Trakt"
- "What am I currently watching on Trakt?"
- "Show my Trakt watch history from this month"
- "Get movie recommendations based on my Trakt ratings"
- "What's trending on Trakt right now?"
- "Export my library for Letterboxd"
- "Compare my Trakt and Simkl watch histories"
- "Show me upcoming movie releases I'm tracking"
- "Rate Inception 10/10 on Trakt"
- "Add Dune Part Two to my Trakt watchlist"
- "Show my Letterboxd profile stats"
- "What are my top-rated movies on Trakt?"

**Prowlarr & Indexers:**
- "Show all my indexers and test them"
- "Search across all indexers for Breaking Bad"
- "Sync Prowlarr indexers to Sonarr and Radarr"
- "Add Sonarr as a sync target in Prowlarr"

**Quality Profiles (Recyclarr):**
- "Sync TRaSH Guides quality profiles"
- "Preview what Recyclarr would change"
- "Show available quality profiles for Radarr"
- "What quality definitions does Sonarr have?"

**Library Cleanup (Maintainerr):**
- "Show my library cleanup rules"
- "What movies are flagged for deletion?"
- "Run all cleanup rules now"
- "Exclude this movie from the cleanup rule"

**Collections & Overlays (Kometa):**
- "Run Kometa to update collections"
- "Show all my Plex collections"
- "What overlay templates are available?"
- "Add IMDb Top 250 collection to my movie library"

**Notifications (Notifiarr):**
- "Check Notifiarr status and integrations"
- "Send a test notification"
- "Show recent notifications"

**Archive Extraction (Unpackerr):**
- "Check Unpackerr status"
- "Show recent extraction activity"
- "Any extraction errors?"

**Traktarr/Retraktarr Automation:**
- "Set up Traktarr to auto-add trending movies"
- "Add the top 10 anticipated movies from Trakt to Radarr"
- "Configure Traktarr to monitor my Trakt watchlist"
- "Sync my Radarr library to a public Trakt list"
- "Show Traktarr status and configuration"
- "Add trending shows to Sonarr via Traktarr"
- "Set up automatic syncing between Trakt and my *arr apps"
- "What's Retraktarr doing? Is it synced?"

## Technical Notes

### Bash 3.2 Compatibility
All scripts are compatible with macOS bash 3.2:
- No associative arrays (`declare -A`)
- No uppercase parameter expansion (`${var^^}`)
- Use `$(echo "$var" | tr '[:lower:]' '[:upper:]')` for case conversion
- No `|&` (pipe stderr), use `2>&1` instead

### Dependencies
- **curl** — HTTP requests
- **jq** — JSON parsing
- **bc** — Math calculations (for percentages, GB conversions)
- **sed** — Text processing

All standard on macOS/Linux.

### Security
- Never log API keys
- Confirm destructive actions (delete, remove)
- Rate limiting for bulk operations
- Use HTTPS for remote access

### Performance
- Scripts cache API responses where possible
- Dashboard generation pulls data once per run
- Bulk operations use batch APIs when available

## Version Compatibility

Tested with:
- Sonarr v4.x (API v3)
- Radarr v5.x (API v3)
- Lidarr v2.x (API v1)
- Readarr v0.3.x (API v1)
- Prowlarr v1.x (API v1)
- Bazarr v1.4.x
- Overseerr v1.33.x (API v1)
- Plex Media Server (all recent versions)
- Tautulli v2.x (API v2)
- SABnzbd v4.x
- Recyclarr v7.x
- Unpackerr v0.14.x
- Notifiarr v0.8.x
- Maintainerr v2.x
- Kometa v2.x (Plex Meta Manager successor)
- FlareSolverr v3.x

## Contributing

Report issues or suggest features via GitHub. Include:
- Script name and command run
- Error output (sanitize API keys!)
- Service versions
- Platform (Docker/Unraid/Synology/etc)

## License

MIT License - See repository for details.

## [Additional Markdown]

### README.md

# 🎬 ClawARR Suite

**Unified deep-integration control for self-hosted media automation stacks.**

ClawARR Suite is an [OpenClaw](https://openclaw.ai) agent skill that gives your AI assistant full operational control over your entire \*arr media stack — from library analytics to download management to Plex collection automation.

> **24 scripts · 8,500+ lines · 180+ subcommands · 8 reference docs**

---

## ✨ What Can It Do?

| Category | Capabilities |
|----------|-------------|
| 📊 **Library Analytics** | Stats, quality profiles, missing content, disk usage, genre/year distributions |
| 👀 **Viewing Analytics** | Current streams, watch history, most watched, peak hours, user stats |
| 🎬 **Content Management** | Add/remove movies & series, calendars, wanted lists, history |
| 📝 **Request Handling** | Overseerr approval workflows, stats, bulk actions |
| 💬 **Subtitles** | Bazarr wanted/search/history/languages |
| 🔍 **Indexer Management** | Prowlarr indexer control, testing, cross-app sync |
| ⬇️ **Downloads** | SABnzbd active/speed/queue/pause/resume |
| 🎯 **Quality Profiles** | Recyclarr TRaSH Guides sync, diff preview |
| 🧹 **Library Cleanup** | Maintainerr rules, collections, exclusions |
| 🔔 **Notifications** | Notifiarr status, triggers, service health |
| 🖼️ **Collections & Overlays** | Kometa/PMM automation for Plex |
| 📦 **Archive Extraction** | Unpackerr monitoring and error tracking |
| 📡 **Media Tracking** | Trakt.tv, Letterboxd, Simkl — sync, export, discovery |
| 📈 **Dashboards** | Self-contained HTML dashboard generation |
| 🔧 **Setup & Diagnostics** | Auto-discovery, guided setup, troubleshooting |

---

## 📦 Install

### From ClawHub (recommended)

```bash
clawhub install clawarr-suite
```

> ⚠️ **Note:** This skill is currently [flagged for review](https://github.com/openclaw/clawhub/issues/256) by ClawHub's automated security scanner. The flag is a false positive — the scanner detected standard patterns (bash `eval` for env vars, WebRTC for LAN discovery, Docker commands, API key handling) that are inherent to media server management. We've submitted a review request and are waiting for the flag to be lifted.
>
> **[View on ClawHub](https://clawhub.ai/skills/clawarr-suite)** · **[Review request →](https://github.com/openclaw/clawhub/issues/256)**

### From GitHub

```bash
git clone https://github.com/omiron33/clawarr-suite.git ~/.openclaw/skills/clawarr-suite
```

### Manual

Copy the `clawarr-suite` folder into your OpenClaw skills directory:

```
~/.openclaw/skills/clawarr-suite/
├── SKILL.md          # Agent documentation (OpenClaw reads this)
├── scripts/          # 24 bash scripts
└── references/       # 8 reference docs
```

### 2. Run setup

Tell your agent:
> "Set up ClawARR for my media server at 192.168.1.100"

Or run manually:
```bash
scripts/setup.sh 192.168.1.100
```

This auto-discovers services, extracts API keys, verifies connections, and outputs your config.

### 3. Start using it

Just talk to your agent naturally:

- *"Show me what's downloading right now"*
- *"What movies were added this week?"*
- *"Generate a dashboard of my media library"*
- *"Sync my Plex watch history to Trakt"*
- *"What are the most watched shows this month?"*
- *"Run Kometa to update my Plex collections"*
- *"Show cleanup rules and what's flagged for deletion"*

---

## 🛠️ Supported Services

### Core Stack
| Service | Port | Script |
|---------|------|--------|
| **Sonarr** | 8989 | `library.sh`, `manage.sh`, `search.sh` |
| **Radarr** | 7878 | `library.sh`, `manage.sh`, `search.sh` |
| **Lidarr** | 8686 | `library.sh` |
| **Readarr** | 8787 | `library.sh` |
| **Prowlarr** | 9696 | `prowlarr.sh` |
| **Bazarr** | 6767 | `subtitles.sh` |
| **Overseerr** | 5055 | `requests.sh` |
| **Plex** | 32400 | `analytics.sh` |
| **Tautulli** | 8181 | `analytics.sh` |
| **SABnzbd** | 38080 | `downloads.sh` |

### Companion Services
| Service | Port | Script | Purpose |
|---------|------|--------|---------|
| **Recyclarr** | — | `recyclarr.sh` | TRaSH Guides quality profile sync |
| **Unpackerr** | — | `unpackerr.sh` | Auto-extract archives from downloads |
| **Notifiarr** | 5454 | `notifiarr.sh` | Unified notification routing |
| **Maintainerr** | 6246 | `maintainerr.sh` | Automated library cleanup |
| **Kometa** | — | `kometa.sh` | Plex collections & overlays |
| **FlareSolverr** | 8191 | — | Cloudflare bypass for indexers |

### Media Trackers
| Service | Script | Features |
|---------|--------|----------|
| **Trakt.tv** | `trakt.sh` | Auth, history, ratings, watchlists, scrobbling, discovery, sync |
| **Letterboxd** | `letterboxd.sh` | CSV export/import, profile stats |
| **Simkl** | `simkl.sh` | Auth, sync, watchlist, stats |
| **Traktarr** | `trakt.sh` | Auto-add from Trakt lists → Radarr/Sonarr |
| **Retraktarr** | `trakt.sh` | Sync library → Trakt lists |

---

## ⚙️ Configuration

Set environment variables or use `setup.sh` to generate them:

```bash
# Required — your server's IP or hostname
export CLAWARR_HOST=192.168.1.100

# Core services (setup.sh auto-discovers these)
export SONARR_KEY=your_api_key
export RADARR_KEY=your_api_key
export PLEX_TOKEN=your_plex_token
export TAUTULLI_KEY=your_api_key
export SABNZBD_KEY=your_api_key

# Optional services
export PROWLARR_KEY=your_api_key
export BAZARR_KEY=your_api_key
export OVERSEERR_KEY=your_api_key
export NOTIFIARR_KEY=your_api_key

# Docker-based companions (SSH access to your server)
export RECYCLARR_SSH=mynas
export KOMETA_SSH=mynas
export UNPACKERR_SSH=mynas
export DOCKER_CONFIG_BASE=/opt/docker   # Default: /volume1/docker (Synology)

# Media trackers (register your own apps)
# Trakt: https://trakt.tv/oauth/applications/new
export TRAKT_CLIENT_ID=your_client_id
export TRAKT_CLIENT_SECRET=your_client_secret

# Simkl: https://simkl.com/settings/developer
export SIMKL_CLIENT_ID=your_client_id
export SIMKL_CLIENT_SECRET=your_client_secret
```

---

## 📖 Documentation

| Document | Description |
|----------|-------------|
| **[SKILL.md](SKILL.md)** | Full agent documentation — every command, workflow, and example. **This is what OpenClaw reads.** |
| `references/api-endpoints.md` | Complete API reference for all services |
| `references/setup-guide.md` | Platform-specific installation (Docker, Synology, Unraid, Linux) |
| `references/common-issues.md` | Troubleshooting guide with solutions |
| `references/companion-services.md` | Prowlarr, Recyclarr, FlareSolverr, Unpackerr, Notifiarr, Maintainerr, Kometa |
| `references/tracker-apis.md` | Media tracker API documentation |
| `references/traktarr-retraktarr.md` | Traktarr & Retraktarr automation guide |
| `references/prompts.md` | 50+ example natural-language prompts |
| `references/dashboard-templates.md` | HTML/CSS templates for dashboards |

> **For AI agents:** Read `SKILL.md` — it contains complete command references, environment variable documentation, workflows, and example prompts optimized for agent consumption.

---

## 📋 Requirements

- **bash** 3.2+ (macOS default is fine)
- **curl**, **jq**, **bc**, **sed** — standard on macOS and Linux
- SSH access for Docker-based companion services
- No Node.js, Python, or other runtimes required

---

## 🏗️ Supported Platforms

- **Docker** — any host
- **Synology NAS** — DSM 7+
- **Unraid** — Community Applications
- **Linux** — bare metal or VM
- **macOS** — client-side scripts (server runs elsewhere)

---

## 🗺️ Roadmap

- [ ] Torrent client support (qBittorrent, Transmission, Deluge)
- [ ] Jellyfin / Emby analytics
- [ ] Backup & restore workflows
- [ ] Native OpenClaw plugin (TypeScript, in progress)

---

## 📄 License

MIT — see [LICENSE](LICENSE) for details.

---

<p align="center">
  Built for <a href="https://openclaw.ai">OpenClaw</a> · <a href="https://discord.com/invite/clawd">Community</a> · <a href="https://clawhub.com">More Skills</a>
</p>

### references/api-endpoints.md

# API Endpoints Reference

Complete API reference for all *arr services. All endpoints use JSON for request/response bodies.

## Authentication

All requests require authentication:

**Sonarr/Radarr/Lidarr/Readarr/Prowlarr/Bazarr:**
```
Header: X-Api-Key: <api-key>
```

**Plex:**
```
Header: X-Plex-Token: <token>
```

**Tautulli/Overseerr:**
```
Query param: ?apikey=<key>
Or Header: X-Api-Key: <key>
```

## Sonarr (API v3)

Base URL: `http://host:8989/api/v3`

### System
- `GET /system/status` - System information
- `GET /health` - Health checks
- `GET /log/file` - Log file contents

### Series
- `GET /series` - All series
- `GET /series/{id}` - Single series
- `GET /series/lookup?term=<query>` - Search for series
- `POST /series` - Add series
- `PUT /series/{id}` - Update series
- `DELETE /series/{id}` - Delete series

### Episodes
- `GET /episode` - All episodes
- `GET /episode/{id}` - Single episode
- `GET /episode?seriesId={id}` - Episodes for series

### Queue
- `GET /queue` - Download queue
- `GET /queue/{id}` - Queue item details
- `DELETE /queue/{id}?removeFromClient=true` - Remove from queue

### History
- `GET /history?pageSize=20&sortKey=date&sortDirection=descending` - History
- `GET /history/series?seriesId={id}` - Series history

### Quality Profiles
- `GET /qualityprofile` - All quality profiles
- `GET /qualityprofile/{id}` - Single profile

### Root Folders
- `GET /rootfolder` - All root folders
- `POST /rootfolder` - Add root folder

### Download Clients
- `GET /downloadclient` - All download clients
- `GET /downloadclient/{id}` - Single client
- `POST /downloadclient/test` - Test connection

### Indexers
- `GET /indexer` - All indexers
- `POST /indexer/test` - Test indexer

### Commands
- `POST /command` - Execute command
  - `{"name": "SeriesSearch", "seriesId": 1}`
  - `{"name": "EpisodeSearch", "episodeIds": [1,2,3]}`
  - `{"name": "MissingEpisodeSearch"}`
  - `{"name": "RssSync"}`

## Radarr (API v3)

Base URL: `http://host:7878/api/v3`

### System
- `GET /system/status` - System information
- `GET /health` - Health checks

### Movies
- `GET /movie` - All movies
- `GET /movie/{id}` - Single movie
- `GET /movie/lookup?term=<query>` - Search for movies
- `GET /movie/lookup/tmdb?tmdbId=<id>` - Lookup by TMDB ID
- `POST /movie` - Add movie
- `PUT /movie/{id}` - Update movie
- `DELETE /movie/{id}` - Delete movie

### Queue
- `GET /queue` - Download queue
- `DELETE /queue/{id}?removeFromClient=true` - Remove from queue

### History
- `GET /history?pageSize=20&sortKey=date&sortDirection=descending` - History
- `GET /history/movie?movieId={id}` - Movie history

### Quality Profiles
- `GET /qualityprofile` - All quality profiles

### Root Folders
- `GET /rootfolder` - All root folders

### Download Clients
- `GET /downloadclient` - All download clients
- `POST /downloadclient/test` - Test connection

### Commands
- `POST /command`
  - `{"name": "MoviesSearch", "movieIds": [1,2,3]}`
  - `{"name": "MissingMoviesSearch"}`
  - `{"name": "RssSync"}`
  - `{"name": "RefreshMovie", "movieId": 1}`

## Lidarr (API v1)

Base URL: `http://host:8686/api/v1`

### Artists
- `GET /artist` - All artists
- `GET /artist/{id}` - Single artist
- `GET /search?term=<query>` - Search
- `POST /artist` - Add artist
- `DELETE /artist/{id}` - Delete artist

### Albums
- `GET /album` - All albums
- `GET /album/{id}` - Single album
- `GET /album?artistId={id}` - Albums by artist

### Queue
- `GET /queue` - Download queue
- `DELETE /queue/{id}` - Remove from queue

### Quality Profiles
- `GET /qualityprofile` - All quality profiles

### Root Folders
- `GET /rootfolder` - All root folders

## Readarr (API v1)

Base URL: `http://host:8787/api/v1`

### Authors
- `GET /author` - All authors
- `GET /author/{id}` - Single author
- `GET /author/lookup?term=<query>` - Search authors
- `POST /author` - Add author
- `DELETE /author/{id}` - Delete author

### Books
- `GET /book` - All books
- `GET /book/{id}` - Single book
- `GET /book/lookup?term=<query>` - Search books
- `POST /book` - Add book

### Queue
- `GET /queue` - Download queue
- `DELETE /queue/{id}` - Remove from queue

## Prowlarr (API v1)

Base URL: `http://host:9696/api/v1`

### Indexers
- `GET /indexer` - All indexers
- `GET /indexer/{id}` - Single indexer
- `POST /indexer` - Add indexer
- `PUT /indexer/{id}` - Update indexer
- `DELETE /indexer/{id}` - Delete indexer
- `POST /indexer/test` - Test indexer
- `POST /indexer/testall` - Test all indexers

### Applications
- `GET /applications` - All applications (Sonarr/Radarr/etc)
- `POST /applications` - Add application

### Search
- `GET /search?query=<term>&indexerIds=<id>` - Search indexers

### System
- `GET /system/status` - System information
- `GET /health` - Health checks

## Bazarr (API v1)

Base URL: `http://host:6767/api`

### System
- `GET /system/status` - System status
- `GET /system/health` - Health checks

### Episodes
- `GET /episodes` - All episodes
- `GET /episodes/wanted` - Episodes missing subtitles
- `POST /episodes/search` - Search subtitles for episode

### Movies
- `GET /movies` - All movies
- `GET /movies/wanted` - Movies missing subtitles
- `POST /movies/search` - Search subtitles for movie

### Providers
- `GET /providers` - All subtitle providers
- `POST /providers/test` - Test provider

## Overseerr (API v1)

Base URL: `http://host:5055/api/v1`

### System
- `GET /status` - System status
- `GET /settings/public` - Public settings

### Requests
- `GET /request` - All requests
- `GET /request/{id}` - Single request
- `POST /request` - Create request
- `POST /request/{id}/approve` - Approve request
- `POST /request/{id}/decline` - Decline request
- `DELETE /request/{id}` - Delete request

### Search
- `GET /search?query=<term>` - Multi-search (movies + TV)
- `GET /search/movie?query=<term>` - Movie search
- `GET /search/tv?query=<term>` - TV search

### Media
- `GET /media` - All media
- `GET /media/{id}` - Single media item

### Users
- `GET /user` - All users
- `GET /user/me` - Current user

## Plex Media Server

Base URL: `http://host:32400`

### System
- `GET /identity` - Server identity
- `GET /` - Server capabilities

### Library
- `GET /library/sections` - All library sections
- `GET /library/sections/{id}/all` - All items in section
- `GET /library/sections/{id}/refresh` - Refresh library section
- `GET /library/recentlyAdded` - Recently added items

### Metadata
- `GET /library/metadata/{id}` - Item metadata
- `GET /library/metadata/{id}/children` - Children (seasons/episodes)

### Playback
- `GET /status/sessions` - Current playback sessions

## Tautulli (API v2)

Base URL: `http://host:8181/api/v2`

All requests: `?apikey=<key>&cmd=<command>`

### Common Commands
- `cmd=status` - Server status
- `cmd=get_activity` - Current activity
- `cmd=get_history&length=10` - Watch history
- `cmd=get_home_stats` - Homepage statistics
- `cmd=get_library_names` - Library sections
- `cmd=get_library_media_info&section_id=1` - Library contents
- `cmd=get_recently_added&count=10` - Recently added
- `cmd=get_user_names` - All users
- `cmd=get_user_watch_time_stats&user_id=1` - User stats

## Common Patterns

### Search and Add Workflow

1. **Search:**
   ```bash
   GET /movie/lookup?term=dune
   ```

2. **Get quality profiles and root folders:**
   ```bash
   GET /qualityprofile
   GET /rootfolder
   ```

3. **Add with search:**
   ```bash
   POST /movie
   {
     "title": "Dune",
     "tmdbId": 438631,
     "qualityProfileId": 1,
     "rootFolderPath": "/movies",
     "monitored": true,
     "addOptions": {
       "searchForMovie": true
     }
   }
   ```

### Queue Management

1. **Get queue:**
   ```bash
   GET /queue
   ```

2. **Remove stuck item:**
   ```bash
   DELETE /queue/{id}?removeFromClient=true&blocklist=false
   ```

### Health Monitoring

```bash
# Check all services
GET /health  # Returns array of issues

# Empty array = healthy
# Non-empty = issues to address
```

## SABnzbd (API)

Base URL: `http://host:38080/api`

All requests: `?apikey=<key>&mode=<mode>&output=json`

### Common Modes
- `mode=queue` - Download queue
- `mode=history&limit=<count>` - Download history
- `mode=pause` - Pause downloads
- `mode=resume` - Resume downloads
- `mode=speedlimit&value=<kbps>` - Set speed limit
- `mode=status` - Server status
- `mode=get_cats` - Categories
- `mode=version` - Version info

### Queue Response
```json
{
  "queue": {
    "status": "Downloading",
    "speed": "10.2 MB/s",
    "kbpersec": "10445.23",
    "size": "15.2 GB",
    "sizeleft": "5.3 GB",
    "timeleft": "0:08:42",
    "paused": false,
    "slots": [
      {
        "nzo_id": "SABnzbd_nzo_abc123",
        "filename": "Movie.Name.2024.1080p.mkv",
        "mb": "5234.2",
        "size": "10.2 GB",
        "percentage": "51",
        "timeleft": "0:08:42",
        "cat": "movies",
        "priority": "Normal"
      }
    ]
  }
}
```

## Homarr

Note: Homarr is primarily a frontend dashboard aggregator. It does not expose a comprehensive REST API for querying data. Instead, it integrates with *arr apps and other services using their APIs.

For Homarr automation:
- Use individual service APIs (Radarr, Sonarr, etc.)
- Homarr stores config in SQLite database
- Direct database access possible but not recommended
- Future versions may expose REST API

## Advanced Tautulli Endpoints

### Watch Statistics
- `cmd=get_user_watch_time_stats&user_id=<id>&query_days=<days>` - User watch time
- `cmd=get_plays_by_date&time_range=<days>` - Plays by date
- `cmd=get_plays_by_hour_of_day&time_range=<days>` - Hourly breakdown
- `cmd=get_plays_by_dayofweek&time_range=<days>` - Day of week breakdown

### Library Operations
- `cmd=get_library&section_id=<id>` - Library details
- `cmd=get_library_media_info&section_id=<id>&length=<count>` - Media in library
- `cmd=refresh_libraries_list` - Refresh library cache
- `cmd=get_sync_item&sync_id=<id>` - Synced item details

### User Management
- `cmd=get_user&user_id=<id>` - User details
- `cmd=get_user_player_stats&user_id=<id>` - Player statistics
- `cmd=get_user_ips&user_id=<id>` - User IP history

### Notifications
- `cmd=notify&notifier_id=<id>&subject=<text>&body=<text>` - Send notification
- `cmd=get_notifier_config&notifier_id=<id>` - Notifier settings

## Advanced Plex Endpoints

### Playback Control
- `POST /player/playback/playMedia?...` - Start playback
- `POST /player/playback/pause` - Pause
- `POST /player/playback/play` - Resume
- `POST /player/playback/stop` - Stop
- `POST /player/playback/skipNext` - Next track
- `POST /player/playback/skipPrevious` - Previous track

### Search
- `GET /hubs/search?query=<term>` - Universal search
- `GET /library/sections/<id>/search?title=<term>` - Library search

### Playlists
- `GET /playlists` - All playlists
- `GET /playlists/<id>/items` - Playlist items
- `POST /playlists` - Create playlist
- `PUT /playlists/<id>/items` - Add to playlist

### Users
- `GET /accounts` - Managed users (home users)
- `GET /myplex/account` - Current account info

## Advanced Overseerr Endpoints

### Issue Tracking
- `GET /issue` - All issues
- `POST /issue` - Create issue
- `POST /issue/<id>/comment` - Add comment
- `PUT /issue/<id>/resolved` - Mark resolved

### Webhooks
- `GET /settings/notifications/webhook` - Webhook settings
- `POST /settings/notifications/webhook/test` - Test webhook

### Collections
- `GET /collection/<id>` - Collection details
- `POST /collection/<id>/request` - Request entire collection

## Error Responses

All APIs return similar error formats:

```json
{
  "error": "Error message",
  "message": "Detailed error description"
}
```

Common HTTP status codes:
- `200` - Success
- `201` - Created
- `400` - Bad request (validation error)
- `401` - Unauthorized (invalid API key)
- `404` - Not found
- `500` - Internal server error

### references/common-issues.md

# Common Issues & Troubleshooting

Comprehensive guide to diagnosing and fixing common *arr stack problems.

## Table of Contents
- [Import Issues](#import-issues)
- [Docker & Container Issues](#docker--container-issues)
- [Path Mapping Problems](#path-mapping-problems)
- [Download Client Issues](#download-client-issues)
- [Permission Problems](#permission-problems)
- [Network & Connectivity](#network--connectivity)
- [Performance Issues](#performance-issues)

---

## Import Issues

### "No files eligible for import"

**Symptoms:**
- Download completes successfully
- Radarr/Sonarr can't see files
- Queue shows "No files found eligible for import"

**Causes & Solutions:**

#### 1. Stale Docker Mounts
**Cause:** Container started before host volumes mounted (common after host reboot)

**Diagnosis:**
```bash
# Check container vs host uptime
docker inspect radarr | grep StartedAt
uptime  # Compare
```

**Fix:**
```bash
docker restart radarr sonarr lidarr
```

Container was holding reference to old (empty) mount point. Restart picks up current mounts.

#### 2. Path Mapping Mismatch
**Cause:** Download client reports different path than Radarr expects

**Example scenario:**
- Download client reports: `/data/torrents/complete/MovieName/`
- Radarr expects: `/downloads/complete/MovieName/`

**Diagnosis:**
```bash
# Check what download client reports
curl -H "X-Api-Key: $KEY" http://host:7878/api/v3/downloadclient | jq

# Check queue for actual path
curl -H "X-Api-Key: $KEY" http://host:7878/api/v3/queue | jq '.records[].outputPath'
```

**Fix:** Settings → Download Clients → Remote Path Mappings
- Add mapping:
  - Remote Path: `/data/torrents/`
  - Local Path: `/downloads/`

#### 3. Wrong Category/Directory
**Cause:** Download client put file in unexpected location

**Diagnosis:**
```bash
# Check download client category config
# In qBittorrent: Tools → Options → Downloads → Category

# Check what Radarr expects
curl -H "X-Api-Key: $KEY" http://host:7878/api/v3/downloadclient | jq
```

**Fix:**
- Ensure download client category matches Radarr configuration
- Or update Radarr's download client category setting

#### 4. Permissions
**Cause:** Radarr user can't read download directory

**Diagnosis:**
```bash
# Exec into container
docker exec -it radarr bash

# Try to list files
ls -la /downloads/complete/

# Check ownership
ls -lnd /downloads/complete/
```

**Fix:**
```bash
# Option 1: Fix permissions on host
sudo chown -R 1000:1000 /path/to/downloads  # Match container user

# Option 2: Add Radarr user to download group
# In docker-compose.yml:
services:
  radarr:
    user: 1000:1000  # Match download client user
```

#### 5. Incomplete Download
**Cause:** Files still extracting or incomplete

**Diagnosis:**
```bash
# Check queue status
curl -H "X-Api-Key: $KEY" http://host:7878/api/v3/queue | jq '.records[] | {title, status}'
```

**Fix:** Wait for extraction to complete, or check download client for errors

---

## Docker & Container Issues

### Container Won't Start

**Diagnosis:**
```bash
docker logs radarr

# Check port conflicts
docker ps | grep 7878
netstat -an | grep 7878
```

**Common causes:**
- Port already in use
- Permission denied on config directory
- Invalid volume mounts

**Fix:**
```bash
# Change port in docker-compose.yml
ports:
  - "7879:7878"  # Use different external port

# Fix config permissions
sudo chown -R 1000:1000 /path/to/appdata/radarr
```

### Container Constantly Restarting

**Diagnosis:**
```bash
docker logs radarr --tail 100

# Check restart count
docker inspect radarr | grep RestartCount
```

**Common causes:**
- Database corruption
- Out of memory
- Invalid configuration

**Fix:**
```bash
# Database repair
docker exec radarr sqlite3 /config/radarr.db "PRAGMA integrity_check;"

# If corrupted, restore from backup
cd /path/to/appdata/radarr/Backups/scheduled
# Copy most recent .zip, extract radarr.db
```

### Stale Mounts After Host Reboot

**Symptoms:**
- Services worked before reboot
- After reboot, can't see media/downloads

**Fix:**
```bash
# Restart all containers to pick up new mounts
docker restart radarr sonarr lidarr readarr prowlarr bazarr

# Or restart entire compose stack
cd /path/to/docker-compose
docker-compose restart
```

---

## Path Mapping Problems

### Understanding Remote Path Mappings

Remote path mappings translate paths between different systems or containers.

**When needed:**
- Download client on different machine
- Download client in different container with different volume mounts
- Network shares with different mount points

**Example Docker setup:**

Download client (qBittorrent):
```yaml
volumes:
  - /mnt/storage/torrents:/data
```
Reports completed downloads at: `/data/complete/MovieName/`

Radarr:
```yaml
volumes:
  - /mnt/storage/torrents:/downloads
```
Expects downloads at: `/downloads/complete/MovieName/`

**Solution:** Add remote path mapping:
- Remote Path: `/data`
- Local Path: `/downloads`

### Diagnosing Path Issues

```bash
# Get download client config
curl -H "X-Api-Key: $KEY" http://host:7878/api/v3/downloadclient | jq

# Check what paths queue shows
curl -H "X-Api-Key: $KEY" http://host:7878/api/v3/queue | jq '.records[] | {title, outputPath, downloadClient}'

# Exec into both containers and compare
docker exec -it radarr ls -la /downloads
docker exec -it qbittorrent ls -la /data
```

### Testing Path Mappings

```bash
# Trigger manual import to test
curl -X POST http://host:7878/api/v3/command \
  -H "X-Api-Key: $KEY" \
  -d '{"name":"DownloadedMoviesScan"}'

# Check logs for path resolution
docker logs radarr --tail 50 | grep -i path
```

---

## Download Client Issues

### Can't Connect to Download Client

**Diagnosis:**
```bash
# Test connectivity from Radarr container
docker exec -it radarr curl http://qbittorrent:8080

# Check download client credentials
curl -H "X-Api-Key: $KEY" http://host:7878/api/v3/downloadclient | jq
```

**Fix:**
- Verify host/IP is correct
- Check port accessibility
- Confirm credentials
- Test connection in Settings → Download Clients → Test

### Downloads Not Starting

**Diagnosis:**
```bash
# Check indexer health
curl -H "X-Api-Key: $PROWLARR_KEY" http://host:9696/api/v1/indexer | jq '.[] | {name, enable, priority}'

# Check download client queue limit
curl -H "X-Api-Key: $KEY" http://host:7878/api/v3/downloadclient | jq '.[] | {name, protocol, priority}'
```

**Common causes:**
- Indexers down or rate limited
- Download client queue full
- No suitable releases found

**Fix:**
- Test indexers in Prowlarr
- Adjust quality profile if no releases match
- Increase download client queue limit

### Category Mismatch

**Symptom:** Downloads complete but Radarr doesn't see them

**Diagnosis:**
```bash
# Check Radarr's expected category
curl -H "X-Api-Key: $KEY" http://host:7878/api/v3/downloadclient | jq '.[] | {name, category}'

# Check download client's actual category
# In qBittorrent web UI: Right click torrent → Category
```

**Fix:**
- Set matching category in download client settings
- Or update Radarr's download client category setting
- For qBittorrent: Tools → Options → Downloads → Default Save Path per category

---

## Permission Problems

### Understanding Container Users

Most *arr containers run as user `abc` (UID 1000, GID 1000) by default.

**Check container user:**
```bash
docker exec -it radarr id
# Should show: uid=1000(abc) gid=1000(abc)
```

### Permission Denied Errors

**Diagnosis:**
```bash
# Check file ownership on host
ls -lnd /mnt/media/movies
ls -lnd /mnt/downloads

# Check from inside container
docker exec -it radarr ls -la /movies
docker exec -it radarr ls -la /downloads
```

**Fix:**
```bash
# Option 1: Match host ownership to container user
sudo chown -R 1000:1000 /mnt/media
sudo chown -R 1000:1000 /mnt/downloads

# Option 2: Set PUID/PGID in docker-compose.yml
services:
  radarr:
    environment:
      - PUID=1000
      - PGID=1000

# Option 3: Use umask for new files
services:
  radarr:
    environment:
      - UMASK=002  # New files: rw-rw-r--
```

### Permission Best Practices

1. **Single user for all media apps:**
   ```yaml
   # docker-compose.yml
   x-common: &common
     environment:
       - PUID=1000
       - PGID=1000
   
   services:
     radarr:
       <<: *common
     sonarr:
       <<: *common
     qbittorrent:
       <<: *common
   ```

2. **Proper directory ownership:**
   ```bash
   sudo chown -R 1000:1000 /mnt/media
   sudo chown -R 1000:1000 /mnt/downloads
   sudo chmod -R 775 /mnt/media
   sudo chmod -R 775 /mnt/downloads
   ```

3. **Test with manual file:**
   ```bash
   # Create test file as container user
   docker exec -it radarr touch /movies/test.txt
   
   # Check on host
   ls -la /mnt/media/movies/test.txt
   ```

---

## Network & Connectivity

### Can't Access Web UI

**Diagnosis:**
```bash
# Check container is running
docker ps | grep radarr

# Check port binding
docker port radarr

# Test from host
curl http://localhost:7878/api/v3/system/status

# Test from network
curl http://192.168.1.100:7878/api/v3/system/status
```

**Fix:**
```bash
# Firewall on host
sudo ufw allow 7878

# Or use host networking
services:
  radarr:
    network_mode: host
```

### API Key Not Working

**Diagnosis:**
```bash
# Get correct API key
docker exec radarr cat /config/config.xml | grep ApiKey

# Or use /initialize.js endpoint
curl http://host:7878/initialize.js | grep apiKey
```

**Fix:**
- Copy exact key from config.xml
- Regenerate key in Settings → General → Security → API Key → Regenerate

### Connection Timeouts

**Diagnosis:**
```bash
# Check container network
docker exec -it radarr ping 8.8.8.8
docker exec -it radarr curl https://api.themoviedb.org

# Check DNS
docker exec -it radarr nslookup api.themoviedb.org
```

**Fix:**
```bash
# Set DNS in docker-compose.yml
services:
  radarr:
    dns:
      - 8.8.8.8
      - 8.8.4.4
```

---

## Performance Issues

### Slow Search/Import

**Diagnosis:**
```bash
# Check system resources
docker stats radarr

# Check database size
docker exec radarr ls -lh /config/*.db

# Check logs for slow queries
docker logs radarr | grep -i slow
```

**Fix:**
```bash
# Optimize database
docker exec radarr sqlite3 /config/radarr.db "VACUUM;"

# Reduce history retention
# Settings → General → History Cleanup → 30 days

# Disable unused metadata consumers
# Settings → Metadata → Disable unused
```

### High CPU/Memory Usage

**Diagnosis:**
```bash
docker stats --no-stream radarr

# Check for runaway processes
docker exec radarr ps aux
```

**Fix:**
```bash
# Set memory limits in docker-compose.yml
services:
  radarr:
    mem_limit: 1g
    memswap_limit: 1g

# Restart container
docker restart radarr
```

### Database Corruption

**Symptoms:**
- Crashes on startup
- Missing data
- Errors in logs about database

**Fix:**
```bash
# Stop container
docker stop radarr

# Backup current database
cp /path/to/appdata/radarr/radarr.db /path/to/backup/

# Try repair
docker run --rm -v /path/to/appdata/radarr:/config \
  ghcr.io/linuxserver/radarr \
  sqlite3 /config/radarr.db "PRAGMA integrity_check;"

# If failed, restore from backup
cd /path/to/appdata/radarr/Backups/scheduled
unzip radarr_backup_*.zip
cp radarr.db ../../

# Start container
docker start radarr
```

---

## Quick Diagnostic Checklist

When encountering issues, run through:

1. **Check container health:**
   ```bash
   docker ps | grep -E "(radarr|sonarr)"
   docker logs radarr --tail 50
   ```

2. **Check connectivity:**
   ```bash
   curl http://host:7878/api/v3/health -H "X-Api-Key: $KEY"
   ```

3. **Check paths:**
   ```bash
   docker exec -it radarr ls -la /downloads
   docker exec -it radarr ls -la /movies
   ```

4. **Check permissions:**
   ```bash
   docker exec -it radarr id
   ls -lnd /mnt/media/movies
   ```

5. **Check disk space:**
   ```bash
   df -h /mnt/media
   df -h /mnt/downloads
   ```

6. **Check queue:**
   ```bash
   curl -H "X-Api-Key: $KEY" http://host:7878/api/v3/queue | jq
   ```

7. **Run diagnostics script:**
   ```bash
   scripts/diagnose.sh
   ```

---

## Getting Help

When asking for help, provide:

1. Container logs:
   ```bash
   docker logs radarr --tail 100 > radarr.log
   ```

2. System info:
   ```bash
   curl -H "X-Api-Key: $KEY" http://host:7878/api/v3/system/status
   ```

3. Queue status:
   ```bash
   curl -H "X-Api-Key: $KEY" http://host:7878/api/v3/queue
   ```

4. Docker compose configuration (redact passwords)

5. Description of exact error message and when it occurs

### references/companion-services.md

# Companion Services Reference

Guide for *arr stack companion services: Prowlarr, Recyclarr, FlareSolverr, Unpackerr, Notifiarr, Maintainerr, and Kometa.

## Prowlarr — Indexer Management

### What It Does
Centralized indexer management. Add indexers once in Prowlarr, and they automatically sync to Sonarr, Radarr, Lidarr, and Readarr.

### Key API Endpoints
```
GET  /api/v1/indexer              # List indexers
POST /api/v1/indexer/test         # Test indexer
GET  /api/v1/applications         # List sync targets
POST /api/v1/applications         # Add sync target
POST /api/v1/applications/action/sync  # Trigger sync
GET  /api/v1/search?query=...     # Search across indexers
GET  /api/v1/health               # Health check
GET  /api/v1/system/status        # System info
GET  /api/v1/log                  # Logs
```

### Adding Sync Targets
After installing Prowlarr, add each *arr app as a sync target:
```json
{
  "name": "Sonarr",
  "implementation": "Sonarr",
  "configContract": "SonarrSettings",
  "syncLevel": "fullSync",
  "fields": [
    {"name": "prowlarrUrl", "value": "http://host:9696"},
    {"name": "baseUrl", "value": "http://host:8989"},
    {"name": "apiKey", "value": "sonarr-api-key"}
  ]
}
```

### Search Categories
- Movies: 2000
- TV: 5000
- Audio: 3000
- Books: 7000

---

## Recyclarr — Quality Profile Sync

### What It Does
Automatically syncs quality profiles from [TRaSH Guides](https://trash-guides.info/) to Sonarr and Radarr. Keeps your quality profiles optimized without manual tuning.

### Configuration (recyclarr.yml)
```yaml
sonarr:
  main:
    base_url: http://host:8989
    api_key: sonarr-key
    delete_old_custom_formats: true
    replace_existing_custom_formats: true
    quality_definition:
      type: series
    quality_profiles:
      - name: HD-1080p
        reset_unmatched_scores:
          enabled: true

radarr:
  main:
    base_url: http://host:7878
    api_key: radarr-key
    delete_old_custom_formats: true
    replace_existing_custom_formats: true
    quality_definition:
      type: movie
    quality_profiles:
      - name: HD-1080p
        reset_unmatched_scores:
          enabled: true
```

### Commands
```bash
recyclarr sync                    # Sync all
recyclarr sync --preview          # Dry run
recyclarr sync sonarr             # Sync only Sonarr
recyclarr list custom-formats radarr  # List available profiles
recyclarr list qualities radarr   # List quality definitions
recyclarr config create           # Generate template
```

---

## FlareSolverr — Cloudflare Bypass

### What It Does
Proxy that solves Cloudflare challenges. Some indexers use Cloudflare protection that blocks automated access. FlareSolverr sits between Prowlarr and these indexers.

### Setup
1. Run FlareSolverr container (port 8191)
2. In Prowlarr: Settings → Indexers → Add → FlareSolverr
3. Set URL: `http://host:8191`
4. Tag indexers that need Cloudflare bypass

### API
```
POST /v1 {"cmd": "request.get", "url": "..."}
GET  /health
```

No configuration needed beyond running the container. It auto-handles challenges.

---

## Unpackerr — Archive Extraction

### What It Does
Monitors Sonarr/Radarr/Lidarr download queues and automatically extracts compressed archives (.rar, .zip, etc.) so the *arr apps can import them.

### Configuration (Environment Variables)
```bash
# Sonarr integration
UN_SONARR_0_URL=http://host:8989
UN_SONARR_0_API_KEY=sonarr-key
UN_SONARR_0_PATHS_0=/downloads/tv

# Radarr integration
UN_RADARR_0_URL=http://host:7878
UN_RADARR_0_API_KEY=radarr-key
UN_RADARR_0_PATHS_0=/downloads/movies

# Optional: Lidarr
UN_LIDARR_0_URL=http://host:8686
UN_LIDARR_0_API_KEY=lidarr-key
```

### How It Works
1. Monitors *arr app queues via API
2. When a download completes with archives, extracts them
3. Notifies the *arr app to retry import
4. Cleans up extracted files after successful import

No manual intervention needed. Fully automated.

---

## Notifiarr — Unified Notifications

### What It Does
Routes notifications from all *arr services to Discord, Telegram, Slack, or other targets. Provides health monitoring, grab notifications, import confirmations.

### Setup
1. Run container (port 5454)
2. Open web UI at `http://host:5454`
3. Configure Discord webhook URL
4. Add *arr service URLs and API keys
5. Enable desired notification triggers

### Notification Types
- **Grabs**: When content is grabbed from indexer
- **Imports**: When content is imported to library
- **Health**: Service health alerts
- **Upgrades**: When quality upgrades happen
- **Failures**: Download/import failures

### Discord Webhook Setup
1. Discord Server Settings → Integrations → Webhooks
2. Create webhook in desired channel
3. Copy webhook URL
4. Paste in Notifiarr settings

---

## Maintainerr — Library Cleanup

### What It Does
Automated library cleanup based on configurable rules. Identifies media that matches criteria (unwatched, old, low-rated) and manages deletion.

### Common Rules
- Delete movies unwatched for 180+ days
- Delete shows with all episodes watched 90+ days ago
- Delete movies rated below 5.0 and unwatched for 60 days
- Keep movies in specific Plex collections regardless
- Delete content not in any Trakt list

### API Endpoints
```
GET  /api/rules                   # List rules
POST /api/rules/run               # Run all rules
POST /api/rules/:id/run           # Run specific rule
GET  /api/rules/:id/media         # Media matched by rule
POST /api/rules/:id/exclusion     # Exclude media from rule
GET  /api/collections             # Managed collections
GET  /api/logs                    # Activity log
```

### Workflow
1. Create rules in web UI (http://host:6246)
2. Rules evaluate periodically
3. Matched media moves to a collection
4. After configurable grace period, media is deleted
5. Exclusions override rules for specific items

---

## Kometa (Plex Meta Manager) — Collections & Overlays

### What It Does
Automatically creates/manages Plex collections, applies poster overlays (4K badge, Dolby Atmos icon), and maintains metadata from external sources.

### Configuration (config.yml)
```yaml
libraries:
  Movies:
    collection_files:
      - default: basic      # Genre collections
      - default: imdb        # IMDb Top 250, Popular
      - default: tmdb        # TMDb trending
      - default: trakt       # Trakt lists
    overlay_files:
      - default: resolution  # 4K/1080p badges
      - default: audio_codec # Atmos/DTS-X badges
      - default: ratings     # IMDb/RT ratings
  TV Shows:
    collection_files:
      - default: basic
      - default: imdb
    overlay_files:
      - default: resolution
      - default: status      # Returning/Ended/Canceled

plex:
  url: http://host:32400
  token: your-plex-token

tmdb:
  apikey: your-tmdb-key       # Optional, for TMDb collections
  language: en
```

### Available Defaults
**Collections:**
basic, imdb, tmdb, trakt, flixpatrol, anidb, myanimelist, oscars, golden, spirit, separator

**Overlays:**
resolution, audio_codec, video_format, streaming, ratings, ribbon, status

### Running
```bash
# One-shot run
docker run --rm -v /config:/config kometateam/kometa:latest --run

# Scheduled (daily at 5 AM)
docker run -v /config:/config kometateam/kometa:latest --run-schedule "05:00"

# Specific library only
docker run --rm -v /config:/config kometateam/kometa:latest --run --run-libraries "Movies"
```

---

## Service Dependencies

```
Prowlarr ──→ Sonarr, Radarr (indexer sync)
FlareSolverr ──→ Prowlarr (Cloudflare proxy)
Recyclarr ──→ Sonarr, Radarr (quality profiles)
Unpackerr ──→ Sonarr, Radarr (archive extraction)
Notifiarr ──→ All *arr apps (notifications)
Maintainerr ──→ Plex, Sonarr, Radarr (cleanup)
Kometa ──→ Plex (collections/overlays)
```

## Docker Images
```
lscr.io/linuxserver/prowlarr:latest
ghcr.io/flaresolverr/flaresolverr:latest
ghcr.io/recyclarr/recyclarr:latest
ghcr.io/unpackerr/unpackerr:latest
golift/notifiarr:latest
ghcr.io/jorenn92/maintainerr:latest
kometateam/kometa:latest
```

### references/dashboard-templates.md

# Dashboard Templates

HTML/CSS templates and components for dashboard generation.

## Color Scheme (Dark Theme)

```css
/* Primary Colors */
--bg-primary: #1a1a2e;
--bg-secondary: #0f0f1e;
--bg-card: rgba(255, 255, 255, 0.05);
--border-color: rgba(255, 255, 255, 0.1);

/* Text Colors */
--text-primary: #e0e0e0;
--text-secondary: #aaa;
--text-muted: #666;

/* Accent Colors */
--accent-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
--accent-purple: #667eea;
--accent-violet: #764ba2;

/* Status Colors */
--status-ok: #10b981;
--status-warning: #f59e0b;
--status-error: #ef4444;
--status-info: #3b82f6;
```

## Card Component (CSS)

```css
.card {
  background: rgba(255, 255, 255, 0.05);
  border-radius: 12px;
  padding: 20px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  transition: transform 0.2s, box-shadow 0.2s;
}

.card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 16px rgba(0, 0, 0, 0.3);
}

.card-header {
  display: flex;
  align-items: center;
  margin-bottom: 15px;
  padding-bottom: 10px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.card-icon {
  font-size: 1.5em;
  margin-right: 10px;
}

.card-title {
  font-size: 1.2em;
  font-weight: 600;
}
```

## Progress Bar (Pure CSS)

```html
<div class="progress-bar">
  <div class="progress-fill" style="width: 75%">75%</div>
</div>

<style>
.progress-bar {
  width: 100%;
  height: 24px;
  background: rgba(0, 0, 0, 0.3);
  border-radius: 12px;
  overflow: hidden;
  margin: 10px 0;
  position: relative;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
  transition: width 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  font-size: 0.85em;
  font-weight: 600;
}
</style>
```

## Status Badge (CSS)

```html
<span class="status-badge status-ok">Healthy</span>
<span class="status-badge status-warning">Warning</span>
<span class="status-badge status-error">Error</span>
<span class="status-badge status-info">Info</span>

<style>
.status-badge {
  display: inline-block;
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 0.85em;
  font-weight: 600;
}

.status-ok { background: #10b981; color: #fff; }
.status-warning { background: #f59e0b; color: #fff; }
.status-error { background: #ef4444; color: #fff; }
.status-info { background: #3b82f6; color: #fff; }
</style>
```

## Pie Chart (Pure SVG)

```html
<svg viewBox="0 0 32 32" class="pie-chart">
  <!-- Background circle -->
  <circle r="16" cx="16" cy="16" fill="#1a1a2e" />
  
  <!-- Segment 1: 75% (stroke-dasharray: percentage 100-percentage) -->
  <circle r="5" cx="16" cy="16" 
    fill="transparent"
    stroke="#667eea"
    stroke-width="10"
    stroke-dasharray="75 25"
    transform="rotate(-90 16 16)" />
  
  <!-- Segment 2: 25% starts at 75% -->
  <circle r="5" cx="16" cy="16" 
    fill="transparent"
    stroke="#764ba2"
    stroke-width="10"
    stroke-dasharray="25 75"
    transform="rotate(180 16 16)" />
</svg>

<style>
.pie-chart {
  width: 100px;
  height: 100px;
}
</style>
```

## Bar Chart (Pure CSS)

```html
<div class="bar-chart">
  <div class="bar-item">
    <div class="bar-label">Movies</div>
    <div class="bar-container">
      <div class="bar-fill" style="width: 80%">1,234</div>
    </div>
  </div>
  <div class="bar-item">
    <div class="bar-label">TV Shows</div>
    <div class="bar-container">
      <div class="bar-fill" style="width: 60%">892</div>
    </div>
  </div>
  <div class="bar-item">
    <div class="bar-label">Music</div>
    <div class="bar-container">
      <div class="bar-fill" style="width: 40%">567</div>
    </div>
  </div>
</div>

<style>
.bar-chart {
  margin: 20px 0;
}

.bar-item {
  margin-bottom: 15px;
}

.bar-label {
  color: #aaa;
  font-size: 0.9em;
  margin-bottom: 5px;
}

.bar-container {
  width: 100%;
  height: 30px;
  background: rgba(0, 0, 0, 0.3);
  border-radius: 8px;
  overflow: hidden;
}

.bar-fill {
  height: 100%;
  background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  padding-left: 10px;
  color: #fff;
  font-weight: 600;
  font-size: 0.9em;
  transition: width 0.3s ease;
}
</style>
```

## Metric Card (Large Number Display)

```html
<div class="metric-card">
  <div class="metric-big">1,234</div>
  <div class="metric-label">Total Movies</div>
  <div class="metric-change positive">+12 this week</div>
</div>

<style>
.metric-card {
  text-align: center;
  padding: 20px;
}

.metric-big {
  font-size: 3em;
  font-weight: 700;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin-bottom: 10px;
}

.metric-label {
  color: #aaa;
  font-size: 0.9em;
  margin-bottom: 5px;
}

.metric-change {
  font-size: 0.85em;
  font-weight: 600;
}

.metric-change.positive { color: #10b981; }
.metric-change.negative { color: #ef4444; }
</style>
```

## Grid Layout

```css
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

/* Responsive breakpoints */
@media (max-width: 768px) {
  .grid {
    grid-template-columns: 1fr;
  }
}

@media (min-width: 1200px) {
  .grid {
    grid-template-columns: repeat(3, 1fr);
  }
}
```

## Stat Row (Key-Value Pair)

```html
<div class="stat-row">
  <span class="stat-label">Total Episodes</span>
  <span class="stat-value">4,567</span>
</div>

<style>
.stat-row {
  display: flex;
  justify-content: space-between;
  padding: 8px 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}

.stat-row:last-child {
  border-bottom: none;
}

.stat-label {
  color: #aaa;
}

.stat-value {
  font-weight: 600;
  color: #fff;
}
```

## Loading Spinner (Pure CSS)

```html
<div class="spinner"></div>

<style>
.spinner {
  width: 40px;
  height: 40px;
  border: 4px solid rgba(255, 255, 255, 0.1);
  border-top-color: #667eea;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}
</style>
```

## Timeline Component

```html
<div class="timeline">
  <div class="timeline-item">
    <div class="timeline-marker"></div>
    <div class="timeline-content">
      <div class="timeline-time">2 hours ago</div>
      <div class="timeline-text">Movie added: Dune Part Two</div>
    </div>
  </div>
  <div class="timeline-item">
    <div class="timeline-marker"></div>
    <div class="timeline-content">
      <div class="timeline-time">5 hours ago</div>
      <div class="timeline-text">Episode downloaded: Foundation S02E08</div>
    </div>
  </div>
</div>

<style>
.timeline {
  position: relative;
  padding-left: 30px;
}

.timeline::before {
  content: '';
  position: absolute;
  left: 8px;
  top: 0;
  bottom: 0;
  width: 2px;
  background: rgba(255, 255, 255, 0.1);
}

.timeline-item {
  position: relative;
  margin-bottom: 20px;
}

.timeline-marker {
  position: absolute;
  left: -26px;
  top: 4px;
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: #667eea;
  border: 2px solid #1a1a2e;
}

.timeline-content {
  padding-left: 10px;
}

.timeline-time {
  color: #888;
  font-size: 0.85em;
  margin-bottom: 4px;
}

.timeline-text {
  color: #e0e0e0;
}
</style>
```

## Responsive Dashboard Shell

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ClawARR Dashboard</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: linear-gradient(135deg, #1a1a2e 0%, #0f0f1e 100%);
      color: #e0e0e0;
      padding: 20px;
      min-height: 100vh;
    }
    
    .container {
      max-width: 1400px;
      margin: 0 auto;
    }
    
    header {
      text-align: center;
      margin-bottom: 30px;
      padding: 20px;
      background: rgba(255, 255, 255, 0.05);
      border-radius: 12px;
      border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    h1 {
      font-size: 2.5em;
      margin-bottom: 10px;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
    }
    
    .section {
      margin-bottom: 40px;
    }
    
    .section-title {
      font-size: 1.5em;
      margin-bottom: 15px;
      padding-left: 10px;
      border-left: 4px solid #667eea;
    }
    
    footer {
      text-align: center;
      padding: 20px;
      color: #666;
      font-size: 0.9em;
    }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <h1>📊 ClawARR Dashboard</h1>
      <p>Media Stack Monitoring</p>
    </header>
    
    <div class="section">
      <h2 class="section-title">Your Content Here</h2>
      <!-- Cards, charts, stats go here -->
    </div>
    
    <footer>
      <p>ClawARR Suite Dashboard • Auto-generated</p>
    </footer>
  </div>
</body>
</html>
```

## Usage in Scripts

When generating dashboards from bash scripts:

1. **Inline all CSS** - No external stylesheets
2. **No CDN dependencies** - Self-contained HTML
3. **Use data URIs for images** if needed (base64 encoded)
4. **Fallback fonts** - Use system font stack
5. **Progressive enhancement** - Work without JavaScript

Example placeholder replacement pattern:
```bash
cat > output.html << 'EOF'
<div class="stat-value">PLACEHOLDER_VALUE</div>
EOF

sed -i '' "s/PLACEHOLDER_VALUE/$actual_value/g" output.html
```

## Accessibility Considerations

- Use semantic HTML tags (`<header>`, `<section>`, `<footer>`)
- Ensure sufficient color contrast (WCAG AA: 4.5:1 for normal text)
- Provide text alternatives for visual data (e.g., table fallback for charts)
- Support keyboard navigation where applicable
- Responsive design for mobile/tablet viewing

## Browser Compatibility

These templates are tested and work in:
- Safari 14+
- Chrome 90+
- Firefox 88+
- Edge 90+

All styles use standard CSS (no vendor prefixes needed for modern browsers).

### references/prompts.md

# Suggested Agent Prompts

Natural-language prompts that users can give their AI agent to leverage the ClawARR Suite skill.

## Library Exploration

**"Show me what's downloading right now"**
- Use: `scripts/queue.sh` or `scripts/downloads.sh active`
- Returns current download queue across Radarr/Sonarr and SABnzbd status

**"What movies were added this week?"**
- Use: `scripts/library.sh recent radarr 7`
- Shows recently added movies (last 7 days)

**"What TV shows were added in the last 30 days?"**
- Use: `scripts/library.sh recent sonarr 30`

**"Find all 720p movies that could be upgraded to 4K"**
- Use: `scripts/library.sh quality radarr`
- Shows quality profile breakdown; cross-reference with wanted list

**"Show missing episodes for all monitored shows"**
- Use: `scripts/library.sh missing sonarr`
- Lists all missing/wanted episodes

**"What's coming out this week?"**
- Use: `scripts/manage.sh calendar all 7`
- Shows upcoming releases (movies + TV) for next 7 days

**"How much disk space am I using per library?"**
- Use: `scripts/library.sh disk all`
- Disk usage breakdown by root folder for all *arr apps

**"Show me my genre distribution"**
- Use: `scripts/library.sh genres radarr` or `scripts/library.sh genres sonarr`
- Top genres in your library

**"What content am I monitoring but haven't downloaded?"**
- Use: `scripts/library.sh nofiles radarr` or `scripts/library.sh nofiles sonarr`
- Monitored content with no files on disk

**"Give me library stats for everything"**
- Use: `scripts/library.sh stats all`
- Complete statistics across Radarr, Sonarr, Lidarr

## Analytics & Viewing

**"What are the most watched shows this month?"**
- Use: `scripts/analytics.sh most-watched month`
- Top movies and TV shows by play count (last 30 days)

**"Show my Plex viewing stats for the last 30 days"**
- Use: `scripts/analytics.sh user-stats` or `scripts/analytics.sh most-watched month`

**"Who's watching right now?"**
- Use: `scripts/analytics.sh activity`
- Current active Plex streams

**"What were my peak watching hours this month?"**
- Use: `scripts/analytics.sh peak-hours`
- Hourly breakdown of viewing activity

**"What did [user] watch recently?"**
- Use: `scripts/analytics.sh history 20` (then filter by user)
- Recent watch history

**"What genres are most popular?"**
- Use: `scripts/analytics.sh popular-genres month`
- Genre popularity based on play counts

**"What was recently added to Plex?"**
- Use: `scripts/analytics.sh recent-added 20`

## Request Management

**"Approve all pending Overseerr requests"**
- Use: `scripts/requests.sh list pending` then loop `scripts/requests.sh approve <id>`

**"Show pending media requests"**
- Use: `scripts/requests.sh list pending`

**"Deny request 123 because quality is too low"**
- Use: `scripts/requests.sh deny 123 "Quality too low, please search for better release"`

**"What's the status of request 456?"**
- Use: `scripts/requests.sh info 456`

**"How many requests do we have total?"**
- Use: `scripts/requests.sh stats`
- Complete request statistics

## Content Management

**"Add Dune Part Two in 4K to Radarr"**
- Use: `scripts/manage.sh add-movie "Dune Part Two" 4` (where 4 is quality profile ID)
- Or interactive: `scripts/manage.sh add-movie "Dune Part Two"` and select profile

**"Add Foundation TV series to Sonarr"**
- Use: `scripts/manage.sh add-series "Foundation"`

**"Remove movie ID 123 from Radarr"**
- Use: `scripts/manage.sh remove radarr 123`

**"Show all wanted content"**
- Use: `scripts/manage.sh wanted all`
- Missing movies and episodes

**"What's the download history for the last week?"**
- Use: `scripts/manage.sh history radarr 50`
- Recent downloads/imports

**"Refresh metadata for Radarr"**
- Use: `scripts/manage.sh refresh radarr`

**"Trigger rename for movie ID 789"**
- Use: `scripts/manage.sh rename radarr 789`

## Subtitles

**"What subtitles are missing?"**
- Use: `scripts/subtitles.sh wanted`
- Missing subtitles for both movies and TV

**"Show recent subtitle downloads"**
- Use: `scripts/subtitles.sh history 20`

**"Search for subtitles for series ID 456"**
- Use: `scripts/subtitles.sh search series 456`

**"What languages are configured for subtitles?"**
- Use: `scripts/subtitles.sh languages`

## Indexers & Downloads

**"Test all my indexers"**
- Use: `scripts/indexers.sh test`
- Tests connectivity for all Prowlarr indexers

**"Show indexer performance stats"**
- Use: `scripts/indexers.sh stats`
- Query counts, success rates

**"List all configured indexers"**
- Use: `scripts/indexers.sh list`

**"What's the current download speed?"**
- Use: `scripts/downloads.sh speed`
- SABnzbd current speed

**"Pause downloads"**
- Use: `scripts/downloads.sh pause`

**"Resume downloads"**
- Use: `scripts/downloads.sh resume`

**"Show SABnzbd download history"**
- Use: `scripts/downloads.sh history 30`

## Dashboard & Reporting

**"Generate a dashboard of my media library"**
- Use: `scripts/dashboard.sh`
- Creates self-contained HTML dashboard with all stats

**"Show me the health of all services"**
- Use: `scripts/status.sh`
- Health check across all configured *arr apps

**"Run diagnostics on my stack"**
- Use: `scripts/diagnose.sh`
- Automated troubleshooting and health checks

**"Discover what services are running on my media server"**
- Use: `scripts/discover.sh <host-ip>`

## Bulk Operations

**"Find and upgrade all 720p content to 1080p"**
1. `scripts/library.sh quality radarr` — identify 720p content
2. Manually update quality profiles in Radarr UI or via API
3. `scripts/manage.sh wanted radarr` — trigger searches

**"Add all items from Overseerr pending queue to Radarr/Sonarr"**
1. `scripts/requests.sh list pending`
2. Loop through and approve: `scripts/requests.sh approve <id>`

**"Clean up unmonitored content"**
1. `scripts/library.sh unmonitored radarr`
2. Review list, then remove via `scripts/manage.sh remove radarr <id>`

## Maintenance

**"Check for stale Docker mounts"**
- Use: `scripts/diagnose.sh`
- Detects containers with stale mount points after host reboot

**"Show disk usage warnings"**
- Use: `scripts/library.sh disk all`

**"Verify all services are healthy"**
- Use: `scripts/status.sh`

## Setup & Configuration

**"Set up ClawARR Suite for the first time"**
- Use: `scripts/setup.sh <host-ip>`
- Guided setup wizard

**"Discover services on my NAS at 192.168.1.100"**
- Use: `scripts/discover.sh 192.168.1.100`

## Advanced Workflows

**"Show me sci-fi movies added this year that are missing"**
1. `scripts/library.sh genres radarr` — confirm sci-fi genre exists
2. Combine with API calls to filter by year and missing status
3. Or use `scripts/manage.sh wanted radarr` and manually filter

**"Generate weekly viewing report"**
1. `scripts/analytics.sh most-watched week`
2. `scripts/analytics.sh user-stats`
3. Combine into formatted report

**"Auto-approve requests from trusted users"**
1. `scripts/requests.sh list pending`
2. Parse JSON output, filter by user
3. Approve matching requests

## Tips for Natural Prompts

- Be specific about time ranges: "last week", "last 30 days", "this month"
- Mention app names when relevant: "Radarr", "Sonarr", "Tautulli"
- Use domain language: "movies", "series", "episodes", "subtitles"
- Combine operations: "Show missing 4K movies added in the last month"

The agent should translate natural language to the appropriate script + arguments.

### references/setup-guide.md

# Setup Guide

Step-by-step setup instructions for ClawARR Suite across common platforms.

## Table of Contents
- [Docker Compose](#docker-compose)
- [Unraid](#unraid)
- [Synology DSM](#synology-dsm)
- [Bare Metal](#bare-metal)
- [First-Time Configuration](#first-time-configuration)

---

## Docker Compose

Recommended setup using docker-compose for maximum flexibility and portability.

### Prerequisites

```bash
# Install Docker & Docker Compose
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Add user to docker group
sudo usermod -aG docker $USER
newgrp docker

# Verify
docker --version
docker-compose --version
```

### Directory Structure

```bash
mkdir -p /mnt/storage/{media,downloads,appdata}
cd /mnt/storage

# Media structure
mkdir -p media/{movies,tv,music,books}

# Download structure
mkdir -p downloads/{movies,tv,music,books}

# Appdata for configs
mkdir -p appdata/{radarr,sonarr,lidarr,readarr,prowlarr,bazarr,overseerr,plex,tautulli,qbittorrent}
```

### docker-compose.yml

Create `/opt/media-stack/docker-compose.yml`:

```yaml
version: "3.8"

x-common: &common
  restart: unless-stopped
  environment:
    - PUID=1000
    - PGID=1000
    - TZ=America/Chicago

services:
  radarr:
    <<: *common
    image: lscr.io/linuxserver/radarr:latest
    container_name: radarr
    volumes:
      - /mnt/storage/appdata/radarr:/config
      - /mnt/storage/media/movies:/movies
      - /mnt/storage/downloads:/downloads
    ports:
      - "7878:7878"

  sonarr:
    <<: *common
    image: lscr.io/linuxserver/sonarr:latest
    container_name: sonarr
    volumes:
      - /mnt/storage/appdata/sonarr:/config
      - /mnt/storage/media/tv:/tv
      - /mnt/storage/downloads:/downloads
    ports:
      - "8989:8989"

  lidarr:
    <<: *common
    image: lscr.io/linuxserver/lidarr:latest
    container_name: lidarr
    volumes:
      - /mnt/storage/appdata/lidarr:/config
      - /mnt/storage/media/music:/music
      - /mnt/storage/downloads:/downloads
    ports:
      - "8686:8686"

  readarr:
    <<: *common
    image: lscr.io/linuxserver/readarr:develop
    container_name: readarr
    volumes:
      - /mnt/storage/appdata/readarr:/config
      - /mnt/storage/media/books:/books
      - /mnt/storage/downloads:/downloads
    ports:
      - "8787:8787"

  prowlarr:
    <<: *common
    image: lscr.io/linuxserver/prowlarr:latest
    container_name: prowlarr
    volumes:
      - /mnt/storage/appdata/prowlarr:/config
    ports:
      - "9696:9696"

  bazarr:
    <<: *common
    image: lscr.io/linuxserver/bazarr:latest
    container_name: bazarr
    volumes:
      - /mnt/storage/appdata/bazarr:/config
      - /mnt/storage/media/movies:/movies
      - /mnt/storage/media/tv:/tv
    ports:
      - "6767:6767"

  overseerr:
    <<: *common
    image: lscr.io/linuxserver/overseerr:latest
    container_name: overseerr
    volumes:
      - /mnt/storage/appdata/overseerr:/config
    ports:
      - "5055:5055"

  qbittorrent:
    <<: *common
    image: lscr.io/linuxserver/qbittorrent:latest
    container_name: qbittorrent
    volumes:
      - /mnt/storage/appdata/qbittorrent:/config
      - /mnt/storage/downloads:/downloads
    ports:
      - "8080:8080"
      - "6881:6881"
      - "6881:6881/udp"

  plex:
    <<: *common
    image: lscr.io/linuxserver/plex:latest
    container_name: plex
    network_mode: host
    volumes:
      - /mnt/storage/appdata/plex:/config
      - /mnt/storage/media:/media
    environment:
      - VERSION=docker
      - PLEX_CLAIM=claim-xxxxxxxxxxxx  # Get from plex.tv/claim

  tautulli:
    <<: *common
    image: lscr.io/linuxserver/tautulli:latest
    container_name: tautulli
    volumes:
      - /mnt/storage/appdata/tautulli:/config
    ports:
      - "8181:8181"
```

### Start Stack

```bash
cd /opt/media-stack
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f radarr
```

### Set Permissions

```bash
sudo chown -R 1000:1000 /mnt/storage
sudo chmod -R 775 /mnt/storage
```

---

## Unraid

Unraid users can use Community Applications (CA) for easy installation.

### Install Apps via Community Applications

1. Open Unraid web UI → Apps
2. Search and install each app:
   - **Radarr** (by binhex or linuxserver)
   - **Sonarr** (by binhex or linuxserver)
   - **Lidarr** (by linuxserver)
   - **Readarr** (by linuxserver)
   - **Prowlarr** (by linuxserver)
   - **Bazarr** (by linuxserver)
   - **Overseerr** (by linuxserver)
   - **qBittorrent** (by binhex)
   - **Plex** (official)
   - **Tautulli** (by linuxserver)

### Recommended Paths

Configure each container with consistent paths:

**Storage:**
- Media: `/mnt/user/media/`
  - Movies: `/mnt/user/media/movies/`
  - TV: `/mnt/user/media/tv/`
  - Music: `/mnt/user/media/music/`
  - Books: `/mnt/user/media/books/`
- Downloads: `/mnt/user/downloads/`
- Appdata: `/mnt/user/appdata/<appname>/`

**Container paths (map to above):**
- `/movies` → `/mnt/user/media/movies`
- `/tv` → `/mnt/user/media/tv`
- `/music` → `/mnt/user/media/music`
- `/books` → `/mnt/user/media/books`
- `/downloads` → `/mnt/user/downloads`

### User/Group Settings

Set consistent PUID/PGID across all containers:
- PUID: `99` (default Unraid nobody user)
- PGID: `100` (default Unraid users group)

### Network

Use bridge networking for all except Plex:
- **Most apps:** Bridge mode
- **Plex:** Host mode (for discovery)

---

## Synology DSM

Run *arr stack on Synology NAS using Docker.

### Enable Docker

1. Package Center → Search "Docker"
2. Install "Container Manager" (Docker)

### Create Folders

File Station → Create structure:
```
/volume1/docker/
  ├── radarr/
  ├── sonarr/
  ├── lidarr/
  ├── prowlarr/
  ├── overseerr/
  └── ...

/volume1/media/
  ├── movies/
  ├── tv/
  ├── music/
  └── books/

/volume1/downloads/
```

### Import Compose File

1. Container Manager → Project → Create
2. Project name: `media-stack`
3. Paste docker-compose.yml (see Docker Compose section above)
4. Adjust paths:
   - `/mnt/storage` → `/volume1`
   - PUID/PGID: Use your Synology user ID (usually 1026+)

Find your UID:
```bash
# SSH into Synology
ssh admin@synology-ip

# Get UID
id
```

### Network Configuration

1. Control Panel → Network → Network Interface
2. Note your NAS IP (e.g., 192.168.1.100)
3. Access apps via `http://192.168.1.100:<port>`

### Firewall Rules

Control Panel → Security → Firewall → Edit Rules → Create:
- Ports: 7878, 8989, 8686, 8787, 9696, 6767, 5055, 8080, 32400, 8181
- Source IP: Your local network (192.168.1.0/24)

---

## Bare Metal

Install directly on Linux server without containers.

### System Requirements

- Ubuntu 20.04+ or Debian 11+
- 2GB RAM minimum (4GB recommended)
- 20GB storage for apps
- Separate storage for media

### Install Dependencies

```bash
sudo apt update
sudo apt install -y curl wget sqlite3 mediainfo
```

### Install Radarr

```bash
# Add repository
sudo apt install -y gnupg
sudo apt-key adv --keyserver hkp://keyserver.ubuntu.com:80 --recv-keys 0xA236C58F409091A18ACA53CBEBFF6B99D9B78493
echo "deb https://radarr.servarr.com/apt/ubuntu focal main" | sudo tee /etc/apt/sources.list.d/radarr.list

# Install
sudo apt update
sudo apt install radarr

# Enable service
sudo systemctl enable --now radarr

# Access at http://localhost:7878
```

### Install Sonarr

```bash
sudo apt-key adv --keyserver hkp://keyserver.ubuntu.com:80 --recv-keys 0x2009837CBFFD68F45BC180471F4F90DE2A9B4BF8
echo "deb https://apt.sonarr.tv/ubuntu focal main" | sudo tee /etc/apt/sources.list.d/sonarr.list
sudo apt update
sudo apt install sonarr
sudo systemctl enable --now sonarr
```

### Install Others

**Lidarr:**
```bash
curl -s https://lidarr.audio/install.sh | sudo bash
sudo systemctl enable --now lidarr
```

**Prowlarr:**
```bash
wget https://github.com/Prowlarr/Prowlarr/releases/download/v1.15.0.4308/Prowlarr.master.1.15.0.4308.linux-core-x64.tar.gz
tar -xvzf Prowlarr*.tar.gz -C /opt/
sudo chown -R $USER:$USER /opt/Prowlarr

# Create systemd service
sudo tee /etc/systemd/system/prowlarr.service > /dev/null <<EOF
[Unit]
Description=Prowlarr
After=network.target

[Service]
Type=simple
User=$USER
ExecStart=/opt/Prowlarr/Prowlarr -nobrowser -data=/home/$USER/.config/Prowlarr
Restart=on-failure

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable --now prowlarr
```

### User Permissions

```bash
# Create media user
sudo useradd -r -s /bin/false media

# Set ownership
sudo chown -R media:media /mnt/media
sudo chown -R media:media /mnt/downloads

# Add your user to media group
sudo usermod -aG media $USER
```

---

## First-Time Configuration

After installation on any platform:

### 1. Get API Keys

Use ClawARR discovery:
```bash
export CLAWARR_HOST=192.168.1.100
scripts/discover.sh $CLAWARR_HOST
```

Get API keys via `/initialize.js`:
```bash
# Radarr
curl -s http://192.168.1.100:7878/initialize.js | grep -o "apiKey: '[^']*'" | cut -d"'" -f2

# Sonarr
curl -s http://192.168.1.100:8989/initialize.js | grep -o "apiKey: '[^']*'" | cut -d"'" -f2

# Repeat for Lidarr (8686), Readarr (8787), Prowlarr (9696)
```

Or get from config files:
```bash
# Docker
docker exec radarr cat /config/config.xml | grep ApiKey

# Unraid
cat /mnt/user/appdata/radarr/config.xml | grep ApiKey

# Synology
cat /volume1/docker/radarr/config.xml | grep ApiKey

# Bare metal
cat ~/.config/Radarr/config.xml | grep ApiKey
```

### 2. Configure Prowlarr (Indexers)

1. Open Prowlarr web UI (http://host:9696)
2. Settings → General → Copy API Key
3. Indexers → Add Indexer → Search for indexers
4. Add public indexers or configure private trackers
5. Apps → Add Application:
   - Type: Radarr
   - Prowlarr Server: http://localhost:9696
   - Radarr Server: http://radarr:7878 (Docker) or http://localhost:7878
   - API Key: (Radarr API key)
   - Sync Level: Full Sync
6. Repeat for Sonarr, Lidarr, Readarr

### 3. Configure Download Client

**qBittorrent:**
1. Open qBittorrent (http://host:8080)
2. Default login: admin/adminadmin (change immediately!)
3. Tools → Options:
   - Downloads → Default Save Path: `/downloads` (Docker) or full path
   - Downloads → Category: Create categories for movies, tv, music, books
   - Web UI → Enable authentication

**Add to Radarr:**
1. Settings → Download Clients → Add → qBittorrent
2. Host: `qbittorrent` (Docker) or `localhost`
3. Port: 8080
4. Username/Password: (qBittorrent credentials)
5. Category: `movies`
6. Test → Save

Repeat for Sonarr (category: `tv`), Lidarr (category: `music`), etc.

### 4. Configure Quality Profiles

**Radarr:**
1. Settings → Profiles → Add
2. Name: "HD"
   - Allowed: Bluray-1080p, WEB-1080p
   - Upgrade Until: Bluray-1080p
3. Name: "4K"
   - Allowed: Bluray-2160p, WEB-2160p

**Sonarr:**
1. Settings → Profiles → Add
2. Name: "HD-1080p"
   - Allowed: HDTV-1080p, WEB-1080p, Bluray-1080p
   - Upgrade Until: Bluray-1080p

### 5. Add Root Folders

**Radarr:**
- Settings → Media Management → Root Folders → Add Root Folder
- Path: `/movies` (Docker) or `/mnt/media/movies` (full path)

**Sonarr:**
- Path: `/tv` or `/mnt/media/tv`

**Lidarr:**
- Path: `/music` or `/mnt/media/music`

### 6. Configure Plex

1. Open Plex (http://host:32400/web)
2. Sign in with Plex account
3. Add Libraries:
   - Movies → `/media/movies` (Docker) or `/mnt/storage/media/movies`
   - TV Shows → `/media/tv`
   - Music → `/media/music`

Get Plex token for API:
1. Play any item in Plex web
2. Click ⋮ → Get Info → View XML
3. URL contains: `X-Plex-Token=xxxxxxxxxxxx`
4. Save this token

### 7. Configure Overseerr

1. Open Overseerr (http://host:5055)
2. Sign in with Plex
3. Settings → Plex:
   - Server: Select your Plex server
   - Libraries: Select Movies & TV Shows
4. Settings → Services:
   - Add Radarr:
     - Default: Yes
     - Server: http://radarr:7878 (Docker) or http://localhost:7878
     - API Key: (Radarr key)
     - Root Folder: /movies
     - Quality Profile: HD
   - Add Sonarr:
     - Server: http://sonarr:8989
     - API Key: (Sonarr key)
     - Root Folder: /tv
     - Quality Profile: HD-1080p

### 8. Test with ClawARR

```bash
# Set environment
export CLAWARR_HOST=192.168.1.100
export RADARR_KEY=xxxx
export SONARR_KEY=yyyy
export OVERSEERR_KEY=zzzz

# Check status
scripts/status.sh

# Search
scripts/search.sh "dune" movie

# Check queue
scripts/queue.sh
```

### 9. Store Configuration

Create `.env` file:
```bash
# ~/.clawarr.env
CLAWARR_HOST=192.168.1.100
SONARR_KEY=abc123...
RADARR_KEY=def456...
LIDARR_KEY=ghi789...
READARR_KEY=jkl012...
PROWLARR_KEY=mno345...
BAZARR_KEY=pqr678...
OVERSEERR_KEY=stu901...
PLEX_TOKEN=vwx234...
TAUTULLI_KEY=yz567...
```

Source before using scripts:
```bash
source ~/.clawarr.env
scripts/status.sh
```

---

## Troubleshooting Setup

### Services Not Starting

**Check logs:**
```bash
# Docker
docker logs radarr

# Bare metal
sudo journalctl -u radarr -f
```

### Can't Access Web UI

**Check firewall:**
```bash
# Ubuntu/Debian
sudo ufw status
sudo ufw allow 7878

# Check if port is listening
sudo netstat -tlnp | grep 7878
```

### Permission Errors

**Docker:**
```bash
sudo chown -R 1000:1000 /mnt/storage
```

**Bare metal:**
```bash
sudo chown -R media:media /mnt/media
sudo chmod -R 775 /mnt/media
```

### Import Not Working

See [Common Issues](common-issues.md) for detailed troubleshooting.

---

## Next Steps

After setup:
1. ✅ Run `scripts/diagnose.sh` to verify everything
2. ✅ Test adding content via Overseerr
3. ✅ Monitor first download to ensure import works
4. ✅ Set up Bazarr for subtitles
5. ✅ Configure Tautulli for Plex stats

Enjoy your fully automated media stack! 🎬📺🎵

### references/tracker-apis.md

# Media Tracker API Reference

## Trakt.tv API

**Base URL:** `https://api.trakt.tv`
**API Version:** 2
**Authentication:** OAuth 2.0 (device code flow)
**Rate Limits:** 1000 requests per 5 minutes (generous)

### Authentication Flow

1. **Generate Device Code**
   - POST `/oauth/device/code`
   - Body: `{"client_id": "YOUR_CLIENT_ID"}`
   - Returns: `device_code`, `user_code`, `verification_url`

2. **User Authorization**
   - User visits `verification_url` and enters `user_code`

3. **Poll for Token**
   - POST `/oauth/device/token`
   - Body: `{"code": "DEVICE_CODE", "client_id": "...", "client_secret": "..."}`
   - Returns: `access_token`, `refresh_token`, `expires_in`

4. **Refresh Token**
   - POST `/oauth/token`
   - Body: `{"refresh_token": "...", "client_id": "...", "client_secret": "...", "grant_type": "refresh_token"}`

### Common Endpoints

**User Profile & Stats:**
- GET `/users/settings` - Current user settings (authenticated)
- GET `/users/{username}` - Public user profile
- GET `/users/{username}/stats` - User statistics

**History & Watching:**
- GET `/users/me/watching` - Currently watching
- GET `/users/me/history` - Watch history (supports filtering by type)
- GET `/users/me/history/movies?limit=20` - Movie history
- GET `/users/me/history/shows?limit=20` - Show history

**Scrobbling:**
- POST `/scrobble/start` - Start watching
- POST `/scrobble/pause` - Pause playback
- POST `/scrobble/stop` - Finish watching
- Body: `{"movie": {"ids": {"trakt": 123}}, "progress": 75}`

**Check-in:**
- POST `/checkin` - Check in to something
- Body: `{"movie": {"ids": {"trakt": 123}}}`

**Lists:**
- GET `/users/me/watchlist` - Watchlist
- GET `/users/me/collection` - Collection
- POST `/sync/watchlist` - Add to watchlist
- POST `/sync/collection` - Add to collection
- Body: `{"movies": [{"ids": {"trakt": 123}}]}`

**Ratings:**
- GET `/users/me/ratings` - All ratings
- GET `/users/me/ratings/movies` - Movie ratings
- POST `/sync/ratings` - Add ratings
- Body: `{"movies": [{"ids": {"trakt": 123}, "rating": 8}]}`

**Discovery:**
- GET `/recommendations/movies?limit=20` - Personalized recommendations
- GET `/movies/trending?limit=20` - Trending movies
- GET `/movies/popular?limit=20` - Popular movies
- GET `/calendars/my/movies/{start_date}/{days}` - Movie calendar

**Search:**
- GET `/search/movie?query=inception&year=2010` - Search movies
- GET `/search/show?query=breaking+bad` - Search shows

**Sync:**
- POST `/sync/history` - Add watch history
- Body: `{"movies": [{"ids": {"trakt": 123}, "watched_at": "2024-01-01T12:00:00.000Z"}]}`

### Headers Required

```
Content-Type: application/json
Authorization: Bearer {access_token}
trakt-api-version: 2
trakt-api-key: {client_id}
```

### ID Types Supported

- `trakt` - Trakt ID (integer)
- `imdb` - IMDb ID (tt#######)
- `tmdb` - TMDb ID
- `slug` - Trakt slug (url-friendly-title)

## Simkl API

**Base URL:** `https://api.simkl.com`
**Authentication:** OAuth 2.0 (authorization code flow)
**Rate Limits:** Varies by endpoint

### Authentication Flow

1. **Generate Authorization URL**
   - User visits: `https://simkl.com/oauth/authorize?response_type=code&client_id=...&redirect_uri=...`

2. **Exchange Code for Token**
   - POST `/oauth/token`
   - Body: `{"code": "...", "client_id": "...", "client_secret": "...", "grant_type": "authorization_code"}`

### Common Endpoints

**User:**
- GET `/users/settings` - Current user settings

**History:**
- GET `/sync/all-items/movies/watched` - Watched movies
- GET `/sync/all-items/shows/watched` - Watched shows
- GET `/sync/all-items/anime/watched` - Watched anime

**Watchlist:**
- GET `/sync/watchlist/movies` - Movie watchlist
- GET `/sync/watchlist/shows` - Show watchlist

**Sync:**
- POST `/sync/history` - Add watch history
- POST `/sync/watched` - Mark as watched

### Headers Required

```
Content-Type: application/json
Authorization: Bearer {access_token}
simkl-api-key: {client_id}
```

## Letterboxd API

**Base URL:** `https://api.letterboxd.com/api/v0`
**Authentication:** OAuth 2.0 (requires API application approval)
**Status:** Requires approved API access

### CSV Import/Export Format

Letterboxd supports CSV import/export for diary entries:

**CSV Header:**
```
Date,Letterboxd URI,Name,Year,Directors,Rating,Rewatch,Tags,Watched Date
```

**Example Row:**
```
2024-01-15,,Inception,2010,Christopher Nolan,5,No,mind-bending,2024-01-15
```

**Rating Scale:** 0.5 to 5 stars (in 0.5 increments)

### Public Profile Scraping

Public profiles are accessible at:
- `https://letterboxd.com/{username}/`
- `https://letterboxd.com/{username}/films/diary/`

Note: Web scraping is fragile and subject to change. Official API preferred.

## TV Time

**Status:** No public API available

### Export Format

TV Time provides CSV export at:
- `https://www.tvtime.com/export`

Export contains:
- Show name
- Episode watched
- Date watched

## Plex + Tautulli Integration

### Tautulli History Endpoint

**Get Watch History:**
```
GET http://{host}:8181/api/v2?apikey={key}&cmd=get_history&length=500
```

Returns:
```json
{
  "response": {
    "data": {
      "data": [
        {
          "date": 1704470400,
          "full_title": "Inception (2010)",
          "media_type": "movie",
          "watched_status": 1,
          "year": 2010,
          "title": "Inception"
        }
      ]
    }
  }
}
```

### Mapping Strategy

**Movies:**
1. Extract title + year from Tautulli
2. Search Trakt/Simkl by title + year
3. Match best result
4. Sync using matched ID

**TV Shows:**
1. Extract show title + season + episode
2. Search tracker by show title
3. Match episode by season/episode number
4. Sync episode watch status

### Rate Limiting Best Practices

When syncing large libraries:
- Batch API calls where possible
- Add 0.5-1 second delay between searches
- Cache matched IDs to avoid re-searching
- Use bulk sync endpoints when available

## Error Handling

### Common HTTP Status Codes

- **200** - Success
- **201** - Created
- **204** - Success (no content)
- **400** - Bad request (invalid data)
- **401** - Unauthorized (invalid/expired token)
- **404** - Not found
- **409** - Conflict (already exists)
- **420** - Account limit exceeded
- **422** - Validation error
- **429** - Rate limit exceeded
- **500** - Server error
- **502** - Bad gateway
- **503** - Service unavailable

### Retry Strategy

1. **401 Unauthorized** - Refresh token, retry once
2. **429 Rate Limit** - Wait and exponentially backoff
3. **5xx Server Error** - Retry with backoff (max 3 attempts)
4. **Other errors** - Report and skip item

## Best Practices

### Token Management

- Store tokens in `~/.config/clawarr/` with 600 permissions
- Auto-refresh tokens before expiry
- Include created_at and expires_at timestamps

### ID Caching

For sync operations, maintain a local cache:
```json
{
  "inception_2010": {
    "trakt": 16662,
    "simkl": 5,
    "tmdb": 27205,
    "imdb": "tt1375666"
  }
}
```

### Sync State

Track last sync time to avoid re-syncing:
```json
{
  "last_sync": {
    "plex_to_trakt": 1704470400,
    "trakt_to_letterboxd": 1704380400
  }
}
```

### Rate Limit Compliance

- Respect `X-RateLimit-*` headers
- Implement exponential backoff
- Use bulk endpoints for large operations
- Cache results where possible

## Testing Endpoints

### Public Test Endpoints (no auth required)

**Trakt:**
- GET `/movies/trending?limit=5`
- GET `/search/movie?query=inception`

**Simkl:**
- Requires API key but no user auth for search

### Development Tips

1. Use `curl -v` to inspect headers
2. Save sample responses for offline testing
3. Test with small datasets first
4. Validate JSON payloads before sending
5. Log all API errors for debugging

### references/traktarr-retraktarr.md

# Traktarr & Retraktarr Guide

## Overview

**Traktarr** and **Retraktarr** are automation tools that bridge Trakt.tv with Radarr/Sonarr, creating a two-way sync system for your media library and watchlists.

### Traktarr (Trakt → Radarr/Sonarr)

**Purpose:** Automatically add content from Trakt lists to your *arr apps for download.

**Use Cases:**
- Auto-add trending/popular movies and shows
- Monitor custom Trakt lists (e.g., "Must Watch 2024")
- Import watchlist items automatically
- Add content from public curated lists
- Scheduled automation via cron

**Example Workflow:**
1. You add movies to your Trakt watchlist
2. Traktarr runs every 6 hours (via cron)
3. New watchlist items are added to Radarr
4. Radarr downloads them automatically
5. You never manually add content again

### Retraktarr (Radarr/Sonarr → Trakt)

**Purpose:** Sync your Radarr/Sonarr library to Trakt as public or private lists.

**Use Cases:**
- Share your library as a public Trakt list
- Keep Trakt lists in sync with your collection
- Create backup lists of your library
- Share recommendations with friends
- Track library size over time

**Example Workflow:**
1. You add movies to Radarr
2. Retraktarr runs daily (via cron)
3. New library items appear in your Trakt list
4. Friends can see/follow your public list
5. Your Trakt profile reflects your actual library

## Installation

### Method 1: pip (Recommended)

```bash
# Install traktarr
pip3 install --user traktarr

# Install retraktarr
pip3 install --user retraktarr

# Verify installation
traktarr --version
retraktarr --version
```

### Method 2: Git Clone (Development)

**Traktarr:**
```bash
git clone https://github.com/l3uddz/traktarr.git
cd traktarr
pip3 install -r requirements.txt
python3 traktarr.py --version
```

**Retraktarr:**
```bash
git clone https://github.com/l3uddz/retraktarr.git
cd retraktarr
pip3 install -r requirements.txt
python3 retraktarr.py --version
```

### Installation Locations

When installed via pip with `--user`:
- **Linux/macOS:** `~/.local/bin/traktarr`, `~/.local/bin/retraktarr`
- **Add to PATH:** `export PATH="$HOME/.local/bin:$PATH"`

When cloned from git:
- Scripts run from their directory: `python3 traktarr.py` or `python3 retraktarr.py`

## Configuration

### Traktarr Config

**Location:** `~/.config/traktarr/config.json`

**Minimal Config:**
```json
{
  "core": {
    "debug": false
  },
  "trakt": {
    "client_id": "YOUR_TRAKT_CLIENT_ID",
    "client_secret": "YOUR_TRAKT_CLIENT_SECRET"
  },
  "radarr": {
    "url": "http://localhost:7878",
    "api_key": "YOUR_RADARR_KEY",
    "root_folder": "/movies",
    "quality_profile": "HD-1080p",
    "minimum_availability": "released"
  },
  "sonarr": {
    "url": "http://localhost:8989",
    "api_key": "YOUR_SONARR_KEY",
    "root_folder": "/tv",
    "quality_profile": "HD-1080p",
    "language_profile": "English"
  },
  "filters": {
    "movies": {
      "allowed_countries": ["us", "gb", "ca"],
      "allowed_languages": ["en"],
      "blacklisted_genres": ["anime"],
      "blacklisted_min_year": 1990,
      "rating_limit": 5.0
    },
    "shows": {
      "allowed_countries": ["us", "gb", "ca"],
      "allowed_languages": ["en"],
      "blacklisted_genres": ["anime"],
      "blacklisted_networks": [],
      "rating_limit": 5.0
    }
  },
  "automatic": {
    "movies": {
      "anticipated": 10,
      "trending": 5,
      "popular": 5,
      "boxoffice": 5
    },
    "shows": {
      "anticipated": 10,
      "trending": 5,
      "popular": 5
    }
  }
}
```

**Key Settings:**

- **`root_folder`** - Where media is stored (must match Radarr/Sonarr root folder)
- **`quality_profile`** - Quality to download (must exist in Radarr/Sonarr)
- **`minimum_availability`** - When to download movies: `announced`, `in_cinemas`, `released`, `predb`
- **`filters`** - Prevent unwanted content from being added
- **`automatic`** - How many items to add from each list type

**Common Filter Options:**

```json
"filters": {
  "movies": {
    "allowed_countries": ["us", "gb", "ca", "au"],
    "allowed_languages": ["en"],
    "blacklisted_genres": ["anime", "documentary"],
    "blacklisted_min_year": 2000,
    "blacklisted_max_year": 2025,
    "rating_limit": 6.0,
    "blacklisted_tmdb_ids": [12345, 67890],
    "runtime_limit": 30
  }
}
```

### Retraktarr Config

**Location:** `~/.config/retraktarr/config.json`

**Minimal Config:**
```json
{
  "core": {
    "debug": false
  },
  "trakt": {
    "client_id": "YOUR_TRAKT_CLIENT_ID",
    "client_secret": "YOUR_TRAKT_CLIENT_SECRET"
  },
  "radarr": {
    "url": "http://localhost:7878",
    "api_key": "YOUR_RADARR_KEY",
    "list_name": "radarr-library",
    "list_privacy": "private"
  },
  "sonarr": {
    "url": "http://localhost:8989",
    "api_key": "YOUR_SONARR_KEY",
    "list_name": "sonarr-library",
    "list_privacy": "private"
  },
  "sync": {
    "interval_hours": 24,
    "remove_from_trakt": false
  }
}
```

**Key Settings:**

- **`list_name`** - Name of Trakt list to create/update
- **`list_privacy`** - `public`, `private`, or `friends`
- **`interval_hours`** - How often to sync (for automatic mode)
- **`remove_from_trakt`** - Remove items from Trakt list if deleted from *arr

**Privacy Options:**

- **`public`** - Anyone can see the list
- **`private`** - Only you can see it
- **`friends`** - Only Trakt friends can see it

## Usage

### Traktarr Commands

**Manual Add from Trakt Lists:**

```bash
# Add 10 anticipated movies to Radarr
traktarr movies -t anticipated --add-limit 10

# Add 5 trending shows to Sonarr
traktarr shows -t trending --add-limit 5

# Add from popular list
traktarr movies -t popular --add-limit 20

# Add from box office
traktarr movies -t boxoffice --add-limit 10

# Add from your personal watchlist
traktarr movies -t watchlist --add-limit 50

# Add from custom Trakt list
traktarr movies -l username/list-name --add-limit 10
```

**List Types:**
- `anticipated` - Most anticipated upcoming releases
- `trending` - Currently trending
- `popular` - Most popular overall
- `boxoffice` - Top box office (movies only)
- `watched` - Most watched this week
- `played` - Most played this week
- `watchlist` - Your personal Trakt watchlist

**Automatic Mode (run via cron):**

```bash
# Run automatic sync based on config.json settings
traktarr run

# This will add content from all enabled lists in config
```

**Using ClawARR Script:**

```bash
# Check status
./trakt.sh traktarr-status

# Add content
./trakt.sh traktarr-add movies trending 10
./trakt.sh traktarr-add shows popular 5

# Configure
./trakt.sh traktarr-config
```

### Retraktarr Commands

**Manual Sync:**

```bash
# Sync movies only
retraktarr sync --movies

# Sync shows only
retraktarr sync --shows

# Sync both
retraktarr sync
```

**Using ClawARR Script:**

```bash
# Check status
./trakt.sh retraktarr-status

# Sync library
./trakt.sh retraktarr-sync all
./trakt.sh retraktarr-sync movies
./trakt.sh retraktarr-sync shows

# Configure
./trakt.sh retraktarr-config
```

## Automation with Cron

### Traktarr Cron Schedule

**Every 6 hours (recommended for automatic mode):**

```bash
# Edit crontab
crontab -e

# Add line:
0 */6 * * * /home/user/.local/bin/traktarr run >> /var/log/traktarr.log 2>&1
```

**Daily at 2am:**

```bash
0 2 * * * /home/user/.local/bin/traktarr run >> /var/log/traktarr.log 2>&1
```

**Multiple targeted runs:**

```bash
# Trending movies every 12 hours
0 */12 * * * /home/user/.local/bin/traktarr movies -t trending --add-limit 5

# Anticipated shows daily
0 3 * * * /home/user/.local/bin/traktarr shows -t anticipated --add-limit 10

# Personal watchlist every 4 hours
0 */4 * * * /home/user/.local/bin/traktarr movies -t watchlist --add-limit 20
```

### Retraktarr Cron Schedule

**Daily sync at 3am:**

```bash
# Edit crontab
crontab -e

# Add line:
0 3 * * * /home/user/.local/bin/retraktarr sync >> /var/log/retraktarr.log 2>&1
```

**Every 12 hours:**

```bash
0 */12 * * * /home/user/.local/bin/retraktarr sync >> /var/log/retraktarr.log 2>&1
```

**Weekly (Sundays at 4am):**

```bash
0 4 * * 0 /home/user/.local/bin/retraktarr sync >> /var/log/retraktarr.log 2>&1
```

## Common Patterns

### Pattern 1: Curated Auto-Add

**Goal:** Automatically add high-quality content from multiple sources

**Traktarr Config:**
```json
"automatic": {
  "movies": {
    "anticipated": 15,
    "trending": 10,
    "popular": 5,
    "boxoffice": 5
  },
  "shows": {
    "anticipated": 10,
    "trending": 5,
    "popular": 3
  }
}
```

**Cron:** Every 12 hours
```bash
0 */12 * * * traktarr run
```

### Pattern 2: Watchlist-Only

**Goal:** Only add items you manually curate in your Trakt watchlist

**Traktarr Config:**
```json
"automatic": {
  "movies": {
    "watchlist": 100
  },
  "shows": {
    "watchlist": 50
  }
}
```

**Cron:** Every 4 hours (near real-time)
```bash
0 */4 * * * traktarr run
```

### Pattern 3: Custom List Following

**Goal:** Follow curated public lists from trusted users

**Command:**
```bash
# Add from specific user's list
traktarr movies -l username/best-movies-2024 --add-limit 50
```

**Cron:** Daily
```bash
0 2 * * * traktarr movies -l username/best-movies-2024 --add-limit 10
```

### Pattern 4: Quality-First

**Goal:** Only add highly-rated recent content

**Filters:**
```json
"filters": {
  "movies": {
    "rating_limit": 7.5,
    "blacklisted_min_year": 2020,
    "allowed_countries": ["us", "gb"]
  }
}
```

### Pattern 5: Two-Way Sync

**Goal:** Keep Trakt and Radarr/Sonarr perfectly in sync

**Setup:**
1. Traktarr runs every 6 hours (adds from Trakt → Arr)
2. Retraktarr runs daily (syncs Arr → Trakt)
3. Result: Both stay in sync

**Cron:**
```bash
# Traktarr every 6 hours
0 */6 * * * traktarr run

# Retraktarr daily at 3am
0 3 * * * retraktarr sync
```

## Troubleshooting

### Traktarr Issues

**Problem:** Traktarr adds content I don't want

**Solution:** Tighten filters in config.json
```json
"filters": {
  "movies": {
    "rating_limit": 7.0,
    "blacklisted_genres": ["horror", "anime"],
    "allowed_languages": ["en"]
  }
}
```

**Problem:** Traktarr not adding anything

**Solutions:**
1. Check filters aren't too strict
2. Verify Radarr/Sonarr API keys
3. Check root folder exists and is writable
4. Verify quality profile exists in Radarr/Sonarr
5. Run with `--debug` flag for verbose logging

**Problem:** "Quality profile not found"

**Solution:** Get exact profile name from Radarr/Sonarr:
```bash
# List Radarr quality profiles
curl -H "X-Api-Key: KEY" http://HOST:7878/api/v3/qualityprofile | jq '.[] | .name'

# Update config.json with exact match
```

**Problem:** Items added but not downloading

**Issue:** This is Radarr/Sonarr behavior, not Traktarr
**Check:**
1. Indexers are working
2. Quality profile allows downloads
3. Content is available
4. Disk space available

### Retraktarr Issues

**Problem:** List not appearing on Trakt

**Solutions:**
1. Check authentication (re-auth if needed)
2. Verify list privacy setting
3. Check Trakt API rate limits
4. Run with `--debug` for errors

**Problem:** Duplicate items in list

**Solution:** Delete and recreate list, or manually clean via Trakt web UI

**Problem:** Items not removed from Trakt when deleted from Arr

**Setting:** Enable in config:
```json
"sync": {
  "remove_from_trakt": true
}
```

## Best Practices

### 1. Start Conservative

Begin with small limits and strict filters:
```json
"automatic": {
  "movies": {
    "trending": 5,
    "popular": 3
  }
}
```

### 2. Use Appropriate Intervals

- **Trending lists:** Check every 6-12 hours
- **Watchlist:** Check every 2-4 hours (if actively managing)
- **Anticipated:** Once daily is enough
- **Retraktarr sync:** Once daily is sufficient

### 3. Monitor Disk Usage

Traktarr can add a LOT of content. Set limits to avoid filling your drives:
```json
"automatic": {
  "movies": {
    "trending": 5,  // Not 50!
    "popular": 3
  }
}
```

### 4. Test Filters First

Before automating, test filter combinations manually:
```bash
# Dry run (if supported)
traktarr movies -t trending --add-limit 10 --dry-run
```

### 5. Separate Quality Profiles

Create separate Radarr/Sonarr quality profiles for Traktarr-added content if you want different quality for auto-added items vs manual adds.

### 6. Review Periodically

Check what Traktarr is adding:
```bash
# View recent Radarr additions
curl -H "X-Api-Key: KEY" http://HOST:7878/api/v3/movie | jq '.[] | select(.added > "2024-01-01") | .title'
```

### 7. Backup Configs

Keep backups of working configurations:
```bash
cp ~/.config/traktarr/config.json ~/traktarr-config-backup.json
cp ~/.config/retraktarr/config.json ~/retraktarr-config-backup.json
```

## Integration with ClawARR Scripts

The ClawARR suite provides convenient wrappers:

### Quick Setup
```bash
./trackers.sh setup
# Choose option 5 (Traktarr) or 6 (Retraktarr)
```

### Status Checks
```bash
./trakt.sh traktarr-status
./trakt.sh retraktarr-status
./trackers.sh status  # Shows all tracker statuses
```

### Adding Content
```bash
./trakt.sh traktarr-add movies trending 10
./trakt.sh traktarr-add shows anticipated 5
```

### Syncing
```bash
./trakt.sh retraktarr-sync all
```

### Configuration
```bash
./trakt.sh traktarr-config
./trakt.sh retraktarr-config
```

## Example Complete Setup

### Step 1: Install Tools
```bash
pip3 install --user traktarr retraktarr
export PATH="$HOME/.local/bin:$PATH"
```

### Step 2: Configure via ClawARR
```bash
cd /path/to/clawarr-suite/scripts
./trackers.sh setup  # Option 1 (Trakt auth)
./trackers.sh setup  # Option 5 (Traktarr config)
./trackers.sh setup  # Option 6 (Retraktarr config)
```

### Step 3: Test Manually
```bash
./trakt.sh traktarr-add movies trending 3
./trakt.sh retraktarr-sync movies
```

### Step 4: Verify in Radarr/Sonarr
Check that movies were added to Radarr

### Step 5: Set Up Automation
```bash
crontab -e

# Add:
0 */6 * * * $HOME/.local/bin/traktarr run >> /var/log/traktarr.log 2>&1
0 3 * * * $HOME/.local/bin/retraktarr sync >> /var/log/retraktarr.log 2>&1
```

### Step 6: Monitor Logs
```bash
tail -f /var/log/traktarr.log
tail -f /var/log/retraktarr.log
```

## Resources

### Official Documentation
- **Traktarr:** https://github.com/l3uddz/traktarr
- **Retraktarr:** https://github.com/l3uddz/retraktarr
- **Trakt API:** https://trakt.docs.apiary.io/

### Community
- Reddit: r/radarr, r/sonarr, r/trakt
- Discord: Radarr/Sonarr official servers

### Related Tools
- **Plex-Trakt-Sync:** Sync Plex watch history to Trakt
- **Tautulli:** Plex monitoring and notifications
- **Overseerr:** Request management

## Summary

**Traktarr** and **Retraktarr** create a powerful automation loop:

1. You curate content on Trakt (or let Trakt's algorithms help)
2. Traktarr pulls from Trakt → adds to Radarr/Sonarr
3. Radarr/Sonarr download the content
4. Retraktarr pushes your library back to Trakt as lists
5. Friends can follow your lists and discover your collection

**Key Benefits:**
- Hands-off content discovery and addition
- Share your library publicly without exposing your server
- Keep Trakt as the "source of truth" for what you want
- Automate 90% of content management

**Key Risks:**
- Can add too much content (use filters!)
- May add low-quality content (set rating limits)
- Requires monitoring initially to dial in settings

Start small, monitor closely, and gradually expand as you find the right balance for your setup.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "omiron33",
  "slug": "clawarr-suite",
  "displayName": "ClawARR Suite",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771307744886,
    "commit": "https://github.com/openclaw/skills/commit/93f14f431b331e865bb4778c68983917d71e1bf3"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770986964047,
      "commit": "https://github.com/openclaw/skills/commit/697e9008648aa10029c8d1d26d67f80e362e7e61"
    }
  ]
}
```

### openclaw.plugin.json

```json
{
  "id": "clawarr-suite",
  "name": "ClawARR Suite",
  "description": "Unified control surface for self-hosted media stacks (Arr suite + Overseerr + Plex/Tautulli)",
  "configSchema": {
    "type": "object",
    "additionalProperties": true,
    "properties": {
      "enabled": { "type": "boolean", "default": true }
    }
  }
}
```

### scripts/analytics.sh

```shell
#!/usr/bin/env bash
# analytics.sh - Rich viewing analytics from Tautulli and Plex
# Usage: analytics.sh <command> [options]
#
# Commands:
#   activity                    - Currently watching / active streams
#   history [count]             - Watch history (default: 20)
#   most-watched [period]       - Most watched content (week/month/year, default: month)
#   popular-genres [period]     - Most popular genres
#   peak-hours                  - Peak watching hours breakdown
#   user-stats [user]           - User activity summary (default: all)
#   library-stats               - Plex library section statistics
#   recent-added [count]        - Recently added to Plex (default: 10)
#   play-totals                 - Total play count and duration

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
TAUTULLI_KEY="${TAUTULLI_KEY:-}"
PLEX_TOKEN="${PLEX_TOKEN:-}"

if [[ -z "$HOST" ]]; then
  echo "❌ Error: CLAWARR_HOST not set"
  exit 1
fi

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required"
  exit 1
fi

show_help() {
  head -n 18 "$0" | grep "^#" | sed 's/^# \?//'
  exit 0
}

# Helper: call Tautulli API
tautulli_api() {
  local cmd=$1
  shift
  local params="$*"
  
  if [[ -z "$TAUTULLI_KEY" ]]; then
    echo "❌ TAUTULLI_KEY not set"
    return 1
  fi
  
  local url="http://${HOST}:8181/api/v2?apikey=${TAUTULLI_KEY}&cmd=${cmd}"
  if [[ -n "$params" ]]; then
    url="${url}&${params}"
  fi
  
  curl -sf "$url"
}

# Helper: call Plex API
plex_api() {
  local endpoint=$1
  
  if [[ -z "$PLEX_TOKEN" ]]; then
    echo "❌ PLEX_TOKEN not set"
    return 1
  fi
  
  curl -sf -H "X-Plex-Token: ${PLEX_TOKEN}" -H "Accept: application/json" \
    "http://${HOST}:32400${endpoint}"
}

# Command: activity (current streams)
cmd_activity() {
  echo "🎬 Current Activity"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local data
  data=$(tautulli_api "get_activity")
  
  local stream_count
  stream_count=$(echo "$data" | jq -r '.response.data.stream_count')
  
  if [[ "$stream_count" == "0" ]]; then
    echo "  No active streams"
    echo ""
    return
  fi
  
  echo "  Active Streams: $stream_count"
  echo ""
  
  echo "$data" | jq -r '.response.data.sessions[] | "  \(.user) → \(.full_title)\n    [\(.state | ascii_upcase)] \(.progress_percent)% • \(.transcode_decision)"'
  echo ""
}

# Command: history
cmd_history() {
  local count="${1:-20}"
  
  echo "📜 Watch History (Last $count)"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local data
  data=$(tautulli_api "get_history" "length=${count}")
  
  echo "$data" | jq -r '.response.data.data[] | "\(.date | tonumber | strftime("%Y-%m-%d %H:%M"))  \(.user) watched \(.full_title)"'
  echo ""
}

# Command: most-watched
cmd_most_watched() {
  local period="${1:-month}"
  local time_range=30
  
  case "$period" in
    week)  time_range=7 ;;
    month) time_range=30 ;;
    year)  time_range=365 ;;
    *)
      echo "❌ Invalid period. Use: week, month, or year"
      exit 1
      ;;
  esac
  
  echo "🏆 Most Watched (Last $period)"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  # Movies
  echo ""
  echo "Movies:"
  local movies
  movies=$(tautulli_api "get_home_stats" "time_range=${time_range}&stats_type=plays&stats_count=10&stat_id=popular_movies")
  echo "$movies" | jq -r '.response.data[0].rows[]? | "  \(.title) - \(.total_plays) plays"' 2>/dev/null || echo "  No data"
  
  # TV Shows
  echo ""
  echo "TV Shows:"
  local shows
  shows=$(tautulli_api "get_home_stats" "time_range=${time_range}&stats_type=plays&stats_count=10&stat_id=popular_tv")
  echo "$shows" | jq -r '.response.data[0].rows[]? | "  \(.title) - \(.total_plays) plays"' 2>/dev/null || echo "  No data"
  
  echo ""
}

# Command: popular genres
cmd_popular_genres() {
  local period="${1:-month}"
  local time_range=30
  
  case "$period" in
    week)  time_range=7 ;;
    month) time_range=30 ;;
    year)  time_range=365 ;;
  esac
  
  echo "🎭 Most Popular Genres (Last $period)"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  # Get history and extract genres
  local data
  data=$(tautulli_api "get_history" "length=200")
  
  echo "$data" | jq -r '.response.data.data[] | .genres' | \
    tr '|' '\n' | sort | uniq -c | sort -rn | head -15 | \
    while read -r count genre; do
      printf "  %-25s %5d plays\n" "$genre" "$count"
    done
  
  echo ""
}

# Command: peak hours
cmd_peak_hours() {
  echo "⏰ Peak Watching Hours"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local data
  data=$(tautulli_api "get_plays_by_hour_of_day" "time_range=30")
  
  echo "$data" | jq -r '.response.data[] | "\(.hour):00 - \((.plays | tonumber)) plays"' | \
    sort -t'-' -k2 -rn | head -24
  
  echo ""
}

# Command: user stats
cmd_user_stats() {
  local user="${1:-}"
  
  if [[ -z "$user" ]]; then
    echo "👥 All Users Activity Summary"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    local users
    users=$(tautulli_api "get_users")
    
    echo "$users" | jq -r '.response.data[] | "\(.friendly_name):\n  Total Plays: \(.plays)\n  Duration: \(.duration / 3600 | floor)h \(((.duration % 3600) / 60) | floor)m\n"'
  else
    echo "👤 User Stats: $user"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    # Get user ID first
    local users
    users=$(tautulli_api "get_users")
    local user_id
    user_id=$(echo "$users" | jq -r ".response.data[] | select(.friendly_name == \"$user\") | .user_id")
    
    if [[ -z "$user_id" ]]; then
      echo "❌ User not found: $user"
      return 1
    fi
    
    local stats
    stats=$(tautulli_api "get_user_watch_time_stats" "user_id=${user_id}")
    
    echo "$stats" | jq -r '.response.data[] | "  \(.query_days) days: \(.total_plays) plays, \(.total_time / 3600 | floor)h \(((.total_time % 3600) / 60) | floor)m"'
  fi
  
  echo ""
}

# Command: library stats
cmd_library_stats() {
  echo "📚 Plex Library Statistics"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  if [[ -z "$PLEX_TOKEN" ]]; then
    echo "❌ PLEX_TOKEN not set"
    return 1
  fi
  
  local sections
  sections=$(plex_api "/library/sections")
  
  echo "$sections" | jq -r '.MediaContainer.Directory[] | "\(.title):\n  Type: \(.type)\n  Items: \(if .Location then .Location[0].id else "N/A" end)\n"'
  
  # Alternative: use Tautulli
  local taut_libs
  taut_libs=$(tautulli_api "get_libraries")
  
  echo ""
  echo "Library Details (from Tautulli):"
  echo "$taut_libs" | jq -r '.response.data[] | "  \(.section_name): \(.count) items (\(.section_type))"'
  
  echo ""
}

# Command: recently added
cmd_recent_added() {
  local count="${1:-10}"
  
  echo "🆕 Recently Added to Plex (Last $count)"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local data
  data=$(tautulli_api "get_recently_added" "count=${count}")
  
  echo "$data" | jq -r '.response.data.recently_added[] | "\(.added_at | tonumber | strftime("%Y-%m-%d"))  \(.title) (\(.year // "N/A"))"'
  
  echo ""
}

# Command: play totals
cmd_play_totals() {
  echo "📊 Total Play Statistics"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local stats
  stats=$(tautulli_api "get_home_stats" "time_range=0&stats_count=1")
  
  # Extract total plays and duration from various stat types
  echo "$stats" | jq -r '.response.data[] | 
    if .rows then
      "  \(.stat_id): \(.rows[0].total_plays // 0) plays, \((.rows[0].total_duration // 0) / 3600 | floor)h total"
    else
      empty
    end' | head -10
  
  echo ""
  
  # Get overall server stats
  local activity
  activity=$(tautulli_api "get_activity")
  echo "Current Bandwidth: $(echo "$activity" | jq -r '.response.data.total_bandwidth') kbps"
  echo ""
}

# Main command router
COMMAND="${1:-help}"

case "$COMMAND" in
  activity)        cmd_activity ;;
  history)         cmd_history "${2:-20}" ;;
  most-watched)    cmd_most_watched "${2:-month}" ;;
  popular-genres)  cmd_popular_genres "${2:-month}" ;;
  peak-hours)      cmd_peak_hours ;;
  user-stats)      cmd_user_stats "${2:-}" ;;
  library-stats)   cmd_library_stats ;;
  recent-added)    cmd_recent_added "${2:-10}" ;;
  play-totals)     cmd_play_totals ;;
  help|--help|-h)  show_help ;;
  *)
    echo "❌ Unknown command: $COMMAND"
    echo "Run '$0 help' for usage"
    exit 1
    ;;
esac
```

### scripts/dashboard.sh

```shell
#!/usr/bin/env bash
# dashboard.sh - Generate premium self-contained HTML dashboard
# Usage: dashboard.sh [output_file]
#
# Generates a comprehensive 1440p-optimized HTML dashboard with:
# - Hero stats with SVG progress rings
# - Library health with quality distribution charts
# - Active streams and download queue
# - Service health grid with response times
# - Analytics with sparklines and donut charts
# - Recent additions and watch history
#
# Output defaults to: clawarr-dashboard.html

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
SONARR_KEY="${SONARR_KEY:-}"
RADARR_KEY="${RADARR_KEY:-}"
TAUTULLI_KEY="${TAUTULLI_KEY:-}"
SABNZBD_KEY="${SABNZBD_KEY:-}"
PROWLARR_KEY="${PROWLARR_KEY:-}"
OVERSEERR_KEY="${OVERSEERR_KEY:-}"
BAZARR_KEY="${BAZARR_KEY:-}"
PLEX_TOKEN="${PLEX_TOKEN:-}"

OUTPUT_FILE="${1:-clawarr-dashboard.html}"

if [[ -z "$HOST" ]]; then
  echo "❌ Error: CLAWARR_HOST not set"
  exit 1
fi

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required"
  exit 1
fi

echo "📊 Generating ClawARR Premium Dashboard (1440p optimized)..."
echo "   Host: $HOST"
echo "   Output: $OUTPUT_FILE"
echo ""

# API helper for *arr apps with response time measurement
api_call() {
  local app=$1
  local endpoint=$2
  local key="" port="" api_ver=""
  
  case "$app" in
    radarr)   key="$RADARR_KEY"; port=7878; api_ver="v3" ;;
    sonarr)   key="$SONARR_KEY"; port=8989; api_ver="v3" ;;
    prowlarr) key="$PROWLARR_KEY"; port=9696; api_ver="v1" ;;
    bazarr)   key="$BAZARR_KEY"; port=6767; api_ver="" ;;
    *) echo "{}"; return 1 ;;
  esac
  
  [[ -z "$key" ]] && echo "{}" && return 1
  
  local url="http://${HOST}:${port}/api/${api_ver}${endpoint}"
  if [[ "$app" == "bazarr" ]]; then
    url="http://${HOST}:${port}/api${endpoint}"
  fi
  
  curl -sf -H "X-Api-Key: $key" "$url" 2>/dev/null || echo "{}"
}

# Measure API response time (using curl's time_total)
measure_response_time() {
  local url=$1
  local auth_header=${2:-}
  
  local time_ms
  if [[ -n "$auth_header" ]]; then
    time_ms=$(curl -sf -o /dev/null -w "%{time_total}" -H "$auth_header" "$url" 2>/dev/null || echo "0")
  else
    time_ms=$(curl -sf -o /dev/null -w "%{time_total}" "$url" 2>/dev/null || echo "0")
  fi
  
  if [[ "$time_ms" == "0" || -z "$time_ms" ]]; then
    echo "N/A"
  else
    # Convert seconds to milliseconds and round
    echo "$time_ms" | awk '{printf "%.0f", $1 * 1000}'
  fi
}

# Collect data
echo "📡 Collecting data from services..."

# Initialize all variables with defaults
RADARR_TOTAL=0 RADARR_MONITORED=0 RADARR_DOWNLOADED=0 RADARR_MISSING=0 RADARR_SIZE=0 RADARR_SIZE_GB=0 RADARR_DOWNLOADING=0
SONARR_TOTAL=0 SONARR_MONITORED=0 SONARR_SIZE=0 SONARR_SIZE_GB=0 SONARR_DOWNLOADING=0 SONARR_EPISODES=0 SONARR_EPISODE_FILES=0
SABNZBD_SPEED="0 B/s" SABNZBD_SIZE_LEFT="0 B" SABNZBD_TIME_LEFT="0:00:00" SABNZBD_PAUSED="false" SABNZBD_ITEMS=0
TAUTULLI_STREAMS=0
OVERSEERR_PENDING=0 OVERSEERR_TOTAL=0
PROWLARR_TOTAL=0 PROWLARR_ENABLED=0
BAZARR_TOTAL=0

RADARR_MOVIES="{}" SONARR_SERIES="{}" RADARR_QUEUE="{}" SONARR_QUEUE="{}"
RADARR_RECENT="[]" SONARR_RECENT="[]"
TAUTULLI_ACTIVITY="{}" TAUTULLI_HISTORY="{}" TAUTULLI_PLAYS="[]"
SABNZBD_QUEUE="{}"

# Quality distribution variables
QUAL_4K=0 QUAL_1080P=0 QUAL_720P=0 QUAL_SD=0

# Genre data
GENRE_DATA=""

# Radarr stats
if [[ -n "$RADARR_KEY" ]]; then
  echo "  • Radarr..."
  RADARR_MOVIES=$(api_call radarr "/movie")
  RADARR_QUEUE=$(api_call radarr "/queue")
  RADARR_RECENT=$(api_call radarr "/movie" | jq '[.[] | select(.hasFile == true)] | sort_by(.added) | reverse | .[0:10]')
  
  RADARR_TOTAL=$(echo "$RADARR_MOVIES" | jq 'length')
  RADARR_MONITORED=$(echo "$RADARR_MOVIES" | jq '[.[] | select(.monitored == true)] | length')
  RADARR_DOWNLOADED=$(echo "$RADARR_MOVIES" | jq '[.[] | select(.hasFile == true)] | length')
  RADARR_MISSING=$(echo "$RADARR_MOVIES" | jq '[.[] | select(.monitored == true and .hasFile == false)] | length')
  RADARR_SIZE=$(echo "$RADARR_MOVIES" | jq '[.[] | select(.hasFile == true) | .sizeOnDisk] | add // 0')
  RADARR_SIZE_GB=$(echo "scale=1; $RADARR_SIZE / 1073741824" | bc 2>/dev/null || echo "0")
  RADARR_DOWNLOADING=$(echo "$RADARR_QUEUE" | jq 'if .records then .records | length else 0 end')
  
  # Quality distribution from Radarr
  QUAL_4K=$(echo "$RADARR_MOVIES" | jq '[.[] | select(.hasFile == true) | select(.movieFile.quality.quality.resolution >= 2160)] | length')
  QUAL_1080P=$(echo "$RADARR_MOVIES" | jq '[.[] | select(.hasFile == true) | select(.movieFile.quality.quality.resolution == 1080)] | length')
  QUAL_720P=$(echo "$RADARR_MOVIES" | jq '[.[] | select(.hasFile == true) | select(.movieFile.quality.quality.resolution == 720)] | length')
  QUAL_SD=$(echo "$RADARR_MOVIES" | jq '[.[] | select(.hasFile == true) | select(.movieFile.quality.quality.resolution < 720)] | length')
  
  # Genre distribution (top 5)
  GENRE_DATA=$(echo "$RADARR_MOVIES" | jq -r '[.[] | .genres[]?] | group_by(.) | map({genre: .[0], count: length}) | sort_by(.count) | reverse | .[0:5] | map("\(.genre):\(.count)") | join(",")')
fi

# Sonarr stats
if [[ -n "$SONARR_KEY" ]]; then
  echo "  • Sonarr..."
  SONARR_SERIES=$(api_call sonarr "/series")
  SONARR_QUEUE=$(api_call sonarr "/queue")
  SONARR_RECENT=$(api_call sonarr "/episode" | jq '[.[] | select(.hasFile == true)] | sort_by(.airDateUtc) | reverse | .[0:10]')
  
  SONARR_TOTAL=$(echo "$SONARR_SERIES" | jq 'length')
  SONARR_MONITORED=$(echo "$SONARR_SERIES" | jq '[.[] | select(.monitored == true)] | length')
  SONARR_SIZE=$(echo "$SONARR_SERIES" | jq '[.[] | .statistics.sizeOnDisk] | add // 0')
  SONARR_SIZE_GB=$(echo "scale=1; $SONARR_SIZE / 1073741824" | bc 2>/dev/null || echo "0")
  SONARR_DOWNLOADING=$(echo "$SONARR_QUEUE" | jq 'if .records then .records | length else 0 end')
  SONARR_EPISODES=$(echo "$SONARR_SERIES" | jq '[.[] | .statistics.episodeCount] | add // 0')
  SONARR_EPISODE_FILES=$(echo "$SONARR_SERIES" | jq '[.[] | .statistics.episodeFileCount] | add // 0')
fi

# SABnzbd stats
if [[ -n "$SABNZBD_KEY" ]]; then
  echo "  • SABnzbd..."
  SABNZBD_QUEUE=$(curl -sf "http://${HOST}:38080/api?apikey=${SABNZBD_KEY}&mode=queue&output=json" 2>/dev/null || echo '{}')
  SABNZBD_SPEED=$(echo "$SABNZBD_QUEUE" | jq -r '.queue.speed // "0 B/s"')
  SABNZBD_SIZE_LEFT=$(echo "$SABNZBD_QUEUE" | jq -r '.queue.sizeleft // "0 B"')
  SABNZBD_TIME_LEFT=$(echo "$SABNZBD_QUEUE" | jq -r '.queue.timeleft // "0:00:00"')
  SABNZBD_PAUSED=$(echo "$SABNZBD_QUEUE" | jq -r '.queue.paused // false')
  SABNZBD_ITEMS=$(echo "$SABNZBD_QUEUE" | jq '.queue.slots | length')
fi

# Tautulli stats
if [[ -n "$TAUTULLI_KEY" ]]; then
  echo "  • Tautulli..."
  TAUTULLI_ACTIVITY=$(curl -sf "http://${HOST}:8181/api/v2?apikey=${TAUTULLI_KEY}&cmd=get_activity" 2>/dev/null || echo '{}')
  TAUTULLI_HISTORY=$(curl -sf "http://${HOST}:8181/api/v2?apikey=${TAUTULLI_KEY}&cmd=get_history&length=10" 2>/dev/null || echo '{}')
  TAUTULLI_PLAYS=$(curl -sf "http://${HOST}:8181/api/v2?apikey=${TAUTULLI_KEY}&cmd=get_plays_by_date&time_range=30" 2>/dev/null | jq -r '.response.data.series_1_data // []')
  
  TAUTULLI_STREAMS=$(echo "$TAUTULLI_ACTIVITY" | jq -r '.response.data.stream_count // 0')
fi

# Overseerr stats
if [[ -n "$OVERSEERR_KEY" ]]; then
  echo "  • Overseerr..."
  OVERSEERR_REQUESTS=$(curl -sf -H "X-Api-Key: $OVERSEERR_KEY" "http://${HOST}:5055/api/v1/request?take=100" 2>/dev/null || echo '{}')
  OVERSEERR_PENDING=$(echo "$OVERSEERR_REQUESTS" | jq '[.results[]? | select(.media.status == 2)] | length')
  OVERSEERR_TOTAL=$(echo "$OVERSEERR_REQUESTS" | jq '.results | length')
fi

# Prowlarr indexers
if [[ -n "$PROWLARR_KEY" ]]; then
  echo "  • Prowlarr..."
  PROWLARR_INDEXERS=$(api_call prowlarr "/indexer")
  PROWLARR_TOTAL=$(echo "$PROWLARR_INDEXERS" | jq 'length')
  PROWLARR_ENABLED=$(echo "$PROWLARR_INDEXERS" | jq '[.[] | select(.enable == true)] | length')
fi

# Bazarr stats
if [[ -n "$BAZARR_KEY" ]]; then
  echo "  • Bazarr..."
  BAZARR_STATUS=$(api_call bazarr "/system/status")
  BAZARR_TOTAL=$(echo "$BAZARR_STATUS" | jq -r '.data // 0')
fi

# Service health checks
echo "  • Measuring service response times..."
SONARR_RT=$(measure_response_time "http://${HOST}:8989/api/v3/health" "X-Api-Key: $SONARR_KEY")
RADARR_RT=$(measure_response_time "http://${HOST}:7878/api/v3/health" "X-Api-Key: $RADARR_KEY")
PLEX_RT=$(measure_response_time "http://${HOST}:32400/identity" "")
TAUTULLI_RT=$(measure_response_time "http://${HOST}:8181/api/v2?cmd=arnold" "")
SABNZBD_RT=$(measure_response_time "http://${HOST}:38080/api?mode=version" "")
OVERSEERR_RT=$(measure_response_time "http://${HOST}:5055/api/v1/status" "")
PROWLARR_RT=$(measure_response_time "http://${HOST}:9696/api/v1/health" "X-Api-Key: $PROWLARR_KEY")
BAZARR_RT=$(measure_response_time "http://${HOST}:6767/api/system/status" "X-Api-Key: $BAZARR_KEY")

# Calculate total storage
TOTAL_SIZE_GB=$(echo "scale=1; $RADARR_SIZE_GB + $SONARR_SIZE_GB" | bc)
TOTAL_STORAGE_TB=24  # Estimated based on typical NAS setups (can be made dynamic via df)
TOTAL_USED_TB=$(echo "scale=2; $TOTAL_SIZE_GB / 1024" | bc)

# Calculate percentages
if [[ $RADARR_MONITORED -gt 0 ]]; then
  RADARR_PERCENT=$(echo "scale=1; ($RADARR_DOWNLOADED * 100) / $RADARR_MONITORED" | bc)
else
  RADARR_PERCENT=0
fi

if [[ $SONARR_EPISODES -gt 0 ]]; then
  SONARR_PERCENT=$(echo "scale=1; ($SONARR_EPISODE_FILES * 100) / $SONARR_EPISODES" | bc)
else
  SONARR_PERCENT=0
fi

if [[ $TOTAL_STORAGE_TB -gt 0 ]]; then
  STORAGE_PERCENT=$(echo "scale=1; ($TOTAL_USED_TB * 100) / $TOTAL_STORAGE_TB" | bc)
else
  STORAGE_PERCENT=0
fi

TOTAL_MISSING=$((RADARR_MISSING + (SONARR_EPISODES - SONARR_EPISODE_FILES)))
TIMESTAMP=$(date "+%Y-%m-%d %H:%M")

echo "✅ Data collected. Generating premium HTML..."

# Start building HTML
cat > "$OUTPUT_FILE" << 'HTML_START'
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ClawARR Dashboard</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', 'Cantarell', sans-serif;
      background: #0a0e1a;
      color: #ffffff;
      padding: 24px;
      min-height: 100vh;
      line-height: 1.6;
    }
    
    .container {
      max-width: 2560px;
      margin: 0 auto;
    }
    
    /* Top Bar */
    .top-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 20px 32px;
      background: #111827;
      border: 1px solid rgba(59,130,246,0.15);
      border-radius: 12px;
      margin-bottom: 32px;
      backdrop-filter: blur(10px);
    }
    
    .logo {
      font-size: 28px;
      font-weight: 700;
      background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
    }
    
    .service-status {
      display: flex;
      gap: 16px;
      align-items: center;
    }
    
    .status-dot {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 13px;
      color: #94a3b8;
    }
    
    .dot {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: #10b981;
      box-shadow: 0 0 8px rgba(16,185,129,0.5);
    }
    
    .dot.offline { background: #ef4444; box-shadow: 0 0 8px rgba(239,68,68,0.5); }
    .dot.warning { background: #f59e0b; box-shadow: 0 0 8px rgba(245,158,11,0.5); }
    
    .timestamp {
      font-size: 14px;
      color: #64748b;
    }
    
    /* Grid layouts */
    .row-5 {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 20px;
      margin-bottom: 24px;
    }
    
    .row-3 {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 20px;
      margin-bottom: 24px;
    }
    
    .row-1 {
      display: grid;
      grid-template-columns: 1fr;
      gap: 20px;
      margin-bottom: 24px;
    }
    
    /* Card styles */
    .card {
      background: #111827;
      border: 1px solid rgba(59,130,246,0.15);
      border-radius: 12px;
      padding: 24px;
      position: relative;
      overflow: hidden;
      backdrop-filter: blur(10px);
    }
    
    .card::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 3px;
      background: linear-gradient(90deg, #3b82f6, #8b5cf6);
    }
    
    .card.accent-green::before { background: #10b981; }
    .card.accent-amber::before { background: #f59e0b; }
    .card.accent-purple::before { background: #8b5cf6; }
    .card.accent-red::before { background: #ef4444; }
    
    .card-icon {
      position: absolute;
      top: 24px;
      right: 24px;
      font-size: 48px;
      opacity: 0.15;
    }
    
    .card-title {
      font-size: 14px;
      color: #94a3b8;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      margin-bottom: 12px;
      font-weight: 600;
    }
    
    .card-value {
      font-size: 56px;
      font-weight: 700;
      color: #ffffff;
      line-height: 1;
      margin-bottom: 8px;
      text-shadow: 0 0 20px rgba(59,130,246,0.3);
    }
    
    .card-subtitle {
      font-size: 14px;
      color: #64748b;
    }
    
    /* SVG Progress Ring */
    .progress-ring-container {
      display: flex;
      align-items: center;
      justify-content: center;
      position: relative;
      width: 140px;
      height: 140px;
      margin: 0 auto;
    }
    
    .progress-ring-text {
      position: absolute;
      font-size: 24px;
      font-weight: 700;
      color: #ffffff;
    }
    
    .progress-ring-subtitle {
      position: absolute;
      bottom: 30px;
      font-size: 11px;
      color: #64748b;
    }
    
    /* Stacked bar chart */
    .stacked-bar {
      width: 100%;
      height: 40px;
      background: rgba(0,0,0,0.3);
      border-radius: 8px;
      overflow: hidden;
      display: flex;
      margin: 16px 0;
    }
    
    .bar-segment {
      height: 100%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 12px;
      font-weight: 600;
      color: #ffffff;
      transition: all 0.3s ease;
    }
    
    .bar-segment:hover {
      filter: brightness(1.2);
    }
    
    .bar-legend {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
      margin-top: 12px;
    }
    
    .legend-item {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 13px;
    }
    
    .legend-color {
      width: 16px;
      height: 16px;
      border-radius: 4px;
    }
    
    .legend-label {
      color: #94a3b8;
    }
    
    .legend-value {
      color: #ffffff;
      font-weight: 600;
      margin-left: auto;
    }
    
    /* Activity list */
    .activity-list {
      display: flex;
      flex-direction: column;
      gap: 12px;
      max-height: 400px;
      overflow-y: auto;
    }
    
    .activity-item {
      display: flex;
      align-items: center;
      gap: 12px;
      padding: 12px;
      background: rgba(255,255,255,0.03);
      border-radius: 8px;
      border: 1px solid rgba(255,255,255,0.05);
    }
    
    .activity-item:nth-child(even) {
      background: rgba(255,255,255,0.05);
    }
    
    .activity-thumb {
      width: 48px;
      height: 48px;
      border-radius: 6px;
      background: rgba(59,130,246,0.2);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 24px;
      flex-shrink: 0;
    }
    
    .activity-info {
      flex: 1;
      min-width: 0;
    }
    
    .activity-title {
      font-size: 14px;
      font-weight: 600;
      color: #ffffff;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    
    .activity-meta {
      font-size: 12px;
      color: #64748b;
    }
    
    .activity-badge {
      padding: 4px 10px;
      border-radius: 12px;
      font-size: 11px;
      font-weight: 600;
      white-space: nowrap;
    }
    
    .badge-4k { background: #3b82f6; color: #ffffff; }
    .badge-1080p { background: #10b981; color: #ffffff; }
    .badge-720p { background: #f59e0b; color: #ffffff; }
    .badge-sd { background: #ef4444; color: #ffffff; }
    
    /* Progress bar */
    .progress-bar-container {
      width: 100%;
      height: 8px;
      background: rgba(0,0,0,0.3);
      border-radius: 4px;
      overflow: hidden;
      margin: 8px 0;
    }
    
    .progress-bar-fill {
      height: 100%;
      background: linear-gradient(90deg, #3b82f6, #8b5cf6);
      border-radius: 4px;
      transition: width 0.3s ease;
    }
    
    /* Service grid */
    .service-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 16px;
    }
    
    .service-card {
      padding: 16px;
      background: rgba(255,255,255,0.03);
      border: 1px solid rgba(255,255,255,0.05);
      border-radius: 8px;
      display: flex;
      align-items: center;
      gap: 12px;
    }
    
    .service-icon {
      font-size: 32px;
      flex-shrink: 0;
    }
    
    .service-info {
      flex: 1;
      min-width: 0;
    }
    
    .service-name {
      font-size: 14px;
      font-weight: 600;
      color: #ffffff;
    }
    
    .service-rt {
      font-size: 12px;
      color: #64748b;
    }
    
    .service-status-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #10b981;
      box-shadow: 0 0 8px rgba(16,185,129,0.5);
      flex-shrink: 0;
    }
    
    .service-status-dot.offline { background: #ef4444; box-shadow: 0 0 8px rgba(239,68,68,0.5); }
    .service-status-dot.slow { background: #f59e0b; box-shadow: 0 0 8px rgba(245,158,11,0.5); }
    
    /* Empty state */
    .empty-state {
      text-align: center;
      padding: 40px;
      color: #64748b;
      font-size: 14px;
    }
    
    .empty-state-icon {
      font-size: 48px;
      margin-bottom: 12px;
      opacity: 0.3;
    }
    
    /* Footer */
    footer {
      text-align: center;
      padding: 32px;
      color: #64748b;
      font-size: 13px;
      margin-top: 48px;
      border-top: 1px solid rgba(255,255,255,0.05);
    }
    
    /* Responsive */
    @media (max-width: 1920px) {
      .row-5 { grid-template-columns: repeat(3, 1fr); }
      .service-grid { grid-template-columns: repeat(3, 1fr); }
    }
    
    @media (max-width: 1440px) {
      .row-5 { grid-template-columns: repeat(2, 1fr); }
      .service-grid { grid-template-columns: repeat(2, 1fr); }
    }
    
    @media (max-width: 1024px) {
      .row-5, .row-3 { grid-template-columns: 1fr; }
      .service-grid { grid-template-columns: 1fr; }
      .top-bar { flex-direction: column; gap: 16px; }
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
      width: 8px;
      height: 8px;
    }
    
    ::-webkit-scrollbar-track {
      background: rgba(0,0,0,0.2);
    }
    
    ::-webkit-scrollbar-thumb {
      background: rgba(59,130,246,0.3);
      border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
      background: rgba(59,130,246,0.5);
    }
  </style>
</head>
<body>
  <div class="container">
    
    <!-- Top Bar -->
    <div class="top-bar">
      <div class="logo">ClawARR</div>
      <div class="service-status">
        <div class="status-dot"><div class="dot SERVICE_STATUS_SONARR"></div> Sonarr</div>
        <div class="status-dot"><div class="dot SERVICE_STATUS_RADARR"></div> Radarr</div>
        <div class="status-dot"><div class="dot SERVICE_STATUS_PLEX"></div> Plex</div>
        <div class="status-dot"><div class="dot SERVICE_STATUS_SAB"></div> SABnzbd</div>
      </div>
      <div class="timestamp">Generated: TIMESTAMP_PH</div>
    </div>
    
    <!-- ROW 1: Hero Stats -->
    <div class="row-5">
      
      <div class="card">
        <div class="card-icon">🎬</div>
        <div class="card-title">Total Movies</div>
        <div class="card-value">RADARR_TOTAL_PH</div>
        <div class="card-subtitle">RADARR_MONITORED_PH monitored</div>
      </div>
      
      <div class="card accent-purple">
        <div class="card-icon">📺</div>
        <div class="card-title">Total TV Shows</div>
        <div class="card-value">SONARR_TOTAL_PH</div>
        <div class="card-subtitle">SONARR_MONITORED_PH monitored</div>
      </div>
      
      <div class="card accent-green">
        <div class="card-icon">📼</div>
        <div class="card-title">Total Episodes</div>
        <div class="card-value" style="font-size: 36px;">SONARR_EPISODE_FILES_PH / SONARR_EPISODES_PH</div>
        <div class="card-subtitle">SONARR_PERCENT_PH% complete</div>
      </div>
      
      <div class="card accent-amber">
        <div class="card-icon">💾</div>
        <div class="card-title">Storage</div>
        <div class="progress-ring-container">
          <svg width="140" height="140">
            <circle cx="70" cy="70" r="60" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="12"/>
            <circle cx="70" cy="70" r="60" fill="none" stroke="#f59e0b" stroke-width="12"
              stroke-dasharray="376.99" stroke-dashoffset="STORAGE_DASH_PH"
              transform="rotate(-90 70 70)" stroke-linecap="round"/>
          </svg>
          <div class="progress-ring-text">TOTAL_USED_TB_PH TB</div>
        </div>
        <div class="card-subtitle" style="text-align: center; margin-top: -20px;">of TOTAL_STORAGE_TB_PH TB used</div>
      </div>
      
      <div class="card accent-green">
        <div class="card-icon">▶️</div>
        <div class="card-title">Active Streams</div>
        <div class="card-value">TAUTULLI_STREAMS_PH</div>
        <div class="card-subtitle">Currently watching</div>
      </div>
      
    </div>
    
    <!-- ROW 2: Library Health -->
    <div class="row-3">
      
      <div class="card">
        <div class="card-title">Quality Distribution</div>
        <div class="stacked-bar">
          <div class="bar-segment" style="width: QUAL_4K_PERCENT_PH%; background: #3b82f6;">QUAL_4K_PH</div>
          <div class="bar-segment" style="width: QUAL_1080P_PERCENT_PH%; background: #10b981;">QUAL_1080P_PH</div>
          <div class="bar-segment" style="width: QUAL_720P_PERCENT_PH%; background: #f59e0b;">QUAL_720P_PH</div>
          <div class="bar-segment" style="width: QUAL_SD_PERCENT_PH%; background: #ef4444;">QUAL_SD_PH</div>
        </div>
        <div class="bar-legend">
          <div class="legend-item">
            <div class="legend-color" style="background: #3b82f6;"></div>
            <div class="legend-label">4K</div>
            <div class="legend-value">QUAL_4K_PERCENT_DISPLAY_PH%</div>
          </div>
          <div class="legend-item">
            <div class="legend-color" style="background: #10b981;"></div>
            <div class="legend-label">1080p</div>
            <div class="legend-value">QUAL_1080P_PERCENT_DISPLAY_PH%</div>
          </div>
          <div class="legend-item">
            <div class="legend-color" style="background: #f59e0b;"></div>
            <div class="legend-label">720p</div>
            <div class="legend-value">QUAL_720P_PERCENT_DISPLAY_PH%</div>
          </div>
          <div class="legend-item">
            <div class="legend-color" style="background: #ef4444;"></div>
            <div class="legend-label">SD</div>
            <div class="legend-value">QUAL_SD_PERCENT_DISPLAY_PH%</div>
          </div>
        </div>
      </div>
      
      <div class="card accent-amber">
        <div class="card-title">Missing Content</div>
        <div class="card-value" style="font-size: 42px; color: #f59e0b;">TOTAL_MISSING_PH</div>
        <div class="card-subtitle" style="margin-bottom: 16px;">Items requiring action</div>
        <div style="margin-bottom: 8px;">
          <div style="display: flex; justify-content: space-between; margin-bottom: 4px; font-size: 13px;">
            <span style="color: #94a3b8;">Movies</span>
            <span style="color: #ffffff; font-weight: 600;">RADARR_MISSING_PH</span>
          </div>
          <div class="progress-bar-container">
            <div class="progress-bar-fill" style="width: RADARR_PERCENT_PH%; background: #3b82f6;"></div>
          </div>
        </div>
        <div>
          <div style="display: flex; justify-content: space-between; margin-bottom: 4px; font-size: 13px;">
            <span style="color: #94a3b8;">Episodes</span>
            <span style="color: #ffffff; font-weight: 600;">SONARR_MISSING_PH</span>
          </div>
          <div class="progress-bar-container">
            <div class="progress-bar-fill" style="width: SONARR_PERCENT_PH%; background: #8b5cf6;"></div>
          </div>
        </div>
      </div>
      
      <div class="card">
        <div class="card-title">Completion Status</div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 20px;">
          <div>
            <div class="progress-ring-container" style="width: 100px; height: 100px;">
              <svg width="100" height="100">
                <circle cx="50" cy="50" r="42" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="10"/>
                <circle cx="50" cy="50" r="42" fill="none" stroke="#3b82f6" stroke-width="10"
                  stroke-dasharray="263.89" stroke-dashoffset="RADARR_DASH_PH"
                  transform="rotate(-90 50 50)" stroke-linecap="round"/>
              </svg>
              <div class="progress-ring-text" style="font-size: 18px;">RADARR_PERCENT_PH%</div>
            </div>
            <div style="text-align: center; margin-top: 8px; font-size: 12px; color: #94a3b8;">Movies</div>
          </div>
          <div>
            <div class="progress-ring-container" style="width: 100px; height: 100px;">
              <svg width="100" height="100">
                <circle cx="50" cy="50" r="42" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="10"/>
                <circle cx="50" cy="50" r="42" fill="none" stroke="#8b5cf6" stroke-width="10"
                  stroke-dasharray="263.89" stroke-dashoffset="SONARR_DASH_PH"
                  transform="rotate(-90 50 50)" stroke-linecap="round"/>
              </svg>
              <div class="progress-ring-text" style="font-size: 18px;">SONARR_PERCENT_PH%</div>
            </div>
            <div style="text-align: center; margin-top: 8px; font-size: 12px; color: #94a3b8;">Shows</div>
          </div>
        </div>
      </div>
      
    </div>
    
    <!-- ROW 3: Activity -->
    <div class="row-3">
      
      <div class="card">
        <div class="card-title">Currently Watching</div>
        CURRENTLY_WATCHING_CONTENT_PH
      </div>
      
      <div class="card accent-green">
        <div class="card-title">Download Queue</div>
        <div style="margin-bottom: 16px;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
            <div>
              <div style="font-size: 32px; font-weight: 700; color: #10b981;">SABNZBD_SPEED_PH</div>
              <div style="font-size: 13px; color: #64748b;">SABNZBD_ITEMS_PH active downloads</div>
            </div>
          </div>
          <div style="font-size: 12px; color: #94a3b8; margin-top: 8px;">
            Remaining: SABNZBD_SIZE_LEFT_PH • ETA: SABNZBD_TIME_LEFT_PH
          </div>
        </div>
        QUEUE_ITEMS_CONTENT_PH
      </div>
      
      <div class="card">
        <div class="card-title">Recent Additions</div>
        <div class="activity-list">
          RECENT_ADDITIONS_CONTENT_PH
        </div>
      </div>
      
    </div>
    
    <!-- ROW 4: Service Health -->
    <div class="row-1">
      <div class="card">
        <div class="card-title">Service Health</div>
        <div class="service-grid">
          
          <div class="service-card">
            <div class="service-icon">📺</div>
            <div class="service-info">
              <div class="service-name">Sonarr</div>
              <div class="service-rt">SONARR_RT_PH ms</div>
            </div>
            <div class="service-status-dot SERVICE_STATUS_SONARR"></div>
          </div>
          
          <div class="service-card">
            <div class="service-icon">🎬</div>
            <div class="service-info">
              <div class="service-name">Radarr</div>
              <div class="service-rt">RADARR_RT_PH ms</div>
            </div>
            <div class="service-status-dot SERVICE_STATUS_RADARR"></div>
          </div>
          
          <div class="service-card">
            <div class="service-icon">▶️</div>
            <div class="service-info">
              <div class="service-name">Plex</div>
              <div class="service-rt">PLEX_RT_PH ms</div>
            </div>
            <div class="service-status-dot SERVICE_STATUS_PLEX"></div>
          </div>
          
          <div class="service-card">
            <div class="service-icon">📊</div>
            <div class="service-info">
              <div class="service-name">Tautulli</div>
              <div class="service-rt">TAUTULLI_RT_PH ms</div>
            </div>
            <div class="service-status-dot SERVICE_STATUS_TAUTULLI"></div>
          </div>
          
          <div class="service-card">
            <div class="service-icon">⬇️</div>
            <div class="service-info">
              <div class="service-name">SABnzbd</div>
              <div class="service-rt">SABNZBD_RT_PH ms</div>
            </div>
            <div class="service-status-dot SERVICE_STATUS_SAB"></div>
          </div>
          
          <div class="service-card">
            <div class="service-icon">📝</div>
            <div class="service-info">
              <div class="service-name">Overseerr</div>
              <div class="service-rt">OVERSEERR_RT_PH ms</div>
            </div>
            <div class="service-status-dot SERVICE_STATUS_OVERSEERR"></div>
          </div>
          
          <div class="service-card">
            <div class="service-icon">📡</div>
            <div class="service-info">
              <div class="service-name">Prowlarr</div>
              <div class="service-rt">PROWLARR_RT_PH ms</div>
            </div>
            <div class="service-status-dot SERVICE_STATUS_PROWLARR"></div>
          </div>
          
          <div class="service-card">
            <div class="service-icon">💬</div>
            <div class="service-info">
              <div class="service-name">Bazarr</div>
              <div class="service-rt">BAZARR_RT_PH ms</div>
            </div>
            <div class="service-status-dot SERVICE_STATUS_BAZARR"></div>
          </div>
          
        </div>
      </div>
    </div>
    
    <!-- ROW 5: Analytics -->
    <div class="row-3">
      
      <div class="card">
        <div class="card-title">Watch History (Last 30 Days)</div>
        <div style="margin-top: 20px;">
          <svg width="100%" height="120" style="overflow: visible;">
            SPARKLINE_SVG_PH
          </svg>
        </div>
      </div>
      
      <div class="card">
        <div class="card-title">Genre Distribution</div>
        <div style="display: flex; align-items: center; justify-content: center; margin-top: 20px;">
          <svg width="180" height="180">
            DONUT_SVG_PH
          </svg>
        </div>
        <div style="margin-top: 16px; font-size: 12px;">
          GENRE_LEGEND_PH
        </div>
      </div>
      
      <div class="card">
        <div class="card-title">Recently Watched</div>
        <div class="activity-list">
          RECENT_WATCHED_CONTENT_PH
        </div>
      </div>
      
    </div>
    
    <footer>
      ClawARR Suite Dashboard • Auto-generated by dashboard.sh • Media Server
    </footer>
    
  </div>
</body>
</html>
HTML_START

# Generate dynamic content sections

# Currently watching content
if [[ $TAUTULLI_STREAMS -gt 0 ]]; then
  WATCHING_HTML=$(echo "$TAUTULLI_ACTIVITY" | jq -r '
    .response.data.sessions[]? |
    "<div class=\"activity-item\">
      <div class=\"activity-thumb\">▶️</div>
      <div class=\"activity-info\">
        <div class=\"activity-title\">\(.title // "Unknown")</div>
        <div class=\"activity-meta\">\(.user // "Unknown User") • \(.progress_percent // 0)% complete</div>
        <div class=\"progress-bar-container\">
          <div class=\"progress-bar-fill\" style=\"width: \(.progress_percent // 0)%;\"></div>
        </div>
      </div>
    </div>"
  ' | head -5)
  
  if [[ -z "$WATCHING_HTML" || "$WATCHING_HTML" == "null" ]]; then
    CURRENTLY_WATCHING_CONTENT="<div class=\"empty-state\"><div class=\"empty-state-icon\">📺</div>No active streams</div>"
  else
    CURRENTLY_WATCHING_CONTENT="$WATCHING_HTML"
  fi
else
  CURRENTLY_WATCHING_CONTENT="<div class=\"empty-state\"><div class=\"empty-state-icon\">📺</div>No active streams</div>"
fi

# Queue items content
if [[ $SABNZBD_ITEMS -gt 0 ]]; then
  QUEUE_ITEMS_HTML=$(echo "$SABNZBD_QUEUE" | jq -r '
    .queue.slots[]? |
    "<div style=\"margin-bottom: 12px;\">
      <div style=\"display: flex; justify-content: space-between; margin-bottom: 4px; font-size: 12px;\">
        <span style=\"color: #ffffff; font-weight: 500;\">\(.filename // "Unknown")</span>
        <span style=\"color: #10b981; font-weight: 600;\">\(.percentage // 0)%</span>
      </div>
      <div class=\"progress-bar-container\">
        <div class=\"progress-bar-fill\" style=\"width: \(.percentage // 0)%; background: #10b981;\"></div>
      </div>
    </div>"
  ' | head -3)
  QUEUE_ITEMS_CONTENT="$QUEUE_ITEMS_HTML"
else
  QUEUE_ITEMS_CONTENT="<div class=\"empty-state\" style=\"padding: 20px;\"><div class=\"empty-state-icon\" style=\"font-size: 32px;\">✓</div>Queue empty</div>"
fi

# Recent additions content
RECENT_ADDITIONS_HTML=""
if [[ "$RADARR_RECENT" != "[]" ]]; then
  RECENT_ADDITIONS_HTML=$(echo "$RADARR_RECENT" | jq -r '
    .[] |
    "<div class=\"activity-item\">
      <div class=\"activity-thumb\">🎬</div>
      <div class=\"activity-info\">
        <div class=\"activity-title\">\(.title // "Unknown")</div>
        <div class=\"activity-meta\">\(.added[0:10] // "Unknown") • Movie</div>
      </div>
      <div class=\"activity-badge badge-\(
        if .movieFile.quality.quality.resolution >= 2160 then "4k"
        elif .movieFile.quality.quality.resolution == 1080 then "1080p"
        elif .movieFile.quality.quality.resolution == 720 then "720p"
        else "sd" end
      )\">\(
        if .movieFile.quality.quality.resolution >= 2160 then "4K"
        elif .movieFile.quality.quality.resolution == 1080 then "1080p"
        elif .movieFile.quality.quality.resolution == 720 then "720p"
        else "SD" end
      )</div>
    </div>"
  ')
fi

if [[ -z "$RECENT_ADDITIONS_HTML" || "$RECENT_ADDITIONS_HTML" == "null" ]]; then
  RECENT_ADDITIONS_CONTENT="<div class=\"empty-state\">No recent additions</div>"
else
  RECENT_ADDITIONS_CONTENT="$RECENT_ADDITIONS_HTML"
fi

# Recent watched content
RECENT_WATCHED_HTML=$(echo "$TAUTULLI_HISTORY" | jq -r '
  .response.data.data[]? |
  "<div class=\"activity-item\">
    <div class=\"activity-thumb\">\(if .media_type == "movie" then "🎬" else "📺" end)</div>
    <div class=\"activity-info\">
      <div class=\"activity-title\">\(.full_title // .title // "Unknown")</div>
      <div class=\"activity-meta\">\(.date // "Unknown") • \((.duration // 0) / 60 | floor) min</div>
    </div>
  </div>"
' | head -10)

if [[ -z "$RECENT_WATCHED_HTML" || "$RECENT_WATCHED_HTML" == "null" ]]; then
  RECENT_WATCHED_CONTENT="<div class=\"empty-state\">No watch history</div>"
else
  RECENT_WATCHED_CONTENT="$RECENT_WATCHED_HTML"
fi

# Generate sparkline SVG
SPARKLINE_SVG="<path d=\"M 0 80\" fill=\"none\" stroke=\"#3b82f6\" stroke-width=\"2\"/>"
if [[ "$TAUTULLI_PLAYS" != "[]" && "$TAUTULLI_PLAYS" != "null" ]]; then
  # Convert plays data to sparkline path
  PLAYS_COUNT=$(echo "$TAUTULLI_PLAYS" | jq 'length')
  if [[ $PLAYS_COUNT -gt 0 ]]; then
    MAX_PLAYS=$(echo "$TAUTULLI_PLAYS" | jq 'max')
    if [[ $MAX_PLAYS -gt 0 ]]; then
      SPARKLINE_PATH=$(echo "$TAUTULLI_PLAYS" | jq -r --arg max "$MAX_PLAYS" --arg count "$PLAYS_COUNT" '
        to_entries | map(
          "L \(((.key + 1) / ($count | tonumber) * 100))  \(100 - ((.value / ($max | tonumber)) * 80))"
        ) | join(" ")
      ')
      SPARKLINE_SVG="<path d=\"M 0 100 $SPARKLINE_PATH\" fill=\"none\" stroke=\"#3b82f6\" stroke-width=\"3\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>"
    fi
  fi
fi

# Generate donut chart SVG and legend
DONUT_SVG="<circle cx=\"90\" cy=\"90\" r=\"70\" fill=\"#111827\"/>"
GENRE_LEGEND=""

if [[ -n "$GENRE_DATA" && "$GENRE_DATA" != "null" ]]; then
  # Parse genre data and create donut segments
  IFS=',' read -ra GENRES <<< "$GENRE_DATA"
  TOTAL_GENRE_COUNT=0
  for genre_pair in "${GENRES[@]}"; do
    count=$(echo "$genre_pair" | cut -d':' -f2)
    TOTAL_GENRE_COUNT=$((TOTAL_GENRE_COUNT + count))
  done
  
  if [[ $TOTAL_GENRE_COUNT -gt 0 ]]; then
    COLORS=("#3b82f6" "#8b5cf6" "#10b981" "#f59e0b" "#ef4444")
    OFFSET=0
    INDEX=0
    
    for genre_pair in "${GENRES[@]}"; do
      genre_name=$(echo "$genre_pair" | cut -d':' -f1)
      count=$(echo "$genre_pair" | cut -d':' -f2)
      percent=$(echo "scale=1; ($count * 100) / $TOTAL_GENRE_COUNT" | bc)
      dasharray=$(echo "scale=2; (($count * 439.82) / $TOTAL_GENRE_COUNT)" | bc)
      color="${COLORS[$INDEX]}"
      
      DONUT_SVG="$DONUT_SVG
        <circle cx=\"90\" cy=\"90\" r=\"70\" fill=\"none\" stroke=\"$color\" stroke-width=\"28\"
          stroke-dasharray=\"$dasharray 439.82\" stroke-dashoffset=\"-$OFFSET\"
          transform=\"rotate(-90 90 90)\"/>"
      
      GENRE_LEGEND="$GENRE_LEGEND
        <div class=\"legend-item\">
          <div class=\"legend-color\" style=\"background: $color;\"></div>
          <div class=\"legend-label\">$genre_name</div>
          <div class=\"legend-value\">$percent%</div>
        </div>"
      
      OFFSET=$(echo "scale=2; $OFFSET + $dasharray" | bc)
      INDEX=$((INDEX + 1))
    done
    
    DONUT_SVG="$DONUT_SVG<circle cx=\"90\" cy=\"90\" r=\"50\" fill=\"#111827\"/>"
  fi
fi

if [[ -z "$GENRE_LEGEND" ]]; then
  GENRE_LEGEND="<div style=\"text-align: center; color: #64748b;\">No genre data available</div>"
fi

# Calculate service status classes
status_class() {
  local rt=$1
  if [[ "$rt" == "N/A" ]]; then
    echo "offline"
  elif [[ $rt -gt 500 ]]; then
    echo "slow"
  else
    echo ""
  fi
}

SERVICE_STATUS_SONARR=$(status_class "$SONARR_RT")
SERVICE_STATUS_RADARR=$(status_class "$RADARR_RT")
SERVICE_STATUS_PLEX=$(status_class "$PLEX_RT")
SERVICE_STATUS_TAUTULLI=$(status_class "$TAUTULLI_RT")
SERVICE_STATUS_SAB=$(status_class "$SABNZBD_RT")
SERVICE_STATUS_OVERSEERR=$(status_class "$OVERSEERR_RT")
SERVICE_STATUS_PROWLARR=$(status_class "$PROWLARR_RT")
SERVICE_STATUS_BAZARR=$(status_class "$BAZARR_RT")

# Calculate quality percentages
TOTAL_ITEMS=$((QUAL_4K + QUAL_1080P + QUAL_720P + QUAL_SD))
if [[ $TOTAL_ITEMS -gt 0 ]]; then
  QUAL_4K_PERCENT=$(echo "scale=1; ($QUAL_4K * 100) / $TOTAL_ITEMS" | bc)
  QUAL_1080P_PERCENT=$(echo "scale=1; ($QUAL_1080P * 100) / $TOTAL_ITEMS" | bc)
  QUAL_720P_PERCENT=$(echo "scale=1; ($QUAL_720P * 100) / $TOTAL_ITEMS" | bc)
  QUAL_SD_PERCENT=$(echo "scale=1; ($QUAL_SD * 100) / $TOTAL_ITEMS" | bc)
else
  QUAL_4K_PERCENT=0 QUAL_1080P_PERCENT=0 QUAL_720P_PERCENT=0 QUAL_SD_PERCENT=0
fi

# Calculate SVG circle dash offsets for progress rings
# Formula: circumference = 2 * π * r, dashoffset = circumference * (1 - percent/100)
STORAGE_CIRCUMFERENCE=376.99
STORAGE_DASH=$(echo "scale=2; $STORAGE_CIRCUMFERENCE * (1 - $STORAGE_PERCENT / 100)" | bc)

RADARR_CIRCUMFERENCE=263.89
RADARR_DASH=$(echo "scale=2; $RADARR_CIRCUMFERENCE * (1 - $RADARR_PERCENT / 100)" | bc)
SONARR_DASH=$(echo "scale=2; $RADARR_CIRCUMFERENCE * (1 - $SONARR_PERCENT / 100)" | bc)

SONARR_MISSING=$((SONARR_EPISODES - SONARR_EPISODE_FILES))

# Replace all placeholders in HTML
sed -i.bak \
  -e "s|TIMESTAMP_PH|$TIMESTAMP|g" \
  -e "s|RADARR_TOTAL_PH|$RADARR_TOTAL|g" \
  -e "s|RADARR_MONITORED_PH|$RADARR_MONITORED|g" \
  -e "s|RADARR_MISSING_PH|$RADARR_MISSING|g" \
  -e "s|RADARR_PERCENT_PH|$RADARR_PERCENT|g" \
  -e "s|RADARR_DASH_PH|$RADARR_DASH|g" \
  -e "s|SONARR_TOTAL_PH|$SONARR_TOTAL|g" \
  -e "s|SONARR_MONITORED_PH|$SONARR_MONITORED|g" \
  -e "s|SONARR_EPISODES_PH|$SONARR_EPISODES|g" \
  -e "s|SONARR_EPISODE_FILES_PH|$SONARR_EPISODE_FILES|g" \
  -e "s|SONARR_MISSING_PH|$SONARR_MISSING|g" \
  -e "s|SONARR_PERCENT_PH|$SONARR_PERCENT|g" \
  -e "s|SONARR_DASH_PH|$SONARR_DASH|g" \
  -e "s|TOTAL_STORAGE_TB_PH|$TOTAL_STORAGE_TB|g" \
  -e "s|TOTAL_USED_TB_PH|$TOTAL_USED_TB|g" \
  -e "s|STORAGE_PERCENT_PH|$STORAGE_PERCENT|g" \
  -e "s|STORAGE_DASH_PH|$STORAGE_DASH|g" \
  -e "s|TAUTULLI_STREAMS_PH|$TAUTULLI_STREAMS|g" \
  -e "s|TOTAL_MISSING_PH|$TOTAL_MISSING|g" \
  -e "s|QUAL_4K_PH|$QUAL_4K|g" \
  -e "s|QUAL_1080P_PH|$QUAL_1080P|g" \
  -e "s|QUAL_720P_PH|$QUAL_720P|g" \
  -e "s|QUAL_SD_PH|$QUAL_SD|g" \
  -e "s|QUAL_4K_PERCENT_PH|$QUAL_4K_PERCENT|g" \
  -e "s|QUAL_1080P_PERCENT_PH|$QUAL_1080P_PERCENT|g" \
  -e "s|QUAL_720P_PERCENT_PH|$QUAL_720P_PERCENT|g" \
  -e "s|QUAL_SD_PERCENT_PH|$QUAL_SD_PERCENT|g" \
  -e "s|QUAL_4K_PERCENT_DISPLAY_PH|$QUAL_4K_PERCENT|g" \
  -e "s|QUAL_1080P_PERCENT_DISPLAY_PH|$QUAL_1080P_PERCENT|g" \
  -e "s|QUAL_720P_PERCENT_DISPLAY_PH|$QUAL_720P_PERCENT|g" \
  -e "s|QUAL_SD_PERCENT_DISPLAY_PH|$QUAL_SD_PERCENT|g" \
  -e "s|SABNZBD_SPEED_PH|$SABNZBD_SPEED|g" \
  -e "s|SABNZBD_SIZE_LEFT_PH|$SABNZBD_SIZE_LEFT|g" \
  -e "s|SABNZBD_TIME_LEFT_PH|$SABNZBD_TIME_LEFT|g" \
  -e "s|SABNZBD_ITEMS_PH|$SABNZBD_ITEMS|g" \
  -e "s|SONARR_RT_PH|$SONARR_RT|g" \
  -e "s|RADARR_RT_PH|$RADARR_RT|g" \
  -e "s|PLEX_RT_PH|$PLEX_RT|g" \
  -e "s|TAUTULLI_RT_PH|$TAUTULLI_RT|g" \
  -e "s|SABNZBD_RT_PH|$SABNZBD_RT|g" \
  -e "s|OVERSEERR_RT_PH|$OVERSEERR_RT|g" \
  -e "s|PROWLARR_RT_PH|$PROWLARR_RT|g" \
  -e "s|BAZARR_RT_PH|$BAZARR_RT|g" \
  -e "s|SERVICE_STATUS_SONARR|$SERVICE_STATUS_SONARR|g" \
  -e "s|SERVICE_STATUS_RADARR|$SERVICE_STATUS_RADARR|g" \
  -e "s|SERVICE_STATUS_PLEX|$SERVICE_STATUS_PLEX|g" \
  -e "s|SERVICE_STATUS_TAUTULLI|$SERVICE_STATUS_TAUTULLI|g" \
  -e "s|SERVICE_STATUS_SAB|$SERVICE_STATUS_SAB|g" \
  -e "s|SERVICE_STATUS_OVERSEERR|$SERVICE_STATUS_OVERSEERR|g" \
  -e "s|SERVICE_STATUS_PROWLARR|$SERVICE_STATUS_PROWLARR|g" \
  -e "s|SERVICE_STATUS_BAZARR|$SERVICE_STATUS_BAZARR|g" \
  "$OUTPUT_FILE"

# Replace multi-line content sections (need to use perl or a different approach for multi-line)
# Using temporary files for multi-line replacements
echo "$CURRENTLY_WATCHING_CONTENT" > /tmp/watching.html
echo "$QUEUE_ITEMS_CONTENT" > /tmp/queue.html
echo "$RECENT_ADDITIONS_CONTENT" > /tmp/recent.html
echo "$RECENT_WATCHED_CONTENT" > /tmp/watched.html
echo "$SPARKLINE_SVG" > /tmp/sparkline.svg
echo "$DONUT_SVG" > /tmp/donut.svg
echo "$GENRE_LEGEND" > /tmp/genres.html

# Use awk for multi-line replacement
awk '
  /CURRENTLY_WATCHING_CONTENT_PH/ {
    system("cat /tmp/watching.html")
    next
  }
  /QUEUE_ITEMS_CONTENT_PH/ {
    system("cat /tmp/queue.html")
    next
  }
  /RECENT_ADDITIONS_CONTENT_PH/ {
    system("cat /tmp/recent.html")
    next
  }
  /RECENT_WATCHED_CONTENT_PH/ {
    system("cat /tmp/watched.html")
    next
  }
  /SPARKLINE_SVG_PH/ {
    system("cat /tmp/sparkline.svg")
    next
  }
  /DONUT_SVG_PH/ {
    system("cat /tmp/donut.svg")
    next
  }
  /GENRE_LEGEND_PH/ {
    system("cat /tmp/genres.html")
    next
  }
  { print }
' "$OUTPUT_FILE" > "$OUTPUT_FILE.tmp" && mv "$OUTPUT_FILE.tmp" "$OUTPUT_FILE"

# Cleanup
rm -f "${OUTPUT_FILE}.bak" /tmp/watching.html /tmp/queue.html /tmp/recent.html /tmp/watched.html /tmp/sparkline.svg /tmp/donut.svg /tmp/genres.html

echo ""
echo "✅ Premium dashboard generated: $OUTPUT_FILE"
echo "   Optimized for 2560x1440 (1440p)"
echo "   Open in browser: file://$(pwd)/$OUTPUT_FILE"
echo ""
```

### scripts/diagnose.sh

```shell
#!/usr/bin/env bash
# diagnose.sh - Check for common *arr stack issues
# Usage: diagnose.sh

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
SONARR_KEY="${SONARR_KEY:-}"
RADARR_KEY="${RADARR_KEY:-}"

if [[ -z "$HOST" ]]; then
  echo "Error: CLAWARR_HOST not set"
  echo ""
  echo "Usage:"
  echo "  export CLAWARR_HOST=192.168.1.100"
  echo "  export SONARR_KEY=abc123..."
  echo "  export RADARR_KEY=def456..."
  echo "  $0"
  exit 1
fi

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required but not installed"
  exit 1
fi

echo "🔍 Running diagnostics for $HOST..."
echo ""

# Check if Docker is available AND host is local (Docker checks only make sense locally)
HAS_DOCKER=false
IS_LOCAL=false
if [[ "$HOST" == "localhost" || "$HOST" == "127.0.0.1" || "$HOST" == "$(hostname)" || "$HOST" == "$(hostname -s 2>/dev/null)" ]]; then
  IS_LOCAL=true
fi
if command -v docker &> /dev/null && [[ "$IS_LOCAL" == true ]]; then
  HAS_DOCKER=true
fi

# 1. Docker container health (only when stack is on this machine)
if [[ "$HAS_DOCKER" == true ]]; then
  echo "=== Docker Container Status ==="
  
  # Get host uptime (skip gracefully if unavailable)
  HOST_UPTIME_SECONDS=0
  if [[ "$(uname)" == "Darwin" ]]; then
    BOOT_TIME=$(/usr/sbin/sysctl -n kern.boottime 2>/dev/null | awk '{print $4}' | tr -d ',' || echo "0")
    if [[ "$BOOT_TIME" != "0" && -n "$BOOT_TIME" ]]; then
      HOST_UPTIME_SECONDS=$(($(date +%s) - BOOT_TIME))
    fi
  else
    HOST_UPTIME_SECONDS=$(awk '{print int($1)}' /proc/uptime 2>/dev/null || echo "0")
  fi
  
  HOST_UPTIME_HOURS=$((HOST_UPTIME_SECONDS / 3600))
  
  echo "  Host uptime: ${HOST_UPTIME_HOURS}h"
  echo ""
  
  # Check common container names
  for container in radarr sonarr lidarr readarr prowlarr bazarr overseerr plex; do
    if docker ps --format '{{.Names}}' 2>/dev/null | grep -q "^${container}\$"; then
      UPTIME=$(docker inspect -f '{{.State.StartedAt}}' "$container" 2>/dev/null || echo "")
      if [[ -n "$UPTIME" ]]; then
        STARTED_TS=$(date -j -f "%Y-%m-%dT%H:%M:%S" "${UPTIME:0:19}" +%s 2>/dev/null || echo "0")
        NOW_TS=$(date +%s)
        CONTAINER_UPTIME_HOURS=$(( (NOW_TS - STARTED_TS) / 3600 ))
        
        if [[ $CONTAINER_UPTIME_HOURS -lt $((HOST_UPTIME_HOURS - 1)) ]]; then
          echo "  ⚠️  $container - Uptime: ${CONTAINER_UPTIME_HOURS}h (may have stale mounts)"
        else
          echo "  ✅ $container - Uptime: ${CONTAINER_UPTIME_HOURS}h"
        fi
      fi
    fi
  done
  echo ""
else
  echo "=== Docker Status ==="
  echo "  ℹ️  Docker not available (skip container checks)"
  echo ""
fi

# 2. Queue warnings
echo "=== Queue Warnings ==="

check_queue_warnings() {
  local service=$1
  local port=$2
  local api_key=$3
  
  if [[ -z "$api_key" ]]; then
    return
  fi
  
  queue=$(curl -sf -H "X-Api-Key: ${api_key}" "http://${HOST}:${port}/api/v3/queue" 2>/dev/null || echo '{"records":[]}')
  
  warnings=$(echo "$queue" | jq -r '.records[] | select(.status == "warning" or .status == "failed") | "  ⚠️  \(.title): \(.statusMessages[0].messages[0] // .status)"' 2>/dev/null)
  
  if [[ -n "$warnings" ]]; then
    echo "$warnings"
  fi
}

if [[ -n "$RADARR_KEY" ]]; then
  echo "Radarr:"
  check_queue_warnings "Radarr" 7878 "$RADARR_KEY"
fi

if [[ -n "$SONARR_KEY" ]]; then
  echo "Sonarr:"
  check_queue_warnings "Sonarr" 8989 "$SONARR_KEY"
fi

if [[ -z "$RADARR_KEY" && -z "$SONARR_KEY" ]]; then
  echo "  (no API keys configured)"
fi

echo ""

# 3. Recent import failures
echo "=== Recent Import Failures ==="

check_failed_imports() {
  local service=$1
  local port=$2
  local api_key=$3
  
  if [[ -z "$api_key" ]]; then
    return
  fi
  
  history=$(curl -sf -H "X-Api-Key: ${api_key}" \
    "http://${HOST}:${port}/api/v3/history?pageSize=20&eventType=3" 2>/dev/null || echo '{"records":[]}')
  
  failures=$(echo "$history" | jq -r '.records[] | select(.eventType == "downloadFailed") | "  ❌ \(.sourceTitle): \(.data.message // "Unknown error")"' 2>/dev/null | head -5)
  
  if [[ -n "$failures" ]]; then
    echo "$failures"
  else
    echo "  ✅ No recent failures"
  fi
}

if [[ -n "$RADARR_KEY" ]]; then
  echo "Radarr:"
  check_failed_imports "Radarr" 7878 "$RADARR_KEY"
  echo ""
fi

if [[ -n "$SONARR_KEY" ]]; then
  echo "Sonarr:"
  check_failed_imports "Sonarr" 8989 "$SONARR_KEY"
  echo ""
fi

# 4. Disk space (if we can detect volumes)
echo "=== Disk Space ==="

# Try to get root folders from Radarr/Sonarr
if [[ -n "$RADARR_KEY" ]]; then
  folders=$(curl -sf -H "X-Api-Key: ${RADARR_KEY}" "http://${HOST}:7878/api/v3/rootfolder" 2>/dev/null || echo '[]')
  
  echo "$folders" | jq -r '.[] | "  Radarr: \(.path) - \(.freeSpace / 1024 / 1024 / 1024 | floor)GB free"' 2>/dev/null
fi

if [[ -n "$SONARR_KEY" ]]; then
  folders=$(curl -sf -H "X-Api-Key: ${SONARR_KEY}" "http://${HOST}:8989/api/v3/rootfolder" 2>/dev/null || echo '[]')
  
  echo "$folders" | jq -r '.[] | "  Sonarr: \(.path) - \(.freeSpace / 1024 / 1024 / 1024 | floor)GB free"' 2>/dev/null
fi

echo ""

# 5. Common issue recommendations
echo "=== Recommendations ==="

if [[ "$HAS_DOCKER" == true ]]; then
  # Check for stale mounts
  for container in radarr sonarr; do
    if docker ps --format '{{.Names}}' 2>/dev/null | grep -q "^${container}\$"; then
      UPTIME=$(docker inspect -f '{{.State.StartedAt}}' "$container" 2>/dev/null || echo "")
      if [[ -n "$UPTIME" ]]; then
        STARTED_TS=$(date -j -f "%Y-%m-%dT%H:%M:%S" "${UPTIME:0:19}" +%s 2>/dev/null || echo "0")
        NOW_TS=$(date +%s)
        CONTAINER_UPTIME_HOURS=$(( (NOW_TS - STARTED_TS) / 3600 ))
        
        if [[ $CONTAINER_UPTIME_HOURS -lt $((HOST_UPTIME_HOURS - 1)) ]]; then
          echo "  💡 Container $container has lower uptime than host - consider restart:"
          echo "     docker restart $container"
        fi
      fi
    fi
  done
fi

echo "  💡 If seeing 'No files eligible for import':"
echo "     - Check remote path mappings (Settings → Download Clients)"
echo "     - Verify download client category matches"
echo "     - Check container can access download directory"
echo ""
echo "  💡 For stuck downloads:"
echo "     - Verify download client is running and accessible"
echo "     - Check indexer health in Prowlarr"
echo "     - Ensure sufficient disk space"

echo ""
echo "✅ Diagnostics complete"
```

### scripts/discover.sh

```shell
#!/usr/bin/env bash
# discover.sh - Auto-discover *arr services on common ports
# Usage: discover.sh <host>

set -euo pipefail

HOST="${1:-}"

if [[ -z "$HOST" ]]; then
  echo "Usage: $0 <host-ip-or-hostname>"
  echo ""
  echo "Scans for common *arr services and reports what's running."
  echo ""
  echo "Example:"
  echo "  $0 192.168.1.100"
  echo "  $0 media-server.local"
  exit 1
fi

# Service definitions: name:port:path
SERVICES=(
  "Sonarr:8989:/api/v3/system/status"
  "Radarr:7878:/api/v3/system/status"
  "Lidarr:8686:/api/v1/system/status"
  "Readarr:8787:/api/v1/system/status"
  "Prowlarr:9696:/api/v1/system/status"
  "Bazarr:6767:/api/system/status"
  "Overseerr:5055:/api/v1/status"
  "Plex:32400:/identity"
  "Tautulli:8181:/api/v2?cmd=get_tautulli_info"
)

echo "🔍 Scanning $HOST for *arr services..."
echo ""

FOUND=0

for service in "${SERVICES[@]}"; do
  IFS=: read -r name port path <<< "$service"
  
  # Try HTTP connection with timeout — 200 or 401 both mean the service is running
  http_code=$(curl -s -o /dev/null -w "%{http_code}" --connect-timeout 3 "http://${HOST}:${port}${path}" 2>/dev/null || echo "000")
  
  if [[ "$http_code" == "200" ]]; then
    echo "✅ $name - http://${HOST}:${port}"
    FOUND=$((FOUND + 1))
  elif [[ "$http_code" =~ ^(301|302|303|400|401|403)$ ]]; then
    echo "✅ $name - http://${HOST}:${port} (needs API key)"
    FOUND=$((FOUND + 1))
  else
    echo "❌ $name - not detected on port $port"
  fi
done

echo ""
if [[ $FOUND -eq 0 ]]; then
  echo "❌ No services found. Check:"
  echo "  - Host IP/hostname is correct"
  echo "  - Services are running"
  echo "  - Firewall allows connections"
  echo "  - Non-standard ports (if using different ports)"
  exit 1
else
  echo "✅ Found $FOUND service(s)"
  echo ""
  echo "Next steps:"
  echo "  1. Get API keys (see SKILL.md - API Key Discovery)"
  echo "  2. Run status.sh to verify connectivity"
fi
```

### scripts/downloads.sh

```shell
#!/usr/bin/env bash
# downloads.sh - SABnzbd download client operations
# Usage: downloads.sh <command> [options]
#
# Commands:
#   active           - Currently downloading
#   speed            - Current download speed
#   history [count]  - Download history (default: 20)
#   pause            - Pause downloads
#   resume           - Resume downloads
#   queue            - Full queue details

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
SABNZBD_KEY="${SABNZBD_KEY:-}"

if [[ -z "$HOST" ]]; then
  echo "❌ Error: CLAWARR_HOST not set"
  exit 1
fi

if [[ -z "$SABNZBD_KEY" ]]; then
  echo "❌ Error: SABNZBD_KEY not set"
  exit 1
fi

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required"
  exit 1
fi

show_help() {
  head -n 13 "$0" | grep "^#" | sed 's/^# \?//'
  exit 0
}

# Helper: call SABnzbd API
sabnzbd_api() {
  local mode=$1
  shift
  local params="$*"
  
  local url="http://${HOST}:38080/api?apikey=${SABNZBD_KEY}&mode=${mode}&output=json"
  if [[ -n "$params" ]]; then
    url="${url}&${params}"
  fi
  
  curl -sf "$url"
}

# Command: active
cmd_active() {
  echo "⬇️  Currently Downloading"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local queue
  queue=$(sabnzbd_api "queue")
  
  local paused
  paused=$(echo "$queue" | jq -r '.queue.paused')
  local speed
  speed=$(echo "$queue" | jq -r '.queue.speed')
  local size_left
  size_left=$(echo "$queue" | jq -r '.queue.sizeleft')
  local time_left
  time_left=$(echo "$queue" | jq -r '.queue.timeleft')
  
  if [[ "$paused" == "true" ]]; then
    echo "  Status: ⏸️  PAUSED"
  else
    echo "  Status: ▶️  ACTIVE"
  fi
  
  echo "  Speed: $speed"
  echo "  Remaining: $size_left"
  echo "  ETA: $time_left"
  echo ""
  
  local slots
  slots=$(echo "$queue" | jq '.queue.slots | length')
  
  if [[ $slots -eq 0 ]]; then
    echo "  No active downloads"
  else
    echo "  Active Downloads:"
    echo "$queue" | jq -r '.queue.slots[] | 
      "    \(.filename)
      Size: \(.size) | Progress: \(.percentage)% | ETA: \(.timeleft)
      "' | sed 's/^/  /'
  fi
  
  echo ""
}

# Command: speed
cmd_speed() {
  echo "⚡ Download Speed"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local queue
  queue=$(sabnzbd_api "queue")
  
  local speed
  speed=$(echo "$queue" | jq -r '.queue.speed')
  local kbps
  kbps=$(echo "$queue" | jq -r '.queue.kbpersec')
  
  echo "  Current Speed: $speed ($kbps KB/s)"
  
  local speed_limit
  speed_limit=$(echo "$queue" | jq -r '.queue.speedlimit')
  if [[ "$speed_limit" != "0" && "$speed_limit" != "null" ]]; then
    echo "  Speed Limit: $speed_limit KB/s"
  else
    echo "  Speed Limit: Unlimited"
  fi
  
  echo ""
}

# Command: history
cmd_history() {
  local count="${1:-20}"
  
  echo "📜 Download History (Last $count)"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local history
  history=$(sabnzbd_api "history" "limit=${count}")
  
  local slots
  slots=$(echo "$history" | jq '.history.slots | length')
  
  if [[ $slots -eq 0 ]]; then
    echo "  No download history"
    echo ""
    return
  fi
  
  echo "$history" | jq -r '.history.slots[] | 
    "  \(.name)
    Status: \(.status) | Size: \(.size) | Category: \(.category)
    Completed: \(.completed // "N/A")
    "' | sed 's/^/  /'
  
  echo ""
}

# Command: pause
cmd_pause() {
  echo "⏸️  Pausing downloads..."
  
  if sabnzbd_api "pause" >/dev/null 2>&1; then
    echo "✅ Downloads paused"
  else
    echo "❌ Failed to pause downloads"
  fi
}

# Command: resume
cmd_resume() {
  echo "▶️  Resuming downloads..."
  
  if sabnzbd_api "resume" >/dev/null 2>&1; then
    echo "✅ Downloads resumed"
  else
    echo "❌ Failed to resume downloads"
  fi
}

# Command: queue
cmd_queue() {
  echo "📋 Download Queue"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local queue
  queue=$(sabnzbd_api "queue")
  
  local total_size
  total_size=$(echo "$queue" | jq -r '.queue.size')
  local size_left
  size_left=$(echo "$queue" | jq -r '.queue.sizeleft')
  local slots
  slots=$(echo "$queue" | jq '.queue.slots | length')
  
  echo "  Total Queue Size: $total_size"
  echo "  Remaining: $size_left"
  echo "  Items: $slots"
  echo ""
  
  if [[ $slots -eq 0 ]]; then
    echo "  Queue is empty"
    echo ""
    return
  fi
  
  echo "$queue" | jq -r '.queue.slots[] | 
    "  [\(.nzo_id | .[0:8])] \(.filename)
    Size: \(.size) | Downloaded: \(.mb) MB / \(.size)
    Progress: \(.percentage)% | ETA: \(.timeleft)
    Priority: \(.priority) | Category: \(.cat)
    "' | sed 's/^/  /'
  
  echo ""
}

# Main command router
COMMAND="${1:-help}"

case "$COMMAND" in
  active)  cmd_active ;;
  speed)   cmd_speed ;;
  history) cmd_history "${2:-20}" ;;
  pause)   cmd_pause ;;
  resume)  cmd_resume ;;
  queue)   cmd_queue ;;
  help|--help|-h) show_help ;;
  *)
    echo "❌ Unknown command: $COMMAND"
    echo "Run '$0 help' for usage"
    exit 1
    ;;
esac
```

### scripts/indexers.sh

```shell
#!/usr/bin/env bash
# indexers.sh - Prowlarr indexer management
# Usage: indexers.sh <command> [options]
#
# Commands:
#   list              - List configured indexers with status
#   test [id]         - Test indexer connectivity (all or specific ID)
#   stats             - Indexer performance statistics

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
PROWLARR_KEY="${PROWLARR_KEY:-}"

if [[ -z "$HOST" ]]; then
  echo "❌ Error: CLAWARR_HOST not set"
  exit 1
fi

if [[ -z "$PROWLARR_KEY" ]]; then
  echo "❌ Error: PROWLARR_KEY not set"
  exit 1
fi

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required"
  exit 1
fi

show_help() {
  head -n 11 "$0" | grep "^#" | sed 's/^# \?//'
  exit 0
}

# Helper: call Prowlarr API
prowlarr_api() {
  local method=$1
  local endpoint=$2
  local data="${3:-}"
  
  local url="http://${HOST}:9696/api/v1${endpoint}"
  
  if [[ "$method" == "GET" ]]; then
    curl -sf -H "X-Api-Key: $PROWLARR_KEY" "$url"
  elif [[ "$method" == "POST" ]]; then
    curl -sf -X POST -H "X-Api-Key: $PROWLARR_KEY" -H "Content-Type: application/json" -d "$data" "$url"
  fi
}

# Command: list
cmd_list() {
  echo "📡 Configured Indexers"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local indexers
  indexers=$(prowlarr_api GET "/indexer")
  
  if [[ $(echo "$indexers" | jq 'length') -eq 0 ]]; then
    echo "  No indexers configured"
    echo ""
    return
  fi
  
  echo "$indexers" | jq -r '.[] | 
    "[ID:\(.id)] \(.name)
    Protocol: \(.protocol | ascii_upcase) | Priority: \(.priority)
    Status: \(if .enable then "✅ Enabled" else "⏸️  Disabled" end)
    "' | sed 's/^/  /'
  
  local total
  total=$(echo "$indexers" | jq 'length')
  local enabled
  enabled=$(echo "$indexers" | jq '[.[] | select(.enable == true)] | length')
  
  echo "  Total: $total | Enabled: $enabled"
  echo ""
}

# Command: test
cmd_test() {
  local id="${1:-}"
  
  if [[ -z "$id" ]]; then
    echo "🧪 Testing All Indexers"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    # Get all indexers
    local indexers
    indexers=$(prowlarr_api GET "/indexer")
    
    echo "$indexers" | jq -r '.[] | "\(.id) \(.name)"' | while read -r idx_id idx_name; do
      echo -n "  Testing $idx_name... "
      
      # Test individual indexer
      local test_data
      test_data=$(prowlarr_api GET "/indexer/$idx_id" | jq '{
        enable: .enable,
        name: .name,
        fields: .fields,
        implementationName: .implementationName,
        implementation: .implementation,
        configContract: .configContract,
        protocol: .protocol,
        priority: .priority
      }')
      
      if prowlarr_api POST "/indexer/test" "$test_data" >/dev/null 2>&1; then
        echo "✅ OK"
      else
        echo "❌ FAILED"
      fi
    done
  else
    echo "🧪 Testing Indexer ID: $id"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    # Get indexer config
    local indexer
    indexer=$(prowlarr_api GET "/indexer/$id")
    local name
    name=$(echo "$indexer" | jq -r '.name')
    
    echo -n "  Testing $name... "
    
    local test_data
    test_data=$(echo "$indexer" | jq '{
      enable: .enable,
      name: .name,
      fields: .fields,
      implementationName: .implementationName,
      implementation: .implementation,
      configContract: .configContract,
      protocol: .protocol,
      priority: .priority
    }')
    
    if prowlarr_api POST "/indexer/test" "$test_data" >/dev/null 2>&1; then
      echo "✅ OK"
    else
      echo "❌ FAILED"
    fi
  fi
  
  echo ""
}

# Command: stats
cmd_stats() {
  echo "📊 Indexer Performance Statistics"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  # Get indexer stats from history
  local history
  history=$(prowlarr_api GET "/history?pageSize=1000")
  
  if [[ $(echo "$history" | jq '.records | length') -eq 0 ]]; then
    echo "  No indexer history available"
    echo ""
    return
  fi
  
  echo ""
  echo "  Recent Activity (by indexer):"
  
  # Count queries per indexer
  echo "$history" | jq -r '.records[] | .indexer' | sort | uniq -c | sort -rn | while read -r count indexer; do
    printf "    %-30s %6d queries\n" "$indexer" "$count"
  done
  
  echo ""
  echo "  Query Types:"
  echo "$history" | jq -r '.records[] | .eventType' | sort | uniq -c | sort -rn | while read -r count type; do
    printf "    %-30s %6d\n" "$type" "$count"
  done
  
  echo ""
  echo "  Success vs Failures:"
  local successful
  successful=$(echo "$history" | jq '[.records[] | select(.successful == true)] | length')
  local failed
  failed=$(echo "$history" | jq '[.records[] | select(.successful == false)] | length')
  local total
  total=$(echo "$history" | jq '.records | length')
  
  echo "    Successful: $successful"
  echo "    Failed: $failed"
  echo "    Total: $total"
  
  if [[ $total -gt 0 ]]; then
    local success_rate
    success_rate=$(echo "scale=1; ($successful * 100) / $total" | bc)
    echo "    Success Rate: ${success_rate}%"
  fi
  
  echo ""
}

# Main command router
COMMAND="${1:-help}"

case "$COMMAND" in
  list)  cmd_list ;;
  test)  cmd_test "${2:-}" ;;
  stats) cmd_stats ;;
  help|--help|-h) show_help ;;
  *)
    echo "❌ Unknown command: $COMMAND"
    echo "Run '$0 help' for usage"
    exit 1
    ;;
esac
```

### scripts/kometa.sh

```shell
#!/usr/bin/env bash
# kometa.sh - Kometa (Plex Meta Manager) collection & overlay management
# Usage: kometa.sh <command> [args...]
# Requires: Docker access to kometa container or SSH

set -euo pipefail

DOCKER_HOST_SSH="${KOMETA_SSH:-}"
DOCKER_CMD="${KOMETA_DOCKER_CMD:-docker}"
CONTAINER="${KOMETA_CONTAINER:-kometa}"
HOST="${CLAWARR_HOST:-}"
PLEX_TOKEN="${PLEX_TOKEN:-}"

docker_exec() {
  if [[ -n "$DOCKER_HOST_SSH" ]]; then
    ssh "$DOCKER_HOST_SSH" "${DOCKER_CMD} $*" 2>&1
  else
    ${DOCKER_CMD} "$@" 2>&1
  fi
}

run_kometa() {
  if [[ -n "$DOCKER_HOST_SSH" ]]; then
    ssh "$DOCKER_HOST_SSH" "${DOCKER_CMD} exec ${CONTAINER} python kometa.py $*" 2>&1
  else
    ${DOCKER_CMD} exec "${CONTAINER}" python kometa.py "$@" 2>&1
  fi
}

cmd_status() {
  echo "🎨 Kometa Status"
  echo ""

  local state
  state=$(docker_exec inspect --format '{{.State.Status}}' "$CONTAINER" 2>/dev/null || echo "not_found")

  if [[ "$state" == "not_found" ]]; then
    echo "  ❌ Container '${CONTAINER}' not found"
    return
  fi

  echo "  Container: ${CONTAINER} (${state})"

  # Check last run
  local logs
  logs=$(docker_exec logs --tail 30 "$CONTAINER" 2>&1)
  local last_run
  last_run=$(echo "$logs" | grep -i "finished\|complete\|run start" | tail -1)
  if [[ -n "$last_run" ]]; then
    echo "  Last activity: ${last_run}"
  fi

  # Check config exists
  if [[ -n "$DOCKER_HOST_SSH" ]]; then
    local config_exists
    config_exists=$(ssh "$DOCKER_HOST_SSH" "test -f ${DOCKER_CONFIG_BASE:-/volume1/docker}/kometa/config.yml && echo yes || echo no" 2>/dev/null)
    echo "  Config: $([ "$config_exists" = "yes" ] && echo "✅ Found" || echo "❌ Missing")"
  fi
}

cmd_run() {
  local library="${1:-}"
  echo "🎨 Running Kometa..."
  echo ""
  if [[ -n "$library" ]]; then
    echo "Library: ${library}"
    docker_exec run --rm \
      -v ${DOCKER_CONFIG_BASE:-/volume1/docker}/kometa:/config \
      kometateam/kometa:latest \
      --run --run-libraries "${library}" 2>&1 | tail -20
  else
    echo "Running all libraries..."
    docker_exec run --rm \
      -v ${DOCKER_CONFIG_BASE:-/volume1/docker}/kometa:/config \
      kometateam/kometa:latest \
      --run 2>&1 | tail -40
  fi
}

cmd_collections() {
  echo "📚 Kometa Collections"
  echo ""
  if [[ -z "$HOST" || -z "$PLEX_TOKEN" ]]; then
    echo "  Need CLAWARR_HOST and PLEX_TOKEN to query Plex collections"
    return
  fi

  # Query Plex for collections
  local sections
  sections=$(curl -sf -H "X-Plex-Token: ${PLEX_TOKEN}" \
    "http://${HOST}:32400/library/sections" 2>/dev/null)

  echo "$sections" | jq -r '.MediaContainer.Directory[] | "\(.key) \(.title)"' 2>/dev/null | while read -r key title; do
    echo "  📁 ${title}:"
    local cols
    cols=$(curl -sf -H "X-Plex-Token: ${PLEX_TOKEN}" \
      "http://${HOST}:32400/library/sections/${key}/collections" 2>/dev/null)
    local count
    count=$(echo "$cols" | jq '.MediaContainer.size // 0' 2>/dev/null)
    if [[ "$count" != "0" && "$count" != "null" ]]; then
      echo "$cols" | jq -r '.MediaContainer.Metadata[:15][] | "    - \(.title) (\(.childCount // 0) items)"' 2>/dev/null
      if [[ $(echo "$cols" | jq '.MediaContainer.size' 2>/dev/null) -gt 15 ]]; then
        echo "    ... and more"
      fi
    else
      echo "    (no collections)"
    fi
    echo ""
  done
}

cmd_overlays() {
  echo "🏷️ Overlay Status"
  echo ""
  echo "  Overlays are applied during Kometa runs."
  echo "  Check config for enabled overlays:"
  echo ""
  cmd_config | grep -A 3 "overlay" || echo "  No overlay config found"
}

cmd_config() {
  echo "⚙️ Kometa Configuration"
  echo ""
  if [[ -n "$DOCKER_HOST_SSH" ]]; then
    ssh "$DOCKER_HOST_SSH" "cat ${DOCKER_CONFIG_BASE:-/volume1/docker}/kometa/config.yml 2>/dev/null" || echo "  No config found"
  else
    docker_exec exec "$CONTAINER" cat /config/config.yml 2>/dev/null || echo "  No config found"
  fi
}

cmd_logs() {
  local count="${1:-50}"
  echo "📋 Kometa Logs (last ${count} lines)"
  echo ""
  docker_exec logs --tail "$count" "$CONTAINER" 2>&1
}

cmd_templates() {
  echo "📝 Available Kometa Default Collections"
  echo ""
  echo "  Collection Files:"
  echo "    - basic: Basic genre collections"
  echo "    - imdb: IMDb Top 250, Popular, etc."
  echo "    - tmdb: TMDb Popular, Top Rated, Trending"
  echo "    - trakt: Trakt Trending, Popular, Anticipated"
  echo "    - flixpatrol: Streaming platform top 10s"
  echo "    - anidb: Anime collections"
  echo "    - myanimelist: MAL top anime"
  echo "    - oscars: Academy Award collections"
  echo "    - golden: Golden Globe collections"
  echo "    - spirit: Spirit Award collections"
  echo "    - separator: Visual separators between collection groups"
  echo ""
  echo "  Overlay Files:"
  echo "    - resolution: 4K/1080p/720p badges"
  echo "    - audio_codec: Atmos/DTS-X/TrueHD badges"
  echo "    - video_format: HDR/DV badges"
  echo "    - streaming: Netflix/Disney+/etc logos"
  echo "    - ratings: IMDb/TMDb/RT ratings overlay"
  echo "    - ribbon: Award ribbons"
  echo "    - status: Returning/Ended/Canceled for shows"
  echo ""
  echo "  Add to config.yml under library > collection_files/overlay_files:"
  echo "    collection_files:"
  echo "      - default: imdb"
  echo "      - default: tmdb"
  echo "    overlay_files:"
  echo "      - default: resolution"
}

usage() {
  cat <<EOF
Usage: kometa.sh <command> [args...]

Commands:
  status                Check Kometa container status
  run [library]         Run Kometa (all libraries or specific)
  collections           Show Plex collections (created by Kometa)
  overlays              Check overlay configuration
  config                Show Kometa config
  templates             List available default collections/overlays
  logs [count]          View recent logs

Environment:
  KOMETA_SSH            SSH host for remote Docker
  KOMETA_DOCKER_CMD     Docker command (default: docker)
  KOMETA_CONTAINER      Container name (default: kometa)
  CLAWARR_HOST          Host IP (for Plex queries)
  PLEX_TOKEN            Plex auth token
EOF
}

case "${1:-}" in
  status) cmd_status ;;
  run) shift; cmd_run "${1:-}" ;;
  collections) cmd_collections ;;
  overlays) cmd_overlays ;;
  config) cmd_config ;;
  templates) cmd_templates ;;
  logs) shift; cmd_logs "${1:-50}" ;;
  *) usage ;;
esac
```

### scripts/letterboxd.sh

```shell
#!/usr/bin/env bash
# letterboxd.sh - Letterboxd integration (export/import focus)
# Usage: letterboxd.sh <command> [options]
#
# Commands:
#   export [file]                - Export from Plex/Radarr as Letterboxd CSV
#   export-from-trakt <in> <out> - Convert Trakt JSON to Letterboxd CSV
#   import <file>                - Import Letterboxd CSV to local tracking
#   profile <username>           - Scrape public profile stats
#   diary <username> [year]      - View public diary

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
TAUTULLI_KEY="${TAUTULLI_KEY:-}"
RADARR_KEY="${RADARR_KEY:-}"

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required"
  exit 1
fi

if ! command -v curl &> /dev/null; then
  echo "❌ Error: curl is required"
  exit 1
fi

show_help() {
  head -n 12 "$0" | grep "^#" | sed 's/^# \?//'
  exit 0
}

# Command: export (from Plex/Radarr)
cmd_export() {
  local output_file="${1:-letterboxd_import_$(date +%Y%m%d_%H%M%S).csv}"
  
  echo "📤 Exporting to Letterboxd CSV: $output_file"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  # CSV header (Letterboxd format)
  echo "Date,Letterboxd URI,Name,Year,Directors,Rating,Rewatch,Tags,Watched Date" > "$output_file"
  
  if [[ -n "$TAUTULLI_KEY" ]] && [[ -n "$HOST" ]]; then
    echo "Fetching watch history from Tautulli..."
    
    local history
    history=$(curl -sf "http://${HOST}:8181/api/v2?apikey=${TAUTULLI_KEY}&cmd=get_history&length=10000&media_type=movie")
    
    if [[ -z "$history" ]]; then
      echo "❌ Failed to fetch Tautulli history"
      exit 1
    fi
    
    local count
    count=$(echo "$history" | jq -r '.response.data.recordsFiltered')
    
    echo "Processing $count movies..."
    echo ""
    
    # Transform to Letterboxd CSV format
    echo "$history" | jq -r '.response.data.data[] | 
      select(.watched_status == 1) | 
      [
        (.date | tonumber | strftime("%Y-%m-%d")),
        "",
        .title,
        .year,
        "",
        "",
        "No",
        "",
        (.date | tonumber | strftime("%Y-%m-%d"))
      ] | @csv' >> "$output_file"
    
    local exported
    exported=$(wc -l < "$output_file")
    exported=$((exported - 1))  # Subtract header
    
    echo "✅ Exported $exported movies to: $output_file"
    echo ""
    echo "Upload at: https://letterboxd.com/import/"
    echo ""
    
  elif [[ -n "$RADARR_KEY" ]] && [[ -n "$HOST" ]]; then
    echo "Fetching movie library from Radarr..."
    
    local movies
    movies=$(curl -sf -H "X-Api-Key: $RADARR_KEY" "http://${HOST}:7878/api/v3/movie")
    
    if [[ -z "$movies" ]]; then
      echo "❌ Failed to fetch Radarr library"
      exit 1
    fi
    
    echo "Processing movies..."
    echo ""
    
    # Transform to Letterboxd CSV format (only movies with files)
    echo "$movies" | jq -r '.[] | 
      select(.hasFile == true) | 
      [
        (.added | split("T")[0]),
        "",
        .title,
        .year,
        "",
        "",
        "No",
        "",
        (.added | split("T")[0])
      ] | @csv' >> "$output_file"
    
    local exported
    exported=$(wc -l < "$output_file")
    exported=$((exported - 1))  # Subtract header
    
    echo "✅ Exported $exported movies to: $output_file"
    echo ""
    echo "Upload at: https://letterboxd.com/import/"
    echo ""
    
  else
    echo "❌ Neither Tautulli nor Radarr configured"
    echo ""
    echo "Set one of:"
    echo "  • TAUTULLI_KEY + CLAWARR_HOST (for watch history)"
    echo "  • RADARR_KEY + CLAWARR_HOST (for library)"
    exit 1
  fi
}

# Command: export-from-trakt
cmd_export_from_trakt() {
  local input_file="${1:-}"
  local output_file="${2:-letterboxd_from_trakt_$(date +%Y%m%d_%H%M%S).csv}"
  
  if [[ -z "$input_file" ]]; then
    echo "Usage: letterboxd.sh export-from-trakt <trakt_json> [output_csv]"
    exit 1
  fi
  
  if [[ ! -f "$input_file" ]]; then
    echo "❌ File not found: $input_file"
    exit 1
  fi
  
  echo "📤 Converting Trakt history to Letterboxd CSV"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  # CSV header
  echo "Date,Letterboxd URI,Name,Year,Directors,Rating,Rewatch,Tags,Watched Date" > "$output_file"
  
  # Convert Trakt JSON to Letterboxd CSV (movies only)
  jq -r '.[] | 
    select(.type == "movie") | 
    [
      (.watched_at | split("T")[0]),
      "",
      .movie.title,
      .movie.year,
      "",
      "",
      "No",
      "",
      (.watched_at | split("T")[0])
    ] | @csv' "$input_file" >> "$output_file"
  
  local count
  count=$(wc -l < "$output_file")
  count=$((count - 1))  # Subtract header
  
  echo "✅ Converted $count movies to: $output_file"
  echo ""
  echo "Upload at: https://letterboxd.com/import/"
  echo ""
}

# Command: import
cmd_import() {
  local file="${1:-}"
  
  if [[ -z "$file" ]]; then
    echo "Usage: letterboxd.sh import <letterboxd_csv>"
    exit 1
  fi
  
  if [[ ! -f "$file" ]]; then
    echo "❌ File not found: $file"
    exit 1
  fi
  
  echo "📥 Importing Letterboxd diary"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local local_db="$HOME/.config/clawarr/letterboxd_import.json"
  mkdir -p "$(dirname "$local_db")"
  
  # Parse CSV and convert to JSON
  local entries='[]'
  local line_num=0
  
  while IFS=, read -r date uri name year directors rating rewatch tags watched_date; do
    line_num=$((line_num + 1))
    
    # Skip header
    if [[ $line_num -eq 1 ]]; then
      continue
    fi
    
    # Clean quotes from CSV parsing
    name=$(echo "$name" | sed 's/^"//;s/"$//')
    year=$(echo "$year" | sed 's/^"//;s/"$//')
    date=$(echo "$date" | sed 's/^"//;s/"$//')
    rating=$(echo "$rating" | sed 's/^"//;s/"$//')
    
    # Create entry
    local entry
    entry=$(jq -n \
      --arg name "$name" \
      --arg year "$year" \
      --arg date "$date" \
      --arg rating "$rating" \
      '{title: $name, year: $year, watched_date: $date, rating: $rating}')
    
    entries=$(echo "$entries" | jq --argjson entry "$entry" '. + [$entry]')
  done < "$file"
  
  # Save to local DB
  echo "$entries" > "$local_db"
  
  local count
  count=$(echo "$entries" | jq 'length')
  
  echo "✅ Imported $count movies to local database"
  echo "   Saved to: $local_db"
  echo ""
}

# Command: profile
cmd_profile() {
  local username="${1:-}"
  
  if [[ -z "$username" ]]; then
    echo "Usage: letterboxd.sh profile <username>"
    exit 1
  fi
  
  echo "👤 Letterboxd Profile: $username"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  echo "Fetching public profile..."
  
  # Scrape public profile stats
  local profile_html
  profile_html=$(curl -sf "https://letterboxd.com/$username/" || echo "")
  
  if [[ -z "$profile_html" ]]; then
    echo "❌ Could not fetch profile (user may not exist or be private)"
    exit 1
  fi
  
  # Extract basic stats using grep/sed
  local films
  films=$(echo "$profile_html" | grep -o 'Films[^<]*<span[^>]*>[^<]*' | sed 's/.*<span[^>]*>//' | head -1)
  
  local this_year
  this_year=$(echo "$profile_html" | grep -o 'This year[^<]*<span[^>]*>[^<]*' | sed 's/.*<span[^>]*>//' | head -1)
  
  local lists
  lists=$(echo "$profile_html" | grep -o 'Lists[^<]*<span[^>]*>[^<]*' | sed 's/.*<span[^>]*>//' | head -1)
  
  echo "Profile: https://letterboxd.com/$username/"
  echo ""
  
  if [[ -n "$films" ]]; then
    echo "Films watched: $films"
  fi
  
  if [[ -n "$this_year" ]]; then
    echo "This year: $this_year"
  fi
  
  if [[ -n "$lists" ]]; then
    echo "Lists: $lists"
  fi
  
  echo ""
  echo "Note: Limited data available via web scraping"
  echo "      For full integration, apply for Letterboxd API access"
  echo ""
}

# Command: diary
cmd_diary() {
  local username="${1:-}"
  local year="${2:-$(date +%Y)}"
  
  if [[ -z "$username" ]]; then
    echo "Usage: letterboxd.sh diary <username> [year]"
    exit 1
  fi
  
  echo "📖 Letterboxd Diary: $username ($year)"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  echo "Fetching diary..."
  
  # Scrape public diary
  local diary_html
  diary_html=$(curl -sf "https://letterboxd.com/$username/films/diary/for/$year/" || echo "")
  
  if [[ -z "$diary_html" ]]; then
    echo "❌ Could not fetch diary (user may not exist or be private)"
    exit 1
  fi
  
  # Extract diary entries (basic parsing)
  # This is very simplified - full parsing would need more robust HTML handling
  echo "Recent entries:"
  echo ""
  
  echo "$diary_html" | grep -o 'data-film-name="[^"]*"' | sed 's/data-film-name="//;s/"$//' | head -20 | while read -r film; do
    echo "  • $film"
  done
  
  echo ""
  echo "View full diary: https://letterboxd.com/$username/films/diary/for/$year/"
  echo ""
  echo "Note: Limited data available via web scraping"
  echo ""
}

# Main command router
COMMAND="${1:-help}"

case "$COMMAND" in
  export)              cmd_export "${2:-}" ;;
  export-from-trakt)   cmd_export_from_trakt "${2:-}" "${3:-}" ;;
  import)              cmd_import "${2:-}" ;;
  profile)             cmd_profile "${2:-}" ;;
  diary)               cmd_diary "${2:-}" "${3:-}" ;;
  help|--help|-h)      show_help ;;
  *)
    echo "❌ Unknown command: $COMMAND"
    echo "Run '$0 help' for usage"
    exit 1
    ;;
esac
```

### scripts/library.sh

```shell
#!/usr/bin/env bash
# library.sh - Deep library exploration for Sonarr/Radarr
# Usage: library.sh <command> [options]
#
# Commands:
#   stats [app]          - Overall library statistics
#   quality [app]        - Quality profile breakdown
#   missing [app]        - Missing/wanted content
#   unmonitored [app]    - Unmonitored content
#   recent [app] [days]  - Recently added (default: 7 days)
#   genres [app]         - Genre distribution
#   years [app]          - Year distribution
#   studios [app]        - Studio/network breakdown
#   nofiles [app]        - Monitored content with no files
#   disk [app]           - Disk usage by root folder
#
# App: radarr, sonarr, lidarr (default: all)

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
SONARR_KEY="${SONARR_KEY:-}"
RADARR_KEY="${RADARR_KEY:-}"
LIDARR_KEY="${LIDARR_KEY:-}"

if [[ -z "$HOST" ]]; then
  echo "❌ Error: CLAWARR_HOST not set"
  echo "Usage: export CLAWARR_HOST=192.168.1.100"
  exit 1
fi

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required but not installed"
  exit 1
fi

show_help() {
  head -n 20 "$0" | grep "^#" | sed 's/^# \?//'
  exit 0
}

# Helper: call API
api_call() {
  local app=$1
  local endpoint=$2
  local key=""
  local port=""
  local api_ver=""
  
  case "$app" in
    radarr)
      key="$RADARR_KEY"
      port=7878
      api_ver="v3"
      ;;
    sonarr)
      key="$SONARR_KEY"
      port=8989
      api_ver="v3"
      ;;
    lidarr)
      key="$LIDARR_KEY"
      port=8686
      api_ver="v1"
      ;;
    *)
      echo "❌ Unknown app: $app"
      return 1
      ;;
  esac
  
  if [[ -z "$key" ]]; then
    echo "❌ API key not set for $app"
    return 1
  fi
  
  curl -sf -H "X-Api-Key: $key" "http://${HOST}:${port}/api/${api_ver}${endpoint}"
}

# Command: stats
cmd_stats() {
  local app="${1:-all}"
  
  if [[ "$app" == "all" || "$app" == "radarr" ]] && [[ -n "$RADARR_KEY" ]]; then
    echo "📊 Radarr Library Statistics"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    local data
    data=$(api_call radarr "/movie")
    
    local total
    total=$(echo "$data" | jq 'length')
    local monitored
    monitored=$(echo "$data" | jq '[.[] | select(.monitored == true)] | length')
    local downloaded
    downloaded=$(echo "$data" | jq '[.[] | select(.hasFile == true)] | length')
    local missing
    missing=$(echo "$data" | jq '[.[] | select(.monitored == true and .hasFile == false)] | length')
    local size
    size=$(echo "$data" | jq '[.[] | select(.hasFile == true) | .sizeOnDisk] | add')
    local size_gb
    size_gb=$(echo "scale=2; $size / 1073741824" | bc)
    
    echo "  Total Movies: $total"
    echo "  Monitored: $monitored"
    echo "  Downloaded: $downloaded"
    echo "  Missing: $missing"
    echo "  Disk Usage: ${size_gb} GB"
    echo ""
  fi
  
  if [[ "$app" == "all" || "$app" == "sonarr" ]] && [[ -n "$SONARR_KEY" ]]; then
    echo "📊 Sonarr Library Statistics"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    local series_data
    series_data=$(api_call sonarr "/series")
    local episode_data
    episode_data=$(api_call sonarr "/episode")
    
    local total_series
    total_series=$(echo "$series_data" | jq 'length')
    local monitored_series
    monitored_series=$(echo "$series_data" | jq '[.[] | select(.monitored == true)] | length')
    local total_episodes
    total_episodes=$(echo "$episode_data" | jq 'length')
    local downloaded_episodes
    downloaded_episodes=$(echo "$episode_data" | jq '[.[] | select(.hasFile == true)] | length')
    local missing_episodes
    missing_episodes=$(echo "$episode_data" | jq '[.[] | select(.monitored == true and .hasFile == false)] | length')
    local size
    size=$(echo "$series_data" | jq '[.[] | .statistics.sizeOnDisk] | add')
    local size_gb
    size_gb=$(echo "scale=2; $size / 1073741824" | bc)
    
    echo "  Total Series: $total_series"
    echo "  Monitored Series: $monitored_series"
    echo "  Total Episodes: $total_episodes"
    echo "  Downloaded Episodes: $downloaded_episodes"
    echo "  Missing Episodes: $missing_episodes"
    echo "  Disk Usage: ${size_gb} GB"
    echo ""
  fi
  
  if [[ "$app" == "all" || "$app" == "lidarr" ]] && [[ -n "$LIDARR_KEY" ]]; then
    echo "📊 Lidarr Library Statistics"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    local artist_data
    artist_data=$(api_call lidarr "/artist")
    
    local total_artists
    total_artists=$(echo "$artist_data" | jq 'length')
    local monitored_artists
    monitored_artists=$(echo "$artist_data" | jq '[.[] | select(.monitored == true)] | length')
    local total_albums
    total_albums=$(echo "$artist_data" | jq '[.[] | .statistics.albumCount] | add')
    local size
    size=$(echo "$artist_data" | jq '[.[] | .statistics.sizeOnDisk] | add')
    local size_gb
    size_gb=$(echo "scale=2; $size / 1073741824" | bc)
    
    echo "  Total Artists: $total_artists"
    echo "  Monitored Artists: $monitored_artists"
    echo "  Total Albums: $total_albums"
    echo "  Disk Usage: ${size_gb} GB"
    echo ""
  fi
}

# Command: quality breakdown
cmd_quality() {
  local app="${1:-radarr}"
  
  echo "📊 Quality Profile Breakdown - $(echo "$app" | tr '[:lower:]' '[:upper:]')"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  if [[ "$app" == "radarr" ]]; then
    local profiles
    profiles=$(api_call radarr "/qualityprofile")
    local movies
    movies=$(api_call radarr "/movie")
    
    echo "$profiles" | jq -r '.[] | .name' | while read -r profile; do
      local count
      count=$(echo "$movies" | jq "[.[] | select(.qualityProfileId == $(echo "$profiles" | jq -r ".[] | select(.name == \"$profile\") | .id"))] | length")
      printf "  %-30s %5d movies\n" "$profile" "$count"
    done
  elif [[ "$app" == "sonarr" ]]; then
    local profiles
    profiles=$(api_call sonarr "/qualityprofile")
    local series
    series=$(api_call sonarr "/series")
    
    echo "$profiles" | jq -r '.[] | .name' | while read -r profile; do
      local count
      count=$(echo "$series" | jq "[.[] | select(.qualityProfileId == $(echo "$profiles" | jq -r ".[] | select(.name == \"$profile\") | .id"))] | length")
      printf "  %-30s %5d series\n" "$profile" "$count"
    done
  fi
  echo ""
}

# Command: missing content
cmd_missing() {
  local app="${1:-all}"
  
  if [[ "$app" == "all" || "$app" == "radarr" ]] && [[ -n "$RADARR_KEY" ]]; then
    echo "📋 Missing Movies (Radarr)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    local data
    data=$(api_call radarr "/movie")
    
    echo "$data" | jq -r '.[] | select(.monitored == true and .hasFile == false) | "\(.title) (\(.year))"' | head -20
    
    local count
    count=$(echo "$data" | jq '[.[] | select(.monitored == true and .hasFile == false)] | length')
    if [[ $count -gt 20 ]]; then
      echo "  ... and $((count - 20)) more"
    fi
    echo ""
  fi
  
  if [[ "$app" == "all" || "$app" == "sonarr" ]] && [[ -n "$SONARR_KEY" ]]; then
    echo "📋 Missing Episodes (Sonarr)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    local series
    series=$(api_call sonarr "/series")
    
    echo "$series" | jq -r '.[] | select(.statistics.episodeFileCount < .statistics.totalEpisodeCount and .monitored == true) | "\(.title): \(.statistics.totalEpisodeCount - .statistics.episodeFileCount) missing"' | head -20
    echo ""
  fi
}

# Command: unmonitored content
cmd_unmonitored() {
  local app="${1:-radarr}"
  
  echo "⏸️  Unmonitored Content - $(echo "$app" | tr '[:lower:]' '[:upper:]')"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  if [[ "$app" == "radarr" ]]; then
    local data
    data=$(api_call radarr "/movie")
    echo "$data" | jq -r '.[] | select(.monitored == false) | "\(.title) (\(.year))"' | head -20
  elif [[ "$app" == "sonarr" ]]; then
    local data
    data=$(api_call sonarr "/series")
    echo "$data" | jq -r '.[] | select(.monitored == false) | .title' | head -20
  fi
  echo ""
}

# Command: recently added
cmd_recent() {
  local app="${1:-radarr}"
  local days="${2:-7}"
  local cutoff_date
  cutoff_date=$(date -u -v-${days}d +"%Y-%m-%dT%H:%M:%SZ" 2>/dev/null || date -u -d "${days} days ago" +"%Y-%m-%dT%H:%M:%SZ")
  
  echo "🆕 Recently Added (Last $days days) - $(echo "$app" | tr '[:lower:]' '[:upper:]')"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  if [[ "$app" == "radarr" ]]; then
    local data
    data=$(api_call radarr "/movie")
    echo "$data" | jq -r --arg cutoff "$cutoff_date" '.[] | select(.added >= $cutoff) | "\(.added | split("T")[0])  \(.title) (\(.year))"' | sort -r | head -20
  elif [[ "$app" == "sonarr" ]]; then
    local data
    data=$(api_call sonarr "/series")
    echo "$data" | jq -r --arg cutoff "$cutoff_date" '.[] | select(.added >= $cutoff) | "\(.added | split("T")[0])  \(.title)"' | sort -r | head -20
  fi
  echo ""
}

# Command: genres
cmd_genres() {
  local app="${1:-radarr}"
  
  echo "🎭 Genre Distribution - $(echo "$app" | tr '[:lower:]' '[:upper:]')"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  if [[ "$app" == "radarr" ]]; then
    local data
    data=$(api_call radarr "/movie")
    echo "$data" | jq -r '.[] | .genres[]' | sort | uniq -c | sort -rn | head -15 | while read -r count genre; do
      printf "  %-25s %5d\n" "$genre" "$count"
    done
  elif [[ "$app" == "sonarr" ]]; then
    local data
    data=$(api_call sonarr "/series")
    echo "$data" | jq -r '.[] | .genres[]' | sort | uniq -c | sort -rn | head -15 | while read -r count genre; do
      printf "  %-25s %5d\n" "$genre" "$count"
    done
  fi
  echo ""
}

# Command: years
cmd_years() {
  local app="${1:-radarr}"
  
  echo "📅 Year Distribution - $(echo "$app" | tr '[:lower:]' '[:upper:]')"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  if [[ "$app" == "radarr" ]]; then
    local data
    data=$(api_call radarr "/movie")
    echo "$data" | jq -r '.[] | .year' | sort | uniq -c | sort -rn | head -20 | while read -r count year; do
      printf "  %4s  %5d movies\n" "$year" "$count"
    done
  elif [[ "$app" == "sonarr" ]]; then
    local data
    data=$(api_call sonarr "/series")
    echo "$data" | jq -r '.[] | .year' | sort | uniq -c | sort -rn | head -20 | while read -r count year; do
      printf "  %4s  %5d series\n" "$year" "$count"
    done
  fi
  echo ""
}

# Command: studios/networks
cmd_studios() {
  local app="${1:-radarr}"
  
  if [[ "$app" == "radarr" ]]; then
    echo "🎬 Studio Distribution"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    local data
    data=$(api_call radarr "/movie")
    echo "$data" | jq -r '.[] | .studio // "Unknown"' | sort | uniq -c | sort -rn | head -15 | while read -r count studio; do
      printf "  %-30s %5d\n" "$studio" "$count"
    done
  elif [[ "$app" == "sonarr" ]]; then
    echo "📺 Network Distribution"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    local data
    data=$(api_call sonarr "/series")
    echo "$data" | jq -r '.[] | .network // "Unknown"' | sort | uniq -c | sort -rn | head -15 | while read -r count network; do
      printf "  %-30s %5d\n" "$network" "$count"
    done
  fi
  echo ""
}

# Command: no files
cmd_nofiles() {
  local app="${1:-radarr}"
  
  echo "❌ Monitored Content With No Files - $(echo "$app" | tr '[:lower:]' '[:upper:]')"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  if [[ "$app" == "radarr" ]]; then
    local data
    data=$(api_call radarr "/movie")
    echo "$data" | jq -r '.[] | select(.monitored == true and .hasFile == false) | "\(.title) (\(.year))"' | head -30
  elif [[ "$app" == "sonarr" ]]; then
    local data
    data=$(api_call sonarr "/series")
    echo "$data" | jq -r '.[] | select(.monitored == true and .statistics.episodeFileCount == 0) | .title' | head -30
  fi
  echo ""
}

# Command: disk usage
cmd_disk() {
  local app="${1:-all}"
  
  echo "💾 Disk Usage by Root Folder"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  if [[ "$app" == "all" || "$app" == "radarr" ]] && [[ -n "$RADARR_KEY" ]]; then
    echo "Radarr:"
    local folders
    folders=$(api_call radarr "/rootfolder")
    echo "$folders" | jq -r '.[] | "  \(.path): \(.freeSpace / 1073741824 | floor) GB free / \(.totalSpace / 1073741824 | floor) GB total"'
    echo ""
  fi
  
  if [[ "$app" == "all" || "$app" == "sonarr" ]] && [[ -n "$SONARR_KEY" ]]; then
    echo "Sonarr:"
    local folders
    folders=$(api_call sonarr "/rootfolder")
    echo "$folders" | jq -r '.[] | "  \(.path): \(.freeSpace / 1073741824 | floor) GB free / \(.totalSpace / 1073741824 | floor) GB total"'
    echo ""
  fi
  
  if [[ "$app" == "all" || "$app" == "lidarr" ]] && [[ -n "$LIDARR_KEY" ]]; then
    echo "Lidarr:"
    local folders
    folders=$(api_call lidarr "/rootfolder")
    echo "$folders" | jq -r '.[] | "  \(.path): \(.freeSpace / 1073741824 | floor) GB free / \(.totalSpace / 1073741824 | floor) GB total"'
    echo ""
  fi
}

# Main command router
COMMAND="${1:-help}"

case "$COMMAND" in
  stats)      cmd_stats "${2:-all}" ;;
  quality)    cmd_quality "${2:-radarr}" ;;
  missing)    cmd_missing "${2:-all}" ;;
  unmonitored) cmd_unmonitored "${2:-radarr}" ;;
  recent)     cmd_recent "${2:-radarr}" "${3:-7}" ;;
  genres)     cmd_genres "${2:-radarr}" ;;
  years)      cmd_years "${2:-radarr}" ;;
  studios)    cmd_studios "${2:-radarr}" ;;
  nofiles)    cmd_nofiles "${2:-radarr}" ;;
  disk)       cmd_disk "${2:-all}" ;;
  help|--help|-h) show_help ;;
  *)
    echo "❌ Unknown command: $COMMAND"
    echo "Run '$0 help' for usage"
    exit 1
    ;;
esac
```

### scripts/maintainerr.sh

```shell
#!/usr/bin/env bash
# maintainerr.sh - Maintainerr library cleanup management
# Usage: maintainerr.sh <command> [args...]
# Requires: CLAWARR_HOST (port 6246)

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
BASE_URL=""
PORT="${MAINTAINERR_PORT:-6246}"

init() {
  if [[ -z "$HOST" ]]; then
    echo "Error: CLAWARR_HOST not set" >&2; exit 1
  fi
  BASE_URL="http://${HOST}:${PORT}"
}

api() {
  local method="${1:-GET}"
  local endpoint="$2"
  shift 2
  curl -sf -X "$method" \
    -H "Content-Type: application/json" \
    "${BASE_URL}/api${endpoint}" "$@" 2>/dev/null
}

cmd_status() {
  echo "🧹 Maintainerr Status"
  echo ""
  if curl -sf -o /dev/null "${BASE_URL}" 2>/dev/null; then
    echo "  ✅ Running on ${BASE_URL}"
  else
    echo "  ❌ Not reachable on ${BASE_URL}"
    return
  fi

  # Get rules summary
  local rules
  rules=$(api GET "/rules" 2>/dev/null || echo "[]")
  local count
  count=$(echo "$rules" | jq 'length' 2>/dev/null || echo "0")
  echo "  Rules: ${count} configured"

  # Get collections
  local collections
  collections=$(api GET "/collections" 2>/dev/null || echo "[]")
  local col_count
  col_count=$(echo "$collections" | jq 'length' 2>/dev/null || echo "0")
  echo "  Collections: ${col_count} managed"
}

cmd_rules() {
  echo "📋 Maintainerr Rules"
  echo ""
  local data
  data=$(api GET "/rules")
  local count
  count=$(echo "$data" | jq 'length')
  if [[ "$count" == "0" ]]; then
    echo "  No rules configured. Create rules in the web UI at ${BASE_URL}"
    return
  fi
  echo "$data" | jq -r '.[] | "  [\(.id)] \(.name) - \(if .isActive then "✅ Active" else "⏸️ Paused" end) | Media: \(.mediaCount // 0) items"'
}

cmd_collections() {
  echo "📚 Maintainerr Collections"
  echo ""
  local data
  data=$(api GET "/collections")
  local count
  count=$(echo "$data" | jq 'length')
  if [[ "$count" == "0" ]]; then
    echo "  No collections. Collections are created by rules."
    return
  fi
  echo "$data" | jq -r '.[] | "  [\(.id)] \(.title) - \(.mediaCount // 0) items | Delete after: \(.deleteAfterDays // "never") days"'
}

cmd_run() {
  local rule_id="${1:-}"
  if [[ -z "$rule_id" ]]; then
    echo "Running all active rules..."
    if api POST "/rules/run" -d '{}' >/dev/null 2>&1; then
      echo "✅ Rule execution triggered"
    else
      echo "❌ Failed to trigger rules" >&2
    fi
  else
    echo "Running rule ${rule_id}..."
    if api POST "/rules/${rule_id}/run" -d '{}' >/dev/null 2>&1; then
      echo "✅ Rule ${rule_id} triggered"
    else
      echo "❌ Failed to trigger rule ${rule_id}" >&2
    fi
  fi
}

cmd_exclude() {
  local media_id="${1:-}"
  local rule_id="${2:-}"
  if [[ -z "$media_id" || -z "$rule_id" ]]; then
    echo "Usage: maintainerr.sh exclude <media_id> <rule_id>" >&2; exit 1
  fi
  if api POST "/rules/${rule_id}/exclusion" -d "{\"plexId\": ${media_id}}" >/dev/null 2>&1; then
    echo "✅ Excluded media ${media_id} from rule ${rule_id}"
  else
    echo "❌ Failed to exclude" >&2
  fi
}

cmd_media() {
  local rule_id="${1:-}"
  if [[ -z "$rule_id" ]]; then
    echo "Usage: maintainerr.sh media <rule_id>" >&2; exit 1
  fi
  echo "📺 Media matched by rule ${rule_id}"
  echo ""
  local data
  data=$(api GET "/rules/${rule_id}/media")
  echo "$data" | jq -r '.[] | "  [\(.plexId)] \(.title) (\(.addDate // "unknown"))"'
}

cmd_logs() {
  echo "📋 Maintainerr Activity Log"
  echo ""
  local data
  data=$(api GET "/logs" 2>/dev/null || echo "[]")
  echo "$data" | jq -r '.[:20] | .[] | "  [\(.createdAt | split("T")[0])] \(.message)"' 2>/dev/null || echo "  No logs available via API. Check container logs."
}

usage() {
  cat <<EOF
Usage: maintainerr.sh <command> [args...]

Commands:
  status                Check Maintainerr status
  rules                 List cleanup rules
  collections           List managed collections
  run [rule_id]         Trigger rule execution (all or specific)
  media <rule_id>       Show media matched by a rule
  exclude <media_id> <rule_id>  Exclude media from a rule
  logs                  View activity log

Environment:
  CLAWARR_HOST          Host IP/hostname
  MAINTAINERR_PORT      Port (default: 6246)

Common Rules to Create (via web UI):
  - Delete movies unwatched for 180+ days
  - Delete shows with all episodes watched 90+ days ago
  - Delete movies rated below 5.0 and unwatched for 60+ days
  - Keep movies in specific collections regardless
EOF
}

init

case "${1:-}" in
  status) cmd_status ;;
  rules) cmd_rules ;;
  collections) cmd_collections ;;
  run) shift; cmd_run "${1:-}" ;;
  media) shift; cmd_media "${1:-}" ;;
  exclude) shift; cmd_exclude "${1:-}" "${2:-}" ;;
  logs) cmd_logs ;;
  *) usage ;;
esac
```

### scripts/manage.sh

```shell
#!/usr/bin/env bash
# manage.sh - Deep content management for Sonarr/Radarr
# Usage: manage.sh <command> [options]
#
# Commands:
#   add-movie <title> [quality] [root]     - Add movie to Radarr
#   add-series <title> [quality] [root]    - Add series to Sonarr
#   remove <app> <id>                      - Remove content
#   wanted [app]                           - Show all wanted/missing content
#   calendar [app] [days]                  - Upcoming releases (default: 7 days)
#   history [app] [count]                  - Recent download/import history
#   rename <app> <id>                      - Trigger rename scan
#   refresh <app> [id]                     - Refresh metadata (all or specific ID)

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
SONARR_KEY="${SONARR_KEY:-}"
RADARR_KEY="${RADARR_KEY:-}"

if [[ -z "$HOST" ]]; then
  echo "❌ Error: CLAWARR_HOST not set"
  exit 1
fi

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required"
  exit 1
fi

show_help() {
  head -n 15 "$0" | grep "^#" | sed 's/^# \?//'
  exit 0
}

# Helper: call API
api_call() {
  local app=$1
  local method=$2
  local endpoint=$3
  local data="${4:-}"
  
  local key=""
  local port=""
  local api_ver=""
  
  case "$app" in
    radarr)
      key="$RADARR_KEY"
      port=7878
      api_ver="v3"
      ;;
    sonarr)
      key="$SONARR_KEY"
      port=8989
      api_ver="v3"
      ;;
    *)
      echo "❌ Unknown app: $app"
      return 1
      ;;
  esac
  
  if [[ -z "$key" ]]; then
    echo "❌ API key not set for $app"
    return 1
  fi
  
  local url="http://${HOST}:${port}/api/${api_ver}${endpoint}"
  
  if [[ "$method" == "GET" ]]; then
    curl -sf -H "X-Api-Key: $key" "$url"
  elif [[ "$method" == "POST" ]]; then
    curl -sf -X POST -H "X-Api-Key: $key" -H "Content-Type: application/json" -d "$data" "$url"
  elif [[ "$method" == "DELETE" ]]; then
    curl -sf -X DELETE -H "X-Api-Key: $key" "$url"
  elif [[ "$method" == "PUT" ]]; then
    curl -sf -X PUT -H "X-Api-Key: $key" -H "Content-Type: application/json" -d "$data" "$url"
  fi
}

# Command: add-movie
cmd_add_movie() {
  local title="$1"
  local quality="${2:-}"
  local root="${3:-}"
  
  if [[ -z "$title" ]]; then
    echo "❌ Error: Title required"
    echo "Usage: $0 add-movie \"<title>\" [quality_profile_id] [root_folder_path]"
    exit 1
  fi
  
  echo "🔍 Searching for: $title"
  
  # Search for the movie
  local search_results
  search_results=$(api_call radarr GET "/movie/lookup?term=$(echo "$title" | sed 's/ /%20/g')")
  
  if [[ $(echo "$search_results" | jq 'length') -eq 0 ]]; then
    echo "❌ No results found for: $title"
    exit 1
  fi
  
  # Show results
  echo ""
  echo "Search Results:"
  echo "$search_results" | jq -r '.[] | "  [\(.tmdbId)] \(.title) (\(.year)) - \(.overview[0:80])..."' | head -5
  echo ""
  
  # Get first result
  local movie
  movie=$(echo "$search_results" | jq '.[0]')
  local tmdb_id
  tmdb_id=$(echo "$movie" | jq -r '.tmdbId')
  local movie_title
  movie_title=$(echo "$movie" | jq -r '.title')
  local year
  year=$(echo "$movie" | jq -r '.year')
  
  # Get quality profiles if not specified
  if [[ -z "$quality" ]]; then
    local profiles
    profiles=$(api_call radarr GET "/qualityprofile")
    echo "Available Quality Profiles:"
    echo "$profiles" | jq -r '.[] | "  [\(.id)] \(.name)"'
    echo ""
    read -p "Enter quality profile ID (or press Enter for default=1): " quality
    quality="${quality:-1}"
  fi
  
  # Get root folders if not specified
  if [[ -z "$root" ]]; then
    local folders
    folders=$(api_call radarr GET "/rootfolder")
    echo "Available Root Folders:"
    echo "$folders" | jq -r '.[] | "  \(.path)"'
    echo ""
    read -p "Enter root folder path (or press Enter for first): " root
    if [[ -z "$root" ]]; then
      root=$(echo "$folders" | jq -r '.[0].path')
    fi
  fi
  
  # Prepare add request
  local add_data
  add_data=$(echo "$movie" | jq \
    --arg qp "$quality" \
    --arg rf "$root" \
    '{
      title: .title,
      tmdbId: .tmdbId,
      year: .year,
      qualityProfileId: ($qp | tonumber),
      rootFolderPath: $rf,
      monitored: true,
      minimumAvailability: "released",
      addOptions: {
        searchForMovie: true
      }
    }')
  
  echo "➕ Adding: $movie_title ($year)"
  
  local result
  if result=$(api_call radarr POST "/movie" "$add_data"); then
    echo "✅ Successfully added: $movie_title"
    echo "   Search started automatically"
  else
    echo "❌ Failed to add movie"
    echo "$result"
  fi
}

# Command: add-series
cmd_add_series() {
  local title="$1"
  local quality="${2:-}"
  local root="${3:-}"
  
  if [[ -z "$title" ]]; then
    echo "❌ Error: Title required"
    echo "Usage: $0 add-series \"<title>\" [quality_profile_id] [root_folder_path]"
    exit 1
  fi
  
  echo "🔍 Searching for: $title"
  
  # Search for the series
  local search_results
  search_results=$(api_call sonarr GET "/series/lookup?term=$(echo "$title" | sed 's/ /%20/g')")
  
  if [[ $(echo "$search_results" | jq 'length') -eq 0 ]]; then
    echo "❌ No results found for: $title"
    exit 1
  fi
  
  # Show results
  echo ""
  echo "Search Results:"
  echo "$search_results" | jq -r '.[] | "  [\(.tvdbId)] \(.title) (\(.year // "N/A")) - \(.overview[0:80] // "No description")..."' | head -5
  echo ""
  
  # Get first result
  local series
  series=$(echo "$search_results" | jq '.[0]')
  local tvdb_id
  tvdb_id=$(echo "$series" | jq -r '.tvdbId')
  local series_title
  series_title=$(echo "$series" | jq -r '.title')
  
  # Get quality profiles if not specified
  if [[ -z "$quality" ]]; then
    local profiles
    profiles=$(api_call sonarr GET "/qualityprofile")
    echo "Available Quality Profiles:"
    echo "$profiles" | jq -r '.[] | "  [\(.id)] \(.name)"'
    echo ""
    read -p "Enter quality profile ID (or press Enter for default=1): " quality
    quality="${quality:-1}"
  fi
  
  # Get root folders if not specified
  if [[ -z "$root" ]]; then
    local folders
    folders=$(api_call sonarr GET "/rootfolder")
    echo "Available Root Folders:"
    echo "$folders" | jq -r '.[] | "  \(.path)"'
    echo ""
    read -p "Enter root folder path (or press Enter for first): " root
    if [[ -z "$root" ]]; then
      root=$(echo "$folders" | jq -r '.[0].path')
    fi
  fi
  
  # Prepare add request
  local add_data
  add_data=$(echo "$series" | jq \
    --arg qp "$quality" \
    --arg rf "$root" \
    '{
      title: .title,
      tvdbId: .tvdbId,
      qualityProfileId: ($qp | tonumber),
      rootFolderPath: $rf,
      seasonFolder: true,
      monitored: true,
      addOptions: {
        searchForMissingEpisodes: true
      }
    }')
  
  echo "➕ Adding: $series_title"
  
  local result
  if result=$(api_call sonarr POST "/series" "$add_data"); then
    echo "✅ Successfully added: $series_title"
    echo "   Search started automatically"
  else
    echo "❌ Failed to add series"
    echo "$result"
  fi
}

# Command: remove
cmd_remove() {
  local app="$1"
  local id="$2"
  
  if [[ -z "$app" || -z "$id" ]]; then
    echo "❌ Error: App and ID required"
    echo "Usage: $0 remove <radarr|sonarr> <id>"
    exit 1
  fi
  
  # Get item details first
  local endpoint=""
  if [[ "$app" == "radarr" ]]; then
    endpoint="/movie/$id"
  else
    endpoint="/series/$id"
  fi
  
  local item
  item=$(api_call "$app" GET "$endpoint")
  local title
  title=$(echo "$item" | jq -r '.title')
  
  read -p "⚠️  Remove $title from $app? (yes/no): " confirm
  if [[ "$confirm" != "yes" ]]; then
    echo "Cancelled"
    exit 0
  fi
  
  if api_call "$app" DELETE "${endpoint}?deleteFiles=false"; then
    echo "✅ Removed: $title"
  else
    echo "❌ Failed to remove"
  fi
}

# Command: wanted
cmd_wanted() {
  local app="${1:-all}"
  
  if [[ "$app" == "all" || "$app" == "radarr" ]] && [[ -n "$RADARR_KEY" ]]; then
    echo "📋 Wanted Movies (Radarr)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    local movies
    movies=$(api_call radarr GET "/wanted/missing?pageSize=50&sortKey=title")
    
    echo "$movies" | jq -r '.records[] | "  \(.title) (\(.year))"'
    
    local total
    total=$(echo "$movies" | jq -r '.totalRecords')
    echo ""
    echo "  Total Missing: $total"
    echo ""
  fi
  
  if [[ "$app" == "all" || "$app" == "sonarr" ]] && [[ -n "$SONARR_KEY" ]]; then
    echo "📋 Wanted Episodes (Sonarr)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    local episodes
    episodes=$(api_call sonarr GET "/wanted/missing?pageSize=50&sortKey=airDateUtc")
    
    echo "$episodes" | jq -r '.records[] | "  \(.series.title) - S\(.seasonNumber | tostring | if length == 1 then "0" + . else . end)E\(.episodeNumber | tostring | if length == 1 then "0" + . else . end) - \(.title)"'
    
    local total
    total=$(echo "$episodes" | jq -r '.totalRecords')
    echo ""
    echo "  Total Missing Episodes: $total"
    echo ""
  fi
}

# Command: calendar
cmd_calendar() {
  local app="${1:-all}"
  local days="${2:-7}"
  
  local start_date
  start_date=$(date -u +"%Y-%m-%d")
  local end_date
  end_date=$(date -u -v+${days}d +"%Y-%m-%d" 2>/dev/null || date -u -d "${days} days" +"%Y-%m-%d")
  
  if [[ "$app" == "all" || "$app" == "radarr" ]] && [[ -n "$RADARR_KEY" ]]; then
    echo "📅 Upcoming Movies (Next $days days)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    local calendar
    calendar=$(api_call radarr GET "/calendar?start=${start_date}&end=${end_date}")
    
    if [[ $(echo "$calendar" | jq 'length') -eq 0 ]]; then
      echo "  No upcoming movies"
    else
      echo "$calendar" | jq -r '.[] | "\(.digitalRelease // .physicalRelease // "TBA")  \(.title) (\(.year))"' | sort
    fi
    echo ""
  fi
  
  if [[ "$app" == "all" || "$app" == "sonarr" ]] && [[ -n "$SONARR_KEY" ]]; then
    echo "📅 Upcoming Episodes (Next $days days)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    local calendar
    calendar=$(api_call sonarr GET "/calendar?start=${start_date}&end=${end_date}")
    
    if [[ $(echo "$calendar" | jq 'length') -eq 0 ]]; then
      echo "  No upcoming episodes"
    else
      echo "$calendar" | jq -r '.[] | "\(.airDateUtc | split("T")[0])  \(.series.title) - S\(.seasonNumber | tostring | if length == 1 then "0" + . else . end)E\(.episodeNumber | tostring | if length == 1 then "0" + . else . end) - \(.title)"' | sort
    fi
    echo ""
  fi
}

# Command: history
cmd_history() {
  local app="${1:-radarr}"
  local count="${2:-20}"
  
  echo "📜 Recent History - $(echo "$app" | tr '[:lower:]' '[:upper:]')"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local history
  history=$(api_call "$app" GET "/history?pageSize=${count}&sortKey=date&sortDirection=descending")
  
  if [[ "$app" == "radarr" ]]; then
    echo "$history" | jq -r '.records[] | "\(.date | split("T")[0])  [\(.eventType)] \(.movie.title) - \(.quality.quality.name)"'
  else
    echo "$history" | jq -r '.records[] | "\(.date | split("T")[0])  [\(.eventType)] \(.series.title) - \(.episode.title) - \(.quality.quality.name)"'
  fi
  
  echo ""
}

# Command: rename
cmd_rename() {
  local app="$1"
  local id="$2"
  
  if [[ -z "$app" || -z "$id" ]]; then
    echo "❌ Error: App and ID required"
    echo "Usage: $0 rename <radarr|sonarr> <id>"
    exit 1
  fi
  
  echo "🔄 Triggering rename for ID: $id in $app"
  
  local cmd_data
  if [[ "$app" == "radarr" ]]; then
    cmd_data='{"name": "RenameMovie", "movieIds": ['$id']}'
  else
    cmd_data='{"name": "RenameSeries", "seriesIds": ['$id']}'
  fi
  
  if api_call "$app" POST "/command" "$cmd_data" >/dev/null; then
    echo "✅ Rename command sent"
  else
    echo "❌ Failed to send rename command"
  fi
}

# Command: refresh
cmd_refresh() {
  local app="$1"
  local id="${2:-}"
  
  if [[ -z "$app" ]]; then
    echo "❌ Error: App required"
    echo "Usage: $0 refresh <radarr|sonarr> [id]"
    exit 1
  fi
  
  local cmd_data
  if [[ -n "$id" ]]; then
    echo "🔄 Refreshing metadata for ID: $id in $app"
    if [[ "$app" == "radarr" ]]; then
      cmd_data='{"name": "RefreshMovie", "movieId": '$id'}'
    else
      cmd_data='{"name": "RefreshSeries", "seriesId": '$id'}'
    fi
  else
    echo "🔄 Refreshing all metadata in $app"
    if [[ "$app" == "radarr" ]]; then
      cmd_data='{"name": "RefreshMovie"}'
    else
      cmd_data='{"name": "RefreshSeries"}'
    fi
  fi
  
  if api_call "$app" POST "/command" "$cmd_data" >/dev/null; then
    echo "✅ Refresh command sent"
  else
    echo "❌ Failed to send refresh command"
  fi
}

# Main command router
COMMAND="${1:-help}"

case "$COMMAND" in
  add-movie)   cmd_add_movie "${2:-}" "${3:-}" "${4:-}" ;;
  add-series)  cmd_add_series "${2:-}" "${3:-}" "${4:-}" ;;
  remove)      cmd_remove "${2:-}" "${3:-}" ;;
  wanted)      cmd_wanted "${2:-all}" ;;
  calendar)    cmd_calendar "${2:-all}" "${3:-7}" ;;
  history)     cmd_history "${2:-radarr}" "${3:-20}" ;;
  rename)      cmd_rename "${2:-}" "${3:-}" ;;
  refresh)     cmd_refresh "${2:-}" "${3:-}" ;;
  help|--help|-h) show_help ;;
  *)
    echo "❌ Unknown command: $COMMAND"
    echo "Run '$0 help' for usage"
    exit 1
    ;;
esac
```

### scripts/notifiarr.sh

```shell
#!/usr/bin/env bash
# notifiarr.sh - Notifiarr notification management
# Usage: notifiarr.sh <command> [args...]
# Requires: CLAWARR_HOST (port 5454), NOTIFIARR_KEY

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
API_KEY="${NOTIFIARR_KEY:-}"
BASE_URL=""
PORT="${NOTIFIARR_PORT:-5454}"

init() {
  if [[ -z "$HOST" ]]; then
    echo "Error: CLAWARR_HOST not set" >&2; exit 1
  fi
  BASE_URL="http://${HOST}:${PORT}"
}

api() {
  local method="${1:-GET}"
  local endpoint="$2"
  shift 2
  if [[ -n "$API_KEY" ]]; then
    curl -sf -X "$method" \
      -H "x-api-key: ${API_KEY}" \
      -H "Content-Type: application/json" \
      "${BASE_URL}/api${endpoint}" "$@" 2>/dev/null
  else
    curl -sf -X "$method" \
      -H "Content-Type: application/json" \
      "${BASE_URL}/api${endpoint}" "$@" 2>/dev/null
  fi
}

cmd_status() {
  echo "🔔 Notifiarr Status"
  echo ""
  if curl -sf -o /dev/null "${BASE_URL}" 2>/dev/null; then
    echo "  ✅ Running on ${BASE_URL}"
  else
    echo "  ❌ Not reachable on ${BASE_URL}"
    return
  fi

  # Check version/status
  local info
  info=$(api GET "/version" 2>/dev/null || echo "{}")
  local version
  version=$(echo "$info" | jq -r '.version // "unknown"' 2>/dev/null)
  echo "  Version: ${version}"

  # Check configured services
  local config
  config=$(api GET "/config" 2>/dev/null || echo "{}")
  echo ""
  echo "  Configured integrations:"

  # Check each *arr service
  for svc in sonarr radarr lidarr readarr prowlarr; do
    local svc_url
    svc_url=$(echo "$config" | jq -r ".${svc}[0].url // empty" 2>/dev/null)
    if [[ -n "$svc_url" ]]; then
      echo "    ✅ ${svc} (${svc_url})"
    fi
  done

  # Check Plex
  local plex_url
  plex_url=$(echo "$config" | jq -r '.plex.url // empty' 2>/dev/null)
  if [[ -n "$plex_url" ]]; then
    echo "    ✅ Plex (${plex_url})"
  fi
}

cmd_triggers() {
  echo "⚡ Notification Triggers"
  echo ""
  local data
  data=$(api GET "/triggers" 2>/dev/null)
  if [[ -z "$data" || "$data" == "null" ]]; then
    echo "  Configure triggers in the Notifiarr web UI at ${BASE_URL}"
    return
  fi
  echo "$data" | jq -r 'to_entries[] | "  \(.key): \(.value)"' 2>/dev/null || echo "  Check web UI for trigger config"
}

cmd_test() {
  local channel="${1:-}"
  echo "🧪 Testing Notification Delivery..."
  echo ""
  if [[ -n "$channel" ]]; then
    local result
    result=$(api POST "/notification/test" -d "{\"channel\": \"${channel}\"}" 2>/dev/null)
    if [[ $? -eq 0 ]]; then
      echo "  ✅ Test notification sent to ${channel}"
    else
      echo "  ❌ Failed to send test notification" >&2
    fi
  else
    echo "  Sending test to all configured channels..."
    api POST "/notification/test" -d '{}' 2>/dev/null && echo "  ✅ Test sent" || echo "  ❌ Failed" >&2
  fi
}

cmd_services() {
  echo "🔗 Connected Services"
  echo ""
  local data
  data=$(api GET "/services" 2>/dev/null || echo "{}")
  if [[ "$data" == "{}" || -z "$data" ]]; then
    echo "  No services data. Configure in web UI."
    return
  fi
  echo "$data" | jq -r 'to_entries[] | "  \(.key): \(if .value.enabled then "✅" else "❌" end) \(.value.name // .key)"' 2>/dev/null
}

cmd_logs() {
  echo "📋 Notifiarr Recent Notifications"
  echo ""
  local data
  data=$(api GET "/logs?count=20" 2>/dev/null || echo "[]")
  if [[ "$data" == "[]" || -z "$data" ]]; then
    echo "  No recent notifications"
    return
  fi
  echo "$data" | jq -r '.[:20] | .[] | "  [\(.timestamp // .time)] \(.event // .message)"' 2>/dev/null || echo "  Check container logs for notification history"
}

cmd_config() {
  echo "⚙️ Notifiarr Configuration Summary"
  echo ""
  echo "  Web UI: ${BASE_URL}"
  echo ""
  echo "  To configure Notifiarr:"
  echo "  1. Open ${BASE_URL} in your browser"
  echo "  2. Add Discord webhook URL in Settings"
  echo "  3. Add *arr service URLs and API keys"
  echo "  4. Enable notification triggers"
  echo ""
  echo "  Environment variables for this script:"
  echo "    CLAWARR_HOST=${HOST}"
  echo "    NOTIFIARR_KEY=${API_KEY:-<not set>}"
  echo "    NOTIFIARR_PORT=${PORT}"
}

usage() {
  cat <<EOF
Usage: notifiarr.sh <command> [args...]

Commands:
  status                Check Notifiarr status & integrations
  triggers              List notification triggers
  services              Show connected services
  test [channel]        Send test notification
  config                Configuration summary
  logs                  Recent notification log

Environment:
  CLAWARR_HOST          Host IP/hostname
  NOTIFIARR_KEY         Notifiarr API key
  NOTIFIARR_PORT        Port (default: 5454)

Setup:
  Notifiarr needs a Discord webhook to send notifications.
  Configure in the web UI: http://<host>:5454
EOF
}

init

case "${1:-}" in
  status) cmd_status ;;
  triggers) cmd_triggers ;;
  services) cmd_services ;;
  test) shift; cmd_test "${1:-}" ;;
  config) cmd_config ;;
  logs) cmd_logs ;;
  *) usage ;;
esac
```

### scripts/prowlarr.sh

```shell
#!/usr/bin/env bash
# prowlarr.sh - Prowlarr indexer management
# Usage: prowlarr.sh <command> [args...]
# Requires: CLAWARR_HOST, PROWLARR_KEY

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
API_KEY="${PROWLARR_KEY:-}"
BASE_URL=""

init() {
  if [[ -z "$HOST" ]]; then
    echo "Error: CLAWARR_HOST not set" >&2; exit 1
  fi
  if [[ -z "$API_KEY" ]]; then
    echo "Error: PROWLARR_KEY not set" >&2; exit 1
  fi
  BASE_URL="http://${HOST}:9696"
}

api() {
  local method="${1:-GET}"
  local endpoint="$2"
  shift 2
  curl -sf -X "$method" \
    -H "X-Api-Key: ${API_KEY}" \
    -H "Content-Type: application/json" \
    "${BASE_URL}/api/v1${endpoint}" "$@" 2>/dev/null
}

cmd_indexers() {
  echo "📡 Prowlarr Indexers"
  echo ""
  local data
  data=$(api GET "/indexer")
  local count
  count=$(echo "$data" | jq 'length')
  echo "Total: ${count} indexers"
  echo ""
  echo "$data" | jq -r '.[] | "  [\(.id)] \(.name) (\(.protocol)) - \(if .enable then "✅ Enabled" else "❌ Disabled" end)"'
}

cmd_test() {
  local id="${1:-}"
  if [[ -z "$id" ]]; then
    echo "Testing all indexers..."
    local data
    data=$(api GET "/indexer")
    echo "$data" | jq -r '.[] | select(.enable == true) | "\(.id) \(.name)"' | while read -r iid iname; do
      if api POST "/indexer/test" -d "{\"id\":${iid}}" >/dev/null 2>&1; then
        echo "  ✅ ${iname}"
      else
        echo "  ❌ ${iname} - Test failed"
      fi
    done
  else
    echo "Testing indexer ${id}..."
    if api POST "/indexer/test" -d "{\"id\":${id}}" >/dev/null 2>&1; then
      echo "  ✅ Test passed"
    else
      echo "  ❌ Test failed"
    fi
  fi
}

cmd_stats() {
  echo "📊 Prowlarr Stats"
  echo ""
  local indexers
  indexers=$(api GET "/indexer")
  local total enabled
  total=$(echo "$indexers" | jq 'length')
  enabled=$(echo "$indexers" | jq '[.[] | select(.enable == true)] | length')
  echo "  Indexers: ${enabled} enabled / ${total} total"

  # Protocol breakdown
  local usenet torrent
  usenet=$(echo "$indexers" | jq '[.[] | select(.protocol == "usenet")] | length')
  torrent=$(echo "$indexers" | jq '[.[] | select(.protocol == "torrent")] | length')
  echo "  Usenet: ${usenet}"
  echo "  Torrent: ${torrent}"

  # App sync targets
  local apps
  apps=$(api GET "/applications" 2>/dev/null || echo "[]")
  local app_count
  app_count=$(echo "$apps" | jq 'length' 2>/dev/null || echo "0")
  echo "  Synced Apps: ${app_count}"
  if [[ "$app_count" != "0" ]]; then
    echo "$apps" | jq -r '.[] | "    - \(.name) (\(.implementation))"' 2>/dev/null
  fi
}

cmd_search() {
  local query="${1:-}"
  local type="${2:-}"
  if [[ -z "$query" ]]; then
    echo "Usage: prowlarr.sh search <query> [movie|tv|audio|book]" >&2; exit 1
  fi
  echo "🔍 Searching: ${query}"
  local params="query=$(echo "$query" | sed 's/ /%20/g')"
  if [[ -n "$type" ]]; then
    local cat_ids=""
    case "$type" in
      movie|movies) cat_ids="&categories=2000" ;;
      tv|shows) cat_ids="&categories=5000" ;;
      audio|music) cat_ids="&categories=3000" ;;
      book|books) cat_ids="&categories=7000" ;;
    esac
    params="${params}${cat_ids}"
  fi
  local results
  results=$(api GET "/search?${params}")
  local count
  count=$(echo "$results" | jq 'length')
  echo "Found: ${count} results"
  echo ""
  echo "$results" | jq -r '.[:20] | .[] | "  [\(.indexer)] \(.title) (\(.size / 1048576 | floor)MB) - \(.protocol)"'
}

cmd_apps() {
  echo "🔗 Prowlarr App Sync Targets"
  echo ""
  local data
  data=$(api GET "/applications")
  local count
  count=$(echo "$data" | jq 'length')
  if [[ "$count" == "0" ]]; then
    echo "  No apps configured. Add Sonarr/Radarr in Prowlarr settings."
  else
    echo "$data" | jq -r '.[] | "  [\(.id)] \(.name) (\(.implementation)) - Sync: \(.syncLevel)"'
  fi
}

cmd_add_app() {
  local app_type="${1:-}"
  local app_url="${2:-}"
  local app_key="${3:-}"
  if [[ -z "$app_type" || -z "$app_url" || -z "$app_key" ]]; then
    echo "Usage: prowlarr.sh add-app <sonarr|radarr|lidarr|readarr> <url> <api_key>" >&2; exit 1
  fi
  local impl=""
  case "$app_type" in
    sonarr) impl="Sonarr" ;;
    radarr) impl="Radarr" ;;
    lidarr) impl="Lidarr" ;;
    readarr) impl="Readarr" ;;
    *) echo "Unknown app type: ${app_type}" >&2; exit 1 ;;
  esac
  local prowlarr_url="http://${HOST}:9696"
  local payload
  payload=$(cat <<EOF
{
  "name": "${impl}",
  "implementation": "${impl}",
  "implementationName": "${impl}",
  "configContract": "${impl}Settings",
  "syncLevel": "fullSync",
  "fields": [
    {"name": "prowlarrUrl", "value": "${prowlarr_url}"},
    {"name": "baseUrl", "value": "${app_url}"},
    {"name": "apiKey", "value": "${app_key}"},
    {"name": "syncCategories", "value": []}
  ]
}
EOF
)
  local result
  if result=$(api POST "/applications" -d "$payload"); then
    local id
    id=$(echo "$result" | jq '.id')
    echo "✅ Added ${impl} (id: ${id})"
  else
    echo "❌ Failed to add ${impl}" >&2
  fi
}

cmd_sync() {
  echo "🔄 Triggering indexer sync to all apps..."
  if api POST "/applications/action/sync" -d '{}' >/dev/null 2>&1; then
    echo "✅ Sync triggered"
  else
    echo "❌ Sync failed" >&2
  fi
}

cmd_status() {
  echo "🏥 Prowlarr Health"
  echo ""
  local health
  health=$(api GET "/health")
  local issues
  issues=$(echo "$health" | jq 'length')
  if [[ "$issues" == "0" ]]; then
    echo "  ✅ No issues"
  else
    echo "$health" | jq -r '.[] | "  ⚠️  [\(.type)] \(.message)"'
  fi
  echo ""
  local status
  status=$(api GET "/system/status")
  echo "  Version: $(echo "$status" | jq -r '.version')"
  echo "  Branch: $(echo "$status" | jq -r '.branch')"
}

cmd_logs() {
  local count="${1:-20}"
  echo "📋 Prowlarr Logs (last ${count})"
  echo ""
  api GET "/log?pageSize=${count}&sortDirection=descending&sortKey=time" | \
    jq -r '.records[] | "  [\(.time | split("T")[0])] [\(.level)] \(.message)"'
}

usage() {
  cat <<EOF
Usage: prowlarr.sh <command> [args...]

Commands:
  indexers              List all indexers
  test [id]             Test indexer(s)
  stats                 Indexer statistics
  search <query> [type] Search across indexers (type: movie|tv|audio|book)
  apps                  List sync targets (Sonarr/Radarr/etc)
  add-app <type> <url> <key>  Add app sync target
  sync                  Trigger sync to all apps
  status                Health check
  logs [count]          Recent logs

Environment:
  CLAWARR_HOST          Host IP/hostname
  PROWLARR_KEY          Prowlarr API key
EOF
}

init

case "${1:-}" in
  indexers) cmd_indexers ;;
  test) shift; cmd_test "${1:-}" ;;
  stats) cmd_stats ;;
  search) shift; cmd_search "${1:-}" "${2:-}" ;;
  apps) cmd_apps ;;
  add-app) shift; cmd_add_app "${1:-}" "${2:-}" "${3:-}" ;;
  sync) cmd_sync ;;
  status) cmd_status ;;
  logs) shift; cmd_logs "${1:-20}" ;;
  *) usage ;;
esac
```

### scripts/queue.sh

```shell
#!/usr/bin/env bash
# queue.sh - Show download queues across Sonarr/Radarr
# Usage: queue.sh

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
SONARR_KEY="${SONARR_KEY:-}"
RADARR_KEY="${RADARR_KEY:-}"

if [[ -z "$HOST" ]]; then
  echo "Error: CLAWARR_HOST not set"
  echo ""
  echo "Usage:"
  echo "  export CLAWARR_HOST=192.168.1.100"
  echo "  export SONARR_KEY=abc123..."
  echo "  export RADARR_KEY=def456..."
  echo "  $0"
  exit 1
fi

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required but not installed"
  exit 1
fi

echo "📥 Download Queues"
echo ""

if [[ -n "$RADARR_KEY" ]]; then
  echo "=== Radarr Queue ==="
  
  queue=$(curl -sf -H "X-Api-Key: ${RADARR_KEY}" "http://${HOST}:7878/api/v3/queue" 2>/dev/null || echo '{"records":[]}')
  
  count=$(echo "$queue" | jq '.records | length')
  
  if [[ "$count" -eq 0 ]]; then
    echo "  (empty)"
  else
    echo "$queue" | jq -r '.records[] | "  • \(.title)\n    Status: \(.status) | Progress: \(.sizeleft / 1024 / 1024 | floor)MB left of \(.size / 1024 / 1024 | floor)MB\n    ETA: \(.timeleft // "Unknown")"'
  fi
  echo ""
fi

if [[ -n "$SONARR_KEY" ]]; then
  echo "=== Sonarr Queue ==="
  
  queue=$(curl -sf -H "X-Api-Key: ${SONARR_KEY}" "http://${HOST}:8989/api/v3/queue" 2>/dev/null || echo '{"records":[]}')
  
  count=$(echo "$queue" | jq '.records | length')
  
  if [[ "$count" -eq 0 ]]; then
    echo "  (empty)"
  else
    echo "$queue" | jq -r '.records[] | "  • \(.title)\n    Status: \(.status) | Progress: \(.sizeleft / 1024 / 1024 | floor)MB left of \(.size / 1024 / 1024 | floor)MB\n    ETA: \(.timeleft // "Unknown")"'
  fi
  echo ""
fi

if [[ -z "$RADARR_KEY" && -z "$SONARR_KEY" ]]; then
  echo "No API keys configured. Set RADARR_KEY and/or SONARR_KEY."
fi
```

### scripts/recyclarr.sh

```shell
#!/usr/bin/env bash
# recyclarr.sh - Recyclarr quality profile management (TRaSH Guides sync)
# Usage: recyclarr.sh <command> [args...]
# Requires: SSH access to Docker host or local recyclarr install

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
DOCKER_HOST_SSH="${RECYCLARR_SSH:-}"
DOCKER_CMD="${RECYCLARR_DOCKER_CMD:-docker}"
CONTAINER="${RECYCLARR_CONTAINER:-recyclarr}"

run_recyclarr() {
  if [[ -n "$DOCKER_HOST_SSH" ]]; then
    ssh "$DOCKER_HOST_SSH" "${DOCKER_CMD} exec ${CONTAINER} recyclarr $*" 2>&1
  elif command -v recyclarr &>/dev/null; then
    recyclarr "$@" 2>&1
  else
    ${DOCKER_CMD} exec "${CONTAINER}" recyclarr "$@" 2>&1
  fi
}

docker_exec() {
  if [[ -n "$DOCKER_HOST_SSH" ]]; then
    ssh "$DOCKER_HOST_SSH" "${DOCKER_CMD} $*" 2>&1
  else
    ${DOCKER_CMD} "$@" 2>&1
  fi
}

cmd_status() {
  echo "🔄 Recyclarr Status"
  echo ""

  # Check if container exists and is running
  local state
  state=$(docker_exec inspect --format '{{.State.Status}}' "$CONTAINER" 2>/dev/null || echo "not_found")

  if [[ "$state" == "not_found" ]]; then
    echo "  ❌ Container '${CONTAINER}' not found"
    echo "  Install: docker pull ghcr.io/recyclarr/recyclarr:latest"
    return
  fi

  echo "  Container: ${CONTAINER} (${state})"

  # Check config
  local config_check
  if config_check=$(run_recyclarr config list 2>&1); then
    echo "  Config: ✅ Valid"
    echo "$config_check" | while read -r line; do
      echo "    ${line}"
    done
  else
    echo "  Config: ⚠️  Not configured or invalid"
  fi
}

cmd_sync() {
  local target="${1:-}"
  echo "🔄 Running Recyclarr Sync..."
  echo ""
  if [[ -n "$target" ]]; then
    echo "Target: ${target}"
    run_recyclarr sync "${target}"
  else
    echo "Syncing all configured instances..."
    run_recyclarr sync
  fi
}

cmd_list_profiles() {
  echo "📋 TRaSH Guide Quality Profiles"
  echo ""
  echo "Radarr profiles:"
  run_recyclarr list custom-formats radarr 2>/dev/null | head -30
  echo ""
  echo "Sonarr profiles:"
  run_recyclarr list custom-formats sonarr 2>/dev/null | head -30
}

cmd_list_qualities() {
  local app="${1:-radarr}"
  echo "📋 Quality Definitions for ${app}"
  echo ""
  run_recyclarr list qualities "${app}" 2>/dev/null
}

cmd_config() {
  echo "📝 Recyclarr Configuration"
  echo ""
  if [[ -n "$DOCKER_HOST_SSH" ]]; then
    ssh "$DOCKER_HOST_SSH" "cat ${DOCKER_CONFIG_BASE:-/volume1/docker}/recyclarr/recyclarr.yml 2>/dev/null || echo 'No config found'"
  else
    docker_exec exec "$CONTAINER" cat /config/recyclarr.yml 2>/dev/null || echo "No config found"
  fi
}

cmd_logs() {
  local count="${1:-50}"
  echo "📋 Recyclarr Logs (last ${count} lines)"
  echo ""
  docker_exec logs --tail "$count" "$CONTAINER" 2>&1
}

cmd_create_config() {
  echo "🔧 Creating Recyclarr Config Template"
  echo ""
  run_recyclarr config create 2>&1
  echo ""
  echo "✅ Config template created. Edit it with your Sonarr/Radarr details."
}

cmd_diff() {
  local target="${1:-}"
  echo "🔍 Preview changes (dry run)..."
  echo ""
  if [[ -n "$target" ]]; then
    run_recyclarr sync --preview "${target}" 2>&1
  else
    run_recyclarr sync --preview 2>&1
  fi
}

usage() {
  cat <<EOF
Usage: recyclarr.sh <command> [args...]

Commands:
  status                Check Recyclarr status & config
  sync [instance]       Sync TRaSH Guides profiles (all or specific)
  diff [instance]       Preview changes without applying
  profiles              List available TRaSH quality profiles
  qualities [app]       List quality definitions (radarr|sonarr)
  config                Show current configuration
  create-config         Generate config template
  logs [count]          View recent logs

Environment:
  RECYCLARR_SSH         SSH host for remote Docker (e.g., mynas)
  RECYCLARR_DOCKER_CMD  Docker command (default: docker)
  RECYCLARR_CONTAINER   Container name (default: recyclarr)

Examples:
  recyclarr.sh sync                    # Sync all
  recyclarr.sh diff                    # Preview changes
  recyclarr.sh profiles                # Browse available profiles
EOF
}

case "${1:-}" in
  status) cmd_status ;;
  sync) shift; cmd_sync "${1:-}" ;;
  diff) shift; cmd_diff "${1:-}" ;;
  profiles) cmd_list_profiles ;;
  qualities) shift; cmd_list_qualities "${1:-radarr}" ;;
  config) cmd_config ;;
  create-config) cmd_create_config ;;
  logs) shift; cmd_logs "${1:-50}" ;;
  *) usage ;;
esac
```

### scripts/requests.sh

```shell
#!/usr/bin/env bash
# requests.sh - Overseerr request management
# Usage: requests.sh <command> [options]
#
# Commands:
#   list [status]     - List requests (pending|approved|available|all, default: all)
#   approve <id>      - Approve a request
#   deny <id> [reason] - Deny a request with optional reason
#   info <id>         - Show request details
#   stats             - Request statistics

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
OVERSEERR_KEY="${OVERSEERR_KEY:-}"

if [[ -z "$HOST" ]]; then
  echo "❌ Error: CLAWARR_HOST not set"
  exit 1
fi

if [[ -z "$OVERSEERR_KEY" ]]; then
  echo "❌ Error: OVERSEERR_KEY not set"
  exit 1
fi

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required"
  exit 1
fi

show_help() {
  head -n 13 "$0" | grep "^#" | sed 's/^# \?//'
  exit 0
}

# Helper: call Overseerr API
overseerr_api() {
  local method=$1
  local endpoint=$2
  local data="${3:-}"
  
  local url="http://${HOST}:5055/api/v1${endpoint}"
  
  if [[ "$method" == "GET" ]]; then
    curl -sf -H "X-Api-Key: $OVERSEERR_KEY" "$url"
  elif [[ "$method" == "POST" ]]; then
    curl -sf -X POST -H "X-Api-Key: $OVERSEERR_KEY" -H "Content-Type: application/json" -d "$data" "$url"
  fi
}

# Command: list
cmd_list() {
  local status="${1:-all}"
  local filter=""
  
  case "$status" in
    pending)    filter="&filter=pending" ;;
    approved)   filter="&filter=approved" ;;
    available)  filter="&filter=available" ;;
    all)        filter="" ;;
    *)
      echo "❌ Invalid status. Use: pending, approved, available, or all"
      exit 1
      ;;
  esac
  
  echo "📋 Requests - $(echo "$status" | tr '[:lower:]' '[:upper:]')"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local requests
  requests=$(overseerr_api GET "/request?take=50&skip=0${filter}")
  
  if [[ $(echo "$requests" | jq '.results | length') -eq 0 ]]; then
    echo "  No requests found"
    echo ""
    return
  fi
  
  echo "$requests" | jq -r '.results[] | 
    "[ID:\(.id)] \(.media.tmdbId // .media.tvdbId) - \(.type | ascii_upcase) - \(.media.title // .media.name // "Unknown")
    Status: \(if .media.status == 5 then "✅ Available" elif .media.status == 4 then "⏬ Downloading" elif .media.status == 3 then "🔍 Processing" elif .media.status == 2 then "⏳ Pending" else "❓ Unknown" end)
    Requested by: \(.requestedBy.displayName // .requestedBy.email)
    "' | sed 's/^/  /'
  
  local total
  total=$(echo "$requests" | jq '.pageInfo.results')
  echo "  Total: $total"
  echo ""
}

# Command: approve
cmd_approve() {
  local id="$1"
  
  if [[ -z "$id" ]]; then
    echo "❌ Error: Request ID required"
    echo "Usage: $0 approve <id>"
    exit 1
  fi
  
  echo "✅ Approving request ID: $id"
  
  if overseerr_api POST "/request/$id/approve" '{}' >/dev/null 2>&1; then
    echo "✅ Request approved successfully"
  else
    echo "❌ Failed to approve request"
  fi
}

# Command: deny
cmd_deny() {
  local id="$1"
  local reason="${2:-No reason provided}"
  
  if [[ -z "$id" ]]; then
    echo "❌ Error: Request ID required"
    echo "Usage: $0 deny <id> [reason]"
    exit 1
  fi
  
  echo "❌ Denying request ID: $id"
  echo "   Reason: $reason"
  
  local data
  data=$(jq -n --arg reason "$reason" '{message: $reason}')
  
  if overseerr_api POST "/request/$id/decline" "$data" >/dev/null 2>&1; then
    echo "✅ Request denied successfully"
  else
    echo "❌ Failed to deny request"
  fi
}

# Command: info
cmd_info() {
  local id="$1"
  
  if [[ -z "$id" ]]; then
    echo "❌ Error: Request ID required"
    echo "Usage: $0 info <id>"
    exit 1
  fi
  
  echo "ℹ️  Request Details - ID: $id"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local request
  request=$(overseerr_api GET "/request/$id")
  
  echo "$request" | jq -r '
    "Title: \(.media.title // .media.name // "Unknown")",
    "Type: \(.type | ascii_upcase)",
    "Status: \(
      if .media.status == 5 then "Available"
      elif .media.status == 4 then "Downloading"
      elif .media.status == 3 then "Processing"
      elif .media.status == 2 then "Pending"
      else "Unknown"
      end
    )",
    "Requested by: \(.requestedBy.displayName // .requestedBy.email)",
    "Requested on: \(.createdAt | split("T")[0])",
    "TMDB/TVDB ID: \(.media.tmdbId // .media.tvdbId)",
    (if .seasons then "Seasons: \(.seasons | map(.seasonNumber) | join(", "))" else empty end),
    ""
  ' | sed 's/^/  /'
}

# Command: stats
cmd_stats() {
  echo "📊 Request Statistics"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  # Get all requests
  local all_requests
  all_requests=$(overseerr_api GET "/request?take=1000")
  
  local total
  total=$(echo "$all_requests" | jq '.results | length')
  
  local pending
  pending=$(echo "$all_requests" | jq '[.results[] | select(.media.status == 2)] | length')
  
  local processing
  processing=$(echo "$all_requests" | jq '[.results[] | select(.media.status == 3)] | length')
  
  local available
  available=$(echo "$all_requests" | jq '[.results[] | select(.media.status == 5)] | length')
  
  local movies
  movies=$(echo "$all_requests" | jq '[.results[] | select(.type == "movie")] | length')
  
  local tv
  tv=$(echo "$all_requests" | jq '[.results[] | select(.type == "tv")] | length')
  
  echo "  Total Requests: $total"
  echo "  Pending: $pending"
  echo "  Processing: $processing"
  echo "  Available: $available"
  echo ""
  echo "  Movies: $movies"
  echo "  TV Shows: $tv"
  echo ""
  
  # Top requesters
  echo "  Top Requesters:"
  echo "$all_requests" | jq -r '.results[] | .requestedBy.displayName // .requestedBy.email' | \
    sort | uniq -c | sort -rn | head -5 | while read -r count user; do
      printf "    %-30s %5d requests\n" "$user" "$count"
    done
  
  echo ""
}

# Main command router
COMMAND="${1:-help}"

case "$COMMAND" in
  list)    cmd_list "${2:-all}" ;;
  approve) cmd_approve "${2:-}" ;;
  deny)    cmd_deny "${2:-}" "${3:-}" ;;
  info)    cmd_info "${2:-}" ;;
  stats)   cmd_stats ;;
  help|--help|-h) show_help ;;
  *)
    echo "❌ Unknown command: $COMMAND"
    echo "Run '$0 help' for usage"
    exit 1
    ;;
esac
```

### scripts/search.sh

```shell
#!/usr/bin/env bash
# search.sh - Unified search across Radarr/Sonarr/Lidarr
# Usage: search.sh "<query>" <type>
#   type: movie, series, music

set -euo pipefail

QUERY="${1:-}"
TYPE="${2:-movie}"

HOST="${CLAWARR_HOST:-}"
RADARR_KEY="${RADARR_KEY:-}"
SONARR_KEY="${SONARR_KEY:-}"
LIDARR_KEY="${LIDARR_KEY:-}"

if [[ -z "$QUERY" ]]; then
  echo "Usage: $0 \"<query>\" <type>"
  echo ""
  echo "Types: movie, series, music"
  echo ""
  echo "Examples:"
  echo "  $0 \"dune\" movie"
  echo "  $0 \"foundation\" series"
  echo "  $0 \"pink floyd\" music"
  echo ""
  echo "Requires: CLAWARR_HOST, RADARR_KEY/SONARR_KEY/LIDARR_KEY environment variables"
  exit 1
fi

if [[ -z "$HOST" ]]; then
  echo "Error: CLAWARR_HOST not set"
  exit 1
fi

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required but not installed"
  exit 1
fi

# URL encode query
ENCODED_QUERY=$(echo "$QUERY" | jq -sRr @uri)

case "$TYPE" in
  movie)
    if [[ -z "$RADARR_KEY" ]]; then
      echo "Error: RADARR_KEY not set"
      exit 1
    fi
    
    echo "🎬 Searching Radarr for: $QUERY"
    echo ""
    
    results=$(curl -sf -H "X-Api-Key: ${RADARR_KEY}" \
      "http://${HOST}:7878/api/v3/movie/lookup?term=${ENCODED_QUERY}" 2>/dev/null || echo '[]')
    
    count=$(echo "$results" | jq 'length')
    
    if [[ "$count" -eq 0 ]]; then
      echo "No results found"
    else
      echo "Found $count result(s):"
      echo ""
      echo "$results" | jq -r '.[] | "• \(.title) (\(.year))\n  TMDB: \(.tmdbId) | Rating: \(.ratings.imdb.value // "N/A")\n  \(.overview[0:150])...\n"' | head -20
    fi
    ;;
    
  series)
    if [[ -z "$SONARR_KEY" ]]; then
      echo "Error: SONARR_KEY not set"
      exit 1
    fi
    
    echo "📺 Searching Sonarr for: $QUERY"
    echo ""
    
    results=$(curl -sf -H "X-Api-Key: ${SONARR_KEY}" \
      "http://${HOST}:8989/api/v3/series/lookup?term=${ENCODED_QUERY}" 2>/dev/null || echo '[]')
    
    count=$(echo "$results" | jq 'length')
    
    if [[ "$count" -eq 0 ]]; then
      echo "No results found"
    else
      echo "Found $count result(s):"
      echo ""
      echo "$results" | jq -r '.[] | "• \(.title) (\(.year // "N/A"))\n  TVDB: \(.tvdbId) | Seasons: \(.seasons | length)\n  \(.overview[0:150])...\n"' | head -20
    fi
    ;;
    
  music)
    if [[ -z "$LIDARR_KEY" ]]; then
      echo "Error: LIDARR_KEY not set"
      exit 1
    fi
    
    echo "🎵 Searching Lidarr for: $QUERY"
    echo ""
    
    results=$(curl -sf -H "X-Api-Key: ${LIDARR_KEY}" \
      "http://${HOST}:8686/api/v1/search?term=${ENCODED_QUERY}" 2>/dev/null || echo '[]')
    
    count=$(echo "$results" | jq 'length')
    
    if [[ "$count" -eq 0 ]]; then
      echo "No results found"
    else
      echo "Found $count result(s):"
      echo ""
      echo "$results" | jq -r '.[] | "• \(.artistName) - \(.albumTitle // "Artist")\n  Type: \(.albumType // "Artist") | Year: \(.releaseDate[0:4] // "N/A")\n"' | head -20
    fi
    ;;
    
  *)
    echo "Error: Unknown type '$TYPE'"
    echo "Valid types: movie, series, music"
    exit 1
    ;;
esac
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# setup.sh - Interactive setup and connection diagnostics for ClawARR Suite
# Usage: setup.sh [host]
#
# Walks through discovery, API key retrieval, and connection testing.
# Outputs a ready-to-use config block at the end.
# Compatible with bash 3.2+ (macOS default).

set -euo pipefail

if ! command -v jq &> /dev/null; then
  echo "❌ jq is required. Install with: brew install jq (macOS) or apt install jq (Linux)"
  exit 1
fi

HOST="${1:-}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "╔══════════════════════════════════════╗"
echo "║     ClawARR Suite — Setup Wizard     ║"
echo "╚══════════════════════════════════════╝"
echo ""

# Step 1: Host
if [[ -z "$HOST" ]]; then
  echo "Step 1: Where is your media stack running?"
  echo ""
  echo "  Common options:"
  echo "    localhost       — same machine"
  echo "    192.168.x.x     — LAN IP of NAS/server"
  echo "    media.local     — mDNS hostname"
  echo ""
  read -rp "  Enter host IP or hostname: " HOST
  echo ""
fi

if [[ -z "$HOST" ]]; then
  echo "❌ No host provided. Exiting."
  exit 1
fi

# Step 2: Connectivity
echo "Step 1: Testing connectivity to $HOST..."
echo ""

REACHABLE=false
if ping -c 1 -W 2 "$HOST" &>/dev/null; then
  REACHABLE=true
elif curl -s --connect-timeout 3 -o /dev/null "http://${HOST}:8989/" 2>/dev/null || \
     curl -s --connect-timeout 3 -o /dev/null "http://${HOST}:7878/" 2>/dev/null || \
     curl -s --connect-timeout 3 -o /dev/null "http://${HOST}:32400/" 2>/dev/null; then
  REACHABLE=true
fi

if [[ "$REACHABLE" == true ]]; then
  echo "  ✅ Host $HOST is reachable"
else
  echo "  ❌ Cannot reach $HOST"
  echo ""
  echo "  Troubleshooting:"
  echo "    - Is the machine powered on?"
  echo "    - Are you on the same network/VLAN?"
  echo "    - Try the IP address instead of hostname"
  echo "    - Check firewall settings"
  exit 1
fi
echo ""

# Step 3: Service discovery
echo "Step 2: Scanning for services..."
echo ""

# Track found services and keys (bash 3.2 compatible — no associative arrays)
FOUND_APPS=""
SONARR_PORT="" RADARR_PORT="" LIDARR_PORT="" READARR_PORT="" PROWLARR_PORT=""
BAZARR_PORT="" OVERSEERR_PORT="" PLEX_PORT="" TAUTULLI_PORT="" SABNZBD_PORT=""
SONARR_KEY="" RADARR_KEY="" LIDARR_KEY="" READARR_KEY="" PROWLARR_KEY=""

set_port_var() {
  local name=$1 port=$2
  case "$name" in
    Sonarr) SONARR_PORT="$port" ;;
    Radarr) RADARR_PORT="$port" ;;
    Lidarr) LIDARR_PORT="$port" ;;
    Readarr) READARR_PORT="$port" ;;
    Prowlarr) PROWLARR_PORT="$port" ;;
    Bazarr) BAZARR_PORT="$port" ;;
    Overseerr) OVERSEERR_PORT="$port" ;;
    Plex) PLEX_PORT="$port" ;;
    Tautulli) TAUTULLI_PORT="$port" ;;
    SABnzbd) SABNZBD_PORT="$port" ;;
  esac
}

set_key_var() {
  local app=$1 key=$2
  case "$app" in
    Sonarr) SONARR_KEY="$key" ;;
    Radarr) RADARR_KEY="$key" ;;
    Lidarr) LIDARR_KEY="$key" ;;
    Readarr) READARR_KEY="$key" ;;
    Prowlarr) PROWLARR_KEY="$key" ;;
  esac
}

get_port_var() {
  local app=$1
  case "$app" in
    Sonarr) echo "$SONARR_PORT" ;;
    Radarr) echo "$RADARR_PORT" ;;
    Lidarr) echo "$LIDARR_PORT" ;;
    Readarr) echo "$READARR_PORT" ;;
    Prowlarr) echo "$PROWLARR_PORT" ;;
    *) echo "" ;;
  esac
}

check_service() {
  local name=$1 port=$2 path=$3
  local http_code
  http_code=$(curl -s -o /dev/null -w "%{http_code}" --connect-timeout 3 "http://${HOST}:${port}${path}" 2>/dev/null || echo "000")

  if [[ "$http_code" =~ ^(200|301|302|303|400|401|403)$ ]]; then
    if [[ "$http_code" == "200" ]]; then
      echo "  ✅ $name — http://${HOST}:${port}"
    else
      echo "  ✅ $name — http://${HOST}:${port} (auth required)"
    fi
    FOUND_APPS="${FOUND_APPS} ${name}"
    # Store port in the app-specific variable (bash 3.2 compatible)
    set_port_var "$name" "$port"
    return 0
  else
    echo "  ·  $name — not found on port $port"
    return 1
  fi
}

check_service Sonarr   8989 "/api/v3/system/status" || true
check_service Radarr   7878 "/api/v3/system/status" || true
check_service Lidarr   8686 "/api/v1/system/status" || true
check_service Readarr  8787 "/api/v1/system/status" || true
check_service Prowlarr 9696 "/api/v1/system/status" || true
check_service Bazarr   6767 "/api/system/status"    || true
check_service Overseerr 5055 "/api/v1/status"       || true
check_service Plex     32400 "/identity"             || true
check_service Tautulli 8181 "/api/v2?cmd=get_tautulli_info" || true
check_service SABnzbd  8080 "/api?mode=version"     || true

FOUND_COUNT=$(echo "$FOUND_APPS" | wc -w | tr -d ' ')
echo ""

if [[ "$FOUND_COUNT" -eq 0 ]]; then
  echo "❌ No services detected on standard ports."
  echo ""
  echo "  Possible causes:"
  echo "    - Services aren't running (check Docker/systemd)"
  echo "    - Non-standard ports (check your docker-compose or app configs)"
  echo "    - Firewall blocking connections"
  exit 1
fi

echo "  Found $FOUND_COUNT service(s)"
echo ""

# Step 4: API key retrieval
echo "Step 3: Retrieving API keys..."
echo ""

get_api_key() {
  local app=$1 port=$2
  local key=""

  # Try /initialize.json first (v4+)
  local json_resp
  json_resp=$(curl -sf "http://${HOST}:${port}/initialize.json" 2>/dev/null || echo "")
  if [[ -n "$json_resp" ]]; then
    key=$(echo "$json_resp" | jq -r '.apiKey // empty' 2>/dev/null || echo "")
  fi

  # Fall back to /initialize.js (v3)
  if [[ -z "$key" ]]; then
    local js_resp
    js_resp=$(curl -sf "http://${HOST}:${port}/initialize.js" 2>/dev/null || echo "")
    if [[ -n "$js_resp" ]]; then
      key=$(echo "$js_resp" | grep -o "apiKey: '[^']*'" | cut -d"'" -f2 || echo "")
    fi
  fi

  if [[ -n "$key" ]]; then
    local masked="${key:0:4}...${key: -4}"
    echo "  ✅ $app API key: $masked"
    set_key_var "$app" "$key"
  else
    echo "  ⚠️  $app — couldn't auto-detect key"
    echo "     → Find it in $app: Settings → General → API Key"
  fi
}

for app in Sonarr Radarr Lidarr Readarr Prowlarr; do
  port=$(get_port_var "$app")
  if [[ -n "$port" ]]; then
    get_api_key "$app" "$port"
  fi
done

echo ""

# Step 5: Connection verification
echo "Step 4: Verifying API connections..."
echo ""

ALL_OK=true

verify_arr() {
  local app=$1 port=$2 key=$3 api_ver=${4:-v3}

  if [[ -z "$key" ]]; then return; fi

  local resp
  resp=$(curl -sf -H "X-Api-Key: $key" "http://${HOST}:${port}/api/${api_ver}/system/status" 2>/dev/null || echo "")

  if [[ -n "$resp" ]]; then
    local version
    version=$(echo "$resp" | jq -r '.version // "unknown"' 2>/dev/null)
    echo "  ✅ $app v${version} — connected"
  else
    echo "  ❌ $app — connection failed"
    ALL_OK=false
  fi
}

verify_arr Sonarr   "$SONARR_PORT"   "$SONARR_KEY"   v3
verify_arr Radarr   "$RADARR_PORT"   "$RADARR_KEY"   v3
verify_arr Lidarr   "$LIDARR_PORT"   "$LIDARR_KEY"   v1
verify_arr Readarr  "$READARR_PORT"  "$READARR_KEY"  v1
verify_arr Prowlarr "$PROWLARR_PORT" "$PROWLARR_KEY" v1

# Plex
if [[ -n "$PLEX_PORT" ]]; then
  plex_resp=$(curl -sf "http://${HOST}:${PLEX_PORT}/identity" 2>/dev/null || echo "")
  if [[ -n "$plex_resp" ]]; then
    echo "  ✅ Plex — reachable (use X-Plex-Token for full access)"
  fi
fi

# Overseerr
if [[ -n "$OVERSEERR_PORT" ]]; then
  os_resp=$(curl -sf "http://${HOST}:${OVERSEERR_PORT}/api/v1/status" 2>/dev/null || echo "")
  if [[ -n "$os_resp" ]]; then
    ver=$(echo "$os_resp" | jq -r '.version // "unknown"' 2>/dev/null)
    echo "  ✅ Overseerr v${ver} — connected"
  fi
fi

echo ""

# Step 6: Output config
echo "═══════════════════════════════════════"
echo "  Setup Complete!"
echo "═══════════════════════════════════════"
echo ""
echo "Export these to use ClawARR scripts:"
echo ""
echo "  export CLAWARR_HOST=$HOST"
[[ -n "$SONARR_KEY" ]]   && echo "  export SONARR_KEY=$SONARR_KEY"
[[ -n "$RADARR_KEY" ]]   && echo "  export RADARR_KEY=$RADARR_KEY"
[[ -n "$LIDARR_KEY" ]]   && echo "  export LIDARR_KEY=$LIDARR_KEY"
[[ -n "$READARR_KEY" ]]  && echo "  export READARR_KEY=$READARR_KEY"
[[ -n "$PROWLARR_KEY" ]] && echo "  export PROWLARR_KEY=$PROWLARR_KEY"

echo ""
echo "Quick test:"
echo "  scripts/status.sh"
echo "  scripts/queue.sh"
echo "  scripts/search.sh \"Breaking Bad\" series"
echo ""

if [[ "$ALL_OK" == true ]]; then
  echo "✅ All connections verified. You're good to go!"
else
  echo "⚠️  Some connections need attention. Check warnings above."
  echo ""
  echo "Common fixes:"
  echo "  - API key wrong? Check Settings → General → API Key in the app's web UI"
  echo "  - Port wrong? Check your docker-compose.yml or app config"
  echo "  - Firewall? Ensure ports are open on the host"
  echo "  - Reverse proxy? Try the direct IP:port instead of a domain"
fi
```

### scripts/simkl.sh

```shell
#!/usr/bin/env bash
# simkl.sh - Simkl integration
# Usage: simkl.sh <command> [options]
#
# Commands:
#   auth                  - OAuth authentication
#   profile [username]    - Show user profile
#   stats                 - Viewing statistics
#   history [type]        - Watch history (all, movies, shows, anime)
#   watchlist [type]      - View watchlist
#   sync                  - Sync with Plex/Sonarr/Radarr

set -euo pipefail

# Simkl API Configuration
# Note: You'll need to register your own app at https://simkl.com/settings/developer
CLIENT_ID="${SIMKL_CLIENT_ID:-}"
CLIENT_SECRET="${SIMKL_CLIENT_SECRET:-}"
TOKEN_FILE="${SIMKL_TOKEN_FILE:-$HOME/.config/clawarr/simkl_tokens.json}"
API_BASE="https://api.simkl.com"

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required"
  exit 1
fi

show_help() {
  head -n 14 "$0" | grep "^#" | sed 's/^# \?//'
  exit 0
}

# Helper: Load tokens from file
load_tokens() {
  if [[ ! -f "$TOKEN_FILE" ]]; then
    return 1
  fi
  
  ACCESS_TOKEN=$(jq -r '.access_token // empty' "$TOKEN_FILE" 2>/dev/null || echo "")
  
  if [[ -z "$ACCESS_TOKEN" ]]; then
    return 1
  fi
  
  return 0
}

# Helper: Save tokens to file
save_tokens() {
  local access=$1
  
  mkdir -p "$(dirname "$TOKEN_FILE")"
  
  cat > "$TOKEN_FILE" <<EOF
{
  "access_token": "$access",
  "created_at": $(date +%s)
}
EOF
  
  chmod 600 "$TOKEN_FILE"
}

# Helper: Make authenticated API call
simkl_api() {
  local method=$1
  local endpoint=$2
  local data=${3:-}
  
  if ! load_tokens; then
    echo "❌ Not authenticated. Run: simkl.sh auth"
    exit 1
  fi
  
  local url="${API_BASE}${endpoint}"
  
  if [[ -n "$data" ]]; then
    curl -sf -X "$method" "$url" \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer $ACCESS_TOKEN" \
      -H "simkl-api-key: $CLIENT_ID" \
      -d "$data"
  else
    curl -sf -X "$method" "$url" \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer $ACCESS_TOKEN" \
      -H "simkl-api-key: $CLIENT_ID"
  fi
}

# Helper: Make public API call (no auth)
simkl_api_public() {
  local endpoint=$1
  
  if [[ -z "$CLIENT_ID" ]]; then
    echo "❌ SIMKL_CLIENT_ID not set"
    exit 1
  fi
  
  curl -sf -X GET "${API_BASE}${endpoint}" \
    -H "Content-Type: application/json" \
    -H "simkl-api-key: $CLIENT_ID"
}

# Command: auth
cmd_auth() {
  echo "🔐 Simkl Authentication"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  if [[ -z "$CLIENT_ID" ]] || [[ -z "$CLIENT_SECRET" ]]; then
    echo "❌ Simkl API credentials not configured"
    echo ""
    echo "To set up Simkl integration:"
    echo "  1. Go to: https://simkl.com/settings/developer"
    echo "  2. Create a new application"
    echo "  3. Set redirect URI to: urn:ietf:wg:oauth:2.0:oob"
    echo "  4. Set environment variables:"
    echo "       export SIMKL_CLIENT_ID='your_client_id'"
    echo "       export SIMKL_CLIENT_SECRET='your_client_secret'"
    echo ""
    exit 1
  fi
  
  echo "Step 1: Visit the authorization URL..."
  echo ""
  
  local auth_url="https://simkl.com/oauth/authorize?response_type=code&client_id=${CLIENT_ID}&redirect_uri=urn:ietf:wg:oauth:2.0:oob"
  
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo "Visit: $auth_url"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  echo "After authorizing, you'll receive a code."
  echo -n "Enter the authorization code: "
  read -r auth_code
  
  if [[ -z "$auth_code" ]]; then
    echo "❌ No code provided"
    exit 1
  fi
  
  echo ""
  echo "Exchanging code for access token..."
  
  local token_response
  token_response=$(curl -sf -X POST "${API_BASE}/oauth/token" \
    -H "Content-Type: application/json" \
    -d "{
      \"code\": \"$auth_code\",
      \"client_id\": \"$CLIENT_ID\",
      \"client_secret\": \"$CLIENT_SECRET\",
      \"redirect_uri\": \"urn:ietf:wg:oauth:2.0:oob\",
      \"grant_type\": \"authorization_code\"
    }")
  
  if [[ -z "$token_response" ]]; then
    echo "❌ Failed to get access token"
    exit 1
  fi
  
  local access_token
  access_token=$(echo "$token_response" | jq -r '.access_token')
  
  if [[ -z "$access_token" ]] || [[ "$access_token" == "null" ]]; then
    echo "❌ Invalid response from Simkl"
    echo "$token_response" | jq '.'
    exit 1
  fi
  
  save_tokens "$access_token"
  
  echo "✅ Successfully authenticated!"
  echo "Token saved to: $TOKEN_FILE"
  echo ""
}

# Command: profile
cmd_profile() {
  local username="${1:-}"
  
  echo "👤 Simkl Profile"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local user_info
  if [[ -z "$username" ]]; then
    user_info=$(simkl_api GET "/users/settings")
  else
    user_info=$(simkl_api_public "/users/$username")
  fi
  
  local name
  name=$(echo "$user_info" | jq -r '.user.name // .name')
  local account_name
  account_name=$(echo "$user_info" | jq -r '.account.id // "N/A"')
  local joined
  joined=$(echo "$user_info" | jq -r '.joined_at // "N/A"')
  
  echo "Name: $name"
  echo "Account: $account_name"
  echo "Joined: $joined"
  echo ""
}

# Command: stats
cmd_stats() {
  echo "📊 Simkl Statistics"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local stats
  stats=$(simkl_api GET "/users/settings")
  
  echo "Stats:"
  echo "$stats" | jq -r '
    if .stats then
      "  Movies watched: \(.stats.movies.watched // 0)
  Shows watched: \(.stats.tv.watched // 0)
  Episodes watched: \(.stats.tv.episodes_watched // 0)
  Anime watched: \(.stats.anime.watched // 0)"
    else
      "  Stats not available"
    end'
  
  echo ""
}

# Command: history
cmd_history() {
  local type="${1:-all}"
  
  echo "📜 Watch History: $type"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local endpoint=""
  case "$type" in
    movies) endpoint="/sync/all-items/movies/watched" ;;
    shows) endpoint="/sync/all-items/shows/watched" ;;
    anime) endpoint="/sync/all-items/anime/watched" ;;
    all)
      echo "Movies:"
      simkl_api GET "/sync/all-items/movies/watched" | jq -r '.movies[]? | "  " + .movie.title + " (" + (.movie.year | tostring) + ")"' | head -10
      echo ""
      echo "Shows:"
      simkl_api GET "/sync/all-items/shows/watched" | jq -r '.shows[]? | "  " + .show.title' | head -10
      echo ""
      return
      ;;
    *)
      echo "❌ Invalid type. Use: all, movies, shows, or anime"
      exit 1
      ;;
  esac
  
  local history
  history=$(simkl_api GET "$endpoint")
  
  if [[ "$type" == "movies" ]]; then
    echo "$history" | jq -r '.movies[]? | "  " + .movie.title + " (" + (.movie.year | tostring) + ")"' | head -20
  else
    echo "$history" | jq -r '.shows[]? | "  " + .show.title' | head -20
  fi
  
  echo ""
}

# Command: watchlist
cmd_watchlist() {
  local type="${1:-all}"
  
  echo "⭐ Watchlist: $type"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local endpoint=""
  case "$type" in
    movies) endpoint="/sync/watchlist/movies" ;;
    shows) endpoint="/sync/watchlist/shows" ;;
    all)
      echo "Movies:"
      simkl_api GET "/sync/watchlist/movies" | jq -r '.[]? | "  " + .movie.title + " (" + (.movie.year | tostring) + ")"' | head -10
      echo ""
      echo "Shows:"
      simkl_api GET "/sync/watchlist/shows" | jq -r '.[]? | "  " + .show.title' | head -10
      echo ""
      return
      ;;
    *)
      echo "❌ Invalid type. Use: all, movies, or shows"
      exit 1
      ;;
  esac
  
  local watchlist
  watchlist=$(simkl_api GET "$endpoint")
  
  if [[ "$type" == "movies" ]]; then
    echo "$watchlist" | jq -r '.[]? | "  " + .movie.title + " (" + (.movie.year | tostring) + ")"'
  else
    echo "$watchlist" | jq -r '.[]? | "  " + .show.title'
  fi
  
  echo ""
}

# Command: sync
cmd_sync() {
  echo "🔄 Syncing with Plex"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  # Check for Tautulli
  if [[ -z "${TAUTULLI_KEY:-}" ]] || [[ -z "${CLAWARR_HOST:-}" ]]; then
    echo "❌ Tautulli not configured"
    echo "Set: TAUTULLI_KEY and CLAWARR_HOST"
    exit 1
  fi
  
  echo "Fetching Plex watch history..."
  
  local tautulli_history
  tautulli_history=$(curl -sf "http://${CLAWARR_HOST}:8181/api/v2?apikey=${TAUTULLI_KEY}&cmd=get_history&length=100")
  
  if [[ -z "$tautulli_history" ]]; then
    echo "❌ Failed to fetch Tautulli history"
    exit 1
  fi
  
  echo "Processing watched items..."
  echo ""
  
  # Build Simkl sync payload
  local movies='[]'
  local shows='[]'
  
  echo "$tautulli_history" | jq -c '.response.data.data[] | select(.watched_status == 1)' | while IFS= read -r item; do
    local media_type
    media_type=$(echo "$item" | jq -r '.media_type')
    local title
    title=$(echo "$item" | jq -r '.full_title')
    
    echo "  $title"
  done
  
  echo ""
  echo "⚠️  Full Simkl sync not yet implemented"
  echo "   (Requires proper ID matching and API mapping)"
  echo ""
}

# Main command router
COMMAND="${1:-help}"

case "$COMMAND" in
  auth)        cmd_auth ;;
  profile)     cmd_profile "${2:-}" ;;
  stats)       cmd_stats ;;
  history)     cmd_history "${2:-all}" ;;
  watchlist)   cmd_watchlist "${2:-all}" ;;
  sync)        cmd_sync ;;
  help|--help|-h) show_help ;;
  *)
    echo "❌ Unknown command: $COMMAND"
    echo "Run '$0 help' for usage"
    exit 1
    ;;
esac
```

### scripts/status.sh

```shell
#!/usr/bin/env bash
# status.sh - Check health status of all *arr services
# Usage: status.sh [host] [sonarr_key] [radarr_key] ...
#        Or set environment variables: CLAWARR_HOST, SONARR_KEY, etc.

set -euo pipefail

# Accept args or use environment variables
HOST="${1:-${CLAWARR_HOST:-}}"
SONARR_KEY="${2:-${SONARR_KEY:-}}"
RADARR_KEY="${3:-${RADARR_KEY:-}}"
LIDARR_KEY="${4:-${LIDARR_KEY:-}}"
READARR_KEY="${5:-${READARR_KEY:-}}"
PROWLARR_KEY="${6:-${PROWLARR_KEY:-}}"
BAZARR_KEY="${7:-${BAZARR_KEY:-}}"
OVERSEERR_KEY="${8:-${OVERSEERR_KEY:-}}"
PLEX_TOKEN="${9:-${PLEX_TOKEN:-}}"
TAUTULLI_KEY="${10:-${TAUTULLI_KEY:-}}"

if [[ -z "$HOST" ]]; then
  echo "Usage: $0 <host> [sonarr_key] [radarr_key] ..."
  echo ""
  echo "Or set environment variables:"
  echo "  export CLAWARR_HOST=192.168.1.100"
  echo "  export SONARR_KEY=abc123..."
  echo "  export RADARR_KEY=def456..."
  echo "  $0"
  exit 1
fi

# Check if jq is available
if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required but not installed"
  echo "Install: brew install jq (macOS) or apt install jq (Linux)"
  exit 1
fi

echo "📊 Checking health status for $HOST..."
echo ""

check_service() {
  local name=$1
  local port=$2
  local api_key=$3
  local api_path=$4
  local key_header=${5:-X-Api-Key}
  
  if [[ -z "$api_key" ]]; then
    echo "⚠️  $name - No API key provided (skipping)"
    return
  fi
  
  local url="http://${HOST}:${port}${api_path}"
  local response
  
  if ! response=$(curl -sf -H "${key_header}: ${api_key}" "$url" 2>&1); then
    echo "❌ $name - Connection failed"
    return
  fi
  
  # Parse health issues
  local issues
  if issues=$(echo "$response" | jq -r '.[] | select(.type != "info") | "\(.type): \(.message)"' 2>/dev/null); then
    if [[ -z "$issues" ]]; then
      echo "✅ $name - Healthy"
    else
      echo "⚠️  $name - Issues detected:"
      echo "$issues" | while read -r line; do
        echo "    $line"
      done
    fi
  else
    echo "✅ $name - Running"
  fi
}

# Check each service
[[ -n "$SONARR_KEY" ]] && check_service "Sonarr" 8989 "$SONARR_KEY" "/api/v3/health"
[[ -n "$RADARR_KEY" ]] && check_service "Radarr" 7878 "$RADARR_KEY" "/api/v3/health"
[[ -n "$LIDARR_KEY" ]] && check_service "Lidarr" 8686 "$LIDARR_KEY" "/api/v1/health"
[[ -n "$READARR_KEY" ]] && check_service "Readarr" 8787 "$READARR_KEY" "/api/v1/health"
[[ -n "$PROWLARR_KEY" ]] && check_service "Prowlarr" 9696 "$PROWLARR_KEY" "/api/v1/health"
[[ -n "$BAZARR_KEY" ]] && check_service "Bazarr" 6767 "$BAZARR_KEY" "/api/system/health"

# Overseerr uses different header
if [[ -n "$OVERSEERR_KEY" ]]; then
  if response=$(curl -sf -H "X-Api-Key: ${OVERSEERR_KEY}" "http://${HOST}:5055/api/v1/status" 2>&1); then
    echo "✅ Overseerr - Running"
  else
    echo "❌ Overseerr - Connection failed"
  fi
fi

# Plex uses token
if [[ -n "$PLEX_TOKEN" ]]; then
  if curl -sf -H "X-Plex-Token: ${PLEX_TOKEN}" "http://${HOST}:32400/identity" &>/dev/null; then
    echo "✅ Plex - Running"
  else
    echo "❌ Plex - Connection failed"
  fi
fi

# Tautulli
if [[ -n "$TAUTULLI_KEY" ]]; then
  if response=$(curl -sf "http://${HOST}:8181/api/v2?apikey=${TAUTULLI_KEY}&cmd=status" 2>&1); then
    echo "✅ Tautulli - Running"
  else
    echo "❌ Tautulli - Connection failed"
  fi
fi

# SABnzbd
SABNZBD_KEY="${SABNZBD_KEY:-}"
if [[ -n "$SABNZBD_KEY" ]]; then
  if curl -sf "http://${HOST}:${SABNZBD_PORT:-38080}/api?mode=version&apikey=${SABNZBD_KEY}" &>/dev/null; then
    echo "✅ SABnzbd - Running"
  else
    echo "❌ SABnzbd - Connection failed"
  fi
fi

# Auto-detect companion services (no API key needed)
echo ""
echo "🔧 Companion Services:"

# FlareSolverr
if curl -sf -o /dev/null --connect-timeout 3 "http://${HOST}:8191" 2>/dev/null; then
  echo "✅ FlareSolverr - Running"
fi

# Maintainerr
if curl -sf -o /dev/null --connect-timeout 3 "http://${HOST}:6246" 2>/dev/null; then
  echo "✅ Maintainerr - Running"
fi

# Notifiarr
NOTIFIARR_KEY="${NOTIFIARR_KEY:-}"
if curl -sf -o /dev/null --connect-timeout 3 "http://${HOST}:5454" 2>/dev/null; then
  echo "✅ Notifiarr - Running"
fi

# Homarr
if curl -sf -o /dev/null --connect-timeout 3 "http://${HOST}:7575" 2>/dev/null; then
  echo "✅ Homarr - Running"
fi

echo ""
echo "✅ Health check complete"
```

### scripts/subtitles.sh

```shell
#!/usr/bin/env bash
# subtitles.sh - Bazarr subtitle management
# Usage: subtitles.sh <command> [options]
#
# Commands:
#   wanted              - Missing subtitles
#   history [count]     - Recent subtitle downloads (default: 20)
#   search <type> <id>  - Manual subtitle search (type: series|movie)
#   languages           - Configured languages

set -euo pipefail

HOST="${CLAWARR_HOST:-}"
BAZARR_KEY="${BAZARR_KEY:-}"

if [[ -z "$HOST" ]]; then
  echo "❌ Error: CLAWARR_HOST not set"
  exit 1
fi

if [[ -z "$BAZARR_KEY" ]]; then
  echo "❌ Error: BAZARR_KEY not set"
  exit 1
fi

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required"
  exit 1
fi

show_help() {
  head -n 12 "$0" | grep "^#" | sed 's/^# \?//'
  exit 0
}

# Helper: call Bazarr API
bazarr_api() {
  local endpoint=$1
  local method="${2:-GET}"
  local data="${3:-}"
  
  local url="http://${HOST}:6767/api${endpoint}"
  
  if [[ "$method" == "GET" ]]; then
    curl -sf -H "X-API-Key: $BAZARR_KEY" "$url"
  elif [[ "$method" == "POST" ]]; then
    curl -sf -X POST -H "X-API-Key: $BAZARR_KEY" -H "Content-Type: application/json" -d "$data" "$url"
  fi
}

# Command: wanted
cmd_wanted() {
  echo "📋 Missing Subtitles"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  echo ""
  echo "Episodes:"
  local episodes
  episodes=$(bazarr_api "/episodes/wanted?start=0&length=20")
  
  if [[ $(echo "$episodes" | jq '.data | length') -eq 0 ]]; then
    echo "  No missing episode subtitles"
  else
    echo "$episodes" | jq -r '.data[] | "  \(.seriesTitle) - S\(.season | tostring | if length == 1 then "0" + . else . end)E\(.episode | tostring | if length == 1 then "0" + . else . end) - \(.title // "Unknown")
    Missing: \(.missing_subtitles)"' | sed 's/^/  /'
  fi
  
  echo ""
  echo "Movies:"
  local movies
  movies=$(bazarr_api "/movies/wanted?start=0&length=20")
  
  if [[ $(echo "$movies" | jq '.data | length') -eq 0 ]]; then
    echo "  No missing movie subtitles"
  else
    echo "$movies" | jq -r '.data[] | "  \(.title) (\(.year // "N/A"))
    Missing: \(.missing_subtitles)"' | sed 's/^/  /'
  fi
  
  echo ""
}

# Command: history
cmd_history() {
  local count="${1:-20}"
  
  echo "📜 Recent Subtitle Downloads (Last $count)"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  local history
  history=$(bazarr_api "/history?length=${count}")
  
  if [[ $(echo "$history" | jq '.data | length') -eq 0 ]]; then
    echo "  No recent downloads"
    echo ""
    return
  fi
  
  echo "$history" | jq -r '.data[] | 
    "\(.timestamp | split("T")[0]) \(.timestamp | split("T")[1] | split(".")[0])  [\(.action | ascii_upcase)] \(.seriesTitle // .title)
    Language: \(.language) | Provider: \(.provider)"' | sed 's/^/  /'
  
  echo ""
}

# Command: search
cmd_search() {
  local type="$1"
  local id="$2"
  
  if [[ -z "$type" || -z "$id" ]]; then
    echo "❌ Error: Type and ID required"
    echo "Usage: $0 search <series|movie> <id>"
    exit 1
  fi
  
  echo "🔍 Searching subtitles for $type ID: $id"
  
  if [[ "$type" == "series" ]]; then
    # Trigger episode subtitle search
    local data
    data=$(jq -n --arg id "$id" '{seriesId: $id}')
    
    if bazarr_api "/episodes/search" "POST" "$data" >/dev/null 2>&1; then
      echo "✅ Search triggered for series $id"
    else
      echo "❌ Failed to trigger search"
    fi
  elif [[ "$type" == "movie" ]]; then
    # Trigger movie subtitle search
    local data
    data=$(jq -n --arg id "$id" '{radarrId: $id}')
    
    if bazarr_api "/movies/search" "POST" "$data" >/dev/null 2>&1; then
      echo "✅ Search triggered for movie $id"
    else
      echo "❌ Failed to trigger search"
    fi
  else
    echo "❌ Invalid type. Use 'series' or 'movie'"
    exit 1
  fi
}

# Command: languages
cmd_languages() {
  echo "🌐 Configured Languages"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  # Get system settings
  local settings
  settings=$(bazarr_api "/system/settings")
  
  echo "  Enabled Languages:"
  echo "$settings" | jq -r '.settings.general.enabled_languages[]' 2>/dev/null | while read -r lang; do
    echo "    - $lang"
  done
  
  echo ""
  echo "  Default Settings:"
  echo "$settings" | jq -r '
    "    Series Sync: \(.settings.general.serie_default_enabled)",
    "    Movie Sync: \(.settings.general.movie_default_enabled)",
    "    Single Language: \(.settings.general.single_language)"
  ' 2>/dev/null || echo "    (Unable to fetch settings)"
  
  echo ""
}

# Main command router
COMMAND="${1:-help}"

case "$COMMAND" in
  wanted)    cmd_wanted ;;
  history)   cmd_history "${2:-20}" ;;
  search)    cmd_search "${2:-}" "${3:-}" ;;
  languages) cmd_languages ;;
  help|--help|-h) show_help ;;
  *)
    echo "❌ Unknown command: $COMMAND"
    echo "Run '$0 help' for usage"
    exit 1
    ;;
esac
```

### scripts/trackers.sh

```shell
#!/usr/bin/env bash
# trackers.sh - Unified multi-tracker interface
# Usage: trackers.sh <command> [options]
#
# Commands:
#   setup                           - Interactive setup wizard
#   status                          - Show configured trackers
#   sync <source> <target>          - Sync between trackers
#   export <tracker> [format]       - Export data (json, csv)
#   import <tracker> <file>         - Import from file
#   compare <tracker1> <tracker2>   - Compare watch histories
#   profile <tracker> [username]    - Show profile on any tracker
#
# Supported trackers: trakt, letterboxd, simkl, plex

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required"
  exit 1
fi

show_help() {
  head -n 18 "$0" | grep "^#" | sed 's/^# \?//'
  exit 0
}

# Command: setup
cmd_setup() {
  echo "🔧 Media Tracker Setup Wizard"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  echo "This wizard will help you configure media tracking services."
  echo ""
  
  # Check which trackers are available
  echo "Available trackers:"
  echo "  1. Trakt.tv (full integration)"
  echo "  2. Simkl (full integration)"
  echo "  3. Letterboxd (export/import only)"
  echo "  4. TV Time (export/import only)"
  echo "  5. Traktarr (Trakt → Radarr/Sonarr automation)"
  echo "  6. Retraktarr (Radarr/Sonarr → Trakt sync)"
  echo ""
  
  echo "Which tracker would you like to configure?"
  echo -n "Enter number (1-6): "
  read -r choice
  
  case "$choice" in
    1)
      echo ""
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo "Configuring Trakt.tv"
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo ""
      
      if [[ -f "$SCRIPT_DIR/trakt.sh" ]]; then
        bash "$SCRIPT_DIR/trakt.sh" auth
        
        echo ""
        echo "Testing connection..."
        bash "$SCRIPT_DIR/trakt.sh" auth-status
        
        echo "✅ Trakt.tv setup complete!"
      else
        echo "❌ trakt.sh not found"
        exit 1
      fi
      ;;
      
    2)
      echo ""
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo "Configuring Simkl"
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo ""
      
      if [[ -f "$SCRIPT_DIR/simkl.sh" ]]; then
        bash "$SCRIPT_DIR/simkl.sh" auth
        echo "✅ Simkl setup complete!"
      else
        echo "❌ simkl.sh not found"
        exit 1
      fi
      ;;
      
    3)
      echo ""
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo "Letterboxd Configuration"
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo ""
      echo "Letterboxd requires API approval for direct integration."
      echo "For now, you can use export/import functionality:"
      echo ""
      echo "  Export from Plex:"
      echo "    trackers.sh export letterboxd"
      echo ""
      echo "  Import to Letterboxd:"
      echo "    1. Go to letterboxd.com/settings/import"
      echo "    2. Upload the generated CSV file"
      echo ""
      echo "✅ Letterboxd info displayed"
      ;;
      
    4)
      echo ""
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo "TV Time Configuration"
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo ""
      echo "TV Time does not have a public API."
      echo ""
      echo "To export from TV Time:"
      echo "  1. Go to tvtime.com/export"
      echo "  2. Download your CSV export"
      echo "  3. Use: trackers.sh import tvtime <file.csv>"
      echo ""
      echo "✅ TV Time info displayed"
      ;;
      
    5)
      echo ""
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo "Traktarr Setup (Trakt → Radarr/Sonarr)"
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo ""
      
      # Check if traktarr is installed
      if command -v traktarr &> /dev/null || [[ -f "$HOME/.local/bin/traktarr" ]]; then
        echo "✅ Traktarr found"
        echo ""
        bash "$SCRIPT_DIR/trakt.sh" traktarr-status
        echo ""
        echo "Configure traktarr? (y/n)"
        read -r configure
        
        if [[ "$configure" == "y" ]]; then
          bash "$SCRIPT_DIR/trakt.sh" traktarr-config
        fi
      else
        echo "⚠️  Traktarr not found"
        echo ""
        echo "Traktarr automatically adds content from Trakt lists to Radarr/Sonarr."
        echo ""
        echo "Install traktarr? (y/n)"
        read -r install
        
        if [[ "$install" == "y" ]]; then
          echo ""
          echo "Installing traktarr via pip..."
          
          if command -v pip3 &> /dev/null; then
            pip3 install --user traktarr
          elif command -v pip &> /dev/null; then
            pip install --user traktarr
          else
            echo "❌ pip not found. Install Python first."
            exit 1
          fi
          
          echo ""
          echo "✅ Traktarr installed"
          echo ""
          echo "Now configuring..."
          bash "$SCRIPT_DIR/trakt.sh" traktarr-config
        else
          echo ""
          echo "Manual installation:"
          echo "  pip install traktarr"
          echo ""
          echo "Then run: trackers.sh setup (option 5)"
        fi
      fi
      
      echo ""
      echo "✅ Traktarr setup complete"
      ;;
      
    6)
      echo ""
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo "Retraktarr Setup (Radarr/Sonarr → Trakt)"
      echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
      echo ""
      
      # Check if retraktarr is installed
      if command -v retraktarr &> /dev/null || [[ -f "$HOME/.local/bin/retraktarr" ]]; then
        echo "✅ Retraktarr found"
        echo ""
        bash "$SCRIPT_DIR/trakt.sh" retraktarr-status
        echo ""
        echo "Configure retraktarr? (y/n)"
        read -r configure
        
        if [[ "$configure" == "y" ]]; then
          bash "$SCRIPT_DIR/trakt.sh" retraktarr-config
        fi
      else
        echo "⚠️  Retraktarr not found"
        echo ""
        echo "Retraktarr syncs your Radarr/Sonarr library to Trakt lists."
        echo ""
        echo "Install retraktarr? (y/n)"
        read -r install
        
        if [[ "$install" == "y" ]]; then
          echo ""
          echo "Installing retraktarr via pip..."
          
          if command -v pip3 &> /dev/null; then
            pip3 install --user retraktarr
          elif command -v pip &> /dev/null; then
            pip install --user retraktarr
          else
            echo "❌ pip not found. Install Python first."
            exit 1
          fi
          
          echo ""
          echo "✅ Retraktarr installed"
          echo ""
          echo "Now configuring..."
          bash "$SCRIPT_DIR/trakt.sh" retraktarr-config
        else
          echo ""
          echo "Manual installation:"
          echo "  pip install retraktarr"
          echo ""
          echo "Then run: trackers.sh setup (option 6)"
        fi
      fi
      
      echo ""
      echo "✅ Retraktarr setup complete"
      ;;
      
    *)
      echo "❌ Invalid choice"
      exit 1
      ;;
  esac
  
  echo ""
}

# Command: status
cmd_status() {
  echo "📊 Tracker Configuration Status"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  # Check Trakt
  echo -n "Trakt.tv:      "
  if [[ -f "$HOME/.config/clawarr/trakt_tokens.json" ]]; then
    if bash "$SCRIPT_DIR/trakt.sh" auth-status > /dev/null 2>&1; then
      echo "✅ Authenticated"
    else
      echo "⚠️  Configured but expired"
    fi
  else
    echo "❌ Not configured"
  fi
  
  # Check Simkl
  echo -n "Simkl:         "
  if [[ -f "$HOME/.config/clawarr/simkl_tokens.json" ]]; then
    echo "✅ Authenticated"
  else
    echo "❌ Not configured"
  fi
  
  # Check Letterboxd
  echo -n "Letterboxd:    "
  if [[ -n "${LETTERBOXD_API_KEY:-}" ]]; then
    echo "✅ API key configured"
  else
    echo "⚠️  Export/import only (no API key)"
  fi
  
  # Check TV Time
  echo "TV Time:       ⚠️  Export/import only (no API)"
  
  echo ""
  
  # Check Plex/Tautulli for syncing
  echo -n "Plex:          "
  if [[ -n "${PLEX_TOKEN:-}" ]]; then
    echo "✅ Token configured"
  else
    echo "❌ Not configured"
  fi
  
  echo -n "Tautulli:      "
  if [[ -n "${TAUTULLI_KEY:-}" ]]; then
    echo "✅ API key configured"
  else
    echo "❌ Not configured"
  fi
  
  echo ""
  
  # Check Traktarr
  echo -n "Traktarr:      "
  if command -v traktarr &> /dev/null || [[ -f "$HOME/.local/bin/traktarr" ]]; then
    if [[ -f "$HOME/.config/traktarr/config.json" ]]; then
      echo "✅ Installed and configured"
    else
      echo "⚠️  Installed but not configured"
    fi
  else
    echo "❌ Not installed"
  fi
  
  echo -n "Retraktarr:    "
  if command -v retraktarr &> /dev/null || [[ -f "$HOME/.local/bin/retraktarr" ]]; then
    if [[ -f "$HOME/.config/retraktarr/config.json" ]]; then
      echo "✅ Installed and configured"
    else
      echo "⚠️  Installed but not configured"
    fi
  else
    echo "❌ Not installed"
  fi
  
  echo ""
}

# Command: sync
cmd_sync() {
  local source="${1:-}"
  local target="${2:-}"
  
  if [[ -z "$source" ]] || [[ -z "$target" ]]; then
    echo "Usage: trackers.sh sync <source> <target>"
    echo ""
    echo "Examples:"
    echo "  trackers.sh sync plex trakt"
    echo "  trackers.sh sync trakt letterboxd"
    echo "  trackers.sh sync trakt simkl"
    exit 1
  fi
  
  echo "🔄 Syncing: $source → $target"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  case "$source-$target" in
    plex-trakt)
      if [[ -f "$SCRIPT_DIR/trakt.sh" ]]; then
        bash "$SCRIPT_DIR/trakt.sh" sync-plex
      else
        echo "❌ trakt.sh not found"
        exit 1
      fi
      ;;
      
    trakt-letterboxd)
      echo "Exporting Trakt history for Letterboxd..."
      
      # Export from Trakt
      local temp_file
      temp_file=$(mktemp)
      bash "$SCRIPT_DIR/trakt.sh" sync-history export "$temp_file"
      
      # Convert to Letterboxd CSV
      local output_file="letterboxd_import_$(date +%Y%m%d_%H%M%S).csv"
      bash "$SCRIPT_DIR/letterboxd.sh" export-from-trakt "$temp_file" "$output_file"
      
      rm -f "$temp_file"
      
      echo ""
      echo "✅ Export ready: $output_file"
      echo "   Upload at: letterboxd.com/settings/import"
      ;;
      
    trakt-simkl)
      echo "❌ Trakt → Simkl sync not yet implemented"
      echo "   (Requires custom matching logic)"
      exit 1
      ;;
      
    *)
      echo "❌ Unsupported sync path: $source → $target"
      echo ""
      echo "Supported paths:"
      echo "  • plex → trakt"
      echo "  • trakt → letterboxd"
      exit 1
      ;;
  esac
}

# Command: export
cmd_export() {
  local tracker="${1:-}"
  local format="${2:-json}"
  
  if [[ -z "$tracker" ]]; then
    echo "Usage: trackers.sh export <tracker> [format]"
    echo "Trackers: trakt, letterboxd, plex"
    echo "Formats: json, csv (default: json)"
    exit 1
  fi
  
  local output_file="${tracker}_export_$(date +%Y%m%d_%H%M%S).$format"
  
  echo "📤 Exporting from $tracker"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  case "$tracker" in
    trakt)
      if [[ "$format" == "json" ]]; then
        bash "$SCRIPT_DIR/trakt.sh" sync-history export "$output_file"
      else
        echo "❌ Trakt only supports JSON export"
        exit 1
      fi
      ;;
      
    letterboxd)
      if [[ "$format" == "csv" ]]; then
        bash "$SCRIPT_DIR/letterboxd.sh" export "$output_file"
      else
        echo "❌ Letterboxd only supports CSV export"
        exit 1
      fi
      ;;
      
    plex)
      echo "❌ Direct Plex export not implemented"
      echo "   Use: trackers.sh sync plex trakt"
      exit 1
      ;;
      
    *)
      echo "❌ Unknown tracker: $tracker"
      exit 1
      ;;
  esac
}

# Command: import
cmd_import() {
  local tracker="${1:-}"
  local file="${2:-}"
  
  if [[ -z "$tracker" ]] || [[ -z "$file" ]]; then
    echo "Usage: trackers.sh import <tracker> <file>"
    exit 1
  fi
  
  if [[ ! -f "$file" ]]; then
    echo "❌ File not found: $file"
    exit 1
  fi
  
  echo "📥 Importing to $tracker"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  case "$tracker" in
    trakt)
      bash "$SCRIPT_DIR/trakt.sh" sync-history import "$file"
      ;;
      
    letterboxd)
      bash "$SCRIPT_DIR/letterboxd.sh" import "$file"
      ;;
      
    tvtime)
      echo "❌ TV Time import not yet implemented"
      exit 1
      ;;
      
    *)
      echo "❌ Unknown tracker: $tracker"
      exit 1
      ;;
  esac
}

# Command: compare
cmd_compare() {
  local tracker1="${1:-}"
  local tracker2="${2:-}"
  
  if [[ -z "$tracker1" ]] || [[ -z "$tracker2" ]]; then
    echo "Usage: trackers.sh compare <tracker1> <tracker2>"
    exit 1
  fi
  
  echo "🔍 Comparing: $tracker1 vs $tracker2"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  # Export both to temp files
  local temp1
  temp1=$(mktemp)
  local temp2
  temp2=$(mktemp)
  
  echo "Fetching data from $tracker1..."
  case "$tracker1" in
    trakt)
      bash "$SCRIPT_DIR/trakt.sh" sync-history export "$temp1" > /dev/null 2>&1
      ;;
    *)
      echo "❌ Tracker not supported for comparison: $tracker1"
      rm -f "$temp1" "$temp2"
      exit 1
      ;;
  esac
  
  echo "Fetching data from $tracker2..."
  case "$tracker2" in
    trakt)
      bash "$SCRIPT_DIR/trakt.sh" sync-history export "$temp2" > /dev/null 2>&1
      ;;
    *)
      echo "❌ Tracker not supported for comparison: $tracker2"
      rm -f "$temp1" "$temp2"
      exit 1
      ;;
  esac
  
  echo ""
  echo "Analyzing differences..."
  echo ""
  
  # Compare item counts
  local count1
  count1=$(jq 'length' "$temp1")
  local count2
  count2=$(jq 'length' "$temp2")
  
  echo "Total items:"
  echo "  $tracker1: $count1"
  echo "  $tracker2: $count2"
  echo ""
  
  # Compare movie counts
  local movies1
  movies1=$(jq '[.[] | select(.type == "movie")] | length' "$temp1")
  local movies2
  movies2=$(jq '[.[] | select(.type == "movie")] | length' "$temp2")
  
  echo "Movies:"
  echo "  $tracker1: $movies1"
  echo "  $tracker2: $movies2"
  echo ""
  
  # Compare episode counts
  local episodes1
  episodes1=$(jq '[.[] | select(.type == "episode")] | length' "$temp1")
  local episodes2
  episodes2=$(jq '[.[] | select(.type == "episode")] | length' "$temp2")
  
  echo "Episodes:"
  echo "  $tracker1: $episodes1"
  echo "  $tracker2: $episodes2"
  echo ""
  
  # Find items in tracker1 but not tracker2
  echo "Items in $tracker1 but not $tracker2:"
  local diff_count
  diff_count=$(jq -s --argjson data1 "$(cat "$temp1")" --argjson data2 "$(cat "$temp2")" '
    ($data1 | map(.movie.title // .show.title) | unique) - ($data2 | map(.movie.title // .show.title) | unique) | length
  ' <<< '[]')
  
  echo "  Approximately $diff_count unique titles"
  echo ""
  
  rm -f "$temp1" "$temp2"
}

# Command: profile
cmd_profile() {
  local tracker="${1:-}"
  local username="${2:-}"
  
  if [[ -z "$tracker" ]]; then
    echo "Usage: trackers.sh profile <tracker> [username]"
    exit 1
  fi
  
  case "$tracker" in
    trakt)
      bash "$SCRIPT_DIR/trakt.sh" profile "$username"
      ;;
      
    letterboxd)
      if [[ -z "$username" ]]; then
        echo "Usage: trackers.sh profile letterboxd <username>"
        exit 1
      fi
      bash "$SCRIPT_DIR/letterboxd.sh" profile "$username"
      ;;
      
    simkl)
      bash "$SCRIPT_DIR/simkl.sh" profile "$username"
      ;;
      
    *)
      echo "❌ Unknown tracker: $tracker"
      exit 1
      ;;
  esac
}

# Main command router
COMMAND="${1:-help}"

case "$COMMAND" in
  setup)       cmd_setup ;;
  status)      cmd_status ;;
  sync)        cmd_sync "${2:-}" "${3:-}" ;;
  export)      cmd_export "${2:-}" "${3:-json}" ;;
  import)      cmd_import "${2:-}" "${3:-}" ;;
  compare)     cmd_compare "${2:-}" "${3:-}" ;;
  profile)     cmd_profile "${2:-}" "${3:-}" ;;
  help|--help|-h) show_help ;;
  *)
    echo "❌ Unknown command: $COMMAND"
    echo "Run '$0 help' for usage"
    exit 1
    ;;
esac
```

### scripts/trakt.sh

```shell
#!/usr/bin/env bash
# trakt.sh - Full Trakt.tv integration for media tracking
# Usage: trakt.sh <command> [options]
#
# Authentication:
#   auth                                  - Device code OAuth flow
#   auth-status                           - Check authentication status
#
# Profile & Stats:
#   profile [username]                    - Show user profile/stats
#   stats [username]                      - Detailed viewing statistics
#
# Watching & History:
#   watching                              - Currently watching (scrobble status)
#   history [movies|shows|episodes] [n]   - Watch history (default: 20)
#   sync-history <import|export> [file]   - Import/export watch history as JSON
#
# Scrobbling:
#   scrobble <start|pause|stop> <type> <id> [progress] - Manual scrobble
#   checkin <type> <title>                - Check in to something
#
# Lists & Collections:
#   watchlist [movies|shows]              - View watchlist
#   watchlist-add <type> <title|id>       - Add to watchlist
#   collection [movies|shows]             - View collection (owned media)
#   collection-add <type> <title|id>      - Add to collection
#   lists                                 - User's custom lists
#   list-items <list-slug>                - Items in a list
#
# Ratings:
#   ratings [movies|shows] [min_rating]   - View ratings
#   rate <type> <title|id> <1-10>         - Rate something
#
# Discovery:
#   recommendations [movies|shows]        - Personalized recommendations
#   trending [movies|shows]               - Trending content
#   popular [movies|shows]                - Most popular
#   calendar [movies|shows] [days]        - Upcoming releases (default: 7)
#
# Search:
#   search <query> [type]                 - Search Trakt (type: movie, show, all)
#
# Sync:
#   sync-plex                             - Sync Plex watch history to Trakt
#
# Traktarr Integration (Trakt → Arr):
#   traktarr-status                       - Check if traktarr is installed
#   traktarr-add <movies|shows> [list] [limit] - Add from Trakt list to Arr
#   traktarr-config                       - Show/edit traktarr config
#
# Retraktarr Integration (Arr → Trakt):
#   retraktarr-status                     - Check if retraktarr is installed
#   retraktarr-sync [movies|shows|all]    - Sync library to Trakt lists
#   retraktarr-config                     - Show/edit retraktarr config

set -euo pipefail

# API Configuration
CLIENT_ID="${TRAKT_CLIENT_ID:-}"
CLIENT_SECRET="${TRAKT_CLIENT_SECRET:-}"

if [[ -z "$CLIENT_ID" || -z "$CLIENT_SECRET" ]]; then
  echo "Error: TRAKT_CLIENT_ID and TRAKT_CLIENT_SECRET are required."
  echo ""
  echo "Create a Trakt API app at https://trakt.tv/oauth/applications/new"
  echo "Then export both variables:"
  echo "  export TRAKT_CLIENT_ID=your_client_id"
  echo "  export TRAKT_CLIENT_SECRET=your_client_secret"
  exit 1
fi
TOKEN_FILE="${TRAKT_TOKEN_FILE:-$HOME/.config/clawarr/trakt_tokens.json}"
API_BASE="https://api.trakt.tv"

if ! command -v jq &> /dev/null; then
  echo "❌ Error: jq is required"
  exit 1
fi

show_help() {
  head -n 50 "$0" | grep "^#" | sed 's/^# \?//'
  exit 0
}

# Helper: Load tokens from file
load_tokens() {
  if [[ ! -f "$TOKEN_FILE" ]]; then
    return 1
  fi
  
  ACCESS_TOKEN=$(jq -r '.access_token // empty' "$TOKEN_FILE" 2>/dev/null || echo "")
  REFRESH_TOKEN=$(jq -r '.refresh_token // empty' "$TOKEN_FILE" 2>/dev/null || echo "")
  EXPIRES_AT=$(jq -r '.expires_at // 0' "$TOKEN_FILE" 2>/dev/null || echo "0")
  
  if [[ -z "$ACCESS_TOKEN" ]]; then
    return 1
  fi
  
  return 0
}

# Helper: Save tokens to file
save_tokens() {
  local access=$1
  local refresh=$2
  local expires_in=$3
  
  local expires_at
  expires_at=$(($(date +%s) + expires_in))
  
  mkdir -p "$(dirname "$TOKEN_FILE")"
  
  cat > "$TOKEN_FILE" <<EOF
{
  "access_token": "$access",
  "refresh_token": "$refresh",
  "expires_at": $expires_at,
  "created_at": $(date +%s)
}
EOF
  
  chmod 600 "$TOKEN_FILE"
}

# Helper: Check if token is expired and refresh if needed
check_and_refresh_token() {
  if ! load_tokens; then
    echo "❌ Not authenticated. Run: trakt.sh auth"
    exit 1
  fi
  
  local now
  now=$(date +%s)
  
  # Refresh if expired or expiring in next hour
  if [[ $EXPIRES_AT -lt $((now + 3600)) ]]; then
    echo "🔄 Token expired, refreshing..."
    
    local response
    response=$(curl -sf -X POST "$API_BASE/oauth/token" \
      -H "Content-Type: application/json" \
      -d "{
        \"refresh_token\": \"$REFRESH_TOKEN\",
        \"client_id\": \"$CLIENT_ID\",
        \"client_secret\": \"$CLIENT_SECRET\",
        \"redirect_uri\": \"urn:ietf:wg:oauth:2.0:oob\",
        \"grant_type\": \"refresh_token\"
      }" || echo "")
    
    if [[ -z "$response" ]]; then
      echo "❌ Failed to refresh token. Re-authenticate: trakt.sh auth"
      exit 1
    fi
    
    local new_access
    new_access=$(echo "$response" | jq -r '.access_token')
    local new_refresh
    new_refresh=$(echo "$response" | jq -r '.refresh_token')
    local expires_in
    expires_in=$(echo "$response" | jq -r '.expires_in')
    
    save_tokens "$new_access" "$new_refresh" "$expires_in"
    load_tokens
    
    echo "✅ Token refreshed"
  fi
}

# Helper: Make authenticated API call
trakt_api() {
  local method=$1
  local endpoint=$2
  local data=${3:-}
  
  check_and_refresh_token
  
  local url="${API_BASE}${endpoint}"
  
  if [[ -n "$data" ]]; then
    curl -sf -X "$method" "$url" \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer $ACCESS_TOKEN" \
      -H "trakt-api-version: 2" \
      -H "trakt-api-key: $CLIENT_ID" \
      -d "$data"
  else
    curl -sf -X "$method" "$url" \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer $ACCESS_TOKEN" \
      -H "trakt-api-version: 2" \
      -H "trakt-api-key: $CLIENT_ID"
  fi
}

# Helper: Make public API call (no auth)
trakt_api_public() {
  local endpoint=$1
  
  curl -sf -X GET "${API_BASE}${endpoint}" \
    -H "Content-Type: application/json" \
    -H "trakt-api-version: 2" \
    -H "trakt-api-key: $CLIENT_ID"
}

# Command: auth (device flow)
cmd_auth() {
  echo "🔐 Trakt.tv Device Authentication"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  # Step 1: Generate device code
  echo "Generating device code..."
  local device_response
  device_response=$(curl -sf -X POST "$API_BASE/oauth/device/code" \
    -H "Content-Type: application/json" \
    -d "{\"client_id\": \"$CLIENT_ID\"}")
  
  local device_code
  device_code=$(echo "$device_response" | jq -r '.device_code')
  local user_code
  user_code=$(echo "$device_response" | jq -r '.user_code')
  local verification_url
  verification_url=$(echo "$device_response" | jq -r '.verification_url')
  local interval
  interval=$(echo "$device_response" | jq -r '.interval')
  local expires_in
  expires_in=$(echo "$device_response" | jq -r '.expires_in')
  
  echo ""
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo "  Visit: $verification_url"
  echo "  Enter code: $user_code"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  echo "Waiting for authorization (expires in $expires_in seconds)..."
  
  # Step 2: Poll for token
  local max_attempts
  max_attempts=$((expires_in / interval))
  local attempt=0
  
  while [[ $attempt -lt $max_attempts ]]; do
    sleep "$interval"
    attempt=$((attempt + 1))
    
    local token_response
    token_response=$(curl -sf -X POST "$API_BASE/oauth/device/token" \
      -H "Content-Type: application/json" \
      -d "{
        \"code\": \"$device_code\",
        \"client_id\": \"$CLIENT_ID\",
        \"client_secret\": \"$CLIENT_SECRET\"
      }" 2>/dev/null || echo "")
    
    if [[ -n "$token_response" ]] && echo "$token_response" | jq -e '.access_token' > /dev/null 2>&1; then
      local access_token
      access_token=$(echo "$token_response" | jq -r '.access_token')
      local refresh_token
      refresh_token=$(echo "$token_response" | jq -r '.refresh_token')
      local token_expires_in
      token_expires_in=$(echo "$token_response" | jq -r '.expires_in')
      
      save_tokens "$access_token" "$refresh_token" "$token_expires_in"
      
      echo ""
      echo "✅ Successfully authenticated!"
      echo "Tokens saved to: $TOKEN_FILE"
      echo ""
      
      # Get user info
      ACCESS_TOKEN=$access_token
      local user_info
      user_info=$(trakt_api GET "/users/settings")
      local username
      username=$(echo "$user_info" | jq -r '.user.username')
      
      echo "Logged in as: $username"
      echo ""
      
      return 0
    fi
    
    echo -n "."
  done
  
  echo ""
  echo "❌ Authentication timed out. Please try again."
  exit 1
}

# Command: auth-status
cmd_auth_status() {
  echo "🔐 Trakt Authentication Status"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  if ! load_tokens; then
    echo "❌ Not authenticated"
    echo ""
    echo "Run: trakt.sh auth"
    echo ""
    exit 1
  fi
  
  local now
  now=$(date +%s)
  local time_remaining
  time_remaining=$((EXPIRES_AT - now))
  
  echo "✅ Authenticated"
  echo ""
  
  if [[ $time_remaining -gt 0 ]]; then
    local hours
    hours=$((time_remaining / 3600))
    local minutes
    minutes=$(((time_remaining % 3600) / 60))
    echo "Token expires in: ${hours}h ${minutes}m"
  else
    echo "Token expired (will auto-refresh on next use)"
  fi
  
  echo "Token file: $TOKEN_FILE"
  echo ""
  
  # Get user info
  local user_info
  user_info=$(trakt_api GET "/users/settings" 2>/dev/null || echo "")
  
  if [[ -n "$user_info" ]]; then
    local username
    username=$(echo "$user_info" | jq -r '.user.username')
    local name
    name=$(echo "$user_info" | jq -r '.user.name // "N/A"')
    local vip
    vip=$(echo "$user_info" | jq -r '.user.vip')
    
    echo "Username: $username"
    echo "Name: $name"
    echo "VIP: $vip"
    echo ""
  fi
}

# Command: profile
cmd_profile() {
  local username="${1:-me}"
  
  if [[ "$username" == "me" ]]; then
    username="me"
    echo "👤 Your Trakt Profile"
  else
    echo "👤 Trakt Profile: $username"
  fi
  
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local user_info
  if [[ "$username" == "me" ]]; then
    user_info=$(trakt_api GET "/users/settings")
    username=$(echo "$user_info" | jq -r '.user.username')
  else
    user_info=$(trakt_api_public "/users/$username")
  fi
  
  local name
  name=$(echo "$user_info" | jq -r '.name // "N/A"')
  local location
  location=$(echo "$user_info" | jq -r '.location // "N/A"')
  local about
  about=$(echo "$user_info" | jq -r '.about // "N/A"')
  local joined
  joined=$(echo "$user_info" | jq -r '.joined_at // "N/A"' | cut -d'T' -f1)
  
  echo "Username: $username"
  echo "Name: $name"
  echo "Location: $location"
  echo "Joined: $joined"
  
  if [[ "$about" != "N/A" ]] && [[ -n "$about" ]]; then
    echo ""
    echo "About: $about"
  fi
  
  echo ""
  
  # Get stats
  local stats
  stats=$(trakt_api_public "/users/$username/stats")
  
  echo "Statistics:"
  echo "$stats" | jq -r '"  Movies watched: \(.movies.watched)
  Shows watched: \(.shows.watched)
  Episodes watched: \(.episodes.watched)
  Total plays: \(.episodes.plays + .movies.plays)
  Minutes watched: \(.minutes)"'
  
  echo ""
}

# Command: stats
cmd_stats() {
  local username="${1:-me}"
  
  if [[ "$username" == "me" ]]; then
    check_and_refresh_token
    local user_info
    user_info=$(trakt_api GET "/users/settings")
    username=$(echo "$user_info" | jq -r '.user.username')
  fi
  
  echo "📊 Detailed Statistics: $username"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local stats
  stats=$(trakt_api_public "/users/$username/stats")
  
  echo "Movies:"
  echo "$stats" | jq -r '"  Watched: \(.movies.watched)
  Collected: \(.movies.collected)
  Ratings: \(.movies.ratings)
  Comments: \(.movies.comments)"'
  
  echo ""
  echo "Shows:"
  echo "$stats" | jq -r '"  Watched: \(.shows.watched)
  Collected: \(.shows.collected)
  Ratings: \(.shows.ratings)
  Comments: \(.shows.comments)"'
  
  echo ""
  echo "Episodes:"
  echo "$stats" | jq -r '"  Watched: \(.episodes.watched)
  Collected: \(.episodes.collected)
  Ratings: \(.episodes.ratings)
  Comments: \(.episodes.comments)
  Total plays: \(.episodes.plays)"'
  
  echo ""
  echo "Network:"
  echo "$stats" | jq -r '"  Friends: \(.network.friends)
  Followers: \(.network.followers)
  Following: \(.network.following)"'
  
  echo ""
  
  local minutes
  minutes=$(echo "$stats" | jq -r '.minutes')
  local hours
  hours=$((minutes / 60))
  local days
  days=$((hours / 24))
  
  echo "Total watch time: $minutes minutes ($hours hours, $days days)"
  echo ""
}

# Command: watching
cmd_watching() {
  echo "👀 Currently Watching"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local watching
  watching=$(trakt_api GET "/users/me/watching")
  
  if [[ "$watching" == "null" ]] || [[ -z "$watching" ]]; then
    echo "  Not watching anything right now"
    echo ""
    return
  fi
  
  local type
  type=$(echo "$watching" | jq -r '.type')
  
  if [[ "$type" == "movie" ]]; then
    local title
    title=$(echo "$watching" | jq -r '.movie.title')
    local year
    year=$(echo "$watching" | jq -r '.movie.year')
    echo "  Movie: $title ($year)"
  elif [[ "$type" == "episode" ]]; then
    local show
    show=$(echo "$watching" | jq -r '.show.title')
    local season
    season=$(echo "$watching" | jq -r '.episode.season')
    local episode
    episode=$(echo "$watching" | jq -r '.episode.number')
    local ep_title
    ep_title=$(echo "$watching" | jq -r '.episode.title')
    echo "  Show: $show"
    echo "  Episode: S${season}E${episode} - $ep_title"
  fi
  
  local started
  started=$(echo "$watching" | jq -r '.started_at' | cut -d'T' -f1,2 | tr 'T' ' ')
  echo "  Started: $started"
  echo ""
}

# Command: history
cmd_history() {
  local type="${1:-all}"
  local limit="${2:-20}"
  
  local type_path=""
  case "$type" in
    movies) type_path="/movies" ;;
    shows) type_path="/shows" ;;
    episodes) type_path="/episodes" ;;
    all) type_path="" ;;
    *)
      echo "❌ Invalid type. Use: movies, shows, episodes, or all"
      exit 1
      ;;
  esac
  
  echo "📜 Watch History: $type (last $limit)"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local history
  history=$(trakt_api GET "/users/me/history${type_path}?limit=${limit}")
  
  echo "$history" | jq -r '.[] | 
    if .type == "movie" then
      (.watched_at | split("T")[0] + " " + (split("T")[1] | split(".")[0])) + "  " + .movie.title + " (" + (.movie.year | tostring) + ")"
    elif .type == "episode" then
      (.watched_at | split("T")[0] + " " + (split("T")[1] | split(".")[0])) + "  " + .show.title + " - S" + (.episode.season | tostring) + "E" + (.episode.number | tostring) + " - " + .episode.title
    else
      .watched_at + "  Unknown"
    end'
  
  echo ""
}

# Command: scrobble
cmd_scrobble() {
  local action="${1:-}"
  local type="${2:-}"
  local id="${3:-}"
  local progress="${4:-0}"
  
  if [[ -z "$action" ]] || [[ -z "$type" ]] || [[ -z "$id" ]]; then
    echo "Usage: trakt.sh scrobble <start|pause|stop> <movie|episode> <id> [progress]"
    exit 1
  fi
  
  local endpoint=""
  case "$action" in
    start) endpoint="/scrobble/start" ;;
    pause) endpoint="/scrobble/pause" ;;
    stop) endpoint="/scrobble/stop" ;;
    *)
      echo "❌ Invalid action. Use: start, pause, or stop"
      exit 1
      ;;
  esac
  
  echo "📡 Scrobble: $action $type"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local data="{\"$type\": {\"ids\": {\"trakt\": $id}}, \"progress\": $progress}"
  
  local response
  response=$(trakt_api POST "$endpoint" "$data")
  
  if [[ -n "$response" ]]; then
    echo "✅ Scrobble successful"
    echo ""
  else
    echo "❌ Scrobble failed"
    exit 1
  fi
}

# Command: checkin
cmd_checkin() {
  local type="${1:-}"
  local title="${2:-}"
  
  if [[ -z "$type" ]] || [[ -z "$title" ]]; then
    echo "Usage: trakt.sh checkin <movie|show> <title>"
    exit 1
  fi
  
  echo "📍 Check-in: $title"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  # Search for the item
  local search
  search=$(trakt_api_public "/search/$type?query=$(echo "$title" | sed 's/ /%20/g')&limit=1")
  
  local item_id
  item_id=$(echo "$search" | jq -r ".[0].$type.ids.trakt")
  
  if [[ -z "$item_id" ]] || [[ "$item_id" == "null" ]]; then
    echo "❌ Could not find: $title"
    exit 1
  fi
  
  local data="{\"$type\": {\"ids\": {\"trakt\": $item_id}}}"
  
  local response
  response=$(trakt_api POST "/checkin" "$data")
  
  if [[ -n "$response" ]]; then
    echo "✅ Checked in to: $title"
    echo ""
  else
    echo "❌ Check-in failed"
    exit 1
  fi
}

# Command: watchlist
cmd_watchlist() {
  local type="${1:-all}"
  
  local type_path=""
  case "$type" in
    movies) type_path="/movies" ;;
    shows) type_path="/shows" ;;
    all) type_path="" ;;
    *)
      echo "❌ Invalid type. Use: movies, shows, or all"
      exit 1
      ;;
  esac
  
  echo "⭐ Watchlist: $type"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local watchlist
  watchlist=$(trakt_api GET "/users/me/watchlist${type_path}")
  
  if [[ "$watchlist" == "[]" ]]; then
    echo "  Watchlist is empty"
    echo ""
    return
  fi
  
  echo "$watchlist" | jq -r '.[] | 
    if .type == "movie" then
      .movie.title + " (" + (.movie.year | tostring) + ")"
    elif .type == "show" then
      .show.title + " (" + (.show.year | tostring) + ")"
    else
      "Unknown"
    end'
  
  echo ""
}

# Command: watchlist-add
cmd_watchlist_add() {
  local type="${1:-}"
  local query="${2:-}"
  
  if [[ -z "$type" ]] || [[ -z "$query" ]]; then
    echo "Usage: trakt.sh watchlist-add <movie|show> <title|id>"
    exit 1
  fi
  
  echo "➕ Adding to watchlist: $query"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  # Check if it's a numeric ID or title
  local item_id=""
  if [[ "$query" =~ ^[0-9]+$ ]]; then
    item_id="$query"
  else
    # Search for the item
    local search
    search=$(trakt_api_public "/search/$type?query=$(echo "$query" | sed 's/ /%20/g')&limit=1")
    
    item_id=$(echo "$search" | jq -r ".[0].$type.ids.trakt")
    
    if [[ -z "$item_id" ]] || [[ "$item_id" == "null" ]]; then
      echo "❌ Could not find: $query"
      exit 1
    fi
  fi
  
  local data="{\"${type}s\": [{\"ids\": {\"trakt\": $item_id}}]}"
  
  local response
  response=$(trakt_api POST "/sync/watchlist" "$data")
  
  local added
  added=$(echo "$response" | jq -r ".added.${type}s")
  
  if [[ "$added" -gt 0 ]]; then
    echo "✅ Added to watchlist"
    echo ""
  else
    echo "⚠️  Already in watchlist"
    echo ""
  fi
}

# Command: collection
cmd_collection() {
  local type="${1:-all}"
  
  local type_path=""
  case "$type" in
    movies) type_path="/movies" ;;
    shows) type_path="/shows" ;;
    all) type_path="" ;;
    *)
      echo "❌ Invalid type. Use: movies, shows, or all"
      exit 1
      ;;
  esac
  
  echo "📚 Collection: $type"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local collection
  collection=$(trakt_api GET "/users/me/collection${type_path}")
  
  if [[ "$collection" == "[]" ]]; then
    echo "  Collection is empty"
    echo ""
    return
  fi
  
  echo "$collection" | jq -r '.[] | 
    if .type == "movie" then
      .movie.title + " (" + (.movie.year | tostring) + ")"
    elif .type == "show" then
      .show.title + " - " + (.seasons | length | tostring) + " seasons"
    else
      "Unknown"
    end'
  
  echo ""
}

# Command: collection-add
cmd_collection_add() {
  local type="${1:-}"
  local query="${2:-}"
  
  if [[ -z "$type" ]] || [[ -z "$query" ]]; then
    echo "Usage: trakt.sh collection-add <movie|show> <title|id>"
    exit 1
  fi
  
  echo "➕ Adding to collection: $query"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  # Check if it's a numeric ID or title
  local item_id=""
  if [[ "$query" =~ ^[0-9]+$ ]]; then
    item_id="$query"
  else
    # Search for the item
    local search
    search=$(trakt_api_public "/search/$type?query=$(echo "$query" | sed 's/ /%20/g')&limit=1")
    
    item_id=$(echo "$search" | jq -r ".[0].$type.ids.trakt")
    
    if [[ -z "$item_id" ]] || [[ "$item_id" == "null" ]]; then
      echo "❌ Could not find: $query"
      exit 1
    fi
  fi
  
  local data="{\"${type}s\": [{\"ids\": {\"trakt\": $item_id}}]}"
  
  local response
  response=$(trakt_api POST "/sync/collection" "$data")
  
  local added
  added=$(echo "$response" | jq -r ".added.${type}s")
  
  if [[ "$added" -gt 0 ]]; then
    echo "✅ Added to collection"
    echo ""
  else
    echo "⚠️  Already in collection"
    echo ""
  fi
}

# Command: ratings
cmd_ratings() {
  local type="${1:-all}"
  local min_rating="${2:-1}"
  
  local type_path=""
  case "$type" in
    movies) type_path="/movies" ;;
    shows) type_path="/shows" ;;
    all) type_path="" ;;
    *)
      echo "❌ Invalid type. Use: movies, shows, or all"
      exit 1
      ;;
  esac
  
  echo "⭐ Your Ratings: $type (>= $min_rating)"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local ratings
  ratings=$(trakt_api GET "/users/me/ratings${type_path}/${min_rating}")
  
  if [[ "$ratings" == "[]" ]]; then
    echo "  No ratings found"
    echo ""
    return
  fi
  
  echo "$ratings" | jq -r '.[] | 
    if .type == "movie" then
      (.rating | tostring) + "/10  " + .movie.title + " (" + (.movie.year | tostring) + ")"
    elif .type == "show" then
      (.rating | tostring) + "/10  " + .show.title + " (" + (.show.year | tostring) + ")"
    else
      "Unknown"
    end' | sort -rn
  
  echo ""
}

# Command: rate
cmd_rate() {
  local type="${1:-}"
  local query="${2:-}"
  local rating="${3:-}"
  
  if [[ -z "$type" ]] || [[ -z "$query" ]] || [[ -z "$rating" ]]; then
    echo "Usage: trakt.sh rate <movie|show> <title|id> <1-10>"
    exit 1
  fi
  
  if [[ ! "$rating" =~ ^[1-9]$|^10$ ]]; then
    echo "❌ Rating must be between 1 and 10"
    exit 1
  fi
  
  echo "⭐ Rating: $query"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  # Check if it's a numeric ID or title
  local item_id=""
  if [[ "$query" =~ ^[0-9]+$ ]]; then
    item_id="$query"
  else
    # Search for the item
    local search
    search=$(trakt_api_public "/search/$type?query=$(echo "$query" | sed 's/ /%20/g')&limit=1")
    
    item_id=$(echo "$search" | jq -r ".[0].$type.ids.trakt")
    
    if [[ -z "$item_id" ]] || [[ "$item_id" == "null" ]]; then
      echo "❌ Could not find: $query"
      exit 1
    fi
  fi
  
  local data="{\"${type}s\": [{\"ids\": {\"trakt\": $item_id}, \"rating\": $rating}]}"
  
  local response
  response=$(trakt_api POST "/sync/ratings" "$data")
  
  local added
  added=$(echo "$response" | jq -r ".added.${type}s")
  
  if [[ "$added" -gt 0 ]]; then
    echo "✅ Rated $rating/10"
    echo ""
  else
    echo "⚠️  Rating may have already existed (updated)"
    echo ""
  fi
}

# Command: recommendations
cmd_recommendations() {
  local type="${1:-movies}"
  
  if [[ "$type" != "movies" ]] && [[ "$type" != "shows" ]]; then
    echo "❌ Invalid type. Use: movies or shows"
    exit 1
  fi
  
  echo "💡 Personalized Recommendations: $type"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local recs
  recs=$(trakt_api GET "/recommendations/$type?limit=20")
  
  if [[ "$recs" == "[]" ]]; then
    echo "  No recommendations available"
    echo "  (Rate more content to get recommendations)"
    echo ""
    return
  fi
  
  echo "$recs" | jq -r '.[] | .title + " (" + (.year | tostring) + ")"'
  
  echo ""
}

# Command: trending
cmd_trending() {
  local type="${1:-movies}"
  
  if [[ "$type" != "movies" ]] && [[ "$type" != "shows" ]]; then
    echo "❌ Invalid type. Use: movies or shows"
    exit 1
  fi
  
  echo "🔥 Trending: $type"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local trending
  trending=$(trakt_api_public "/$type/trending?limit=20")
  
  echo "$trending" | jq -r '.[] | 
    if .movie then
      .movie.title + " (" + (.movie.year | tostring) + ") - " + (.watchers | tostring) + " watchers"
    elif .show then
      .show.title + " (" + (.show.year | tostring) + ") - " + (.watchers | tostring) + " watchers"
    else
      "Unknown"
    end'
  
  echo ""
}

# Command: popular
cmd_popular() {
  local type="${1:-movies}"
  
  if [[ "$type" != "movies" ]] && [[ "$type" != "shows" ]]; then
    echo "❌ Invalid type. Use: movies or shows"
    exit 1
  fi
  
  echo "📈 Most Popular: $type"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local popular
  popular=$(trakt_api_public "/$type/popular?limit=20")
  
  echo "$popular" | jq -r '.[] | .title + " (" + (.year | tostring) + ")"'
  
  echo ""
}

# Command: calendar
cmd_calendar() {
  local type="${1:-all}"
  local days="${2:-7}"
  
  local today
  today=$(date -u +"%Y-%m-%d")
  
  echo "📅 Upcoming Releases: $type (next $days days)"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  if [[ "$type" == "movies" ]] || [[ "$type" == "all" ]]; then
    echo "Movies:"
    local movies
    movies=$(trakt_api GET "/calendars/my/movies/$today/$days")
    
    if [[ "$movies" == "[]" ]]; then
      echo "  No movie releases"
    else
      echo "$movies" | jq -r '.[] | .released + "  " + .movie.title + " (" + (.movie.year | tostring) + ")"'
    fi
    echo ""
  fi
  
  if [[ "$type" == "shows" ]] || [[ "$type" == "all" ]]; then
    echo "TV Shows:"
    local shows
    shows=$(trakt_api GET "/calendars/my/shows/$today/$days")
    
    if [[ "$shows" == "[]" ]]; then
      echo "  No show releases"
    else
      echo "$shows" | jq -r '.[] | 
        .first_aired + "  " + .show.title + " - S" + (.episode.season | tostring) + "E" + (.episode.number | tostring) + " - " + .episode.title'
    fi
    echo ""
  fi
}

# Command: lists
cmd_lists() {
  echo "📋 Your Custom Lists"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local lists
  lists=$(trakt_api GET "/users/me/lists")
  
  if [[ "$lists" == "[]" ]]; then
    echo "  No custom lists"
    echo ""
    return
  fi
  
  echo "$lists" | jq -r '.[] | .name + " (" + (.item_count | tostring) + " items) - " + .ids.slug'
  
  echo ""
}

# Command: list-items
cmd_list_items() {
  local slug="${1:-}"
  
  if [[ -z "$slug" ]]; then
    echo "Usage: trakt.sh list-items <list-slug>"
    echo ""
    echo "Get slug from: trakt.sh lists"
    exit 1
  fi
  
  echo "📋 List Items: $slug"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local items
  items=$(trakt_api GET "/users/me/lists/$slug/items")
  
  if [[ "$items" == "[]" ]]; then
    echo "  List is empty"
    echo ""
    return
  fi
  
  echo "$items" | jq -r '.[] | 
    if .type == "movie" then
      .movie.title + " (" + (.movie.year | tostring) + ")"
    elif .type == "show" then
      .show.title + " (" + (.show.year | tostring) + ")"
    else
      "Unknown"
    end'
  
  echo ""
}

# Command: search
cmd_search() {
  local query="${1:-}"
  local type="${2:-all}"
  
  if [[ -z "$query" ]]; then
    echo "Usage: trakt.sh search <query> [type]"
    echo "Types: movie, show, all"
    exit 1
  fi
  
  local type_param=""
  if [[ "$type" != "all" ]]; then
    type_param="&type=$type"
  fi
  
  echo "🔍 Search Results: $query"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local results
  results=$(trakt_api_public "/search/$type?query=$(echo "$query" | sed 's/ /%20/g')&limit=20${type_param}")
  
  if [[ "$results" == "[]" ]]; then
    echo "  No results found"
    echo ""
    return
  fi
  
  echo "$results" | jq -r '.[] | 
    if .movie then
      "[MOVIE] " + .movie.title + " (" + (.movie.year | tostring) + ") - ID: " + (.movie.ids.trakt | tostring)
    elif .show then
      "[SHOW]  " + .show.title + " (" + (.show.year | tostring) + ") - ID: " + (.show.ids.trakt | tostring)
    else
      "Unknown"
    end'
  
  echo ""
}

# Command: sync-history (import/export)
cmd_sync_history() {
  local action="${1:-export}"
  local file="${2:-trakt_history.json}"
  
  if [[ "$action" == "export" ]]; then
    echo "📤 Exporting watch history to: $file"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    
    local history
    history=$(trakt_api GET "/users/me/history?limit=10000")
    
    echo "$history" > "$file"
    
    local count
    count=$(echo "$history" | jq 'length')
    
    echo "✅ Exported $count items to: $file"
    echo ""
    
  elif [[ "$action" == "import" ]]; then
    echo "📥 Importing watch history from: $file"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    
    if [[ ! -f "$file" ]]; then
      echo "❌ File not found: $file"
      exit 1
    fi
    
    local history
    history=$(cat "$file")
    
    # Transform to sync format
    local movies
    movies=$(echo "$history" | jq '[.[] | select(.type == "movie") | {ids: .movie.ids, watched_at: .watched_at}]')
    local episodes
    episodes=$(echo "$history" | jq '[.[] | select(.type == "episode") | {ids: .episode.ids, watched_at: .watched_at}]')
    
    local data
    data=$(jq -n --argjson movies "$movies" --argjson episodes "$episodes" '{movies: $movies, episodes: $episodes}')
    
    local response
    response=$(trakt_api POST "/sync/history" "$data")
    
    local added_movies
    added_movies=$(echo "$response" | jq -r '.added.movies')
    local added_episodes
    added_episodes=$(echo "$response" | jq -r '.added.episodes')
    
    echo "✅ Imported:"
    echo "  Movies: $added_movies"
    echo "  Episodes: $added_episodes"
    echo ""
  else
    echo "❌ Invalid action. Use: export or import"
    exit 1
  fi
}

# Command: sync-plex
cmd_sync_plex() {
  echo "🔄 Syncing Plex History to Trakt"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  # Check for Tautulli
  if [[ -z "${TAUTULLI_KEY:-}" ]] || [[ -z "${CLAWARR_HOST:-}" ]]; then
    echo "❌ Tautulli not configured"
    echo "Set: TAUTULLI_KEY and CLAWARR_HOST"
    exit 1
  fi
  
  echo "Fetching Plex watch history..."
  
  # Get watch history from Tautulli
  local tautulli_history
  tautulli_history=$(curl -sf "http://${CLAWARR_HOST}:8181/api/v2?apikey=${TAUTULLI_KEY}&cmd=get_history&length=500")
  
  if [[ -z "$tautulli_history" ]]; then
    echo "❌ Failed to fetch Tautulli history"
    exit 1
  fi
  
  local total_items
  total_items=$(echo "$tautulli_history" | jq -r '.response.data.recordsFiltered')
  
  echo "Found $total_items items in Plex history"
  echo ""
  echo "Processing and syncing to Trakt..."
  echo "(This may take a while for large libraries)"
  echo ""
  
  # Transform Tautulli data to Trakt format
  # Note: This is a simplified version - production would need better matching
  local movies='[]'
  local episodes='[]'
  
  echo "$tautulli_history" | jq -r '.response.data.data[] | 
    select(.watched_status == 1) | 
    {
      title: .full_title,
      year: .year,
      type: (if .media_type == "movie" then "movie" elif .media_type == "episode" then "episode" else "unknown" end),
      watched_at: (.date | tonumber | todate)
    }' | while IFS= read -r line; do
    
    local item_type
    item_type=$(echo "$line" | jq -r '.type')
    
    if [[ "$item_type" == "movie" ]]; then
      local title
      title=$(echo "$line" | jq -r '.title')
      local year
      year=$(echo "$line" | jq -r '.year')
      
      # Search Trakt for this movie
      local search
      search=$(trakt_api_public "/search/movie?query=$(echo "$title" | sed 's/ /%20/g')&year=$year&limit=1")
      
      local trakt_id
      trakt_id=$(echo "$search" | jq -r '.[0].movie.ids.trakt')
      
      if [[ -n "$trakt_id" ]] && [[ "$trakt_id" != "null" ]]; then
        movies=$(echo "$movies" | jq --argjson item "{\"ids\": {\"trakt\": $trakt_id}}" '. + [$item]')
      fi
    fi
    
    # Rate limiting
    sleep 0.5
  done
  
  # Sync to Trakt
  if [[ "$movies" != "[]" ]]; then
    local movie_count
    movie_count=$(echo "$movies" | jq 'length')
    
    echo "Syncing $movie_count movies to Trakt..."
    
    local data
    data=$(jq -n --argjson movies "$movies" '{movies: $movies}')
    
    local response
    response=$(trakt_api POST "/sync/history" "$data")
    
    local added
    added=$(echo "$response" | jq -r '.added.movies')
    
    echo "✅ Added $added movies to Trakt history"
  else
    echo "⚠️  No movies to sync"
  fi
  
  echo ""
  echo "Note: Episode syncing requires more complex matching and is not yet implemented"
  echo ""
}

# Helper: Find traktarr executable
find_traktarr() {
  # Check common locations
  if command -v traktarr &> /dev/null; then
    echo "traktarr"
    return 0
  elif [[ -f "$HOME/.local/bin/traktarr" ]]; then
    echo "$HOME/.local/bin/traktarr"
    return 0
  elif [[ -f "/usr/local/bin/traktarr" ]]; then
    echo "/usr/local/bin/traktarr"
    return 0
  fi
  return 1
}

# Helper: Find retraktarr executable
find_retraktarr() {
  # Check common locations
  if command -v retraktarr &> /dev/null; then
    echo "retraktarr"
    return 0
  elif [[ -f "$HOME/.local/bin/retraktarr" ]]; then
    echo "$HOME/.local/bin/retraktarr"
    return 0
  elif [[ -f "/usr/local/bin/retraktarr" ]]; then
    echo "/usr/local/bin/retraktarr"
    return 0
  fi
  return 1
}

# Helper: Get traktarr config path
get_traktarr_config() {
  local config_paths=(
    "$HOME/.config/traktarr/config.json"
    "$HOME/.traktarr/config.json"
    "/config/traktarr/config.json"
  )
  
  for path in "${config_paths[@]}"; do
    if [[ -f "$path" ]]; then
      echo "$path"
      return 0
    fi
  done
  
  # Return default path
  echo "$HOME/.config/traktarr/config.json"
  return 1
}

# Helper: Get retraktarr config path
get_retraktarr_config() {
  local config_paths=(
    "$HOME/.config/retraktarr/config.json"
    "$HOME/.retraktarr/config.json"
    "/config/retraktarr/config.json"
  )
  
  for path in "${config_paths[@]}"; do
    if [[ -f "$path" ]]; then
      echo "$path"
      return 0
    fi
  done
  
  # Return default path
  echo "$HOME/.config/retraktarr/config.json"
  return 1
}

# Command: traktarr-status
cmd_traktarr_status() {
  echo "🔍 Traktarr Status"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local traktarr_bin=""
  if traktarr_bin=$(find_traktarr); then
    echo "✅ Traktarr found: $traktarr_bin"
    
    # Get version
    if [[ -x "$traktarr_bin" ]]; then
      echo ""
      "$traktarr_bin" --version 2>/dev/null || echo "   (version unknown)"
    fi
  else
    echo "❌ Traktarr not found"
    echo ""
    echo "Install with: pip install traktarr"
    echo "Or: git clone https://github.com/l3uddz/traktarr && cd traktarr && pip install -r requirements.txt"
    echo ""
    return 1
  fi
  
  echo ""
  
  # Check config
  local config_file
  config_file=$(get_traktarr_config)
  
  if [[ -f "$config_file" ]]; then
    echo "✅ Config found: $config_file"
    echo ""
    
    # Show config summary
    echo "Configuration:"
    
    if command -v jq &> /dev/null; then
      local trakt_client
      trakt_client=$(jq -r '.trakt.client_id // "not set"' "$config_file" 2>/dev/null)
      local radarr_url
      radarr_url=$(jq -r '.radarr.url // "not set"' "$config_file" 2>/dev/null)
      local sonarr_url
      sonarr_url=$(jq -r '.sonarr.url // "not set"' "$config_file" 2>/dev/null)
      
      echo "  Trakt Client ID: ${trakt_client:0:10}..."
      echo "  Radarr URL: $radarr_url"
      echo "  Sonarr URL: $sonarr_url"
    else
      echo "  (jq not available for parsing)"
    fi
  else
    echo "⚠️  Config not found: $config_file"
    echo ""
    echo "Run: trakt.sh traktarr-config"
    echo "Or manually create config"
  fi
  
  echo ""
}

# Command: traktarr-add
cmd_traktarr_add() {
  local type="${1:-}"
  local list="${2:-anticipated}"
  local limit="${3:-10}"
  
  if [[ -z "$type" ]]; then
    echo "Usage: trakt.sh traktarr-add <movies|shows> [list] [limit]"
    echo ""
    echo "Lists: anticipated, trending, popular, boxoffice, watched, played"
    echo "       Or custom list slug from Trakt"
    exit 1
  fi
  
  if [[ "$type" != "movies" ]] && [[ "$type" != "shows" ]]; then
    echo "❌ Type must be 'movies' or 'shows'"
    exit 1
  fi
  
  echo "➕ Adding from Trakt to $(echo "$type" | sed 's/s$//')arr"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local traktarr_bin=""
  if ! traktarr_bin=$(find_traktarr); then
    echo "❌ Traktarr not installed"
    echo "Run: trakt.sh traktarr-status"
    exit 1
  fi
  
  echo "Source: $list"
  echo "Type: $type"
  echo "Limit: $limit"
  echo ""
  
  # Build traktarr command
  local cmd="$traktarr_bin --add-limit=$limit"
  
  if [[ "$type" == "movies" ]]; then
    cmd="$cmd movies"
  else
    cmd="$cmd shows"
  fi
  
  # Add list type
  case "$list" in
    anticipated|trending|popular|boxoffice|watched|played)
      cmd="$cmd -t $list"
      ;;
    *)
      # Assume custom list
      cmd="$cmd -l $list"
      ;;
  esac
  
  echo "Running: $cmd"
  echo ""
  
  # Execute
  if $cmd; then
    echo ""
    echo "✅ Traktarr add complete"
  else
    echo ""
    echo "❌ Traktarr failed (check config and logs)"
    exit 1
  fi
  
  echo ""
}

# Command: traktarr-config
cmd_traktarr_config() {
  echo "⚙️  Traktarr Configuration"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local config_file
  config_file=$(get_traktarr_config)
  
  if [[ -f "$config_file" ]]; then
    echo "Config file: $config_file"
    echo ""
    
    # Show current config
    if command -v jq &> /dev/null; then
      echo "Current configuration:"
      jq '.' "$config_file" 2>/dev/null || cat "$config_file"
    else
      cat "$config_file"
    fi
    
    echo ""
    echo "To edit: $EDITOR $config_file"
  else
    echo "Config file not found: $config_file"
    echo ""
    echo "Create configuration? (y/n)"
    read -r create
    
    if [[ "$create" != "y" ]]; then
      echo "Cancelled"
      exit 0
    fi
    
    echo ""
    echo "Creating traktarr config..."
    
    mkdir -p "$(dirname "$config_file")"
    
    # Get required values
    echo -n "Radarr URL (http://HOST:7878): "
    read -r radarr_url
    radarr_url="${radarr_url:-http://${CLAWARR_HOST:-localhost}:7878}"
    
    echo -n "Radarr API Key: "
    read -r radarr_key
    radarr_key="${radarr_key:-${RADARR_KEY:-}}"
    
    echo -n "Sonarr URL (http://HOST:8989): "
    read -r sonarr_url
    sonarr_url="${sonarr_url:-http://${CLAWARR_HOST:-localhost}:8989}"
    
    echo -n "Sonarr API Key: "
    read -r sonarr_key
    sonarr_key="${sonarr_key:-${SONARR_KEY:-}}"
    
    # Create config
    cat > "$config_file" <<EOF
{
  "core": {
    "debug": false
  },
  "trakt": {
    "client_id": "$CLIENT_ID",
    "client_secret": "$CLIENT_SECRET"
  },
  "radarr": {
    "url": "$radarr_url",
    "api_key": "$radarr_key",
    "root_folder": "/movies",
    "quality_profile": "HD-1080p",
    "minimum_availability": "released"
  },
  "sonarr": {
    "url": "$sonarr_url",
    "api_key": "$sonarr_key",
    "root_folder": "/tv",
    "quality_profile": "HD-1080p",
    "language_profile": "English"
  },
  "filters": {
    "movies": {
      "allowed_countries": ["us", "gb", "ca"],
      "allowed_languages": ["en"],
      "blacklisted_genres": ["anime"],
      "blacklisted_min_year": 1990,
      "rating_limit": 5.0
    },
    "shows": {
      "allowed_countries": ["us", "gb", "ca"],
      "allowed_languages": ["en"],
      "blacklisted_genres": ["anime"],
      "blacklisted_networks": [],
      "rating_limit": 5.0
    }
  },
  "automatic": {
    "movies": {
      "anticipated": 10,
      "trending": 5,
      "popular": 5
    },
    "shows": {
      "anticipated": 10,
      "trending": 5,
      "popular": 5
    }
  }
}
EOF
    
    echo ""
    echo "✅ Config created: $config_file"
    echo ""
    echo "Edit config: $EDITOR $config_file"
    echo "Test with: trakt.sh traktarr-status"
  fi
  
  echo ""
}

# Command: retraktarr-status
cmd_retraktarr_status() {
  echo "🔍 Retraktarr Status"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local retraktarr_bin=""
  if retraktarr_bin=$(find_retraktarr); then
    echo "✅ Retraktarr found: $retraktarr_bin"
    
    # Get version
    if [[ -x "$retraktarr_bin" ]]; then
      echo ""
      "$retraktarr_bin" --version 2>/dev/null || echo "   (version unknown)"
    fi
  else
    echo "❌ Retraktarr not found"
    echo ""
    echo "Install with: pip install retraktarr"
    echo "Or: git clone https://github.com/l3uddz/retraktarr && cd retraktarr && pip install -r requirements.txt"
    echo ""
    return 1
  fi
  
  echo ""
  
  # Check config
  local config_file
  config_file=$(get_retraktarr_config)
  
  if [[ -f "$config_file" ]]; then
    echo "✅ Config found: $config_file"
    echo ""
    
    # Show config summary
    echo "Configuration:"
    
    if command -v jq &> /dev/null; then
      local trakt_client
      trakt_client=$(jq -r '.trakt.client_id // "not set"' "$config_file" 2>/dev/null)
      local radarr_url
      radarr_url=$(jq -r '.radarr.url // "not set"' "$config_file" 2>/dev/null)
      local sonarr_url
      sonarr_url=$(jq -r '.sonarr.url // "not set"' "$config_file" 2>/dev/null)
      
      echo "  Trakt Client ID: ${trakt_client:0:10}..."
      echo "  Radarr URL: $radarr_url"
      echo "  Sonarr URL: $sonarr_url"
    else
      echo "  (jq not available for parsing)"
    fi
  else
    echo "⚠️  Config not found: $config_file"
    echo ""
    echo "Run: trakt.sh retraktarr-config"
    echo "Or manually create config"
  fi
  
  echo ""
}

# Command: retraktarr-sync
cmd_retraktarr_sync() {
  local type="${1:-all}"
  
  if [[ "$type" != "movies" ]] && [[ "$type" != "shows" ]] && [[ "$type" != "all" ]]; then
    echo "Usage: trakt.sh retraktarr-sync [movies|shows|all]"
    exit 1
  fi
  
  echo "🔄 Syncing Library to Trakt"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local retraktarr_bin=""
  if ! retraktarr_bin=$(find_retraktarr); then
    echo "❌ Retraktarr not installed"
    echo "Run: trakt.sh retraktarr-status"
    exit 1
  fi
  
  echo "Syncing: $type"
  echo ""
  
  # Build retraktarr command
  local cmd="$retraktarr_bin sync"
  
  case "$type" in
    movies)
      cmd="$cmd --movies"
      ;;
    shows)
      cmd="$cmd --shows"
      ;;
    all)
      # Default is all
      ;;
  esac
  
  echo "Running: $cmd"
  echo ""
  
  # Execute
  if $cmd; then
    echo ""
    echo "✅ Retraktarr sync complete"
    echo ""
    echo "Your library is now synced to Trakt lists:"
    echo "  • Movies: https://trakt.tv/users/me/lists/radarr-library"
    echo "  • Shows: https://trakt.tv/users/me/lists/sonarr-library"
  else
    echo ""
    echo "❌ Retraktarr failed (check config and logs)"
    exit 1
  fi
  
  echo ""
}

# Command: retraktarr-config
cmd_retraktarr_config() {
  echo "⚙️  Retraktarr Configuration"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  local config_file
  config_file=$(get_retraktarr_config)
  
  if [[ -f "$config_file" ]]; then
    echo "Config file: $config_file"
    echo ""
    
    # Show current config
    if command -v jq &> /dev/null; then
      echo "Current configuration:"
      jq '.' "$config_file" 2>/dev/null || cat "$config_file"
    else
      cat "$config_file"
    fi
    
    echo ""
    echo "To edit: $EDITOR $config_file"
  else
    echo "Config file not found: $config_file"
    echo ""
    echo "Create configuration? (y/n)"
    read -r create
    
    if [[ "$create" != "y" ]]; then
      echo "Cancelled"
      exit 0
    fi
    
    echo ""
    echo "Creating retraktarr config..."
    
    mkdir -p "$(dirname "$config_file")"
    
    # Get required values
    echo -n "Radarr URL (http://HOST:7878): "
    read -r radarr_url
    radarr_url="${radarr_url:-http://${CLAWARR_HOST:-localhost}:7878}"
    
    echo -n "Radarr API Key: "
    read -r radarr_key
    radarr_key="${radarr_key:-${RADARR_KEY:-}}"
    
    echo -n "Sonarr URL (http://HOST:8989): "
    read -r sonarr_url
    sonarr_url="${sonarr_url:-http://${CLAWARR_HOST:-localhost}:8989}"
    
    echo -n "Sonarr API Key: "
    read -r sonarr_key
    sonarr_key="${sonarr_key:-${SONARR_KEY:-}}"
    
    # Create config
    cat > "$config_file" <<EOF
{
  "core": {
    "debug": false
  },
  "trakt": {
    "client_id": "$CLIENT_ID",
    "client_secret": "$CLIENT_SECRET"
  },
  "radarr": {
    "url": "$radarr_url",
    "api_key": "$radarr_key",
    "list_name": "radarr-library",
    "list_privacy": "private"
  },
  "sonarr": {
    "url": "$sonarr_url",
    "api_key": "$sonarr_key",
    "list_name": "sonarr-library",
    "list_privacy": "private"
  },
  "sync": {
    "interval_hours": 24,
    "remove_from_trakt": false
  }
}
EOF
    
    echo ""
    echo "✅ Config created: $config_file"
    echo ""
    echo "Edit config: $EDITOR $config_file"
    echo "Test with: trakt.sh retraktarr-status"
  fi
  
  echo ""
}

# Main command router
COMMAND="${1:-help}"

case "$COMMAND" in
  auth)                cmd_auth ;;
  auth-status)         cmd_auth_status ;;
  profile)             cmd_profile "${2:-me}" ;;
  stats)               cmd_stats "${2:-me}" ;;
  watching)            cmd_watching ;;
  history)             cmd_history "${2:-all}" "${3:-20}" ;;
  scrobble)            cmd_scrobble "${2:-}" "${3:-}" "${4:-}" "${5:-0}" ;;
  checkin)             cmd_checkin "${2:-}" "${3:-}" ;;
  watchlist)           cmd_watchlist "${2:-all}" ;;
  watchlist-add)       cmd_watchlist_add "${2:-}" "${3:-}" ;;
  collection)          cmd_collection "${2:-all}" ;;
  collection-add)      cmd_collection_add "${2:-}" "${3:-}" ;;
  ratings)             cmd_ratings "${2:-all}" "${3:-1}" ;;
  rate)                cmd_rate "${2:-}" "${3:-}" "${4:-}" ;;
  recommendations)     cmd_recommendations "${2:-movies}" ;;
  trending)            cmd_trending "${2:-movies}" ;;
  popular)             cmd_popular "${2:-movies}" ;;
  calendar)            cmd_calendar "${2:-all}" "${3:-7}" ;;
  lists)               cmd_lists ;;
  list-items)          cmd_list_items "${2:-}" ;;
  search)              cmd_search "${2:-}" "${3:-all}" ;;
  sync-history)        cmd_sync_history "${2:-export}" "${3:-trakt_history.json}" ;;
  sync-plex)           cmd_sync_plex ;;
  traktarr-status)     cmd_traktarr_status ;;
  traktarr-add)        cmd_traktarr_add "${2:-}" "${3:-anticipated}" "${4:-10}" ;;
  traktarr-config)     cmd_traktarr_config ;;
  retraktarr-status)   cmd_retraktarr_status ;;
  retraktarr-sync)     cmd_retraktarr_sync "${2:-all}" ;;
  retraktarr-config)   cmd_retraktarr_config ;;
  help|--help|-h)      show_help ;;
  *)
    echo "❌ Unknown command: $COMMAND"
    echo "Run '$0 help' for usage"
    exit 1
    ;;
esac
```

### scripts/unpackerr.sh

```shell
#!/usr/bin/env bash
# unpackerr.sh - Unpackerr archive extraction monitoring
# Usage: unpackerr.sh <command> [args...]
# Requires: Docker access to unpackerr container or SSH

set -euo pipefail

DOCKER_HOST_SSH="${UNPACKERR_SSH:-}"
DOCKER_CMD="${UNPACKERR_DOCKER_CMD:-docker}"
CONTAINER="${UNPACKERR_CONTAINER:-unpackerr}"

docker_exec() {
  if [[ -n "$DOCKER_HOST_SSH" ]]; then
    ssh "$DOCKER_HOST_SSH" "${DOCKER_CMD} $*" 2>&1
  else
    ${DOCKER_CMD} "$@" 2>&1
  fi
}

cmd_status() {
  echo "📦 Unpackerr Status"
  echo ""

  local state
  state=$(docker_exec inspect --format '{{.State.Status}}' "$CONTAINER" 2>/dev/null || echo "not_found")

  if [[ "$state" == "not_found" ]]; then
    echo "  ❌ Container '${CONTAINER}' not found"
    return
  fi

  echo "  Container: ${CONTAINER} (${state})"
  local uptime
  uptime=$(docker_exec inspect --format '{{.State.StartedAt}}' "$CONTAINER" 2>/dev/null)
  echo "  Started: ${uptime}"

  # Check configured services from env
  local env_vars
  env_vars=$(docker_exec inspect --format '{{range .Config.Env}}{{println .}}{{end}}' "$CONTAINER" 2>/dev/null)

  echo ""
  echo "  Configured services:"
  echo "$env_vars" | grep -E "^UN_(SONARR|RADARR|LIDARR|READARR)" | while read -r line; do
    local key val
    key=$(echo "$line" | cut -d= -f1)
    val=$(echo "$line" | cut -d= -f2-)
    # Don't print API keys
    if echo "$key" | grep -q "API_KEY"; then
      echo "    ${key}=****"
    else
      echo "    ${key}=${val}"
    fi
  done

  # Recent extraction activity
  echo ""
  echo "  Recent activity:"
  docker_exec logs --tail 10 "$CONTAINER" 2>&1 | grep -iE "extract|unpack|complete|error|queue" | tail -5 | while read -r line; do
    echo "    ${line}"
  done
}

cmd_activity() {
  echo "📦 Unpackerr Extraction Activity"
  echo ""
  docker_exec logs --tail 50 "$CONTAINER" 2>&1 | grep -iE "extract|unpack|complete|import|queue|waiting" | tail -20
}

cmd_errors() {
  echo "❌ Unpackerr Errors"
  echo ""
  local errors
  errors=$(docker_exec logs --tail 200 "$CONTAINER" 2>&1 | grep -iE "error|fail|warn" | tail -20)
  if [[ -z "$errors" ]]; then
    echo "  No recent errors"
  else
    echo "$errors"
  fi
}

cmd_logs() {
  local count="${1:-50}"
  echo "📋 Unpackerr Logs (last ${count} lines)"
  echo ""
  docker_exec logs --tail "$count" "$CONTAINER" 2>&1
}

cmd_config() {
  echo "⚙️ Unpackerr Configuration"
  echo ""
  echo "  Unpackerr is configured via environment variables."
  echo "  Current config:"
  echo ""
  local env_vars
  env_vars=$(docker_exec inspect --format '{{range .Config.Env}}{{println .}}{{end}}' "$CONTAINER" 2>/dev/null)
  echo "$env_vars" | grep "^UN_" | while read -r line; do
    local key val
    key=$(echo "$line" | cut -d= -f1)
    val=$(echo "$line" | cut -d= -f2-)
    if echo "$key" | grep -q "API_KEY\|PASSWORD\|SECRET"; then
      echo "  ${key}=****"
    else
      echo "  ${key}=${val}"
    fi
  done
}

cmd_restart() {
  echo "🔄 Restarting Unpackerr..."
  docker_exec restart "$CONTAINER" 2>&1
  echo "✅ Restarted"
}

usage() {
  cat <<EOF
Usage: unpackerr.sh <command> [args...]

Commands:
  status                Check Unpackerr status & config
  activity              Recent extraction activity
  errors                Recent errors/warnings
  config                Show configuration (env vars)
  logs [count]          View recent logs
  restart               Restart container

Environment:
  UNPACKERR_SSH         SSH host for remote Docker
  UNPACKERR_DOCKER_CMD  Docker command (default: docker)
  UNPACKERR_CONTAINER   Container name (default: unpackerr)

Unpackerr auto-extracts archives from download clients for *arr apps.
No manual intervention needed — it monitors Sonarr/Radarr queues.
EOF
}

case "${1:-}" in
  status) cmd_status ;;
  activity) cmd_activity ;;
  errors) cmd_errors ;;
  config) cmd_config ;;
  logs) shift; cmd_logs "${1:-50}" ;;
  restart) cmd_restart ;;
  *) usage ;;
esac
```

### ui/index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>ClawARR Suite — Setup</title>
    <style>
      :root {
        color-scheme: dark;
        --bg: #0d1117; --surface: #161b22; --border: #30363d;
        --text: #e6edf3; --muted: #8b949e; --accent: #58a6ff;
        --green: #3fb950; --red: #f85149; --yellow: #d29922; --orange: #db6d28;
        font-family: ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial;
      }
      * { box-sizing: border-box; }
      body { margin: 0; padding: 24px; background: var(--bg); color: var(--text); max-width: 1080px; margin: 0 auto; }
      h1 { margin: 0 0 4px; font-size: 1.6rem; }
      h1 span { color: var(--accent); }
      .subtitle { color: var(--muted); margin: 0 0 20px; font-size: 0.9rem; }
      .card { background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 20px; margin: 16px 0; }
      .card h2 { margin: 0 0 8px; font-size: 1.1rem; display: flex; align-items: center; gap: 8px; }
      .card h2 .num { background: var(--accent); color: var(--bg); width: 24px; height: 24px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; font-size: 0.75rem; font-weight: 700; }
      .card p.desc { color: var(--muted); margin: 0 0 14px; font-size: 0.85rem; }
      .row { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }
      input, select, button { font: inherit; font-size: 0.9rem; padding: 8px 14px; border-radius: 8px; border: 1px solid var(--border); background: var(--bg); color: var(--text); }
      input:focus, select:focus { outline: none; border-color: var(--accent); }
      input[type=text] { min-width: 280px; }
      input[type=text].host-input { min-width: 220px; }
      button { cursor: pointer; background: var(--accent); color: var(--bg); border: none; font-weight: 600; transition: opacity 0.15s; }
      button:hover { opacity: 0.85; }
      button:disabled { opacity: 0.4; cursor: not-allowed; }
      button.secondary { background: var(--border); color: var(--text); }
      button.danger { background: var(--red); }
      button.small { padding: 4px 10px; font-size: 0.8rem; }
      table { width: 100%; border-collapse: collapse; margin-top: 12px; }
      thead th { text-align: left; color: var(--muted); font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.04em; padding: 6px 10px; border-bottom: 1px solid var(--border); }
      tbody td { padding: 10px; border-bottom: 1px solid var(--border); font-size: 0.9rem; }
      tbody tr:last-child td { border-bottom: none; }
      code { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 0.85em; background: rgba(110,118,129,0.15); padding: 2px 6px; border-radius: 4px; }
      .badge { display: inline-block; padding: 2px 8px; border-radius: 10px; font-size: 0.75rem; font-weight: 600; }
      .badge.ok { background: rgba(63,185,80,0.15); color: var(--green); }
      .badge.fail { background: rgba(248,81,73,0.15); color: var(--red); }
      .badge.warn { background: rgba(210,153,34,0.15); color: var(--yellow); }
      .badge.saved { background: rgba(88,166,255,0.15); color: var(--accent); }
      .badge.companion { background: rgba(219,109,40,0.15); color: var(--orange); }
      .empty { color: var(--muted); font-style: italic; padding: 16px 0; text-align: center; }
      .status-msg { margin-top: 10px; font-size: 0.85rem; color: var(--muted); }
      .key-grid { display: grid; grid-template-columns: 1fr; gap: 6px; margin-top: 10px; }
      .key-row { display: flex; align-items: center; gap: 10px; padding: 6px 10px; background: var(--bg); border-radius: 8px; font-size: 0.85rem; }
      .key-row .app-name { min-width: 90px; font-weight: 600; }
      .key-row .key-mask { color: var(--muted); flex: 1; font-family: monospace; }
      .key-row button { padding: 2px 8px; font-size: 0.75rem; }
      .timestamp { font-size: 0.75rem; color: var(--muted); }
      textarea { width: 100%; min-height: 180px; font: inherit; font-family: monospace; font-size: 0.82rem; padding: 12px; border-radius: 8px; border: 1px solid var(--border); background: var(--bg); color: var(--text); resize: vertical; }
      .header-row { display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px; }
      .stats { display: flex; gap: 16px; }
      .stat { text-align: center; }
      .stat .val { font-size: 1.4rem; font-weight: 700; color: var(--accent); }
      .stat .lbl { font-size: 0.7rem; color: var(--muted); text-transform: uppercase; }
      .progress-bar { width: 100%; height: 4px; background: var(--border); border-radius: 2px; margin-top: 10px; overflow: hidden; display: none; }
      .progress-bar.active { display: block; }
      .progress-fill { height: 100%; background: var(--accent); border-radius: 2px; transition: width 0.3s ease; width: 0%; }
      .scan-live { margin-top: 8px; font-size: 0.82rem; color: var(--muted); max-height: 60px; overflow-y: auto; }
      .scan-live .found { color: var(--green); }
      .host-grid { display: flex; flex-wrap: wrap; gap: 4px; margin-top: 8px; }
      .host-chip { font-size: 0.75rem; padding: 2px 8px; border-radius: 6px; background: rgba(88,166,255,0.1); color: var(--accent); border: 1px solid rgba(88,166,255,0.2); }
      .host-chip.active { background: rgba(63,185,80,0.15); color: var(--green); border-color: rgba(63,185,80,0.3); }
    </style>
  </head>
  <body>
    <div class="header-row">
      <div>
        <h1>🎬 Claw<span>ARR</span> Suite</h1>
        <p class="subtitle">Media stack setup & management console</p>
      </div>
      <div class="stats" id="headerStats"></div>
    </div>

    <!-- DISCOVER -->
    <div class="card">
      <h2><span class="num">1</span> Autodiscover Services</h2>
      <p class="desc">Scans your local network for media services. Leave blank to auto-detect, or enter a specific IP/hostname.</p>
      <div class="row">
        <input type="text" id="hostInput" class="host-input" placeholder="(optional) IP or hostname" />
        <button id="discoverBtn">🔍 Scan Network</button>
        <button id="clearDiscoverBtn" class="secondary small">Clear</button>
      </div>
      <div class="progress-bar" id="progressBar"><div class="progress-fill" id="progressFill"></div></div>
      <div id="scanLive" class="scan-live"></div>
      <div id="discoverOut" class="status-msg"></div>
      <div id="hostsFound" class="host-grid"></div>
      <table id="discoverTable" style="display:none">
        <thead><tr><th>Service</th><th>Host</th><th>URL</th><th>Status</th><th>Version</th><th>Type</th></tr></thead>
        <tbody id="discoverTbody"></tbody>
      </table>
      <div id="discoverEmpty" class="empty" style="display:none">No services found yet. Click "Scan Network" to search your LAN.</div>
    </div>

    <!-- API KEYS -->
    <div class="card">
      <h2><span class="num">2</span> API Keys</h2>
      <p class="desc">Store API keys for each service. Keys are saved in your browser (localStorage) and masked for safety.</p>
      <div class="row">
        <select id="appSel"></select>
        <input id="apiKeyInput" type="text" placeholder="Paste API key" />
        <button id="saveKeyBtn">💾 Save</button>
      </div>
      <div id="saveOut" class="status-msg"></div>
      <div id="keyGrid" class="key-grid"></div>
      <div id="keyEmpty" class="empty" style="display:none">No API keys stored yet.</div>
    </div>

    <!-- STATUS -->
    <div class="card">
      <h2><span class="num">3</span> Connection Test</h2>
      <p class="desc">Test connectivity to all discovered services using stored API keys.</p>
      <div class="row">
        <button id="testBtn">⚡ Test All</button>
        <button id="exportBtn" class="secondary">📋 Export Config</button>
      </div>
      <table id="testTable" style="display:none">
        <thead><tr><th>Service</th><th>URL</th><th>Auth</th><th>Response</th><th>Details</th></tr></thead>
        <tbody id="testTbody"></tbody>
      </table>
      <div id="testOut" class="status-msg"></div>
    </div>

    <!-- EXPORT -->
    <div class="card" id="exportCard" style="display:none">
      <h2><span class="num">⚙</span> Environment Config</h2>
      <p class="desc">Copy this into your shell profile or <code>.env</code> file to use with ClawARR scripts.</p>
      <textarea id="exportOut" readonly></textarea>
    </div>

    <script>
    const STORAGE_KEY = 'clawarr';

    // All known services with their default ports
    const APPS = [
      { id: 'sonarr',       name: 'Sonarr',       port: 8989,  type: 'arr',       icon: '📺' },
      { id: 'radarr',       name: 'Radarr',       port: 7878,  type: 'arr',       icon: '🎬' },
      { id: 'lidarr',       name: 'Lidarr',       port: 8686,  type: 'arr',       icon: '🎵' },
      { id: 'readarr',      name: 'Readarr',      port: 8787,  type: 'arr',       icon: '📚' },
      { id: 'prowlarr',     name: 'Prowlarr',     port: 9696,  type: 'arr',       icon: '🔎' },
      { id: 'bazarr',       name: 'Bazarr',       port: 6767,  type: 'arr',       icon: '💬' },
      { id: 'overseerr',    name: 'Overseerr',    port: 5055,  type: 'arr',       icon: '📋' },
      { id: 'plex',         name: 'Plex',         port: 32400, type: 'media',     icon: '▶️' },
      { id: 'tautulli',     name: 'Tautulli',     port: 8181,  type: 'media',     icon: '📊' },
      { id: 'sabnzbd',      name: 'SABnzbd',      port: 38080, type: 'download',  icon: '⬇️' },
      { id: 'nzbget',       name: 'NZBGet',       port: 6789,  type: 'download',  icon: '⬇️' },
      { id: 'qbittorrent',  name: 'qBittorrent',  port: 8080,  type: 'download',  icon: '🌊' },
      { id: 'transmission', name: 'Transmission', port: 9091,  type: 'download',  icon: '🌊' },
      { id: 'deluge',       name: 'Deluge',       port: 8112,  type: 'download',  icon: '🌊' },
      { id: 'maintainerr',  name: 'Maintainerr',  port: 6246,  type: 'companion', icon: '🧹' },
      { id: 'notifiarr',    name: 'Notifiarr',    port: 5454,  type: 'companion', icon: '🔔' },
      { id: 'flaresolverr', name: 'FlareSolverr', port: 8191,  type: 'companion', icon: '🛡️' },
      { id: 'homarr',       name: 'Homarr',       port: 7575,  type: 'companion', icon: '🏠' },
      { id: 'kometa',       name: 'Kometa',       port: null,  type: 'companion', icon: '🎨' },
      { id: 'recyclarr',    name: 'Recyclarr',    port: null,  type: 'companion', icon: '♻️' },
      { id: 'unpackerr',    name: 'Unpackerr',    port: null,  type: 'companion', icon: '📦' },
    ];

    // Ports worth scanning on each candidate host
    const SCAN_PORTS = APPS.filter(a => a.port !== null).map(a => a.port);
    const UNIQUE_PORTS = [...new Set(SCAN_PORTS)];

    // Common NAS/server IPs to try (gateway patterns + common offsets)
    const COMMON_OFFSETS = [1, 2, 3, 4, 5, 10, 20, 30, 31, 50, 100, 150, 200, 250, 253, 254];

    // ─── Storage ────────────────────────────────
    function load() { try { return JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}'); } catch { return {}; } }
    function save(data) { localStorage.setItem(STORAGE_KEY, JSON.stringify(data)); }
    function getState() {
      const d = load();
      return {
        hosts: d.hosts || [],               // hosts with services found
        discovered: d.discovered || [],      // [{id, name, host, url, ok, version, type}]
        keys: d.keys || {},
        lastScan: d.lastScan || null,
        subnet: d.subnet || null,
      };
    }
    function setState(patch) { save({ ...load(), ...patch }); }

    // ─── Subnet Detection ───────────────────────
    // Try to detect local IP via WebRTC (works in most browsers)
    async function detectLocalIP() {
      return new Promise((resolve) => {
        const timeout = setTimeout(() => resolve(null), 3000);
        try {
          const pc = new RTCPeerConnection({ iceServers: [] });
          pc.createDataChannel('');
          pc.createOffer().then(offer => pc.setLocalDescription(offer));
          pc.onicecandidate = (e) => {
            if (!e.candidate) return;
            const match = e.candidate.candidate.match(/(\d+\.\d+\.\d+\.\d+)/);
            if (match && !match[1].startsWith('0.') && match[1] !== '0.0.0.0') {
              clearTimeout(timeout);
              pc.close();
              resolve(match[1]);
            }
          };
          // Fallback timeout
          setTimeout(() => { pc.close(); resolve(null); }, 2500);
        } catch { clearTimeout(timeout); resolve(null); }
      });
    }

    function getSubnet(ip) {
      const parts = ip.split('.');
      return parts.slice(0, 3).join('.');
    }

    function generateCandidateIPs(subnet, myIP) {
      const ips = [];
      // Common NAS/server offsets first (fast pass)
      for (const off of COMMON_OFFSETS) {
        const ip = `${subnet}.${off}`;
        if (ip !== myIP) ips.push(ip);
      }
      // Then fill remaining .1-.254 not already included
      for (let i = 1; i <= 254; i++) {
        const ip = `${subnet}.${i}`;
        if (ip !== myIP && !ips.includes(ip)) ips.push(ip);
      }
      return ips;
    }

    // ─── Port Probing ───────────────────────────
    // Fast reachability check via image load trick (bypasses CORS)
    function probePort(host, port, timeout = 1500) {
      return new Promise((resolve) => {
        const url = `http://${host}:${port}`;
        const timer = setTimeout(() => { resolve({ host, port, alive: false }); }, timeout);

        // Method 1: fetch with no-cors (fast fail for closed ports)
        const controller = new AbortController();
        const fetchTimer = setTimeout(() => controller.abort(), timeout);

        fetch(`${url}/favicon.ico?_=${Date.now()}`, { signal: controller.signal, mode: 'no-cors' })
          .then(() => {
            clearTimeout(timer); clearTimeout(fetchTimer);
            resolve({ host, port, alive: true });
          })
          .catch(() => {
            clearTimeout(fetchTimer);
            // Method 2: image trick (catches servers that block fetch but serve content)
            const img = new Image();
            img.onload = img.onerror = () => {
              clearTimeout(timer);
              resolve({ host, port, alive: true });
            };
            img.src = `${url}/favicon.ico?_=${Date.now()}`;
          });
      });
    }

    // Probe a specific host for all known service ports
    async function probeHost(host, timeout = 2000) {
      const results = [];
      const promises = UNIQUE_PORTS.map(port => probePort(host, port, timeout));
      const settled = await Promise.allSettled(promises);
      for (const r of settled) {
        if (r.status === 'fulfilled' && r.value.alive) {
          results.push(r.value);
        }
      }
      return results;
    }

    // Identify which service is on a given host:port
    async function identifyService(host, port) {
      const url = `http://${host}:${port}`;
      const candidates = APPS.filter(a => a.port === port);
      if (candidates.length === 0) return null;

      // Try to fetch identifying endpoints
      let version = '—';
      let identified = candidates[0]; // default to first match

      // Try initialize.json (Sonarr/Radarr/Lidarr/Readarr/Prowlarr)
      try {
        const controller = new AbortController();
        setTimeout(() => controller.abort(), 3000);
        const r = await fetch(`${url}/initialize.json`, { signal: controller.signal });
        if (r.ok) {
          const j = await r.json();
          version = j.version || '—';
          // instanceName or appName can help identify
          if (j.instanceName) {
            const name = j.instanceName.toLowerCase();
            const match = candidates.find(c => name.includes(c.id));
            if (match) identified = match;
          }
        }
      } catch {}

      // Try ping endpoint
      try {
        const controller = new AbortController();
        setTimeout(() => controller.abort(), 3000);
        const r = await fetch(`${url}/ping`, { signal: controller.signal });
        if (r.ok) {
          try { const t = await r.text(); if (t.includes('Pong')) version = version === '—' ? 'detected' : version; } catch {}
        }
      } catch {}

      // Try Plex identity
      if (port === 32400) {
        try {
          const controller = new AbortController();
          setTimeout(() => controller.abort(), 3000);
          const r = await fetch(`${url}/identity`, { signal: controller.signal });
          if (r.ok) {
            try { const j = await r.json(); version = j.MediaContainer?.version || '—'; } catch {}
          }
        } catch {}
      }

      // Try FlareSolverr
      if (port === 8191) {
        try {
          const controller = new AbortController();
          setTimeout(() => controller.abort(), 3000);
          const r = await fetch(`${url}/health`, { signal: controller.signal });
          if (r.ok) version = 'healthy';
        } catch {}
      }

      return {
        id: identified.id,
        name: identified.name,
        host,
        url,
        ok: true,
        version,
        type: identified.type,
      };
    }

    // ─── UI Helpers ─────────────────────────────
    const $id = id => document.getElementById(id);
    const scanLog = (msg, cls) => {
      const el = $id('scanLive');
      const line = document.createElement('div');
      if (cls) line.className = cls;
      line.textContent = msg;
      el.appendChild(line);
      el.scrollTop = el.scrollHeight;
    };
    const setProgress = (pct) => {
      $id('progressFill').style.width = `${Math.min(100, pct)}%`;
    };

    // ─── Main Scan ──────────────────────────────
    document.getElementById('discoverBtn').onclick = async () => {
      const userHost = $id('hostInput').value.trim();
      const btn = $id('discoverBtn');
      const bar = $id('progressBar');
      const liveEl = $id('scanLive');
      const hostsEl = $id('hostsFound');

      btn.disabled = true;
      btn.textContent = '⏳ Scanning...';
      bar.classList.add('active');
      liveEl.innerHTML = '';
      hostsEl.innerHTML = '';
      setProgress(0);

      let hostsToScan = [];

      if (userHost) {
        // User gave a specific host — just scan that
        scanLog(`Scanning ${userHost}...`);
        hostsToScan = [userHost];
      } else {
        // Auto-detect subnet
        scanLog('Detecting local network...');
        const myIP = await detectLocalIP();

        if (myIP) {
          const subnet = getSubnet(myIP);
          scanLog(`Local IP: ${myIP} — scanning ${subnet}.0/24`);
          setState({ subnet });
          hostsToScan = generateCandidateIPs(subnet, myIP);
        } else {
          // Fallback: try common subnets
          scanLog('WebRTC detection failed — trying common subnets...');
          const commonSubnets = ['192.168.1', '192.168.0', '192.168.4', '10.0.0', '10.0.1', '172.16.0'];
          for (const sub of commonSubnets) {
            hostsToScan.push(...COMMON_OFFSETS.map(o => `${sub}.${o}`));
          }
        }
      }

      // Phase 1: Fast host sweep — find which IPs have any open port
      scanLog(`Phase 1: Sweeping ${hostsToScan.length} addresses for open ports...`);
      const liveHosts = new Map(); // host → [ports]
      const BATCH_SIZE = 30; // concurrent host probes

      for (let i = 0; i < hostsToScan.length; i += BATCH_SIZE) {
        const batch = hostsToScan.slice(i, i + BATCH_SIZE);
        const batchPromises = batch.map(async (host) => {
          const alive = await probeHost(host, 1500);
          if (alive.length > 0) {
            liveHosts.set(host, alive.map(a => a.port));
            scanLog(`✓ ${host} — ${alive.length} port(s) responding`, 'found');
            const chip = document.createElement('span');
            chip.className = 'host-chip active';
            chip.textContent = host;
            hostsEl.appendChild(chip);
          }
        });
        await Promise.all(batchPromises);
        setProgress(Math.round(((i + batch.length) / hostsToScan.length) * 70));
      }

      if (liveHosts.size === 0) {
        scanLog('No hosts with media services found on this network.');
        $id('discoverOut').textContent = 'No media services detected. Try entering a specific IP.';
        btn.disabled = false;
        btn.textContent = '🔍 Scan Network';
        bar.classList.remove('active');
        return;
      }

      scanLog(`Phase 1 done: ${liveHosts.size} host(s) with open ports.`);
      setProgress(70);

      // Phase 2: Identify services on live hosts
      scanLog('Phase 2: Identifying services...');
      const allServices = [];
      let identCount = 0;
      const totalIdent = Array.from(liveHosts.values()).reduce((sum, ports) => sum + ports.length, 0);

      for (const [host, ports] of liveHosts) {
        for (const port of ports) {
          const svc = await identifyService(host, port);
          if (svc) {
            allServices.push(svc);
            scanLog(`  → ${svc.name} on ${host}:${port} ${svc.version !== '—' ? `(v${svc.version})` : ''}`, 'found');
          }
          identCount++;
          setProgress(70 + Math.round((identCount / totalIdent) * 30));
        }
      }

      setProgress(100);
      scanLog(`Scan complete: ${allServices.length} service(s) found on ${liveHosts.size} host(s).`);

      // Save results
      setState({
        hosts: Array.from(liveHosts.keys()),
        discovered: allServices,
        lastScan: Date.now(),
        subnet: getState().subnet,
      });

      const s = getState();
      renderDiscovery(s);
      populateAppSelect(s);
      updateStats(s);

      btn.disabled = false;
      btn.textContent = '🔍 Scan Network';
      setTimeout(() => bar.classList.remove('active'), 1000);
    };

    // ─── Rendering ──────────────────────────────
    function renderDiscovery(s) {
      const tbody = $id('discoverTbody');
      const table = $id('discoverTable');
      const empty = $id('discoverEmpty');
      const out = $id('discoverOut');

      tbody.innerHTML = '';
      if (!s.discovered || s.discovered.length === 0) {
        table.style.display = 'none';
        empty.style.display = '';
        return;
      }
      empty.style.display = 'none';
      table.style.display = '';

      const sorted = [...s.discovered].sort((a, b) => {
        if (a.ok !== b.ok) return a.ok ? -1 : 1;
        return a.name.localeCompare(b.name);
      });

      for (const r of sorted) {
        const app = APPS.find(a => a.id === r.id);
        const icon = app ? app.icon : '❓';
        const typeBadge = r.type === 'companion'
          ? '<span class="badge companion">companion</span>'
          : r.type === 'download'
          ? '<span class="badge warn">download</span>'
          : '';
        const tr = document.createElement('tr');
        tr.innerHTML = `
          <td>${icon} <strong>${r.name}</strong></td>
          <td><code>${r.host || '—'}</code></td>
          <td><code>${r.url}</code></td>
          <td><span class="badge ${r.ok ? 'ok' : 'fail'}">${r.ok ? '● Online' : '● Offline'}</span></td>
          <td>${r.version || '—'}</td>
          <td>${typeBadge}</td>
        `;
        tbody.appendChild(tr);
      }

      const hosts = [...new Set(sorted.map(r => r.host))].filter(Boolean);
      if (s.lastScan) {
        out.innerHTML = `Last scan: <span class="timestamp">${new Date(s.lastScan).toLocaleString()}</span> · ${sorted.filter(r => r.ok).length} services on ${hosts.length} host(s)`;
      }
    }

    function populateAppSelect(s) {
      const sel = $id('appSel');
      sel.innerHTML = '';
      const discovered = new Set((s.discovered || []).filter(d => d.ok).map(d => d.id));
      for (const app of APPS) {
        if (app.port === null && !discovered.has(app.id)) continue;
        const opt = document.createElement('option');
        opt.value = app.id;
        opt.textContent = `${app.icon} ${app.name}`;
        if (discovered.has(app.id)) opt.textContent += ' ✓';
        sel.appendChild(opt);
      }
    }

    function updateStats(s) {
      const el = $id('headerStats');
      const online = (s.discovered || []).filter(d => d.ok).length;
      const keys = Object.keys(s.keys || {}).length;
      const hosts = (s.hosts || []).length;
      el.innerHTML = `
        <div class="stat"><div class="val">${hosts}</div><div class="lbl">Hosts</div></div>
        <div class="stat"><div class="val">${online}</div><div class="lbl">Services</div></div>
        <div class="stat"><div class="val">${keys}</div><div class="lbl">Keys</div></div>
      `;
    }

    function maskKey(key) {
      if (!key) return '—';
      if (key.length <= 8) return '••••••••';
      return key.slice(0, 4) + '••••' + key.slice(-4);
    }

    function renderKeys(s) {
      const grid = $id('keyGrid');
      const empty = $id('keyEmpty');
      grid.innerHTML = '';
      const entries = Object.entries(s.keys || {});
      if (entries.length === 0) { empty.style.display = ''; return; }
      empty.style.display = 'none';
      for (const [appId, info] of entries) {
        const app = APPS.find(a => a.id === appId);
        const name = app ? `${app.icon} ${app.name}` : appId;
        const row = document.createElement('div');
        row.className = 'key-row';
        row.innerHTML = `
          <span class="app-name">${name}</span>
          <span class="key-mask">${maskKey(info.key)}</span>
          <span class="timestamp">${info.ts ? new Date(info.ts).toLocaleDateString() : ''}</span>
          <button class="small danger" onclick="removeKey('${appId}')">✕</button>
        `;
        grid.appendChild(row);
      }
    }

    window.removeKey = function(appId) {
      const s = getState();
      delete s.keys[appId];
      setState({ keys: s.keys });
      renderKeys(getState());
      updateStats(getState());
    };

    // ─── Clear ──────────────────────────────────
    $id('clearDiscoverBtn').onclick = () => {
      setState({ discovered: [], lastScan: null, hosts: [], subnet: null });
      $id('scanLive').innerHTML = '';
      $id('hostsFound').innerHTML = '';
      const s = getState();
      renderDiscovery(s);
      populateAppSelect(s);
      updateStats(s);
      $id('discoverOut').textContent = 'Discovery results cleared.';
    };

    // ─── Save Key ───────────────────────────────
    $id('saveKeyBtn').onclick = () => {
      const appId = $id('appSel').value;
      const key = $id('apiKeyInput').value.trim();
      if (!key) { $id('saveOut').textContent = '⚠️ Paste an API key first.'; return; }
      const s = getState();
      s.keys[appId] = { key, ts: Date.now() };
      setState({ keys: s.keys });
      $id('apiKeyInput').value = '';
      const app = APPS.find(a => a.id === appId);
      $id('saveOut').innerHTML = `✅ <strong>${app ? app.name : appId}</strong> key saved.`;
      renderKeys(getState());
      updateStats(getState());
    };

    // ─── Test All ───────────────────────────────
    $id('testBtn').onclick = async () => {
      const s = getState();
      const tbody = $id('testTbody');
      const table = $id('testTable');
      tbody.innerHTML = '';
      table.style.display = '';
      $id('testOut').textContent = 'Testing...';
      const discovered = (s.discovered || []).filter(d => d.ok);
      if (discovered.length === 0) {
        $id('testOut').textContent = '⚠️ No online services found. Run discovery first.';
        table.style.display = 'none';
        return;
      }
      for (const svc of discovered) {
        const keyInfo = (s.keys || {})[svc.id];
        const hasKey = !!(keyInfo && keyInfo.key);
        let authStatus = hasKey ? '🔑 Stored' : '⚠️ Missing';
        let response = '—';
        let details = '';
        if (hasKey && svc.url !== '—') {
          try {
            const app = APPS.find(a => a.id === svc.id);
            let testUrl;
            if (app && app.type === 'arr') testUrl = `${svc.url}/api/v3/system/status?apikey=${keyInfo.key}`;
            else if (svc.id === 'plex') testUrl = `${svc.url}/identity?X-Plex-Token=${keyInfo.key}`;
            else if (svc.id === 'tautulli') testUrl = `${svc.url}/api/v2?apikey=${keyInfo.key}&cmd=server_info`;
            else if (svc.id === 'sabnzbd') testUrl = `${svc.url}/api?mode=version&apikey=${keyInfo.key}&output=json`;
            else testUrl = `${svc.url}/api/v1/status`;
            const controller = new AbortController();
            const timer = setTimeout(() => controller.abort(), 5000);
            const r = await fetch(testUrl, { signal: controller.signal });
            clearTimeout(timer);
            response = `${r.status} ${r.statusText}`;
            if (r.ok) {
              try { const j = await r.json(); details = j.version || j.response?.data?.version || j.appName || '✅ OK'; } catch { details = '✅ OK'; }
              authStatus = '<span class="badge ok">✅ Authenticated</span>';
            } else {
              authStatus = '<span class="badge fail">❌ Auth failed</span>';
            }
          } catch (e) {
            response = 'CORS/Network';
            details = 'Browser blocks cross-origin — use CLI scripts for full test.';
          }
        }
        const tr = document.createElement('tr');
        const app = APPS.find(a => a.id === svc.id);
        tr.innerHTML = `
          <td>${app ? app.icon : ''} ${svc.name}</td>
          <td><code>${svc.url}</code></td>
          <td>${authStatus}</td>
          <td>${response}</td>
          <td style="font-size:0.82rem;color:var(--muted)">${details}</td>
        `;
        tbody.appendChild(tr);
      }
      $id('testOut').textContent = `Tested ${discovered.length} services.`;
    };

    // ─── Export Config ──────────────────────────
    $id('exportBtn').onclick = () => {
      const s = getState();
      const card = $id('exportCard');
      const out = $id('exportOut');
      card.style.display = '';
      let lines = ['# ClawARR Suite — Environment Config', `# Generated ${new Date().toISOString()}`, ''];
      const hosts = s.hosts || [];
      if (hosts.length === 1) lines.push(`export CLAWARR_HOST=${hosts[0]}`);
      else if (hosts.length > 1) lines.push(`# Multiple hosts detected: ${hosts.join(', ')}`, `export CLAWARR_HOST=${hosts[0]}`);
      lines.push('');
      for (const app of APPS) {
        const keyInfo = (s.keys || {})[app.id];
        const disc = (s.discovered || []).find(d => d.id === app.id && d.ok);
        if (keyInfo || disc) {
          const envName = app.id.toUpperCase();
          if (disc) lines.push(`export ${envName}_URL=${disc.url}`);
          if (keyInfo) lines.push(`export ${envName}_KEY=${keyInfo.key}`);
        }
      }
      out.value = lines.join('\n');
      out.select();
    };

    // ─── Boot ───────────────────────────────────
    function init() {
      const s = getState();
      if (s.hosts && s.hosts.length > 0) $id('hostInput').value = s.hosts[0];
      populateAppSelect(s);
      renderDiscovery(s);
      renderKeys(s);
      updateStats(s);
    }
    init();
    </script>
  </body>
</html>
```

