---
name: log-tail
description: "Stream recent logs from systemd journal"
metadata:
  {
    "openclaw":
      {
        "emoji": "📜",
        "requires": { "bins": ["journalctl"] },
        "install": [],
      },
  }
---

# Log Tail

Stream recent logs from the systemd journal. View logs by service unit, control line count, and optionally follow in real time.

## Commands

```bash
# Show recent journal logs (default: 50 lines)
log-tail [--unit <service>] [--lines 50]

# Follow logs for a specific service in real time
log-tail --follow <service>
```

## Install

No installation needed. `journalctl` is always present on systemd-based systems like Bazzite/Fedora.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xejrax",
  "slug": "log-tail",
  "displayName": "Log Tail",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770135697062,
    "commit": "https://github.com/clawdbot/skills/commit/a5a1e891669648e6de25686debd6e8a5c9f5d4a5"
  },
  "history": []
}
```

