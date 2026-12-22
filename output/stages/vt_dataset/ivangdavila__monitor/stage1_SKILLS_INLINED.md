---
name: Monitor
slug: monitor
version: 1.0.2
description: Create monitors for anything. User defines what to check, skill handles scheduling and alerts.
changelog: Declared required binaries and optional env vars in metadata
metadata: {"clawdbot":{"emoji":"📡","requires":{"bins":["curl"],"env":{"optional":["PUSHOVER_TOKEN","PUSHOVER_USER"]}},"os":["linux","darwin","win32"]}}
---

## Data Storage

```
~/monitor/
├── monitors.json       # Monitor definitions
├── config.json         # Alert preferences
└── logs/               # Check results
    └── {name}/YYYY-MM.jsonl
```

Create on first use: `mkdir -p ~/monitor/logs`

## Scope

This skill:
- ✅ Stores monitor definitions in ~/monitor/
- ✅ Runs checks at specified intervals
- ✅ Alerts user on status changes

**Execution model:**
- User explicitly defines WHAT to monitor
- User grants any permissions/tools needed
- Skill only handles WHEN and ALERTING

This skill does NOT:
- ❌ Assume access to any service or endpoint
- ❌ Run checks without user-defined instructions
- ❌ Store credentials (user provides via environment or other skills)

## Requirements

**Required:**
- `curl` — for HTTP checks

**Optional (for alerts):**
- `PUSHOVER_TOKEN` / `PUSHOVER_USER` — for push notifications
- Webhook URL — user provides their own endpoint

**Used if available:**
- `openssl` — for SSL certificate checks
- `pgrep` — for process checks
- `df` — for disk space checks
- `nc` — for port checks

## Quick Reference

| Topic | File |
|-------|------|
| Monitor type examples | `templates.md` |
| Alert configuration | `alerts.md` |
| Analysis patterns | `insights.md` |

## Core Rules

### 1. User Defines Everything
When user requests a monitor:
1. **WHAT**: User specifies what to check
2. **HOW**: User provides method or grants tool access
3. **WHEN**: This skill handles interval
4. **ALERT**: This skill handles notifications

Example flow:
```
User: "Monitor my API at api.example.com every 5 minutes"
Agent: "I'll check HTTP status. Alert you on failures?"
User: "Yes, and check SSL cert too"
→ Monitor stored with user-defined checks
```

### 2. Monitor Definition
In ~/monitor/monitors.json:
```json
{
  "api_prod": {
    "description": "User's API health",
    "checks": [
      {"type": "http", "target": "https://api.example.com/health"},
      {"type": "ssl", "target": "api.example.com"}
    ],
    "interval": "5m",
    "alert_on": "change",
    "requires": [],
    "created": "2024-03-15"
  }
}
```

### 3. Common Check Types
User can request any of these (or others):

| Type | What it checks | Tool used |
|------|---------------|-----------|
| http | URL status + latency | curl |
| ssl | Certificate expiry | openssl |
| process | Process running | pgrep |
| disk | Free space | df |
| port | Port open | nc |
| custom | User-defined command | user specifies |

### 4. Confirmation Format
```
✅ Monitor: [description]
🔍 Checks: [what will be checked]
⏱️ Interval: [how often]
🔔 Alert: [when to notify]
🔧 Requires: [tools/access needed]
```

### 5. Alert on Change
- Alert when status changes (ok→fail, fail→ok)
- Include failure count
- Recovery message when back to OK
- Never spam repeated same-status

### 6. Permissions
The `requires` field lists what user granted:
- Empty = basic checks only (curl, df, pgrep)
- `["ssh:server1"]` = user granted SSH access
- `["docker"]` = user granted Docker access

Agent asks before assuming any access.

## [Additional Markdown]

### alerts.md

# Alert Configuration

## config.json Structure

```json
{
  "alerts": {
    "default_channel": "log",
    "channels": {
      "pushover": {
        "token": "ENV:PUSHOVER_TOKEN",
        "user": "ENV:PUSHOVER_USER"
      },
      "webhook": {
        "url": "USER_PROVIDED_WEBHOOK_URL"
      }
    }
  },
  "monitors": {
    "my-api": {
      "url": "USER_PROVIDED_URL",
      "interval": "1m",
      "alert_channels": ["pushover", "webhook"],
      "failure_threshold": 2
    }
  }
}
```

## Alert Logic

### When to Alert
- Status change: ok→fail or fail→ok
- After N consecutive failures (failure_threshold)
- Recovery: include duration of outage

### Alert Payload
```json
{
  "ts": "2024-03-15T10:30:00Z",
  "monitor": "my-api",
  "status": "fail",
  "previous": "ok",
  "consecutive_failures": 3,
  "message": "HTTP 503 after 2 minutes of failures"
}
```

### Recovery Alert
```json
{
  "ts": "2024-03-15T10:45:00Z",
  "monitor": "my-api",
  "status": "ok",
  "previous": "fail",
  "downtime_minutes": 15,
  "message": "Back to OK after 15 minutes"
}
```

## Channel Implementation

### Pushover
```bash
curl -s -X POST https://api.pushover.net/1/messages.json \
  -d "token=$PUSHOVER_TOKEN" \
  -d "user=$PUSHOVER_USER" \
  -d "message=$MESSAGE"
```

### Webhook
```bash
curl -s -X POST "$WEBHOOK_URL" \
  -H "Content-Type: application/json" \
  -d "$ALERT_JSON"
```

## Trap: Spam Prevention
- Track last alert per monitor in alerts/state.json
- Only alert on STATUS CHANGE, not repeated failures
- Use failure_threshold to avoid flapping alerts

### insights.md

# Monitor Analysis Patterns

## Uptime Calculation

```bash
# Calculate uptime percentage for a monitor
jq -s '
  (map(select(.status == "ok")) | length) as $ok |
  length as $total |
  ($ok / $total * 100) | floor
' logs/http-api-prod/2024-03.jsonl
```

## Latency Statistics

```bash
# P50, P95, P99 latency
jq -s '
  [.[].latency_ms] | sort |
  {
    p50: .[length * 0.50 | floor],
    p95: .[length * 0.95 | floor],
    p99: .[length * 0.99 | floor],
    avg: (add / length | floor)
  }
' logs/http-api-prod/2024-03.jsonl
```

## Pattern Detection

### Time-based patterns
- Group failures by hour: "Most failures at 9am"
- Group by day of week: "Slower on weekends"
- Identify maintenance windows

### Degradation trends
- Compare this week vs last week latency
- Alert if P95 increases >20%

## Weekly Summary Template

```
## Monitor Summary: Week of 2024-03-11

### http-api-prod
- Uptime: 99.2%
- Incidents: 2 (3 min, 7 min)
- Avg latency: 142ms (P95: 340ms)
- Trend: ↑ 15% slower than last week

### http-website-main
- Uptime: 100%
- Avg latency: 89ms (P95: 210ms)
- Trend: Stable
```

## Suggested Monitors

Based on what user monitors, suggest:
- If monitoring website → suggest API health
- If monitoring API → suggest SSL expiry
- If monitoring prod → suggest staging too

### templates.md

# Monitor Templates

Examples of monitor definitions. User defines what to check, these are common patterns.

## HTTP Endpoint

```json
{
  "name": "api-health",
  "description": "Check API returns 200",
  "checks": [
    {"type": "http", "target": "https://api.example.com/health", "expect": 200}
  ],
  "interval": "5m",
  "requires": []
}
```

Agent runs: `curl -s -o /dev/null -w "%{http_code}" --max-time 10 URL`

## SSL Certificate

```json
{
  "name": "api-ssl",
  "description": "Check SSL cert not expiring soon",
  "checks": [
    {"type": "ssl", "target": "api.example.com", "warn_days": 14}
  ],
  "interval": "24h",
  "requires": []
}
```

Agent runs: `openssl s_client` + parse expiry

## Process Running

```json
{
  "name": "postgres-up",
  "description": "Check postgres is running",
  "checks": [
    {"type": "process", "target": "postgres"}
  ],
  "interval": "1m",
  "requires": []
}
```

Agent runs: `pgrep -x postgres`

## Disk Space

```json
{
  "name": "disk-root",
  "description": "Check disk not full",
  "checks": [
    {"type": "disk", "target": "/", "warn_percent": 80}
  ],
  "interval": "1h",
  "requires": []
}
```

Agent runs: `df -h /`

## Custom Check (User-Defined)

```json
{
  "name": "custom-check",
  "description": "User's custom check",
  "checks": [
    {"type": "custom", "command": "user-provided-command", "expect": "success"}
  ],
  "interval": "15m",
  "requires": ["user-granted-access"]
}
```

User provides the command, agent runs it.

## Remote Server (Requires SSH)

```json
{
  "name": "server-disk",
  "description": "Check remote server disk",
  "checks": [
    {"type": "disk", "target": "/", "host": "server1"}
  ],
  "interval": "1h",
  "requires": ["ssh:server1"]
}
```

User must explicitly grant SSH access to server1.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "monitor",
  "displayName": "Monitor",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771256603667,
    "commit": "https://github.com/openclaw/skills/commit/6bba4fe4a4c6173489bb4da9dd9be1dc865625a6"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770809312488,
      "commit": "https://github.com/openclaw/skills/commit/978b23f924c8b7843225d7f1595651939128e65d"
    }
  ]
}
```

