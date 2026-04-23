---
name: truenas-skill
description: >
  Manage TrueNAS SCALE via API. Check pool health, manage datasets and snapshots,
  monitor alerts, control services, manage apps, orchestrate Dockge container stacks,
  and manage bookmarks. Use when the user asks about their NAS, storage, backups,
  containers, bookmarks, or homelab services.
license: MIT
homepage: https://github.com/anotb/truenas-skill
compatibility: Requires curl, jq, and Node.js 18+. Network access to TrueNAS instance.
metadata: {"author": "anotb", "version": "1.2.0", "openclaw": {"requires": {"env": ["TRUENAS_URL", "TRUENAS_API_KEY"], "bins": ["curl", "jq", "node"]}, "primaryEnv": "TRUENAS_API_KEY"}}
---

# TrueNAS SCALE Skill

Manage a TrueNAS SCALE server and its apps via the TrueNAS API and Dockge Socket.IO.

## Setup

### Required Environment Variables

```
TRUENAS_URL       — TrueNAS base URL (e.g., https://10.0.0.5:444)
TRUENAS_API_KEY   — API key from TrueNAS UI → API Keys
```

### Optional: TLS Configuration

```
TRUENAS_VERIFY_TLS  — Set to "1" to enforce TLS certificate validation (default: skip for self-signed certs)
```

### Optional: Dockge (Docker Compose UI)

```
DOCKGE_URL        — Dockge URL (e.g., http://10.0.0.5:5001)
DOCKGE_USER       — Dockge login username
DOCKGE_PASS       — Dockge login password
```

### Optional: Homelab Service API Keys

See the `references/` directory for per-service env vars. Common ones:

```
SONARR_URL, SONARR_API_KEY           — TV show management
RADARR_URL, RADARR_API_KEY           — Movie management
PROWLARR_URL, PROWLARR_API_KEY       — Indexer management
OVERSEERR_URL, OVERSEERR_API_KEY     — Media request UI
PLEX_URL                             — Media server (no auth on LAN)
TAUTULLI_URL, TAUTULLI_API_KEY       — Plex analytics
QBITTORRENT_URL                      — Torrent client (no auth)
SABNZBD_URL, SABNZBD_API_KEY         — Usenet client
AUDIOBOOKSHELF_URL, AUDIOBOOKSHELF_API_KEY
NTFY_URL                             — Push notifications
SYNCTHING_URL, SYNCTHING_API_KEY     — File sync
N8N_URL, N8N_API_KEY                 — Workflow automation
NOCODB_URL, NOCODB_API_KEY           — Database
CHANGEDETECTION_URL, CHANGEDETECTION_API_KEY
CRAFTY_URL, CRAFTY_API_KEY           — Game servers
LAZYLIBRARIAN_URL, LAZYLIBRARIAN_API_KEY
METUBE_URL                           — YouTube downloader
KARAKEEP_URL, KARAKEEP_API_KEY       — Bookmarks with AI tagging
```

## API Notes

**HTTPS REQUIRED:** TrueNAS auto-revokes API keys used over HTTP.

> **REST API Deprecation Notice:** The REST API (`/api/v2.0/`) is deprecated in TrueNAS 25.04
> and **fully removed in 26.04**. Use the WebSocket API (via `scripts/truenas-ws.mjs`) as
> the forward-compatible method. REST examples below still work on 24.10 and 25.x.

### REST API (Legacy)

```bash
curl -sk "$TRUENAS_URL/api/v2.0/[endpoint]" \
  -H "Authorization: Bearer $TRUENAS_API_KEY"
```

The `-k` flag is needed for self-signed certificates (common on home servers).

### WebSocket API (Recommended)

The WebSocket API uses a DDP-like protocol (Meteor style). REST paths become dot notation:
`/api/v2.0/app` → `app.query`, `/api/v2.0/system/info` → `system.info`.

```javascript
// Connect: wss://<host>/websocket (rejectUnauthorized: false for self-signed)

// 1. Handshake
send: {"msg": "connect", "version": "1", "support": ["1"]}
recv: {"msg": "connected", "session": "..."}

// 2. Authenticate
send: {"id": "1", "msg": "method", "method": "auth.login_with_api_key", "params": ["API_KEY"]}
recv: {"id": "1", "msg": "result", "result": true}

// 3. Call methods
send: {"id": "2", "msg": "method", "method": "system.info", "params": []}
send: {"id": "3", "msg": "method", "method": "app.query", "params": []}
```

Use the helper script for WebSocket calls: `node scripts/truenas-ws.mjs <method> [params_json]`

## Security Notes

- **Self-signed certificates:** TLS verification is skipped by default (`curl -k`, `rejectUnauthorized: false`) because homelab servers typically use self-signed certs. Set `TRUENAS_VERIFY_TLS=1` to enforce strict TLS validation.
- **API key scope:** Use a read-only or least-privilege API key when possible. TrueNAS lets you scope keys to specific endpoints.
- **Credentials stay local:** All env vars are read at runtime and sent only to the configured service endpoints. Nothing is phoned home.

## Core Operations

### System Info

```bash
curl -sk "$TRUENAS_URL/api/v2.0/system/info" -H "Authorization: Bearer $TRUENAS_API_KEY"
```

### Pool Health

```bash
# All pools with health status
curl -sk "$TRUENAS_URL/api/v2.0/pool" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | {name, healthy}'

# Or via WebSocket
node scripts/truenas-ws.mjs pool.query '[]'
```

The API returns a `.healthy` boolean per pool. For deeper status, inspect the full pool object.

### Active Alerts

```bash
curl -sk "$TRUENAS_URL/api/v2.0/alert/list" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | {level, formatted}'
```

### Running Services

```bash
curl -sk "$TRUENAS_URL/api/v2.0/service" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | select(.state == "RUNNING") | .service'
```

## Dataset Management

### List Datasets

```bash
curl -sk "$TRUENAS_URL/api/v2.0/pool/dataset" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | {name, type, used: .used.parsed, available: .available.parsed}'
```

### Create Dataset

```bash
curl -sk -X POST "$TRUENAS_URL/api/v2.0/pool/dataset" \
  -H "Authorization: Bearer $TRUENAS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "pool/path/new-dataset"}'
```

### Delete Dataset

```bash
# Destructive — confirm with user first
curl -sk -X DELETE "$TRUENAS_URL/api/v2.0/pool/dataset/id/DATASET_ID" \
  -H "Authorization: Bearer $TRUENAS_API_KEY"
```

## Snapshots & Replication

### List Snapshots

```bash
# WebSocket (required on 25.10+, /api/v2.0/zfs/snapshot returns 404)
node scripts/truenas-ws.mjs zfs.snapshot.query '[]'
```

### Create Snapshot

```bash
node scripts/truenas-ws.mjs zfs.snapshot.create '[{"dataset": "pool/dataset", "name": "manual-YYYY-MM-DD"}]'
```

### Snapshot Task Status

```bash
curl -sk "$TRUENAS_URL/api/v2.0/pool/snapshottask" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | {dataset, schedule, enabled}'
```

### Replication Health

```bash
curl -sk "$TRUENAS_URL/api/v2.0/replication" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | {name, state: .state.state}'
```

## App Management

TrueNAS Apps are the official marketplace for installing containerized services.

### List Installed Apps

```bash
curl -sk "$TRUENAS_URL/api/v2.0/app" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | {name, state, version}'
```

### Check for Updates

```bash
curl -sk "$TRUENAS_URL/api/v2.0/app" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | select(.upgrade_available) | .name'
```

### Install / Update Apps

See `references/app-installation.md` for the full installation guide covering:
- Checking app templates and storage requirements
- Creating datasets with proper ACLs
- Installing with correct storage mappings
- Handling apps with multiple storage mounts

### App Status

```bash
curl -sk "$TRUENAS_URL/api/v2.0/app?name=APP_NAME" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[0] | {name, state, portals}'
```

## Dockge (Docker Compose Stacks)

Dockge is a companion UI for Docker Compose stacks not in the TrueNAS Apps catalog.
It uses Socket.IO, not REST. Use the provided scripts.

### Prerequisites

```bash
npm install   # in this skill's root directory
```

### List Stacks

```bash
node scripts/dockge-list.mjs
```

### Update Stacks

```bash
# Update all running stacks
node scripts/dockge-update.mjs

# Update specific stacks
node scripts/dockge-update.mjs mystack1 mystack2
```

### Socket.IO Protocol Details

Dockge uses Socket.IO with WebSocket transport.

**Status codes:**
- 1 = inactive/exited
- 3 = running
- 4 = updating

**Key events:**
- `login` — authenticate with username/password
- `stackList` — get all stacks (received via `agent` event)
- `agent`, "", "updateStack", stackName — trigger pull + restart

**Note:** Stacks prefixed with `ix-` are TrueNAS-managed apps visible to Dockge — skip those when updating.

## Monitoring Checklist

Run these commands for a quick health overview:

```bash
# Pool health
curl -sk "$TRUENAS_URL/api/v2.0/pool" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | {name, healthy}'

# Active alerts
curl -sk "$TRUENAS_URL/api/v2.0/alert/list" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | {level, formatted}'

# Running services
curl -sk "$TRUENAS_URL/api/v2.0/service" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | select(.state == "RUNNING") | .service'

# App updates available
curl -sk "$TRUENAS_URL/api/v2.0/app" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | select(.upgrade_available) | .name'

# Replication status
curl -sk "$TRUENAS_URL/api/v2.0/replication" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | {name, state: .state.state}'
```

## Homelab Services

This skill includes reference files for common homelab service categories. Each covers
API patterns, env vars, and common agent tasks for services that typically run alongside
TrueNAS:

| Reference | Services | File |
|-----------|----------|------|
| Media management | Overseerr, Sonarr, Radarr, Prowlarr, Plex, Tautulli | `references/media-management.md` |
| App installation | TrueNAS native app install guide | `references/app-installation.md` |
| Download clients | qBittorrent, SABnzbd, FlareSolverr | `references/downloads.md` |
| Homelab services | ntfy, Syncthing, n8n, NocoDB, ChangeDetection, Crafty | `references/homelab-services.md` |
| Books & media | Audiobookshelf, LazyLibrarian, Calibre-Web, MeTube | `references/books-and-media.md` |
| Bookmarks | Karakeep (AI-powered bookmark manager) | `references/bookmarks.md` |

Load the relevant reference file when the user asks about a specific service category.

## Common Tasks

### "Check NAS health"

Run the monitoring checklist above. Summarize pool states, alerts, and any pending updates.

### "What's running?"

```bash
# TrueNAS apps
curl -sk "$TRUENAS_URL/api/v2.0/app" -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[] | select(.state == "RUNNING") | .name'

# Dockge stacks (if configured)
node scripts/dockge-list.mjs
```

### "Install an app"

Follow the guide in `references/app-installation.md`:
1. Check app template for storage requirements
2. Create dataset(s) under the apps pool
3. Set ACL with apps preset
4. Install app with correct storage mappings

### "Take a snapshot"

```bash
node scripts/truenas-ws.mjs zfs.snapshot.create '[{"dataset": "pool/dataset", "name": "manual-snapshot-name"}]'
```

### "What's downloading?"

See `references/downloads.md` for qBittorrent and SABnzbd API commands.

### "Add a movie/show"

See `references/media-management.md` for Overseerr request workflow.

## [Additional Markdown]

### README.md

# TrueNAS Skill

An AI agent skill for managing TrueNAS SCALE via its API. Check pool health, manage datasets and snapshots, monitor alerts, control apps, orchestrate Dockge container stacks, and manage bookmarks — all through natural language.

Works with [Claude Code](https://docs.anthropic.com/en/docs/claude-code), [OpenClaw](https://github.com/openclaw/openclaw), [Cursor](https://cursor.com), and any tool supporting the [SKILL.md](https://agentskills.io) standard.

Part of [unsol.dev](https://unsol.dev)

## Prerequisites

- TrueNAS SCALE instance with API access
- `curl` and `jq` installed
- Node.js 18+ (for WebSocket and Dockge scripts)

## Installation

### OpenClaw (via ClawHub)

```bash
clawhub install truenas-skill
```

### Claude Code

```bash
git clone https://github.com/anotb/truenas-skill.git ~/.claude/skills/truenas-skill
cd ~/.claude/skills/truenas-skill && npm install
```

### Cursor / Other

Clone to your agent's skill directory and run `npm install`.

## Configuration

1. Generate an API key in TrueNAS UI > API Keys
2. Set environment variables (copy `.env.example` to `.env` and fill in values):

```bash
# Required
export TRUENAS_URL=https://10.0.0.5:444
export TRUENAS_API_KEY=your-api-key

# Optional: Dockge
export DOCKGE_URL=http://10.0.0.5:5001
export DOCKGE_USER=your-username
export DOCKGE_PASS=your-password
```

See `.env.example` for the full list of optional service API keys.

**Important:** TrueNAS auto-revokes API keys used over HTTP. Always use HTTPS.

> **Note:** The REST API (`/api/v2.0/`) is deprecated in TrueNAS 25.04 and fully removed in
> 26.04. This skill uses the WebSocket API as the primary method for forward compatibility.

## What You Can Do

| Task | How |
|------|-----|
| Check NAS health | Pool status, alerts, service state |
| Manage datasets | Create, list, delete ZFS datasets |
| Snapshots | Create manual snapshots, check schedules (via WebSocket) |
| Replication | Monitor replication job status |
| App management | List apps, check updates, install new apps |
| Dockge stacks | List and update Docker Compose stacks |
| Media requests | Add movies/shows via Overseerr/Radarr/Sonarr |
| Downloads | Check torrent/usenet queues |
| Bookmarks | Save, search, tag bookmarks via Karakeep |
| Monitoring | Plex sessions, sync status, notifications |

## Scripts

| Script | Description |
|--------|-------------|
| `scripts/truenas-ws.mjs` | WebSocket API client for TrueNAS |
| `scripts/dockge-list.mjs` | List Dockge stacks |
| `scripts/dockge-update.mjs` | Update Dockge stacks |

```bash
# Example: get system info via WebSocket
node scripts/truenas-ws.mjs system.info

# Example: list snapshots (filtered by dataset)
node scripts/truenas-ws.mjs zfs.snapshot.query '[[["dataset", "=", "pool/dataset"]]]'

# Example: list all stacks
node scripts/dockge-list.mjs

# Example: update all running stacks
node scripts/dockge-update.mjs
```

## Reference Files

The `references/` directory contains API patterns for common homelab services:

- **media-management.md** — Overseerr, Sonarr, Radarr, Prowlarr, Plex, Tautulli
- **app-installation.md** — TrueNAS native app installation guide
- **downloads.md** — qBittorrent, SABnzbd, FlareSolverr
- **homelab-services.md** — ntfy, Syncthing, n8n, NocoDB, ChangeDetection, Crafty
- **books-and-media.md** — Audiobookshelf, LazyLibrarian, Calibre-Web, MeTube
- **bookmarks.md** — Karakeep (AI-powered bookmark manager)

## Links

- [ClawHub](https://clawhub.ai/skills/truenas-skill) — install via `clawhub install truenas-skill`
- [GitHub](https://github.com/anotb/truenas-skill)

## License

MIT

### references/app-installation.md

# TrueNAS App Installation Guide

Install apps from the TrueNAS Apps catalog with proper dataset and ACL setup.

## Order of Operations

1. **Check app template** — evaluate config options before installing
2. **Create dataset(s)** — under the apps config pool
3. **Set ACL** — apps preset with correct ownership
4. **Install app** — with proper storage mapping and app-specific options

## Step 1: Check App Template

```bash
curl -sk "$TRUENAS_URL/api/v2.0/app/available?name=APP_NAME" \
  -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[0] | {name, train, version: .latest_version}'
```

**Look for:**
- Storage requirements (single folder vs multiple)
- Docker socket mount option
- Device passthrough needs (disks, GPUs)
- Privileged mode requirements
- Environment variables
- Network settings

**CRITICAL: Apps often have MULTIPLE storage mounts.**
Example: Scrutiny has `config` AND `influxdb`. Each storage key you don't explicitly
set to `host_path` defaults to `ixVolume` (auto-managed by TrueNAS).
Check existing installs or app schema to find ALL storage keys.

**Common app-specific options:**

| App | Key Options |
|-----|-------------|
| Uptime Kuma | `mount_docker_socket: true` for container monitoring |
| Scrutiny | Device passthrough for SMART disk access |
| Plex | GPU passthrough, transcode paths |
| *arr apps | Download client paths, media paths |

## Step 2: Create Dataset(s)

Create as child of the apps config pool (inherits NFSv4/passthrough).
Create one dataset per storage mount the app needs.

```bash
# Main app folder
curl -sk -X POST "$TRUENAS_URL/api/v2.0/pool/dataset" \
  -H "Authorization: Bearer $TRUENAS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "apps/config/APP_NAME"}'

# Additional storage mounts as subdatasets
curl -sk -X POST "$TRUENAS_URL/api/v2.0/pool/dataset" \
  -H "Authorization: Bearer $TRUENAS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "apps/config/APP_NAME/influxdb"}'
```

**Known multi-storage apps:**

| App | Storage Keys |
|-----|--------------|
| Scrutiny | `config`, `influxdb` |
| Plex | `config`, `transcode` |
| Jellyfin | `config`, `cache` |

## Step 3: Set ACL (Apps Preset)

**CRITICAL:** Use `user: "apps"` and `group: "apps"` as STRINGS, not numeric uid/gid.

```bash
curl -sk -X POST "$TRUENAS_URL/api/v2.0/filesystem/setacl" \
  -H "Authorization: Bearer $TRUENAS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "path": "/mnt/apps/config/APP_NAME",
    "user": "apps",
    "group": "apps",
    "acltype": "NFS4",
    "dacl": [
      {"tag": "owner@", "type": "ALLOW", "perms": {"BASIC": "FULL_CONTROL"}, "flags": {"BASIC": "INHERIT"}},
      {"tag": "group@", "type": "ALLOW", "perms": {"BASIC": "FULL_CONTROL"}, "flags": {"BASIC": "INHERIT"}},
      {"tag": "everyone@", "type": "ALLOW", "perms": {"BASIC": "MODIFY"}, "flags": {"BASIC": "INHERIT"}},
      {"tag": "GROUP", "type": "ALLOW", "perms": {"BASIC": "MODIFY"}, "flags": {"BASIC": "INHERIT"}, "id": 545},
      {"tag": "GROUP", "type": "ALLOW", "perms": {"BASIC": "FULL_CONTROL"}, "flags": {"BASIC": "INHERIT"}, "id": 544}
    ],
    "options": {"recursive": true}
  }'
```

## Step 4: Install App

**Set ALL storage mounts to host_path — any you miss will default to ixVolume.**

```bash
curl -sk -X POST "$TRUENAS_URL/api/v2.0/app" \
  -H "Authorization: Bearer $TRUENAS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "custom_app": false,
    "catalog_app": "APP_NAME",
    "app_name": "APP_NAME",
    "train": "TRAIN",
    "version": "latest",
    "values": {
      "storage": {
        "config": {
          "type": "host_path",
          "host_path_config": {"path": "/mnt/apps/config/APP_NAME"}
        },
        "data": {
          "type": "host_path",
          "host_path_config": {"path": "/mnt/apps/config/APP_NAME/data"}
        }
      },
      "APP_SECTION": {
        "option": true
      }
    }
  }'
```

**Note:** Check `train` from Step 1 — many apps are in "community" not "stable".

## Verification

```bash
# Check app status
curl -sk "$TRUENAS_URL/api/v2.0/app?name=APP_NAME" \
  -H "Authorization: Bearer $TRUENAS_API_KEY" \
  | jq '.[0] | {name, state, portals, volumes: .active_workloads.volumes}'

# Verify ACL
curl -sk -X POST "$TRUENAS_URL/api/v2.0/filesystem/getacl" \
  -H "Authorization: Bearer $TRUENAS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"path": "/mnt/apps/config/APP_NAME"}' \
  | jq '{uid, gid, acl_count: (.acl | length)}'
```

## Update Existing App

```bash
curl -sk -X PUT "$TRUENAS_URL/api/v2.0/app/id/APP_NAME" \
  -H "Authorization: Bearer $TRUENAS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"values": {"section": {"option": "value"}}}'
```

## Important Notes

- **TrueNAS is an appliance** — use API only, no SSH/custom scripts
- **API key auth** — use Bearer token with API key from TrueNAS UI
- **Check train** — apps may be in "stable", "community", or "enterprise"
- **ACL strings** — always use `user: "apps"` not `uid: 568`
- **Evaluate templates** — don't install with empty `values: {}`
- **ALL storage mounts** — each storage key you don't set to `host_path` defaults to `ixVolume`

### references/bookmarks.md

# Bookmarks — Karakeep

Karakeep (formerly Hoarder) is a self-hosted bookmark manager with AI-powered tagging and summarization.

## Environment Variables

```
KARAKEEP_URL       — Karakeep base URL (e.g., http://10.0.0.5:3000)
KARAKEEP_API_KEY   — Bearer token from Settings > API Keys
```

## Authentication

All requests use Bearer token auth. Generate a key in the Karakeep web UI at **Settings > API Keys**.

```bash
# Verify auth
curl -s "$KARAKEEP_URL/api/v1/users/me" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY"
```

## Common Operations

### Save a Bookmark

```bash
# Save a link
curl -s -X POST "$KARAKEEP_URL/api/v1/bookmarks" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "link", "url": "https://example.com"}'

# Save a text note (Markdown supported)
curl -s -X POST "$KARAKEEP_URL/api/v1/bookmarks" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "text", "text": "# My Note\nSome content here"}'
```

### List Bookmarks

```bash
curl -s "$KARAKEEP_URL/api/v1/bookmarks?limit=20" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY"
```

Response uses cursor-based pagination. Use `nextCursor` from the response for the next page.

### Search Bookmarks

```bash
curl -s "$KARAKEEP_URL/api/v1/bookmarks/search?q=QUERY" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY"
```

**Query language:**
- Free text: `machine learning`
- Tag filter: `#ai`
- Status: `is:archived`, `is:favourited`
- URL filter: `url:github.com`
- Boolean: `#ai and is:favourited`
- Grouped: `(#ai or #automation) and is:archived`

### Get / Update / Delete a Bookmark

```bash
# Get
curl -s "$KARAKEEP_URL/api/v1/bookmarks/BOOKMARK_ID" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY"

# Update (e.g., archive)
curl -s -X PATCH "$KARAKEEP_URL/api/v1/bookmarks/BOOKMARK_ID" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"archived": true}'

# Delete — destructive, confirm with user first
curl -s -X DELETE "$KARAKEEP_URL/api/v1/bookmarks/BOOKMARK_ID" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY"
```

## Tags

```bash
# List all tags (sorted by usage)
curl -s "$KARAKEEP_URL/api/v1/tags" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY"

# Tag a bookmark
curl -s -X POST "$KARAKEEP_URL/api/v1/bookmarks/BOOKMARK_ID/tags" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tags": [{"tagName": "my-tag"}]}'

# Remove tag from bookmark
curl -s -X DELETE "$KARAKEEP_URL/api/v1/bookmarks/BOOKMARK_ID/tags" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tags": [{"tagName": "my-tag"}]}'
```

Tags track `attachedBy` (ai or human) with counts in `numBookmarksByAttachedType`.

## Lists

```bash
# List all lists
curl -s "$KARAKEEP_URL/api/v1/lists" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY"

# Create a manual list
curl -s -X POST "$KARAKEEP_URL/api/v1/lists" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "Reading List", "icon": "📚"}'

# Create a smart list (auto-populated by query)
curl -s -X POST "$KARAKEEP_URL/api/v1/lists" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "AI Articles", "icon": "🤖", "type": "smart", "query": "#ai"}'

# Add bookmark to list
curl -s -X PUT "$KARAKEEP_URL/api/v1/lists/LIST_ID/bookmarks/BOOKMARK_ID" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY"
```

## AI Features

```bash
# Trigger AI summarization
curl -s -X POST "$KARAKEEP_URL/api/v1/bookmarks/BOOKMARK_ID/summarize" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY"
```

AI tagging runs automatically on new bookmarks. Summary and tags appear in the bookmark's `summary`, `tags`, `taggingStatus`, and `summarizationStatus` fields.

## User Stats

```bash
curl -s "$KARAKEEP_URL/api/v1/users/me/stats" \
  -H "Authorization: Bearer $KARAKEEP_API_KEY"
```

## Common Agent Tasks

### "Save this link"

POST to `/api/v1/bookmarks` with `type: "link"` and the URL. AI tagging and summarization run automatically.

### "Search my bookmarks"

Use the search endpoint with the query language. Combine free text, tags, and status filters.

### "What are my most-used tags?"

GET `/api/v1/tags` — returns tags sorted by usage count by default.

### references/books-and-media.md

# Books & Media

Book and media services for audiobooks, ebooks, and video downloads.
Each service is independent — users pick what applies to their setup.

## Environment Variables

```
AUDIOBOOKSHELF_URL, AUDIOBOOKSHELF_API_KEY
LAZYLIBRARIAN_URL, LAZYLIBRARIAN_API_KEY
METUBE_URL                           — YouTube downloader (no auth)
CALIBRE_WEB_URL                      — Ebook library (session auth, no API key)
```

## Audiobookshelf

```bash
# Health check
curl -s "$AUDIOBOOKSHELF_URL/healthcheck"

# Verify auth
curl -s -X POST "$AUDIOBOOKSHELF_URL/api/authorize" \
  -H "Authorization: Bearer $AUDIOBOOKSHELF_API_KEY"

# Libraries
curl -s "$AUDIOBOOKSHELF_URL/api/libraries" -H "Authorization: Bearer $AUDIOBOOKSHELF_API_KEY"

# Library items
curl -s "$AUDIOBOOKSHELF_URL/api/libraries/LIB_ID/items" \
  -H "Authorization: Bearer $AUDIOBOOKSHELF_API_KEY"

# Search
curl -s "$AUDIOBOOKSHELF_URL/api/libraries/LIB_ID/search?q=QUERY" \
  -H "Authorization: Bearer $AUDIOBOOKSHELF_API_KEY"

# Listening stats
curl -s "$AUDIOBOOKSHELF_URL/api/me/listening-stats" \
  -H "Authorization: Bearer $AUDIOBOOKSHELF_API_KEY"
```

## LazyLibrarian (Book Manager)

```bash
# Version/status
curl -s "$LAZYLIBRARIAN_URL/api?cmd=getVersion&apikey=$LAZYLIBRARIAN_API_KEY"

# Search for books
curl -s "$LAZYLIBRARIAN_URL/api?cmd=searchBook&name=QUERY&apikey=$LAZYLIBRARIAN_API_KEY"

# Search for author
curl -s "$LAZYLIBRARIAN_URL/api?cmd=findAuthor&name=AUTHOR&apikey=$LAZYLIBRARIAN_API_KEY"

# Get wanted books
curl -s "$LAZYLIBRARIAN_URL/api?cmd=getWanted&apikey=$LAZYLIBRARIAN_API_KEY"
```

## MeTube (YouTube Downloader)

```bash
# Queue download
curl -X POST "$METUBE_URL/add" -H "Content-Type: application/json" \
  -d '{"url": "YOUTUBE_URL", "quality": "best"}'

# History
curl -s "$METUBE_URL/api/history"
```

## Calibre-Web (Ebook Library)

Calibre-Web uses session authentication (username/password), not API keys.
The OPDS feed is available at `/opds` for e-reader integration.

## Common Agent Tasks

### "Search for an audiobook"

Use Audiobookshelf's search endpoint with the library ID.

### "Find a book"

Use LazyLibrarian's `searchBook` command.

### "Download a YouTube video"

Use MeTube's `/add` endpoint with the video URL.

### references/downloads.md

# Download Clients

Torrent and usenet download clients commonly used with TrueNAS homelab setups.

## Environment Variables

```
QBITTORRENT_URL                      — qBittorrent web UI (typically no auth)
SABNZBD_URL, SABNZBD_API_KEY         — SABnzbd usenet client
FLARESOLVERR_URL                     — Captcha solving proxy (no auth)
```

## qBittorrent

```bash
# All torrents
curl -s "$QBITTORRENT_URL/api/v2/torrents/info"

# Active torrents only
curl -s "$QBITTORRENT_URL/api/v2/torrents/info?filter=active" \
  | jq '.[] | {name, progress, state}'

# Pause all
curl -s "$QBITTORRENT_URL/api/v2/torrents/pause?hashes=all"

# Resume all
curl -s "$QBITTORRENT_URL/api/v2/torrents/resume?hashes=all"

# Add magnet link
curl -X POST "$QBITTORRENT_URL/api/v2/torrents/add" -d "urls=MAGNET_LINK"
```

## SABnzbd

```bash
# Queue
curl -s "$SABNZBD_URL/api?mode=queue&output=json&apikey=$SABNZBD_API_KEY"

# History
curl -s "$SABNZBD_URL/api?mode=history&output=json&apikey=$SABNZBD_API_KEY"

# Pause
curl -s "$SABNZBD_URL/api?mode=pause&apikey=$SABNZBD_API_KEY"

# Resume
curl -s "$SABNZBD_URL/api?mode=resume&apikey=$SABNZBD_API_KEY"
```

## FlareSolverr

Captcha-solving proxy used by Prowlarr and other indexer tools.

```bash
# Health check
curl -s "$FLARESOLVERR_URL/health"

# Solve captcha
curl -X POST "$FLARESOLVERR_URL/v1" -H "Content-Type: application/json" \
  -d '{"cmd": "request.get", "url": "https://example.com", "maxTimeout": 60000}'
```

## Common Agent Tasks

### "What's downloading?"

```bash
# Torrents
curl -s "$QBITTORRENT_URL/api/v2/torrents/info?filter=active" \
  | jq '.[] | {name, progress, state}'

# Usenet
curl -s "$SABNZBD_URL/api?mode=queue&output=json&apikey=$SABNZBD_API_KEY" \
  | jq '.queue.slots'
```

### "Pause/resume all downloads"

Use the pause/resume endpoints above for both clients.

### references/homelab-services.md

# Homelab Services

Automation, monitoring, and utility services commonly run alongside TrueNAS.
Each service is independent — users pick what applies to their setup.

## Environment Variables

```
NTFY_URL                             — Push notifications (no auth)
SYNCTHING_URL, SYNCTHING_API_KEY     — File sync
N8N_URL, N8N_API_KEY                 — Workflow automation
NOCODB_URL, NOCODB_API_KEY           — Spreadsheet database
CHANGEDETECTION_URL, CHANGEDETECTION_API_KEY — Website monitoring
CRAFTY_URL, CRAFTY_API_KEY           — Minecraft server management
```

## ntfy (Push Notifications)

```bash
# Send notification
curl -X POST "$NTFY_URL/TOPIC" -d "Message body"

# Send with title and priority
curl -X POST "$NTFY_URL/TOPIC" \
  -H "Title: Alert!" -H "Priority: high" -H "Tags: warning" \
  -d "Message body"

# Health check
curl -s "$NTFY_URL/v1/health"
```

## Syncthing (File Sync)

```bash
# Status
curl -s "$SYNCTHING_URL/rest/system/status" -H "X-API-Key: $SYNCTHING_API_KEY"

# Connections
curl -s "$SYNCTHING_URL/rest/system/connections" -H "X-API-Key: $SYNCTHING_API_KEY"

# Folder status
curl -s "$SYNCTHING_URL/rest/db/status?folder=FOLDER_ID" -H "X-API-Key: $SYNCTHING_API_KEY"
```

## n8n (Workflow Automation)

```bash
# List workflows
curl -s "$N8N_URL/api/v1/workflows" -H "X-N8N-API-KEY: $N8N_API_KEY"

# Execute workflow
curl -X POST "$N8N_URL/api/v1/workflows/WORKFLOW_ID/execute" -H "X-N8N-API-KEY: $N8N_API_KEY"

# Get executions
curl -s "$N8N_URL/api/v1/executions" -H "X-N8N-API-KEY: $N8N_API_KEY"
```

## NocoDB (Database)

```bash
# List bases
curl -s "$NOCODB_URL/api/v2/meta/bases" -H "xc-token: $NOCODB_API_KEY"

# List tables in base
curl -s "$NOCODB_URL/api/v2/meta/bases/BASE_ID/tables" -H "xc-token: $NOCODB_API_KEY"

# Read records
curl -s "$NOCODB_URL/api/v2/tables/TABLE_ID/records" -H "xc-token: $NOCODB_API_KEY"

# Create record
curl -X POST "$NOCODB_URL/api/v2/tables/TABLE_ID/records" \
  -H "xc-token: $NOCODB_API_KEY" \
  -H "Content-Type: application/json" -d '{...}'
```

## ChangeDetection.io (Website Monitoring)

```bash
# List watches
curl -s "$CHANGEDETECTION_URL/api/v1/watch" -H "x-api-key: $CHANGEDETECTION_API_KEY"

# Get specific watch
curl -s "$CHANGEDETECTION_URL/api/v1/watch/UUID" -H "x-api-key: $CHANGEDETECTION_API_KEY"

# Trigger recheck
curl -X POST "$CHANGEDETECTION_URL/api/v1/watch/UUID/recheck" \
  -H "x-api-key: $CHANGEDETECTION_API_KEY"

# Add watch
curl -X POST "$CHANGEDETECTION_URL/api/v1/watch" \
  -H "x-api-key: $CHANGEDETECTION_API_KEY" \
  -H "Content-Type: application/json" -d '{"url": "https://example.com"}'
```

## Crafty (Minecraft Server Management)

```bash
# List servers
curl -sk "$CRAFTY_URL/api/v2/servers" -H "Authorization: Bearer $CRAFTY_API_KEY"

# Start server
curl -sk -X POST "$CRAFTY_URL/api/v2/servers/SERVER_ID/action/start_server" \
  -H "Authorization: Bearer $CRAFTY_API_KEY"

# Stop server
curl -sk -X POST "$CRAFTY_URL/api/v2/servers/SERVER_ID/action/stop_server" \
  -H "Authorization: Bearer $CRAFTY_API_KEY"

# Send command
curl -sk -X POST "$CRAFTY_URL/api/v2/servers/SERVER_ID/stdin" \
  -H "Authorization: Bearer $CRAFTY_API_KEY" -d '{"command": "say Hello!"}'
```

## Common Agent Tasks

### "Send a notification"

Use ntfy to push a message to a topic. Subscribers on that topic get the notification
on their phone/desktop.

### "Check sync status"

Use Syncthing's folder status endpoint to see if folders are in sync.

### "Run a workflow"

Use n8n's execute endpoint with the workflow ID.

### "Monitor a website"

Add a URL to ChangeDetection and it will track changes automatically.

### references/media-management.md

# Media Management

Media request and library management services commonly run alongside TrueNAS.

## Environment Variables

```
OVERSEERR_URL, OVERSEERR_API_KEY     — Media request UI (primary interface)
SONARR_URL, SONARR_API_KEY           — TV show management
RADARR_URL, RADARR_API_KEY           — Movie management
PROWLARR_URL, PROWLARR_API_KEY       — Indexer management
PLEX_URL                             — Media server (typically no auth on LAN)
TAUTULLI_URL, TAUTULLI_API_KEY       — Plex analytics
```

## Overseerr (Media Requests) — PRIMARY INTERFACE

Route all media requests through Overseerr first, not directly to Radarr/Sonarr.
This keeps everything in sync and tracks request history.

### Search

```bash
curl -s "$OVERSEERR_URL/api/v1/search?query=QUERY" -H "X-Api-Key: $OVERSEERR_API_KEY"
```

### Get Details

```bash
# Movie (by TMDB ID)
curl -s "$OVERSEERR_URL/api/v1/movie/TMDB_ID" -H "X-Api-Key: $OVERSEERR_API_KEY"

# TV show (by TMDB ID)
curl -s "$OVERSEERR_URL/api/v1/tv/TMDB_ID" -H "X-Api-Key: $OVERSEERR_API_KEY"
```

### Submit Request

```bash
curl -X POST "$OVERSEERR_URL/api/v1/request" -H "X-Api-Key: $OVERSEERR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"mediaType":"movie","mediaId":TMDB_ID,"rootFolder":"/data/media/movies"}'
```

### Request Body Schema

```json
{
  "mediaType": "movie" | "tv",
  "mediaId": 12345,           // TMDB ID (required)
  "tvdbId": 67890,            // For TV shows (optional, helps matching)
  "seasons": [1, 2] | "all",  // For TV shows
  "is4k": false,
  "serverId": 0,              // 0 = default server
  "profileId": 7,             // Quality profile ID — check your Radarr/Sonarr profiles
  "rootFolder": "/data/media/movies",  // Override destination folder
  "languageProfileId": 1,
  "tags": []
}
```

**Note:** `profileId` and `rootFolder` are user-configurable. Check your Radarr/Sonarr
quality profiles and root folder paths — they vary per setup.

### Folder Routing (Customizable)

You can organize media into genre-based folders. Configure root folders in Radarr/Sonarr,
then set the `rootFolder` in Overseerr requests accordingly.

Example folder structure (customize to your setup):

| Content Type | Example Path | When to Use |
|--------------|-------------|-------------|
| General movies | `/data/media/movies` | Default |
| Documentaries | `/data/media/documentaries` | Documentary genre |
| Kids content | `/data/media/kids` | Kids-rated content |
| Regional content | `/data/media/regional` | Non-English language films |

The routing logic is up to you — determine the right folder based on language, genre,
or content rating from the search results.

### Manage Requests

```bash
# Pending requests
curl -s "$OVERSEERR_URL/api/v1/request?take=20&filter=pending" -H "X-Api-Key: $OVERSEERR_API_KEY"

# Approve request
curl -X POST "$OVERSEERR_URL/api/v1/request/ID/approve" -H "X-Api-Key: $OVERSEERR_API_KEY"

# Request count summary
curl -s "$OVERSEERR_URL/api/v1/request/count" -H "X-Api-Key: $OVERSEERR_API_KEY"
```

## Sonarr (TV Shows)

```bash
# List series
curl -s "$SONARR_URL/api/v3/series" -H "X-Api-Key: $SONARR_API_KEY"

# Search for show
curl -s "$SONARR_URL/api/v3/series/lookup?term=QUERY" -H "X-Api-Key: $SONARR_API_KEY"

# Queue (downloading)
curl -s "$SONARR_URL/api/v3/queue" -H "X-Api-Key: $SONARR_API_KEY"

# Calendar (upcoming episodes)
curl -s "$SONARR_URL/api/v3/calendar?start=DATE&end=DATE" -H "X-Api-Key: $SONARR_API_KEY"

# Add series directly (fallback if Overseerr unavailable)
curl -X POST "$SONARR_URL/api/v3/series" -H "X-Api-Key: $SONARR_API_KEY" \
  -H "Content-Type: application/json" -d '{...series object from lookup...}'
```

## Radarr (Movies)

```bash
# List movies
curl -s "$RADARR_URL/api/v3/movie" -H "X-Api-Key: $RADARR_API_KEY"

# Search for movie
curl -s "$RADARR_URL/api/v3/movie/lookup?term=QUERY" -H "X-Api-Key: $RADARR_API_KEY"

# Queue (downloading)
curl -s "$RADARR_URL/api/v3/queue" -H "X-Api-Key: $RADARR_API_KEY"

# Add movie directly (fallback if Overseerr unavailable)
curl -X POST "$RADARR_URL/api/v3/movie" -H "X-Api-Key: $RADARR_API_KEY" \
  -H "Content-Type: application/json" -d '{...movie object from lookup...}'
```

## Prowlarr (Indexers)

```bash
# List indexers
curl -s "$PROWLARR_URL/api/v1/indexer" -H "X-Api-Key: $PROWLARR_API_KEY"

# Search all indexers
curl -s "$PROWLARR_URL/api/v1/search?query=QUERY&type=search" -H "X-Api-Key: $PROWLARR_API_KEY"

# Indexer performance stats
curl -s "$PROWLARR_URL/api/v1/indexerstats" -H "X-Api-Key: $PROWLARR_API_KEY"
```

## Plex

```bash
# Libraries
curl -s "$PLEX_URL/library/sections" -H "Accept: application/json"

# Active sessions (who's watching)
curl -s "$PLEX_URL/status/sessions" -H "Accept: application/json"

# Recently added
curl -s "$PLEX_URL/library/recentlyAdded" -H "Accept: application/json"

# Trigger library scan
curl -X GET "$PLEX_URL/library/sections/SECTION_ID/refresh"
```

## Tautulli (Plex Analytics)

```bash
# Current activity
curl -s "$TAUTULLI_URL/api/v2?apikey=$TAUTULLI_API_KEY&cmd=get_activity"

# Watch history
curl -s "$TAUTULLI_URL/api/v2?apikey=$TAUTULLI_API_KEY&cmd=get_history&length=20"

# User stats
curl -s "$TAUTULLI_URL/api/v2?apikey=$TAUTULLI_API_KEY&cmd=get_users"

# Most watched movies (last 30 days)
curl -s "$TAUTULLI_URL/api/v2?apikey=$TAUTULLI_API_KEY&cmd=get_most_watched_movies&time_range=30"

# Monthly play trends
curl -s "$TAUTULLI_URL/api/v2?apikey=$TAUTULLI_API_KEY&cmd=get_plays_per_month"
```

## Common Agent Tasks

### "Add a movie"

1. Search Overseerr: `search?query=TITLE`
2. Get TMDB ID from results
3. Determine root folder based on content type (language, genre, rating)
4. Submit request with appropriate `rootFolder` and `profileId`

### "Add a TV show"

Same flow as movies, but set `mediaType: "tv"` and `seasons: "all"` (or specific seasons).

### "Who's watching?"

Use Tautulli's `get_activity` command for real-time Plex session info.

### "What's coming up?"

Use Sonarr's calendar endpoint with today's date and a future range.

### "What's in the queue?"

Check both Sonarr and Radarr queues for active downloads.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "anotb",
  "slug": "truenas-skill",
  "displayName": "Truenas Skill",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1770871878082,
    "commit": "https://github.com/openclaw/skills/commit/cca70781f30c7128b6a915ac37aae472361f5766"
  },
  "history": [
    {
      "version": "1.1.2",
      "publishedAt": 1770667936491,
      "commit": "https://github.com/openclaw/skills/commit/dbf4a603fcf3b6edc80aa16d00ab3ce883b874e7"
    }
  ]
}
```

### package.json

```json
{
  "name": "truenas-skill",
  "version": "1.2.0",
  "description": "AI agent skill for managing TrueNAS SCALE via API",
  "type": "module",
  "private": true,
  "license": "MIT",
  "engines": {
    "node": ">=18"
  },
  "scripts": {
    "dockge:list": "node scripts/dockge-list.mjs",
    "dockge:update": "node scripts/dockge-update.mjs"
  },
  "dependencies": {
    "socket.io-client": "^4.8.3",
    "ws": "^8.18.0"
  }
}
```

### scripts/dockge-list.mjs

```
#!/usr/bin/env node
/**
 * List Dockge stacks and their status.
 * Usage: node dockge-list.mjs
 *
 * Requires: DOCKGE_URL, DOCKGE_USER, DOCKGE_PASS
 */

import { io } from "socket.io-client";

const DOCKGE_URL = process.env.DOCKGE_URL;
const DOCKGE_USER = process.env.DOCKGE_USER;
const DOCKGE_PASS = process.env.DOCKGE_PASS;

if (!DOCKGE_URL) {
  console.error("Error: DOCKGE_URL env var required (e.g., http://10.0.0.5:5001)");
  process.exit(1);
}

if (!DOCKGE_USER) {
  console.error("Error: DOCKGE_USER env var required");
  process.exit(1);
}

if (!DOCKGE_PASS) {
  console.error("Error: DOCKGE_PASS env var required");
  process.exit(1);
}

const socket = io(DOCKGE_URL, { transports: ["websocket"], reconnection: false });

socket.on("connect", () => {
  console.error("Connected to Dockge");
  socket.emit("login", { username: DOCKGE_USER, password: DOCKGE_PASS, token: "" }, (r) => {
    if (!r || !r.ok) {
      console.error("Login failed:", r?.msg || "no response from server");
      process.exit(1);
    }
    console.error("Logged in. Fetching stacks...");
    socket.emit("stackList");
  });
});

socket.on("connect_error", (err) => {
  console.error("Connection failed:", err.message);
  process.exit(1);
});

socket.on("agent", (eventType, data) => {
  if (eventType === "stackList") {
    if (!data || !data.ok) {
      console.error("Error: stackList failed:", data?.msg || "unknown error");
      process.exit(1);
    }
    console.log(JSON.stringify(
      Object.entries(data.stackList).map(([name, v]) => ({
        name,
        status: v.status,
        state: v.status === 3 ? "running" : "stopped"
      })),
      null, 2
    ));
    socket.disconnect();
    process.exit(0);
  }
});

setTimeout(() => {
  console.error("Timeout: No response after 10s");
  socket.disconnect();
  process.exit(1);
}, 10000);
```

### scripts/dockge-update.mjs

```
#!/usr/bin/env node
/**
 * Update Dockge stacks (pull latest images + restart).
 * Usage: node dockge-update.mjs [stack1] [stack2] ...
 * If no stacks specified, updates all running stacks (excluding ix-* TrueNAS apps).
 *
 * Requires: DOCKGE_URL, DOCKGE_USER, DOCKGE_PASS
 */

import { io } from "socket.io-client";

const DOCKGE_URL = process.env.DOCKGE_URL;
const DOCKGE_USER = process.env.DOCKGE_USER;
const DOCKGE_PASS = process.env.DOCKGE_PASS;

if (!DOCKGE_URL) {
  console.error("Error: DOCKGE_URL env var required (e.g., http://10.0.0.5:5001)");
  process.exit(1);
}

if (!DOCKGE_USER) {
  console.error("Error: DOCKGE_USER env var required");
  process.exit(1);
}

if (!DOCKGE_PASS) {
  console.error("Error: DOCKGE_PASS env var required");
  process.exit(1);
}

const specificStacks = process.argv.slice(2);
const socket = io(DOCKGE_URL, { transports: ["websocket"], reconnection: false });

function updateStacks(stacks) {
  if (stacks.length === 0) {
    console.error("No stacks to update.");
    socket.disconnect();
    process.exit(0);
  }

  console.error(`Updating ${stacks.length} stacks...`);

  stacks.forEach((name, i) => {
    setTimeout(() => {
      socket.emit("agent", "", "updateStack", name, () => {});
      console.error(`  Update requested: ${name}`);

      if (i === stacks.length - 1) {
        setTimeout(() => {
          console.error("All updateStack commands sent.");
          console.log(JSON.stringify({ updated: stacks }));
          socket.disconnect();
          process.exit(0);
        }, 1000);
      }
    }, i * 200);
  });
}

socket.on("connect", () => {
  console.error("Connected to Dockge");
  socket.emit("login", { username: DOCKGE_USER, password: DOCKGE_PASS, token: "" }, (r) => {
    if (!r || !r.ok) {
      console.error("Login failed:", r?.msg || "no response from server");
      process.exit(1);
    }
    console.error("Logged in.");

    if (specificStacks.length > 0) {
      updateStacks(specificStacks);
    } else {
      socket.emit("stackList");
    }
  });
});

socket.on("connect_error", (err) => {
  console.error("Connection failed:", err.message);
  process.exit(1);
});

socket.on("agent", (eventType, data) => {
  if (eventType === "stackList") {
    if (!data || !data.ok) {
      console.error("Error: stackList failed:", data?.msg || "unknown error");
      process.exit(1);
    }
    const running = Object.entries(data.stackList)
      .filter(([name, v]) => v.status === 3 && !name.startsWith("ix-"))
      .map(([k]) => k)
      .sort();

    console.error(`Found ${running.length} running stacks`);
    updateStacks(running);
  }
});

setTimeout(() => {
  console.error("Timeout: No response after 120s");
  socket.disconnect();
  process.exit(1);
}, 120000);
```

### scripts/truenas-ws.mjs

```
#!/usr/bin/env node
/**
 * TrueNAS WebSocket API Client
 * Usage: node truenas-ws.mjs <method> [params_json]
 * Example: node truenas-ws.mjs system.info
 *          node truenas-ws.mjs app.query '[]'
 *          node truenas-ws.mjs pool.dataset.create '{"name":"apps/config/test"}'
 */

import WebSocket from 'ws';

const TRUENAS_URL = process.env.TRUENAS_URL;
const TRUENAS_API_KEY = process.env.TRUENAS_API_KEY;

if (!TRUENAS_URL) {
  console.error('Error: TRUENAS_URL env var required (e.g., https://10.0.0.5:444)');
  process.exit(1);
}

if (!TRUENAS_API_KEY) {
  console.error('Error: TRUENAS_API_KEY env var required');
  process.exit(1);
}

if (TRUENAS_URL.startsWith('http://')) {
  console.error('Warning: TrueNAS revokes API keys used over HTTP. Use HTTPS.');
}

const method = process.argv[2];

if (!method) {
  console.error('Usage: truenas-ws.mjs <method> [params_json]');
  console.error('Example: truenas-ws.mjs system.info');
  process.exit(1);
}

let params;
try {
  params = process.argv[3] ? JSON.parse(process.argv[3]) : [];
} catch (e) {
  console.error(`Error: Invalid JSON parameter: ${e.message}`);
  console.error(`Received: ${process.argv[3]}`);
  process.exit(1);
}

const wsUrl = TRUENAS_URL.replace('https://', 'wss://').replace('http://', 'ws://') + '/websocket';
const rejectUnauthorized = process.env.TRUENAS_VERIFY_TLS === '1';
const ws = new WebSocket(wsUrl, { rejectUnauthorized });

let msgId = 1;

ws.on('open', () => {
  console.error('Connected to TrueNAS WebSocket');
  ws.send(JSON.stringify({ msg: 'connect', version: '1', support: ['1'] }));
});

ws.on('message', (data) => {
  let msg;
  try {
    msg = JSON.parse(data.toString());
  } catch (e) {
    console.error('Error: Failed to parse server response:', e.message);
    ws.close();
    process.exit(1);
  }

  if (msg.msg === 'connected') {
    console.error('Authenticating...');
    ws.send(JSON.stringify({
      id: String(msgId++),
      msg: 'method',
      method: 'auth.login_with_api_key',
      params: [TRUENAS_API_KEY]
    }));
    return;
  }

  if (msg.id === '1') {
    if (msg.result === true) {
      console.error('Authenticated. Calling', method);
      ws.send(JSON.stringify({
        id: String(msgId++),
        msg: 'method',
        method: method,
        params: Array.isArray(params) ? params : [params]
      }));
    } else {
      console.error('Authentication failed:', msg.error?.reason || msg.result);
      ws.close();
      process.exit(1);
    }
    return;
  }

  if (msg.id === '2') {
    if (msg.error) {
      console.error('Error:', msg.error.reason);
      process.exit(1);
    }
    console.log(JSON.stringify(msg.result, null, 2));
    ws.close();
    process.exit(0);
  }
});

ws.on('close', (code) => {
  if (code !== 1000) {
    console.error('WebSocket closed unexpectedly (code:', code + ')');
    process.exit(1);
  }
});

ws.on('error', (err) => {
  console.error('WebSocket error:', err.message);
  process.exit(1);
});

setTimeout(() => {
  console.error('Timeout: No response after 30s');
  ws.close();
  process.exit(1);
}, 30000);
```

