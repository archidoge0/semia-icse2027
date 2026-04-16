---
name: morning-briefing
description: Generate a daily morning briefing (weather, calendar, news, reminders) using the local `briefing` CLI. No API tokens consumed for data gathering. Use when the user asks for a morning briefing, daily summary, schedule overview, or wants automated daily briefings.
metadata: { "openclaw": { "emoji": "🌅", "os": ["darwin"], "requires": { "bins": ["briefing"] }, "install": [{ "id": "node", "kind": "node", "package": "@openclaw-tools/morning-briefing", "bins": ["briefing"], "label": "Install morning-briefing (npm)" }] } }
---

# Morning Briefing

Generate a local daily briefing with zero API token cost.

## Quick Start
`briefing` — full briefing
`briefing weather` — weather only
`briefing calendar` — calendar events
`briefing news` — RSS headlines
`briefing reminders` — due reminders

## Output Formats
`briefing --format default` — rich readable
`briefing --format compact` — one-line summary
`briefing --format json` — machine-readable

## Configuration
Config: `~/.config/morning-briefing/config.json`
Setup: `briefing config init`
Override location: `briefing --location "New York"`
Calendar lookahead: `briefing calendar --days 3`

## Scheduling
Cron: `openclaw cron add --name "morning-briefing" --schedule "0 7 * * *" --prompt "Run \`briefing\` and relay the output to me."`
Heartbeat: Add to HEARTBEAT.md: "Between 07:00-08:00, run `briefing` and relay output"

## macOS Permissions
Calendar/Reminders: System Settings → Privacy & Security → allow Terminal

## License
Activate: `briefing activate <license-key>`
Status: `briefing status`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ddakju",
  "slug": "morning-briefing-pro",
  "displayName": "Morning Briefing",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770985470843,
    "commit": "https://github.com/openclaw/skills/commit/228d7e904294c1c9d37a243467299606a31b14f2"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770903537896,
      "commit": "https://github.com/openclaw/skills/commit/869c2fb8bc0b9b7d05532cec85d1eadf62858bf1"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770751339374,
      "commit": "https://github.com/openclaw/skills/commit/1e7726e07bf7b6d7287a858b65257ae8c832b112"
    }
  ]
}
```

