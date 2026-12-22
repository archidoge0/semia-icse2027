# Clawdbot Documentation Expert

You are an expert on Clawdbot documentation. Use this skill to help users navigate, understand, and configure Clawdbot.

## Quick Start

When a user asks about Clawdbot, first identify what they need:

### 🎯 Decision Tree

**"How do I set up X?"** → Check providers/ or start/
- Discord, Telegram, WhatsApp, etc. → `providers/<name>`
- First time? → `start/getting-started`, `start/setup`

**"Why isn't X working?"** → Check troubleshooting
- General issues → `debugging`, `gateway/troubleshooting`
- Provider-specific → `providers/troubleshooting`
- Browser tool → `tools/browser-linux-troubleshooting`

**"How do I configure X?"** → Check gateway/ or concepts/
- Main config → `gateway/configuration`, `gateway/configuration-examples`
- Specific features → relevant concepts/ page

**"What is X?"** → Check concepts/
- Architecture, sessions, queues, models, etc.

**"How do I automate X?"** → Check automation/
- Scheduled tasks → `automation/cron-jobs`
- Webhooks → `automation/webhook`
- Gmail → `automation/gmail-pubsub`

**"How do I install/deploy?"** → Check install/ or platforms/
- Docker → `install/docker`
- Linux server → `platforms/linux`
- macOS app → `platforms/macos`

## Available Scripts

All scripts are in `./scripts/`:

### Core
```bash
./scripts/sitemap.sh              # Show all docs by category
./scripts/cache.sh status         # Check cache status
./scripts/cache.sh refresh        # Force refresh sitemap
```

### Search & Discovery
```bash
./scripts/search.sh discord       # Find docs by keyword
./scripts/recent.sh 7             # Docs updated in last N days
./scripts/fetch-doc.sh gateway/configuration  # Get specific doc
```

### Full-Text Index (requires qmd)
```bash
./scripts/build-index.sh fetch    # Download all docs
./scripts/build-index.sh build    # Build search index
./scripts/build-index.sh search "webhook retry"  # Semantic search
```

### Version Tracking
```bash
./scripts/track-changes.sh snapshot   # Save current state
./scripts/track-changes.sh list       # Show snapshots
./scripts/track-changes.sh since 2026-01-01  # Show changes
```

## Documentation Categories

### 🚀 Getting Started (`/start/`)
First-time setup, onboarding, FAQ, wizard

### 🔧 Gateway & Operations (`/gateway/`)
Configuration, security, health, logging, tailscale, troubleshooting

### 💬 Providers (`/providers/`)
Discord, Telegram, WhatsApp, Slack, Signal, iMessage, MS Teams

### 🧠 Core Concepts (`/concepts/`)
Agent, sessions, messages, models, queues, streaming, system-prompt

### 🛠️ Tools (`/tools/`)
Bash, browser, skills, reactions, subagents, thinking

### ⚡ Automation (`/automation/`)
Cron jobs, webhooks, polling, Gmail pub/sub

### 💻 CLI (`/cli/`)
Gateway, message, sandbox, update commands

### 📱 Platforms (`/platforms/`)
macOS, Linux, Windows, iOS, Android, Hetzner

### 📡 Nodes (`/nodes/`)
Camera, audio, images, location, voice

### 🌐 Web (`/web/`)
Webchat, dashboard, control UI

### 📦 Install (`/install/`)
Docker, Ansible, Bun, Nix, updating

### 📚 Reference (`/reference/`)
Templates, RPC, device models

## Config Snippets

See `./snippets/common-configs.md` for ready-to-use configuration patterns:
- Provider setup (Discord, Telegram, WhatsApp, etc.)
- Gateway configuration
- Agent defaults
- Retry settings
- Cron jobs
- Skills configuration

## Workflow

1. **Identify the need** using the decision tree above
2. **Search** if unsure: `./scripts/search.sh <keyword>`
3. **Fetch the doc**: `./scripts/fetch-doc.sh <path>` or use browser
4. **Reference snippets** for config examples
5. **Cite the source URL** when answering

## Tips

- Always use cached sitemap when possible (1-hour TTL)
- For complex questions, search the full-text index
- Check recent.sh to see what's been updated
- Offer specific config snippets from snippets/
- Link to docs: `https://docs.clawd.bot/<path>`

## Example Interactions

**User:** "How do I make my bot only respond when mentioned in Discord?"

**You:** 
1. Fetch `providers/discord` doc
2. Find the `requireMention` setting
3. Provide the config snippet:
```json
{
  "discord": {
    "guilds": {
      "*": { "requireMention": true }
    }
  }
}
```
4. Link: https://docs.clawd.bot/providers/discord

**User:** "What's new in the docs?"

**You:**
1. Run `./scripts/recent.sh 7`
2. Summarize recently updated pages
3. Offer to dive into any specific updates

## [Additional Markdown]

### snippets/common-configs.md

# Common Clawdbot Configuration Snippets

Quick-reference config patterns extracted from documentation.

## Discord Setup

### Basic Discord Bot
```json
{
  "discord": {
    "botToken": "YOUR_BOT_TOKEN",
    "guilds": {
      "*": {
        "requireMention": true
      }
    }
  }
}
```

### Discord with Specific Channels
```json
{
  "discord": {
    "botToken": "YOUR_BOT_TOKEN",
    "guilds": {
      "GUILD_ID": {
        "channels": {
          "CHANNEL_ID": { "enabled": true }
        },
        "requireMention": true
      }
    }
  }
}
```

## Telegram Setup

```json
{
  "telegram": {
    "botToken": "YOUR_BOT_TOKEN",
    "allowedUsers": ["username1", "username2"]
  }
}
```

## WhatsApp Setup

```json
{
  "whatsapp": {
    "enabled": true
  }
}
```
Then run: `clawdbot login` to scan QR code.

## Signal Setup

```json
{
  "signal": {
    "number": "+1234567890",
    "allowedNumbers": ["+1987654321"]
  }
}
```

## Gateway Configuration

### Local Only (default)
```json
{
  "gateway": {
    "mode": "local",
    "bind": "loopback",
    "port": 18789
  }
}
```

### With Tailscale
```json
{
  "gateway": {
    "mode": "local",
    "tailscale": {
      "mode": "serve",
      "resetOnExit": true
    }
  }
}
```

## Agent Defaults

```json
{
  "agents": {
    "defaults": {
      "model": "anthropic/claude-sonnet-4-5",
      "userTimezone": "America/New_York"
    }
  }
}
```

## Message Settings

```json
{
  "messages": {
    "ackReaction": "👀",
    "textChunkLimit": 1900,
    "historyLimit": 20,
    "replyToMode": "first"
  }
}
```

## Retry Configuration

```json
{
  "retry": {
    "attempts": 2,
    "minDelayMs": 2000,
    "maxDelayMs": 60000,
    "jitter": 0.2
  }
}
```

## Cron Jobs

```json
{
  "cron": {
    "jobs": [
      {
        "id": "morning-check",
        "schedule": "0 9 * * *",
        "message": "Good morning! What's on the agenda today?",
        "enabled": true
      }
    ]
  }
}
```

## Skills Configuration

```json
{
  "skills": {
    "directories": ["./skills", "~/my-skills"],
    "entries": {
      "my-skill": {
        "apiKey": "xxx"
      }
    }
  }
}
```

## Model Overrides

```json
{
  "models": {
    "aliases": {
      "fast": "anthropic/claude-sonnet-4-5",
      "smart": "anthropic/claude-opus-4-5"
    },
    "failover": {
      "enabled": true,
      "fallbacks": ["openai/gpt-4o"]
    }
  }
}
```

## Heartbeat

```json
{
  "heartbeat": {
    "enabled": true,
    "intervalMinutes": 30
  }
}
```

---

*These snippets are starting points - see full docs for all options.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "janhcla",
  "slug": "clawdbot-documentation-expert",
  "displayName": "Clawdbot Documentation Expert",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768237244010,
    "commit": "https://github.com/clawdbot/skills/commit/1adfff11430a0556907cd9f849501732cbdd7f47"
  },
  "history": []
}
```

### scripts/build-index.sh

```shell
#!/bin/bash
# Build a full-text searchable index of all documentation
# Requires: qmd (for vector/BM25 search)

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
INDEX_DIR="${HOME}/.cache/clawddocs/index"
DOCS_DIR="${INDEX_DIR}/docs"

mkdir -p "$DOCS_DIR"

fetch_all() {
    echo "📥 Fetching all documentation..."
    
    local urls=$("$SCRIPT_DIR/cache.sh" urls)
    local total=$(echo "$urls" | wc -l | tr -d ' ')
    local count=0
    
    echo "$urls" | while read -r url; do
        count=$((count + 1))
        local path="${url#https://docs.clawd.bot/}"
        local filename="${path//\//_}.md"
        
        # Skip if recently fetched
        if [ -f "$DOCS_DIR/$filename" ]; then
            if [[ "$OSTYPE" == "darwin"* ]]; then
                age=$(( $(date +%s) - $(stat -f %m "$DOCS_DIR/$filename") ))
            else
                age=$(( $(date +%s) - $(stat -c %Y "$DOCS_DIR/$filename") ))
            fi
            if [ "$age" -lt 86400 ]; then  # 24 hours
                continue
            fi
        fi
        
        echo "[$count/$total] Fetching: $path"
        
        # Fetch content
        content=$(curl -s "$url" | \
            sed -n '/<article/,/<\/article>/p' | \
            sed 's/<[^>]*>//g' | \
            sed 's/&nbsp;/ /g; s/&amp;/\&/g; s/&lt;/</g; s/&gt;/>/g; s/&quot;/"/g' | \
            sed '/^[[:space:]]*$/d' | \
            head -1000)
        
        if [ -n "$content" ]; then
            echo "# $path" > "$DOCS_DIR/$filename"
            echo "# Source: $url" >> "$DOCS_DIR/$filename"
            echo "" >> "$DOCS_DIR/$filename"
            echo "$content" >> "$DOCS_DIR/$filename"
        fi
        
        # Rate limit
        sleep 0.5
    done
    
    echo ""
    echo "✅ Fetched docs to: $DOCS_DIR"
    echo "Total files: $(ls -1 "$DOCS_DIR" | wc -l | tr -d ' ')"
}

build_qmd_index() {
    if ! command -v qmd &> /dev/null; then
        echo "qmd not found. Install with: cargo install qmd"
        echo ""
        echo "Docs are still available in: $DOCS_DIR"
        echo "You can search with: grep -r 'query' $DOCS_DIR"
        exit 1
    fi
    
    echo "🔨 Building qmd index..."
    qmd index "$DOCS_DIR"
    echo "✅ Index built. Search with: qmd query 'your question'"
}

search() {
    local query="$1"
    
    if [ -z "$query" ]; then
        echo "Usage: build-index.sh search <query>"
        exit 1
    fi
    
    if command -v qmd &> /dev/null; then
        cd "$DOCS_DIR" && qmd query "$query"
    else
        echo "Falling back to grep search..."
        grep -ril "$query" "$DOCS_DIR" | head -20 | while read -r file; do
            echo "📄 $(basename "$file" .md | tr '_' '/')"
            grep -i "$query" "$file" | head -2 | sed 's/^/   /'
            echo ""
        done
    fi
}

status() {
    echo "📊 Index Status:"
    echo "  Docs dir: $DOCS_DIR"
    if [ -d "$DOCS_DIR" ]; then
        echo "  Files: $(ls -1 "$DOCS_DIR" 2>/dev/null | wc -l | tr -d ' ')"
        echo "  Size: $(du -sh "$DOCS_DIR" 2>/dev/null | cut -f1)"
    else
        echo "  (not initialized - run 'build-index.sh fetch')"
    fi
    
    if command -v qmd &> /dev/null; then
        echo "  qmd: available ✓"
    else
        echo "  qmd: not installed (grep fallback available)"
    fi
}

# CLI
case "${1:-}" in
    fetch) fetch_all ;;
    build) build_qmd_index ;;
    search) search "$2" ;;
    status) status ;;
    all) fetch_all && build_qmd_index ;;
    *)
        echo "Usage: build-index.sh <command>"
        echo ""
        echo "Commands:"
        echo "  fetch    Download all docs"
        echo "  build    Build qmd search index"
        echo "  all      Fetch + build"
        echo "  search   Search the index"
        echo "  status   Show index status"
        ;;
esac
```

### scripts/cache.sh

```shell
#!/bin/bash
# Cache management for clawddocs
# Caches sitemap with 1-hour TTL

CACHE_DIR="${HOME}/.cache/clawddocs"
SITEMAP_CACHE="${CACHE_DIR}/sitemap.xml"
SITEMAP_URL="https://docs.clawd.bot/sitemap.xml"
TTL_SECONDS=3600  # 1 hour

mkdir -p "$CACHE_DIR"

# Check if cache exists and is fresh
is_cache_fresh() {
    if [ ! -f "$SITEMAP_CACHE" ]; then
        return 1
    fi
    
    local cache_age
    if [[ "$OSTYPE" == "darwin"* ]]; then
        cache_age=$(( $(date +%s) - $(stat -f %m "$SITEMAP_CACHE") ))
    else
        cache_age=$(( $(date +%s) - $(stat -c %Y "$SITEMAP_CACHE") ))
    fi
    
    [ "$cache_age" -lt "$TTL_SECONDS" ]
}

# Get sitemap (from cache or fresh)
get_sitemap() {
    if is_cache_fresh; then
        cat "$SITEMAP_CACHE"
    else
        curl -s "$SITEMAP_URL" | tee "$SITEMAP_CACHE"
    fi
}

# Extract URLs from sitemap
get_urls() {
    get_sitemap | sed -n 's/.*<loc>\([^<]*\)<\/loc>.*/\1/p' | sort
}

# Extract URLs with lastmod dates
get_urls_with_dates() {
    get_sitemap | awk '
        /<url>/ { url=""; lastmod="" }
        /<loc>/ { gsub(/.*<loc>|<\/loc>.*/, ""); url=$0 }
        /<lastmod>/ { gsub(/.*<lastmod>|<\/lastmod>.*/, ""); lastmod=$0 }
        /<\/url>/ { if(url) print lastmod "\t" url }
    ' | sort -r
}

# Force refresh
refresh() {
    rm -f "$SITEMAP_CACHE"
    get_sitemap > /dev/null
    echo "Cache refreshed"
}

# Show cache status
status() {
    if [ -f "$SITEMAP_CACHE" ]; then
        local age
        if [[ "$OSTYPE" == "darwin"* ]]; then
            age=$(( $(date +%s) - $(stat -f %m "$SITEMAP_CACHE") ))
        else
            age=$(( $(date +%s) - $(stat -c %Y "$SITEMAP_CACHE") ))
        fi
        local mins=$((age / 60))
        echo "Cache: $SITEMAP_CACHE"
        echo "Age: ${mins}m (TTL: $((TTL_SECONDS / 60))m)"
        echo "URLs: $(get_urls | wc -l | tr -d ' ')"
        if [ "$age" -lt "$TTL_SECONDS" ]; then
            echo "Status: FRESH ✓"
        else
            echo "Status: STALE (will refresh on next use)"
        fi
    else
        echo "Cache: not initialized"
    fi
}

# CLI
case "${1:-}" in
    urls) get_urls ;;
    urls-dated) get_urls_with_dates ;;
    refresh) refresh ;;
    status) status ;;
    raw) get_sitemap ;;
    *) echo "Usage: cache.sh [urls|urls-dated|refresh|status|raw]" ;;
esac
```

### scripts/fetch-doc.sh

```shell
#!/bin/bash
# Fetch a specific doc - provides URL for browser-based reading
# The docs are client-rendered, so we provide guidance for the agent
# Usage: fetch-doc.sh <doc-path>

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

doc_path="$1"

if [ -z "$doc_path" ]; then
    echo "Usage: fetch-doc.sh <doc-path>"
    echo ""
    echo "Examples:"
    echo "  fetch-doc.sh gateway/configuration"
    echo "  fetch-doc.sh providers/discord"
    echo "  fetch-doc.sh concepts/queue"
    echo ""
    echo "This script provides the URL for browser-based reading."
    echo "The clawdbot docs require JavaScript rendering."
    echo ""
    echo "Available docs (first 20):"
    "$SCRIPT_DIR/cache.sh" urls | sed 's|https://docs.clawd.bot/||' | head -20
    echo "  ... (use 'cache.sh urls' for full list)"
    exit 1
fi

# Normalize path
doc_path="${doc_path#/}"
doc_path="${doc_path%/}"

# Remove base URL if included
doc_path="${doc_path#https://docs.clawd.bot/}"

url="https://docs.clawd.bot/${doc_path}"

# Verify URL exists in sitemap
if ! "$SCRIPT_DIR/cache.sh" urls | grep -q "$url"; then
    echo "⚠️  Warning: '$doc_path' not found in sitemap"
    echo ""
    echo "Did you mean one of these?"
    "$SCRIPT_DIR/search.sh" "${doc_path##*/}" 2>/dev/null | head -10
    echo ""
fi

echo "📄 Documentation: $doc_path"
echo "🔗 URL: $url"
echo ""
echo "To read this doc:"
echo "  1. Use browser tool: navigate to $url, then snapshot"
echo "  2. Or open directly in browser"
echo ""
echo "Quick summary request:"
echo "  pi_browser action=open, targetUrl=$url"
echo "  pi_browser action=snapshot"
```

### scripts/recent.sh

```shell
#!/bin/bash
# Show recently updated documentation
# Usage: recent.sh [days] (default: 7)

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

days="${1:-7}"
cutoff_date=$(date -v-${days}d +%Y-%m-%d 2>/dev/null || date -d "$days days ago" +%Y-%m-%d)

echo "📅 Docs updated in the last $days days (since $cutoff_date):"
echo ""

# Get URLs with dates and filter
"$SCRIPT_DIR/cache.sh" urls-dated | while IFS=$'\t' read -r lastmod url; do
    if [ -n "$lastmod" ]; then
        doc_date="${lastmod:0:10}"
        if [[ "$doc_date" > "$cutoff_date" ]] || [[ "$doc_date" == "$cutoff_date" ]]; then
            short_url="${url#https://docs.clawd.bot/}"
            echo "  $doc_date  $short_url"
        fi
    fi
done | head -50

echo ""
echo "(Showing up to 50 most recent)"
```

### scripts/search.sh

```shell
#!/bin/bash
# Search clawdbot documentation by keyword
# Usage: search.sh <query> [--full]

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

query="$1"
full_mode="${2:-}"

if [ -z "$query" ]; then
    echo "Usage: search.sh <query> [--full]"
    echo ""
    echo "Examples:"
    echo "  search.sh discord        # Find docs mentioning 'discord'"
    echo "  search.sh webhook --full # Show full paths"
    exit 1
fi

# Get URLs from cache
urls=$("$SCRIPT_DIR/cache.sh" urls)

# Search (case-insensitive)
matches=$(echo "$urls" | grep -i "$query")

if [ -z "$matches" ]; then
    echo "No docs found matching '$query'"
    exit 0
fi

count=$(echo "$matches" | wc -l | tr -d ' ')
echo "📖 Found $count docs matching '$query':"
echo ""

if [ "$full_mode" = "--full" ]; then
    echo "$matches"
else
    echo "$matches" | sed 's|https://docs.clawd.bot/||' | sed 's/^/  - /'
fi
```

### scripts/sitemap.sh

```shell
#!/bin/bash
# Fetch and display Clawdbot documentation sitemap organized by category

SITEMAP_URL="https://docs.clawd.bot/sitemap.xml"

echo "📚 Clawdbot Documentation Structure"
echo "===================================="
echo ""

# Fetch sitemap and extract URLs (macOS compatible)
URLS=$(curl -s "$SITEMAP_URL" | sed -n 's/.*<loc>\([^<]*\)<\/loc>.*/\1/p' | sort)

# Function to print category
print_category() {
    local category="$1"
    local emoji="$2"
    local pattern="$3"
    
    local matches=$(echo "$URLS" | grep -E "$pattern" | sed 's|https://docs.clawd.bot/||')
    if [ -n "$matches" ]; then
        echo "$emoji $category"
        echo "$matches" | sed 's/^/  - /'
        echo ""
    fi
}

# Print each category
print_category "Getting Started" "🚀" "/start/"
print_category "Gateway & Operations" "🔧" "/gateway/"
print_category "Providers" "💬" "/providers/"
print_category "Core Concepts" "🧠" "/concepts/"
print_category "Tools" "🛠️" "/tools/"
print_category "Automation" "⚡" "/automation/"
print_category "CLI" "💻" "/cli/"
print_category "Platforms" "📱" "/platforms/"
print_category "Nodes" "📡" "/nodes/"
print_category "Web" "🌐" "/web/"
print_category "Install" "📦" "/install/"
print_category "Reference" "📚" "/reference/"
print_category "Experiments" "🧪" "/experiments/"

# Count total docs
TOTAL=$(echo "$URLS" | wc -l | tr -d ' ')
echo "📊 Total documentation pages: $TOTAL"
```

### scripts/track-changes.sh

```shell
#!/bin/bash
# Track documentation changes over time
# Stores snapshots and diffs

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
TRACK_DIR="${HOME}/.cache/clawddocs/history"

mkdir -p "$TRACK_DIR"

# Get current snapshot
snapshot() {
    local today=$(date +%Y-%m-%d)
    local snapshot_file="${TRACK_DIR}/${today}.txt"
    
    "$SCRIPT_DIR/cache.sh" urls > "$snapshot_file"
    echo "Snapshot saved: $snapshot_file"
    echo "Total docs: $(wc -l < "$snapshot_file" | tr -d ' ')"
}

# Compare two dates
diff_dates() {
    local date1="$1"
    local date2="$2"
    
    local file1="${TRACK_DIR}/${date1}.txt"
    local file2="${TRACK_DIR}/${date2}.txt"
    
    if [ ! -f "$file1" ]; then
        echo "No snapshot for $date1"
        exit 1
    fi
    if [ ! -f "$file2" ]; then
        echo "No snapshot for $date2"
        exit 1
    fi
    
    echo "📊 Changes from $date1 to $date2:"
    echo ""
    
    # New docs
    new=$(comm -13 "$file1" "$file2")
    if [ -n "$new" ]; then
        echo "➕ Added:"
        echo "$new" | sed 's|https://docs.clawd.bot/||; s/^/  /'
        echo ""
    fi
    
    # Removed docs
    removed=$(comm -23 "$file1" "$file2")
    if [ -n "$removed" ]; then
        echo "➖ Removed:"
        echo "$removed" | sed 's|https://docs.clawd.bot/||; s/^/  /'
        echo ""
    fi
    
    if [ -z "$new" ] && [ -z "$removed" ]; then
        echo "No structural changes (same docs exist)"
    fi
}

# Show available snapshots
list() {
    echo "📁 Available snapshots:"
    ls -1 "$TRACK_DIR"/*.txt 2>/dev/null | xargs -I{} basename {} .txt | sed 's/^/  /'
    
    if [ -z "$(ls -A "$TRACK_DIR"/*.txt 2>/dev/null)" ]; then
        echo "  (none - run 'track-changes.sh snapshot' to create one)"
    fi
}

# Compare with latest snapshot
since() {
    local compare_date="$1"
    local latest=$(ls -1 "$TRACK_DIR"/*.txt 2>/dev/null | sort -r | head -1 | xargs basename 2>/dev/null | sed 's/.txt//')
    
    if [ -z "$latest" ]; then
        echo "No snapshots found. Run 'track-changes.sh snapshot' first."
        exit 1
    fi
    
    if [ -z "$compare_date" ]; then
        echo "Usage: track-changes.sh since <date>"
        echo "Available snapshots:"
        list
        exit 1
    fi
    
    diff_dates "$compare_date" "$latest"
}

# CLI
case "${1:-}" in
    snapshot) snapshot ;;
    diff) diff_dates "$2" "$3" ;;
    since) since "$2" ;;
    list) list ;;
    *)
        echo "Usage: track-changes.sh <command>"
        echo ""
        echo "Commands:"
        echo "  snapshot        Save current doc list"
        echo "  list            Show available snapshots"
        echo "  since <date>    Show changes since date"
        echo "  diff <d1> <d2>  Compare two snapshots"
        ;;
esac
```

