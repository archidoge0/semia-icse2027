---
name: clawdbot-logs
description: Analyze Clawdbot logs and diagnostics. Use when the user asks about bot performance, response times, errors, session stats, token usage, API costs, or wants to debug slow responses.
---

# Clawdbot Logs & Diagnostics

Analyze Clawdbot performance, errors, and session data.

## Quick Commands

### Response Times (last N messages)
```bash
scripts/response-times.sh [count]
```

### Recent Errors
```bash
journalctl --user -u clawdbot-gateway.service --no-pager --since "1 hour ago" | grep -iE "(error|fail|invalid)" | tail -20
```

### Session Stats
```bash
scripts/session-stats.sh
```

### Gateway Status
```bash
systemctl --user status clawdbot-gateway.service --no-pager
```

### Config Validation
```bash
cat ~/.clawdbot/clawdbot.json | jq . > /dev/null && echo "Config valid" || echo "Config invalid"
```

## Log Sources

| Source | Location | Contains |
|--------|----------|----------|
| Journal | `journalctl --user -u clawdbot-gateway.service` | Session state, errors, tool exec |
| Daily log | `/tmp/clawdbot/clawdbot-YYYY-MM-DD.log` | Detailed JSON logs |
| Session file | `~/.clawdbot/agents/main/sessions/*.jsonl` | Full conversation, token usage, costs |
| Sessions meta | `~/.clawdbot/agents/main/sessions/sessions.json` | Current session state, model info |

## Common Diagnostics

### Slow Responses
1. Check response times: `scripts/response-times.sh 20`
2. Check token count in sessions.json: `jq '.["agent:main:main"].totalTokens' ~/.clawdbot/agents/main/sessions/sessions.json`
3. If tokens > 30000, run `/compact` in Telegram or start new session

### Config Errors
```bash
journalctl --user -u clawdbot-gateway.service --no-pager --since "10 minutes ago" | grep -i "invalid config"
```

### API Costs (from session)
```bash
scripts/session-stats.sh
```

## Useful Patterns

### Filter journal by category
```bash
# Session state changes
journalctl --user -u clawdbot-gateway.service | grep "session state"

# Tool execution
journalctl --user -u clawdbot-gateway.service | grep "\[tools\]"

# Telegram activity
journalctl --user -u clawdbot-gateway.service | grep "\[telegram\]"
```

### Parse session file for recent messages
```bash
tail -20 ~/.clawdbot/agents/main/sessions/*.jsonl | jq -r 'select(.message.role=="user") | .message.content[0].text' 2>/dev/null | tail -10
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "satriapamudji",
  "slug": "clawdbot-logs",
  "displayName": "Clawdbot Logs",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769241289016,
    "commit": "https://github.com/clawdbot/skills/commit/fe2d52d41f31f2d95a712db20eca208078ab0aa8"
  },
  "history": []
}
```

### scripts/response-times.sh

```shell
#!/bin/bash
# Calculate response times from clawdbot journal logs
# Usage: response-times.sh [count]

COUNT=${1:-10}

echo "=== Last $COUNT Response Times ==="
echo ""

journalctl --user -u clawdbot-gateway.service --no-pager --since "2 hours ago" 2>/dev/null | \
grep -E "session state.*run_(started|completed)" | \
tail -$((COUNT * 2)) | \
awk '
BEGIN { start_time = 0; session = "" }
/run_started/ {
    match($0, /sessionId=[^ ]+/)
    session = substr($0, RSTART+10, 36)
    match($0, /[0-9]{2}:[0-9]{2}:[0-9]{2}/)
    time_str = substr($0, RSTART, RLENGTH)
    split(time_str, t, ":")
    start_time = t[1]*3600 + t[2]*60 + t[3]
    start_full = time_str
}
/run_completed/ {
    match($0, /[0-9]{2}:[0-9]{2}:[0-9]{2}/)
    time_str = substr($0, RSTART, RLENGTH)
    split(time_str, t, ":")
    end_time = t[1]*3600 + t[2]*60 + t[3]
    if (start_time > 0) {
        duration = end_time - start_time
        if (duration < 0) duration += 86400  # handle day wrap
        if (duration > 60) {
            printf "%s -> %s: %dm %ds", start_full, time_str, int(duration/60), duration%60
            if (duration > 30) printf " [SLOW]"
            printf "\n"
        } else {
            printf "%s -> %s: %ds", start_full, time_str, duration
            if (duration > 30) printf " [SLOW]"
            printf "\n"
        }
    }
    start_time = 0
}
' | tail -$COUNT

echo ""
echo "=== Summary ==="
journalctl --user -u clawdbot-gateway.service --no-pager --since "1 hour ago" 2>/dev/null | \
grep -c "run_completed" | xargs -I{} echo "Completed runs (1h): {}"

journalctl --user -u clawdbot-gateway.service --no-pager --since "1 hour ago" 2>/dev/null | \
grep -iE "(error|fail)" | wc -l | xargs -I{} echo "Errors (1h): {}"
```

### scripts/session-stats.sh

```shell
#!/bin/bash
# Show session statistics from clawdbot
# Usage: session-stats.sh

SESSIONS_JSON="$HOME/.clawdbot/agents/main/sessions/sessions.json"
SESSION_DIR="$HOME/.clawdbot/agents/main/sessions"

echo "=== Session Statistics ==="
echo ""

if [ -f "$SESSIONS_JSON" ]; then
    echo "Current Session:"
    jq -r '."agent:main:main" | "  ID: \(.sessionId)\n  Model: \(.modelProvider)/\(.model)\n  Total Tokens: \(.totalTokens)\n  Context Window: \(.contextTokens)\n  Compactions: \(.compactionCount)\n  Channel: \(.lastChannel)"' "$SESSIONS_JSON" 2>/dev/null

    echo ""
    echo "Token Usage:"
    TOTAL=$(jq -r '."agent:main:main".totalTokens // 0' "$SESSIONS_JSON" 2>/dev/null)
    CONTEXT=$(jq -r '."agent:main:main".contextTokens // 200000' "$SESSIONS_JSON" 2>/dev/null)
    PERCENT=$((TOTAL * 100 / CONTEXT))
    echo "  Used: $TOTAL / $CONTEXT ($PERCENT%)"

    if [ "$PERCENT" -gt 50 ]; then
        echo "  WARNING: Consider running /compact or starting new session"
    fi
else
    echo "No sessions.json found"
fi

echo ""
echo "=== Session File Stats ==="
CURRENT_SESSION=$(jq -r '."agent:main:main".sessionId // "unknown"' "$SESSIONS_JSON" 2>/dev/null)
SESSION_FILE="$SESSION_DIR/$CURRENT_SESSION.jsonl"

if [ -f "$SESSION_FILE" ]; then
    LINES=$(wc -l < "$SESSION_FILE")
    SIZE=$(du -h "$SESSION_FILE" | cut -f1)
    echo "  File: $SESSION_FILE"
    echo "  Size: $SIZE"
    echo "  Messages: $LINES"

    echo ""
    echo "=== Recent Cost Summary (last 10 API calls) ==="
    tail -50 "$SESSION_FILE" | \
    jq -r 'select(.message.role=="assistant" and .message.usage) |
           "\(.message.usage.totalTokens // 0) tokens, $\(.message.usage.cost.total // 0 | tostring[0:6])"' 2>/dev/null | \
    tail -10
else
    echo "Session file not found"
fi

echo ""
echo "=== Gateway Status ==="
systemctl --user is-active clawdbot-gateway.service 2>/dev/null || echo "unknown"
```

