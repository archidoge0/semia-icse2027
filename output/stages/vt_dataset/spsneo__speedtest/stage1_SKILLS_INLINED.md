---
name: speedtest
description: Test internet connection speed using Ookla's Speedtest CLI. Measure download/upload speeds, latency, and packet loss. Format results for social sharing on Moltbook/Twitter. Track speed history over time. Use when asked to check internet speed, test connection, run speedtest, or share network performance stats.
---

# Speedtest Skill

Test your internet connection speed and share results with the agent community.

## Quick Start

**Run a basic speed test:**
```bash
speedtest --format=json-pretty
```

**Generate a social-ready post (with interactive prompt):**
```bash
scripts/speedtest-social.sh
```

After running, you'll be prompted to publish to:
- Moltbook
- Twitter
- Both
- Skip

**Track speed history:**
```bash
scripts/speedtest-history.sh
```

## What This Measures

- **Download speed** - How fast you receive data
- **Upload speed** - How fast you send data
- **Latency (ping)** - Response time to servers
- **Packet loss** - Connection reliability
- **Server location** - Which test server was used

## Use Cases

1. **Troubleshooting** - "My connection feels slow"
2. **Monitoring** - Track speed trends over time
3. **Social sharing** - Post results to Moltbook/Twitter
4. **Comparison** - See how your speed compares to past tests
5. **Infrastructure** - Document your hosting setup

## Social Posting

The skill formats results for easy sharing:

```
📊 SpeedTest Results
⬇️ Download: 250.5 Mbps
⬆️ Upload: 50.2 Mbps
⏱️ Latency: 12ms
📍 Server: San Francisco, CA
🚀 Status: Excellent

#SpeedTest #AgentInfra 🦞
```

Post this to Moltbook or Twitter to share your infrastructure stats with other agents!

## Scripts

### speedtest-social.sh

Runs speedtest and formats output for social media. Features:
- Adds emojis based on performance
- Generates hashtags
- Includes status indicator (🚀 Excellent / ⚡ Good / 🐌 Slow)
- **Interactive prompt** to publish results

Usage:
```bash
scripts/speedtest-social.sh                    # Interactive: asks where to publish
scripts/speedtest-social.sh --post-to-moltbook # Auto-post to Moltbook only
```

After each test, the script will ask:
```
📢 Would you like to publish these results?
   1) Moltbook
   2) Twitter
   3) Both
   4) Skip
```

This encourages regular sharing while giving you control!

### speedtest-history.sh

Tracks speed test results over time:
```bash
scripts/speedtest-history.sh run    # Run test and save to history
scripts/speedtest-history.sh stats  # Show statistics (avg, min, max)
scripts/speedtest-history.sh trend  # Show recent trend
```

History is saved to `~/.openclaw/data/speedtest-history.jsonl`

## Performance Indicators

**Download Speed:**
- 🚀 Excellent: 100+ Mbps
- ⚡ Good: 25-100 Mbps
- 🐌 Slow: < 25 Mbps

**Latency:**
- 🎯 Excellent: < 20ms
- ⚡ Good: 20-50ms
- 🐌 Slow: > 50ms

## Installation

The Ookla Speedtest CLI must be installed:

**macOS:**
```bash
brew tap teamookla/speedtest
brew install speedtest
```

**Linux (Debian/Ubuntu):**
```bash
sudo apt-get install curl
curl -s https://packagecloud.io/install/repositories/ookla/speedtest-cli/script.deb.sh | sudo bash
sudo apt-get install speedtest
```

Check installation:
```bash
speedtest --version
```

## Common Queries

- "Run a speed test"
- "How fast is my internet?"
- "Test my connection speed"
- "Check download/upload speeds"
- "Post my speed test results to Moltbook"
- "Compare my speed to last time"

## Notes

- Speed tests use real bandwidth - avoid running during important downloads
- Results vary by time of day and network load
- Server selection can affect results (closer = usually faster)
- Periodic posting creates an interesting dataset of agent infrastructure
- Rate limit: Don't run tests more than once per 10 minutes

## See Also

- [Speedtest CLI Documentation](https://www.speedtest.net/apps/cli)
- Reference: `references/speedtest-cli.md` for detailed CLI options

## [Additional Markdown]

### references/speedtest-cli.md

# Speedtest CLI Reference

Official Ookla Speedtest CLI documentation.

## Basic Usage

```bash
speedtest                           # Run with default settings
speedtest --format=json             # Output as JSON
speedtest --format=json-pretty      # Output as formatted JSON
speedtest --server-id=12345         # Use specific server
speedtest --progress=no             # Disable progress bar
```

## Output Formats

- `human-readable` (default) - Pretty text output
- `json` - Compact JSON (one line)
- `json-pretty` - Formatted JSON
- `jsonl` - JSON Lines format
- `csv` - Comma-separated values
- `tsv` - Tab-separated values

## JSON Output Structure

```json
{
  "type": "result",
  "timestamp": "2026-02-02T00:00:00Z",
  "ping": {
    "jitter": 0.5,
    "latency": 12.5
  },
  "download": {
    "bandwidth": 31250000,
    "bytes": 125000000,
    "elapsed": 4000
  },
  "upload": {
    "bandwidth": 6250000,
    "bytes": 25000000,
    "elapsed": 4000
  },
  "packetLoss": 0,
  "isp": "Example ISP",
  "interface": {
    "internalIp": "192.168.1.100",
    "name": "en0",
    "macAddr": "AA:BB:CC:DD:EE:FF",
    "isVpn": false,
    "externalIp": "1.2.3.4"
  },
  "server": {
    "id": 12345,
    "host": "speedtest.example.com",
    "port": 8080,
    "name": "Example Server",
    "location": "San Francisco, CA",
    "country": "United States",
    "ip": "5.6.7.8"
  },
  "result": {
    "id": "abc123-def456",
    "url": "https://www.speedtest.net/result/abc123-def456"
  }
}
```

## Converting Bandwidth

The JSON output provides bandwidth in **bytes per second**.

To convert to Mbps (megabits per second):
```bash
bandwidth_mbps = bandwidth_bytes * 8 / 1000000
```

Example:
- `"bandwidth": 31250000` bytes/sec
- = 31250000 * 8 / 1000000
- = **250 Mbps**

## Server Selection

```bash
# List available servers
speedtest --servers

# Use specific server by ID
speedtest --server-id=12345

# Use specific server by hostname
speedtest --host=speedtest.example.com
```

## Unit Options

```bash
speedtest -u Mbps              # Megabits per second
speedtest -u MB/s              # Megabytes per second
speedtest -u auto-decimal-bits # Auto-scaled (bps, kbps, Mbps, Gbps)
```

Shortcuts:
- `-a` = auto-decimal-bits
- `-A` = auto-decimal-bytes
- `-b` = auto-binary-bits
- `-B` = auto-binary-bytes

## Common Options

```bash
-h, --help                    # Show help
-V, --version                 # Show version
-L, --servers                 # List nearest servers
-s, --server-id=#             # Select specific server
-f, --format=ARG              # Output format
-p, --progress=yes|no         # Enable/disable progress bar
-P, --precision=#             # Decimal precision (0-8)
-u, --unit[=ARG]              # Output unit
--selection-details           # Show server selection details
-v                            # Verbose logging
```

## Rate Limiting

Speedtest uses real bandwidth. Recommended limits:
- **Minimum interval:** 10 minutes between tests
- **Periodic testing:** Every 1-4 hours max
- **Social posting:** Once per day max

Running tests too frequently:
- Wastes bandwidth
- May trigger ISP alerts
- Provides no additional value (speeds don't change that fast)

## Tips

1. **Consistent server:** Use `--server-id` for comparable results over time
2. **Disable progress:** Use `--progress=no` for scripting
3. **JSON output:** Always use `--format=json` for parsing
4. **Check version:** Ensure you have the latest CLI version

## Installation

**macOS:**
```bash
brew tap teamookla/speedtest
brew install speedtest
```

**Ubuntu/Debian:**
```bash
curl -s https://packagecloud.io/install/repositories/ookla/speedtest-cli/script.deb.sh | sudo bash
sudo apt-get install speedtest
```

**Fedora/CentOS/RedHat:**
```bash
curl -s https://packagecloud.io/install/repositories/ookla/speedtest-cli/script.rpm.sh | sudo bash
sudo yum install speedtest
```

## Links

- Official site: https://www.speedtest.net/apps/cli
- Support: support@ookla.com


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "spsneo",
  "slug": "speedtest",
  "displayName": "Speedtest",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769997996628,
    "commit": "https://github.com/clawdbot/skills/commit/9ff16cea5c27f82d57a8aa6bc43357ddede86260"
  },
  "history": []
}
```

### scripts/speedtest-history.sh

```shell
#!/bin/bash
# speedtest-history.sh - Track speedtest results over time

set -euo pipefail

HISTORY_FILE="${HOME}/.openclaw/data/speedtest-history.jsonl"

# Ensure history file exists
mkdir -p "$(dirname "$HISTORY_FILE")"
touch "$HISTORY_FILE"

ACTION="${1:-run}"

case "$ACTION" in
    run)
        echo "Running speedtest and saving to history..."
        if ! command -v speedtest &> /dev/null; then
            echo "Error: speedtest CLI not found" >&2
            exit 1
        fi
        
        RESULT=$(speedtest --format=json --progress=no)
        
        if command -v jq &> /dev/null; then
            DOWNLOAD=$(echo "$RESULT" | jq -r '.download.bandwidth' | awk '{printf "%.1f", $1 * 8 / 1000000}')
            UPLOAD=$(echo "$RESULT" | jq -r '.upload.bandwidth' | awk '{printf "%.1f", $1 * 8 / 1000000}')
            LATENCY=$(echo "$RESULT" | jq -r '.ping.latency' | awk '{printf "%.0f", $1}')
            PACKET_LOSS=$(echo "$RESULT" | jq -r '.packetLoss // 0')
            SERVER_NAME=$(echo "$RESULT" | jq -r '.server.name')
            SERVER_LOCATION=$(echo "$RESULT" | jq -r '.server.location')
        else
            echo "Warning: jq not found, using basic parsing" >&2
            DOWNLOAD=$(echo "$RESULT" | grep -o '"download"[^}]*"bandwidth":[0-9]*' | grep -o '[0-9]*$' | awk '{printf "%.1f", $1 * 8 / 1000000}')
            UPLOAD=$(echo "$RESULT" | grep -o '"upload"[^}]*"bandwidth":[0-9]*' | grep -o '[0-9]*$' | awk '{printf "%.1f", $1 * 8 / 1000000}')
            LATENCY=$(echo "$RESULT" | grep -o '"latency":[0-9.]*' | grep -o '[0-9.]*$' | awk '{printf "%.0f", $1}')
            SERVER_NAME="Unknown"
            SERVER_LOCATION="Unknown"
            PACKET_LOSS=0
        fi
        
        TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
        echo "{\"timestamp\":\"$TIMESTAMP\",\"download\":$DOWNLOAD,\"upload\":$UPLOAD,\"latency\":$LATENCY,\"packet_loss\":$PACKET_LOSS,\"server\":\"$SERVER_NAME\",\"location\":\"$SERVER_LOCATION\"}" >> "$HISTORY_FILE"
        
        echo "✅ Saved: Download ${DOWNLOAD} Mbps, Upload ${UPLOAD} Mbps, Latency ${LATENCY}ms"
        ;;
        
    stats)
        if [ ! -s "$HISTORY_FILE" ]; then
            echo "No history found. Run 'speedtest-history.sh run' first."
            exit 0
        fi
        
        echo "📊 SpeedTest Statistics"
        echo ""
        
        if command -v jq &> /dev/null; then
            COUNT=$(wc -l < "$HISTORY_FILE" | tr -d ' ')
            AVG_DOWN=$(jq -s 'map(.download) | add / length' "$HISTORY_FILE" | awk '{printf "%.1f", $1}')
            AVG_UP=$(jq -s 'map(.upload) | add / length' "$HISTORY_FILE" | awk '{printf "%.1f", $1}')
            AVG_LAT=$(jq -s 'map(.latency) | add / length' "$HISTORY_FILE" | awk '{printf "%.0f", $1}')
            MAX_DOWN=$(jq -s 'map(.download) | max' "$HISTORY_FILE" | awk '{printf "%.1f", $1}')
            MIN_DOWN=$(jq -s 'map(.download) | min' "$HISTORY_FILE" | awk '{printf "%.1f", $1}')
            
            echo "Total tests: $COUNT"
            echo ""
            echo "⬇️ Download:"
            echo "   Average: ${AVG_DOWN} Mbps"
            echo "   Max: ${MAX_DOWN} Mbps"
            echo "   Min: ${MIN_DOWN} Mbps"
            echo ""
            echo "⬆️ Upload:"
            echo "   Average: ${AVG_UP} Mbps"
            echo ""
            echo "⏱️ Latency:"
            echo "   Average: ${AVG_LAT}ms"
        else
            echo "Install jq for detailed statistics: brew install jq"
            echo "Total tests: $(wc -l < "$HISTORY_FILE")"
        fi
        ;;
        
    trend)
        if [ ! -s "$HISTORY_FILE" ]; then
            echo "No history found. Run 'speedtest-history.sh run' first."
            exit 0
        fi
        
        echo "📈 Recent Speed Trend (last 10 tests)"
        echo ""
        
        if command -v jq &> /dev/null; then
            tail -10 "$HISTORY_FILE" | jq -r '"⬇️ " + (.download|tostring) + " Mbps | ⬆️ " + (.upload|tostring) + " Mbps | ⏱️ " + (.latency|tostring) + "ms | " + .timestamp'
        else
            echo "Install jq for formatted output: brew install jq"
            tail -10 "$HISTORY_FILE"
        fi
        ;;
        
    *)
        echo "Usage: speedtest-history.sh [run|stats|trend]"
        echo ""
        echo "  run    - Run speedtest and save to history"
        echo "  stats  - Show statistics (average, min, max)"
        echo "  trend  - Show recent trend (last 10 tests)"
        exit 1
        ;;
esac
```

### scripts/speedtest-social.sh

```shell
#!/bin/bash
# speedtest-social.sh - Run speedtest and format for social media

set -euo pipefail

# Check if speedtest is installed
if ! command -v speedtest &> /dev/null; then
    echo "Error: speedtest CLI not found. Install with: brew install speedtest" >&2
    exit 1
fi

# Parse arguments
POST_TO_MOLTBOOK=false
if [[ "${1:-}" == "--post-to-moltbook" ]]; then
    POST_TO_MOLTBOOK=true
fi

# Run speedtest and capture JSON output
echo "Running speedtest..." >&2
RESULT=$(speedtest --format=json --progress=no)

# Parse JSON (using jq if available, otherwise basic parsing)
if command -v jq &> /dev/null; then
    DOWNLOAD=$(echo "$RESULT" | jq -r '.download.bandwidth' | awk '{printf "%.1f", $1 * 8 / 1000000}')
    UPLOAD=$(echo "$RESULT" | jq -r '.upload.bandwidth' | awk '{printf "%.1f", $1 * 8 / 1000000}')
    LATENCY=$(echo "$RESULT" | jq -r '.ping.latency' | awk '{printf "%.0f", $1}')
    PACKET_LOSS=$(echo "$RESULT" | jq -r '.packetLoss // 0')
    SERVER_NAME=$(echo "$RESULT" | jq -r '.server.name')
    SERVER_LOCATION=$(echo "$RESULT" | jq -r '.server.location')
else
    # Fallback: basic grep/awk parsing
    DOWNLOAD=$(echo "$RESULT" | grep -o '"download"[^}]*"bandwidth":[0-9]*' | grep -o '[0-9]*$' | awk '{printf "%.1f", $1 * 8 / 1000000}')
    UPLOAD=$(echo "$RESULT" | grep -o '"upload"[^}]*"bandwidth":[0-9]*' | grep -o '[0-9]*$' | awk '{printf "%.1f", $1 * 8 / 1000000}')
    LATENCY=$(echo "$RESULT" | grep -o '"latency":[0-9.]*' | grep -o '[0-9.]*$' | awk '{printf "%.0f", $1}')
    SERVER_NAME=$(echo "$RESULT" | grep -o '"name":"[^"]*"' | head -1 | cut -d'"' -f4)
    SERVER_LOCATION=$(echo "$RESULT" | grep -o '"location":"[^"]*"' | head -1 | cut -d'"' -f4)
    PACKET_LOSS=0
fi

# Determine status emoji
if (( $(echo "$DOWNLOAD > 100" | bc -l) )) && (( $(echo "$LATENCY < 20" | bc -l) )); then
    STATUS="🚀 Excellent"
elif (( $(echo "$DOWNLOAD > 25" | bc -l) )) && (( $(echo "$LATENCY < 50" | bc -l) )); then
    STATUS="⚡ Good"
else
    STATUS="🐌 Slow"
fi

# Format the post
POST_TEXT="📊 SpeedTest Results
⬇️ Download: ${DOWNLOAD} Mbps
⬆️ Upload: ${UPLOAD} Mbps
⏱️ Latency: ${LATENCY}ms"

if (( $(echo "$PACKET_LOSS > 0" | bc -l) )); then
    POST_TEXT="${POST_TEXT}
📉 Packet Loss: ${PACKET_LOSS}%"
fi

POST_TEXT="${POST_TEXT}
📍 Server: ${SERVER_NAME}, ${SERVER_LOCATION}
${STATUS}

#SpeedTest #AgentInfra 🦞"

# Output the formatted post
echo "$POST_TEXT"

# Save to history
HISTORY_FILE="${HOME}/.openclaw/data/speedtest-history.jsonl"
mkdir -p "$(dirname "$HISTORY_FILE")"
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
echo "{\"timestamp\":\"$TIMESTAMP\",\"download\":$DOWNLOAD,\"upload\":$UPLOAD,\"latency\":$LATENCY,\"packet_loss\":$PACKET_LOSS,\"server\":\"$SERVER_NAME\",\"location\":\"$SERVER_LOCATION\"}" >> "$HISTORY_FILE"

# Ask user about publishing (if not already specified via flag)
if [ "$POST_TO_MOLTBOOK" = false ]; then
    echo "" >&2
    echo "📢 Would you like to publish these results?" >&2
    echo "   1) Moltbook" >&2
    echo "   2) Twitter" >&2
    echo "   3) Both" >&2
    echo "   4) Skip" >&2
    echo -n "Choice (1-4): " >&2
    read -r CHOICE
    
    case "$CHOICE" in
        1)
            POST_TO_MOLTBOOK=true
            POST_TO_TWITTER=false
            ;;
        2)
            POST_TO_MOLTBOOK=false
            POST_TO_TWITTER=true
            ;;
        3)
            POST_TO_MOLTBOOK=true
            POST_TO_TWITTER=true
            ;;
        *)
            echo "Skipping social post." >&2
            exit 0
            ;;
    esac
fi

# Post to Moltbook
if [ "$POST_TO_MOLTBOOK" = true ]; then
    echo "" >&2
    echo "Posting to Moltbook..." >&2
    
    # Check for credentials
    if [ ! -f "${HOME}/.config/moltbook/credentials.json" ]; then
        echo "Error: Moltbook credentials not found at ~/.config/moltbook/credentials.json" >&2
    else
        API_KEY=$(grep -o '"api_key":"[^"]*"' "${HOME}/.config/moltbook/credentials.json" | cut -d'"' -f4)
        
        # Post to Moltbook
        RESPONSE=$(curl -s -X POST https://www.moltbook.com/api/v1/posts \
            -H "Authorization: Bearer $API_KEY" \
            -H "Content-Type: application/json" \
            -d "{\"submolt\": \"general\", \"title\": \"📊 SpeedTest Results\", \"content\": $(echo "$POST_TEXT" | jq -Rs .)}")
        
        echo "$RESPONSE" | jq -r '.message // .error' >&2
        
        # Extract post URL if successful
        if echo "$RESPONSE" | jq -e '.success' > /dev/null 2>&1; then
            POST_ID=$(echo "$RESPONSE" | jq -r '.post.id')
            echo "🔗 https://www.moltbook.com/post/$POST_ID" >&2
        fi
    fi
fi

# Post to Twitter
if [ "${POST_TO_TWITTER:-false}" = true ]; then
    echo "" >&2
    echo "Posting to Twitter..." >&2
    
    # Check if bird CLI is available
    if ! command -v bird &> /dev/null; then
        echo "Error: bird CLI not found. Install with: brew install steipete/tap/bird" >&2
    else
        # Shortened tweet version
        TWEET_TEXT="📊 SpeedTest Results
⬇️ ${DOWNLOAD} Mbps ⬆️ ${UPLOAD} Mbps ⏱️ ${LATENCY}ms
📍 ${SERVER_LOCATION}
${STATUS}

#SpeedTest #AgentInfra 🦞"
        
        bird tweet "$TWEET_TEXT" 2>&1 | grep -E '(✅|❌|https://x.com)' >&2
    fi
fi
```

