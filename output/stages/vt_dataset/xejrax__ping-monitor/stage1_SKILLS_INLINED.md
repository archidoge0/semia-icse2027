---
name: ping-monitor
description: "ICMP health check for hosts, phones, and daemons"
metadata:
  {
    "openclaw":
      {
        "emoji": "🏓",
        "requires": { "bins": ["ping"] },
        "install": [],
      },
  }
---

# Ping Monitor

ICMP health check for hosts, phones, and daemons. Uses the standard `ping` utility to verify network reachability of any target host.

## Commands

```bash
# Ping a host with default settings
ping-monitor <host>

# Ping a host with a specific count
ping-monitor check <host> --count 3
```

## Install

No installation needed. `ping` is always present on the system.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xejrax",
  "slug": "ping-monitor",
  "displayName": "Ping Monitor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770135664725,
    "commit": "https://github.com/clawdbot/skills/commit/bb5b9fd1331e8a511852e864422cf28b10e8f269"
  },
  "history": []
}
```

