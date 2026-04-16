---
name: turnip-prophet
description: Predict Animal Crossing New Horizons turnip prices using the game's exact algorithm. Use when a user asks about turnip prices, ACNH turnips, stalk market, turnip predictions, when to sell turnips, or bell profit from turnips.
repository: https://github.com/nicholasjackson/openclaw-turnip-profit
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["python3", "jq"] },
        "install":
          [
            {
              "id": "python-deps",
              "kind": "shell",
              "label": "Install Python dependencies (matplotlib)",
              "command": "pip3 install matplotlib"
            },
            {
              "id": "jq-debian",
              "kind": "shell",
              "label": "Install jq (Debian/Ubuntu)",
              "command": "sudo apt-get update && sudo apt-get install -y jq",
              "when": "debian"
            },
            {
              "id": "jq-macos",
              "kind": "shell",
              "label": "Install jq (macOS)",
              "command": "brew install jq",
              "when": "darwin"
            }
          ]
      }
  }
---

# Turnip Prophet - Animal Crossing Turnip Price Predictor

Predicts Animal Crossing: New Horizons turnip prices using the game's actual algorithm.

## ⚠️ IMPORTANT: Always Read Memory First!

**Before doing ANYTHING**, read the weekly data file:
```
memory/turnip-week.json
```
This contains the buy price, previous pattern, and all known prices for the current week. **Do not ask the user for data you already have.** Only ask for new/missing prices.

When the user gives a new price, **update `memory/turnip-week.json` immediately** with the new value before running the prediction.

### Weekly Data Format (`memory/turnip-week.json`)
```json
{
  "week_start": "2026-02-15",
  "buy_price": 96,
  "previous_pattern": 1,
  "prices": [84, 81, 78, null, null, null, null, null, null, null, null, null],
  "labels": ["Mon AM", "Mon PM", "Tue AM", "Tue PM", "Wed AM", "Wed PM", "Thu AM", "Thu PM", "Fri AM", "Fri PM", "Sat AM", "Sat PM"]
}
```

On Sundays, create a fresh file with the new buy price and reset prices to all nulls.

## Triggers

Activate when user mentions:
- "turnip prices" or "turnip price"
- "ACNH turnips" or "Animal Crossing turnips"
- "stalk market"
- "turnip prophet" or "turnip prediction"
- "bell profit" with context of turnips
- Any question about when to sell turnips in Animal Crossing

## Privacy & Data Storage

This skill stores local configuration data **only on your machine** in `memory/turnip-config.json`. No data is sent to external servers.

**What gets stored (if you enable reminders):**
- Channel name (telegram/whatsapp/discord/signal)
- Your user ID on that channel
- OpenClaw binary path
- Setup timestamp

**Why:** These values are needed so the cron reminders can send messages to the correct place without hard-coded values.

**Where:** Stored locally in the skill's memory directory on your OpenClaw instance. Not shared, not uploaded, not visible to anyone else.

**How to disable/reset:**
```bash
rm ~/.openclaw/workspace/skills/turnip-prophet/memory/turnip-config.json
```

**Removing cron entries:**
```bash
# Edit crontab and remove the turnip-prophet lines
crontab -e
```

**Important:** You must explicitly confirm the setup flow before any config is saved. Declining the setup offer means nothing is stored.

## Credentials & Permissions

**The skill itself does not request or store any API keys or credentials.**

However, **if you enable cron reminders**, the installed cron jobs will:
- Use your local `openclaw` CLI binary
- Send messages using your existing OpenClaw configuration and credentials
- Operate with whatever permissions your OpenClaw instance has

**What this means:**
- Automated reminders will be sent **as you**, using your OpenClaw identity
- The cron jobs require OpenClaw to be running and properly configured
- Messages are sent through your configured channels (Telegram/WhatsApp/etc.) using your bot tokens or API credentials

**You are granting permission for:**
- Automated message sending on your behalf
- Using your existing messaging channel credentials
- Running scheduled tasks that invoke `openclaw gateway call message.send`

If you're uncomfortable with automated messaging using your credentials, **do not enable the cron reminders**. The core prediction feature works fine without them.

## Daily Reminders (Optional)

On first use, offer to set up daily reminders with an interactive flow:

### Interactive Setup Flow (Agent Instructions)

**On first trigger (when user asks about turnips for the first time):**

1. **Check if already configured:**
   ```bash
   test -f memory/turnip-config.json && echo "configured" || echo "not configured"
   ```

2. **If NOT configured, offer setup:**
   > "Want daily turnip reminders? I can ping you:
   > • Sunday 8am: Check Daisy Mae's price
   > • Mon-Sat noon + 8pm: Check Nook's prices  
   > • Saturday 9:45pm: Final warning
   > 
   > Reply 'yes' to set up, or 'no' to skip."

3. **If user says yes, auto-detect config:**
   - **Channel:** Extract from inbound context JSON `"channel"` field (telegram/whatsapp/discord/signal)
   - **Target ID:** Extract from inbound context JSON `"sender_id"` field
   - **OpenClaw path:** Run `which openclaw` or use `/usr/local/bin/openclaw`
   - **Skill dir:** Use the absolute path to this skill's directory

4. **If auto-detection fails:**
   - Ask user for missing values explicitly
   - Validate before proceeding

**Store config in `memory/turnip-config.json`:**
```json
{
  "channel": "telegram",
  "target": "8577655544",
  "openclaw_bin": "/usr/local/bin/openclaw",
  "skill_dir": "/home/user/.openclaw/workspace/skills/turnip-prophet",
  "configured_at": "2026-02-23T10:30:00Z"
}
```

**Generate and show cron entries:**
Show the user exactly what will be added, with their specific values. Example:
```bash
# Turnip Prophet reminders for telegram:8577655544
0 8 * * 0 /usr/local/bin/openclaw gateway call message.send --params '{"channel":"telegram","target":"8577655544","message":"🔔 Sunday! Check Daisy Mae'\''s turnip price (90-110 bells) and buy your turnips 🥬"}' 2>&1 | logger -t turnip-prophet
0 12 * * 1-6 /usr/local/bin/openclaw gateway call message.send --params '{"channel":"telegram","target":"8577655544","message":"🔔 Time to check Nook'\''s Cranny turnip prices!"}' 2>&1 | logger -t turnip-prophet
0 20 * * 1-6 /usr/local/bin/openclaw gateway call message.send --params '{"channel":"telegram","target":"8577655544","message":"🔔 Evening price check: Check Nook'\''s Cranny!"}' 2>&1 | logger -t turnip-prophet
45 21 * * 6 /usr/local/bin/openclaw gateway call message.send --params '{"channel":"telegram","target":"8577655544","message":"⏰ FINAL CALL: Turnips expire at 10 PM! Sell now or they'\''ll rot 🗑️"}' 2>&1 | logger -t turnip-prophet
```

Replace channel/target with detected values. Escape single quotes properly.

**Show user what will be stored (before confirmation):**
```
This will save:
• Channel: telegram
• User ID: 8577655544
• Location: memory/turnip-config.json (local only)

This data is stored locally on your machine and is needed so cron reminders can send messages to you.
You can delete the config file anytime with: rm memory/turnip-config.json

Continue? Reply 'confirm' to proceed, or 'cancel' to skip.
```

**On confirmation:**
1. Write config to `memory/turnip-config.json`
2. Generate a safe install command and show it to the user:
   ```bash
   # Save the cron entries to a temp file
   cat > /tmp/turnip-cron-$$.txt <<'TURNIP_EOF'
   [generated entries]
   TURNIP_EOF
   
   # Review the file
   cat /tmp/turnip-cron-$$.txt
   
   # If it looks good, install:
   (crontab -l 2>/dev/null; cat /tmp/turnip-cron-$$.txt) | crontab -
   ```
3. Ask user to run the commands and confirm when done
4. Reply: "✅ Reminders configured. You'll only get pings for missing data. Check `crontab -l` to verify installation. To remove: `rm memory/turnip-config.json` and remove the cron entries."

**On rejection/cancel:**
- Reply: "No problem. No data was stored. You can set this up anytime by asking about turnip prices again."

### Cron Handler (scripts/cron_handler.sh)

The cron script reads from `memory/turnip-config.json` for channel/target:

```bash
CONFIG_FILE="$SKILL_DIR/memory/turnip-config.json"
if [[ ! -f "$CONFIG_FILE" ]]; then
    echo "Config not found: $CONFIG_FILE" >&2
    exit 1
fi

CHANNEL=$(jq -r '.channel' "$CONFIG_FILE")
TARGET=$(jq -r '.target' "$CONFIG_FILE")
OPENCLAW_BIN=$(jq -r '.openclaw_bin' "$CONFIG_FILE")
```

**Event types:**

**sunday-daisy:**
- Check if `memory/turnip-week.json` has a buy_price for current week
- If missing: Send reminder "🔔 Sunday! Check Daisy Mae's turnip price (90-110 bells) and buy your turnips 🥬"
- If already set: Stay silent

**daily-check:**
- Determine which price slot is currently active (Mon AM/PM through Sat PM)
- Check if that slot is filled in `memory/turnip-week.json`
- If missing: Send reminder "🔔 [Day] [AM/PM]: Check Nook's Cranny turnip prices!"
- If already filled: Stay silent

**saturday-final:**
- Check how many prices are still null
- If any missing OR no buy_price: Send "⏰ FINAL CALL: Turnips expire at 10 PM! Sell now or they'll rot 🗑️"
- If all prices known: "⏰ Last chance to sell turnips tonight!"

Send via: `"$OPENCLAW_BIN" gateway call message.send --params "{\"channel\":\"$CHANNEL\",\"target\":\"$TARGET\",\"message\":\"...\"}"`

## How It Works

The skill uses a Python implementation of the actual ACNH turnip price algorithm to predict future prices based on:
- Your Sunday buy price (90-110 bells)
- Any known sell prices from this week
- Previous week's pattern (if known)

There are 4 price patterns:
- **Pattern 0 (Fluctuating)**: High-low-high-low-high waves
- **Pattern 1 (Large Spike)**: Decreasing then massive spike (up to 6x)
- **Pattern 2 (Decreasing)**: Consistently declining (bad week)
- **Pattern 3 (Small Spike)**: Decreasing then moderate spike (up to 2x)

## Usage Instructions

When triggered:

1. **Read `memory/turnip-week.json`** — get all known data
2. **Update the file** if the user provided a new price
3. **Run the prediction** with all known data
4. **Generate a chart** and send it with the prediction summary

### Running the Prediction

```bash
echo '{"buy_price": 96, "prices": [84, 81, 78, null, null, null, null, null, null, null, null, null], "previous_pattern": 1}' | python3 scripts/turnip_predict.py
```

- `prices` array: [Mon AM, Mon PM, Tue AM, Tue PM, Wed AM, Wed PM, Thu AM, Thu PM, Fri AM, Fri PM, Sat AM, Sat PM]
- Use `null` for unknown prices

### Generating the Chart

After running the prediction, generate a chart image:

```bash
python3 scripts/generate_chart.py <buy_price> '<known_json>' '<mins_json>' '<maxs_json>' /tmp/turnip-chart.png
```

- `buy_price`: Sunday buy price (integer)
- `known_json`: array of 12 values, `null` for unknown (from `memory/turnip-week.json` prices)
- `mins_json`: array of 12 min values from the prediction output
- `maxs_json`: array of 12 max values from the prediction output
- All script paths are relative to the skill directory: `skills/turnip-prophet/`

Then send the chart image via the message tool with a caption containing the prediction summary.

**Always include the chart with every prediction update.**

## Presenting Results

Send the chart image via message tool, then reply with a conversational analysis. Don't be robotic — have a personality about it.

**Format:**
1. Chart image with brief caption (buy price, known prices)
2. Text reply with:
   - **Pattern odds** as a bullet list with emoji reactions (😬🤞🚀💀 etc.)
   - **Brief colour commentary** — what the data actually means in plain English
   - **"My take:"** — a specific, opinionated recommendation for what to do next (which price to check, when to sell, when to hold)

**Example:**
```
Pattern odds:
📉 Decreasing: 84.7% 😬
📈 Large Spike: 15.1% 🤞
📊 Small Spike: 0.1%

Not great. Three consecutive drops is strongly pointing to a decreasing week. But there's still a 15% chance of a large spike hiding — if it happens, it'd be Wed-Fri with prices up to 576 bells.

My take: Check the Tuesday PM price. If it drops again, this week is almost certainly a bust — sell and cut your losses. If it jumps up, the spike is on. 🎰
```

Be direct, be opinionated, skip patterns with 0% probability.

## Pattern Descriptions for Users

- **Fluctuating (0)**: Prices go up and down in waves — sell when above 120-130
- **Large Spike (1)**: Prices drop then SPIKE huge (400-600 bells) — wait for it!
- **Decreasing (2)**: Prices keep falling all week — sell ASAP to cut losses
- **Small Spike (3)**: Prices drop then small bump (150-200) — sell during the bump

## Error Handling

If the script fails or returns an error:
- Explain what went wrong in simple terms
- Ask user to double-check their input data
- Suggest they try again with corrected information

## Notes

- Predictions are probabilistic, not guaranteed
- The algorithm matches the actual game code
- More known prices = better predictions
- Sunday buy price is required
- Previous week's pattern helps but isn't required

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nicholasjackson",
  "slug": "turnip-prophet",
  "displayName": "Turnip Prophet",
  "latest": {
    "version": "1.2.4",
    "publishedAt": 1771843074808,
    "commit": "https://github.com/openclaw/skills/commit/3f1d1ed9fa8de2722ebf8aefc789fbaf8610686d"
  },
  "history": [
    {
      "version": "1.2.3",
      "publishedAt": 1771842942520,
      "commit": "https://github.com/openclaw/skills/commit/5becb0fe81f19af8d161b9ec8154116ff5a32138"
    }
  ]
}
```

### memory/turnip-week.json

```json
{
  "week_start": "2026-02-15",
  "buy_price": 96,
  "previous_pattern": 1,
  "prices": [84, 81, 78, 75, null, null, 65, 58, null, null, null, null],
  "labels": ["Mon AM", "Mon PM", "Tue AM", "Tue PM", "Wed AM", "Wed PM", "Thu AM", "Thu PM", "Fri AM", "Fri PM", "Sat AM", "Sat PM"]
}
```

### scripts/cron_handler.sh

```shell
#!/usr/bin/env bash
# Turnip Prophet cron handler
# Reads config from memory/turnip-config.json

set -eo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONFIG_FILE="$SKILL_DIR/memory/turnip-config.json"
MEMORY_FILE="$SKILL_DIR/memory/turnip-week.json"
EVENT="${1:-}"

# Load config
if [[ ! -f "$CONFIG_FILE" ]]; then
    echo "Error: Config not found at $CONFIG_FILE" >&2
    echo "Run the skill setup first to configure reminders." >&2
    exit 1
fi

CHANNEL=$(jq -r '.channel // ""' "$CONFIG_FILE")
TARGET=$(jq -r '.target // ""' "$CONFIG_FILE")
OPENCLAW_BIN=$(jq -r '.openclaw_bin // ""' "$CONFIG_FILE")

if [[ -z "$CHANNEL" ]] || [[ -z "$TARGET" ]] || [[ -z "$OPENCLAW_BIN" ]]; then
    echo "Error: Invalid config in $CONFIG_FILE" >&2
    exit 1
fi

send_message() {
    local message="$1"
    "$OPENCLAW_BIN" gateway call message.send \
        --params "{\"channel\":\"$CHANNEL\",\"target\":\"$TARGET\",\"message\":\"$message\"}" \
        2>&1 | logger -t turnip-prophet-cron
}

get_current_week_start() {
    # ACNH weeks start on Sunday
    date -d "$(date +%Y-%m-%d) - $(date +%w) days" +%Y-%m-%d
}

case "$EVENT" in
    sunday-daisy)
        WEEK_START=$(get_current_week_start)
        
        if [[ -f "$MEMORY_FILE" ]]; then
            STORED_WEEK=$(jq -r '.week_start // ""' "$MEMORY_FILE")
            BUY_PRICE=$(jq -r '.buy_price // null' "$MEMORY_FILE")
            
            # If it's a new week or no buy price set
            if [[ "$STORED_WEEK" != "$WEEK_START" ]] || [[ "$BUY_PRICE" == "null" ]]; then
                send_message "🔔 Sunday! Check Daisy Mae's turnip price (90-110 bells) and buy your turnips 🥬"
            fi
        else
            # No memory file exists yet
            send_message "🔔 Sunday! Check Daisy Mae's turnip price (90-110 bells) and buy your turnips 🥬"
        fi
        ;;
        
    daily-check)
        if [[ ! -f "$MEMORY_FILE" ]]; then
            # No data yet, skip
            exit 0
        fi
        
        WEEK_START=$(get_current_week_start)
        STORED_WEEK=$(jq -r '.week_start // ""' "$MEMORY_FILE")
        
        # Only remind if we're in the same week
        if [[ "$STORED_WEEK" != "$WEEK_START" ]]; then
            exit 0
        fi
        
        # Determine which slot we're in (Mon AM = 0, Mon PM = 1, ..., Sat PM = 11)
        DAY_OF_WEEK=$(date +%w)  # 0=Sun, 1=Mon, ..., 6=Sat
        HOUR=$(date +%H)
        
        # Skip if Sunday (0)
        if [[ "$DAY_OF_WEEK" -eq 0 ]]; then
            exit 0
        fi
        
        # Calculate slot index (Mon AM = 0)
        if [[ "$HOUR" -lt 12 ]]; then
            SLOT=$(( (DAY_OF_WEEK - 1) * 2 ))  # AM slot
            TIME_LABEL="morning"
        else
            SLOT=$(( (DAY_OF_WEEK - 1) * 2 + 1 ))  # PM slot
            TIME_LABEL="evening"
        fi
        
        # Check if this slot is already filled
        PRICE=$(jq -r ".prices[$SLOT] // null" "$MEMORY_FILE")
        
        if [[ "$PRICE" == "null" ]]; then
            # Get day name
            DAY_NAME=$(date +%A)
            send_message "🔔 ${DAY_NAME} ${TIME_LABEL}: Check Nook's Cranny turnip prices!"
        fi
        ;;
        
    saturday-final)
        if [[ ! -f "$MEMORY_FILE" ]]; then
            # No data, send generic warning
            send_message "⏰ FINAL CALL: Turnips expire at 10 PM tonight! Sell now or they'll rot 🗑️"
            exit 0
        fi
        
        WEEK_START=$(get_current_week_start)
        STORED_WEEK=$(jq -r '.week_start // ""' "$MEMORY_FILE")
        
        # Only warn if we're in the same week
        if [[ "$STORED_WEEK" == "$WEEK_START" ]]; then
            # Count how many prices are still null
            NULL_COUNT=$(jq '[.prices[] | select(. == null)] | length' "$MEMORY_FILE")
            
            if [[ "$NULL_COUNT" -gt 0 ]]; then
                send_message "⏰ FINAL CALL: Turnips expire at 10 PM! You're missing $NULL_COUNT price check(s). Sell now or they'll rot 🗑️"
            else
                # All prices known, just remind to sell
                send_message "⏰ Last chance to sell turnips tonight! Nook's Cranny closes at 10 PM 🗑️"
            fi
        fi
        ;;
        
    *)
        echo "Unknown event: $EVENT" >&2
        exit 1
        ;;
esac
```

### scripts/generate_chart.py

```python
#!/usr/bin/env python3
"""
Generate turnip price chart using matplotlib
Usage: generate_chart.py <buy> <known_json> <mins_json> <maxs_json> <output_path>
"""
import sys
import json
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import numpy as np

def main():
    if len(sys.argv) != 6:
        print("Usage: generate_chart.py <buy> <known_json> <mins_json> <maxs_json> <output_path>", file=sys.stderr)
        sys.exit(1)
    
    buy_price = int(sys.argv[1])
    known = json.loads(sys.argv[2])
    mins = json.loads(sys.argv[3])
    maxs = json.loads(sys.argv[4])
    output_path = sys.argv[5]
    
    # Labels for the 12 time slots
    labels = ['Mon AM', 'Mon PM', 'Tue AM', 'Tue PM', 'Wed AM', 'Wed PM',
              'Thu AM', 'Thu PM', 'Fri AM', 'Fri PM', 'Sat AM', 'Sat PM']
    
    x = np.arange(len(labels))
    
    # Create figure
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Plot min-max range as shaded area
    ax.fill_between(x, mins, maxs, alpha=0.3, color='#4a90e2', label='Possible range')
    
    # Plot known prices as line with markers
    known_x = []
    known_y = []
    for i, price in enumerate(known):
        if price is not None:
            known_x.append(i)
            known_y.append(price)
    
    if known_x:
        ax.plot(known_x, known_y, 'o-', color='#e74c3c', linewidth=2, 
                markersize=8, label='Actual prices', zorder=5)
    
    # Add buy price reference line
    ax.axhline(y=buy_price, color='#95a5a6', linestyle='--', linewidth=1.5, 
               label=f'Buy price ({buy_price})', alpha=0.7)
    
    # Styling
    ax.set_xlabel('Time', fontsize=11, fontweight='bold')
    ax.set_ylabel('Price (bells)', fontsize=11, fontweight='bold')
    ax.set_title(f'Turnip Price Prediction (Buy: {buy_price} bells)', 
                 fontsize=13, fontweight='bold', pad=15)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=45, ha='right')
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.legend(loc='upper left', framealpha=0.9)
    
    # Set y-axis to start at 0
    ax.set_ylim(bottom=0)
    
    # Tight layout to prevent label cutoff
    plt.tight_layout()
    
    # Save
    plt.savefig(output_path, dpi=100, bbox_inches='tight')
    print(f"Chart saved to {output_path}")

if __name__ == '__main__':
    main()
```

### scripts/turnip_predict.py

```python
#!/usr/bin/env python3
"""
Animal Crossing: New Horizons Turnip Price Predictor
Port of the exact algorithm from turnipprophet.io (ac-nh-turnip-prices)
Uses exhaustive enumeration of phase lengths with proper rate tracking.
"""

import json
import sys
import math
from typing import List, Optional, Dict, Any, Tuple

RATE_MULTIPLIER = 10000

def intceil(val: float) -> int:
    return int(val + 0.99999)

def get_price(rate: float, base: int) -> int:
    return intceil(rate * base / RATE_MULTIPLIER)

def min_rate_for_price(price: int, base: int) -> float:
    """Minimum rate that could produce this price via intceil"""
    return RATE_MULTIPLIER * (price - 0.99999) / base

def max_rate_for_price(price: int, base: int) -> float:
    """Maximum rate that could produce this price via intceil"""
    return RATE_MULTIPLIER * (price + 0.00001) / base

def rate_range_for_price(price: int, base: int) -> Tuple[float, float]:
    return (min_rate_for_price(price, base), max_rate_for_price(price, base))

def range_intersect(r1, r2):
    lo = max(r1[0], r2[0])
    hi = min(r1[1], r2[1])
    if lo > hi:
        return None
    return (lo, hi)

def range_length(r):
    return r[1] - r[0]


class PatternResult:
    """Result from evaluating one specific configuration of a pattern"""
    def __init__(self, pattern: int, probability: float, prices: list):
        self.pattern = pattern
        self.probability = probability
        self.prices = prices  # list of (min, max) tuples, length 12


def generate_individual_random_price(
    base: int, known: List[Optional[int]], 
    start: int, length: int,
    rate_min: float, rate_max: float
) -> Tuple[float, list]:
    """
    For periods where each price is independently random in [rate_min, rate_max].
    Returns (probability, [(min,max)...])
    """
    rm = rate_min * RATE_MULTIPLIER
    rx = rate_max * RATE_MULTIPLIER
    rate_range = (rm, rx)
    prob = 1.0
    prices = []
    
    for i in range(start, start + length):
        if i >= 12:
            break
        min_pred = get_price(rm, base)
        max_pred = get_price(rx, base)
        
        if known[i] is not None:
            if known[i] < min_pred or known[i] > max_pred:
                return (0.0, [])
            real_range = rate_range_for_price(known[i], base)
            isect = range_intersect(rate_range, real_range)
            if isect is None:
                return (0.0, [])
            prob *= range_length(isect) / range_length(rate_range)
            if prob <= 0:
                return (0.0, [])
            prices.append((known[i], known[i]))
        else:
            prices.append((min_pred, max_pred))
    
    return (prob, prices)


def generate_decreasing_random_price(
    base: int, known: List[Optional[int]],
    start: int, length: int,
    start_rate_min: float, start_rate_max: float,
    decay_min: float, decay_max: float
) -> Tuple[float, list]:
    """
    Decreasing phase: rate starts in [start_rate_min, start_rate_max],
    then each period rate -= uniform(decay_min, decay_max).
    
    Track the widest possible rate range (don't constrain on known prices,
    just check feasibility and compute probability).
    """
    # Current rate range (scaled) — tracks the UNCONSTRAINED envelope
    cur_min = start_rate_min * RATE_MULTIPLIER
    cur_max = start_rate_max * RATE_MULTIPLIER
    d_min = decay_min * RATE_MULTIPLIER
    d_max = decay_max * RATE_MULTIPLIER
    
    prob = 1.0
    prices = []
    
    for i in range(start, start + length):
        if i >= 12:
            break
            
        min_pred = get_price(cur_min, base)
        max_pred = get_price(cur_max, base)
        
        if known[i] is not None:
            if known[i] < min_pred or known[i] > max_pred:
                return (0.0, [])
            # Calculate probability but DON'T narrow the range
            real_range = rate_range_for_price(known[i], base)
            isect = range_intersect((cur_min, cur_max), real_range)
            if isect is None:
                return (0.0, [])
            cur_range_len = cur_max - cur_min
            if cur_range_len > 0:
                prob *= (isect[1] - isect[0]) / cur_range_len
            if prob <= 0:
                return (0.0, [])
            prices.append((known[i], known[i]))
        else:
            prices.append((min_pred, max_pred))
        
        # Apply decay for next period (always use full envelope)
        cur_min -= d_max  # Max decay = lowest next rate
        cur_max -= d_min  # Min decay = highest next rate
    
    return (prob, prices)


def generate_peak_price(
    base: int, known: List[Optional[int]],
    start: int, rate_min: float, rate_max: float
) -> Tuple[float, list]:
    """
    Pattern 3 peak trio:
      sellPrices[start]   = intceil(randfloat(rate_min, rate) * base) - 1
      sellPrices[start+1] = intceil(rate * base)
      sellPrices[start+2] = intceil(randfloat(rate_min, rate) * base) - 1
    where rate = randfloat(rate_min, rate_max)
    """
    rm = rate_min * RATE_MULTIPLIER
    rx = rate_max * RATE_MULTIPLIER
    prob = 1.0
    prices = []
    rate_range = (rm, rx)
    
    # Middle price (start+1) determines rate
    mid_idx = start + 1
    if mid_idx < 12 and known[mid_idx] is not None:
        mid_min = get_price(rm, base)
        mid_max = get_price(rx, base)
        if known[mid_idx] < mid_min or known[mid_idx] > mid_max:
            return (0.0, [])
        real_range = rate_range_for_price(known[mid_idx], base)
        isect = range_intersect(rate_range, real_range)
        if isect is None:
            return (0.0, [])
        prob *= range_length(isect) / range_length(rate_range)
        if prob <= 0:
            return (0.0, [])
        rate_range = isect
    
    # Left price (start): intceil(randfloat(rate_min, rate) * base) - 1
    left_idx = start
    if left_idx < 12:
        left_min = get_price(rm, base) - 1
        left_max = get_price(rate_range[1], base) - 1
        if known[left_idx] is not None:
            if known[left_idx] < left_min or known[left_idx] > left_max:
                return (0.0, [])
            # Simplified probability for edge prices
            total_range = left_max - left_min + 1
            if total_range > 0:
                prob *= 1.0 / total_range
            prices.append((known[left_idx], known[left_idx]))
        else:
            prices.append((left_min, left_max))
    
    # Middle price (start+1)
    if mid_idx < 12:
        mid_min = get_price(rate_range[0], base)
        mid_max = get_price(rate_range[1], base)
        if known[mid_idx] is not None:
            prices.append((known[mid_idx], known[mid_idx]))
        else:
            prices.append((mid_min, mid_max))
    
    # Right price (start+2): same as left
    right_idx = start + 2
    if right_idx < 12:
        right_min = get_price(rm, base) - 1
        right_max = get_price(rate_range[1], base) - 1
        if known[right_idx] is not None:
            if known[right_idx] < right_min or known[right_idx] > right_max:
                return (0.0, [])
            total_range = right_max - right_min + 1
            if total_range > 0:
                prob *= 1.0 / total_range
            prices.append((known[right_idx], known[right_idx]))
        else:
            prices.append((right_min, right_max))
    
    return (prob, prices)


# ── Pattern generators ──────────────────────────────────────────

def generate_pattern_0(base: int, known: List[Optional[int]]):
    """Pattern 0: Fluctuating - high, dec, high, dec, high
    decPhaseLen1 = 2 or 3; decPhaseLen2 = 5 - decPhaseLen1
    hiPhaseLen1 = 0..6; hiPhaseLen2and3 = 7 - hiPhaseLen1
    hiPhaseLen3 = 0..hiPhaseLen2and3-1
    """
    for dec1_len in (2, 3):
        dec2_len = 5 - dec1_len
        for hi1_len in range(0, 7):
            hi2and3 = 7 - hi1_len
            for hi3_len in range(0, hi2and3):
                hi2_len = hi2and3 - hi3_len
                
                # Weight: uniform over all valid combos
                weight = 1.0 / 2 / 7 / hi2and3
                
                prob = 1.0
                prices = []
                work = 0
                
                # High phase 1
                p, pr = generate_individual_random_price(base, known, work, hi1_len, 0.9, 1.4)
                if p == 0: continue
                prob *= p; prices.extend(pr); work += hi1_len
                
                # Dec phase 1
                p, pr = generate_decreasing_random_price(base, known, work, dec1_len, 0.6, 0.8, 0.04, 0.1)
                if p == 0: continue
                prob *= p; prices.extend(pr); work += dec1_len
                
                # High phase 2
                p, pr = generate_individual_random_price(base, known, work, hi2_len, 0.9, 1.4)
                if p == 0: continue
                prob *= p; prices.extend(pr); work += hi2_len
                
                # Dec phase 2
                p, pr = generate_decreasing_random_price(base, known, work, dec2_len, 0.6, 0.8, 0.04, 0.1)
                if p == 0: continue
                prob *= p; prices.extend(pr); work += dec2_len
                
                # High phase 3
                p, pr = generate_individual_random_price(base, known, work, hi3_len, 0.9, 1.4)
                if p == 0: continue
                prob *= p; prices.extend(pr); work += hi3_len
                
                assert work == 12, f"Pattern 0 work={work}"
                yield PatternResult(0, prob * weight, prices)


def generate_pattern_1(base: int, known: List[Optional[int]]):
    """Pattern 1: Large Spike
    Decreasing, then spike at peakStart (3..9 in sellPrices = 1..7 in our 0-index)
    peakStart in C++ is index into sellPrices[2..13], so offset by 2.
    In our 0-indexed prices array: peak at position (peakStart - 2).
    C++ peakStart range: 3..9 → our peak_start: 1..7
    """
    for peak_start in range(1, 8):  # positions 1-7 in 0-indexed prices
        weight = 1.0 / 7
        prob = 1.0
        prices = []
        work = 0
        
        # Decreasing phase: rate starts 0.85-0.9, decay 0.03-0.05
        p, pr = generate_decreasing_random_price(base, known, 0, peak_start, 0.85, 0.9, 0.03, 0.05)
        if p == 0: continue
        prob *= p; prices.extend(pr); work = peak_start
        
        # Spike: [0.9-1.4, 1.4-2.0, 2.0-6.0, 1.4-2.0, 0.9-1.4]
        spike_rates = [
            (0.9, 1.4),
            (1.4, 2.0),
            (2.0, 6.0),
            (1.4, 2.0),
            (0.9, 1.4),
        ]
        
        failed = False
        for rmin, rmax in spike_rates:
            if work >= 12:
                break
            p, pr = generate_individual_random_price(base, known, work, 1, rmin, rmax)
            if p == 0:
                failed = True
                break
            prob *= p; prices.extend(pr); work += 1
        
        if failed: continue
        
        # Random low tail: 0.4-0.9
        if work < 12:
            p, pr = generate_individual_random_price(base, known, work, 12 - work, 0.4, 0.9)
            if p == 0: continue
            prob *= p; prices.extend(pr)
        
        yield PatternResult(1, prob * weight, prices)


def generate_pattern_2(base: int, known: List[Optional[int]]):
    """Pattern 2: Consistently decreasing
    rate starts 0.85-0.9, decay 0.03-0.05 for all 12 periods
    """
    p, pr = generate_decreasing_random_price(base, known, 0, 12, 0.85, 0.9, 0.03, 0.05)
    if p > 0:
        yield PatternResult(2, p, pr)


def generate_pattern_3(base: int, known: List[Optional[int]]):
    """Pattern 3: Small Spike
    Decreasing, then spike at peakStart (2..9 in sellPrices = 0..7 in our array)
    Spike: [0.9-1.4, 0.9-1.4, peak_trio(1.4-2.0)], then decreasing
    """
    for peak_start in range(0, 8):  # 0-7 in our 0-indexed
        weight = 1.0 / 8
        prob = 1.0
        prices = []
        work = 0
        
        # Decreasing phase 1 (before peak): rate 0.4-0.9, decay 0.03-0.05
        if peak_start > 0:
            p, pr = generate_decreasing_random_price(base, known, 0, peak_start, 0.4, 0.9, 0.03, 0.05)
            if p == 0: continue
            prob *= p; prices.extend(pr)
        work = peak_start
        
        # Two random prices: 0.9-1.4x
        p, pr = generate_individual_random_price(base, known, work, min(2, 12 - work), 0.9, 1.4)
        if p == 0: continue
        prob *= p; prices.extend(pr); work += min(2, 12 - work)
        
        # Peak trio (1.4-2.0 rate)
        if work + 3 <= 12:
            p, pr = generate_peak_price(base, known, work, 1.4, 2.0)
            if p == 0: continue
            prob *= p; prices.extend(pr); work += 3
        
        # Decreasing phase 2 (after peak): rate 0.4-0.9, decay 0.03-0.05
        if work < 12:
            p, pr = generate_decreasing_random_price(base, known, work, 12 - work, 0.4, 0.9, 0.03, 0.05)
            if p == 0: continue
            prob *= p; prices.extend(pr)
        
        yield PatternResult(3, prob * weight, prices)


# ── Main predictor ──────────────────────────────────────────────

TRANSITION_MATRIX = {
    0: [0.20, 0.30, 0.15, 0.35],
    1: [0.50, 0.05, 0.20, 0.25],
    2: [0.25, 0.45, 0.05, 0.25],
    3: [0.45, 0.25, 0.15, 0.15],
}
STEADY_STATE = [4530/13082, 3236/13082, 1931/13082, 3385/13082]

PATTERN_NAMES = {0: "fluctuating", 1: "large_spike", 2: "decreasing", 3: "small_spike"}
PATTERN_DESC = {
    "fluctuating": "Random ups and downs",
    "large_spike": "Big spike (up to 6x buy price)",
    "decreasing": "Continuously decreasing",
    "small_spike": "Small spike (up to 2x buy price)",
}

GENERATORS = {
    0: generate_pattern_0,
    1: generate_pattern_1,
    2: generate_pattern_2,
    3: generate_pattern_3,
}


def predict(buy_price: int, known: List[Optional[int]], previous_pattern: Optional[int] = None):
    # Pad to 12
    known = (known + [None]*12)[:12]
    
    # Prior probabilities
    if previous_pattern is not None and previous_pattern in TRANSITION_MATRIX:
        prior = TRANSITION_MATRIX[previous_pattern]
    else:
        prior = STEADY_STATE
    
    # Collect all results per pattern
    pattern_results: Dict[int, list] = {0: [], 1: [], 2: [], 3: []}
    
    for pat in range(4):
        for result in GENERATORS[pat](buy_price, known):
            pattern_results[pat].append(result)
    
    # Sum probabilities per pattern (weighted by prior)
    pattern_total_prob = {}
    for pat in range(4):
        total = sum(r.probability for r in pattern_results[pat])
        pattern_total_prob[pat] = total * prior[pat]
    
    grand_total = sum(pattern_total_prob.values())
    
    # Normalised posterior probabilities
    if grand_total > 0:
        pattern_probs = {pat: pattern_total_prob[pat] / grand_total for pat in range(4)}
    else:
        pattern_probs = {pat: prior[pat] for pat in range(4)}
    
    # Aggregate min/max across all results, weighted
    predictions = []
    for period in range(12):
        if known[period] is not None:
            predictions.append({"min": known[period], "max": known[period], "patterns": [
                pat for pat in range(4) if pattern_probs[pat] > 0.001
            ]})
            continue
        
        period_min = None
        period_max = None
        contributing = []
        
        for pat in range(4):
            if pattern_probs[pat] < 0.001:
                continue
            for result in pattern_results[pat]:
                if period < len(result.prices):
                    lo, hi = result.prices[period]
                    if period_min is None:
                        period_min = lo
                        period_max = hi
                    else:
                        period_min = min(period_min, lo)
                        period_max = max(period_max, hi)
                    if pat not in contributing:
                        contributing.append(pat)
        
        predictions.append({
            "min": period_min or 0,
            "max": period_max or 0,
            "patterns": contributing,
        })
    
    # Recommendation
    best_pat = max(pattern_probs, key=pattern_probs.get)
    future_max = max((p["max"] for p in predictions if p["max"] > 0), default=0)
    
    if pattern_probs[best_pat] < 0.3:
        rec = "Uncertain pattern — monitor prices and sell when favourable"
    elif best_pat == 1:
        rec = f"Large spike likely! Peak could reach {future_max} bells — wait for it"
    elif best_pat == 2:
        rec = "Decreasing pattern — sell immediately to minimise losses"
    elif best_pat == 3:
        rec = f"Small spike pattern — sell near the peak (~{future_max} bells)"
    else:
        rec = "Fluctuating pattern — sell when prices exceed buy price"
    
    return {
        "pattern_probabilities": {PATTERN_NAMES[p]: round(pattern_probs[p], 6) for p in range(4)},
        "predictions": predictions,
        "recommended_action": rec,
        "pattern_descriptions": PATTERN_DESC,
    }


def main():
    try:
        data = json.load(sys.stdin)
        buy = data["buy_price"]
        prices = data.get("prices", [])
        prev = data.get("previous_pattern")
        
        if not (90 <= buy <= 110):
            raise ValueError("buy_price must be between 90 and 110")
        
        result = predict(buy, prices, prev)
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(json.dumps({"error": str(e), "success": False}, indent=2))
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### test_turnip_predictor.py

```python
#!/usr/bin/env python3
"""
Test script for the turnip price predictor
Demonstrates the exact algorithm functionality
Run from skill root directory: python3 test_turnip_predictor.py
"""

import json
import subprocess
import sys
import os

def test_predictor(test_name, input_data):
    """Test the predictor with given input"""
    print(f"\n=== {test_name} ===")
    print(f"Input: {input_data}")
    
    try:
        # Determine script path relative to this test file
        skill_dir = os.path.dirname(os.path.abspath(__file__))
        scripts_dir = os.path.join(skill_dir, 'scripts')
        
        # Run the predictor
        process = subprocess.Popen(
            ['python3', 'turnip_predict.py'],
            cwd=scripts_dir,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        stdout, stderr = process.communicate(input=json.dumps(input_data))
        
        if process.returncode != 0:
            print(f"Error: {stderr}")
            return
        
        result = json.loads(stdout)
        
        # Display key results
        print(f"\nPattern Probabilities:")
        for pattern, prob in result['pattern_probabilities'].items():
            print(f"  {pattern}: {prob:.3f}")
        
        print(f"\nRecommendation: {result['recommended_action']}")
        
        # Show some future price predictions
        future_predictions = []
        for i, pred in enumerate(result['predictions']):
            if input_data['prices'][i] is None and pred['min'] > 0:
                future_predictions.append(f"  Period {i+1}: {pred['min']}-{pred['max']} bells")
        
        if future_predictions:
            print(f"\nFuture Price Ranges:")
            for pred in future_predictions[:5]:  # Show first 5
                print(pred)
    
    except Exception as e:
        print(f"Test failed: {e}")

def main():
    """Run comprehensive tests"""
    
    # Test 1: No known prices - should show all patterns possible
    test_predictor("Test 1: No Known Prices", {
        "buy_price": 100,
        "prices": [None] * 12,
        "previous_pattern": None
    })
    
    # Test 2: Clear decreasing pattern
    test_predictor("Test 2: Decreasing Pattern", {
        "buy_price": 100,
        "prices": [85, 80, 75, 70, 65, 60, 55, 50] + [None] * 4,
        "previous_pattern": None
    })
    
    # Test 3: Large spike detected
    test_predictor("Test 3: Large Spike Pattern", {
        "buy_price": 90,
        "prices": [None, None, None, None, None, None, 450, None, None, None, None, None],
        "previous_pattern": None
    })
    
    # Test 4: Small spike pattern
    test_predictor("Test 4: Small Spike Pattern", {
        "buy_price": 100,
        "prices": [88, 85, 82, 78, None, None, None, None, None, None, None, None],
        "previous_pattern": None
    })
    
    # Test 5: With previous pattern knowledge
    test_predictor("Test 5: With Previous Pattern (Large Spike)", {
        "buy_price": 95,
        "prices": [None] * 12,
        "previous_pattern": 1  # Previous was large spike
    })

if __name__ == '__main__':
    main()
```

