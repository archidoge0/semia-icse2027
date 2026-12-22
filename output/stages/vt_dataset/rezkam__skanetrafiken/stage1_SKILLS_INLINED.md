---
name: skanetrafiken
description: Skåne public transport trip planner (Skånetrafiken). Plans bus/train journeys with real-time delays. Supports stations, addresses, landmarks, and cross-border trips to Copenhagen.
license: MIT
compatibility: Requires curl, jq. Works with Claude Code and compatible agents.
metadata:
  author: rezkam
  version: "1.2.0"
  region: sweden
---

# Skånetrafiken Trip Planner

Plan public transport journeys in Skåne, Sweden with real-time departure information.

## Commands

### 1. Search Location

Search for stations, addresses, or points of interest.

```bash
./search-location.sh <query> [limit]
```

| Argument | Description |
|----------|-------------|
| `query` | Location name to search for |
| `limit` | Number of results to show (default: 3, max: 10) |

**Output includes:**
- `ID` - The location identifier (use this in journey search)
- `Name` - Official name of the location
- `Type` - STOP_AREA (station), ADDRESS, or POI (point of interest)
- `Area` - Region/municipality
- `Coordinates` - Latitude, longitude

**When to increase limit:**
- First result doesn't match user's intent
- User's query is ambiguous (e.g., "station", "centrum")
- Need to show user multiple options to choose from

### 2. Journey Search

Plan a journey between two locations using their IDs.

```bash
./journey.sh <from-id> <from-type> <to-id> <to-type> [datetime] [mode]
```

| Argument | Description |
|----------|-------------|
| `from-id` | Origin location ID (from search) or coordinates (`lat#lon`) |
| `from-type` | `STOP_AREA`, `ADDRESS`, `POI`, or `LOCATION` (for coordinates) |
| `to-id` | Destination location ID or coordinates |
| `to-type` | Type of destination |
| `datetime` | Optional: `"18:30"`, `"tomorrow 09:00"`, `"2026-01-15 09:00"` |
| `mode` | Optional: `"depart"` (default) or `"arrive"` |

**Important:** The Journey API only accepts `STOP_AREA` and `LOCATION` types. For `ADDRESS` or `POI` results, use the coordinates as `lat#lon` with type `LOCATION`.

---

## Understanding User Time Intent

Before searching, understand what the user wants:

### Intent Types

| User Says | Intent | How to Query |
|-----------|--------|--------------|
| "now", "next bus", "how do I get to" | **Travel Now** | No datetime parameter |
| "in 30 minutes", "in 1 hour", "after lunch" | **Depart Later** | Calculate time, use `depart` mode |
| "around 15:00", "sometime afternoon" | **Around Time** | Query with offset (see below) |
| "arrive by 18:00", "need to be there at 9" | **Arrive By** | Use `arrive` mode |
| "tomorrow morning", "on Friday at 10" | **Future Time** | Use specific datetime |

### Handling "Around Time" Queries

When user wants options "around" a time, query 15-30 minutes earlier to show options before and after:

```bash
# User: "I want to travel around 15:00"
# Query at 14:30 to get options spanning 14:30-16:00+
./journey.sh ... "14:30" depart
```

### Relative Time Calculations

Convert relative times to absolute:

| User Says | Current: 14:00 | Query Time |
|-----------|----------------|------------|
| "in 30m" | → | "14:30" |
| "in 1h" | → | "15:00" |
| "in 2 hours" | → | "16:00" |

---

## LLM Response Formatting

When presenting journey results to users, use these emojis and formatting guidelines.

### Emoji Reference

| Emoji | Use For |
|-------|---------|
| 🚂 | Train (Pågatåg, Öresundståg) |
| 🚌 | Bus |
| 🚇 | Metro (Copenhagen) |
| 🚋 | Tram |
| ⛴️ | Ferry |
| 🚶 | Walking segment |
| ⏱️ | Time/duration |
| 🕐 | Departure time |
| 🏁 | Arrival time |
| 📍 | Stop/station |
| 🏠 | Origin (home/start) |
| 🎯 | Destination |
| ⚠️ | Delay or disruption |
| ✅ | On time |
| 🔄 | Transfer/change |
| 🛤️ | Platform/track |

### Response Structure

**Always include these key elements from the tool output:**

1. **When to leave** - The actual time user needs to start (including walking)
2. **Walking segments** - Distance and time for any walking
3. **Transport departure** - When the bus/train actually leaves
4. **Arrival time** - When user reaches destination
5. **Any delays** - Show deviation from schedule

### Example Response Format

**For a simple direct journey:**
```
🏠 **Leave home at 09:00**

🚶 Walk 450m to Möllevångstorget (5 min)

📍 **Möllevångstorget** → 🎯 **Malmö C**
🚌 Bus 5 departs 09:07 from Möllevångstorget
🏁 Arrives 09:18 at Malmö C

⏱️ Total: 18 min
```

**For a journey with transfer:**
```
🏠 **Leave at 08:45**

🚶 Walk 300m to Västra Hamnen (4 min)

📍 **Västra Hamnen** → 🔄 **Malmö C** → 🎯 **Lund C**

**Leg 1:**
🚌 Bus 2 departs 08:51 [🛤️ Läge A]
🏁 Arrives Malmö C 09:05

🔄 Transfer at Malmö C (6 min)

**Leg 2:**
🚂 Pågatåg departs 09:11 [🛤️ Spår 4]
🏁 Arrives Lund C 09:23

⏱️ Total: 38 min | 🔄 1 change
```

**With delays:**
```
🕐 **Depart 14:30** from Triangeln

🚂 Öresundståg 1042 → København H
⚠️ +8 min delay (expected 14:38 instead of 14:30)
🏁 Arrives ~15:25 (normally 15:17)
```

### Walking Segment Details

**CRITICAL: Always show walking details from the tool output:**

- Distance in meters (from `line.distance`)
- Include walking in the "leave time" calculation
- Show walking at start AND end of journey

Example tool output:
```
→ WALK 450m from Kalendegatan to Möllevångstorget
```

Format as:
```
🚶 Walk 450m to Möllevångstorget (~5 min)
```

Walk time estimate: ~100m per minute (normal walking speed)

### Presenting Multiple Options

When showing journey options, make timing crystal clear:

```
I found 3 options for you:

**Option 1 - Leave now (09:00)** ✅ Recommended
🚶 5 min walk → 🚌 Bus 5 at 09:07 → arrives 09:25
⏱️ Total: 25 min

**Option 2 - Leave in 15m (09:15)**
🚶 5 min walk → 🚌 Bus 5 at 09:22 → arrives 09:40
⏱️ Total: 25 min

**Option 3 - Leave in 30m (09:30)**
🚶 5 min walk → 🚂 Train at 09:37 → arrives 09:48
⏱️ Total: 18 min | Faster but later departure
```

### Time Offset Notation

Use clear notation for departure times:

| Notation | Meaning |
|----------|---------|
| "now" | Immediately |
| "in 15m" | 15 minutes from now |
| "in 1h" | 1 hour from now |
| "at 14:30" | Specific time |

---

## LLM Workflow: How to Plan a Trip

Follow this workflow when a user asks for a trip:

### Step 1: Understand Time Intent

Parse what the user wants:
- **"How do I get to..."** → Travel now
- **"I need to be there at 18:00"** → Arrive mode
- **"Sometime around 3pm"** → Query 14:30, show range
- **"In about an hour"** → Calculate from current time

### Step 2: Search for Both Locations

Search for origin and destination separately:

```bash
./search-location.sh "Malmö C"
./search-location.sh "Emporia"
```

### Step 3: Validate Search Results

**Check each result carefully:**

1. **Exact or close match?** - If the name matches what the user asked for, proceed.

2. **Multiple results returned?** - The script shows up to 10 matches. If the first result isn't clearly correct, ask the user to confirm.

3. **Name significantly different?** - If user asked for "the mall near Hyllie" and result shows "Emporia", confirm with user: "I found Emporia shopping center near Hyllie. Is this correct?"

4. **No results found?** - Try alternative strategies (see below).

### Step 4: Handle Ambiguous or Failed Searches

**When results don't match or are ambiguous, ask clarifying questions:**

```
I searched for "centrum" and found multiple locations:
1. Malmö Centrum (bus stop)
2. Lund Centrum (bus stop)
3. Helsingborg Centrum (bus stop)

Which one did you mean?
```

**When no results are found, try these strategies:**

1. **Try with city name for addresses:**
   ```bash
   # If "Storgatan 10" fails, try:
   ./search-location.sh "Storgatan 10, Malmö"
   ```

2. **Try official station names:**
   ```bash
   # If "Malmö station" fails, try:
   ./search-location.sh "Malmö C"
   ```

3. **Try landmark name only (without city):**
   ```bash
   # If "Emporia, Malmö" fails, try:
   ./search-location.sh "Emporia"
   ```

4. **Use coordinates as last resort:**
   - If you know the approximate location, use `lat#lon` format directly
   - Ask user: "I couldn't find that location. Can you provide the address or coordinates?"

### Step 5: Convert Types for Journey API

The Journey API only accepts:
- `STOP_AREA` - Bus/train stations (use ID directly)
- `LOCATION` - GPS coordinates as `lat#lon`

**If search returns ADDRESS or POI:**
- Use the coordinates from search result
- Format as `lat#lon` with type `LOCATION`

Example:
```bash
# Search returns: ID: 123, Type: ADDRESS, Coordinates: 55.605, 13.003
# Use in journey as:
./journey.sh "55.605#13.003" LOCATION 9021012080000000 STOP_AREA
```

### Step 6: Execute Journey Search

Once you have confirmed IDs/coordinates for both locations:

```bash
./journey.sh <from-id> <from-type> <to-id> <to-type> [datetime] [mode]
```

### Step 7: Format Response with Emojis

Use the emoji guide above to present results clearly. **Always use actual numbers from the tool output - never speculate or estimate.**

---

## Query Formatting Rules

**The search API is sensitive to formatting. Follow these rules:**

### Landmarks and POIs: Name Only

Use the landmark name WITHOUT city name.

```bash
# CORRECT
./search-location.sh "Emporia"
./search-location.sh "Triangeln"
./search-location.sh "Turning Torso"

# WRONG - city name breaks POI search
./search-location.sh "Emporia, Malmö"        # May return wrong location!
./search-location.sh "Triangeln, Malmö"      # Unnecessary, may fail
```

### Street Addresses: Include City

Include city name for better accuracy.

```bash
# CORRECT
./search-location.sh "Kalendegatan 12, Malmö"
./search-location.sh "Storgatan 25, Lund"
./search-location.sh "Drottninggatan 5, Helsingborg"

# RISKY - may be ambiguous
./search-location.sh "Kalendegatan 12"       # Works if unambiguous
```

### Train Stations: Use Official Names

Use "C" suffix for central stations.

```bash
# CORRECT
./search-location.sh "Malmö C"
./search-location.sh "Lund C"
./search-location.sh "Helsingborg C"
./search-location.sh "Malmö Hyllie"
./search-location.sh "Malmö Triangeln"

# WRONG
./search-location.sh "Malmö"                 # Ambiguous!
./search-location.sh "Malmö Central"         # Not official name
./search-location.sh "Lund station"          # Not official name
```

### Copenhagen (Cross-border)

Use Danish names or common alternatives.

```bash
# All work
./search-location.sh "København H"
./search-location.sh "Nørreport"
./search-location.sh "Copenhagen Airport"
./search-location.sh "Köpenhamn"
```

---

## Examples

### Example 1: Travel Now

User: "How do I get from Malmö C to Lund C?"

```bash
./search-location.sh "Malmö C"
./search-location.sh "Lund C"
./journey.sh 9021012080000000 STOP_AREA 9021012080040000 STOP_AREA
```

**Response:**
```
🏠 **Leave now** from Malmö C

📍 **Malmö C** → 🎯 **Lund C**
🚂 Öresundståg 1324 departs 09:04 [🛤️ Spår 2b]
🏁 Arrives 09:16 at Lund C [🛤️ Spår 1]

⏱️ Total: 12 min | ✅ Direct, no changes
```

### Example 2: Address with Walking

User: "I need to go from Kalendegatan 12 in Malmö to Emporia"

```bash
./search-location.sh "Kalendegatan 12, Malmö"
./search-location.sh "Emporia"
./journey.sh "55.595#13.001" LOCATION "55.563#12.973" LOCATION
```

**Response:**
```
🏠 **Leave at 10:05**

🚶 Walk 320m to Möllevångstorget (~3 min)

📍 **Möllevångstorget** → 🎯 **Emporia**
🚌 Bus 32 departs 10:10
🏁 Arrives 10:28 at Emporia

🚶 Walk 150m to destination (~2 min)

⏱️ Total: 25 min
```

### Example 3: Arrive By Time

User: "I need to be at Copenhagen central by 18:00 tomorrow"

```bash
./search-location.sh "Malmö C"
./search-location.sh "København H"
./journey.sh 9021012080000000 STOP_AREA 9921000008600626 STOP_AREA "tomorrow 18:00" arrive
```

**Response:**
```
🎯 **Arrive by 18:00** at København H

📍 **Malmö C** → 🎯 **København H**
🚂 Öresundståg departs **17:21** [🛤️ Spår 1]
🏁 Arrives **17:56** ✅ 4 min buffer

⏱️ Journey: 35 min

💡 Leave Malmö C by 17:21 to arrive on time!
```

### Example 4: Around Time Query

User: "I want to travel to Lund around 15:00"

```bash
# Query 30 min earlier to show options around 15:00
./journey.sh 9021012080000000 STOP_AREA 9021012080040000 STOP_AREA "14:30"
```

**Response:**
```
Options around 15:00 for Malmö C → Lund C:

**Option 1 - Depart 14:34** (in 25m)
🚂 Pågatåg → arrives 14:52
⏱️ 18 min

**Option 2 - Depart 14:49** (in 40m)
🚂 Öresundståg → arrives 15:01
⏱️ 12 min

**Option 3 - Depart 15:04** (in 55m) ✅ Closest to 15:00
🚂 Pågatåg → arrives 15:22
⏱️ 18 min

Which works best for you?
```

### Example 5: Relative Time

User: "I want to leave in about an hour"

```bash
# Current time: 13:00, so query for 14:00
./journey.sh ... "14:00"
```

**Response:**
```
Options departing around 14:00 (in ~1h):

**Leave at 13:55** (in 55m)
🚶 5 min walk → 🚌 Bus 5 at 14:02 → arrives 14:25

**Leave at 14:10** (in 1h 10m)
🚶 5 min walk → 🚂 Train at 14:17 → arrives 14:35

Let me know which one works!
```

### Example 6: Journey with Delays

When tool output shows delays:
```
From: 14:30 Malmö C [+8 min late]
```

**Response:**
```
📍 **Malmö C** → 🎯 **Lund C**
🚂 Öresundståg 1042
⚠️ **Running 8 min late**
🕐 Scheduled: 14:30 → Expected: ~14:38
🏁 Arrives ~14:50 (normally 14:42)
```

---

## When to Ask Clarifying Questions

**Always ask when:**

1. **Search returns no results:**
   - "I couldn't find [location]. Could you provide more details like the full address or nearby landmarks?"

2. **Multiple plausible matches:**
   - "I found several locations matching '[query]': [list]. Which one did you mean?"

3. **Result name very different from query:**
   - "You asked for '[user query]' but the closest match I found is '[result name]'. Is this correct?"

4. **User request is vague:**
   - "From Malmö" - "Which location in Malmö? The central station (Malmö C), or a specific address?"

5. **Cross-border ambiguity:**
   - "Copenhagen" could mean different stations - confirm if they want København H (central), Airport, or another station.

6. **Time is unclear:**
   - "When do you want to travel? Now, or at a specific time?"

---

## DateTime Formats

All times are Swedish local time (CET/CEST).

| Format | Example | Meaning |
|--------|---------|---------|
| _(empty)_ | | Travel now |
| `HH:MM` | `"18:30"` | Today at 18:30 |
| `tomorrow HH:MM` | `"tomorrow 09:00"` | Tomorrow at 09:00 |
| `YYYY-MM-DD HH:MM` | `"2026-01-15 09:00"` | Specific date |

---

## Output Format

### Journey Option (Raw Tool Output)

```
══════════════════════════════════════════════════════════════
OPTION 1: Malmö C → Lund C
══════════════════════════════════════════════════════════════
Date:    2026-01-14
Depart:  09:04
Arrive:  09:16
Changes: 0

LEGS:
  → ORESUND Öresundståg 1324
    From: 09:04 Malmö C [Spår 2b]
    To:   09:16 Lund C [Spår 1]
    Direction: mot Helsingborg C
```

### Transport Types

| Type | Emoji | Description |
|------|-------|-------------|
| `TRAIN` | 🚂 | Pågatåg (regional train) |
| `ORESUND` | 🚂 | Öresundståg (cross-border train) |
| `BUS` | 🚌 | City or regional bus |
| `WALK` | 🚶 | Walking segment |
| `TRAM` | 🚋 | Tram/light rail |
| `METRO` | 🚇 | Copenhagen Metro |
| `FERRY` | ⛴️ | Ferry |

### Status Indicators

| Indicator | Emoji | Meaning |
|-----------|-------|---------|
| _(none)_ | ✅ | On time |
| `[+X min late]` | ⚠️ | Delayed |
| `[-X min early]` | ℹ️ | Running early |
| `[PASSED]` | ❌ | Already departed |
| `AVVIKELSE` | 🚨 | Service disruption |

---

## Error Handling

### "No locations found"

The search returned no results.

**Strategies:**
1. Check spelling (Swedish: å, ä, ö)
2. Try official station names with "C" for central
3. For landmarks, remove city suffix
4. For addresses, add city name
5. Ask user for clarification

### "No journeys found"

No routes available.

**Strategies:**
1. Check if service operates at that hour (late night/early morning limited)
2. Try different departure time
3. Suggest alternative nearby stops

---

## Quick Reference

| Location Type | Search Format | Journey Type |
|--------------|---------------|--------------|
| Train station | `"Malmö C"` | STOP_AREA |
| Bus stop | `"Möllevångstorget"` | STOP_AREA |
| Address | `"Street 12, City"` | Use coords → LOCATION |
| Landmark/POI | `"Emporia"` (no city!) | Use coords → LOCATION |
| Coordinates | `55.605#13.003` | LOCATION |

## [Additional Markdown]

### README.md

# Skånetrafiken Trip Planner Skill

Plan public transport journeys in Skåne, Sweden with real-time information.

An [Agent Skills](https://agentskills.io) compatible skill for AI agents.

## Installation

### Clawdhub

```bash
npx clawdhub@latest install rezkam/boring-but-good/skanetrafiken
# or: pnpm dlx clawdhub@latest install rezkam/boring-but-good/skanetrafiken
# or: bunx clawdhub@latest install rezkam/boring-but-good/skanetrafiken
```

### Claude Code

```bash
git clone https://github.com/rezkam/boring-but-good.git
cp -r boring-but-good/skanetrafiken ~/.claude/skills/skanetrafiken
```

## Requirements

- `curl` - HTTP requests
- `jq` - JSON processing

## Features

- **Two-step workflow** - Search locations first, then plan journeys with confirmed IDs
- **Smart disambiguation** - LLM can validate results and ask clarifying questions
- **Real-time delays** - Shows actual departure times with delay indicators
- **Flexible scheduling** - Travel now, depart at, or arrive by specific times
- **Platform info** - Track and platform numbers for each leg
- **Disruption alerts** - Service disruption warnings when available
- **Cross-border support** - Copenhagen trips via Öresundståg and Metro

## Commands

| Command | Purpose |
|---------|---------|
| `search-location.sh` | Find stations, addresses, or landmarks |
| `journey.sh` | Plan a journey between two locations |

## Usage

See [SKILL.md](SKILL.md) for complete usage guide, LLM workflow, query formatting rules, and examples.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rezkam",
  "slug": "skanetrafiken",
  "displayName": "Skanetrafiken Trip Planner",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1768497876687,
    "commit": "https://github.com/clawdbot/skills/commit/4055a4eade02b42e597af7e585ea4691b5cf8ec5"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1768325211061,
      "commit": "https://github.com/clawdbot/skills/commit/9c7d6fd5a31ffeb07becb964aef4dad4506ae853"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1768322184528,
      "commit": "https://github.com/clawdbot/skills/commit/be68c216e31600c376c8063ffbb24099a64d8a1d"
    }
  ]
}
```

### journey.sh

```shell
#!/bin/bash
# Plan a journey using Skånetrafiken
# Usage: ./journey.sh <from-id> <from-type> <to-id> <to-type> [datetime] [mode]
#
# Point Types:
#   STOP_AREA  - Bus/train station (ID from search-location.sh)
#   ADDRESS    - Street address (ID from search-location.sh)
#   POI        - Point of interest (ID from search-location.sh)
#   LOCATION   - Raw coordinates as "lat#lon" (e.g., "55.572401#12.927215")
#
# DateTime formats (always Swedish time - CET/CEST):
#   (none)           - Travel now
#   "18:30"          - Today at 18:30
#   "tomorrow 09:00" - Tomorrow at 09:00
#   "2026-01-15 09:00" - Specific date at 09:00
#
# Modes:
#   depart (default) - Depart at specified time
#   arrive           - Arrive by specified time
#
# Examples:
#   # STOP_AREA to STOP_AREA (station to station)
#   ./journey.sh 9021012080000000 STOP_AREA 9021012080040000 STOP_AREA
#
#   # ADDRESS to STOP_AREA (search: ./search-location.sh "Kalendegatan 12C")
#   ./journey.sh 9920012000214063 ADDRESS 9021012080000000 STOP_AREA "09:00"
#
#   # LOCATION to STOP_AREA (GPS coordinates, lat#lon format)
#   ./journey.sh "55.572401#12.927215" LOCATION 9021012080000000 STOP_AREA
#
#   # Cross-border: Malmö C to Copenhagen
#   ./journey.sh 9021012080000000 STOP_AREA 9921000008600626 STOP_AREA "18:00"

set -euo pipefail

# Cleanup temp files on exit
trap 'rm -f /tmp/skanetrafiken_response_$$.json' EXIT

# All times are Swedish (Europe/Stockholm)
SWEDISH_TZ="Europe/Stockholm"

FROM_ID="${1:-}"
FROM_TYPE="${2:-}"
TO_ID="${3:-}"
TO_TYPE="${4:-}"
DATETIME_INPUT="${5:-}"
MODE="${6:-depart}"

if [ -z "$FROM_ID" ] || [ -z "$FROM_TYPE" ] || [ -z "$TO_ID" ] || [ -z "$TO_TYPE" ]; then
    echo "Usage: $0 <from-id> <from-type> <to-id> <to-type> [datetime] [mode]"
    echo ""
    echo "Point Types:"
    echo "  STOP_AREA  - Bus/train station (use search-location.sh to find ID)"
    echo "  ADDRESS    - Street address (use search-location.sh to find ID)"
    echo "  POI        - Point of interest (use search-location.sh to find ID)"
    echo "  LOCATION   - Raw coordinates as 'lat#lon' (e.g., '55.572401#12.927215')"
    echo ""
    echo "DateTime formats:"
    echo "  18:30              - Today at 18:30"
    echo "  tomorrow 09:00     - Tomorrow at 09:00"
    echo "  YYYY-MM-DD HH:MM   - Specific date (e.g., $(date +%Y-%m)-15 09:00)"
    echo ""
    echo "Mode: 'depart' (default) or 'arrive'"
    echo ""
    echo "Examples:"
    echo "  # STOP_AREA to STOP_AREA (station to station)"
    echo "  $0 9021012080000000 STOP_AREA 9021012080040000 STOP_AREA"
    echo ""
    echo "  # ADDRESS to STOP_AREA (home to station)"
    echo "  # Search first: ./search-location.sh 'Kalendegatan 12C'"
    echo "  $0 9920012000214063 ADDRESS 9021012080000000 STOP_AREA"
    echo ""
    echo "  # LOCATION to STOP_AREA (GPS coordinates to station)"
    echo "  $0 '55.572401#12.927215' LOCATION 9021012080000000 STOP_AREA"
    echo ""
    echo "  # Cross-border: Malmö C to Copenhagen"
    echo "  $0 9021012080000000 STOP_AREA 9921000008600626 STOP_AREA"
    exit 1
fi

# URL encode the from/to IDs (handles # in coordinates)
FROM_ID_ENCODED=$(printf '%s' "$FROM_ID" | jq -sRr @uri)
TO_ID_ENCODED=$(printf '%s' "$TO_ID" | jq -sRr @uri)

# Detect platform: GNU date (Linux) or BSD date (macOS)
if date -d "2024-01-01" >/dev/null 2>&1; then
    DATE_TYPE="gnu"
else
    DATE_TYPE="bsd"
fi

# Get today's date in Swedish timezone
get_today() {
    TZ="$SWEDISH_TZ" date +%Y-%m-%d
}

# Get tomorrow's date in Swedish timezone
get_tomorrow() {
    if [[ "$DATE_TYPE" == "gnu" ]]; then
        TZ="$SWEDISH_TZ" date -d "tomorrow" +%Y-%m-%d
    else
        TZ="$SWEDISH_TZ" date -v+1d +%Y-%m-%d
    fi
}

# Convert Swedish time to UTC for API
# Input: DATE_PART (YYYY-MM-DD), TIME_PART (HH:MM)
# Output: ISO 8601 UTC datetime string
swedish_to_utc() {
    local date_part="$1"
    local time_part="$2"
    local epoch

    if [[ "$DATE_TYPE" == "gnu" ]]; then
        epoch=$(TZ="$SWEDISH_TZ" date -d "${date_part} ${time_part}" +%s)
        date -u -d "@${epoch}" +%Y-%m-%dT%H:%M:%S.000Z
    else
        epoch=$(TZ="$SWEDISH_TZ" date -j -f "%Y-%m-%d %H:%M" "${date_part} ${time_part}" +%s)
        TZ=UTC date -r "$epoch" +%Y-%m-%dT%H:%M:%S.000Z
    fi
}

# Convert UTC time from API to Swedish time for display
# Input: ISO 8601 UTC datetime string (e.g., 2026-01-12T21:12:00Z)
# Output: HH:MM in Swedish timezone
utc_to_swedish_time() {
    local utc_time="$1"
    local clean="${utc_time%.000Z}"
    clean="${clean%Z}"
    local epoch

    if [[ "$DATE_TYPE" == "gnu" ]]; then
        epoch=$(date -u -d "${clean}" +%s)
        TZ="$SWEDISH_TZ" date -d "@${epoch}" +%H:%M
    else
        epoch=$(TZ=UTC date -j -f "%Y-%m-%dT%H:%M:%S" "$clean" +%s 2>/dev/null) || {
            echo "${utc_time:11:5}"
            return
        }
        TZ="$SWEDISH_TZ" date -r "$epoch" +%H:%M
    fi
}

# Convert UTC time from API to Swedish date for display
# Input: ISO 8601 UTC datetime string
# Output: YYYY-MM-DD in Swedish timezone
utc_to_swedish_date() {
    local utc_time="$1"
    local clean="${utc_time%.000Z}"
    clean="${clean%Z}"
    local epoch

    if [[ "$DATE_TYPE" == "gnu" ]]; then
        epoch=$(date -u -d "${clean}" +%s)
        TZ="$SWEDISH_TZ" date -d "@${epoch}" +%Y-%m-%d
    else
        epoch=$(TZ=UTC date -j -f "%Y-%m-%dT%H:%M:%S" "$clean" +%s 2>/dev/null) || {
            echo "${utc_time:0:10}"
            return
        }
        TZ="$SWEDISH_TZ" date -r "$epoch" +%Y-%m-%d
    fi
}

# Build base URL
BASE_URL="https://www.skanetrafiken.se/gw-tps/api/v2/Journey"
PARAMS="fromPointId=${FROM_ID_ENCODED}&fromPointType=${FROM_TYPE}&toPointId=${TO_ID_ENCODED}&toPointType=${TO_TYPE}"
PARAMS="${PARAMS}&priority=SHORTEST_TIME&journeysAfter=5&walkSpeed=NORMAL&maxWalkDistance=2000&allowWalkToOtherStop=true"

# Handle datetime
if [ -n "$DATETIME_INPUT" ]; then
    INPUT_LOWER=$(echo "$DATETIME_INPUT" | tr '[:upper:]' '[:lower:]')

    # Extract time
    if [[ "$DATETIME_INPUT" =~ ([0-9]{1,2}:[0-9]{2}) ]]; then
        TIME_PART="${BASH_REMATCH[1]}"
    else
        echo "Error: Could not parse time from '$DATETIME_INPUT'"
        echo "Expected format: HH:MM (e.g., 09:00, 18:30)"
        exit 1
    fi

    # Determine the date
    if [[ "$INPUT_LOWER" == *"tomorrow"* ]]; then
        DATE_PART=$(get_tomorrow)
        DATE_DISPLAY="tomorrow"
    elif [[ "$DATETIME_INPUT" =~ ([0-9]{4}-[0-9]{2}-[0-9]{2}) ]]; then
        DATE_PART="${BASH_REMATCH[1]}"
        DATE_DISPLAY="$DATE_PART"
    else
        DATE_PART=$(get_today)
        DATE_DISPLAY="today"
    fi

    # Convert local time to UTC for API
    DATETIME=$(swedish_to_utc "$DATE_PART" "$TIME_PART") || {
        echo "Error: Failed to convert time to UTC"
        exit 1
    }
    PARAMS="${PARAMS}&journeyDateTime=${DATETIME}"

    if [ "$MODE" = "arrive" ]; then
        PARAMS="${PARAMS}&arrival=true"
        echo "Searching for journeys arriving by ${TIME_PART} on ${DATE_DISPLAY} (${DATE_PART})..."
    else
        PARAMS="${PARAMS}&arrival=false"
        echo "Searching for journeys departing at ${TIME_PART} on ${DATE_DISPLAY} (${DATE_PART})..."
    fi
else
    PARAMS="${PARAMS}&arrival=false"
    echo "Searching for journeys now..."
fi

echo "From: $FROM_ID ($FROM_TYPE)"
echo "To: $TO_ID ($TO_TYPE)"
echo "---"

# Make API call
HTTP_CODE=$(curl -s --max-time 30 -w "%{http_code}" --compressed "${BASE_URL}?${PARAMS}" \
    -H "search-engine-environment: TjP" \
    -H "accept: application/json" \
    -H "user-agent: skanetrafiken-agent-skill/1.1" \
    -o /tmp/skanetrafiken_response_$$.json)

if [[ "$HTTP_CODE" -ne 200 ]]; then
    echo "Error: API request failed with HTTP status ${HTTP_CODE}" >&2
    rm -f /tmp/skanetrafiken_response_$$.json
    exit 1
fi

RESPONSE=$(cat /tmp/skanetrafiken_response_$$.json)
rm -f /tmp/skanetrafiken_response_$$.json

# Validate JSON response
if ! echo "$RESPONSE" | jq empty 2>/dev/null; then
    echo "Error: Invalid JSON response from API" >&2
    exit 1
fi

# Check for API errors
ERROR=$(echo "$RESPONSE" | jq -r '.error // empty')
if [[ -n "$ERROR" ]]; then
    echo "API Error: $ERROR" >&2
    exit 1
fi

# Check journey count
JOURNEY_COUNT=$(echo "$RESPONSE" | jq '.journeys | length')

if [ "$JOURNEY_COUNT" -eq 0 ]; then
    echo "No journeys found."
    echo ""
    echo "Tips:"
    echo "  - Try a different time"
    echo "  - Check if service runs at this hour"
    echo "  - Try nearby stops"
    exit 1
fi

echo "Found $JOURNEY_COUNT journey option(s):"
echo ""

# Helper to format deviation
format_deviation() {
    local dev="$1"
    # Skip if empty, null, or non-numeric
    if [[ -z "$dev" ]] || [[ "$dev" == "null" ]] || ! [[ "$dev" =~ ^-?[0-9]+$ ]]; then
        echo ""
    elif (( dev > 0 )); then
        echo " [+${dev} min late]"
    elif (( dev < 0 )); then
        echo " [${dev} min early]"
    fi
}

# Helper to format transport type
format_type() {
    case "$1" in
        Walk) echo "WALK" ;;
        Bus) echo "BUS" ;;
        Train) echo "TRAIN" ;;
        TrainOresund) echo "ORESUND" ;;
        Tram) echo "TRAM" ;;
        Metro) echo "METRO" ;;
        Ferry) echo "FERRY" ;;
        *) echo "OTHER" ;;
    esac
}

# Extract journey data as JSON and process with proper timezone conversion
JOURNEY_DATA=$(echo "$RESPONSE" | jq -c '.journeys[:5][]')

OPTION_NUM=0
while IFS= read -r journey; do
    ((OPTION_NUM++)) || true

    # Extract basic journey info in single jq call
    IFS=$'\t' read -r FROM_NAME TO_NAME DEPART_TIME_UTC ARRIVE_TIME_UTC DEPART_DEV ARRIVE_DEV DEPART_PASSED CHANGES STATUS_TEXT < <(
        echo "$journey" | jq -r '[
            .routeLinks[0].from.name,
            .routeLinks[-1].to.name,
            .routeLinks[0].from.time,
            .routeLinks[-1].to.time,
            (.routeLinks[0].from.deviation | tostring),
            (.routeLinks[-1].to.deviation | tostring),
            (.routeLinks[0].from.passed // false | tostring),
            (.noOfChanges | tostring),
            (.deviationTag.text // "-")
        ] | @tsv'
    )
    # Handle null strings from jq
    [[ "$DEPART_DEV" == "null" ]] && DEPART_DEV=""
    [[ "$ARRIVE_DEV" == "null" ]] && ARRIVE_DEV=""
    [[ "$STATUS_TEXT" == "-" ]] && STATUS_TEXT=""

    # Convert times to local timezone
    DEPART_LOCAL=$(utc_to_swedish_time "$DEPART_TIME_UTC")
    ARRIVE_LOCAL=$(utc_to_swedish_time "$ARRIVE_TIME_UTC")
    DATE_LOCAL=$(utc_to_swedish_date "$DEPART_TIME_UTC")

    # Format deviations
    DEPART_DEV_STR=$(format_deviation "$DEPART_DEV")
    ARRIVE_DEV_STR=$(format_deviation "$ARRIVE_DEV")
    PASSED_STR=""
    [[ "$DEPART_PASSED" == "true" ]] && PASSED_STR=" [PASSED]"

    echo "══════════════════════════════════════════════════════════════"
    echo "OPTION ${OPTION_NUM}: ${FROM_NAME} → ${TO_NAME}"
    echo "══════════════════════════════════════════════════════════════"
    echo "Date:    ${DATE_LOCAL}"
    echo "Depart:  ${DEPART_LOCAL}${DEPART_DEV_STR}${PASSED_STR}"
    echo "Arrive:  ${ARRIVE_LOCAL}${ARRIVE_DEV_STR}"
    echo "Changes: ${CHANGES}"
    [[ -n "$STATUS_TEXT" ]] && echo "Status:  ⚠️  ${STATUS_TEXT}"
    echo ""
    echo "LEGS:"

    # Process each leg - extract all fields in single jq call per leg
    while IFS=$'\t' read -r LEG_TYPE WALK_DIST LINE_NAME LINE_NO LEG_FROM_TIME LEG_FROM_NAME LEG_FROM_DEV LEG_FROM_POS LEG_TO_TIME LEG_TO_NAME LEG_TO_DEV LEG_TO_POS DIRECTION; do
        # Convert placeholders to empty
        [[ "$WALK_DIST" == "-" ]] && WALK_DIST=""
        [[ "$LINE_NAME" == "-" ]] && LINE_NAME=""
        [[ "$LINE_NO" == "-" ]] && LINE_NO=""
        [[ "$LEG_FROM_DEV" == "null" ]] && LEG_FROM_DEV=""
        [[ "$LEG_FROM_POS" == "-" ]] && LEG_FROM_POS=""
        [[ "$LEG_TO_DEV" == "null" ]] && LEG_TO_DEV=""
        [[ "$LEG_TO_POS" == "-" ]] && LEG_TO_POS=""
        [[ "$DIRECTION" == "-" ]] && DIRECTION=""

        if [[ "$LEG_TYPE" == "Walk" ]]; then
            echo "  → WALK ${WALK_DIST} from ${LEG_FROM_NAME} to ${LEG_TO_NAME}"
        else
            TYPE_ICON=$(format_type "$LEG_TYPE")
            LEG_FROM_LOCAL=$(utc_to_swedish_time "$LEG_FROM_TIME")
            LEG_TO_LOCAL=$(utc_to_swedish_time "$LEG_TO_TIME")
            LEG_FROM_DEV_STR=$(format_deviation "$LEG_FROM_DEV")
            LEG_TO_DEV_STR=$(format_deviation "$LEG_TO_DEV")

            echo "  → ${TYPE_ICON} ${LINE_NAME} ${LINE_NO}"
            POS_STR=""
            [[ -n "$LEG_FROM_POS" ]] && POS_STR=" [${LEG_FROM_POS}]"
            echo "    From: ${LEG_FROM_LOCAL} ${LEG_FROM_NAME}${LEG_FROM_DEV_STR}${POS_STR}"
            POS_STR=""
            [[ -n "$LEG_TO_POS" ]] && POS_STR=" [${LEG_TO_POS}]"
            echo "    To:   ${LEG_TO_LOCAL} ${LEG_TO_NAME}${LEG_TO_DEV_STR}${POS_STR}"
            [[ -n "$DIRECTION" ]] && echo "    Direction: ${DIRECTION}"
        fi
        echo ""
    done < <(echo "$journey" | jq -r '.routeLinks[] | [
        .line.type,
        (.line.distance // "-"),
        (.line.name // "-"),
        (.line.no // "-"),
        .from.time,
        .from.name,
        (.from.deviation | tostring),
        (.from.pos // "-"),
        .to.time,
        .to.name,
        (.to.deviation | tostring),
        (.to.pos // "-"),
        (.line.towards // "-")
    ] | @tsv')

    # Check for disruptions
    DISRUPTIONS=$(echo "$journey" | jq -r '[.routeLinks[].deviations // [] | .[] | .text] | unique | .[]' 2>/dev/null)
    if [[ -n "$DISRUPTIONS" ]]; then
        echo "⚠️  DISRUPTIONS:"
        while IFS= read -r disruption; do
            echo "  • ${disruption}"
        done <<< "$DISRUPTIONS"
    fi
done <<< "$JOURNEY_DATA"
```

### search-location.sh

```shell
#!/bin/bash
# Search Skånetrafiken stops/locations by name
# Usage: ./search-location.sh <name> [limit]
#
# Returns: Point ID, Name, Type, Coordinates

set -euo pipefail

# Cleanup temp files on exit
trap 'rm -f /tmp/skanetrafiken_points_$$.json' EXIT

QUERY="${1:-}"
LIMIT="${2:-3}"

if [ -z "$QUERY" ]; then
    echo "Usage: $0 <location-name> [limit]"
    echo "  limit: Number of results to show (default: 3, max: 10)"
    echo ""
    echo "Example: $0 \"malmö c\""
    echo "Example: $0 \"lund\" 5"
    exit 1
fi

# Validate and cap limit
if ! [[ "$LIMIT" =~ ^[0-9]+$ ]] || [ "$LIMIT" -lt 1 ]; then
    LIMIT=3
elif [ "$LIMIT" -gt 10 ]; then
    LIMIT=10
fi

# URL encode the query
ENCODED_QUERY=$(printf '%s' "$QUERY" | jq -sRr @uri)

echo "Searching for: $QUERY"
echo "---"

# Make API call with error handling
HTTP_CODE=$(curl -s --max-time 30 -w "%{http_code}" --compressed "https://www.skanetrafiken.se/gw-tps/api/v2/Points?name=${ENCODED_QUERY}" \
    -H "search-engine-environment: TjP" \
    -H "accept: application/json" \
    -H "user-agent: skanetrafiken-agent-skill/1.1" \
    -o /tmp/skanetrafiken_points_$$.json)

if [[ "$HTTP_CODE" -ne 200 ]]; then
    echo "Error: API request failed with HTTP status ${HTTP_CODE}" >&2
    rm -f /tmp/skanetrafiken_points_$$.json
    exit 1
fi

RESPONSE=$(cat /tmp/skanetrafiken_points_$$.json)
rm -f /tmp/skanetrafiken_points_$$.json

# Validate JSON response
if ! echo "$RESPONSE" | jq empty 2>/dev/null; then
    echo "Error: Invalid JSON response from API" >&2
    exit 1
fi

# Check if we got results
POINT_COUNT=$(echo "$RESPONSE" | jq '.points | length // 0')

if [ "$POINT_COUNT" -eq 0 ]; then
    echo "No locations found for: $QUERY"
    echo ""
    echo "Tips:"
    echo "  - Check spelling (Swedish: å, ä, ö)"
    echo "  - Try more specific name (e.g., 'Malmö C' not 'Malmö')"
    echo "  - Try nearby landmarks"
    exit 1
fi

echo "Found $POINT_COUNT location(s):"
echo ""

# Output formatted results
echo "$RESPONSE" | jq -r --argjson limit "$LIMIT" '
    .points[:$limit][] |
    "ID: \(.id2)\nName: \(.name)\nType: \(.type)\nArea: \(.area // "Skåne")\nCoordinates: \(.lat), \(.lon)\n\(if .outsideOperatingArea == true then "⚠️  Outside Skåne operating area\n" else "" end)---"
'

# Show if more results available
SHOWN=$((LIMIT < POINT_COUNT ? LIMIT : POINT_COUNT))
if [ "$POINT_COUNT" -gt "$SHOWN" ]; then
    echo "(Showing $SHOWN of $POINT_COUNT results. Use: $0 \"$QUERY\" <limit> for more)"
fi
```

