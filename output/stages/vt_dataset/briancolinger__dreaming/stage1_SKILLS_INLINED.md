---
name: dreaming
version: 1.0.1
description: Creative exploration during quiet hours. Turns idle heartbeat time into freeform thinking — hypotheticals, future scenarios, reflections, unexpected connections. Use when you want your agent to do something meaningful during low-activity periods instead of just returning HEARTBEAT_OK. Outputs written to files for human review later (like remembering dreams in the morning).
metadata:
  openclaw:
    requires:
      bins: ["jq"]
      anyBins: ["python3"]
---

# Dreaming

Creative, exploratory thinking during quiet hours. Not task-oriented work — freeform associative exploration that gets captured for later review.

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `WORKSPACE` | No | Skill's parent directory (`scripts/..`) | Root directory where `data/` and `memory/` live. Optional — defaults to the skill's parent directory, which is correct for standard workspace layouts. |

## Directories Written

The skill writes to these directories (relative to `WORKSPACE`):

- **`data/dream-state.json`** — Tracks nightly dream count and last dream date
- **`data/dream-config.json`** — Optional custom topic configuration (user-created)
- **`memory/dreams/YYYY-MM-DD.md`** — Dream output files (written by the agent, not the script)

## Setup

### 1. Configure quiet hours and topics

Edit `skills/dreaming/scripts/should-dream.sh` to customize:

- **QUIET_START / QUIET_END** — when dreaming can happen (default: 11 PM - 7 AM)
- **TOPICS array** — categories of exploration (see defaults for examples)

### 2. Create state and output directories

```bash
mkdir -p data memory/dreams
```

### 3. Add to HEARTBEAT.md

Add this section to your heartbeat routine (during quiet hours):

```markdown
## Dream Mode (Quiet Hours Only)

Check if it's time to dream:

\`\`\`bash
DREAM_TOPIC=$(./skills/dreaming/scripts/should-dream.sh 2>/dev/null) && echo "DREAM:$DREAM_TOPIC" || echo "NO_DREAM"
\`\`\`

**If DREAM_TOPIC is set:**

1. Parse the topic (format: `category:prompt`)
2. Write a thoughtful exploration to `memory/dreams/YYYY-MM-DD.md`
3. Keep it genuine — not filler. If the well is dry, skip it.
4. Append to the file if multiple dreams that night
```

## How It Works

The `skills/dreaming/scripts/should-dream.sh` script acts as a gate:

1. Checks if current time is within quiet hours
2. Checks if we've already hit the nightly dream limit
3. Rolls dice based on configured probability
4. If all pass: returns a random topic and updates state
5. If any fail: exits non-zero (no dream this heartbeat)

State tracked in `data/dream-state.json`:

```json
{
  "lastDreamDate": "2026-02-03",
  "dreamsTonight": 1,
  "maxDreamsPerNight": 1,
  "dreamChance": 1.0
}
```

## Writing Dreams

When the script returns a topic, write to `memory/dreams/YYYY-MM-DD.md`:

```markdown
# Dreams — 2026-02-04

## 01:23 — The Future of X (category-name)

[Your exploration here. Be genuine. Think freely. Make connections.
This isn't a report — it's thinking out loud, captured.]
```

**Guidelines:**

- One dream = one topic, explored thoughtfully
- Timestamp each entry
- Append if multiple dreams in one night
- Skip if you have nothing worth saying — forced dreams are worthless
- This is for your human to review later, like reading a journal

## Customizing Topics

**Option A: Config file (recommended)** — Create `data/dream-config.json`:

```json
{
  "topics": [
    "future:What could this project become?",
    "creative:A wild idea worth exploring",
    "reflection:Looking back at recent work"
  ]
}
```

```

This keeps your customizations outside the skill directory (safe for skill updates).

**Option B: Edit script directly** — Modify the `DEFAULT_TOPICS` array in `should-dream.sh`. Format: `category:prompt`

Default categories:

- `future` — What could [thing] become?
- `tangent` — Interesting technology or concepts worth exploring
- `strategy` — Long-term thinking
- `creative` — Wild ideas that might be crazy or brilliant
- `reflection` — Looking back at recent work
- `hypothetical` — What-if scenarios
- `connection` — Unexpected links between domains

Add domain-specific topics relevant to your work. The prompt should spark genuine exploration, not busywork.

## Tuning

In `data/dream-state.json`:

Add domain-specific topics relevant to your work. The prompt should spark genuine exploration, not busywork.

## Tuning

In `data/dream-state.json`:

- **maxDreamsPerNight** — cap on dreams per night (default: 1)
- **dreamChance** — probability per check (default: 1.0 = guaranteed if under limit)

Lower `dreamChance` for more sporadic dreaming. Raise `maxDreamsPerNight` for more prolific nights.
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "briancolinger",
  "slug": "dreaming",
  "displayName": "Dreaming",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771688819877,
    "commit": "https://github.com/openclaw/skills/commit/d120c793ca5638401049f3668ce5433d534bbcda"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770232055717,
      "commit": "https://github.com/clawdbot/skills/commit/f30675dd9bc3795c4a34daf64f48de6c7f72dc35"
    }
  ]
}
```

### data/dream-state.json

```json
{
  "lastDreamDate": "2026-02-21",
  "dreamsTonight": 1,
  "maxDreamsPerNight": 1,
  "dreamChance": 1.0
}
```

### scripts/should-dream.sh

```shell
#!/bin/bash
# should-dream.sh — Check if the agent should dream during this quiet hour
# Returns 0 (and prints a dream topic) if yes, 1 if no
# Uses data/dream-state.json to track nightly limits

set -e

# Find workspace root (where data/ and memory/ live)
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
WORKSPACE="${WORKSPACE:-$(cd "$SCRIPT_DIR/.." && pwd)}"
cd "$WORKSPACE"

# ============================================================================
# CONFIGURATION — Edit these to customize
# ============================================================================

# Quiet hours window (24-hour format)
QUIET_START=23  # 11 PM
QUIET_END=7     # 7 AM

# Dream topics — format: "category:prompt"
# Override by creating data/dream-config.json with a "topics" array
# Example: {"topics": ["future:What could X become?", "creative:Wild ideas"]}
DEFAULT_TOPICS=(
    "future:What could this project become in 5 years if everything goes right?"
    "tangent:An interesting technology or concept worth exploring"
    "strategy:Long-term thinking about goals and direction"
    "creative:A wild idea that might be crazy or brilliant"
    "reflection:Looking back at recent work and what it means"
    "hypothetical:What-if scenarios worth considering"
    "connection:Unexpected links between different domains or concepts"
)

# Load custom topics from config if it exists
CONFIG_FILE="data/dream-config.json"
if [[ -f "$CONFIG_FILE" ]]; then
    CUSTOM_TOPICS=$(jq -r '.topics[]? // empty' "$CONFIG_FILE" 2>/dev/null)
    if [[ -n "$CUSTOM_TOPICS" ]]; then
        TOPICS=()
        while IFS= read -r line; do
            TOPICS+=("$line")
        done <<< "$CUSTOM_TOPICS"
    else
        TOPICS=("${DEFAULT_TOPICS[@]}")
    fi
else
    TOPICS=("${DEFAULT_TOPICS[@]}")
fi

# ============================================================================
# IMPLEMENTATION — Probably don't need to edit below here
# ============================================================================

STATE_FILE="data/dream-state.json"
CURRENT_DATE=$(date +%Y-%m-%d)
CURRENT_HOUR=$(date +%H)

# Check if we're in quiet hours
in_quiet_hours() {
    local hour=$((10#$CURRENT_HOUR))  # Force base-10
    if [[ $QUIET_START -gt $QUIET_END ]]; then
        # Window crosses midnight (e.g., 23:00 - 07:00)
        [[ $hour -ge $QUIET_START || $hour -lt $QUIET_END ]]
    else
        # Window within same day (e.g., 01:00 - 05:00)
        [[ $hour -ge $QUIET_START && $hour -lt $QUIET_END ]]
    fi
}

if ! in_quiet_hours; then
    exit 1
fi

# Ensure data directory exists
mkdir -p "$(dirname "$STATE_FILE")"

# Initialize state file if missing
if [[ ! -f "$STATE_FILE" ]]; then
    echo '{"lastDreamDate":null,"dreamsTonight":0,"maxDreamsPerNight":1,"dreamChance":1.0}' > "$STATE_FILE"
fi

# Read state (requires jq)
if ! command -v jq &>/dev/null; then
    echo "Error: jq required but not installed" >&2
    exit 1
fi

STATE=$(cat "$STATE_FILE")
LAST_DATE=$(echo "$STATE" | jq -r '.lastDreamDate // ""')
DREAMS_TONIGHT=$(echo "$STATE" | jq -r '.dreamsTonight // 0')
MAX_DREAMS=$(echo "$STATE" | jq -r '.maxDreamsPerNight // 1')
DREAM_CHANCE=$(echo "$STATE" | jq -r '.dreamChance // 1.0')

# Reset counter if new night
# "New night" = date changed AND we're in late-night hours (after QUIET_START)
if [[ "$LAST_DATE" != "$CURRENT_DATE" ]]; then
    hour=$((10#$CURRENT_HOUR))
    if [[ $hour -ge $QUIET_START || $hour -lt $QUIET_END ]]; then
        DREAMS_TONIGHT=0
    fi
fi

# Check if we've hit the nightly limit
if [[ "$DREAMS_TONIGHT" -ge "$MAX_DREAMS" ]]; then
    exit 1
fi

# Roll the dice
ROLL=$(python3 -c "import random; print(1 if random.random() < $DREAM_CHANCE else 0)" 2>/dev/null || echo "1")
if [[ "$ROLL" != "1" ]]; then
    exit 1
fi

# Pick a random topic
TOPIC=${TOPICS[$RANDOM % ${#TOPICS[@]}]}

# Update state
NEW_DREAMS=$((DREAMS_TONIGHT + 1))
echo "$STATE" | jq --arg date "$CURRENT_DATE" --argjson dreams "$NEW_DREAMS" \
    '.lastDreamDate = $date | .dreamsTonight = $dreams' > "$STATE_FILE"

# Output the topic
echo "$TOPIC"
exit 0
```

