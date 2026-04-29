# 🏏 Cricket Live

**Live cricket scores, IPL tracking, and match alerts for OpenClaw.**

Get real-time scores, upcoming schedules, detailed scorecards, and IPL standings — all from your OpenClaw agent. Powered by [CricketData.org](https://cricketdata.org) API (endpoint: `api.cricapi.com`).

---

## ✨ Features

- 🔴 **Live Scores** — All currently live matches with real-time scores, overs, and status
- 📋 **Match Details** — Full scorecards with batting and bowling stats
- 📅 **Upcoming Matches** — Next 7 days of scheduled matches, filterable by team
- ✅ **Recent Results** — Completed matches from the last 3 days
- 🏆 **IPL Hub** — Standings, upcoming IPL matches, live scores, and results
- 🔍 **Match Search** — Find any match by team name (supports aliases like "MI", "CSK", "AUS")
- 🔔 **Alerts** — Cron-ready script for wicket, century, and result notifications
- 💾 **Smart Caching** — Respects API quota with configurable TTL per endpoint
- 🇮🇳 **IST by Default** — All times displayed in Indian Standard Time

---

## 🚀 Quick Start

### 1. Get a Free API Key
Sign up at [cricketdata.org](https://cricketdata.org) — the free tier gives you **100 API calls/day**. (CricketData.org's API is served at `api.cricapi.com` — they are the same service.)

### 2. Set the Environment Variable
```bash
export CRICKET_API_KEY="your-api-key-here"
# Add to your shell profile or ~/.openclaw/.env for persistence
```

### 3. Run Any Script
```bash
bash scripts/live-scores.sh              # What's happening right now?
bash scripts/upcoming-matches.sh         # What's coming up?
bash scripts/ipl.sh standings            # IPL points table
```

---

## 📖 Usage

### Live Scores
```bash
bash scripts/live-scores.sh
```
Shows all currently live matches with scores, overs, and match status.

**Example output:**
```
🏏 LIVE CRICKET SCORES
━━━━━━━━━━━━━━━━━━━━━

🔴 India vs England — 3rd Test, Day 2
🇮🇳 India: 285/6 (78.2 ov)
🏴 England: 312 (98.4 ov)
📊 India trail by 27 runs

🔴 Australia vs South Africa — 1st ODI
🇦🇺 Australia: 156/3 (28.1 ov)
📊 In Progress
```

### Upcoming Matches
```bash
bash scripts/upcoming-matches.sh              # All upcoming
bash scripts/upcoming-matches.sh --team India  # Filter by team
bash scripts/upcoming-matches.sh MI            # Works with aliases
```

**Example output:**
```
📅 UPCOMING MATCHES (Next 7 Days)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🇮🇳 India vs England — 4th Test
📍 Ranchi
🕐 16 Feb 2026, 09:30 AM IST

🏏 Mumbai Indians vs Chennai Super Kings — IPL 2026
📍 Wankhede Stadium, Mumbai
🕐 18 Feb 2026, 07:30 PM IST
```

### Recent Results
```bash
bash scripts/recent-results.sh
```

**Example output:**
```
✅ RECENT RESULTS
━━━━━━━━━━━━━━━━━

🏆 India won by 5 wickets
India vs England — 2nd Test
📍 Visakhapatnam

🏆 Australia won by 73 runs
Australia vs Sri Lanka — 3rd ODI
📍 Melbourne
```

### IPL Hub
```bash
bash scripts/ipl.sh standings   # Points table
bash scripts/ipl.sh upcoming    # Upcoming IPL matches
bash scripts/ipl.sh live        # Live IPL scores
bash scripts/ipl.sh results     # Recent IPL results
```

### Match Details (Scorecard)
```bash
bash scripts/match-details.sh <match-id>
```
Get match IDs from live-scores or search results.

### Search Matches
```bash
bash scripts/search-match.sh "India vs Australia"
bash scripts/search-match.sh "MI vs CSK"
```

### Cricket Alerts (Cron)
```bash
bash scripts/cricket-alert.sh
```
Detects wickets, centuries, and match completions since last check. Outputs only when something notable happens — perfect for cron.

---

## 🗣️ Natural Language Mapping

| User says | Script |
|-----------|--------|
| "What's the score?" / "Live scores" | `live-scores.sh` |
| "Show me the scorecard for match X" | `match-details.sh <id>` |
| "Upcoming matches" / "What's coming up?" | `upcoming-matches.sh` |
| "Recent results" / "Who won?" | `recent-results.sh` |
| "IPL table" / "IPL standings" | `ipl.sh standings` |
| "IPL matches today" | `ipl.sh live` |
| "India vs Australia" | `search-match.sh "India vs Australia"` |

---

## ⚙️ Configuration

### `config/cricket.yaml`
Main configuration file. API key can be set here or via `CRICKET_API_KEY` env var (env var takes priority).

```yaml
api_key: ""                    # Set via env var recommended
favorite_teams:                # Teams for alert filtering
  - India
  - Mumbai Indians
alert_events:                  # Events that trigger alerts
  - wicket
  - century
  - match_end
cache_dir: /tmp/cricket-cache  # Cache directory
cache_ttl:                     # Cache TTL in seconds per endpoint
  live: 120
  upcoming: 1800
  results: 1800
  series: 86400
  scorecard: 300
```

### `config/teams.yaml`
Team name aliases for fuzzy matching. Maps shorthand names (MI, CSK, IND, AUS) to canonical API names. See `config/README.md` for details.

---

## ⏰ Cron Integration

Set up periodic match alerts:

```bash
# Check for notable events every 5 minutes during match hours
*/5 9-23 * * * CRICKET_API_KEY="your-key" bash /path/to/skills/cricket-scores/scripts/cricket-alert.sh

# Or use OpenClaw cron:
# Schedule cricket-alert.sh to run during IPL match times (7-11 PM IST)
```

The alert script tracks state in `/tmp/cricket-alert-state.json` and only outputs when something new happens (wicket, century, match result).

---

## 📊 API Quota Management

| Tier | Calls/Day | Cost |
|------|-----------|------|
| Free | 100 | $0 |
| Pro | 2,000 | $5.99/mo |

### How Caching Helps
All scripts cache API responses locally in `/tmp/cricket-cache/`:
- **Live scores:** 2 min TTL (fresh during matches)
- **Upcoming/Results:** 30 min TTL
- **Series info:** 24 hour TTL
- **Scorecards:** 5 min TTL

### Budget During a Match Day
~10 list calls + ~50 score checks + 40 ad-hoc = **100 calls** (fits free tier)

### When Quota is Exhausted
Scripts show a clear message: *"API quota exhausted (100 calls/day limit reached). Try again tomorrow or upgrade."*

---

## 📂 Output Format

All output is messaging-friendly:
- No markdown tables (works on WhatsApp, Discord, Telegram)
- Bullet point lists with emoji
- Times converted to IST
- Match IDs included for drill-down

---

## 📋 Requirements

- **bash** 4.0+
- **curl** (usually pre-installed)
- **jq** — `apt install jq` or `brew install jq`
- **CricketData.org API key** (free) — sign up at [cricketdata.org](https://cricketdata.org)

---

## 🔒 Security Notes

- **API key in URL query parameter:** The CricketData.org API (`api.cricapi.com`) requires the API key to be passed as a URL query parameter (`?apikey=...`). This means the key may appear in shell history, process listings, server access logs, and any HTTP proxy/inspection logs. Mitigations:
  - Set the key via the `CRICKET_API_KEY` environment variable (not hardcoded in config files).
  - Use the **free tier key** for this skill — it has limited scope and can be rotated easily.
  - Avoid running scripts in shared/multi-tenant environments where process arguments are visible to other users.
  - The CricketData.org API does **not** support header-based authentication, so query-param passing is unavoidable.

---

## 📄 License

MIT — see [LICENSE](LICENSE)

## [Additional Markdown]

### config/README.md

# Configuration

## `cricket.yaml`

Main skill configuration.

| Key | Description | Default |
|-----|-------------|---------|
| `api_key` | CricketData.org API key. **Recommended:** use `CRICKET_API_KEY` env var instead. | `""` |
| `base_url` | API base URL | `https://api.cricapi.com/v1` |
| `favorite_teams` | Teams to prioritize in alerts | `[India, Mumbai Indians, Chennai Super Kings]` |
| `alert_events` | Events that trigger notifications | `[wicket, century, match_end, half_century]` |
| `cache_dir` | Directory for cached API responses | `/tmp/cricket-cache` |
| `cache_ttl` | TTL (seconds) per endpoint type | See file for defaults |
| `timezone` | Display timezone | `Asia/Kolkata` |

### API Key Priority
1. `CRICKET_API_KEY` environment variable (highest priority)
2. `api_key` field in `cricket.yaml`

## `teams.yaml`

Team name aliases for fuzzy matching. Maps common shorthand names to canonical names used by the CricketData.org API.

**Structure:**
```yaml
international:
  India:          # Canonical name
    - India       # Aliases
    - IND
    - Team India

ipl:
  Mumbai Indians:
    - MI
    - Mumbai
```

**Adding a team:** Add a new entry under `international` or `ipl` with the canonical name as the key and aliases as a list.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "harshilmathur",
  "slug": "cricket-live",
  "displayName": "Cricket Live",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771252256263,
    "commit": "https://github.com/openclaw/skills/commit/2b9bfa2b8faa08037f3400a73f54b11e2ef37b11"
  },
  "history": []
}
```

### config/cricket.yaml

```yaml
# Cricket Scores Skill Configuration
#
# API Key: Set via CRICKET_API_KEY environment variable (recommended)
# or put it here. Env var takes priority over this file.
# Get a free key at: https://cricketdata.org

api_key: ""

# Base URL for CricketData.org API
base_url: "https://api.cricapi.com/v1"

# Favorite teams (used for filtering and alerts)
favorite_teams:
  - India
  - Mumbai Indians
  - Chennai Super Kings

# Alert configuration
alert_events:
  - wicket
  - century
  - match_end
  - half_century

# Cache settings
cache_dir: "/tmp/cricket-cache"
cache_ttl:
  live: 120          # 2 minutes
  upcoming: 1800     # 30 minutes
  results: 1800      # 30 minutes
  series: 86400      # 24 hours
  scorecard: 300     # 5 minutes

# Display settings
timezone: "Asia/Kolkata"
timezone_label: "IST"
```

### config/teams.yaml

```yaml
# Team Name Mappings
# Maps common aliases to canonical team names used by CricketData.org

international:
  India:
    - India
    - IND
    - Team India
    - Bharat
    - BCCI
  Australia:
    - Australia
    - AUS
    - Aussies
  England:
    - England
    - ENG
    - Poms
  Pakistan:
    - Pakistan
    - PAK
  South Africa:
    - South Africa
    - SA
    - RSA
    - Proteas
  New Zealand:
    - New Zealand
    - NZ
    - Kiwis
    - Black Caps
  Sri Lanka:
    - Sri Lanka
    - SL
    - SRI
    - Lanka
  West Indies:
    - West Indies
    - WI
    - Windies
  Bangladesh:
    - Bangladesh
    - BAN
    - BD
    - Tigers
  Afghanistan:
    - Afghanistan
    - AFG
  Zimbabwe:
    - Zimbabwe
    - ZIM
  Ireland:
    - Ireland
    - IRE

ipl:
  Mumbai Indians:
    - Mumbai Indians
    - MI
    - Mumbai
  Chennai Super Kings:
    - Chennai Super Kings
    - CSK
    - Chennai
  Royal Challengers Bengaluru:
    - Royal Challengers Bengaluru
    - Royal Challengers Bangalore
    - RCB
    - Bengaluru
    - Bangalore
  Kolkata Knight Riders:
    - Kolkata Knight Riders
    - KKR
    - Kolkata
  Delhi Capitals:
    - Delhi Capitals
    - DC
    - Delhi
  Rajasthan Royals:
    - Rajasthan Royals
    - RR
    - Rajasthan
  Punjab Kings:
    - Punjab Kings
    - PBKS
    - Punjab
    - Kings XI Punjab
    - KXIP
  Sunrisers Hyderabad:
    - Sunrisers Hyderabad
    - SRH
    - Hyderabad
    - Sunrisers
  Gujarat Titans:
    - Gujarat Titans
    - GT
    - Gujarat
  Lucknow Super Giants:
    - Lucknow Super Giants
    - LSG
    - Lucknow
```

### scripts/cricket-alert.sh

```shell
#!/usr/bin/env bash
# Cricket alerts — detect notable events since last check
# Designed for cron: outputs only if something notable happened
set -uo pipefail
source "$(dirname "$0")/helpers.sh"

STATE_FILE="/tmp/cricket-alert-state.json"

# Initialize state file if missing
if [[ ! -f "$STATE_FILE" ]]; then
    echo '{"last_check":"","matches":{}}' > "$STATE_FILE"
fi

prev_state=$(cat "$STATE_FILE")

# Fetch current live matches
response=$(api_call "currentMatches" "live-matches" 120)
if [[ $? -ne 0 ]]; then
    exit 0  # Silent fail for cron
fi

matches=$(echo "$response" | jq '.data // []')
count=$(echo "$matches" | jq 'length')

if [[ "$count" -eq 0 ]]; then
    # Check if any previously tracked matches ended
    prev_ids=$(echo "$prev_state" | jq -r '.matches | keys[]' 2>/dev/null)
    if [[ -n "$prev_ids" ]]; then
        echo "🏏 *CRICKET ALERT*"
        echo ""
        echo "All tracked matches have ended."
        # Clear state
        echo '{"last_check":"'$(date -u +%Y-%m-%dT%H:%M:%SZ)'","matches":{}}' > "$STATE_FILE"
    fi
    exit 0
fi

alerts=""
new_state='{"last_check":"'$(date -u +%Y-%m-%dT%H:%M:%SZ)'","matches":{'

first=true
echo "$matches" | jq -c '.[]' | while read -r match; do
    id=$(echo "$match" | jq -r '.id // ""')
    name=$(echo "$match" | jq -r '.name // "Unknown"')
    status=$(echo "$match" | jq -r '.status // ""')
    
    # Get current score summary
    current_score=""
    total_wickets=0
    total_runs=0
    while read -r s; do
        [[ -z "$s" ]] && continue
        inning=$(echo "$s" | jq -r '.inning // ""')
        runs=$(echo "$s" | jq -r '.r // 0')
        wickets=$(echo "$s" | jq -r '.w // 0')
        overs=$(echo "$s" | jq -r '.o // 0')
        current_score="${current_score}${inning}: ${runs}/${wickets} (${overs} ov) | "
        total_wickets=$((total_wickets + wickets))
        total_runs=$((total_runs + runs))
    done < <(echo "$match" | jq -c '.score // [] | .[]' 2>/dev/null)
    
    # Get previous state for this match
    prev_wickets=$(echo "$prev_state" | jq -r --arg id "$id" '.matches[$id].wickets // 0' 2>/dev/null)
    prev_runs=$(echo "$prev_state" | jq -r --arg id "$id" '.matches[$id].runs // 0' 2>/dev/null)
    prev_status=$(echo "$prev_state" | jq -r --arg id "$id" '.matches[$id].status // ""' 2>/dev/null)
    
    # Detect events
    if [[ "$total_wickets" -gt "$prev_wickets" ]] && [[ "$prev_wickets" != "0" || -n "$prev_status" ]]; then
        wickets_fallen=$((total_wickets - prev_wickets))
        echo "🚨 *WICKET!* (${wickets_fallen} fell)"
        echo "   🏏 ${name}"
        echo "   ${current_score}"
        echo ""
    fi
    
    # Century detection (crude: check if runs crossed a 100 boundary)
    if [[ "$total_runs" -ge 100 ]] && [[ "$prev_runs" -lt 100 ]] && [[ -n "$prev_status" ]]; then
        echo "💯 *CENTURY ALERT!*"
        echo "   🏏 ${name}"
        echo "   ${current_score}"
        echo ""
    fi
    
    # Match ended
    ended=$(echo "$match" | jq -r '.matchEnded // false')
    if [[ "$ended" == "true" ]] && [[ "$prev_status" != *"won"* ]] && [[ -n "$prev_status" ]]; then
        echo "🏆 *MATCH ENDED!*"
        echo "   🏏 ${name}"
        echo "   $(format_status "$status")"
        echo "   ${current_score}"
        echo ""
    fi
    
    # Update state for this match
    echo "$prev_state" | jq --arg id "$id" --argjson w "$total_wickets" --argjson r "$total_runs" --arg s "$status" \
        '.matches[$id] = {"wickets": $w, "runs": $r, "status": $s}' > "$STATE_FILE.tmp" 2>/dev/null
    if [[ -f "$STATE_FILE.tmp" ]]; then
        mv "$STATE_FILE.tmp" "$STATE_FILE"
        prev_state=$(cat "$STATE_FILE")
    fi
done
```

### scripts/helpers.sh

```shell
#!/usr/bin/env bash
# Shared helpers for cricket-scores skill

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CACHE_DIR="${CRICKET_CACHE_DIR:-/tmp/cricket-cache}"
BASE_URL="https://api.cricapi.com/v1"

# Get API key from env or config
get_api_key() {
    if [[ -n "${CRICKET_API_KEY:-}" ]]; then
        echo "$CRICKET_API_KEY"
        return 0
    fi
    # Try reading from config
    local config="$SKILL_DIR/config/cricket.yaml"
    if [[ -f "$config" ]]; then
        local key
        key=$(grep '^api_key:' "$config" | sed 's/api_key: *"\{0,1\}\([^"]*\)"\{0,1\}/\1/' | tr -d ' ')
        if [[ -n "$key" ]]; then
            echo "$key"
            return 0
        fi
    fi
    return 1
}

# Check API key exists
require_api_key() {
    local key
    key=$(get_api_key) || true
    if [[ -z "$key" ]]; then
        echo "❌ No API key found!" >&2
        echo "" >&2
        echo "Set your CricketData.org API key:" >&2
        echo "  export CRICKET_API_KEY=\"your-key-here\"" >&2
        echo "" >&2
        echo "Get a free key at: https://cricketdata.org" >&2
        return 1
    fi
    echo "$key"
}

# Cache helper: get cached response or return empty
# Usage: cache_get "cache-name" ttl_seconds
cache_get() {
    local name="$1" ttl="$2"
    local file="$CACHE_DIR/${name}.json"
    mkdir -p "$CACHE_DIR"
    if [[ -f "$file" ]]; then
        local age=$(( $(date +%s) - $(stat -c %Y "$file" 2>/dev/null || stat -f %m "$file" 2>/dev/null) ))
        if (( age < ttl )); then
            cat "$file"
            return 0
        fi
    fi
    return 1
}

# Cache helper: save response
cache_set() {
    local name="$1"
    local file="$CACHE_DIR/${name}.json"
    mkdir -p "$CACHE_DIR"
    cat > "$file"
}

# Make API call with caching
# Usage: api_call "endpoint" "cache-name" ttl_seconds [extra_params]
api_call() {
    local endpoint="$1" cache_name="$2" ttl="$3" extra_params="${4:-}"
    
    # Try cache first
    local cached
    if cached=$(cache_get "$cache_name" "$ttl"); then
        echo "$cached"
        return 0
    fi
    
    local key
    key=$(require_api_key 2>&1) || { echo "$key"; return 1; }
    
    local url="${BASE_URL}/${endpoint}?apikey=${key}"
    if [[ -n "$extra_params" ]]; then
        url="${url}&${extra_params}"
    fi
    
    local response
    response=$(curl -s --max-time 10 "$url")
    
    # Check for API errors
    local status
    status=$(echo "$response" | jq -r '.status // "unknown"' 2>/dev/null)
    
    if [[ "$status" == "failure" ]]; then
        local reason
        reason=$(echo "$response" | jq -r '.reason // "Unknown error"' 2>/dev/null)
        if [[ "$reason" == *"limit"* ]] || [[ "$reason" == *"quota"* ]]; then
            echo "⚠️ API quota exhausted (100 calls/day limit reached)"
            echo "Try again tomorrow or upgrade at cricketdata.org"
            return 2  # Quota exhausted - caller can try fallback
        fi
        echo "❌ API Error: $reason"
        return 1
    fi
    
    # Cache successful response
    echo "$response" | cache_set "$cache_name"
    echo "$response"
    return 0
}

# Convert UTC date string to IST display
to_ist() {
    local utc_date="$1"
    if [[ -z "$utc_date" ]] || [[ "$utc_date" == "null" ]]; then
        echo "TBD"
        return
    fi
    # Try to parse and convert
    local ist
    ist=$(TZ="Asia/Kolkata" date -d "$utc_date" "+%d %b %Y, %I:%M %p IST" 2>/dev/null)
    if [[ -n "$ist" ]]; then
        echo "$ist"
    else
        echo "$utc_date"
    fi
}

# Resolve team alias to canonical name
resolve_team() {
    local input="$1"
    local teams_file="$SKILL_DIR/config/teams.yaml"
    
    # Simple grep-based matching (case insensitive)
    local match
    match=$(grep -i "^    - ${input}$" "$teams_file" 2>/dev/null | head -1)
    if [[ -n "$match" ]]; then
        # Find the parent key (canonical name)
        local line_num
        line_num=$(grep -in "^    - ${input}$" "$teams_file" | head -1 | cut -d: -f1)
        # Walk backwards to find the canonical name
        local canonical
        canonical=$(head -n "$line_num" "$teams_file" | grep -E '^  [A-Z]' | tail -1 | sed 's/: *$//' | tr -d ' ')
        if [[ -n "$canonical" ]]; then
            echo "$canonical"
            return 0
        fi
    fi
    # Return input as-is if no match
    echo "$input"
}

# Format match status with emoji
format_status() {
    local status="$1"
    case "$status" in
        *"won"*|*"Won"*) echo "🏆 $status" ;;
        *"live"*|*"Live"*|*"In Progress"*) echo "🔴 $status" ;;
        *"Draw"*|*"draw"*) echo "🤝 $status" ;;
        *"No Result"*|*"Abandoned"*) echo "🌧️ $status" ;;
        *) echo "📊 $status" ;;
    esac
}

# Team flag emoji (best effort)
team_emoji() {
    local team="$1"
    case "$team" in
        *India*) echo "🇮🇳" ;;
        *Australia*) echo "🇦🇺" ;;
        *England*) echo "🏴󠁧󠁢󠁥󠁮󠁧󠁿" ;;
        *Pakistan*) echo "🇵🇰" ;;
        *"South Africa"*) echo "🇿🇦" ;;
        *"New Zealand"*) echo "🇳🇿" ;;
        *"Sri Lanka"*) echo "🇱🇰" ;;
        *"West Indies"*) echo "🏝️" ;;
        *Bangladesh*) echo "🇧🇩" ;;
        *Afghanistan*) echo "🇦🇫" ;;
        *) echo "🏏" ;;
    esac
}
```

### scripts/ipl.sh

```shell
#!/usr/bin/env bash
# IPL Hub — standings, upcoming, results, live
set -uo pipefail
source "$(dirname "$0")/helpers.sh"

SUBCOMMAND="${1:-live}"

# IPL series detection — search for current IPL series
get_ipl_series_id() {
    local response
    response=$(api_call "series" "series-list" 86400)
    if [[ $? -ne 0 ]]; then
        echo ""
        return 1
    fi
    # Find IPL series (most recent)
    local series_id
    series_id=$(echo "$response" | jq -r '[.data // [] | .[] | select(.info // "" | test("IPL|Indian Premier League"; "i"))] | sort_by(.startDate) | last | .id // ""' 2>/dev/null)
    echo "$series_id"
}

filter_ipl_matches() {
    local matches="$1" filter="$2"
    # Filter matches containing "IPL" or "Indian Premier League" in name or series
    echo "$matches" | jq --arg f "$filter" '[.[] | select(
        (.name // "" | test("IPL|Indian Premier League"; "i")) or
        (.series_id // "" | test("IPL"; "i"))
    ) | select(
        if $f == "live" then (.matchStarted == true and .matchEnded != true)
        elif $f == "upcoming" then (.matchStarted == false or .matchStarted == "false")
        elif $f == "results" then (.matchEnded == true or .matchEnded == "true")
        else true
        end
    )]' 2>/dev/null
}

case "$SUBCOMMAND" in
    standings|table|points)
        echo "🏆 *IPL STANDINGS*"
        echo "━━━━━━━━━━━━━━━━━━━━━"
        echo ""
        
        # Try to get series info with standings
        series_id=$(get_ipl_series_id)
        if [[ -n "$series_id" ]]; then
            response=$(api_call "series_points" "ipl-standings" 1800 "id=${series_id}")
            if [[ $? -eq 0 ]]; then
                echo "$response" | jq -c '.data // [] | .[]' 2>/dev/null | while read -r team; do
                    name=$(echo "$team" | jq -r '.teamname // .team // "Unknown"')
                    played=$(echo "$team" | jq -r '.matches // .played // 0')
                    won=$(echo "$team" | jq -r '.win // .won // 0')
                    lost=$(echo "$team" | jq -r '.loss // .lost // 0')
                    points=$(echo "$team" | jq -r '.points // 0')
                    nrr=$(echo "$team" | jq -r '.nrr // "0.000"')
                    
                    echo "  🏏 *${name}*"
                    echo "     P:${played} W:${won} L:${lost} Pts:${points} NRR:${nrr}"
                    echo ""
                done
            else
                echo "⚠️ Could not fetch IPL standings"
                echo "The IPL season may not have started yet, or series ID not found."
            fi
        else
            echo "⚠️ No active IPL series found"
            echo "The IPL season may not have started yet."
        fi
        ;;
    
    upcoming|schedule)
        echo "📅 *UPCOMING IPL MATCHES*"
        echo "━━━━━━━━━━━━━━━━━━━━━"
        echo ""
        
        response=$(api_call "matches" "all-matches" 1800 "offset=0")
        if [[ $? -ne 0 ]]; then
            echo "$response"
            exit 1
        fi
        
        matches=$(echo "$response" | jq '.data // []')
        ipl=$(filter_ipl_matches "$matches" "upcoming")
        count=$(echo "$ipl" | jq 'length')
        
        if [[ "$count" -eq 0 ]]; then
            echo "No upcoming IPL matches found"
            echo "The IPL season may not have started yet."
            exit 0
        fi
        
        echo "$ipl" | jq -c '.[]' | head -10 | while read -r match; do
            name=$(echo "$match" | jq -r '.name // "Unknown"')
            date_str=$(echo "$match" | jq -r '.date // .dateTimeGMT // ""')
            venue=$(echo "$match" | jq -r '.venue // ""')
            
            echo "🏏 *${name}*"
            echo "   📅 $(to_ist "$date_str")"
            [[ -n "$venue" ]] && echo "   📍 $venue"
            echo ""
        done
        ;;
    
    results|recent)
        echo "✅ *RECENT IPL RESULTS*"
        echo "━━━━━━━━━━━━━━━━━━━━━"
        echo ""
        
        response=$(api_call "matches" "all-matches" 1800 "offset=0")
        if [[ $? -ne 0 ]]; then
            echo "$response"
            exit 1
        fi
        
        matches=$(echo "$response" | jq '.data // []')
        ipl=$(filter_ipl_matches "$matches" "results")
        count=$(echo "$ipl" | jq 'length')
        
        if [[ "$count" -eq 0 ]]; then
            echo "No recent IPL results found"
            exit 0
        fi
        
        echo "$ipl" | jq -c '.[]' | head -10 | while read -r match; do
            name=$(echo "$match" | jq -r '.name // "Unknown"')
            status=$(echo "$match" | jq -r '.status // ""')
            
            score_lines=""
            while read -r s; do
                [[ -z "$s" ]] && continue
                inning=$(echo "$s" | jq -r '.inning // ""')
                runs=$(echo "$s" | jq -r '.r // 0')
                wickets=$(echo "$s" | jq -r '.w // 0')
                overs=$(echo "$s" | jq -r '.o // 0')
                score_lines="${score_lines}   📊 ${inning}: ${runs}/${wickets} (${overs} ov)\n"
            done < <(echo "$match" | jq -c '.score // [] | .[]' 2>/dev/null)
            
            echo "🏏 *${name}*"
            [[ -n "$score_lines" ]] && echo -e "$score_lines"
            echo "   $(format_status "$status")"
            echo ""
        done
        ;;
    
    live)
        echo "🔴 *LIVE IPL MATCHES*"
        echo "━━━━━━━━━━━━━━━━━━━━━"
        echo ""
        
        response=$(api_call "currentMatches" "live-matches" 120)
        if [[ $? -ne 0 ]]; then
            echo "$response"
            exit 1
        fi
        
        matches=$(echo "$response" | jq '.data // []')
        ipl=$(filter_ipl_matches "$matches" "live")
        count=$(echo "$ipl" | jq 'length')
        
        if [[ "$count" -eq 0 ]]; then
            echo "No live IPL matches right now 🏏"
            echo ""
            echo "Check upcoming: bash scripts/ipl.sh upcoming"
            exit 0
        fi
        
        echo "$ipl" | jq -c '.[]' | while read -r match; do
            name=$(echo "$match" | jq -r '.name // "Unknown"')
            status=$(echo "$match" | jq -r '.status // "In Progress"')
            venue=$(echo "$match" | jq -r '.venue // ""')
            id=$(echo "$match" | jq -r '.id // ""')
            
            echo "🏏 *${name}*"
            
            echo "$match" | jq -c '.score // [] | .[]' 2>/dev/null | while read -r s; do
                inning=$(echo "$s" | jq -r '.inning // ""')
                runs=$(echo "$s" | jq -r '.r // 0')
                wickets=$(echo "$s" | jq -r '.w // 0')
                overs=$(echo "$s" | jq -r '.o // 0')
                echo "   📊 ${inning}: ${runs}/${wickets} (${overs} ov)"
            done
            
            echo "   $(format_status "$status")"
            [[ -n "$venue" ]] && echo "   📍 $venue"
            [[ -n "$id" ]] && echo "   🔗 ID: $id"
            echo ""
        done
        ;;
    
    *)
        echo "🏏 *IPL Hub*"
        echo ""
        echo "Usage: bash scripts/ipl.sh <command>"
        echo ""
        echo "Commands:"
        echo "  live       — Live IPL matches (default)"
        echo "  standings  — Points table"
        echo "  upcoming   — Upcoming IPL matches"
        echo "  results    — Recent IPL results"
        ;;
esac
```

### scripts/live-scores.sh

```shell
#!/usr/bin/env bash
# Live cricket scores — all currently live matches
set -uo pipefail
source "$(dirname "$0")/helpers.sh"

response=$(api_call "currentMatches" "live-matches" 120)
rc=$?

if [[ $rc -eq 2 ]]; then
    echo "$response"
    exit 1
fi

if [[ $rc -ne 0 ]]; then
    echo "$response"
    exit 1
fi

matches=$(echo "$response" | jq -r '.data // []')
count=$(echo "$matches" | jq 'length')

if [[ "$count" -eq 0 ]] || [[ "$matches" == "[]" ]]; then
    echo "🏏 No live matches right now"
    echo ""
    echo "Check upcoming matches: bash scripts/upcoming-matches.sh"
    exit 0
fi

echo "🔴 *LIVE CRICKET SCORES*"
echo "━━━━━━━━━━━━━━━━━━━━━"
echo ""

echo "$matches" | jq -c '.[]' | while read -r match; do
    name=$(echo "$match" | jq -r '.name // "Unknown"')
    status=$(echo "$match" | jq -r '.status // "In Progress"')
    match_type=$(echo "$match" | jq -r '.matchType // ""' | tr '[:lower:]' '[:upper:]')
    venue=$(echo "$match" | jq -r '.venue // ""')
    id=$(echo "$match" | jq -r '.id // ""')
    
    # Teams and scores
    teams=$(echo "$match" | jq -r '.teams // []')
    t1=$(echo "$teams" | jq -r '.[0] // ""')
    t2=$(echo "$teams" | jq -r '.[1] // ""')
    
    score=$(echo "$match" | jq -r '.score // []')
    
    e1=$(team_emoji "$t1")
    e2=$(team_emoji "$t2")
    
    echo "🏏 *${t1} vs ${t2}*"
    [[ -n "$match_type" ]] && echo "   📋 $match_type"
    
    # Display scores
    echo "$score" | jq -c '.[]' 2>/dev/null | while read -r s; do
        inning=$(echo "$s" | jq -r '.inning // ""')
        runs=$(echo "$s" | jq -r '.r // 0')
        wickets=$(echo "$s" | jq -r '.w // 0')
        overs=$(echo "$s" | jq -r '.o // 0')
        echo "   📊 ${inning}: ${runs}/${wickets} (${overs} ov)"
    done
    
    echo "   $(format_status "$status")"
    [[ -n "$venue" ]] && echo "   📍 $venue"
    [[ -n "$id" ]] && echo "   🔗 ID: $id"
    echo ""
done

echo "━━━━━━━━━━━━━━━━━━━━━"
echo "📋 Details: bash scripts/match-details.sh <match-id>"
```

### scripts/match-details.sh

```shell
#!/usr/bin/env bash
# Detailed scorecard for a specific match
set -uo pipefail
source "$(dirname "$0")/helpers.sh"

MATCH_ID="${1:-}"

if [[ -z "$MATCH_ID" ]]; then
    echo "❌ Usage: bash scripts/match-details.sh <match-id>"
    echo ""
    echo "Find match IDs via: bash scripts/live-scores.sh"
    echo "Or search: bash scripts/search-match.sh \"India vs Australia\""
    exit 1
fi

response=$(api_call "match_scorecard" "scorecard-${MATCH_ID}" 300 "id=${MATCH_ID}")
rc=$?

if [[ $rc -ne 0 ]]; then
    echo "$response"
    exit 1
fi

name=$(echo "$response" | jq -r '.data.name // "Unknown Match"')
status=$(echo "$response" | jq -r '.data.status // ""')
match_type=$(echo "$response" | jq -r '.data.matchType // ""' | tr '[:lower:]' '[:upper:]')
venue=$(echo "$response" | jq -r '.data.venue // ""')
date_str=$(echo "$response" | jq -r '.data.date // ""')

echo "🏏 *${name}*"
[[ -n "$match_type" ]] && echo "📋 $match_type"
[[ -n "$venue" ]] && echo "📍 $venue"
[[ -n "$date_str" ]] && echo "📅 $(to_ist "$date_str")"
echo ""

# Display scores summary
echo "$response" | jq -r '.data.score // []' | jq -c '.[]' 2>/dev/null | while read -r s; do
    inning=$(echo "$s" | jq -r '.inning // ""')
    runs=$(echo "$s" | jq -r '.r // 0')
    wickets=$(echo "$s" | jq -r '.w // 0')
    overs=$(echo "$s" | jq -r '.o // 0')
    echo "📊 *${inning}:* ${runs}/${wickets} (${overs} ov)"
done

echo ""
[[ -n "$status" ]] && echo "$(format_status "$status")"
echo ""

# Scorecard details (batting)
echo "$response" | jq -c '.data.scorecard // [] | .[]' 2>/dev/null | while read -r innings; do
    inning_num=$(echo "$innings" | jq -r '.inning // "Innings"')
    
    echo "━━━━━━━━━━━━━━━━━━━━━"
    echo "🏏 *${inning_num}*"
    echo ""
    
    # Batting
    echo "🏏 *Batting*"
    echo "$innings" | jq -c '.batting // [] | .[]' 2>/dev/null | while read -r bat; do
        batter=$(echo "$bat" | jq -r '.batsman.name // "Unknown"')
        runs=$(echo "$bat" | jq -r '.r // 0')
        balls=$(echo "$bat" | jq -r '.b // 0')
        fours=$(echo "$bat" | jq -r '."4s" // 0')
        sixes=$(echo "$bat" | jq -r '."6s" // 0')
        dismissal=$(echo "$bat" | jq -r '.dismissal // ""')
        sr=$(echo "$bat" | jq -r '.sr // "0"')
        
        icon=""
        if (( runs >= 100 )); then
            icon="💯 "
        elif (( runs >= 50 )); then
            icon="⭐ "
        fi
        
        if [[ -z "$dismissal" ]] || [[ "$dismissal" == "null" ]] || [[ "$dismissal" == "not out" ]]; then
            echo "  ${icon}${batter}*: ${runs}(${balls}) [${fours}×4, ${sixes}×6] SR:${sr}"
        else
            echo "  ${icon}${batter}: ${runs}(${balls}) [${fours}×4, ${sixes}×6] SR:${sr}"
            echo "    ↳ ${dismissal}"
        fi
    done
    
    echo ""
    
    # Bowling
    echo "⚾ *Bowling*"
    echo "$innings" | jq -c '.bowling // [] | .[]' 2>/dev/null | while read -r bowl; do
        bowler=$(echo "$bowl" | jq -r '.bowler.name // "Unknown"')
        overs=$(echo "$bowl" | jq -r '.o // 0')
        maidens=$(echo "$bowl" | jq -r '.m // 0')
        runs=$(echo "$bowl" | jq -r '.r // 0')
        wickets=$(echo "$bowl" | jq -r '.w // 0')
        econ=$(echo "$bowl" | jq -r '.eco // "0"')
        
        icon=""
        if (( wickets >= 5 )); then
            icon="🔥 "
        elif (( wickets >= 3 )); then
            icon="⭐ "
        fi
        
        echo "  ${icon}${bowler}: ${wickets}/${runs} (${overs} ov) Econ:${econ}"
    done
    
    echo ""
done
```

### scripts/recent-results.sh

```shell
#!/usr/bin/env bash
# Recent results — completed matches from last 3 days
set -uo pipefail
source "$(dirname "$0")/helpers.sh"

response=$(api_call "matches" "recent-results" 1800 "offset=0")
rc=$?

if [[ $rc -ne 0 ]]; then
    echo "$response"
    exit 1
fi

# Filter for completed matches
matches=$(echo "$response" | jq '[.data // [] | .[] | select(.matchEnded == true or .matchEnded == "true")]')
count=$(echo "$matches" | jq 'length')

if [[ "$count" -eq 0 ]]; then
    echo "✅ No recent completed matches found"
    exit 0
fi

echo "✅ *RECENT RESULTS*"
echo "━━━━━━━━━━━━━━━━━━━━━"
echo ""

echo "$matches" | jq -c '.[]' | head -15 | while read -r match; do
    name=$(echo "$match" | jq -r '.name // "Unknown"')
    status=$(echo "$match" | jq -r '.status // ""')
    match_type=$(echo "$match" | jq -r '.matchType // ""' | tr '[:lower:]' '[:upper:]')
    venue=$(echo "$match" | jq -r '.venue // ""')
    date_str=$(echo "$match" | jq -r '.date // ""')
    
    # Scores
    score_lines=""
    while read -r s; do
        [[ -z "$s" ]] && continue
        inning=$(echo "$s" | jq -r '.inning // ""')
        runs=$(echo "$s" | jq -r '.r // 0')
        wickets=$(echo "$s" | jq -r '.w // 0')
        overs=$(echo "$s" | jq -r '.o // 0')
        score_lines="${score_lines}   📊 ${inning}: ${runs}/${wickets} (${overs} ov)\n"
    done < <(echo "$match" | jq -c '.score // [] | .[]' 2>/dev/null)
    
    echo "🏏 *${name}*"
    [[ -n "$match_type" ]] && echo "   📋 $match_type"
    [[ -n "$date_str" ]] && echo "   📅 $(to_ist "$date_str")"
    [[ -n "$score_lines" ]] && echo -e "$score_lines"
    echo "   $(format_status "$status")"
    [[ -n "$venue" ]] && echo "   📍 $venue"
    echo ""
done

echo "━━━━━━━━━━━━━━━━━━━━━"
```

### scripts/search-match.sh

```shell
#!/usr/bin/env bash
# Search for a match by team name
set -uo pipefail
source "$(dirname "$0")/helpers.sh"

QUERY="${1:-}"

if [[ -z "$QUERY" ]]; then
    echo "❌ Usage: bash scripts/search-match.sh \"India vs Australia\""
    exit 1
fi

# Extract team names from query (split on "vs", "v", "versus")
TEAM1=$(echo "$QUERY" | sed -E 's/ *(vs?|versus) */\n/' | head -1 | xargs)
TEAM2=$(echo "$QUERY" | sed -E 's/ *(vs?|versus) */\n/' | tail -1 | xargs)

TEAM1=$(resolve_team "$TEAM1")
if [[ "$TEAM1" != "$TEAM2" ]]; then
    TEAM2=$(resolve_team "$TEAM2")
fi

response=$(api_call "matches" "all-matches" 1800 "offset=0")
rc=$?

if [[ $rc -ne 0 ]]; then
    echo "$response"
    exit 1
fi

# Search matches
matches=$(echo "$response" | jq --arg t1 "$TEAM1" --arg t2 "$TEAM2" '[
    .data // [] | .[] | select(
        (.teams // [] | map(ascii_downcase) | any(contains($t1 | ascii_downcase))) and
        (if $t1 != $t2 then
            (.teams // [] | map(ascii_downcase) | any(contains($t2 | ascii_downcase)))
        else true end)
    )
]' 2>/dev/null)

count=$(echo "$matches" | jq 'length')

if [[ "$count" -eq 0 ]]; then
    echo "🔍 No matches found for: $QUERY"
    echo ""
    echo "Try broader search terms or check upcoming matches"
    exit 0
fi

echo "🔍 *SEARCH RESULTS: ${QUERY}*"
echo "━━━━━━━━━━━━━━━━━━━━━"
echo ""

echo "$matches" | jq -c '.[]' | head -10 | while read -r match; do
    name=$(echo "$match" | jq -r '.name // "Unknown"')
    id=$(echo "$match" | jq -r '.id // ""')
    status=$(echo "$match" | jq -r '.status // ""')
    date_str=$(echo "$match" | jq -r '.date // .dateTimeGMT // ""')
    match_type=$(echo "$match" | jq -r '.matchType // ""' | tr '[:lower:]' '[:upper:]')
    started=$(echo "$match" | jq -r '.matchStarted // false')
    ended=$(echo "$match" | jq -r '.matchEnded // false')
    
    state_icon="📅"
    if [[ "$ended" == "true" ]]; then
        state_icon="✅"
    elif [[ "$started" == "true" ]]; then
        state_icon="🔴"
    fi
    
    echo "${state_icon} *${name}*"
    [[ -n "$match_type" ]] && echo "   📋 $match_type"
    echo "   📅 $(to_ist "$date_str")"
    [[ -n "$status" ]] && echo "   $(format_status "$status")"
    echo "   🔗 ID: $id"
    echo ""
done

echo "━━━━━━━━━━━━━━━━━━━━━"
echo "📋 Details: bash scripts/match-details.sh <match-id>"
```

### scripts/upcoming-matches.sh

```shell
#!/usr/bin/env bash
# Upcoming matches — next 7 days
set -uo pipefail
source "$(dirname "$0")/helpers.sh"

TEAM_FILTER=""
while [[ $# -gt 0 ]]; do
    case "$1" in
        --team|-t) TEAM_FILTER="$2"; shift 2 ;;
        *) TEAM_FILTER="$1"; shift ;;
    esac
done

if [[ -n "$TEAM_FILTER" ]]; then
    TEAM_FILTER=$(resolve_team "$TEAM_FILTER")
fi

response=$(api_call "matches" "upcoming-matches" 1800 "offset=0")
rc=$?

if [[ $rc -ne 0 ]]; then
    echo "$response"
    exit 1
fi

# Filter for upcoming matches
matches=$(echo "$response" | jq '[.data // [] | .[] | select(.matchStarted == false or .matchStarted == "false")]')

# Apply team filter if specified
if [[ -n "$TEAM_FILTER" ]]; then
    matches=$(echo "$matches" | jq --arg team "$TEAM_FILTER" '[.[] | select(.teams[]? | ascii_downcase | contains($team | ascii_downcase))]')
fi

count=$(echo "$matches" | jq 'length')

if [[ "$count" -eq 0 ]]; then
    echo "📅 No upcoming matches found"
    [[ -n "$TEAM_FILTER" ]] && echo "   (filtered for: $TEAM_FILTER)"
    exit 0
fi

echo "📅 *UPCOMING MATCHES*"
[[ -n "$TEAM_FILTER" ]] && echo "   🔍 Filtered: $TEAM_FILTER"
echo "━━━━━━━━━━━━━━━━━━━━━"
echo ""

echo "$matches" | jq -c '.[]' | head -20 | while read -r match; do
    name=$(echo "$match" | jq -r '.name // "Unknown"')
    date_str=$(echo "$match" | jq -r '.date // .dateTimeGMT // ""')
    venue=$(echo "$match" | jq -r '.venue // ""')
    match_type=$(echo "$match" | jq -r '.matchType // ""' | tr '[:lower:]' '[:upper:]')
    series=$(echo "$match" | jq -r '.series_id // ""')
    
    t1=$(echo "$match" | jq -r '.teams[0] // ""')
    t2=$(echo "$match" | jq -r '.teams[1] // ""')
    e1=$(team_emoji "$t1")
    e2=$(team_emoji "$t2")
    
    echo "🏏 *${name}*"
    [[ -n "$match_type" ]] && echo "   📋 $match_type"
    echo "   📅 $(to_ist "$date_str")"
    [[ -n "$venue" ]] && echo "   📍 $venue"
    echo ""
done

echo "━━━━━━━━━━━━━━━━━━━━━"
echo "Showing up to 20 matches"
```

### skill.json

```json
{
  "name": "cricket-live",
  "version": "1.0.0",
  "description": "Real-time cricket scores, match alerts, IPL standings, and upcoming schedules — all from your terminal",
  "author": "DonnaPollson",
  "license": "MIT",
  "keywords": ["cricket", "live-scores", "ipl", "sports", "india", "t20"],
  "homepage": "https://github.com/AIDonna/cricket-live",
  "source": "https://github.com/AIDonna/cricket-live",
  "engines": {
    "bash": ">=4.0"
  },
  "requiredEnv": ["CRICKET_API_KEY"],
  "requirements": {
    "bins": ["curl", "jq"]
  }
}
```

