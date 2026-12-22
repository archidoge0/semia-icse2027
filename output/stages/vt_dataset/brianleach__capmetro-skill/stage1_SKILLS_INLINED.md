---
name: capmetro-skill
description: Austin CapMetro transit - real-time vehicle positions, next arrivals, service alerts, route info, and trip planning for buses and rail (MetroRail, MetroRapid, MetroBus). Use when the user asks about Austin public transit, bus schedules, train times, CapMetro alerts, or nearby stops.
homepage: "https://github.com/brianleach/capmetro-skill"
license: MIT
metadata:
  clawdbot:
    emoji: "🚌"
    tags: [transit, austin, capmetro, transportation, bus, train, schedule]
    requires:
      bins: ["node", "unzip"]
      env: []
    files: ["scripts/capmetro.mjs", "scripts/gtfs-realtime.proto"]
    install:
      - id: npm-deps
        kind: shell
        command: "npm install --prefix $SKILL_DIR protobufjs"
        label: "Install protobufjs Node.js dependency"
---

# CapMetro Austin Transit

Real-time Austin CapMetro transit data - vehicle positions, next arrivals, service alerts, and route information. No API key required.

## When to Use

- User asks about Austin bus or train schedules, arrival times, or delays
- User asks "when is the next bus/train" or "is the 801 running"
- User asks about CapMetro service alerts, detours, or disruptions
- User wants to know where a bus/train currently is
- User asks about nearby stops or route information
- User mentions MetroRail (Red Line), MetroRapid (801/803), or any Austin bus route
- User asks about CapMetro fares, how to ride, or general transit info

## Data Sources

All feeds are **open access, no API key required**, hosted on the Texas Open Data Portal.

### GTFS-RT (Real-Time) Feeds - Updated every 15 seconds

| Feed | Format | URL |
|------|--------|-----|
| Vehicle Positions | JSON | `https://data.texas.gov/download/cuc7-ywmd/text%2Fplain` |
| Vehicle Positions | Protobuf | `https://data.texas.gov/download/eiei-9rpf/application%2Foctet-stream` |
| Trip Updates | Protobuf | `https://data.texas.gov/download/rmk2-acnw/application%2Foctet-stream` |
| Service Alerts | Protobuf | `https://data.texas.gov/download/nusn-7fcn/application%2Foctet-stream` |

### GTFS Static Feed - Route/Stop/Schedule data

| Feed | Format | URL |
|------|--------|-----|
| GTFS Static (zip) | ZIP | `https://data.texas.gov/download/r4v4-vz24/application%2Fx-zip-compressed` |

## Implementation

### Quick Start: Use the helper scripts

The scripts in this skill's `scripts/` directory handle fetching, parsing, and presenting CapMetro data.

### Script: `scripts/capmetro.mjs`

Main entry point. Supports these commands:

```bash
# Get current service alerts
node scripts/capmetro.mjs alerts

# Get real-time vehicle positions (optionally filter by route)
node scripts/capmetro.mjs vehicles [--route 801]

# Get next arrivals at a stop (by stop_id)
node scripts/capmetro.mjs arrivals --stop <stop_id>

# Get arrivals by searching stop name (uses best match)
node scripts/capmetro.mjs arrivals --stop-search "lakeline" --route 550

# Get arrivals filtered by direction/headsign
node scripts/capmetro.mjs arrivals --stop-search "downtown" --route 550 --headsign "lakeline"

# Get arrivals filtered by route at a stop
node scripts/capmetro.mjs arrivals --stop <stop_id> --route 801

# Search for stops by name or location
node scripts/capmetro.mjs stops --search "domain" 
node scripts/capmetro.mjs stops --near 30.4,-97.7

# List all routes
node scripts/capmetro.mjs routes

# Get route details including stops
node scripts/capmetro.mjs route-info --route 801

# Download/refresh GTFS static data (run periodically)
node scripts/capmetro.mjs refresh-gtfs
```

### Setup: GTFS Static Data

On first use, run `node scripts/capmetro.mjs refresh-gtfs` to download and extract the static GTFS data (routes, stops, schedules) to `~/.capmetro/gtfs/`. This only needs to be refreshed when CapMetro updates their schedule (typically quarterly or during service changes).

### Key Route Reference

| Route | Name | Type |
|-------|------|------|
| 550 | MetroRail Red Line | Rail (Leander ↔ Downtown) |
| 801 | MetroRapid North/South | Rapid Bus (Tech Ridge ↔ Southpark Meadows) |
| 803 | MetroRapid Burnet/South Lamar | Rapid Bus (Domain ↔ Westgate) |
| 1 | N Lamar/S Congress | Local Bus |
| 7 | Duval/Dove Springs | Local Bus |
| 10 | S 1st/Red River | Local Bus |
| 20 | Manor Rd/Riverside | Local Bus |
| 300 | Oltorf/Riverside Crosstown | Crosstown Bus |
| 325 | Ohlen/Loyola | Crosstown Bus |
| 985 | Night Owl | Late Night Service |

### Tips for Users

- **Stop IDs** can be found on CapMetro stop signs, in the Transit app, or by searching with the `stops` command
- **MetroRapid 801/803** have the most frequent service (every 10-12 minutes during peak)
- **MetroRail Red Line (550)** runs Leander to Downtown Austin with limited frequency
- Service alerts often contain detour information - check alerts before advising routes
- Vehicle position data updates every ~15 seconds, so locations are near real-time

### Error Handling

- If a feed returns an error or empty data, inform the user that real-time data may be temporarily unavailable
- The JSON vehicle positions feed is easier to parse and a good fallback if protobuf parsing fails
- GTFS static data is required for stop names, route names, and schedule lookups - ensure it's been downloaded

### Response Formatting

When presenting transit info to the user:
- Lead with the most actionable info (next arrival time, active alerts)
- Include route number AND name (e.g., "Route 801 MetroRapid")
- Show times in 12-hour format with AM/PM
- For delays, show both scheduled and estimated times
- For vehicle positions, describe location relative to landmarks when possible
- If there are active service alerts for the route the user asked about, always mention them

## Fares Reference (as of 2025)

| Fare Type | Price |
|-----------|-------|
| Local / MetroRapid | $1.25 |
| MetroRail | $3.50 (single) |
| Day Pass | $2.50 |
| 7-Day Pass | $11.25 |
| 31-Day Pass | $41.25 |

Payment via Umo app, tap-to-pay, or fare card. Free transfers within 2 hours.

## External Endpoints

| Endpoint | Data Sent | Data Received |
|----------|-----------|---------------|
| `data.texas.gov/download/cuc7-ywmd/...` | None (GET only) | Vehicle positions (JSON) |
| `data.texas.gov/download/eiei-9rpf/...` | None (GET only) | Vehicle positions (Protobuf) |
| `data.texas.gov/download/rmk2-acnw/...` | None (GET only) | Trip updates (Protobuf) |
| `data.texas.gov/download/nusn-7fcn/...` | None (GET only) | Service alerts (Protobuf) |
| `data.texas.gov/download/r4v4-vz24/...` | None (GET only) | GTFS static data (ZIP) |

All endpoints are open-access Texas Open Data Portal URLs. No API key, authentication, or user data is transmitted.

## Security & Privacy

- **No credentials required** - all data sources are open access, no API keys or tokens
- **No user data transmitted** - requests are anonymous GET calls with no query parameters containing user info
- **Local storage only** - GTFS static data is cached locally at `~/.capmetro/gtfs/`; no data is written elsewhere
- **No telemetry** - this skill does not phone home or collect usage data
- **Input handling** - stop names and route IDs from user input are used only for local filtering, never interpolated into URLs or shell commands

## Trust Statement

This skill only reads publicly available transit data from the Texas Open Data Portal. It does not access, store, or transmit any personal information. All network requests are read-only GET calls to open government data feeds.

## [Additional Markdown]

### README.md

# :bus: CapMetro Austin Transit — OpenClaw Skill

> **Real-time Austin public transit data for your OpenClaw agent.** Get vehicle positions, next arrivals, service alerts, and route info for MetroBus, MetroRapid, and MetroRail.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Node.js 18+](https://img.shields.io/badge/node-18%2B-green.svg)](https://nodejs.org)
[![ClawdHub](https://img.shields.io/badge/ClawdHub-Skill-green.svg)](https://clawhub.ai)

---

## Why This Skill?

**For anyone who rides CapMetro and wants:**
- Real-time arrival predictions — no more guessing when the bus comes
- Live vehicle tracking — see exactly where your bus or train is
- Service alerts — know about detours and disruptions before you leave
- Stop and route lookup — find the nearest stop or explore a route's path
- Zero setup friction — no API keys, no accounts, no credentials

**How it works:**
All data comes from the [Texas Open Data Portal](https://data.texas.gov), which publishes CapMetro's GTFS and GTFS-RT feeds as open-access public data. This skill fetches, parses, and presents that data — updated every 15 seconds.

---

## Quick Start (2 Minutes)

### Step 1: Install the Skill

```bash
# Copy to your skills directory
cp -r capmetro-skill ~/.openclaw/skills/capmetro

# Or for a workspace-specific install:
cp -r capmetro-skill <workspace>/skills/capmetro
```

### Step 2: Install Dependencies

```bash
cd ~/.openclaw/skills/capmetro && npm install
```

### Step 3: Download Transit Data

```bash
# One-time download of routes, stops, and schedules
node scripts/capmetro.mjs refresh-gtfs

# You're ready! 🎉
```

No API keys. No accounts. No environment variables. Just install and go.

---

## What You Can Do

### :clock3: Real-Time Arrivals
- See when the next bus or train arrives at any stop
- Filter by route or direction (headsign)
- Search for stops by name instead of memorizing IDs
- Falls back to scheduled times when real-time data is unavailable

### :round_pushpin: Vehicle Tracking
- View live positions of every active CapMetro vehicle
- Filter by route to track a specific bus or train
- Positions update every ~15 seconds

### :loudspeaker: Service Alerts
- Active detours, delays, and service disruptions
- See which routes are affected
- Alert periods and descriptions

### :world_map: Route & Stop Discovery
- Search for stops by name or proximity to a location
- List all CapMetro routes
- View every stop along a route in order

---

## Usage (via OpenClaw Chat)

Just ask your agent naturally:

- "When's the next 801 at the Domain?"
- "Any CapMetro service alerts right now?"
- "Where are the MetroRail trains?"
- "Find bus stops near 30.267, -97.743"
- "What routes does CapMetro run?"
- "Show me the stops on route 803"

---

## Example Workflows

### Check When Your Bus Arrives

```bash
# 1. Find your stop
node scripts/capmetro.mjs stops --search "congress"

# 2. Get arrivals at that stop
node scripts/capmetro.mjs arrivals --stop 1234

# 3. Or skip the lookup — search by name directly
node scripts/capmetro.mjs arrivals --stop-search "congress" --route 801
```

**What just happened?**
- You searched for stops with "congress" in the name
- You got real-time arrival predictions for that stop
- The `--stop-search` shortcut found the best matching stop automatically

### Track the MetroRail

```bash
# Where are the trains right now?
node scripts/capmetro.mjs vehicles --route 550

# Next train heading to Lakeline?
node scripts/capmetro.mjs arrivals --stop-search "downtown" --route 550 --headsign "lakeline"
```

### Find Nearby Stops

```bash
# What stops are within 0.3 miles of me?
node scripts/capmetro.mjs stops --near 30.267,-97.743 --radius 0.3
```

---

## Command Cheat Sheet

| What You Want | Command |
|---------------|---------|
| **Arrivals** | |
| Next arrivals at a stop | `capmetro.mjs arrivals --stop STOP_ID` |
| Search stop by name | `capmetro.mjs arrivals --stop-search "name"` |
| Filter by route | `capmetro.mjs arrivals --stop STOP_ID --route 801` |
| Filter by direction | `capmetro.mjs arrivals --stop-search "name" --headsign "lakeline"` |
| **Vehicles** | |
| All active vehicles | `capmetro.mjs vehicles` |
| Vehicles on a route | `capmetro.mjs vehicles --route 550` |
| **Alerts** | |
| Current service alerts | `capmetro.mjs alerts` |
| **Stops** | |
| Search by name | `capmetro.mjs stops --search "domain"` |
| Find nearby stops | `capmetro.mjs stops --near LAT,LON` |
| Set search radius | `capmetro.mjs stops --near LAT,LON --radius 0.5` |
| **Routes** | |
| List all routes | `capmetro.mjs routes` |
| Route details + stops | `capmetro.mjs route-info --route 801` |
| **Maintenance** | |
| Refresh GTFS data | `capmetro.mjs refresh-gtfs` |

---

## Key Routes Reference

| Route | Name | Type |
|-------|------|------|
| 550 | MetroRail Red Line | Rail (Leander ↔ Downtown) |
| 801 | MetroRapid North/South | Rapid Bus (Tech Ridge ↔ Southpark Meadows) |
| 803 | MetroRapid Burnet/South Lamar | Rapid Bus (Domain ↔ Westgate) |
| 1 | N Lamar/S Congress | Local Bus |
| 7 | Duval/Dove Springs | Local Bus |
| 10 | S 1st/Red River | Local Bus |
| 20 | Manor Rd/Riverside | Local Bus |
| 300 | Oltorf/Riverside Crosstown | Crosstown Bus |
| 985 | Night Owl | Late Night Service |

---

## Installation for ClawdHub

Once published on ClawdHub, users can install this skill with:

```bash
# Install the skill
clawhub install capmetro
```

**Manual installation:**
```bash
# Clone or copy to your skills directory
cp -r capmetro-skill ~/.openclaw/skills/capmetro
cd ~/.openclaw/skills/capmetro && npm install
node scripts/capmetro.mjs refresh-gtfs
```

---

## Requirements

| Requirement | Details | How to Get |
|-------------|---------|------------|
| **Node.js 18+** | Runtime for the skill | [nodejs.org](https://nodejs.org) |
| **npm** | Installs protobufjs dependency | Included with Node.js |
| **API keys** | None required | Open-access data feeds |

---

## Data Sources

All feeds are open access from the [Texas Open Data Portal](https://data.texas.gov) — no API key, no authentication, no rate limits.

| Feed | Format | Update Frequency |
|------|--------|-----------------|
| Vehicle Positions | JSON / Protobuf | Every 15 seconds |
| Trip Updates | Protobuf | Every 15 seconds |
| Service Alerts | Protobuf | As needed |
| GTFS Static | ZIP | Quarterly / service changes |

---

## Troubleshooting

### "GTFS static data not found"
**Solution:** Run the one-time data download:
```bash
node scripts/capmetro.mjs refresh-gtfs
```

### No arrivals showing up
**Possible causes:**
- GTFS data hasn't been downloaded yet (run `refresh-gtfs`)
- No active service on that route at this time
- Real-time feed temporarily unavailable (scheduled times will show instead)

### Stale route or stop data
**Solution:** CapMetro updates their GTFS data quarterly or during service changes. Re-run:
```bash
node scripts/capmetro.mjs refresh-gtfs
```

### "Cannot find module 'protobufjs'"
**Solution:** Install dependencies:
```bash
cd ~/.openclaw/skills/capmetro && npm install
```

---

## Learn More

### Resources
- **[CapMetro Developer Tools](https://www.capmetro.org/developertools)** — Official developer portal and data license
- **[Texas Open Data Portal](https://data.texas.gov)** — Where all transit feeds are hosted
- **[GTFS Reference](https://gtfs.org)** — The data format standard used by transit agencies worldwide
- **[GTFS-RT Reference](https://gtfs.org/realtime/)** — Real-time extension to GTFS

---

## About This Skill

**Skill Type:** Data Integration (GTFS / GTFS-RT)
**Runtime:** Node.js
**Created for:** ClawdHub / OpenClaw
**License:** MIT

**Built by:** [Brian Leach](https://www.linkedin.com/in/bleach/) (bleach@gmail.com)

**Credits:**
- Transit data provided by [Capital Metropolitan Transportation Authority (CapMetro)](https://www.capmetro.org)
- Hosted on the [Texas Open Data Portal](https://data.texas.gov)
- Data provided under CMTA's Open Data License

---

**Ready to ride?** Install the skill, run `refresh-gtfs`, and never miss your bus again.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "brianleach",
  "slug": "capmetro-skill",
  "displayName": "CapMetro Skill",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771264757858,
    "commit": "https://github.com/openclaw/skills/commit/6c4773297d0551896a8d95cd1ca3f6293031fa12"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771263564028,
      "commit": "https://github.com/openclaw/skills/commit/c7ceebe56b68dac0c49fb34d4656b4abdfd4356f"
    }
  ]
}
```

### package.json

```json
{
  "name": "capmetro",
  "version": "1.0.0",
  "description": "Real-time Austin public transit data for OpenClaw. Vehicle positions, next arrivals, service alerts, and route info for MetroBus, MetroRapid, and MetroRail.",
  "main": "scripts/capmetro.mjs",
  "type": "module",
  "scripts": {
    "test": "echo \"No tests yet\" && exit 0"
  },
  "repository": {
    "type": "git",
    "url": "git+https://github.com/brianleach/capmetro-skill.git"
  },
  "keywords": [
    "openclaw",
    "clawhub",
    "skill",
    "capmetro",
    "austin",
    "transit",
    "gtfs",
    "bus",
    "rail"
  ],
  "author": "Brian Leach",
  "license": "MIT",
  "bugs": {
    "url": "https://github.com/brianleach/capmetro-skill/issues"
  },
  "homepage": "https://github.com/brianleach/capmetro-skill#readme",
  "dependencies": {
    "protobufjs": "^8.0.0"
  }
}
```

### scripts/capmetro.mjs

```
#!/usr/bin/env node
/**
 * CapMetro Austin Transit - OpenClaw Skill (Node.js port)
 * Real-time vehicle positions, arrivals, alerts, and route info.
 * All data from Texas Open Data Portal (no API key required).
 *
 * SECURITY MANIFEST
 *   Environment variables: None
 *   External endpoints:    data.texas.gov (read-only GET, open access, no auth)
 *   Local files written:   ~/.capmetro/gtfs/ (GTFS static data cache)
 *   Local files read:      ~/.capmetro/gtfs/*.txt (GTFS CSV files)
 *   User input handling:   Used for local filtering only, never interpolated into
 *                          URLs or shell commands
 */

import { parseArgs } from 'node:util';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { execFileSync } from 'node:child_process';

// ---------------------------------------------------------------------------
// Feed URLs (Texas Open Data Portal — open access, no key)
// ---------------------------------------------------------------------------
const FEEDS = {
  vehicle_positions_json: 'https://data.texas.gov/download/cuc7-ywmd/text%2Fplain',
  vehicle_positions_pb: 'https://data.texas.gov/download/eiei-9rpf/application%2Foctet-stream',
  trip_updates_pb: 'https://data.texas.gov/download/rmk2-acnw/application%2Foctet-stream',
  service_alerts_pb: 'https://data.texas.gov/download/nusn-7fcn/application%2Foctet-stream',
  gtfs_static: 'https://data.texas.gov/download/r4v4-vz24/application%2Fx-zip-compressed',
};

const GTFS_DIR = path.join(os.homedir(), '.capmetro', 'gtfs');

// CST/CDT: US Central Time — DST starts 2nd Sunday of March, ends 1st Sunday of November
function localTzOffsetHours() {
  const now = new Date();
  const year = now.getUTCFullYear();
  // 2nd Sunday of March: find first Sunday in March, add 7 days
  const mar1 = new Date(Date.UTC(year, 2, 1));
  const firstSunMar = (7 - mar1.getUTCDay()) % 7 + 1;
  const dstStart = Date.UTC(year, 2, firstSunMar + 7, 8); // 2:00 AM CST = 08:00 UTC
  // 1st Sunday of November
  const nov1 = new Date(Date.UTC(year, 10, 1));
  const firstSunNov = (7 - nov1.getUTCDay()) % 7 + 1;
  const dstEnd = Date.UTC(year, 10, firstSunNov, 7); // 2:00 AM CDT = 07:00 UTC
  const ts = now.getTime();
  return (ts >= dstStart && ts < dstEnd) ? -5 : -6;
}

function toLocalDate(ts) {
  // ts can be a unix timestamp (seconds) or Date
  const d = typeof ts === 'number' ? new Date(ts * 1000) : ts;
  // Shift UTC time by offset to get "local" time we can format
  const offset = localTzOffsetHours();
  return new Date(d.getTime() + offset * 3600000);
}

function localNow() {
  return toLocalDate(new Date());
}

function fmtTime(d) {
  let h = d.getUTCHours(), m = d.getUTCMinutes(), s = d.getUTCSeconds();
  const ampm = h >= 12 ? 'PM' : 'AM';
  if (h > 12) h -= 12; else if (h === 0) h = 12;
  return `${h}:${String(m).padStart(2,'0')}:${String(s).padStart(2,'0')} ${ampm}`;
}

function fmtTimeHM(d) {
  let h = d.getUTCHours(), m = d.getUTCMinutes();
  const ampm = h >= 12 ? 'PM' : 'AM';
  if (h > 12) h -= 12; else if (h === 0) h = 12;
  return `${h}:${String(m).padStart(2,'0')} ${ampm}`;
}

function fmtDateTimeShort(d) {
  const mo = d.getUTCMonth() + 1, day = d.getUTCDate();
  let h = d.getUTCHours(), m = d.getUTCMinutes();
  const ampm = h >= 12 ? 'PM' : 'AM';
  if (h > 12) h -= 12; else if (h === 0) h = 12;
  return `${String(mo).padStart(2,'0')}/${String(day).padStart(2,'0')} ${h}:${String(m).padStart(2,'0')}${ampm}`;
}

// ---------------------------------------------------------------------------
// GTFS-RT Protobuf helpers
// ---------------------------------------------------------------------------

let _protobufRoot = null;

async function getProtobufRoot() {
  if (_protobufRoot) return _protobufRoot;
  let protobuf;
  try {
    protobuf = (await import('protobufjs')).default;
  } catch {
    console.error('ERROR: protobufjs not installed.');
    console.error('Run: npm install protobufjs (in the skill directory)');
    process.exit(1);
  }

  // Load proto file from disk (next to this script)
  const protoPath = path.join(path.dirname(new URL(import.meta.url).pathname), 'gtfs-realtime.proto');
  _protobufRoot = await protobuf.load(protoPath);
  return _protobufRoot;
}

async function parsePb(url) {
  const root = await getProtobufRoot();
  const FeedMessage = root.lookupType('transit_realtime.FeedMessage');
  const resp = await fetch(url, { signal: AbortSignal.timeout(30000) });
  if (!resp.ok) throw new Error(`HTTP ${resp.status} fetching ${url}`);
  const buf = Buffer.from(await resp.arrayBuffer());
  // Check if we got HTML instead of protobuf (redirect to login page)
  if (buf.length > 0 && buf[0] === 0x3c) {
    throw new Error('Feed returned HTML instead of protobuf — endpoint may require authentication or be temporarily unavailable');
  }
  return FeedMessage.decode(buf);
}

// ---------------------------------------------------------------------------
// GTFS Static data helpers
// ---------------------------------------------------------------------------

function ensureGtfs() {
  if (!fs.existsSync(path.join(GTFS_DIR, 'stops.txt'))) {
    console.log(`GTFS static data not found at ${GTFS_DIR}`);
    console.log('Run: node scripts/capmetro.mjs refresh-gtfs');
    return false;
  }
  return true;
}

function parseCsvLine(line) {
  const fields = [];
  let current = '';
  let inQuotes = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (inQuotes) {
      if (ch === '"') {
        if (i + 1 < line.length && line[i + 1] === '"') { current += '"'; i++; }
        else inQuotes = false;
      } else {
        current += ch;
      }
    } else {
      if (ch === '"') inQuotes = true;
      else if (ch === ',') { fields.push(current); current = ''; }
      else current += ch;
    }
  }
  fields.push(current);
  return fields;
}

function loadCsv(filename) {
  const filePath = path.join(GTFS_DIR, filename);
  if (!fs.existsSync(filePath)) return [];
  let content = fs.readFileSync(filePath, 'utf-8');
  // Strip BOM
  if (content.charCodeAt(0) === 0xFEFF) content = content.slice(1);
  const lines = content.split(/\r?\n/).filter(l => l.trim());
  if (lines.length === 0) return [];
  const headers = parseCsvLine(lines[0]);
  const rows = [];
  for (let i = 1; i < lines.length; i++) {
    const vals = parseCsvLine(lines[i]);
    const obj = {};
    for (let j = 0; j < headers.length; j++) {
      obj[headers[j]] = vals[j] || '';
    }
    rows.push(obj);
  }
  return rows;
}

function loadStops() {
  const rows = loadCsv('stops.txt');
  const m = {};
  for (const r of rows) m[r.stop_id] = r;
  return m;
}

function loadRoutes() {
  const rows = loadCsv('routes.txt');
  const m = {};
  for (const r of rows) m[r.route_id] = r;
  return m;
}

function loadTrips() {
  const rows = loadCsv('trips.txt');
  const m = {};
  for (const r of rows) m[r.trip_id] = r;
  return m;
}

function getActiveServiceIds(dateStr) {
  // dateStr format: YYYYMMDD — check both calendar.txt and calendar_dates.txt
  const active = new Set();

  // calendar.txt: recurring service by day-of-week
  const calRows = loadCsv('calendar.txt');
  const dayNames = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday'];
  const y = parseInt(dateStr.slice(0, 4)), m = parseInt(dateStr.slice(4, 6)) - 1, d = parseInt(dateStr.slice(6, 8));
  const dayOfWeek = new Date(Date.UTC(y, m, d)).getUTCDay();
  const dayCol = dayNames[dayOfWeek];
  for (const r of calRows) {
    if (r[dayCol] === '1' && dateStr >= r.start_date && dateStr <= r.end_date) {
      active.add(r.service_id);
    }
  }

  // calendar_dates.txt: exceptions (type 1 = added, type 2 = removed)
  const exceptRows = loadCsv('calendar_dates.txt');
  for (const r of exceptRows) {
    if (r.date !== dateStr) continue;
    if (r.exception_type === '1') active.add(r.service_id);
    else if (r.exception_type === '2') active.delete(r.service_id);
  }

  return active;
}

function loadStopTimesForStop(stopId) {
  const rows = loadCsv('stop_times.txt');
  return rows.filter(r => r.stop_id === stopId);
}

function loadStopTimesForTrip(tripId) {
  const rows = loadCsv('stop_times.txt');
  return rows.filter(r => r.trip_id === tripId)
    .sort((a, b) => parseInt(a.stop_sequence || '0') - parseInt(b.stop_sequence || '0'));
}

// ---------------------------------------------------------------------------
// Haversine
// ---------------------------------------------------------------------------

function haversine(lat1, lon1, lat2, lon2) {
  const R = 3959;
  const dlat = (lat2 - lat1) * Math.PI / 180;
  const dlon = (lon2 - lon1) * Math.PI / 180;
  const a = Math.sin(dlat / 2) ** 2 +
    Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
    Math.sin(dlon / 2) ** 2;
  return R * 2 * Math.asin(Math.sqrt(a));
}

// ---------------------------------------------------------------------------
// Commands
// ---------------------------------------------------------------------------

async function cmdRefreshGtfs() {
  console.log(`Downloading GTFS static data to ${GTFS_DIR} ...`);
  fs.mkdirSync(GTFS_DIR, { recursive: true });

  const resp = await fetch(FEEDS.gtfs_static, { signal: AbortSignal.timeout(120000) });
  if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
  const buf = Buffer.from(await resp.arrayBuffer());

  const tmpZip = path.join(GTFS_DIR, '_gtfs_tmp.zip');
  fs.writeFileSync(tmpZip, buf);

  execFileSync('unzip', ['-o', tmpZip, '-d', GTFS_DIR], { stdio: 'pipe' });
  fs.unlinkSync(tmpZip);

  const files = fs.readdirSync(GTFS_DIR).filter(f => f.endsWith('.txt')).sort();
  console.log(`Extracted ${files.length} files:`);
  for (const f of files) console.log(`  ${f}`);
  console.log('GTFS data refreshed successfully.');
}

async function cmdAlerts() {
  const feed = await parsePb(FEEDS.service_alerts_pb);
  const routes = ensureGtfs() ? loadRoutes() : {};

  if (!feed.entity || feed.entity.length === 0) {
    console.log('No active service alerts.');
    return;
  }

  console.log(`=== CapMetro Service Alerts (${feed.entity.length} active) ===\n`);
  for (const entity of feed.entity) {
    const alert = entity.alert;
    if (!alert) continue;

    let header = '';
    if (alert.headerText?.translation?.length)
      header = alert.headerText.translation[0].text;
    let desc = '';
    if (alert.descriptionText?.translation?.length)
      desc = alert.descriptionText.translation[0].text;

    const affected = [];
    if (alert.informedEntity) {
      for (const ie of alert.informedEntity) {
        const rid = ie.routeId;
        if (rid) {
          const rname = routes[rid]?.route_short_name || rid;
          affected.push(rname);
        }
      }
    }

    const periods = [];
    if (alert.activePeriod) {
      for (const ap of alert.activePeriod) {
        const start = ap.start ? fmtDateTimeShort(toLocalDate(Number(ap.start))) : '?';
        const end = ap.end ? fmtDateTimeShort(toLocalDate(Number(ap.end))) : 'ongoing';
        periods.push(`${start} - ${end}`);
      }
    }

    console.log(`📢 ${header}`);
    if (affected.length) console.log(`   Routes: ${affected.join(', ')}`);
    if (periods.length) console.log(`   Period: ${periods.join('; ')}`);
    if (desc) {
      if (desc.length > 300) desc = desc.slice(0, 300) + '...';
      console.log(`   ${desc}`);
    }
    console.log();
  }
}

async function cmdVehicles(opts) {
  const routeFilter = opts.route;
  console.log('Fetching vehicle positions...');
  const resp = await fetch(FEEDS.vehicle_positions_json, { signal: AbortSignal.timeout(30000) });
  if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
  const data = await resp.json();

  const routes = ensureGtfs() ? loadRoutes() : {};
  const entities = data.entity || data;

  const vehicles = [];
  for (const entity of entities) {
    const v = entity.vehicle || entity;
    const trip = v.trip || {};
    const pos = v.position || {};
    const vid = v.vehicle?.id || '?';
    const rid = trip.route_id || '';
    const lat = pos.latitude;
    const lon = pos.longitude;
    const ts = v.timestamp;

    if (routeFilter && rid !== routeFilter) continue;
    if (!rid) continue;

    const rname = routes[rid]?.route_short_name || rid;
    const rlong = routes[rid]?.route_long_name || '';

    let timeStr = '';
    if (ts) {
      try { timeStr = fmtTime(toLocalDate(parseInt(ts))); } catch { timeStr = String(ts); }
    }

    vehicles.push({ vid, route: rname, route_name: rlong, lat, lon, time: timeStr });
  }

  if (!vehicles.length) {
    const filterMsg = routeFilter ? ` on route ${routeFilter}` : '';
    console.log(`No active vehicles found${filterMsg}.`);
    return;
  }

  console.log(`\n=== Active CapMetro Vehicles (${vehicles.length}) ===\n`);
  const byRoute = {};
  for (const v of vehicles) (byRoute[v.route] ||= []).push(v);

  for (const route of Object.keys(byRoute).sort((a, b) => a.padStart(5, '0').localeCompare(b.padStart(5, '0')))) {
    const vlist = byRoute[route];
    console.log(`Route ${route} — ${vlist[0].route_name} (${vlist.length} vehicles)`);
    for (const v of vlist) {
      console.log(`  🚍 Vehicle ${v.vid}: (${Number(v.lat).toFixed(5)}, ${Number(v.lon).toFixed(5)}) @ ${v.time}`);
    }
    console.log();
  }
}

async function cmdArrivals(opts) {
  let stopId = opts.stop;
  const stopSearch = opts['stop-search'];
  const routeFilter = opts.route;
  const headsignFilter = opts.headsign?.toLowerCase();

  if (!ensureGtfs()) return;
  const stops = loadStops();
  const routes = loadRoutes();
  const trips = loadTrips();

  if (stopSearch) {
    const query = stopSearch.toLowerCase();
    const matches = Object.values(stops).filter(s => (s.stop_name || '').toLowerCase().includes(query));
    if (!matches.length) { console.log(`No stops found matching '${stopSearch}'.`); return; }

    // Prefer exact name match, then "Station" matches (rail), then alphabetical
    const rankStop = (s) => {
      const name = (s.stop_name || '').toLowerCase();
      if (name === query) return 0;                          // exact match
      if (name === query + ' station') return 1;             // "lakeline station"
      if (name.includes('station') && name.includes(query)) return 2; // station containing query
      return 3;                                               // other partial matches
    };
    matches.sort((a, b) => {
      const ra = rankStop(a), rb = rankStop(b);
      if (ra !== rb) return ra - rb;
      return a.stop_name.localeCompare(b.stop_name);
    });

    if (matches.length > 1) {
      console.log(`Found ${matches.length} stops matching '${stopSearch}':`);
      for (const s of matches.slice(0, 10)) console.log(`  ${s.stop_id.padStart(6)} — ${s.stop_name}`);
      console.log(`\nUsing best match: ${matches[0].stop_name}\n`);
    }
    stopId = matches[0].stop_id;
  }

  if (!stopId || !stops[stopId]) {
    console.log(stopId ? `Stop ID '${stopId}' not found in GTFS data.` : 'Provide --stop or --stop-search');
    console.log("Use 'stops --search <name>' to find stop IDs.");
    return;
  }

  const stop = stops[stopId];
  console.log(`\n=== Arrivals at: ${stop.stop_name} (ID: ${stopId}) ===\n`);

  const feed = await parsePb(FEEDS.trip_updates_pb);
  const rtArrivals = [];

  for (const entity of feed.entity || []) {
    const tu = entity.tripUpdate;
    if (!tu) continue;
    const tripId = tu.trip?.tripId || '';
    const routeId = tu.trip?.routeId || '';
    if (routeFilter && routeId !== routeFilter) continue;

    for (const stu of tu.stopTimeUpdate || []) {
      if (stu.stopId !== stopId) continue;

      let arrivalTime = null, delay = 0;
      if (stu.arrival?.time) {
        arrivalTime = toLocalDate(Number(stu.arrival.time));
        delay = stu.arrival.delay || 0;
      } else if (stu.departure?.time) {
        arrivalTime = toLocalDate(Number(stu.departure.time));
        delay = stu.departure.delay || 0;
      }

      if (arrivalTime) {
        const rname = routes[routeId]?.route_short_name || routeId;
        const tripInfo = trips[tripId] || {};
        const headsign = tripInfo.trip_headsign || routes[routeId]?.route_long_name || '';
        if (headsignFilter && !headsign.toLowerCase().includes(headsignFilter)) continue;

        const now = localNow();
        const minsAway = (arrivalTime.getTime() - now.getTime()) / 60000;
        if (minsAway < -5) continue;

        rtArrivals.push({
          route: rname, headsign,
          arrival: fmtTimeHM(arrivalTime),
          minsAway: Math.round(minsAway),
          delayMins: delay ? Math.round(delay / 60) : 0,
        });
      }
    }
  }

  if (rtArrivals.length) {
    rtArrivals.sort((a, b) => a.minsAway - b.minsAway);
    console.log('Real-time arrivals:');
    for (const a of rtArrivals.slice(0, 15)) {
      const delayStr = a.delayMins > 0 ? ` (+${a.delayMins}m late)` : '';
      const eta = a.minsAway <= 0 ? 'NOW' : a.minsAway === 1 ? '1 min' : `${a.minsAway} min`;
      console.log(`  🚌 Route ${a.route} → ${a.headsign}`);
      console.log(`     ${a.arrival} (${eta})${delayStr}`);
      console.log();
    }
  } else {
    // Get active service IDs for today
    const now = localNow();
    const yyyy = String(now.getUTCFullYear());
    const mo = String(now.getUTCMonth() + 1).padStart(2, '0');
    const dd = String(now.getUTCDate()).padStart(2, '0');
    const todayStr = `${yyyy}${mo}${dd}`;
    const activeServices = getActiveServiceIds(todayStr);

    const hh = String(now.getUTCHours()).padStart(2, '0');
    const mm = String(now.getUTCMinutes()).padStart(2, '0');
    const ss = String(now.getUTCSeconds()).padStart(2, '0');
    const currentTime = `${hh}:${mm}:${ss}`;

    // Try today first, fall back to tomorrow if no results
    const stopTimes = loadStopTimesForStop(stopId);

    function findUpcoming(serviceIds, minTime) {
      const results = [];
      const seen = new Set();
      for (const st of stopTimes) {
        const tripInfo = trips[st.trip_id] || {};
        const routeId = tripInfo.route_id || '';
        const serviceId = tripInfo.service_id || '';
        if (!serviceIds.has(serviceId)) continue;
        if (routeFilter && routeId !== routeFilter) continue;
        const arrTime = st.arrival_time || st.departure_time || '';
        if (arrTime <= minTime) continue;
        const rname = routes[routeId]?.route_short_name || routeId;
        const headsign = tripInfo.trip_headsign || '';
        if (headsignFilter && !headsign.toLowerCase().includes(headsignFilter)) continue;
        const dedup = `${rname}|${arrTime}|${headsign}`;
        if (seen.has(dedup)) continue;
        seen.add(dedup);
        results.push({ route: rname, headsign, time: arrTime });
      }
      results.sort((a, b) => a.time.localeCompare(b.time));
      return results;
    }

    let upcoming = findUpcoming(activeServices, currentTime);
    let dateLabel = 'today';

    if (!upcoming.length) {
      // Try tomorrow
      const tomorrow = new Date(now.getTime() + 86400000);
      const ty = String(tomorrow.getUTCFullYear());
      const tm = String(tomorrow.getUTCMonth() + 1).padStart(2, '0');
      const td = String(tomorrow.getUTCDate()).padStart(2, '0');
      const tomorrowServices = getActiveServiceIds(`${ty}${tm}${td}`);
      upcoming = findUpcoming(tomorrowServices, '00:00:00');
      dateLabel = 'tomorrow';
    }

    console.log(`No real-time data available. Showing scheduled times for ${dateLabel}:`);

    if (!upcoming.length) {
      console.log(`  No upcoming departures found for ${dateLabel}.`);
      return;
    }
    for (const u of upcoming.slice(0, 15)) {
      let timeStr = u.time;
      try {
        const [h, m] = u.time.split(':');
        let hr = parseInt(h);
        const ampm = hr >= 12 ? 'PM' : 'AM';
        if (hr > 12) hr -= 12; else if (hr === 0) hr = 12;
        timeStr = `${hr}:${m} ${ampm}`;
      } catch {}
      console.log(`  🚌 Route ${u.route} → ${u.headsign} at ${timeStr}`);
    }
  }
}

function cmdStops(opts) {
  if (!ensureGtfs()) return;
  const stops = loadStops();

  if (opts.search) {
    const query = opts.search.toLowerCase();
    const matches = Object.values(stops).filter(s =>
      (s.stop_name || '').toLowerCase().includes(query) ||
      (s.stop_desc || '').toLowerCase().includes(query)
    );
    if (!matches.length) { console.log(`No stops found matching '${opts.search}'.`); return; }
    console.log(`\n=== Stops matching '${opts.search}' (${matches.length} found) ===\n`);
    for (const s of matches.sort((a, b) => a.stop_name.localeCompare(b.stop_name)).slice(0, 25)) {
      console.log(`  📍 ${s.stop_name}`);
      console.log(`     ID: ${s.stop_id}  |  (${s.stop_lat}, ${s.stop_lon})`);
      if (s.stop_desc) console.log(`     ${s.stop_desc}`);
      console.log();
    }
  } else if (opts.near) {
    const parts = opts.near.split(',');
    if (parts.length !== 2) { console.log('Invalid format. Use: --near LAT,LON'); return; }
    const [lat, lon] = parts.map(Number);
    if (isNaN(lat) || isNaN(lon)) { console.log('Invalid format. Use: --near LAT,LON'); return; }
    const radius = opts.radius ? parseFloat(opts.radius) : 0.5;

    const nearby = [];
    for (const s of Object.values(stops)) {
      const slat = parseFloat(s.stop_lat), slon = parseFloat(s.stop_lon);
      if (isNaN(slat) || isNaN(slon)) continue;
      const dist = haversine(lat, lon, slat, slon);
      if (dist <= radius) nearby.push([dist, s]);
    }
    nearby.sort((a, b) => a[0] - b[0]);

    if (!nearby.length) { console.log(`No stops found within ${radius} miles of (${lat}, ${lon}).`); return; }
    console.log(`\n=== Nearby Stops (${nearby.length} within ${radius} mi) ===\n`);
    for (const [dist, s] of nearby.slice(0, 20)) {
      console.log(`  📍 ${s.stop_name} — ${dist.toFixed(2)} mi`);
      console.log(`     ID: ${s.stop_id}`);
      console.log();
    }
  } else {
    console.log('Provide --search <name> or --near LAT,LON');
  }
}

function cmdRoutes() {
  if (!ensureGtfs()) return;
  const routes = loadRoutes();
  const typeNames = { '0': 'Tram', '1': 'Subway', '2': 'Rail', '3': 'Bus', '4': 'Ferry' };

  console.log(`\n=== CapMetro Routes (${Object.keys(routes).length}) ===\n`);
  for (const rid of Object.keys(routes).sort((a, b) => a.padStart(5, '0').localeCompare(b.padStart(5, '0')))) {
    const r = routes[rid];
    const rtype = typeNames[r.route_type || '3'] || 'Other';
    const short = r.route_short_name || rid;
    const longName = r.route_long_name || '';
    console.log(`  ${short.padStart(6)} | ${rtype.padEnd(5)} | ${longName}`);
  }
}

function cmdRouteInfo(opts) {
  if (!ensureGtfs()) return;
  let routeId = opts.route;
  const routes = loadRoutes();
  const trips = loadTrips();
  const stops = loadStops();

  if (!routes[routeId]) {
    // Try matching by short name
    const match = Object.entries(routes).find(([, r]) => r.route_short_name === routeId);
    if (match) routeId = match[0];
    else { console.log(`Route '${opts.route}' not found.`); return; }
  }

  const r = routes[routeId];
  console.log(`\n=== Route ${r.route_short_name || routeId} — ${r.route_long_name || ''} ===`);
  console.log(`    Type: ${r.route_type || '?'}  |  ID: ${routeId}`);
  if (r.route_url) console.log(`    URL: ${r.route_url}`);
  console.log();

  const routeTrips = Object.values(trips).filter(t => t.route_id === routeId);
  if (!routeTrips.length) { console.log('No trips found for this route.'); return; }

  const dir0 = routeTrips.filter(t => t.direction_id === '0');
  const sampleTrip = (dir0.length ? dir0 : routeTrips)[0];
  const stopTimes = loadStopTimesForTrip(sampleTrip.trip_id);

  if (stopTimes.length) {
    console.log(`Stops (direction: ${sampleTrip.trip_headsign || ''}):`);
    for (const st of stopTimes) {
      const sname = stops[st.stop_id]?.stop_name || st.stop_id;
      console.log(`  ${(st.stop_sequence || '').padStart(3)}. ${sname} (ID: ${st.stop_id})`);
    }
  }
}

// ---------------------------------------------------------------------------
// CLI
// ---------------------------------------------------------------------------

function main() {
  const args = process.argv.slice(2);
  const command = args[0];

  if (!command || command === '--help' || command === '-h') {
    console.log(`CapMetro Austin Transit — OpenClaw Skill

Commands:
  alerts         Show current service alerts
  vehicles       Show real-time vehicle positions [--route ID]
  arrivals       Next arrivals at a stop (--stop ID | --stop-search NAME) [--route ID] [--headsign TEXT]
  stops          Search for stops (--search NAME | --near LAT,LON [--radius MI])
  routes         List all routes
  route-info     Get route details and stops (--route ID)
  refresh-gtfs   Download/refresh GTFS static data`);
    return;
  }

  const rest = args.slice(1);

  const optDefs = {
    route: { type: 'string' },
    stop: { type: 'string' },
    'stop-search': { type: 'string' },
    headsign: { type: 'string' },
    search: { type: 'string' },
    near: { type: 'string' },
    radius: { type: 'string' },
  };

  let opts = {};
  try {
    const parsed = parseArgs({ args: rest, options: optDefs, allowPositionals: true, strict: false });
    opts = parsed.values;
  } catch (err) {
    console.error(`Error parsing arguments: ${err.message}`);
    process.exit(1);
  }

  const handlers = {
    'refresh-gtfs': () => cmdRefreshGtfs(),
    alerts: () => cmdAlerts(),
    vehicles: () => cmdVehicles(opts),
    arrivals: () => cmdArrivals(opts),
    stops: () => cmdStops(opts),
    routes: () => cmdRoutes(),
    'route-info': () => cmdRouteInfo(opts),
  };

  if (handlers[command]) {
    Promise.resolve(handlers[command]()).catch(err => {
      console.error(`Error: ${err.message}`);
      process.exit(1);
    });
  } else {
    console.error(`Unknown command: ${command}`);
    process.exit(1);
  }
}

main();
```

