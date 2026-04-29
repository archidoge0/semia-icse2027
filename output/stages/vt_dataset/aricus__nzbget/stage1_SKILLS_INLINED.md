---
name: nzbget
description: Check NZBGet download status and queue information. Use when the user asks about NZBGet downloads, wants to know how many things are downloading, check download speed, view the queue, or get a full status report of their Usenet downloads.
---

# NZBGet Status Checker

This skill provides quick access to NZBGet download status and queue information.  Required env vars: NZBGET_USER, NZBGET_PASS, NZBGET_HOST

## Usage

### Quick Count
Get a simple count of active downloads:
```bash
bash scripts/check_nzbget.sh count
```
Returns: `3` (number of items downloading)

### Full Status Report
Get complete status with speed, queue, and remaining size:
```bash
bash scripts/check_nzbget.sh
```

### Specific Queries

| Query | Command | Output |
|-------|---------|--------|
| How many downloading? | `count` | Number only |
| Current speed? | `speed` | Speed in MB/s |
| What's in queue? | `queue` | First 10 items only |
| Full status | (no args) | Complete report (max 10 items shown) |

**Note:** Queue listings are capped at 10 items to avoid flooding with large queues (400+ items). The script shows "Next 10 of X items" when there are more.

## Examples

**User:** "NZBGet count"
```
3
```

**User:** "What's downloading?"
```
📥 NZBGet Status: Downloading

Active Downloads: 3
Speed: 12.5 MB/s
Remaining: 45.2 GB

Current Queue:
  • Movie.2025.2160p.mkv - 67%
  • TV.Show.S01E05.1080p.mkv - 23%
  • Documentary.4K.mkv - 89%
```

**User:** "NZBGet speed"
```
12.5 MB/s
```

## Response Guidelines

- For "count" or "how many": Use the number directly in a conversational response
- For "speed": Report the current download speed
- For full status: Summarize the key info (count, speed, remaining) and list active items
- If NZBGet is unreachable or no items downloading, say so clearly
- Keep responses concise unless user asks for full details

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aricus",
  "slug": "nzbget",
  "displayName": "nzbget",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770046046540,
    "commit": "https://github.com/clawdbot/skills/commit/7ddd5d41087b7f6940a44ccb84ccbb893f00510e"
  },
  "history": []
}
```

### scripts/check_nzbget.sh

```shell
#!/bin/bash
# NZBGet Status Checker
# Usage: ./check_nzbget.sh [count|status|speed|queue]
# Required env vars: NZBGET_USER, NZBGET_PASS, NZBGET_HOST

HOST="${NZBGET_HOST:-}"
USER="${NZBGET_USER:-}"
PASS="${NZBGET_PASS:-}"

# Check if credentials are set
if [ -z "$USER" ] || [ -z "$PASS" ] || [ -z "$HOST" ]; then
    echo "Error: NZBGET_USER and NZBGET_PASS and NZBGET_HOST environment variables must be set"
    exit 1
fi

URL="http://${USER}:${PASS}@${HOST}/jsonrpc"

# Helper function to make NZBGet API calls
nzbget_api() {
    local method="$1"
    curl -s -X POST -H "Content-Type: application/json" \
        -d "{\"method\": \"${method}\", \"id\": 1}" \
        "$URL" 2>/dev/null
}

# Count mode - count ALL items in queue (any status)
if [ "$1" = "count" ]; then
    QUEUE=$(nzbget_api "listgroups")
    if [ -z "$QUEUE" ] || [ "$QUEUE" = "null" ]; then
        echo "0"
        exit 0
    fi
    TOTAL_COUNT=$(echo "$QUEUE" | jq '[.result[]?] | length' 2>/dev/null)
    echo "${TOTAL_COUNT:-0}"
    exit 0
fi

# Speed mode - current download speed only
if [ "$1" = "speed" ]; then
    STATUS=$(nzbget_api "status")
    if [ -z "$STATUS" ] || [ "$STATUS" = "null" ]; then
        echo "NZBGet unreachable"
        exit 1
    fi
    SPEED=$(echo "$STATUS" | jq -r '.result.DownloadRate // 0' 2>/dev/null)
    # Convert bytes/sec to MB/s
    SPEED_MB=$(echo "scale=1; $SPEED / 1048576" | bc 2>/dev/null || echo "0")
    echo "${SPEED_MB} MB/s"
    exit 0
fi

# Queue mode - list first 10 queue items only
if [ "$1" = "queue" ]; then
    QUEUE=$(nzbget_api "listgroups")
    if [ -z "$QUEUE" ] || [ "$QUEUE" = "null" ]; then
        echo "NZBGet unreachable"
        exit 1
    fi
    
    TOTAL_QUEUE=$(echo "$QUEUE" | jq '[.result[]?] | length' 2>/dev/null || echo "0")
    
    if [ "$TOTAL_QUEUE" -gt 10 ]; then
        echo "Next 10 of ${TOTAL_QUEUE} items:"
        echo ""
    fi
    
    echo "$QUEUE" | jq -r '.result[:10][]? | 
        "\(.NZBName) | \(.Status) | \(.SizeMB // 0 | tonumber / 1024 | floor) GB | \(.Progress // 0 | floor)%"' 2>/dev/null
    exit 0
fi

# Full status mode (default)
QUEUE=$(nzbget_api "listgroups")
STATUS=$(nzbget_api "status")

if [ -z "$QUEUE" ] || [ "$QUEUE" = "null" ]; then
    echo "❌ NZBGet unreachable at ${HOST}"
    exit 1
fi

if [ -z "$STATUS" ] || [ "$STATUS" = "null" ]; then
    echo "❌ NZBGet status unavailable"
    exit 1
fi

# Parse data
TOTAL_COUNT=$(echo "$QUEUE" | jq '[.result[]?] | length' 2>/dev/null || echo "0")
DOWNLOADING_COUNT=$(echo "$QUEUE" | jq '[.result[]? | select(.Status == "DOWNLOADING")] | length' 2>/dev/null || echo "0")
SPEED=$(echo "$STATUS" | jq -r '.result.DownloadRate // 0' 2>/dev/null)
SPEED_MB=$(echo "scale=1; $SPEED / 1048576" | bc 2>/dev/null || echo "0")
STATE=$(echo "$STATUS" | jq -r '.result.DownloadStatus // "Unknown"' 2>/dev/null)
SIZE_LEFT=$(echo "$STATUS" | jq -r '.result.RemainingSizeMB // 0' 2>/dev/null)
SIZE_LEFT_GB=$(echo "scale=1; $SIZE_LEFT / 1024" | bc 2>/dev/null || echo "0")

# Output summary
echo "📥 NZBGet Status: ${STATE}"
echo ""
echo "Queue Size: ${TOTAL_COUNT} items"
echo "Speed: ${SPEED_MB} MB/s"
echo "Remaining: ${SIZE_LEFT_GB} GB"

# List next 10 items in queue (all statuses)
if [ "$TOTAL_COUNT" -gt 0 ]; then
    echo ""
    if [ "$TOTAL_COUNT" -gt 10 ]; then
        echo "Next 10 items (of ${TOTAL_COUNT} total in queue):"
    else
        echo "Queue (${TOTAL_COUNT} items):"
    fi
    echo "$QUEUE" | jq -r '.result[:10][]? | 
        "  • [\(.Status)] \(.NZBName) - \(.Progress // 0 | floor)%"' 2>/dev/null
    
    if [ "$TOTAL_COUNT" -gt 10 ]; then
        echo "  ... and $((TOTAL_COUNT - 10)) more"
    fi
fi

exit 0
```

