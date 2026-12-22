---
name: geomanic
description: Query and manage GPS travel data from Geomanic — your privacy-first GPS tracking platform.
metadata: {"clawdbot":{"emoji":"🌍","requires":{"env":["GEOMANIC_TOKEN"]},"primaryEnv":"GEOMANIC_TOKEN","homepage":"https://geomanic.com","source":"https://github.com/monswyk/geomanic-mcp"}}
---

# Geomanic Skill

This skill connects to the Geomanic MCP API to query travel statistics, manage waypoints, and analyze journeys.

## Authentication

The API key is stored in the environment variable `GEOMANIC_TOKEN`. All requests must include it as a Bearer token.

## How to call the API

Use `curl` via the exec tool to send JSON-RPC requests to `https://geomanic.com/api/v1/mcp`:

```bash
curl -s -X POST https://geomanic.com/api/v1/mcp \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $GEOMANIC_TOKEN" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"TOOL_NAME","arguments":{...}}}'
```

## Available tools

### get_statistics
Get aggregated travel statistics for a time period. Returns total distance (km), average/max speed (km/h), altitude, waypoint count, active days, and country breakdown with full/part days.

Required parameters: `from` (ISO 8601), `to` (ISO 8601).
Optional: `suppress_flights` (boolean, default true).

Example:
```bash
curl -s -X POST https://geomanic.com/api/v1/mcp \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $GEOMANIC_TOKEN" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_statistics","arguments":{"from":"2026-02-22T00:00:00Z","to":"2026-02-22T23:59:59Z"}}}'
```

### get_date_range
Get the earliest and latest waypoint dates for the user. No parameters required.

```bash
curl -s -X POST https://geomanic.com/api/v1/mcp \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $GEOMANIC_TOKEN" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_date_range","arguments":{}}}'
```

### list_waypoints
List waypoints with optional time range, pagination, and sorting.

Optional parameters: `from`, `to` (ISO 8601), `limit` (default 50, max 200), `offset` (default 0), `order` ("asc" or "desc", default "desc").

```bash
curl -s -X POST https://geomanic.com/api/v1/mcp \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $GEOMANIC_TOKEN" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"list_waypoints","arguments":{"from":"2026-02-22T00:00:00Z","to":"2026-02-22T23:59:59Z","limit":10}}}'
```

### get_waypoint
Get a single waypoint by UUID.

Required: `id` (string, UUID).

### create_waypoint
Create a new GPS waypoint.

Required: `timestamp_utc` (ISO 8601), `latitude` (number), `longitude` (number).
Optional: `speed_kmh`, `altitude`, `heading_deg`, `device_id`.

### update_waypoint
Update an existing waypoint by UUID.

Required: `id` (string, UUID).
Optional: `latitude`, `longitude`, `speed_kmh`, `altitude`, `heading_deg`, `country_iso`, `place`, `device_id`.

### delete_waypoint
Delete a waypoint by UUID.

Required: `id` (string, UUID).

## Important notes

- All dates must be in ISO 8601 format with timezone (use UTC with Z suffix).
- For "today" queries, use the current date with T00:00:00Z to T23:59:59Z.
- The response is JSON-RPC. The actual data is inside `result.content[0].text` as a JSON string.
- Distance is in kilometers, speed in km/h, altitude in meters.

## [Additional Markdown]

### README.md

# Geomanic — OpenClaw Skill

Connect [OpenClaw](https://www.getopenclaw.ai) to [Geomanic](https://geomanic.com), your privacy-first GPS tracking platform.

## What you can do

- **Query travel statistics** — distances, speeds, altitudes, country breakdown
- **Manage waypoints** — create, update, delete, list, and search GPS waypoints
- **Analyze journeys** — ask natural language questions about your travel data

## Setup

### 1. Get your API key

Go to [geomanic.com/data](https://geomanic.com/data) and generate an MCP API key in the "MCP Integration" tile.

### 2. Install the skill

```
/skills install @weltspion/geomanic
```

### 3. Configure

Set your API key:

```
/secrets set GEOMANIC_TOKEN gmnc_mcp_your_key_here
```

Or configure in `openclaw.json`:

```json
{
  "skills": {
    "@weltspion/geomanic": {
      "enabled": true,
      "config": {
        "apiKey": "${GEOMANIC_TOKEN}"
      }
    }
  }
}
```

## Available tools

| Tool | Description |
|------|-------------|
| `create_waypoint` | Create a new GPS waypoint |
| `update_waypoint` | Update an existing waypoint by ID |
| `delete_waypoint` | Delete a waypoint by ID |
| `get_waypoint` | Get a single waypoint by ID |
| `list_waypoints` | List waypoints with time range, pagination, sorting |
| `get_statistics` | Aggregated stats: distance, speed, altitude, country breakdown |
| `get_date_range` | Earliest and latest waypoint dates |

## Example prompts

- "How many countries have I visited this year?"
- "What was my total distance in January?"
- "Show me my last 10 waypoints"
- "How many days did I spend in Germany in 2025?"

## Security

- Your API key is stored locally and never shared
- All data stays on your Geomanic account
- Revoke and regenerate keys anytime at [geomanic.com/data](https://geomanic.com/data)

## Links

- [Geomanic](https://geomanic.com) — GPS tracking platform
- [MCP Bridge repo](https://github.com/monswyk/geomanic-mcp) — Bridge and configs for Claude Desktop, Cursor, and other MCP clients


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "weltspion",
  "slug": "geomanic",
  "displayName": "Geomanic",
  "latest": {
    "version": "2.0.2",
    "publishedAt": 1771771554804,
    "commit": "https://github.com/openclaw/skills/commit/ef449bb2185431acbca6265c3e5a5a34ec6dfdd0"
  },
  "history": []
}
```

