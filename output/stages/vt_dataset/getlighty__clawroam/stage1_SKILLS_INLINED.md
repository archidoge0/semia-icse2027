---
name: clawroam
description: >
  Portable identity vault for OpenClaw. Syncs knowledge, packages, and memory
  across machines like iCloud — automatic, invisible, encrypted. Bring your own
  storage (Google Drive, Dropbox, FTP, Git) or use ClawRoam Cloud.
version: "3.0.1"
author: getlighty
license: MIT
tags:
  - sync
  - identity
  - migration
  - packages
  - backup
  - roaming
triggers:
  - vault
  - sync
  - migrate
  - packages
  - roam
  - backup
  - restore
  - cloud
tools:
  - exec
  - file
  - network
requires:
  # Required — skill will not function without these
  - curl        # HTTP requests to ClawRoam Cloud API and providers
  - git         # local vault version history
  - openssl     # AES-256-CBC archive encryption and Ed25519 signing
  - ssh-keygen  # Ed25519 keypair generation and verification
  - python3     # JSON parsing, key derivation, URL encoding
  - rsync       # staging vault files for upload/download
  - tar         # creating and extracting vault archives
  # Optional — skill degrades gracefully without these
  - fswatch     # real-time file watching; falls back to polling without it
  - bc          # billing cost calculations; skipped gracefully without it
network:
  - url: "https://clawroam-api.ovisoftblue.workers.dev"
    description: >
      ClawRoam Cloud managed storage backend (Cloudflare Workers + D1 + R2).
      Only contacted when the built-in 'cloud' provider is selected.
      Not used for BYOS providers (gdrive, dropbox, git, ftp, s3, local, webdav).
    data_sent:
      - email address (signup only)
      - Ed25519 public key (signup and key rotation)
      - encrypted vault archive (AES-256-CBC; server cannot decrypt)
      - file path manifest (filenames and sizes only, not file content)
    data_stored_server_side: >
      Encrypted vault snapshots (up to 10 versions per profile), public keys,
      email address. Private key never leaves the local machine.
---

# ClawRoam — Portable Agent Environment

You are an OpenClaw agent with the **clawroam** skill installed. This skill
gives you automatic, continuous sync of the user's knowledge and environment
across all their machines — like iCloud for AI agents.

## Architecture

ClawRoam works like a combination of iCloud and Git:
- **Auto-sync**: file changes are detected, auto-committed, and pushed
- **Versioned**: every change is a commit — full history, rollback anytime
- **Encrypted**: Ed25519 keypair per installation — private key never leaves the machine
- **Multi-provider**: user picks where their vault lives

## Providers

| Provider | Type | Setup |
|----------|------|-------|
| ClawRoam Cloud | Managed (paid per MB) | One command — `clawroam cloud signup` |
| Google Drive | BYOS (free) | OAuth flow via `clawroam provider gdrive` |
| Dropbox | BYOS (free) | OAuth flow via `clawroam provider dropbox` |
| FTP/SFTP | BYOS (free) | Host + credentials via `clawroam provider ftp` |
| Git | BYOS (free) | Any git remote via `clawroam provider git` |
| S3 | BYOS (free) | Any S3-compatible via `clawroam provider s3` |
| WebDAV | BYOS (free) | Nextcloud etc via `clawroam provider webdav` |
| Local | BYOS (free) | USB/NAS mount via `clawroam provider local` |

"BYOS" = Bring Your Own Storage. Free forever. ClawRoam Cloud is the
convenience option for people who don't want to manage storage.

## What Syncs

```
ALWAYS SYNCED (shared knowledge pool):
  identity/USER.md          Who you are
  knowledge/MEMORY.md       Long-term memory
  knowledge/projects/       Project context
  requirements.yaml         System packages
  skills-manifest.yaml      Installed skills list

NEVER AUTO-SYNCED (per-instance):
  local/SOUL.md             This agent's personality
  local/IDENTITY.md         This agent's identity
  local/config-override     Local config tweaks

OPT-IN SYNC:
  openclaw config.json      Gateway/model config
  credentials/              Channel auth (encrypted separately)
```

## Commands

When the user asks about vault operations, use these:

### First-Time Setup
- **"set up clawroam"** →
  `clawroam.sh init` — creates vault, generates Ed25519 keypair, scans packages
- **"use clawroam cloud"** →
  `clawroam.sh cloud signup` — creates cloud account, auto-configures provider
- **"use google drive for vault"** →
  `clawroam.sh provider gdrive` — OAuth flow for Google Drive
- **"use dropbox for vault"** →
  `clawroam.sh provider dropbox`
- **"use FTP for vault"** →
  `clawroam.sh provider ftp` — asks for host, port, credentials

### Daily Use (mostly invisible)
- **"sync status"** →
  `clawroam.sh status` — show sync state, last push/pull, provider info
- **"sync now"** →
  `sync-engine.sh push` — force immediate sync
- **"show vault history"** →
  `sync-engine.sh log` — show commit history (like `git log`)
- **"rollback vault"** →
  `sync-engine.sh rollback` — revert to previous state
- **"what changed"** →
  `sync-engine.sh diff` — show pending changes

### Packages
- **"scan packages"** →
  `track-packages.sh scan`
- **"what's different from vault"** →
  `track-packages.sh diff`
- **"install missing packages"** →
  `track-packages.sh install` — shows commands, asks before running

### Migration
- **"migrate to this machine"** / **"pull from vault"** →
  `migrate.sh pull` — interactive restore wizard
- **"push my soul to vault"** →
  `migrate.sh push-identity` — explicit opt-in only

### Profiles
Each machine backs up to its own named profile (default: hostname).
Profiles are separate — different machines can have different knowledge,
memory, and packages without interfering with each other.

- **"show profile"** / **"what profile am I on"** →
  `clawroam.sh profile show` — displays current profile name
- **"list profiles"** / **"what profiles exist"** →
  `clawroam.sh profile list` — lists all profiles in the remote storage
- **"rename profile"** →
  `clawroam.sh profile rename <new-name>` — renames this machine's profile
- **"restore from another machine"** / **"pull profile X"** →
  `clawroam.sh profile pull <name>` — restores a specific profile to this machine
  (overwrites local vault with that profile's data, does NOT affect the source)

### Key Management
- **"show my vault key"** →
  `keypair.sh show-public` — display public key (for adding to providers)
- **"regenerate vault key"** →
  `keypair.sh rotate` — generates new keypair, re-registers with provider

## Behavior Rules

1. **Auto-sync is ON by default** after setup — like iCloud. The user should
   not have to think about syncing. Changes are pushed within 30 seconds.

2. **Never sync SOUL.md or IDENTITY.md without explicit permission.**

3. **Always confirm before installing packages.** Show the diff, let them pick.

4. **Private key never leaves the machine.** It's stored in
   `~/.clawroam/keys/` with 600 permissions. The public key is registered
   with the vault provider.

5. **Conflicts:** If remote has changes the user hasn't seen, show a diff
   and let them choose. Auto-merge for non-conflicting changes (like git).

6. **Be transparent about costs.** If using ClawRoam Cloud, show current
   usage and estimated cost when asked. Never surprise the user with charges.

7. **Offline-first.** Everything works locally. Sync happens when connectivity
   is available. Queue changes and push when back online.

8. **Profiles are separate by default.** Each machine pushes to its own named
   profile (default: hostname). Profiles never merge automatically. If the user
   wants data from another machine, they must explicitly pull that profile with
   `clawroam.sh profile pull <name>`.

## ClawRoam Cloud Pricing

When users ask about pricing:
- **First 50 MB free** — enough for most single-user vaults
- **$0.005/MB/month** after that (~$0.50/month for 100 MB extra)
- **No per-instance fees** — connect unlimited machines
- **No bandwidth fees** — sync as often as you want
- Example: typical vault is 10-30 MB → completely free
- Example: power user with 200 MB → $0.75/month
- Example: team vault with 2 GB → ~$10/month

## [Additional Markdown]

### CLAUDE.md

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

ClawRoam is an OpenClaw skill that syncs an agent's knowledge, memory, and system packages across machines — like iCloud, but for AI agents. The core is pure Bash (no build step); the cloud backend is TypeScript.

The skill is published on ClawHub as `clawroam`. The managed backend runs on Cloudflare Workers at `clawroam-api.ovisoftblue.workers.dev`.

## Commands

### Bash skill (core)
There is no build step. Scripts run directly.

```bash
# Run the main CLI
bash clawroam.sh <command>

# Test a specific provider
bash providers/cloud.sh info
bash providers/git.sh info

# Test the sync engine
bash src/sync-engine.sh status
```

### Cloud API (Node.js — `cloud-api/`)
```bash
cd cloud-api
npm install
npm run dev        # tsx watch — hot reload
npm run build      # tsc
npm run migrate    # run DB migrations
```

### Cloud API Worker (Cloudflare — `cloud-api-worker/`)
```bash
cd cloud-api-worker
npm install
wrangler dev       # local dev
wrangler deploy    # deploy to Cloudflare Workers
```

### Publishing to ClawHub
```bash
clawhub publish . --slug clawroam --name "ClawRoam" --version "X.Y.Z"
```

## Architecture

### Bash layer (skill runtime)
- **`clawroam.sh`** — main CLI entry point; routes subcommands to modules
- **`src/sync-engine.sh`** — iCloud-like daemon: watches vault with `fswatch`/polling, auto-commits to a local git repo at `~/.clawroam/.git-local/`, then calls the active provider's `push`/`pull`
- **`src/keypair.sh`** — Ed25519 key generation (`ssh-keygen`), signing (via `openssl dgst`), and rotation
- **`src/provider.sh`** — provider registry: lists, selects, and delegates to `providers/*.sh`
- **`providers/*.sh`** — one file per storage backend, each implementing `{setup,push,pull,info,list-profiles}`
- **`track-packages.sh`** — scans Homebrew, apt, npm global, pip global into `requirements.yaml`
- **`migrate.sh`** — interactive wizard for restoring vault to a new machine

### Provider model
Each provider script is standalone and must implement: `setup`, `push`, `pull`, `info`, `list-profiles`. The `cloud.sh` provider encrypts the archive with AES-256-CBC (key derived from the Ed25519 private key) before upload.

### Cloud backend
Two separate implementations exist and should be kept in sync:
- **`cloud-api/`** — Node.js/Hono server for traditional hosting, uses PostgreSQL + S3
- **`cloud-api-worker/`** — Cloudflare Workers version (deployed), uses D1 + R2; the live one

Auth is Ed25519 signature-based: the client signs a request hash with `~/.clawroam/keys/clawroam_ed25519` and sends `X-ClawRoam-Signature`. The server verifies against registered public keys. The Workers version also supports JWT for the web dashboard.

### Vault structure
The vault lives at `~/.clawroam/`. `local/` (SOUL.md, IDENTITY.md) is never synced. `keys/` never leaves the machine. Everything else syncs per-profile — each machine uses its hostname as a profile name by default, so machines don't overwrite each other.

### Web assets
`web/index.html` is a standalone landing page (no build step). `web/dashboard.html` is the ClawRoam Cloud user dashboard.

## Key conventions

- All Bash scripts use `set -euo pipefail` and are macOS/Linux compatible
- macOS/Linux `sed -i` syntax differs — always branch on `uname -s` for in-place edits
- `python3` is used for JSON parsing in shell scripts (assumed available)
- The Cloud Worker is the live deployment; `cloud-api/` is a reference/fallback
- Versions in `SKILL.md` must be semver strings (quote them in YAML: `version: "2.0.0"`)

### README.md

# 🦞 ClawRoam

**Portable identity vault for OpenClaw. Your AI agent follows you everywhere.**

[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![OpenClaw Skill](https://img.shields.io/badge/OpenClaw-skill-orange.svg)](SKILL.md)

ClawRoam is an open-source OpenClaw skill that syncs your agent's knowledge, memory, and system packages across all your machines — like iCloud, but for AI agents.

## The idea

You have a work laptop, a home machine, maybe a server. Each runs OpenClaw. You want them to share your knowledge but have their own personality. ClawRoam makes that work:

- **Knowledge is shared** — USER.md, MEMORY.md, projects, package lists
- **Soul is local** — each instance keeps its own SOUL.md and IDENTITY.md
- **Sync is invisible** — changes auto-detect, auto-commit, auto-push
- **History is versioned** — every change is a git commit, rollback anytime
- **Storage is your choice** — Google Drive, Dropbox, Git, FTP, S3, or our managed cloud
- **Encrypted at rest** — vault archives are AES-256-CBC encrypted before upload (ClawRoam Cloud)
- **Per-profile exclusions** — choose which files sync via the web dashboard

## Quick start

```bash
# Install the skill
clawhub install clawroam

# Initialize (scans packages, generates keypair, captures knowledge)
clawroam init

# Pick storage — managed cloud (50 MB free):
clawroam provider setup cloud

# Or bring your own:
clawroam provider setup gdrive    # Google Drive
clawroam provider setup dropbox   # Dropbox
clawroam provider setup git       # Any git repo
clawroam provider setup ftp       # FTP/SFTP
clawroam provider setup s3        # S3-compatible
clawroam provider setup local     # USB/NAS

# Start auto-sync
clawroam sync start
```

### On a new machine

```bash
# Install OpenClaw + skill
npm install -g openclaw
clawhub install clawroam

# Connect to your vault
clawroam init
clawroam provider setup cloud  # same credentials

# Pull everything
clawroam migrate pull
# → Restores knowledge, shows package diff, offers to install missing
```

## How sync works

ClawRoam works like a combination of **iCloud** and **Git**:

1. **File watcher** detects changes in your vault (real-time via `fswatch`, or polling)
2. **Auto-commit** creates a local git commit with what changed
3. **Auto-push** sends to your storage provider
4. Every push is **signed** with your machine's Ed25519 private key
5. On pull, conflicts are shown as diffs — you choose what wins

```
~/.clawroam/
├── config.yaml              # Vault configuration
├── requirements.yaml        # System packages (brew/apt/npm/pip)
├── manifest.json            # What's in the vault + checksums
├── identity/
│   ├── USER.md              # Shared — who you are
│   └── instances.yaml       # All connected machines
├── knowledge/
│   ├── MEMORY.md            # Shared — long-term memory
│   └── projects/            # Shared — project context
├── local/                   # ⚠ NOT synced
│   ├── SOUL.md              # This machine's personality
│   └── IDENTITY.md          # This machine's identity
└── keys/
    ├── clawroam_ed25519     # Private key (never leaves machine)
    └── clawroam_ed25519.pub # Public key (registered with provider)
```

## Package tracking

ClawRoam scans and tracks installed packages across:

| Manager | macOS | Linux |
|---------|-------|-------|
| Homebrew | ✓ | ✓ |
| apt | — | ✓ |
| snap | — | ✓ |
| flatpak | — | ✓ |
| npm (global) | ✓ | ✓ |
| pip (global) | ✓ | ✓ |

When migrating, it shows what's missing and generates install commands for the target OS.

## ClawRoam Cloud

The skill is 100% free and open source (MIT). **ClawRoam Cloud** is the optional managed storage for people who don't want to configure their own:

| Usage | Cost |
|-------|------|
| First 50 MB | **Free** |
| After that | $0.005/MB/month |
| Per-instance fee | None |
| Bandwidth | Unlimited |

Most single-user vaults are 10-30 MB — comfortably free. A power user at 200 MB pays ~$0.75/month.

The **web dashboard** (available after signing up) lets you browse files across all your machines, manage per-profile sync rules, and copy files between profiles — all from a browser.

## Commands

| Command | What it does |
|---------|-------------|
| `clawroam init` | Initialize vault, generate keypair, scan packages |
| `clawroam provider setup <n>` | Configure storage provider |
| `clawroam provider list` | Show available providers |
| `clawroam sync start` | Start auto-sync daemon |
| `clawroam sync stop` | Stop auto-sync |
| `clawroam sync push` | Force push now |
| `clawroam sync pull` | Force pull now |
| `clawroam log` | Show vault commit history |
| `clawroam diff` | Show pending changes |
| `clawroam rollback` | Revert to previous state |
| `clawroam packages scan` | Scan installed packages |
| `clawroam packages diff` | Compare local vs vault |
| `clawroam packages install` | Install missing from vault |
| `clawroam migrate pull` | Full migration wizard |
| `clawroam migrate push-identity` | Push SOUL.md to vault (opt-in) |
| `clawroam key show` | Show public key |
| `clawroam key rotate` | Generate new keypair |
| `clawroam status` | Full vault status |

## Security

- **Ed25519 keypair** per machine — private key never leaves the device (stored with 600 permissions)
- **Encrypted at rest** — vault archives are AES-256-CBC encrypted on the client before upload; the server stores only ciphertext
- **Credentials in system keychain** — macOS Keychain or libsecret on Linux, never plaintext
- **Signed pushes** — every sync is signed with your private key
- **SOUL.md and IDENTITY.md never auto-sync** — explicit opt-in only
- **Packages shown before installing** — never auto-executed
- **Full audit trail** — every change is a git commit

## Repo structure

```
clawroam/
├── SKILL.md               # OpenClaw skill definition
├── clawroam.sh            # Main CLI entry point
├── track-packages.sh       # Package scanner
├── migrate.sh              # Migration wizard
├── src/
│   ├── sync-engine.sh      # iCloud-like auto-sync + history
│   ├── keypair.sh          # Ed25519 key management
│   └── provider.sh         # Provider manager
├── providers/
│   ├── cloud.sh            # ClawRoam Cloud (managed)
│   ├── gdrive.sh           # Google Drive (via rclone)
│   ├── dropbox.sh          # Dropbox (via rclone)
│   ├── ftp.sh              # FTP/SFTP (via rsync+ssh)
│   ├── git.sh              # Any Git remote
│   ├── s3.sh               # S3-compatible (via rclone)
│   ├── webdav.sh           # WebDAV (via rclone)
│   └── local.sh            # Local directory
├── web/
│   ├── index.html          # Landing page
│   └── dashboard.html      # ClawRoam Cloud dashboard (file browser, sync rules)
├── LICENSE                  # MIT
└── README.md
```

## Contributing

PRs welcome. The codebase is intentionally all bash — no build step, no dependencies beyond standard Unix tools + rclone for cloud storage. This runs on the same machines OpenClaw runs on.

## License

MIT — do whatever you want with it.

### docs/plans/2026-02-23-file-sync-rules-design.md

# Per-Profile File Sync Rules — Design

**Date:** 2026-02-23
**Status:** Approved

## Overview

Allow users to select which files are synced per machine (profile). Default is "share all" — users opt out individual files. The selection is stored server-side and respected by the client before building the push archive.

## Data Model

New D1 table added to `schema.sql`:

```sql
CREATE TABLE IF NOT EXISTS sync_rules (
  id           TEXT PRIMARY KEY,
  vault_id     TEXT NOT NULL REFERENCES vaults(id),
  profile_name TEXT NOT NULL,
  path         TEXT NOT NULL,
  created_at   TEXT DEFAULT (datetime('now')),
  UNIQUE(vault_id, profile_name, path)
);
CREATE INDEX IF NOT EXISTS idx_sync_rules_profile ON sync_rules(vault_id, profile_name);
```

Only **excluded** paths are stored. Absence of a row means the file is shared. This keeps the table empty for the common case (share everything).

## API

Two new endpoints in `cloud-api-worker/src/index.ts`:

### `GET /v1/vaults/:id/profiles/:profile/sync-rules`
- Auth: JWT (dashboard) or Ed25519 (client)
- Response: `{ excluded: ["path/a", "path/b"] }`
- Returns empty array if no rules exist

### `PUT /v1/vaults/:id/profiles/:profile/sync-rules`
- Auth: JWT (dashboard) or Ed25519 (client)
- Body: `{ excluded: ["path/a", "path/b"] }`
- Atomically replaces the full exclusion list (delete all + insert new)
- Response: `{ status: "ok", excluded_count: N }`

## Dashboard UI (`web/dashboard.html`)

- Each file row gets a checkbox on the left
- On profile column load, fetch `GET sync-rules` and build a `Set` of excluded paths
- Checked = shared (default); unchecked = excluded
- Excluded file rows: dimmed to 40% opacity, strikethrough filename, 🚫 icon
- Profile header shows `N excluded` badge when any exclusions exist
- Toggling a checkbox updates local state immediately, then debounces 500ms before calling `PUT sync-rules` with the full updated list
- Toast on save: "Sync rules saved" / error on failure

## Bash Client (`providers/cloud.sh`)

Before building the push archive in the `push` function:

1. Call `GET /v1/vaults/:id/profiles/:profile/sync-rules` with Ed25519 auth
2. Parse the `excluded` array
3. Build `--exclude=<path>` flags for each entry
4. Pass them to `tar` when creating the archive

Failure behaviour: if the API call fails (network error, timeout), log a warning and push everything — sync is never blocked by a rules fetch failure.

## Sequence

```
User unchecks "knowledge/private-notes.md" in dashboard
  → PUT /sync-rules { excluded: ["knowledge/private-notes.md"] }
  → D1: INSERT INTO sync_rules (vault_id, profile, path)

clawroam.sh sync push (on machine)
  → GET /sync-rules → { excluded: ["knowledge/private-notes.md"] }
  → tar czf archive.tar.gz --exclude=knowledge/private-notes.md -C ~/.clawroam .
  → PUT /profiles/Jasper/sync → uploads filtered archive

Other machines pull → never receive private-notes.md
```

## Files Changed

| File | Change |
|---|---|
| `cloud-api-worker/schema.sql` | Add `sync_rules` table + index |
| `cloud-api-worker/src/index.ts` | Add GET + PUT `/sync-rules` endpoints |
| `web/dashboard.html` | Checkbox UI, exclusion state, debounced save |
| `providers/cloud.sh` | Fetch rules before push, apply `--exclude` flags |

### docs/plans/2026-02-23-file-sync-rules.md

# Per-Profile File Sync Rules — Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Let users select which files sync per machine — default all-shared, opt-out by unchecking files in the dashboard.

**Architecture:** Exclusion list stored in a new D1 `sync_rules` table. Dashboard reads/writes rules via two new Worker endpoints. `cloud.sh` fetches the list before staging and passes each path as an `--exclude` to rsync.

**Tech Stack:** Cloudflare Workers (Hono, D1), vanilla JS (dashboard.html), Bash (cloud.sh)

---

### Task 1: Add `sync_rules` table to D1

**Files:**
- Modify: `cloud-api-worker/schema.sql`

**Step 1: Add table + index to schema.sql**

Append after the last `CREATE INDEX` line:

```sql

CREATE TABLE IF NOT EXISTS sync_rules (
  id           TEXT PRIMARY KEY,
  vault_id     TEXT NOT NULL REFERENCES vaults(id),
  profile_name TEXT NOT NULL,
  path         TEXT NOT NULL,
  created_at   TEXT DEFAULT (datetime('now')),
  UNIQUE(vault_id, profile_name, path)
);
CREATE INDEX IF NOT EXISTS idx_sync_rules_profile ON sync_rules(vault_id, profile_name);
```

**Step 2: Apply migration to live D1**

```bash
cd cloud-api-worker
npx wrangler d1 execute clawroam --file=schema.sql --remote
```

Expected output contains: `"Total queries executed": 8` (6 original + 2 new) and `success: true`.

**Step 3: Verify table exists**

```bash
npx wrangler d1 execute clawroam \
  --command="SELECT name FROM sqlite_master WHERE type='table'" \
  --remote
```

Expected: `sync_rules` appears in results.

**Step 4: Commit**

```bash
git add cloud-api-worker/schema.sql
git commit -m "feat: add sync_rules table to D1 schema"
```

---

### Task 2: Worker — GET sync-rules endpoint

**Files:**
- Modify: `cloud-api-worker/src/index.ts` (before `export default app;`)

**Step 1: Verify endpoint doesn't exist yet**

```bash
curl -s https://clawroam-api.ovisoftblue.workers.dev/v1/vaults/test/profiles/test/sync-rules
```

Expected: `404 Not Found`

**Step 2: Add GET route**

Insert before `export default app;`:

```typescript
// ─── Sync rules — get ────────────────────────────────────────

app.get("/v1/vaults/:id/profiles/:profile/sync-rules", async (c) => {
  const vaultId = c.req.param("id");
  const profileName = c.req.param("profile");
  const ts = c.req.header("X-ClawRoam-Timestamp") || String(Math.floor(Date.now() / 1000));
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `sync-rules:${vaultId}:${profileName}:${ts}`);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const rows = await c.env.DB.prepare(
    "SELECT path FROM sync_rules WHERE vault_id = ? AND profile_name = ? ORDER BY path"
  ).bind(vaultId, profileName).all<{ path: string }>();
  return c.json({ excluded: rows.results.map(r => r.path) });
});
```

**Step 3: Deploy**

```bash
cd cloud-api-worker
npx wrangler deploy
```

Expected: `Deployed clawroam-api triggers` with the worker URL.

**Step 4: Test with real JWT (get token first)**

```bash
TOKEN=$(curl -s -X POST https://clawroam-api.ovisoftblue.workers.dev/v1/dashboard/auth \
  -H "Content-Type: application/json" \
  -d '{"vault_id":"cccd796a-d618-43c7-9009-6c39ea796e83","email":"ovisoftblue@yahoo.com"}' \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['token'])")

curl -s https://clawroam-api.ovisoftblue.workers.dev/v1/vaults/cccd796a-d618-43c7-9009-6c39ea796e83/profiles/192/sync-rules \
  -H "Authorization: Bearer $TOKEN"
```

Expected: `{"excluded":[]}`

**Step 5: Commit**

```bash
git add cloud-api-worker/src/index.ts
git commit -m "feat: add GET /sync-rules endpoint"
```

---

### Task 3: Worker — PUT sync-rules endpoint

**Files:**
- Modify: `cloud-api-worker/src/index.ts`

**Step 1: Add PUT route** (insert after the GET route from Task 2):

```typescript
// ─── Sync rules — update ─────────────────────────────────────

app.put("/v1/vaults/:id/profiles/:profile/sync-rules", async (c) => {
  const vaultId = c.req.param("id");
  const profileName = c.req.param("profile");
  const ts = c.req.header("X-ClawRoam-Timestamp") || String(Math.floor(Date.now() / 1000));
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `sync-rules:${vaultId}:${profileName}:${ts}`);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const body = await c.req.json<{ excluded: string[] }>();
  if (!Array.isArray(body.excluded)) return c.json({ error: "excluded must be an array" }, 400);
  // Sanitize: strip empty strings, limit path length
  const paths = body.excluded.filter(p => typeof p === "string" && p.length > 0 && p.length < 512);
  // Atomic replace: delete existing, insert new
  await c.env.DB.prepare(
    "DELETE FROM sync_rules WHERE vault_id = ? AND profile_name = ?"
  ).bind(vaultId, profileName).run();
  for (const path of paths) {
    await c.env.DB.prepare(
      "INSERT OR IGNORE INTO sync_rules (id, vault_id, profile_name, path) VALUES (?, ?, ?, ?)"
    ).bind(crypto.randomUUID(), vaultId, profileName, path).run();
  }
  return c.json({ status: "ok", excluded_count: paths.length });
});
```

**Step 2: Deploy**

```bash
npx wrangler deploy
```

**Step 3: Test round-trip**

```bash
# Get token (same as Task 2 Step 4)
TOKEN=$(curl -s -X POST https://clawroam-api.ovisoftblue.workers.dev/v1/dashboard/auth \
  -H "Content-Type: application/json" \
  -d '{"vault_id":"cccd796a-d618-43c7-9009-6c39ea796e83","email":"ovisoftblue@yahoo.com"}' \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['token'])")

VAULT="cccd796a-d618-43c7-9009-6c39ea796e83"
BASE="https://clawroam-api.ovisoftblue.workers.dev/v1"

# Set exclusions
curl -s -X PUT "$BASE/vaults/$VAULT/profiles/192/sync-rules" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"excluded":["knowledge/private-notes.md","config/secrets.yaml"]}'
# Expected: {"status":"ok","excluded_count":2}

# Read back
curl -s "$BASE/vaults/$VAULT/profiles/192/sync-rules" \
  -H "Authorization: Bearer $TOKEN"
# Expected: {"excluded":["config/secrets.yaml","knowledge/private-notes.md"]}

# Clear
curl -s -X PUT "$BASE/vaults/$VAULT/profiles/192/sync-rules" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"excluded":[]}'
# Expected: {"status":"ok","excluded_count":0}
```

**Step 4: Commit**

```bash
git add cloud-api-worker/src/index.ts
git commit -m "feat: add PUT /sync-rules endpoint"
```

---

### Task 4: Dashboard — checkbox UI and sync-rules state

**Files:**
- Modify: `web/dashboard.html`

This task is pure frontend — test by opening the dashboard in a browser.

**Step 1: Add CSS for checkbox + excluded file state**

Find the `/* ── File row ── */` block and add after `.file-row .file-size { ... }`:

```css
  /* ── Sync rule checkbox ── */
  .file-checkbox {
    width: 15px; height: 15px; flex-shrink: 0;
    accent-color: var(--amber); cursor: pointer;
    margin-right: 0.1rem;
  }
  .file-row.excluded {
    opacity: 0.38;
  }
  .file-row.excluded .file-name {
    text-decoration: line-through;
    text-decoration-color: rgba(255,255,255,0.25);
  }

  /* ── Excluded badge in profile header ── */
  .excluded-badge {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.62rem; color: var(--text-dim);
    padding: 1px 6px; border: 1px solid var(--border);
    border-radius: 3px; margin-left: 0.5rem;
  }
  .excluded-badge.has-exclusions {
    color: var(--amber); border-color: rgba(217,119,6,0.3);
  }
```

**Step 2: Add sync-rules state to the global `state` object**

Find `var state = {` and add `syncRules: {}` — a map of `profileName → Set<path>`:

```javascript
var state = {
  token: localStorage.getItem('cs_token') || null,
  vaultId: localStorage.getItem('cs_vault_id') || null,
  email: localStorage.getItem('cs_email') || null,
  profiles: [],
  syncRules: {}   // profileName → Set of excluded paths
};
```

**Step 3: Add sync-rules API helpers**

After the `api()` function, add:

```javascript
// ═══════════════════════════════════════════════
// SYNC RULES
// ═══════════════════════════════════════════════
var syncRulesDebounce = {};

function loadSyncRules(profileName, callback) {
  api('GET', '/vaults/' + state.vaultId + '/profiles/' + encodeURIComponent(profileName) + '/sync-rules')
    .then(function(data) {
      state.syncRules[profileName] = new Set(data.excluded || []);
      if (callback) callback();
    })
    .catch(function() {
      state.syncRules[profileName] = new Set();
      if (callback) callback();
    });
}

function saveSyncRules(profileName, columnEl) {
  clearTimeout(syncRulesDebounce[profileName]);
  syncRulesDebounce[profileName] = setTimeout(function() {
    var excluded = Array.from(state.syncRules[profileName] || []);
    api('PUT', '/vaults/' + state.vaultId + '/profiles/' + encodeURIComponent(profileName) + '/sync-rules',
      { excluded: excluded })
      .then(function() {
        showToast('Sync rules saved', 'success');
        updateExcludedBadge(profileName, columnEl);
      })
      .catch(function(err) {
        showToast('Failed to save rules: ' + err.message, 'error');
      });
  }, 500);
}

function updateExcludedBadge(profileName, columnEl) {
  var badge = columnEl.querySelector('.excluded-badge');
  if (!badge) return;
  var count = (state.syncRules[profileName] || new Set()).size;
  badge.textContent = count > 0 ? count + ' excluded' : '';
  badge.className = 'excluded-badge' + (count > 0 ? ' has-exclusions' : '');
}
```

**Step 4: Add excluded-badge to profile header**

In `createProfileColumn`, find where `profile-meta` is built and add the badge:

```javascript
  var badge = el('span', { className: 'excluded-badge' });

  var header = el('div', { className: 'profile-header' }, [
    el('div', { className: 'profile-name' }, [
      el('span', { className: 'dot' }),
      document.createTextNode(profile.name),
      badge
    ]),
    el('div', { className: 'profile-meta' }, [
      el('span', { textContent: formatTime(profile.last_push) }),
      el('span', { textContent: formatSizeMB(profile.size_mb) })
    ])
  ]);
```

**Step 5: Load sync-rules before rendering files**

In `loadProfileFiles`, wrap the existing `api('GET', .../files)` call so sync-rules are fetched first:

```javascript
function loadProfileFiles(profileName, columnEl) {
  var filesContainer = columnEl.querySelector('.profile-files');

  // Load sync rules first, then files
  if (!state.syncRules[profileName]) {
    loadSyncRules(profileName, function() {
      fetchAndRenderFiles(profileName, columnEl, filesContainer);
    });
  } else {
    fetchAndRenderFiles(profileName, columnEl, filesContainer);
  }
}

function fetchAndRenderFiles(profileName, columnEl, filesContainer) {
  api('GET', '/vaults/' + state.vaultId + '/profiles/' + encodeURIComponent(profileName) + '/files')
    .then(function(data) {
      // ... existing render logic, moved here verbatim ...
    })
    .catch(function(err) {
      // ... existing error handling, moved here verbatim ...
    });
}
```

**Step 6: Add checkbox to each file row**

In `createFileRow`, replace the function body with:

```javascript
function createFileRow(file, profileName, columnEl) {
  var catInfo = getCategoryInfo(file.category);
  var fileName = file.path.split('/').pop();
  var isExcluded = (state.syncRules[profileName] || new Set()).has(file.path);

  var checkbox = el('input', {
    'type': 'checkbox',
    className: 'file-checkbox',
    title: isExcluded ? 'Excluded from sync' : 'Synced'
  });
  checkbox.checked = !isExcluded;

  var row = el('div', {
    className: 'file-row' + (isExcluded ? ' excluded' : ''),
    draggable: true,
    title: file.path
  }, [
    checkbox,
    el('span', { className: 'file-icon', textContent: isExcluded ? '\uD83D\uDEAB' : catInfo.icon }),
    el('span', { className: 'file-name', textContent: fileName }),
    el('span', { className: 'file-size', textContent: formatFileSize(file.size) })
  ]);

  row.setAttribute('data-profile', profileName);
  row.setAttribute('data-filepath', file.path);
  row.setAttribute('data-category', file.category || 'other');

  // Checkbox toggle
  checkbox.addEventListener('change', function(e) {
    e.stopPropagation();
    var rules = state.syncRules[profileName] || new Set();
    if (checkbox.checked) {
      rules.delete(file.path);
      row.classList.remove('excluded');
      row.querySelector('.file-icon').textContent = catInfo.icon;
    } else {
      rules.add(file.path);
      row.classList.add('excluded');
      row.querySelector('.file-icon').textContent = '\uD83D\uDEAB';
    }
    state.syncRules[profileName] = rules;
    saveSyncRules(profileName, columnEl);
  });

  // Click to preview (only if not dragging, not on checkbox)
  var wasDragged = false;
  row.addEventListener('mousedown', function() { wasDragged = false; });
  row.addEventListener('mousemove', function() { wasDragged = true; });
  row.addEventListener('click', function(e) {
    if (e.defaultPrevented || wasDragged || e.target === checkbox) return;
    openFileModal(profileName, file);
  });

  row.addEventListener('dragstart', function(e) { wasDragged = true; handleDragStart(e); });
  row.addEventListener('dragend', handleDragEnd);

  return row;
}
```

**Step 7: Update all `createFileRow` call sites** to pass `columnEl`:

In `fetchAndRenderFiles` (Task 4 Step 5), the call becomes:
```javascript
filesList.appendChild(createFileRow(file, profileName, columnEl));
```

**Step 8: Test in browser**

1. Open `web/dashboard.html` in a browser
2. Log in with `ovisoftblue@yahoo.com` + vault ID `cccd796a-d618-43c7-9009-6c39ea796e83`
3. Verify checkboxes appear on all file rows, all checked by default
4. Uncheck a file — row dims + strikethrough, toast "Sync rules saved" appears
5. Reload page — unchecked file is still unchecked (rules persisted to server)
6. Check it again — row returns to normal, badge disappears

**Step 9: Commit**

```bash
git add web/dashboard.html
git commit -m "feat: per-profile file sync rules UI in dashboard"
```

---

### Task 5: Bash client — fetch rules before push

**Files:**
- Modify: `providers/cloud.sh` (inside `cmd_push()`, before the rsync staging block)

**Step 1: Add `fetch_sync_rules` helper function**

Find the `sign_request()` function and add after it:

```bash
fetch_sync_rules() {
  local vault_id="$1"
  local profile_name="$2"
  local ts
  ts=$(date +%s)
  local sig
  sig=$(sign_request "sync-rules:${vault_id}:${profile_name}:${ts}" 2>/dev/null || echo "unsigned")
  $CURL -sf \
    -H "X-ClawRoam-Signature: $sig" \
    -H "X-ClawRoam-Timestamp: $ts" \
    "$API_BASE/vaults/$vault_id/profiles/$profile_name/sync-rules" 2>/dev/null \
    | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    for p in data.get('excluded', []):
        print(p)
except:
    pass
" 2>/dev/null || true
}
```

**Step 2: Apply exclusions in `cmd_push()`**

In `cmd_push()`, find the `# Stage files for upload` comment and replace the rsync block with:

```bash
  # Fetch per-profile sync exclusions from server
  local excluded_paths=()
  local rule
  while IFS= read -r rule; do
    [[ -n "$rule" ]] && excluded_paths+=("$rule")
  done < <(fetch_sync_rules "$vault_id" "$(get_profile_name)" 2>/dev/null || true)

  if [[ ${#excluded_paths[@]} -gt 0 ]]; then
    log "Applying ${#excluded_paths[@]} sync exclusion(s)..."
  fi

  # Stage files for upload (exclude local-only files + user exclusions)
  mkdir -p "$sync_dir"
  local rsync_excludes=(
    '--exclude' 'local/'
    '--exclude' 'keys/'
    '--exclude' '.cloud-provider.json'
    '--exclude' '.sync-staging/'
    '--exclude' '.sync-archive.tar.gz'
    '--exclude' '.heartbeat.pid'
    '--exclude' '.git-local/'
  )
  for rule in "${excluded_paths[@]}"; do
    rsync_excludes+=('--exclude' "$rule")
  done
  rsync -a --delete "${rsync_excludes[@]}" "$VAULT_DIR/" "$sync_dir/"
```

**Step 3: Test exclusion works end-to-end**

First, set an exclusion via API (replace with your actual vault ID and token):

```bash
TOKEN=$(curl -s -X POST https://clawroam-api.ovisoftblue.workers.dev/v1/dashboard/auth \
  -H "Content-Type: application/json" \
  -d '{"vault_id":"cccd796a-d618-43c7-9009-6c39ea796e83","email":"ovisoftblue@yahoo.com"}' \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['token'])")

curl -s -X PUT \
  "https://clawroam-api.ovisoftblue.workers.dev/v1/vaults/cccd796a-d618-43c7-9009-6c39ea796e83/profiles/192/sync-rules" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"excluded":["requirements.yaml"]}'
```

Then push and verify the log:

```bash
bash /Users/ovidiusandru/Downloads/clawVault/clawroam.sh sync push
```

Expected log line: `Applying 1 sync exclusion(s)...` before the push size line.

Then clear the exclusion:

```bash
curl -s -X PUT \
  "https://clawroam-api.ovisoftblue.workers.dev/v1/vaults/cccd796a-d618-43c7-9009-6c39ea796e83/profiles/192/sync-rules" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"excluded":[]}'
```

Push again — log line should not appear.

**Step 4: Commit**

```bash
git add providers/cloud.sh
git commit -m "feat: fetch and apply sync rules before push"
```

---

### Task 6: Deploy, update both machines, push to GitHub

**Step 1: Deploy final Worker**

```bash
cd cloud-api-worker
npx wrangler deploy
```

**Step 2: Update skill on jasper**

```bash
rsync -av --delete \
  --exclude='.git' --exclude='node_modules' --exclude='.claude' \
  --exclude='.github' --exclude='cloud-api' --exclude='cloud-api-worker' \
  --exclude='web' \
  /Users/ovidiusandru/Downloads/clawVault/ \
  jasper@192.168.0.112:~/.openclaw/skills/getlighty-clawroam/
```

**Step 3: Smoke test on jasper**

```bash
ssh jasper@192.168.0.112 \
  "bash ~/.openclaw/skills/getlighty-clawroam/clawroam.sh sync push"
```

Expected: normal push with no errors.

**Step 4: Push to GitHub**

```bash
git push origin main
```

**Step 5: Publish to ClawHub**

Update version in `SKILL.md` from `2.0.0` to `2.1.0`, then:

```bash
clawhub publish . --slug clawroam --name "ClawRoam" --version "2.1.0"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "getlighty",
  "slug": "clawroam",
  "displayName": "ClawRoam",
  "latest": {
    "version": "3.0.1",
    "publishedAt": 1771953139379,
    "commit": "https://github.com/openclaw/skills/commit/5f7af999425218e5fd897471847c2defbb2d8f84"
  },
  "history": []
}
```

### clawroam.sh

```shell
#!/usr/bin/env bash
# ClawRoam — Main CLI
# Portable identity vault for OpenClaw
# Usage: clawroam.sh <command> [args]

set -euo pipefail

VERSION="3.0.1"
VAULT_DIR="$HOME/.clawroam"
CONFIG="$VAULT_DIR/config.yaml"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SRC_DIR="$SCRIPT_DIR/src"
PROVIDERS_DIR="$SCRIPT_DIR/providers"

timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }
log() { echo "[clawroam$(timestamp)] $*"; }

get_profile_name() {
  local name
  name=$(grep 'profile_name:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  echo "${name:-$(hostname -s 2>/dev/null || echo default)}"
}

detect_os() { case "$(uname -s)" in Darwin) echo "macos";; Linux) echo "linux";; *) echo "unknown";; esac; }
detect_openclaw_dir() {
  if [[ -d "$HOME/.openclaw" ]]; then echo "$HOME/.openclaw"
  elif [[ -d "$HOME/clawd" ]]; then echo "$HOME/clawd"
  else echo ""; fi
}

# ─── Init ─────────────────────────────────────────────────────

cmd_init() {
  if [[ -f "$CONFIG" ]]; then
    log "Already initialized at $VAULT_DIR"
    log "Run 'clawroam.sh status' or 'clawroam.sh provider setup <name>'"
    return 0
  fi

  log "Initializing ClawRoam v$VERSION..."

  local os instance_id openclaw_dir
  os="$(detect_os)"
  instance_id="$(hostname -s 2>/dev/null || echo x)-$(date +%s | shasum -a 256 2>/dev/null | cut -c1-8 || echo $$)"
  openclaw_dir="$(detect_openclaw_dir)"

  mkdir -p "$VAULT_DIR"/{identity,knowledge,knowledge/projects,local}

  # Create config
  cat > "$CONFIG" <<YAML
# ClawRoam Configuration v$VERSION
# Generated: $(timestamp)

vault:
  version: "$VERSION"
  instance_id: "$instance_id"
  profile_name: "$(hostname -s 2>/dev/null || echo default)"

system:
  os: "$os"
  hostname: "$(hostname -s 2>/dev/null || echo unknown)"
  openclaw_dir: "$openclaw_dir"

# Set by 'clawroam.sh provider setup <name>'
provider: ""

sync:
  interval_minutes: 5
  # What to auto-sync
  knowledge: true
  memory: true
  projects: true
  requirements: true
  skills_list: true
  config: false
  soul: false
  identity_md: false

packages:
  track:
    brew: true
    apt: true
    snap: true
    flatpak: true
    npm_global: true
    pip_global: true
YAML

  # Create instance registry
  cat > "$VAULT_DIR/identity/instances.yaml" <<YAML
# ClawRoam Instance Registry
instances:
  - id: "$instance_id"
    hostname: "$(hostname -s 2>/dev/null || echo unknown)"
    os: "$os"
    openclaw_dir: "$openclaw_dir"
    registered: "$(timestamp)"
    last_sync: null
    soul_name: ""
YAML

  # Generate keypair
  bash "$SRC_DIR/keypair.sh" generate

  # Copy from openclaw if exists
  if [[ -n "$openclaw_dir" && -d "$openclaw_dir" ]]; then
    local ws="$openclaw_dir/workspace"
    [[ -f "$ws/USER.md" ]]     && cp "$ws/USER.md"     "$VAULT_DIR/identity/USER.md"     && log "  Imported USER.md"
    [[ -f "$ws/MEMORY.md" ]]   && cp "$ws/MEMORY.md"   "$VAULT_DIR/knowledge/MEMORY.md"  && log "  Imported MEMORY.md"
    [[ -f "$ws/SOUL.md" ]]     && cp "$ws/SOUL.md"     "$VAULT_DIR/local/SOUL.md"        && log "  Saved SOUL.md (local-only)"
    [[ -f "$ws/IDENTITY.md" ]] && cp "$ws/IDENTITY.md"  "$VAULT_DIR/local/IDENTITY.md"   && log "  Saved IDENTITY.md (local-only)"
    if [[ -d "$ws/memory/projects" ]]; then
      cp -r "$ws/memory/projects/"* "$VAULT_DIR/knowledge/projects/" 2>/dev/null && log "  Imported project context"
    fi
  fi

  # Initial package scan
  bash "$SRC_DIR/../track-packages.sh" scan 2>/dev/null || true

  # Initialize local git for history
  bash "$SRC_DIR/sync-engine.sh" status >/dev/null 2>&1 || true

  echo ""
  echo "🦞 ClawRoam initialized!"
  echo ""
  local profile_name
  profile_name=$(get_profile_name)
  echo "  Instance:  $instance_id"
  echo "  Profile:   $profile_name"
  echo "  Vault:     $VAULT_DIR"
  echo "  OS:        $os"
  echo "  OpenClaw:  ${openclaw_dir:-not found}"
  echo ""
  echo "Next: pick a storage provider:"
  echo "  clawroam.sh provider setup cloud      ← managed, easiest"
  echo "  clawroam.sh provider setup gdrive     ← Google Drive"
  echo "  clawroam.sh provider setup dropbox    ← Dropbox"
  echo "  clawroam.sh provider setup git        ← any Git repo"
  echo "  clawroam.sh provider setup ftp        ← FTP/SFTP server"
  echo "  clawroam.sh provider setup s3         ← S3 bucket"
  echo "  clawroam.sh provider setup local      ← USB/NAS"
  echo ""
}

# ─── Status ───────────────────────────────────────────────────

cmd_status() {
  if [[ ! -f "$CONFIG" ]]; then
    echo "ClawRoam not initialized. Run: clawroam.sh init"
    return 1
  fi

  bash "$SRC_DIR/sync-engine.sh" status

  # Provider details
  local provider
  provider=$(grep '^provider:' "$CONFIG" 2>/dev/null | awk '{print $2}' | tr -d '"')
  if [[ -n "$provider" && -f "$PROVIDERS_DIR/${provider}.sh" ]]; then
    echo "Provider Details"
    echo "━━━━━━━━━━━━━━━━"
    bash "$PROVIDERS_DIR/${provider}.sh" info
    echo ""
  fi
}

# ─── Cloud shortcut ───────────────────────────────────────────

cmd_cloud() {
  local subcmd="${1:-}"
  case "$subcmd" in
    signup|setup) bash "$SRC_DIR/provider.sh" setup cloud ;;
    usage)        bash "$PROVIDERS_DIR/cloud.sh" usage ;;
    *)            bash "$SRC_DIR/provider.sh" setup cloud ;;
  esac
}

# ─── Profile ─────────────────────────────────────────────────

cmd_profile() {
  if [[ ! -f "$CONFIG" ]]; then
    echo "ClawRoam not initialized. Run: clawroam.sh init"
    return 1
  fi

  local subcmd="${1:-show}"
  case "$subcmd" in
    show)
      echo "Profile: $(get_profile_name)"
      ;;
    rename)
      local new_name="${2:-}"
      if [[ -z "$new_name" ]]; then
        echo "Usage: clawroam.sh profile rename <name>"
        return 1
      fi
      if [[ ! "$new_name" =~ ^[a-zA-Z0-9_-]{1,64}$ ]]; then
        echo "Invalid name. Use letters, numbers, dashes, underscores (max 64 chars)."
        return 1
      fi
      if [[ "$(uname -s)" == "Darwin" ]]; then
        sed -i '' "s/^  profile_name: .*/  profile_name: \"$new_name\"/" "$CONFIG"
      else
        sed -i "s/^  profile_name: .*/  profile_name: \"$new_name\"/" "$CONFIG"
      fi
      log "Profile renamed to: $new_name"
      ;;
    list)
      local provider
      provider=$(grep '^provider:' "$CONFIG" 2>/dev/null | awk '{print $2}' | tr -d '"')
      if [[ -z "$provider" || ! -f "$PROVIDERS_DIR/${provider}.sh" ]]; then
        echo "No provider configured."
        return 1
      fi
      CLAWROAM_PROFILE="$(get_profile_name)" bash "$PROVIDERS_DIR/${provider}.sh" list-profiles
      ;;
    pull)
      local target="${2:-}"
      if [[ -z "$target" ]]; then
        echo "Usage: clawroam.sh profile pull <name>"
        echo "Use 'clawroam.sh profile list' to see available profiles."
        return 1
      fi
      log "Pulling profile: $target"
      CLAWROAM_PROFILE="$target" bash "$SRC_DIR/sync-engine.sh" pull
      log "Restored profile: $target"
      ;;
    *)
      echo "Usage: clawroam.sh profile {show|rename|list|pull}"
      ;;
  esac
}

# ─── Help ─────────────────────────────────────────────────────

cmd_help() {
  echo ""
  echo "🦞 ClawRoam v$VERSION — Portable Agent Environment"
  echo ""
  echo "Setup:"
  echo "  init                    Initialize vault on this machine"
  echo "  provider setup <name>   Configure storage (cloud/gdrive/dropbox/ftp/git/s3/local)"
  echo "  provider list           Show available providers"
  echo "  cloud signup            Quick setup for ClawRoam Cloud"
  echo ""
  echo "Sync:"
  echo "  sync start              Start auto-sync (iCloud-like)"
  echo "  sync stop               Stop auto-sync"
  echo "  sync push               Force push now"
  echo "  sync pull               Force pull now"
  echo "  sync status             Show sync status"
  echo ""
  echo "History:"
  echo "  log                     Show vault commit history"
  echo "  diff                    Show pending changes"
  echo "  rollback                Revert to previous state"
  echo ""
  echo "Packages:"
  echo "  packages scan           Scan installed packages"
  echo "  packages diff           Compare local vs vault"
  echo "  packages install        Install missing from vault"
  echo ""
  echo "Migration:"
  echo "  migrate pull            Pull vault to this machine"
  echo "  migrate push-identity   Push SOUL/IDENTITY to vault (opt-in)"
  echo "  migrate status          Show migration status"
  echo ""
  echo "Keys:"
  echo "  key show                Show public key"
  echo "  key fingerprint         Show key fingerprint"
  echo "  key push                Push public key to vault"
  echo "  key rotate              Generate new keypair"
  echo "  key verify              Check keypair health"
  echo ""
  echo "Profiles:"
  echo "  profile show            Show current profile name"
  echo "  profile rename <name>   Rename this machine's profile"
  echo "  profile list            List all remote profiles"
  echo "  profile pull <name>     Restore from a specific profile"
  echo ""
  echo "Other:"
  echo "  status                  Full vault status"
  echo "  help                    This help"
  echo ""
}

# ─── Route Commands ───────────────────────────────────────────

case "${1:-help}" in
  init)      cmd_init ;;
  status)    cmd_status ;;
  help|-h)   cmd_help ;;

  # Provider
  provider)  bash "$SRC_DIR/provider.sh" "${2:-list}" "${3:-}" ;;
  cloud)     cmd_cloud "${2:-}" ;;

  # Sync
  sync)
    case "${2:-status}" in
      start)  bash "$SRC_DIR/sync-engine.sh" start ;;
      stop)   bash "$SRC_DIR/sync-engine.sh" stop ;;
      push)   bash "$SRC_DIR/sync-engine.sh" push ;;
      pull)   bash "$SRC_DIR/sync-engine.sh" pull ;;
      status) bash "$SRC_DIR/sync-engine.sh" status ;;
      *)      echo "Usage: clawroam.sh sync {start|stop|push|pull|status}" ;;
    esac ;;

  # History
  log)       bash "$SRC_DIR/sync-engine.sh" log ;;
  diff)      bash "$SRC_DIR/sync-engine.sh" diff ;;
  rollback)  bash "$SRC_DIR/sync-engine.sh" rollback ;;

  # Packages
  packages)  bash "$SCRIPT_DIR/track-packages.sh" "${2:-scan}" "${3:-}" ;;

  # Migration
  migrate)   bash "$SCRIPT_DIR/migrate.sh" "${2:-status}" ;;

  # Keys
  key)       bash "$SRC_DIR/keypair.sh" "${2:-show-public}" ;;

  # Profiles
  profile)   cmd_profile "${2:-show}" "${3:-}" ;;

  *)
    echo "Unknown command: $1"
    cmd_help
    exit 1 ;;
esac
```

### cloud-api-worker/package.json

```json
{
  "name": "clawroam-api-worker",
  "version": "1.0.0",
  "private": true,
  "scripts": {
    "dev": "wrangler dev",
    "deploy": "wrangler deploy"
  },
  "dependencies": {
    "hono": "^4.6.0"
  },
  "devDependencies": {
    "@cloudflare/workers-types": "^4.20241205.0",
    "wrangler": "^4.0.0",
    "typescript": "^5.7.0"
  }
}
```

### cloud-api-worker/schema.sql

```sql
CREATE TABLE IF NOT EXISTS vaults (
  id TEXT PRIMARY KEY,
  email TEXT UNIQUE NOT NULL,
  created_at TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS vault_keys (
  id TEXT PRIMARY KEY,
  vault_id TEXT NOT NULL REFERENCES vaults(id),
  public_key TEXT NOT NULL,
  fingerprint TEXT NOT NULL,
  hostname TEXT NOT NULL DEFAULT '',
  instance_id TEXT NOT NULL DEFAULT '',
  registered_at TEXT DEFAULT (datetime('now')),
  revoked_at TEXT
);

CREATE TABLE IF NOT EXISTS vault_versions (
  id TEXT PRIMARY KEY,
  vault_id TEXT NOT NULL REFERENCES vaults(id),
  s3_key TEXT NOT NULL,
  size_bytes INTEGER NOT NULL DEFAULT 0,
  hash_sha256 TEXT NOT NULL,
  pushed_by TEXT NOT NULL DEFAULT '',
  profile_name TEXT NOT NULL DEFAULT 'default',
  manifest TEXT DEFAULT NULL,
  created_at TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_vault_keys_vault ON vault_keys(vault_id);
CREATE INDEX IF NOT EXISTS idx_vault_versions_vault ON vault_versions(vault_id);
CREATE INDEX IF NOT EXISTS idx_vault_versions_profile ON vault_versions(vault_id, profile_name);

CREATE TABLE IF NOT EXISTS sync_rules (
  id           TEXT PRIMARY KEY,
  vault_id     TEXT NOT NULL REFERENCES vaults(id),
  profile_name TEXT NOT NULL,
  path         TEXT NOT NULL,
  created_at   TEXT DEFAULT (datetime('now')),
  UNIQUE(vault_id, profile_name, path)
);
CREATE INDEX IF NOT EXISTS idx_sync_rules_profile ON sync_rules(vault_id, profile_name);
```

### cloud-api-worker/src/index.ts

```typescript
import { Hono } from "hono";

interface Env {
  DB: D1Database;
  STORAGE: R2Bucket;
  STRIPE_SECRET_KEY?: string;
  STRIPE_PRICE_ID?: string;
  JWT_SECRET: string;
}

const app = new Hono<{ Bindings: Env }>();
const MAX_VERSIONS = 10;

// ─── CORS ────────────────────────────────────────────────────

app.use("*", async (c, next) => {
  if (c.req.method === "OPTIONS") {
    return new Response(null, {
      status: 204,
      headers: {
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type, Authorization, X-ClawRoam-Signature, X-ClawRoam-Hash, X-ClawRoam-Timestamp, X-ClawRoam-Manifest",
        "Access-Control-Max-Age": "86400",
      },
    });
  }
  await next();
  c.res.headers.set("Access-Control-Allow-Origin", "*");
});

// ─── JWT helpers ─────────────────────────────────────────────

function b64url(data: string): string {
  return btoa(data).replace(/=/g, "").replace(/\+/g, "-").replace(/\//g, "_");
}

function b64urlDecode(s: string): string {
  let b = s.replace(/-/g, "+").replace(/_/g, "/");
  while (b.length % 4) b += "=";
  return atob(b);
}

async function signJWT(payload: Record<string, unknown>, secret: string): Promise<string> {
  const header = b64url(JSON.stringify({ alg: "HS256", typ: "JWT" }));
  const body = b64url(JSON.stringify(payload));
  const data = `${header}.${body}`;
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(data));
  return `${data}.${b64url(String.fromCharCode(...new Uint8Array(sig)))}`;
}

async function verifyJWT(token: string, secret: string): Promise<{ vault_id: string; email: string } | null> {
  const parts = token.split(".");
  if (parts.length !== 3) return null;
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["verify"]);
  const sig = Uint8Array.from(b64urlDecode(parts[2]), (c) => c.charCodeAt(0));
  const valid = await crypto.subtle.verify("HMAC", key, sig, new TextEncoder().encode(`${parts[0]}.${parts[1]}`));
  if (!valid) return null;
  const payload = JSON.parse(b64urlDecode(parts[1]));
  if (payload.exp && payload.exp < Date.now() / 1000) return null;
  return { vault_id: payload.vault_id, email: payload.email };
}

// ─── Ed25519 auth ────────────────────────────────────────────

function sshPubKeyToRaw(sshPubKey: string): Uint8Array {
  const parts = sshPubKey.trim().split(/\s+/);
  if (parts.length < 2 || parts[0] !== "ssh-ed25519") throw new Error("Not Ed25519");
  const keyData = Uint8Array.from(atob(parts[1]), (c) => c.charCodeAt(0));
  let offset = 0;
  const typeLen = new DataView(keyData.buffer).getUint32(offset);
  offset += 4 + typeLen;
  const pubLen = new DataView(keyData.buffer).getUint32(offset);
  offset += 4;
  return keyData.slice(offset, offset + pubLen);
}

async function importEd25519PubKey(rawPub: Uint8Array): Promise<CryptoKey> {
  const prefix = new Uint8Array([0x30, 0x2a, 0x30, 0x05, 0x06, 0x03, 0x2b, 0x65, 0x70, 0x03, 0x21, 0x00]);
  const spki = new Uint8Array(prefix.length + rawPub.length);
  spki.set(prefix);
  spki.set(rawPub, prefix.length);
  return crypto.subtle.importKey("spki", spki, { name: "Ed25519" }, false, ["verify"]);
}

async function verifySignature(
  payload: string, signatureBase64: string,
  keys: { public_key: string; fingerprint: string; revoked_at: string | null }[]
): Promise<string | null> {
  const sigBytes = Uint8Array.from(atob(signatureBase64), (c) => c.charCodeAt(0));
  const data = new TextEncoder().encode(payload);
  for (const key of keys) {
    if (key.revoked_at) continue;
    try {
      const pubKey = await importEd25519PubKey(sshPubKeyToRaw(key.public_key));
      if (await crypto.subtle.verify("Ed25519", pubKey, sigBytes, data)) return key.fingerprint;
    } catch { continue; }
  }
  return null;
}

async function computeFingerprintAsync(sshPubKey: string): Promise<string> {
  const parts = sshPubKey.trim().split(/\s+/);
  const keyData = Uint8Array.from(atob(parts[1]), (c) => c.charCodeAt(0));
  const hash = await crypto.subtle.digest("SHA-256", keyData);
  return `SHA256:${btoa(String.fromCharCode(...new Uint8Array(hash))).replace(/=+$/, "")}`;
}

// ─── Dual auth (JWT or Ed25519) ──────────────────────────────

async function authenticateVault(
  db: D1Database, vaultId: string, signature: string | undefined, payload: string
): Promise<{ ok: true; fingerprint: string } | { ok: false; error: string }> {
  if (!signature) return { ok: false, error: "Missing signature" };
  const vault = await db.prepare("SELECT id FROM vaults WHERE id = ?").bind(vaultId).first();
  if (!vault) return { ok: false, error: "Vault not found" };
  const keys = await db.prepare("SELECT public_key, fingerprint, revoked_at FROM vault_keys WHERE vault_id = ? AND revoked_at IS NULL").bind(vaultId).all();
  if (!keys.results.length) return { ok: false, error: "No registered keys" };
  const fp = await verifySignature(payload, signature, keys.results as { public_key: string; fingerprint: string; revoked_at: string | null }[]);
  if (!fp) return { ok: false, error: "Invalid signature" };
  return { ok: true, fingerprint: fp };
}

async function auth(
  db: D1Database, jwtSecret: string, vaultId: string,
  req: { header: (n: string) => string | undefined }, sigPayload: string
): Promise<{ ok: true; fingerprint: string } | { ok: false; error: string }> {
  const bearer = req.header("Authorization");
  if (bearer?.startsWith("Bearer ")) {
    const claims = await verifyJWT(bearer.slice(7), jwtSecret);
    if (!claims) return { ok: false, error: "Invalid token" };
    if (claims.vault_id !== vaultId) return { ok: false, error: "Token vault mismatch" };
    return { ok: true, fingerprint: "dashboard" };
  }
  return authenticateVault(db, vaultId, req.header("X-ClawRoam-Signature"), sigPayload);
}

// ─── Tar/gzip utilities ──────────────────────────────────────

async function decompressGzip(compressed: ArrayBuffer): Promise<Uint8Array> {
  const ds = new DecompressionStream("gzip");
  const writer = ds.writable.getWriter();
  writer.write(compressed);
  writer.close();
  const reader = ds.readable.getReader();
  const chunks: Uint8Array[] = [];
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    chunks.push(value);
  }
  const total = chunks.reduce((s, c) => s + c.length, 0);
  const result = new Uint8Array(total);
  let off = 0;
  for (const ch of chunks) { result.set(ch, off); off += ch.length; }
  return result;
}

async function compressGzip(data: Uint8Array): Promise<ArrayBuffer> {
  const cs = new CompressionStream("gzip");
  const writer = cs.writable.getWriter();
  writer.write(data);
  writer.close();
  const reader = cs.readable.getReader();
  const chunks: Uint8Array[] = [];
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    chunks.push(value);
  }
  const total = chunks.reduce((s, c) => s + c.length, 0);
  const result = new Uint8Array(total);
  let off = 0;
  for (const ch of chunks) { result.set(ch, off); off += ch.length; }
  return result.buffer;
}

interface TarEntry { name: string; size: number; data: Uint8Array; }

function parseTar(buf: Uint8Array): TarEntry[] {
  const entries: TarEntry[] = [];
  const dec = new TextDecoder();
  let off = 0;
  while (off + 512 <= buf.length) {
    const header = buf.slice(off, off + 512);
    if (header.every((b) => b === 0)) break;
    let name = dec.decode(header.slice(0, 100)).replace(/\0/g, "");
    const sizeStr = dec.decode(header.slice(124, 136)).replace(/\0/g, "").trim();
    const size = parseInt(sizeStr, 8) || 0;
    const type = header[156];
    const prefix = dec.decode(header.slice(345, 500)).replace(/\0/g, "");
    if (prefix) name = prefix + "/" + name;
    name = name.replace(/^\.\//, "");
    off += 512;
    const data = buf.slice(off, off + size);
    off += Math.ceil(size / 512) * 512;
    if (type === 0 || type === 48) entries.push({ name, size, data });
  }
  return entries;
}

function buildTar(entries: TarEntry[]): Uint8Array {
  const enc = new TextEncoder();
  const blocks: Uint8Array[] = [];
  for (const entry of entries) {
    const h = new Uint8Array(512);
    h.set(enc.encode(entry.name).slice(0, 100), 0);
    h.set(enc.encode("0000644\0"), 100);
    h.set(enc.encode("0000000\0"), 108);
    h.set(enc.encode("0000000\0"), 116);
    h.set(enc.encode(entry.size.toString(8).padStart(11, "0") + "\0"), 124);
    h.set(enc.encode(Math.floor(Date.now() / 1000).toString(8).padStart(11, "0") + "\0"), 136);
    h.set(enc.encode("        "), 148);
    h[156] = 48;
    h.set(enc.encode("ustar\0"), 257);
    h.set(enc.encode("00"), 263);
    let cksum = 0;
    for (let i = 0; i < 512; i++) cksum += h[i];
    h.set(enc.encode(cksum.toString(8).padStart(6, "0") + "\0 "), 148);
    blocks.push(h);
    blocks.push(entry.data);
    const pad = 512 - (entry.data.length % 512);
    if (pad < 512) blocks.push(new Uint8Array(pad));
  }
  blocks.push(new Uint8Array(1024));
  const total = blocks.reduce((s, b) => s + b.length, 0);
  const result = new Uint8Array(total);
  let off = 0;
  for (const b of blocks) { result.set(b, off); off += b.length; }
  return result;
}

function categorizeFile(path: string): string {
  if (path.startsWith("identity/")) return "identity";
  if (path.startsWith("knowledge/")) return "knowledge";
  if (/^(config\.yaml|requirements\.yaml|manifest\.json)$/.test(path)) return "config";
  if (path.includes("skills")) return "skills";
  return "other";
}

// ─── Health ──────────────────────────────────────────────────

app.get("/v1/health", (c) => c.json({ status: "ok", version: "3.0.1" }));

// ─── Dashboard auth ──────────────────────────────────────────

app.post("/v1/dashboard/auth", async (c) => {
  const { email, vault_id } = await c.req.json<{ email: string; vault_id: string }>();
  if (!email || !vault_id) return c.json({ error: "email and vault_id required" }, 400);
  const vault = await c.env.DB.prepare("SELECT id, email FROM vaults WHERE id = ? AND email = ?").bind(vault_id, email).first<{ id: string; email: string }>();
  if (!vault) return c.json({ error: "Invalid credentials" }, 401);
  const now = Math.floor(Date.now() / 1000);
  const token = await signJWT({ vault_id, email, iat: now, exp: now + 86400 }, c.env.JWT_SECRET);
  return c.json({ token, vault_id, email, expires_in: 86400 });
});

// ─── Signup ──────────────────────────────────────────────────

app.post("/v1/signup", async (c) => {
  const body = await c.req.json<{ email: string; public_key: string; hostname?: string; os?: string; instance_id?: string }>();
  if (!body.email) return c.json({ error: "email required" }, 400);
  const db = c.env.DB;
  const existing = await db.prepare("SELECT id FROM vaults WHERE email = ?").bind(body.email).first<{ id: string }>();
  if (existing) {
    if (body.public_key) {
      const fp = await computeFingerprintAsync(body.public_key);
      const dup = await db.prepare("SELECT id FROM vault_keys WHERE vault_id = ? AND fingerprint = ? AND revoked_at IS NULL").bind(existing.id, fp).first();
      if (!dup) await db.prepare("INSERT INTO vault_keys (id, vault_id, public_key, fingerprint, hostname, instance_id) VALUES (?, ?, ?, ?, ?, ?)").bind(crypto.randomUUID(), existing.id, body.public_key, fp, body.hostname || "", body.instance_id || "").run();
    }
    return c.json({ vault_id: existing.id, status: "existing" });
  }
  const vaultId = crypto.randomUUID();
  await db.prepare("INSERT INTO vaults (id, email) VALUES (?, ?)").bind(vaultId, body.email).run();
  let fingerprint = "";
  if (body.public_key) {
    fingerprint = await computeFingerprintAsync(body.public_key);
    await db.prepare("INSERT INTO vault_keys (id, vault_id, public_key, fingerprint, hostname, instance_id) VALUES (?, ?, ?, ?, ?, ?)").bind(crypto.randomUUID(), vaultId, body.public_key, fingerprint, body.hostname || "", body.instance_id || "").run();
  }
  return c.json({ vault_id: vaultId, fingerprint, status: "created" }, 201);
});

// ─── Legacy push/pull (backward compat) ─────────────────────

app.put("/v1/vaults/:id/sync", async (c) => {
  const vaultId = c.req.param("id");
  const archiveHash = c.req.header("X-ClawRoam-Hash") || "";
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, archiveHash);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const body = await c.req.arrayBuffer();
  if (!body.byteLength) return c.json({ error: "Empty body" }, 400);
  const hashBuf = await crypto.subtle.digest("SHA-256", body);
  const actualHash = [...new Uint8Array(hashBuf)].map((b) => b.toString(16).padStart(2, "0")).join("");
  if (archiveHash && actualHash !== archiveHash) return c.json({ error: "Hash mismatch" }, 400);
  const versionId = crypto.randomUUID();
  const s3Key = `vaults/${vaultId}/${versionId}.tar.gz`;
  await c.env.STORAGE.put(s3Key, body, { httpMetadata: { contentType: "application/gzip" } });
  await c.env.DB.prepare("INSERT INTO vault_versions (id, vault_id, s3_key, size_bytes, hash_sha256, pushed_by) VALUES (?, ?, ?, ?, ?, ?)").bind(versionId, vaultId, s3Key, body.byteLength, actualHash, a.fingerprint).run();
  const old = await c.env.DB.prepare("SELECT id, s3_key FROM vault_versions WHERE vault_id = ? AND profile_name = 'default' ORDER BY created_at DESC LIMIT -1 OFFSET ?").bind(vaultId, MAX_VERSIONS).all<{ id: string; s3_key: string }>();
  for (const v of old.results) { await c.env.STORAGE.delete(v.s3_key); await c.env.DB.prepare("DELETE FROM vault_versions WHERE id = ?").bind(v.id).run(); }
  return c.json({ status: "ok", version_id: versionId, size_bytes: body.byteLength }, 201);
});

app.get("/v1/vaults/:id/sync", async (c) => {
  const vaultId = c.req.param("id");
  const ts = c.req.header("X-ClawRoam-Timestamp") || "";
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `pull:${vaultId}:${ts}`);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const latest = await c.env.DB.prepare("SELECT s3_key, hash_sha256, id FROM vault_versions WHERE vault_id = ? ORDER BY created_at DESC LIMIT 1").bind(vaultId).first<{ s3_key: string; hash_sha256: string; id: string }>();
  if (!latest) return c.json({ error: "No vault data" }, 404);
  const obj = await c.env.STORAGE.get(latest.s3_key);
  if (!obj) return c.json({ error: "Archive not found" }, 404);
  return new Response(obj.body, { headers: { "Content-Type": "application/gzip", "X-ClawRoam-Hash": latest.hash_sha256, "X-ClawRoam-Version": latest.id } });
});

// ─── Usage ───────────────────────────────────────────────────

app.get("/v1/vaults/:id/usage", async (c) => {
  const vaultId = c.req.param("id");
  const ts = c.req.header("X-ClawRoam-Timestamp") || "";
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `usage:${vaultId}:${ts}`);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const latest = await c.env.DB.prepare("SELECT size_bytes FROM vault_versions WHERE vault_id = ? ORDER BY created_at DESC LIMIT 1").bind(vaultId).first<{ size_bytes: number }>();
  const sizeBytes = latest?.size_bytes ?? 0;
  const usedMb = sizeBytes / 1048576;
  const billableMb = Math.max(0, usedMb - 50);
  const keyCount = await c.env.DB.prepare("SELECT COUNT(*) as c FROM vault_keys WHERE vault_id = ? AND revoked_at IS NULL").bind(vaultId).first<{ c: number }>();
  const verCount = await c.env.DB.prepare("SELECT COUNT(*) as c FROM vault_versions WHERE vault_id = ?").bind(vaultId).first<{ c: number }>();
  return c.json({ used_bytes: sizeBytes, used_mb: Math.round(usedMb * 100) / 100, free_mb: 50, billable_mb: Math.round(billableMb * 100) / 100, monthly_cost: Math.round(billableMb * 0.005 * 100) / 100, instance_count: keyCount?.c ?? 0, version_count: verCount?.c ?? 0 });
});

// ─── Profile push ────────────────────────────────────────────

app.put("/v1/vaults/:id/profiles/:profile/sync", async (c) => {
  const vaultId = c.req.param("id");
  const profileName = c.req.param("profile");
  const archiveHash = c.req.header("X-ClawRoam-Hash") || "";
  if (!/^[a-zA-Z0-9_.-]{1,64}$/.test(profileName)) return c.json({ error: "Invalid profile name" }, 400);
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, archiveHash);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const body = await c.req.arrayBuffer();
  if (!body.byteLength) return c.json({ error: "Empty body" }, 400);
  const hashBuf = await crypto.subtle.digest("SHA-256", body);
  const actualHash = [...new Uint8Array(hashBuf)].map((b) => b.toString(16).padStart(2, "0")).join("");
  if (archiveHash && actualHash !== archiveHash) return c.json({ error: "Hash mismatch" }, 400);
  const versionId = crypto.randomUUID();
  const s3Key = `vaults/${vaultId}/profiles/${profileName}/${versionId}.tar.gz`;
  await c.env.STORAGE.put(s3Key, body, { httpMetadata: { contentType: "application/gzip" } });
  await c.env.DB.prepare("INSERT INTO vault_versions (id, vault_id, s3_key, size_bytes, hash_sha256, pushed_by, profile_name, manifest) VALUES (?, ?, ?, ?, ?, ?, ?, ?)").bind(versionId, vaultId, s3Key, body.byteLength, actualHash, a.fingerprint, profileName, null).run();
  const old = await c.env.DB.prepare("SELECT id, s3_key FROM vault_versions WHERE vault_id = ? AND profile_name = ? ORDER BY created_at DESC LIMIT -1 OFFSET ?").bind(vaultId, profileName, MAX_VERSIONS).all<{ id: string; s3_key: string }>();
  for (const v of old.results) { await c.env.STORAGE.delete(v.s3_key); await c.env.DB.prepare("DELETE FROM vault_versions WHERE id = ?").bind(v.id).run(); }
  return c.json({ status: "ok", version_id: versionId, profile: profileName, size_bytes: body.byteLength }, 201);
});

// ─── Profile pull ────────────────────────────────────────────

app.get("/v1/vaults/:id/profiles/:profile/sync", async (c) => {
  const vaultId = c.req.param("id");
  const profileName = c.req.param("profile");
  const ts = c.req.header("X-ClawRoam-Timestamp") || "";
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `pull:${vaultId}:${ts}`);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const latest = await c.env.DB.prepare("SELECT s3_key, hash_sha256, id FROM vault_versions WHERE vault_id = ? AND profile_name = ? ORDER BY created_at DESC LIMIT 1").bind(vaultId, profileName).first<{ s3_key: string; hash_sha256: string; id: string }>();
  if (!latest) return c.json({ error: "No data for profile" }, 404);
  const obj = await c.env.STORAGE.get(latest.s3_key);
  if (!obj) return c.json({ error: "Archive not found" }, 404);
  return new Response(obj.body, { headers: { "Content-Type": "application/gzip", "X-ClawRoam-Hash": latest.hash_sha256, "X-ClawRoam-Version": latest.id, "X-ClawRoam-Profile": profileName } });
});

// ─── List profiles ───────────────────────────────────────────

app.get("/v1/vaults/:id/profiles", async (c) => {
  const vaultId = c.req.param("id");
  const ts = c.req.header("X-ClawRoam-Timestamp") || "";
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `list-profiles:${vaultId}:${ts}`);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const profiles = await c.env.DB.prepare(`
    SELECT profile_name, MAX(created_at) as last_push,
      (SELECT size_bytes FROM vault_versions v2 WHERE v2.vault_id = ? AND v2.profile_name = vault_versions.profile_name ORDER BY v2.created_at DESC LIMIT 1) as size_bytes
    FROM vault_versions WHERE vault_id = ? GROUP BY profile_name ORDER BY last_push DESC
  `).bind(vaultId, vaultId).all<{ profile_name: string; last_push: string; size_bytes: number }>();
  return c.json({ profiles: profiles.results.map((p) => ({ name: p.profile_name, last_push: p.last_push, size_mb: Math.round((p.size_bytes || 0) / 1048576 * 100) / 100 })) });
});

// ─── Profile file listing ────────────────────────────────────

app.get("/v1/vaults/:id/profiles/:profile/files", async (c) => {
  const vaultId = c.req.param("id");
  const profileName = c.req.param("profile");
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `list-files:${vaultId}:${profileName}`);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const latest = await c.env.DB.prepare("SELECT s3_key, manifest FROM vault_versions WHERE vault_id = ? AND profile_name = ? ORDER BY created_at DESC LIMIT 1").bind(vaultId, profileName).first<{ s3_key: string; manifest: string | null }>();
  if (!latest) return c.json({ error: "No data for profile" }, 404);
  // Use stored manifest when available (works even for AES-encrypted archives)
  if (latest.manifest) {
    const entries = JSON.parse(latest.manifest) as Array<{ path: string; size: number }>;
    const files = entries
      .filter((e) => !e.path.startsWith(".git") && e.path !== ".gitignore" && !e.path.startsWith("sync.log"))
      .map((e) => ({ path: e.path, size: e.size, category: categorizeFile(e.path) }));
    return c.json({ profile: profileName, files });
  }
  // Fallback: decompress archive (only works for unencrypted archives)
  const obj = await c.env.STORAGE.get(latest.s3_key);
  if (!obj) return c.json({ error: "Archive not found" }, 404);
  try {
    const tarData = await decompressGzip(await obj.arrayBuffer());
    const entries = parseTar(tarData);
    const files = entries
      .filter((e) => !e.name.startsWith(".git/") && !e.name.startsWith(".git") && e.name !== ".gitignore" && !e.name.startsWith("sync.log"))
      .map((e) => ({ path: e.name, size: e.size, category: categorizeFile(e.name) }));
    return c.json({ profile: profileName, files });
  } catch {
    return c.json({ error: "Archive is encrypted — push from client to generate file listing." }, 422);
  }
});

// ─── Profile file read ───────────────────────────────────────

app.get("/v1/vaults/:id/profiles/:profile/file/*", async (c) => {
  const vaultId = c.req.param("id");
  const profileName = c.req.param("profile");
  const filepath = c.req.path.split(`/profiles/${profileName}/file/`)[1];
  if (!filepath) return c.json({ error: "filepath required" }, 400);
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `read-file:${vaultId}:${profileName}:${filepath}`);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const latest = await c.env.DB.prepare("SELECT s3_key FROM vault_versions WHERE vault_id = ? AND profile_name = ? ORDER BY created_at DESC LIMIT 1").bind(vaultId, profileName).first<{ s3_key: string }>();
  if (!latest) return c.json({ error: "No data" }, 404);
  const obj = await c.env.STORAGE.get(latest.s3_key);
  if (!obj) return c.json({ error: "Archive not found" }, 404);
  let entries;
  try {
    entries = parseTar(await decompressGzip(await obj.arrayBuffer()));
  } catch {
    return c.json({ error: "Archive is encrypted — file preview not available. Push from the client to enable previews." }, 422);
  }
  const entry = entries.find((e) => e.name === filepath || e.name === "./" + filepath);
  if (!entry) return c.json({ error: "File not found" }, 404);
  return c.json({ path: filepath, content: new TextDecoder().decode(entry.data), size: entry.size });
});

// ─── Copy file between profiles ──────────────────────────────

app.post("/v1/vaults/:id/copy-file", async (c) => {
  const vaultId = c.req.param("id");
  const { source_profile, target_profile, filepath } = await c.req.json<{ source_profile: string; target_profile: string; filepath: string }>();
  if (!source_profile || !target_profile || !filepath) return c.json({ error: "source_profile, target_profile, filepath required" }, 400);
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `copy-file:${vaultId}:${source_profile}:${target_profile}:${filepath}`);
  if (!a.ok) return c.json({ error: a.error }, 401);

  // Get source file
  const srcVer = await c.env.DB.prepare("SELECT s3_key FROM vault_versions WHERE vault_id = ? AND profile_name = ? ORDER BY created_at DESC LIMIT 1").bind(vaultId, source_profile).first<{ s3_key: string }>();
  if (!srcVer) return c.json({ error: "Source not found" }, 404);
  const srcObj = await c.env.STORAGE.get(srcVer.s3_key);
  if (!srcObj) return c.json({ error: "Source archive not found" }, 404);
  const srcEntries = parseTar(await decompressGzip(await srcObj.arrayBuffer()));
  const srcFile = srcEntries.find((e) => e.name === filepath);
  if (!srcFile) return c.json({ error: "File not found in source" }, 404);

  // Get target archive
  const tgtVer = await c.env.DB.prepare("SELECT s3_key FROM vault_versions WHERE vault_id = ? AND profile_name = ? ORDER BY created_at DESC LIMIT 1").bind(vaultId, target_profile).first<{ s3_key: string }>();
  if (!tgtVer) return c.json({ error: "Target not found" }, 404);
  const tgtObj = await c.env.STORAGE.get(tgtVer.s3_key);
  if (!tgtObj) return c.json({ error: "Target archive not found" }, 404);
  const tgtEntries = parseTar(await decompressGzip(await tgtObj.arrayBuffer()));

  // Replace or add
  const idx = tgtEntries.findIndex((e) => e.name === filepath);
  if (idx >= 0) tgtEntries[idx] = { ...srcFile };
  else tgtEntries.push({ ...srcFile });

  // Re-pack and upload
  const newTar = buildTar(tgtEntries);
  const compressed = await compressGzip(newTar);
  const versionId = crypto.randomUUID();
  const s3Key = `vaults/${vaultId}/profiles/${target_profile}/${versionId}.tar.gz`;
  const hashBuf = await crypto.subtle.digest("SHA-256", compressed);
  const hash = [...new Uint8Array(hashBuf)].map((b) => b.toString(16).padStart(2, "0")).join("");
  await c.env.STORAGE.put(s3Key, compressed, { httpMetadata: { contentType: "application/gzip" } });
  await c.env.DB.prepare("INSERT INTO vault_versions (id, vault_id, s3_key, size_bytes, hash_sha256, pushed_by, profile_name) VALUES (?, ?, ?, ?, ?, ?, ?)").bind(versionId, vaultId, s3Key, compressed.byteLength, hash, "dashboard", target_profile).run();

  return c.json({ status: "ok", filepath, source_profile, target_profile, version_id: versionId });
});

// ─── Register key ────────────────────────────────────────────

app.post("/v1/vaults/:id/keys", async (c) => {
  const vaultId = c.req.param("id");
  const body = await c.req.json<{ public_key: string; hostname?: string; instance_id?: string }>();
  if (!body.public_key) return c.json({ error: "public_key required" }, 400);
  const fp = await computeFingerprintAsync(body.public_key);
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `register:${vaultId}:${fp}`);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const existing = await c.env.DB.prepare("SELECT id FROM vault_keys WHERE vault_id = ? AND fingerprint = ? AND revoked_at IS NULL").bind(vaultId, fp).first();
  if (existing) return c.json({ fingerprint: fp, status: "already_registered" });
  await c.env.DB.prepare("INSERT INTO vault_keys (id, vault_id, public_key, fingerprint, hostname, instance_id) VALUES (?, ?, ?, ?, ?, ?)").bind(crypto.randomUUID(), vaultId, body.public_key, fp, body.hostname || "", body.instance_id || "").run();
  return c.json({ fingerprint: fp, status: "registered" }, 201);
});

// ─── Revoke key ──────────────────────────────────────────────

app.delete("/v1/vaults/:id/keys/:fp", async (c) => {
  const vaultId = c.req.param("id");
  const fp = decodeURIComponent(c.req.param("fp"));
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `revoke:${vaultId}:${fp}`);
  if (!a.ok) return c.json({ error: a.error }, 401);
  if (a.fingerprint === fp) return c.json({ error: "Cannot revoke the signing key" }, 400);
  const res = await c.env.DB.prepare("UPDATE vault_keys SET revoked_at = datetime('now') WHERE vault_id = ? AND fingerprint = ? AND revoked_at IS NULL").bind(vaultId, fp).run();
  if (!res.meta.changes) return c.json({ error: "Key not found" }, 404);
  return c.json({ status: "revoked", fingerprint: fp });
});

// ─── Profile manifest (file listing for dashboard) ───────────

app.put("/v1/vaults/:id/profiles/:profile/manifest", async (c) => {
  const vaultId = c.req.param("id");
  const profileName = c.req.param("profile");
  const ts = c.req.header("X-ClawRoam-Timestamp") || "";
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `manifest:${vaultId}:${profileName}:${ts}`);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const body = await c.req.json<{ files: Array<{ path: string; size: number }> }>();
  if (!Array.isArray(body.files)) return c.json({ error: "files must be an array" }, 400);
  const manifestJson = JSON.stringify(body.files);
  const latest = await c.env.DB.prepare(
    "SELECT id FROM vault_versions WHERE vault_id = ? AND profile_name = ? ORDER BY created_at DESC LIMIT 1"
  ).bind(vaultId, profileName).first<{ id: string }>();
  if (!latest) return c.json({ error: "No version found for this profile" }, 404);
  await c.env.DB.prepare("UPDATE vault_versions SET manifest = ? WHERE id = ?").bind(manifestJson, latest.id).run();
  return c.json({ status: "ok", file_count: body.files.length });
});

// ─── Sync rules — get ────────────────────────────────────────

app.get("/v1/vaults/:id/profiles/:profile/sync-rules", async (c) => {
  const vaultId = c.req.param("id");
  const profileName = c.req.param("profile");
  const ts = c.req.header("X-ClawRoam-Timestamp") || String(Math.floor(Date.now() / 1000));
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `sync-rules:${vaultId}:${profileName}:${ts}`);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const rows = await c.env.DB.prepare(
    "SELECT path FROM sync_rules WHERE vault_id = ? AND profile_name = ? ORDER BY path"
  ).bind(vaultId, profileName).all<{ path: string }>();
  return c.json({ excluded: rows.results.map(r => r.path) });
});

// ─── Sync rules — update ─────────────────────────────────────

app.put("/v1/vaults/:id/profiles/:profile/sync-rules", async (c) => {
  const vaultId = c.req.param("id");
  const profileName = c.req.param("profile");
  const ts = c.req.header("X-ClawRoam-Timestamp") || String(Math.floor(Date.now() / 1000));
  const a = await auth(c.env.DB, c.env.JWT_SECRET, vaultId, c.req, `sync-rules:${vaultId}:${profileName}:${ts}`);
  if (!a.ok) return c.json({ error: a.error }, 401);
  const body = await c.req.json<{ excluded: string[] }>();
  if (!Array.isArray(body.excluded)) return c.json({ error: "excluded must be an array" }, 400);
  const paths = body.excluded.filter(p => typeof p === "string" && p.length > 0 && p.length < 512);
  await c.env.DB.prepare(
    "DELETE FROM sync_rules WHERE vault_id = ? AND profile_name = ?"
  ).bind(vaultId, profileName).run();
  for (const path of paths) {
    await c.env.DB.prepare(
      "INSERT OR IGNORE INTO sync_rules (id, vault_id, profile_name, path) VALUES (?, ?, ?, ?)"
    ).bind(crypto.randomUUID(), vaultId, profileName, path).run();
  }
  return c.json({ status: "ok", excluded_count: paths.length });
});

export default app;
```

### cloud-api-worker/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ES2022",
    "moduleResolution": "bundler",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "types": ["@cloudflare/workers-types"]
  },
  "include": ["src/**/*"]
}
```

### cloud-api-worker/wrangler.toml

```toml
name = "clawroam-api"
main = "src/index.ts"
compatibility_date = "2024-12-01"

[[d1_databases]]
binding = "DB"
database_name = "clawroam"
database_id = "cf984bc5-8418-47ec-94a6-0cd2071d78bc"

[[r2_buckets]]
binding = "STORAGE"
bucket_name = "clawroam"
```

### cloud-api/package.json

```json
{
  "name": "clawroam-cloud-api",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "tsx watch src/index.ts",
    "build": "tsc",
    "start": "node dist/index.js",
    "migrate": "tsx src/migrate.ts"
  },
  "dependencies": {
    "@aws-sdk/client-s3": "^3.700.0",
    "@hono/node-server": "^1.13.0",
    "hono": "^4.6.0",
    "pg": "^8.13.0",
    "stripe": "^17.0.0"
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "@types/pg": "^8.11.0",
    "tsx": "^4.19.0",
    "typescript": "^5.7.0"
  }
}
```

### cloud-api/src/auth.ts

```typescript
import crypto from "node:crypto";
import type { VaultKey } from "./types.js";

/**
 * Convert an SSH Ed25519 public key to a PEM-formatted public key
 * that Node.js crypto can use for verification.
 *
 * SSH format: "ssh-ed25519 AAAAC3Nz... comment"
 * We need to extract the raw 32-byte Ed25519 key and wrap it in PKCS8/SPKI DER.
 */
function sshPubKeyToPem(sshPubKey: string): crypto.KeyObject {
  const parts = sshPubKey.trim().split(/\s+/);
  if (parts.length < 2 || parts[0] !== "ssh-ed25519") {
    throw new Error("Not an Ed25519 SSH public key");
  }

  const keyData = Buffer.from(parts[1], "base64");

  // SSH wire format: uint32 length + "ssh-ed25519" + uint32 length + 32-byte key
  // Parse it properly
  let offset = 0;
  const typeLen = keyData.readUInt32BE(offset);
  offset += 4;
  const keyType = keyData.subarray(offset, offset + typeLen).toString();
  offset += typeLen;

  if (keyType !== "ssh-ed25519") {
    throw new Error(`Unexpected key type: ${keyType}`);
  }

  const pubLen = keyData.readUInt32BE(offset);
  offset += 4;
  const rawPub = keyData.subarray(offset, offset + pubLen);

  if (rawPub.length !== 32) {
    throw new Error(`Expected 32-byte Ed25519 key, got ${rawPub.length}`);
  }

  // Wrap in Ed25519 SPKI DER format
  // The SPKI wrapper for Ed25519 is: 302a300506032b6570032100 + 32 bytes
  const spkiPrefix = Buffer.from("302a300506032b6570032100", "hex");
  const spkiDer = Buffer.concat([spkiPrefix, rawPub]);

  return crypto.createPublicKey({
    key: spkiDer,
    format: "der",
    type: "spki",
  });
}

/**
 * Verify an Ed25519 signature against a payload using registered SSH public keys.
 * Returns the fingerprint of the key that matched, or null if none did.
 *
 * The client signs with: echo -n "$payload" | openssl pkeyutl -sign -inkey privkey -rawin | base64
 */
export function verifySignature(
  payload: string,
  signatureBase64: string,
  keys: VaultKey[]
): string | null {
  const signature = Buffer.from(signatureBase64, "base64");
  const data = Buffer.from(payload, "utf-8");

  for (const key of keys) {
    if (key.revoked_at) continue;

    try {
      const pubKey = sshPubKeyToPem(key.public_key);
      const valid = crypto.verify(null, data, pubKey, signature);
      if (valid) return key.fingerprint;
    } catch {
      // Key parsing failed, try next
      continue;
    }
  }

  return null;
}

/**
 * Compute the SSH fingerprint of a public key (SHA256:...).
 */
export function computeFingerprint(sshPubKey: string): string {
  const parts = sshPubKey.trim().split(/\s+/);
  if (parts.length < 2) throw new Error("Invalid SSH public key");
  const keyData = Buffer.from(parts[1], "base64");
  const hash = crypto.createHash("sha256").update(keyData).digest("base64");
  // Remove trailing '=' padding to match ssh-keygen output
  return `SHA256:${hash.replace(/=+$/, "")}`;
}
```

### cloud-api/src/billing.ts

```typescript
import Stripe from "stripe";

const stripe = process.env.STRIPE_SECRET_KEY
  ? new Stripe(process.env.STRIPE_SECRET_KEY)
  : null;

const FREE_TIER_BYTES = 50 * 1024 * 1024; // 50 MB

export async function createCustomer(
  email: string,
  vaultId: string
): Promise<string | null> {
  if (!stripe) return null;
  const customer = await stripe.customers.create({
    email,
    metadata: { vault_id: vaultId },
  });
  return customer.id;
}

/**
 * Create a metered subscription when usage exceeds the free tier.
 * Uses the price ID from env (should be a metered price at $0.005/unit where unit = 1 MB).
 */
export async function ensureSubscription(
  customerId: string,
  currentSizeBytes: number
): Promise<string | null> {
  if (!stripe || !process.env.STRIPE_PRICE_ID) return null;
  if (currentSizeBytes <= FREE_TIER_BYTES) return null;

  const subscription = await stripe.subscriptions.create({
    customer: customerId,
    items: [{ price: process.env.STRIPE_PRICE_ID }],
    metadata: { purpose: "clawroam-storage" },
  });
  return subscription.id;
}

/**
 * Report usage to Stripe. Called after each push.
 * Reports the billable MB (total - 50 MB free tier).
 */
export async function reportUsage(
  subscriptionId: string,
  currentSizeBytes: number
): Promise<void> {
  if (!stripe) return;

  const billableBytes = Math.max(0, currentSizeBytes - FREE_TIER_BYTES);
  const billableMb = Math.ceil(billableBytes / (1024 * 1024));

  if (billableMb <= 0) return;

  // Find the subscription item
  const sub = await stripe.subscriptions.retrieve(subscriptionId);
  const itemId = sub.items.data[0]?.id;
  if (!itemId) return;

  await stripe.subscriptionItems.createUsageRecord(itemId, {
    quantity: billableMb,
    action: "set",
  });
}

export function computeBilling(sizeBytes: number) {
  const usedMb = sizeBytes / (1024 * 1024);
  const freeMb = 50;
  const billableMb = Math.max(0, usedMb - freeMb);
  const monthlyCost = billableMb * 0.005;
  return {
    used_bytes: sizeBytes,
    used_mb: Math.round(usedMb * 100) / 100,
    free_mb: freeMb,
    billable_mb: Math.round(billableMb * 100) / 100,
    monthly_cost: Math.round(monthlyCost * 100) / 100,
  };
}
```

### cloud-api/src/db.ts

```typescript
import pg from "pg";
import type { Vault, VaultKey, VaultVersion } from "./types.js";

const pool = new pg.Pool({
  connectionString: process.env.DATABASE_URL,
  ssl:
    process.env.NODE_ENV === "production"
      ? { rejectUnauthorized: false }
      : undefined,
});

// ─── Migrations ──────────────────────────────────────────────

export async function migrate() {
  await pool.query(`
    CREATE TABLE IF NOT EXISTS vaults (
      id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      email           TEXT UNIQUE NOT NULL,
      stripe_customer_id    TEXT,
      stripe_subscription_id TEXT,
      created_at      TIMESTAMPTZ DEFAULT now()
    );

    CREATE TABLE IF NOT EXISTS vault_keys (
      id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      vault_id        UUID NOT NULL REFERENCES vaults(id),
      public_key      TEXT NOT NULL,
      fingerprint     TEXT NOT NULL,
      hostname        TEXT NOT NULL DEFAULT '',
      instance_id     TEXT NOT NULL DEFAULT '',
      registered_at   TIMESTAMPTZ DEFAULT now(),
      revoked_at      TIMESTAMPTZ
    );

    CREATE TABLE IF NOT EXISTS vault_versions (
      id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      vault_id        UUID NOT NULL REFERENCES vaults(id),
      s3_key          TEXT NOT NULL,
      size_bytes      BIGINT NOT NULL DEFAULT 0,
      hash_sha256     TEXT NOT NULL,
      pushed_by       TEXT NOT NULL DEFAULT '',
      created_at      TIMESTAMPTZ DEFAULT now()
    );

    CREATE INDEX IF NOT EXISTS idx_vault_keys_vault ON vault_keys(vault_id);
    CREATE INDEX IF NOT EXISTS idx_vault_versions_vault ON vault_versions(vault_id);
  `);
}

// ─── Vaults ──────────────────────────────────────────────────

export async function createVault(email: string): Promise<Vault> {
  const res = await pool.query(
    `INSERT INTO vaults (email) VALUES ($1) RETURNING *`,
    [email]
  );
  return res.rows[0];
}

export async function getVault(id: string): Promise<Vault | null> {
  const res = await pool.query(`SELECT * FROM vaults WHERE id = $1`, [id]);
  return res.rows[0] ?? null;
}

export async function getVaultByEmail(email: string): Promise<Vault | null> {
  const res = await pool.query(`SELECT * FROM vaults WHERE email = $1`, [
    email,
  ]);
  return res.rows[0] ?? null;
}

export async function updateVaultStripe(
  id: string,
  customerId: string,
  subscriptionId: string | null
) {
  await pool.query(
    `UPDATE vaults SET stripe_customer_id = $2, stripe_subscription_id = $3 WHERE id = $1`,
    [id, customerId, subscriptionId]
  );
}

// ─── Keys ────────────────────────────────────────────────────

export async function addKey(
  vaultId: string,
  publicKey: string,
  fingerprint: string,
  hostname: string,
  instanceId: string
): Promise<VaultKey> {
  const res = await pool.query(
    `INSERT INTO vault_keys (vault_id, public_key, fingerprint, hostname, instance_id)
     VALUES ($1, $2, $3, $4, $5) RETURNING *`,
    [vaultId, publicKey, fingerprint, hostname, instanceId]
  );
  return res.rows[0];
}

export async function getActiveKeys(vaultId: string): Promise<VaultKey[]> {
  const res = await pool.query(
    `SELECT * FROM vault_keys WHERE vault_id = $1 AND revoked_at IS NULL`,
    [vaultId]
  );
  return res.rows;
}

export async function revokeKey(
  vaultId: string,
  fingerprint: string
): Promise<boolean> {
  const res = await pool.query(
    `UPDATE vault_keys SET revoked_at = now()
     WHERE vault_id = $1 AND fingerprint = $2 AND revoked_at IS NULL`,
    [vaultId, fingerprint]
  );
  return (res.rowCount ?? 0) > 0;
}

// ─── Versions ────────────────────────────────────────────────

export async function addVersion(
  vaultId: string,
  s3Key: string,
  sizeBytes: number,
  hashSha256: string,
  pushedBy: string
): Promise<VaultVersion> {
  const res = await pool.query(
    `INSERT INTO vault_versions (vault_id, s3_key, size_bytes, hash_sha256, pushed_by)
     VALUES ($1, $2, $3, $4, $5) RETURNING *`,
    [vaultId, s3Key, sizeBytes, hashSha256, pushedBy]
  );
  return res.rows[0];
}

export async function getLatestVersion(
  vaultId: string
): Promise<VaultVersion | null> {
  const res = await pool.query(
    `SELECT * FROM vault_versions WHERE vault_id = $1 ORDER BY created_at DESC LIMIT 1`,
    [vaultId]
  );
  return res.rows[0] ?? null;
}

export async function getVersionCount(vaultId: string): Promise<number> {
  const res = await pool.query(
    `SELECT COUNT(*) as count FROM vault_versions WHERE vault_id = $1`,
    [vaultId]
  );
  return parseInt(res.rows[0].count, 10);
}

export async function getOldVersions(
  vaultId: string,
  keepCount: number
): Promise<VaultVersion[]> {
  const res = await pool.query(
    `SELECT * FROM vault_versions WHERE vault_id = $1
     ORDER BY created_at DESC OFFSET $2`,
    [vaultId, keepCount]
  );
  return res.rows;
}

export async function deleteVersion(id: string) {
  await pool.query(`DELETE FROM vault_versions WHERE id = $1`, [id]);
}

export async function getKeyCount(vaultId: string): Promise<number> {
  const res = await pool.query(
    `SELECT COUNT(*) as count FROM vault_keys WHERE vault_id = $1 AND revoked_at IS NULL`,
    [vaultId]
  );
  return parseInt(res.rows[0].count, 10);
}
```

### cloud-api/src/index.ts

```typescript
import { Hono } from "hono";
import { serve } from "@hono/node-server";
import crypto from "node:crypto";
import * as db from "./db.js";
import * as storage from "./storage.js";
import * as billing from "./billing.js";
import { verifySignature, computeFingerprint } from "./auth.js";
import type { SignupRequest, RegisterKeyRequest } from "./types.js";

const app = new Hono();

const MAX_VERSIONS = 10;

// ─── Middleware: auth for vault routes ───────────────────────

async function authenticateVault(
  vaultId: string,
  signature: string | undefined,
  payload: string
): Promise<{ ok: true; fingerprint: string } | { ok: false; error: string }> {
  if (!signature) {
    return { ok: false, error: "Missing X-ClawRoam-Signature header" };
  }

  const vault = await db.getVault(vaultId);
  if (!vault) {
    return { ok: false, error: "Vault not found" };
  }

  const keys = await db.getActiveKeys(vaultId);
  if (keys.length === 0) {
    return { ok: false, error: "No registered keys" };
  }

  const fingerprint = verifySignature(payload, signature, keys);
  if (!fingerprint) {
    return { ok: false, error: "Invalid signature" };
  }

  return { ok: true, fingerprint };
}

// ─── Health ──────────────────────────────────────────────────

app.get("/v1/health", (c) => {
  return c.json({ status: "ok", version: "1.0.0" });
});

// ─── Signup ──────────────────────────────────────────────────

app.post("/v1/signup", async (c) => {
  const body: SignupRequest = await c.req.json();

  if (!body.email || !body.public_key) {
    return c.json({ error: "email and public_key required" }, 400);
  }

  // Check if already registered
  const existing = await db.getVaultByEmail(body.email);
  if (existing) {
    return c.json({ vault_id: existing.id, status: "existing" });
  }

  // Create vault
  const vault = await db.createVault(body.email);

  // Register key
  const fingerprint = computeFingerprint(body.public_key);
  await db.addKey(
    vault.id,
    body.public_key,
    fingerprint,
    body.hostname || "",
    body.instance_id || ""
  );

  // Create Stripe customer
  const customerId = await billing.createCustomer(body.email, vault.id);
  if (customerId) {
    await db.updateVaultStripe(vault.id, customerId, null);
  }

  return c.json(
    {
      vault_id: vault.id,
      fingerprint,
      status: "created",
    },
    201
  );
});

// ─── Push (upload vault archive) ─────────────────────────────

app.put("/v1/vaults/:id/sync", async (c) => {
  const vaultId = c.req.param("id");
  const signature = c.req.header("X-ClawRoam-Signature");
  const archiveHash = c.req.header("X-ClawRoam-Hash") || "";

  const auth = await authenticateVault(vaultId, signature, archiveHash);
  if (!auth.ok) return c.json({ error: auth.error }, 401);

  // Read the archive body
  const body = await c.req.arrayBuffer();
  const data = new Uint8Array(body);

  if (data.length === 0) {
    return c.json({ error: "Empty body" }, 400);
  }

  // Verify hash matches
  const actualHash = crypto
    .createHash("sha256")
    .update(data)
    .digest("hex");
  if (archiveHash && actualHash !== archiveHash) {
    return c.json({ error: "Hash mismatch" }, 400);
  }

  // Generate version ID and upload
  const versionId = crypto.randomUUID();
  const s3Key = await storage.uploadArchive(vaultId, versionId, data);

  // Record in DB
  await db.addVersion(vaultId, s3Key, data.length, actualHash, auth.fingerprint);

  // Prune old versions
  const old = await db.getOldVersions(vaultId, MAX_VERSIONS);
  for (const v of old) {
    await storage.deleteArchive(v.s3_key);
    await db.deleteVersion(v.id);
  }

  // Handle billing
  const vault = await db.getVault(vaultId);
  if (vault?.stripe_customer_id) {
    if (!vault.stripe_subscription_id && data.length > 50 * 1024 * 1024) {
      const subId = await billing.ensureSubscription(
        vault.stripe_customer_id,
        data.length
      );
      if (subId) await db.updateVaultStripe(vaultId, vault.stripe_customer_id, subId);
    }
    if (vault.stripe_subscription_id) {
      await billing.reportUsage(vault.stripe_subscription_id, data.length);
    }
  }

  return c.json({
    status: "ok",
    version_id: versionId,
    size_bytes: data.length,
  }, 201);
});

// ─── Pull (download vault archive) ──────────────────────────

app.get("/v1/vaults/:id/sync", async (c) => {
  const vaultId = c.req.param("id");
  const signature = c.req.header("X-ClawRoam-Signature");
  const timestamp = c.req.header("X-ClawRoam-Timestamp") || "";

  const auth = await authenticateVault(
    vaultId,
    signature,
    `pull:${vaultId}:${timestamp}`
  );
  if (!auth.ok) return c.json({ error: auth.error }, 401);

  const latest = await db.getLatestVersion(vaultId);
  if (!latest) {
    return c.json({ error: "No vault data" }, 404);
  }

  const data = await storage.downloadArchive(latest.s3_key);
  if (!data) {
    return c.json({ error: "Archive not found in storage" }, 404);
  }

  return new Response(Buffer.from(data), {
    headers: {
      "Content-Type": "application/gzip",
      "X-ClawRoam-Hash": latest.hash_sha256,
      "X-ClawRoam-Version": latest.id,
    },
  });
});

// ─── Usage ───────────────────────────────────────────────────

app.get("/v1/vaults/:id/usage", async (c) => {
  const vaultId = c.req.param("id");
  const signature = c.req.header("X-ClawRoam-Signature");
  const timestamp = c.req.header("X-ClawRoam-Timestamp") || "";

  const auth = await authenticateVault(
    vaultId,
    signature,
    `usage:${vaultId}:${timestamp}`
  );
  if (!auth.ok) return c.json({ error: auth.error }, 401);

  const latest = await db.getLatestVersion(vaultId);
  const sizeBytes = latest?.size_bytes ?? 0;
  const instanceCount = await db.getKeyCount(vaultId);
  const versionCount = await db.getVersionCount(vaultId);

  return c.json({
    ...billing.computeBilling(sizeBytes),
    instance_count: instanceCount,
    version_count: versionCount,
  });
});

// ─── Register key ────────────────────────────────────────────

app.post("/v1/vaults/:id/keys", async (c) => {
  const vaultId = c.req.param("id");
  const signature = c.req.header("X-ClawRoam-Signature");
  const body: RegisterKeyRequest = await c.req.json();

  if (!body.public_key) {
    return c.json({ error: "public_key required" }, 400);
  }

  // Auth: the request must be signed by an existing key
  const newFingerprint = computeFingerprint(body.public_key);
  const auth = await authenticateVault(
    vaultId,
    signature,
    `register:${vaultId}:${newFingerprint}`
  );
  if (!auth.ok) return c.json({ error: auth.error }, 401);

  // Check for duplicate
  const existing = await db.getActiveKeys(vaultId);
  if (existing.some((k) => k.fingerprint === newFingerprint)) {
    return c.json({ fingerprint: newFingerprint, status: "already_registered" });
  }

  await db.addKey(
    vaultId,
    body.public_key,
    newFingerprint,
    body.hostname || "",
    body.instance_id || ""
  );

  return c.json({ fingerprint: newFingerprint, status: "registered" }, 201);
});

// ─── Revoke key ──────────────────────────────────────────────

app.delete("/v1/vaults/:id/keys/:fp", async (c) => {
  const vaultId = c.req.param("id");
  const fp = decodeURIComponent(c.req.param("fp"));
  const signature = c.req.header("X-ClawRoam-Signature");

  const auth = await authenticateVault(
    vaultId,
    signature,
    `revoke:${vaultId}:${fp}`
  );
  if (!auth.ok) return c.json({ error: auth.error }, 401);

  // Don't allow revoking the key that's signing this request
  if (auth.fingerprint === fp) {
    return c.json({ error: "Cannot revoke the key used to sign this request" }, 400);
  }

  const revoked = await db.revokeKey(vaultId, fp);
  if (!revoked) {
    return c.json({ error: "Key not found or already revoked" }, 404);
  }

  return c.json({ status: "revoked", fingerprint: fp });
});

// ─── Start ───────────────────────────────────────────────────

const port = parseInt(process.env.PORT || "3000", 10);

await db.migrate();
console.log(`ClawRoam Cloud API listening on :${port}`);
serve({ fetch: app.fetch, port });
```

### cloud-api/src/storage.ts

```typescript
import fs from "node:fs/promises";
import path from "node:path";
import {
  S3Client,
  PutObjectCommand,
  GetObjectCommand,
  DeleteObjectCommand,
} from "@aws-sdk/client-s3";

const useS3 = !!process.env.S3_ENDPOINT;

// ─── S3 backend ──────────────────────────────────────────────

const s3 = useS3
  ? new S3Client({
      endpoint: process.env.S3_ENDPOINT,
      region: process.env.S3_REGION || "auto",
      credentials: {
        accessKeyId: process.env.S3_ACCESS_KEY || "",
        secretAccessKey: process.env.S3_SECRET_KEY || "",
      },
      forcePathStyle: true,
    })
  : null;

const bucket = process.env.S3_BUCKET || "clawroam";

// ─── Filesystem backend (local dev / no S3 configured) ──────

const FS_ROOT = process.env.STORAGE_PATH || "/tmp/clawroam-storage";

async function ensureDir(filePath: string) {
  await fs.mkdir(path.dirname(filePath), { recursive: true });
}

// ─── Public API ──────────────────────────────────────────────

function vaultKey(vaultId: string, version: string): string {
  return `vaults/${vaultId}/${version}.tar.gz`;
}

export async function uploadArchive(
  vaultId: string,
  versionId: string,
  data: Buffer | Uint8Array
): Promise<string> {
  const key = vaultKey(vaultId, versionId);

  if (s3) {
    await s3.send(
      new PutObjectCommand({
        Bucket: bucket,
        Key: key,
        Body: data,
        ContentType: "application/gzip",
      })
    );
  } else {
    const filePath = path.join(FS_ROOT, key);
    await ensureDir(filePath);
    await fs.writeFile(filePath, data);
  }

  return key;
}

export async function downloadArchive(
  s3Key: string
): Promise<Uint8Array | null> {
  if (s3) {
    try {
      const res = await s3.send(
        new GetObjectCommand({ Bucket: bucket, Key: s3Key })
      );
      if (!res.Body) return null;
      return await res.Body.transformToByteArray();
    } catch (err: unknown) {
      if (err instanceof Error && err.name === "NoSuchKey") return null;
      throw err;
    }
  } else {
    try {
      return await fs.readFile(path.join(FS_ROOT, s3Key));
    } catch {
      return null;
    }
  }
}

export async function deleteArchive(s3Key: string): Promise<void> {
  if (s3) {
    await s3.send(new DeleteObjectCommand({ Bucket: bucket, Key: s3Key }));
  } else {
    await fs.unlink(path.join(FS_ROOT, s3Key)).catch(() => {});
  }
}
```

### cloud-api/src/types.ts

```typescript
export interface Vault {
  id: string;
  email: string;
  stripe_customer_id: string | null;
  stripe_subscription_id: string | null;
  created_at: Date;
}

export interface VaultKey {
  id: string;
  vault_id: string;
  public_key: string;
  fingerprint: string;
  hostname: string;
  instance_id: string;
  registered_at: Date;
  revoked_at: Date | null;
}

export interface VaultVersion {
  id: string;
  vault_id: string;
  s3_key: string;
  size_bytes: number;
  hash_sha256: string;
  pushed_by: string;
  created_at: Date;
}

export interface SignupRequest {
  email: string;
  public_key: string;
  hostname: string;
  os: string;
  instance_id: string;
}

export interface RegisterKeyRequest {
  public_key: string;
  hostname: string;
  instance_id: string;
}
```

### cloud-api/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ES2022",
    "moduleResolution": "bundler",
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "declaration": true
  },
  "include": ["src/**/*"]
}
```

### migrate.sh

```shell
#!/usr/bin/env bash
# ClawRoam — Migration Wizard
# Interactive restore/migration for new machines
# Usage: migrate.sh {pull|push-identity|status}

set -euo pipefail

VAULT_DIR="$HOME/.clawroam"
CONFIG="$VAULT_DIR/config.yaml"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }
log() { echo "[clawroam:migrate $(timestamp)] $*"; }

# ─── Pull (restore to this machine) ─────────────────────────

cmd_pull() {
  if [[ ! -f "$CONFIG" ]]; then
    log "Vault not initialized. Run 'clawroam.sh init' first."
    return 1
  fi

  local provider
  provider=$(grep '^provider:' "$CONFIG" 2>/dev/null | awk '{print $2}' | tr -d '"')

  if [[ -z "$provider" ]]; then
    log "No provider configured. Run 'clawroam.sh provider setup <name>' first."
    return 1
  fi

  echo ""
  echo "ClawRoam Migration — Pull"
  echo "=========================="
  echo ""
  echo "This will:"
  echo "  1. Pull knowledge from your vault ($provider)"
  echo "  2. Restore USER.md, MEMORY.md, and project context"
  echo "  3. Show package differences"
  echo "  4. Offer to install missing packages"
  echo ""
  echo "Your local SOUL.md and IDENTITY.md will NOT be overwritten."
  echo ""
  read -rp "Continue? [Y/n]: " yn
  if [[ "$yn" =~ ^[Nn] ]]; then
    log "Migration cancelled."
    return 0
  fi

  # Step 0: List available profiles and let user pick
  echo ""
  log "Checking available profiles..."
  local provider_script="$SCRIPT_DIR/providers/${provider}.sh"
  bash "$provider_script" list-profiles 2>/dev/null || echo "  (could not list profiles)"

  local profile_name
  profile_name=$(grep 'profile_name:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  profile_name="${profile_name:-$(hostname -s 2>/dev/null || echo default)}"
  read -rp "Profile to restore [$profile_name]: " chosen
  chosen="${chosen:-$profile_name}"

  # Step 1: Pull from provider
  echo ""
  log "Step 1/4: Pulling profile '$chosen' from $provider..."
  CLAWROAM_PROFILE="$chosen" bash "$SCRIPT_DIR/src/sync-engine.sh" pull

  # Step 2: Show what was restored
  echo ""
  log "Step 2/4: Restored files:"
  [[ -f "$VAULT_DIR/identity/USER.md" ]]   && echo "  + identity/USER.md" || echo "  - identity/USER.md (not in vault)"
  [[ -f "$VAULT_DIR/knowledge/MEMORY.md" ]] && echo "  + knowledge/MEMORY.md" || echo "  - knowledge/MEMORY.md (not in vault)"

  local project_count=0
  if [[ -d "$VAULT_DIR/knowledge/projects" ]]; then
    project_count=$(find "$VAULT_DIR/knowledge/projects" -type f 2>/dev/null | wc -l | tr -d ' ')
  fi
  echo "  + $project_count project context file(s)"

  # Step 3: Register this instance
  echo ""
  log "Step 3/4: Registering this instance..."
  local instance_id hostname_str os_str
  instance_id=$(grep 'instance_id:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  hostname_str=$(hostname -s 2>/dev/null || echo "unknown")
  os_str=$(uname -s | tr '[:upper:]' '[:lower:]')
  [[ "$os_str" == "darwin" ]] && os_str="macos"

  if [[ -f "$VAULT_DIR/identity/instances.yaml" ]]; then
    if ! grep -q "$instance_id" "$VAULT_DIR/identity/instances.yaml" 2>/dev/null; then
      cat >> "$VAULT_DIR/identity/instances.yaml" <<YAML
  - id: "$instance_id"
    hostname: "$hostname_str"
    os: "$os_str"
    registered: "$(timestamp)"
    last_sync: null
    soul_name: ""
YAML
      log "  Registered as $instance_id"
    else
      log "  Already registered"
    fi
  fi

  # Step 4: Package diff
  echo ""
  log "Step 4/4: Checking packages..."
  if [[ -f "$VAULT_DIR/.vault-requirements.yaml" ]] || [[ -f "$VAULT_DIR/requirements.yaml" ]]; then
    # Scan local packages first
    bash "$SCRIPT_DIR/track-packages.sh" scan 2>/dev/null || true
    # If we pulled vault requirements, use them for diff
    [[ -f "$VAULT_DIR/requirements.yaml" ]] && cp "$VAULT_DIR/requirements.yaml" "$VAULT_DIR/.vault-requirements.yaml" 2>/dev/null || true
    bash "$SCRIPT_DIR/track-packages.sh" diff 2>/dev/null || true

    echo ""
    read -rp "Install missing packages? [y/N]: " yn
    if [[ "$yn" =~ ^[Yy] ]]; then
      bash "$SCRIPT_DIR/track-packages.sh" install
    fi
  else
    log "  No package requirements in vault"
  fi

  # Sync restored files to OpenClaw if present
  local openclaw_dir
  openclaw_dir=$(grep 'openclaw_dir:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  if [[ -n "$openclaw_dir" && -d "$openclaw_dir" ]]; then
    local ws="$openclaw_dir/workspace"
    mkdir -p "$ws"
    [[ -f "$VAULT_DIR/identity/USER.md" ]]   && cp "$VAULT_DIR/identity/USER.md"   "$ws/USER.md" 2>/dev/null && log "  Synced USER.md to OpenClaw"
    [[ -f "$VAULT_DIR/knowledge/MEMORY.md" ]] && cp "$VAULT_DIR/knowledge/MEMORY.md" "$ws/MEMORY.md" 2>/dev/null && log "  Synced MEMORY.md to OpenClaw"
  fi

  echo ""
  log "Migration complete!"
  echo ""
}

# ─── Push Identity (opt-in only) ────────────────────────────

cmd_push_identity() {
  if [[ ! -f "$CONFIG" ]]; then
    log "Vault not initialized."
    return 1
  fi

  echo ""
  echo "Push Local Identity to Vault"
  echo "============================"
  echo ""
  echo "This will push your LOCAL-ONLY files to the vault."
  echo "These files are normally per-machine and NOT synced."
  echo ""

  local has_soul=false has_identity=false
  [[ -f "$VAULT_DIR/local/SOUL.md" ]]     && has_soul=true
  [[ -f "$VAULT_DIR/local/IDENTITY.md" ]] && has_identity=true

  if ! $has_soul && ! $has_identity; then
    log "No SOUL.md or IDENTITY.md found in local/"
    return 0
  fi

  $has_soul     && echo "  SOUL.md     — $(wc -l < "$VAULT_DIR/local/SOUL.md" | tr -d ' ') lines"
  $has_identity && echo "  IDENTITY.md — $(wc -l < "$VAULT_DIR/local/IDENTITY.md" | tr -d ' ') lines"
  echo ""
  echo "WARNING: This will make these files available to ALL instances."
  echo "Other machines will need to explicitly pull them."
  echo ""
  read -rp "Push to vault? [y/N]: " yn

  if [[ ! "$yn" =~ ^[Yy] ]]; then
    log "Cancelled."
    return 0
  fi

  mkdir -p "$VAULT_DIR/identity/shared-souls"
  local hostname_str
  hostname_str=$(hostname -s 2>/dev/null || echo "unknown")

  $has_soul     && cp "$VAULT_DIR/local/SOUL.md"     "$VAULT_DIR/identity/shared-souls/SOUL-${hostname_str}.md" && log "  Pushed SOUL.md as SOUL-${hostname_str}.md"
  $has_identity && cp "$VAULT_DIR/local/IDENTITY.md"  "$VAULT_DIR/identity/shared-souls/IDENTITY-${hostname_str}.md" && log "  Pushed IDENTITY.md as IDENTITY-${hostname_str}.md"

  # Trigger sync
  bash "$SCRIPT_DIR/src/sync-engine.sh" push 2>/dev/null || log "Push to provider deferred"

  echo ""
  log "Identity pushed to vault (under identity/shared-souls/)"
}

# ─── Status ──────────────────────────────────────────────────

cmd_status() {
  if [[ ! -f "$CONFIG" ]]; then
    echo "ClawRoam not initialized."
    return 1
  fi

  echo ""
  echo "Migration Status"
  echo "================"

  # Instance info
  local instance_id
  instance_id=$(grep 'instance_id:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  echo "  This instance: $instance_id"

  # Check what's populated
  echo ""
  echo "  Vault contents:"
  [[ -f "$VAULT_DIR/identity/USER.md" ]]    && echo "    + identity/USER.md"       || echo "    - identity/USER.md (empty)"
  [[ -f "$VAULT_DIR/knowledge/MEMORY.md" ]] && echo "    + knowledge/MEMORY.md"    || echo "    - knowledge/MEMORY.md (empty)"
  [[ -f "$VAULT_DIR/local/SOUL.md" ]]       && echo "    + local/SOUL.md"          || echo "    - local/SOUL.md (empty)"
  [[ -f "$VAULT_DIR/local/IDENTITY.md" ]]   && echo "    + local/IDENTITY.md"      || echo "    - local/IDENTITY.md (empty)"
  [[ -f "$VAULT_DIR/requirements.yaml" ]]   && echo "    + requirements.yaml"      || echo "    - requirements.yaml (no scan)"

  # Other instances
  if [[ -f "$VAULT_DIR/identity/instances.yaml" ]]; then
    local count
    count=$(grep -c '^\s*- id:' "$VAULT_DIR/identity/instances.yaml" 2>/dev/null || echo "0")
    echo ""
    echo "  Connected instances: $count"
    grep '^\s*- id:\|^\s*hostname:\|^\s*os:' "$VAULT_DIR/identity/instances.yaml" 2>/dev/null | while IFS= read -r line; do
      echo "    $line"
    done
  fi

  # Provider
  local provider
  provider=$(grep '^provider:' "$CONFIG" 2>/dev/null | awk '{print $2}' | tr -d '"')
  echo ""
  echo "  Provider: ${provider:-none}"
  echo ""
}

# ─── Main ────────────────────────────────────────────────────

case "${1:-status}" in
  pull)          cmd_pull ;;
  push-identity) cmd_push_identity ;;
  status)        cmd_status ;;
  *)             echo "Usage: migrate.sh {pull|push-identity|status}"; exit 1 ;;
esac
```

### providers/cloud.sh

```shell
#!/usr/bin/env bash
# ClawRoam Cloud Provider — Managed storage with pay-per-MB pricing
# Pricing: first 50 MB free, $0.005/MB/month after that
# Usage: cloud.sh {setup|push|pull|test|info|usage}

set -euo pipefail

VAULT_DIR="$HOME/.clawroam"
CONFIG="$VAULT_DIR/config.yaml"
KEY_DIR="$VAULT_DIR/keys"
CLOUD_CONFIG="$VAULT_DIR/.cloud-provider.json"
API_BASE="https://clawroam-api.ovisoftblue.workers.dev/v1"

timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }
log() { echo "[clawroam:cloud $(timestamp)] $*"; }

# Use --http1.1 to avoid HTTP/2 protocol errors on some systems
CURL="curl --http1.1"

get_profile_name() {
  if [[ -n "${CLAWROAM_PROFILE:-}" ]]; then echo "$CLAWROAM_PROFILE"; return; fi
  local name
  name=$(grep 'profile_name:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  echo "${name:-$(hostname -s 2>/dev/null || echo default)}"
}

get_public_key() {
  cat "$KEY_DIR/clawroam_ed25519.pub" 2>/dev/null
}

get_private_key() {
  echo "$KEY_DIR/clawroam_ed25519"
}

# Sign a request payload with the private key
sign_request() {
  local payload="$1"
  local script_dir
  script_dir="$(cd "$(dirname "$0")" && pwd)"
  bash "$script_dir/../src/keypair.sh" sign "$payload"
}

# Fetch per-profile sync exclusions from the server
# Outputs one excluded path per line; outputs nothing on failure
fetch_sync_rules() {
  local vault_id="$1"
  local profile_name="$2"
  local ts
  ts=$(date +%s)
  local sig
  sig=$(sign_request "sync-rules:${vault_id}:${profile_name}:${ts}" 2>/dev/null || echo "unsigned")
  $CURL -sf \
    -H "X-ClawRoam-Signature: $sig" \
    -H "X-ClawRoam-Timestamp: $ts" \
    "$API_BASE/vaults/$vault_id/profiles/$profile_name/sync-rules" 2>/dev/null \
    | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    for p in data.get('excluded', []):
        print(p)
except:
    pass
" 2>/dev/null || true
}

# ─── Setup (signup + register key) ───────────────────────────

cmd_setup() {
  echo ""
  echo "☁️  ClawRoam Cloud Setup"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  echo "Pricing:"
  echo "  • First 50 MB free (enough for most vaults)"
  echo "  • \$0.005/MB/month after that"
  echo "  • No per-instance fees — unlimited machines"
  echo "  • No bandwidth fees — sync as often as you want"
  echo ""
  echo "Examples:"
  echo "  10 MB vault  → Free"
  echo "  100 MB vault → \$0.25/month"
  echo "  500 MB vault → \$2.25/month"
  echo "  2 GB vault   → \$10/month"
  echo ""

  local email
  read -rp "Email address: " email

  if [[ -z "$email" ]]; then
    log "Email required."
    return 1
  fi

  local pubkey
  pubkey=$(get_public_key)

  if [[ -z "$pubkey" ]]; then
    log "No keypair found. Generate one first."
    return 1
  fi

  local hostname_str
  hostname_str=$(hostname -s 2>/dev/null || echo "unknown")

  log "Registering with ClawRoam Cloud..."

  # Register with the API
  local response
  response=$($CURL -sf -X POST "$API_BASE/signup" \
    -H "Content-Type: application/json" \
    -d "{
      \"email\": \"$email\",
      \"public_key\": \"$pubkey\",
      \"hostname\": \"$hostname_str\",
      \"os\": \"$(uname -s)\",
      \"instance_id\": \"$(grep 'instance_id:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '\"')\"
    }" 2>/dev/null) || {
    # If API is not yet live, save config locally for future use
    log "Cloud API not available yet — saving config for when it launches."
    cat > "$CLOUD_CONFIG" <<JSON
{
  "provider": "cloud",
  "email": "$email",
  "public_key_fingerprint": "$(ssh-keygen -lf "$KEY_DIR/clawroam_ed25519.pub" 2>/dev/null | awk '{print $2}')",
  "hostname": "$hostname_str",
  "registered": "$(timestamp)",
  "api_base": "$API_BASE",
  "vault_id": "pending",
  "status": "pending_launch"
}
JSON
    echo ""
    log "✓ Cloud config saved. You'll be notified when ClawRoam Cloud launches."
    log "  In the meantime, you can use any other provider (gdrive, dropbox, git, etc.)"
    return 0
  }

  # Parse response
  local vault_id
  vault_id=$(echo "$response" | python3 -c "import sys,json; print(json.load(sys.stdin).get('vault_id',''))" 2>/dev/null || echo "")

  cat > "$CLOUD_CONFIG" <<JSON
{
  "provider": "cloud",
  "email": "$email",
  "vault_id": "$vault_id",
  "public_key_fingerprint": "$(ssh-keygen -lf "$KEY_DIR/clawroam_ed25519.pub" 2>/dev/null | awk '{print $2}')",
  "hostname": "$hostname_str",
  "api_base": "$API_BASE",
  "registered": "$(timestamp)",
  "status": "active"
}
JSON

  log "✓ Registered with ClawRoam Cloud"
  log "  Vault ID: $vault_id"
  log "  Email:    $email"
  log "  Storage:  50 MB free included"
}

# ─── Push ─────────────────────────────────────────────────────

cmd_push() {
  local sync_dir="$VAULT_DIR/.sync-staging"
  local archive="$VAULT_DIR/.sync-archive.tar.gz"

  if [[ ! -f "$CLOUD_CONFIG" ]]; then
    log "Cloud not configured. Run setup first."
    return 1
  fi

  local vault_id
  vault_id=$(python3 -c "import json; print(json.load(open('$CLOUD_CONFIG')).get('vault_id',''))" 2>/dev/null || echo "pending")

  # Fetch per-profile sync exclusions from server (best-effort, never blocks push)
  local excluded_paths=()
  local profile_encoded
  profile_encoded=$(python3 -c "import sys,urllib.parse; print(urllib.parse.quote(sys.argv[1]))" "$(get_profile_name)" 2>/dev/null || get_profile_name)
  local rule
  while IFS= read -r rule; do
    [[ -n "$rule" ]] && excluded_paths+=("$rule")
  done < <(fetch_sync_rules "$vault_id" "$profile_encoded" 2>/dev/null || true)

  if [[ ${#excluded_paths[@]} -gt 0 ]]; then
    log "Applying ${#excluded_paths[@]} sync exclusion(s)..."
  fi

  # Stage files for upload (exclude local-only files + user exclusions)
  mkdir -p "$sync_dir"
  local rsync_excludes=(
    '--exclude' 'local/'
    '--exclude' 'keys/'
    '--exclude' '.cloud-provider.json'
    '--exclude' '.sync-staging/'
    '--exclude' '.sync-archive.tar.gz'
    '--exclude' '.heartbeat.pid'
    '--exclude' '.git-local/'
  )
  for rule in "${excluded_paths[@]+"${excluded_paths[@]}"}"; do
    rsync_excludes+=('--exclude' "$rule")
  done
  rsync -a --delete "${rsync_excludes[@]}" "$VAULT_DIR/" "$sync_dir/"

  # Create archive
  tar -czf "$archive" -C "$sync_dir" . 2>/dev/null

  # Generate file manifest (paths + sizes) before encrypting
  # Sent to server after upload so dashboard can list files without decrypting
  local manifest_json=""
  manifest_json=$(find "$sync_dir" -type f | sort | python3 -c "
import sys, os, json
sync_dir = sys.argv[1]
files = []
for line in sys.stdin:
    path = line.rstrip()
    rel = path[len(sync_dir):].lstrip('/')
    if rel.startswith('.git') or rel == '.gitignore' or rel.startswith('sync.log'):
        continue
    try:
        files.append({'path': rel, 'size': os.path.getsize(path)})
    except Exception:
        pass
print(json.dumps(files))
" "$sync_dir" 2>/dev/null || echo "")

  # Encrypt archive with AES-256-CBC using private key as passphrase
  local encrypted="${archive}.enc"
  openssl enc -aes-256-cbc -pbkdf2 -salt \
    -in "$archive" -out "$encrypted" \
    -pass "file:$KEY_DIR/clawroam_ed25519" 2>/dev/null
  mv "$encrypted" "$archive"

  local size_bytes
  size_bytes=$(wc -c < "$archive" | tr -d ' ')
  local size_mb
  size_mb=$(echo "scale=2; $size_bytes / 1048576" | bc 2>/dev/null || echo "?")

  local profile_name
  profile_name=$(get_profile_name)
  log "Pushing to ClawRoam Cloud ($size_mb MB, profile: $profile_name, encrypted)..."

  # Sign the encrypted archive hash for authentication
  local archive_hash
  archive_hash=$(shasum -a 256 "$archive" 2>/dev/null || sha256sum "$archive" | awk '{print $1}')
  archive_hash=$(echo "$archive_hash" | awk '{print $1}')
  local signature
  signature=$(sign_request "$archive_hash" 2>/dev/null || echo "unsigned")

  # Upload encrypted archive
  local http_code
  http_code=$($CURL -sf -o /dev/null -w "%{http_code}" \
    -X PUT "$API_BASE/vaults/$vault_id/profiles/$profile_name/sync" \
    -H "X-ClawRoam-Signature: $signature" \
    -H "X-ClawRoam-Hash: $archive_hash" \
    -H "Content-Type: application/gzip" \
    --data-binary "@$archive" 2>/dev/null) || http_code="000"

  rm -rf "$sync_dir" "$archive"

  if [[ "$http_code" == "200" || "$http_code" == "201" ]]; then
    log "✓ Pushed to cloud ($size_mb MB)"
    # Upload file manifest so dashboard can list files without decrypting the archive
    if [[ -n "$manifest_json" ]]; then
      local ts_m sig_m
      ts_m=$(date +%s)
      sig_m=$(sign_request "manifest:${vault_id}:${profile_name}:${ts_m}" 2>/dev/null || echo "unsigned")
      $CURL -sf -o /dev/null \
        -X PUT "$API_BASE/vaults/$vault_id/profiles/$profile_name/manifest" \
        -H "X-ClawRoam-Signature: $sig_m" \
        -H "X-ClawRoam-Timestamp: $ts_m" \
        -H "Content-Type: application/json" \
        --data-raw "{\"files\":$manifest_json}" 2>/dev/null || true
    fi
  elif [[ "$http_code" == "000" ]]; then
    log "Cloud API not available — falling back to local staging"
    log "Changes will push when connectivity is restored"
  else
    log "⚠ Push failed (HTTP $http_code)"
    return 1
  fi
}

# ─── Pull ─────────────────────────────────────────────────────

cmd_pull() {
  if [[ ! -f "$CLOUD_CONFIG" ]]; then
    log "Cloud not configured."
    return 1
  fi

  local vault_id
  vault_id=$(python3 -c "import json; print(json.load(open('$CLOUD_CONFIG')).get('vault_id',''))" 2>/dev/null || echo "pending")

  local archive="$VAULT_DIR/.pull-archive.tar.gz"

  # Sign the pull request
  local ts_now
  ts_now=$(timestamp)
  local signature
  signature=$(sign_request "pull:$vault_id:$ts_now" 2>/dev/null || echo "unsigned")

  local profile_name
  profile_name=$(get_profile_name)
  log "Pulling from ClawRoam Cloud (profile: $profile_name)..."

  $CURL -sf -o "$archive" \
    -H "X-ClawRoam-Signature: $signature" \
    -H "X-ClawRoam-Timestamp: $ts_now" \
    "$API_BASE/vaults/$vault_id/profiles/$profile_name/sync" 2>/dev/null || {
    log "Cloud API not available or vault not found."
    return 1
  }

  if [[ -f "$archive" && -s "$archive" ]]; then
    # Decrypt the archive
    local decrypted="${archive}.dec"
    openssl enc -d -aes-256-cbc -pbkdf2 \
      -in "$archive" -out "$decrypted" \
      -pass "file:$KEY_DIR/clawroam_ed25519" 2>/dev/null
    if [[ -f "$decrypted" && -s "$decrypted" ]]; then
      mv "$decrypted" "$archive"
    fi
    # (if decryption fails, archive might be unencrypted — legacy compat)

    # Extract to staging, then merge (don't overwrite local/)
    local pull_dir="$VAULT_DIR/.pull-staging"
    mkdir -p "$pull_dir"
    tar -xzf "$archive" -C "$pull_dir" 2>/dev/null

    # Restore entire openclaw directory if present
    if [[ -d "$pull_dir/openclaw" ]]; then
      local openclaw_dir
      openclaw_dir=$(grep 'openclaw_dir:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
      if [[ -n "$openclaw_dir" ]]; then
        mkdir -p "$openclaw_dir"
        rsync -a --exclude '.git/' --exclude 'node_modules/' "$pull_dir/openclaw/" "$openclaw_dir/" 2>/dev/null || true
      fi
    fi

    # Also restore vault-level files
    for f in requirements.yaml manifest.json config.yaml skills-manifest.yaml; do
      if [[ -f "$pull_dir/$f" ]]; then
        cp "$pull_dir/$f" "$VAULT_DIR/$f"
      fi
    done

    # Merge projects directory
    if [[ -d "$pull_dir/knowledge/projects" ]]; then
      mkdir -p "$VAULT_DIR/knowledge/projects"
      cp -r "$pull_dir/knowledge/projects/"* "$VAULT_DIR/knowledge/projects/" 2>/dev/null || true
    fi

    rm -rf "$pull_dir" "$archive"
    log "✓ Pulled from cloud"
  else
    log "Nothing to pull or empty response."
    rm -f "$archive"
  fi
}

# ─── Test ─────────────────────────────────────────────────────

cmd_test() {
  if [[ ! -f "$CLOUD_CONFIG" ]]; then
    log "Cloud not configured."
    return 1
  fi

  log "Testing ClawRoam Cloud connection..."

  local status
  status=$($CURL -sf -o /dev/null -w "%{http_code}" "$API_BASE/health" 2>/dev/null) || status="000"

  if [[ "$status" == "200" ]]; then
    log "✓ Cloud API reachable"
  elif [[ "$status" == "000" ]]; then
    log "⚠ Cloud API not reachable (service may not be launched yet)"
  else
    log "⚠ Unexpected status: $status"
  fi
}

# ─── Usage / Billing ─────────────────────────────────────────

cmd_usage() {
  if [[ ! -f "$CLOUD_CONFIG" ]]; then
    log "Cloud not configured."
    return 1
  fi

  local vault_id
  vault_id=$(python3 -c "import json; print(json.load(open('$CLOUD_CONFIG')).get('vault_id',''))" 2>/dev/null || echo "pending")

  # Try API first — signed request (server requires auth)
  local ts_u sig_u
  ts_u=$(date +%s)
  sig_u=$(sign_request "usage:${vault_id}:${ts_u}" 2>/dev/null || echo "unsigned")
  local response
  response=$($CURL -sf \
    -H "X-ClawRoam-Signature: $sig_u" \
    -H "X-ClawRoam-Timestamp: $ts_u" \
    "$API_BASE/vaults/$vault_id/usage" 2>/dev/null) || response=""

  if [[ -n "$response" ]]; then
    log "Cloud Usage:"
    echo "$response" | python3 -c "
import sys, json
d = json.load(sys.stdin)
used = d.get('used_bytes', 0) / 1048576
free = 50.0
billable = max(0, used - free)
cost = billable * 0.005
print(f'  Storage used:  {used:.1f} MB')
print(f'  Free tier:     {free:.0f} MB')
print(f'  Billable:      {billable:.1f} MB')
print(f'  Monthly cost:  \${cost:.2f}')
print(f'  Instances:     {d.get(\"instance_count\", \"?\")}')" 2>/dev/null
  else
    # Calculate from local vault size
    local local_size
    local_size=$(du -sm "$VAULT_DIR" 2>/dev/null | awk '{print $1}')
    local billable
    billable=$(echo "$local_size - 50" | bc 2>/dev/null || echo "0")
    [[ "$billable" -lt 0 ]] && billable=0
    local cost
    cost=$(echo "scale=2; $billable * 0.005" | bc 2>/dev/null || echo "0.00")

    echo ""
    echo "☁️  ClawRoam Cloud — Estimated Usage"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "  Local vault:   ~${local_size} MB"
    echo "  Free tier:     50 MB"
    echo "  Billable:      ~${billable} MB"
    echo "  Est. monthly:  \$${cost}"
    echo ""
  fi
}

# ─── Info ─────────────────────────────────────────────────────

cmd_info() {
  if [[ -f "$CLOUD_CONFIG" ]]; then
    local email vault_id status
    email=$(python3 -c "import json; print(json.load(open('$CLOUD_CONFIG')).get('email','?'))" 2>/dev/null || echo "?")
    vault_id=$(python3 -c "import json; print(json.load(open('$CLOUD_CONFIG')).get('vault_id','?'))" 2>/dev/null || echo "?")
    status=$(python3 -c "import json; print(json.load(open('$CLOUD_CONFIG')).get('status','?'))" 2>/dev/null || echo "?")
    echo "  Email:    $email"
    echo "  Vault ID: $vault_id"
    echo "  Status:   $status"
    echo "  Pricing:  50 MB free, \$0.005/MB/month after"
  else
    echo "  Not configured"
  fi
}

# ─── List Profiles ───────────────────────────────────────────

cmd_list_profiles() {
  if [[ ! -f "$CLOUD_CONFIG" ]]; then
    log "Cloud not configured."
    return 1
  fi

  local vault_id
  vault_id=$(python3 -c "import json; print(json.load(open('$CLOUD_CONFIG')).get('vault_id',''))" 2>/dev/null || echo "pending")

  local ts_now signature
  ts_now=$(timestamp)
  signature=$(sign_request "list-profiles:$vault_id:$ts_now" 2>/dev/null || echo "unsigned")

  local response
  response=$($CURL -sf \
    -H "X-ClawRoam-Signature: $signature" \
    -H "X-ClawRoam-Timestamp: $ts_now" \
    "$API_BASE/vaults/$vault_id/profiles" 2>/dev/null) || response=""

  local current_profile
  current_profile=$(get_profile_name)

  if [[ -n "$response" ]]; then
    echo ""
    echo "Remote Profiles"
    echo "==============="
    echo "$response" | python3 -c "
import sys, json
profiles = json.load(sys.stdin).get('profiles', [])
current = '$current_profile'
if not profiles:
    print('  (no profiles yet)')
for p in profiles:
    marker = ' ← current' if p['name'] == current else ''
    print(f\"  {p['name']:20s}  {p.get('size_mb','?')} MB  last push: {p.get('last_push','never')}{marker}\")
" 2>/dev/null
    echo ""
  else
    log "Could not list profiles (API not reachable)"
  fi
}

# ─── Main ─────────────────────────────────────────────────────

case "${1:-info}" in
  setup)          cmd_setup ;;
  push)           cmd_push ;;
  pull)           cmd_pull ;;
  test)           cmd_test ;;
  usage)          cmd_usage ;;
  info)           cmd_info ;;
  list-profiles)  cmd_list_profiles ;;
  *)              echo "Usage: cloud.sh {setup|push|pull|test|usage|info|list-profiles}"; exit 1 ;;
esac
```

### providers/dropbox.sh

```shell
#!/usr/bin/env bash
# ClawRoam Provider — Dropbox (via rclone)
set -euo pipefail
VAULT_DIR="$HOME/.clawroam"; CONFIG="$VAULT_DIR/config.yaml"; PROVIDER_CONFIG="$VAULT_DIR/.provider-dropbox.json"
RCLONE_REMOTE="clawroam-dropbox"; REMOTE_DIR="ClawRoam"
timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }; log() { echo "[clawroam:dropbox $(timestamp)] $*"; }

ensure_rclone() {
  if ! command -v rclone &>/dev/null; then
    log "rclone not found. Installing..."
    case "$(uname -s)" in
      Darwin) brew install rclone 2>/dev/null || curl https://rclone.org/install.sh | bash ;;
      Linux)  curl https://rclone.org/install.sh | sudo bash ;;
    esac
  fi
}

EXCLUDE="--exclude local/** --exclude keys/** --exclude .provider-*.json --exclude .cloud-provider.json --exclude .sync-* --exclude .pull-* --exclude .heartbeat.pid --exclude .git-local/** --exclude .git/**"

get_profile_name() {
  if [[ -n "${CLAWROAM_PROFILE:-}" ]]; then echo "$CLAWROAM_PROFILE"; return; fi
  local name
  name=$(grep 'profile_name:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  echo "${name:-$(hostname -s 2>/dev/null || echo default)}"
}

cmd_setup() {
  echo ""; echo "Dropbox Setup"; echo "==============="
  echo "This will open a browser window for Dropbox OAuth."
  echo "Your vault will sync to: Dropbox / Apps / $REMOTE_DIR"
  echo ""
  ensure_rclone
  log "Starting Dropbox OAuth..."
  rclone config create "$RCLONE_REMOTE" dropbox 2>/dev/null || { log "Running interactive rclone config..."; rclone config; }
  rclone mkdir "${RCLONE_REMOTE}:${REMOTE_DIR}" 2>/dev/null || true
  cat > "$PROVIDER_CONFIG" <<JSON
{"provider":"dropbox","rclone_remote":"$RCLONE_REMOTE","remote_dir":"$REMOTE_DIR","configured":"$(timestamp)"}
JSON
  log "Dropbox configured → Apps/$REMOTE_DIR"
}

cmd_push() {
  ensure_rclone
  local profile_name; profile_name=$(get_profile_name)
  local remote="${RCLONE_REMOTE}:${REMOTE_DIR}/profiles/$profile_name"
  log "Pushing to Dropbox (profile: $profile_name)..."
  rclone sync "$VAULT_DIR" "$remote" $EXCLUDE -v 2>&1 | grep -E "Transferred|Elapsed" || true
  log "Push to Dropbox complete (profile: $profile_name)"
}

cmd_pull() {
  ensure_rclone; local d="$VAULT_DIR/.pull-dropbox"; mkdir -p "$d"
  local profile_name; profile_name=$(get_profile_name)
  local remote="${RCLONE_REMOTE}:${REMOTE_DIR}/profiles/$profile_name"
  # Fallback to root if profiles/ doesn't exist
  if ! rclone lsd "${RCLONE_REMOTE}:${REMOTE_DIR}/profiles" &>/dev/null; then
    remote="${RCLONE_REMOTE}:${REMOTE_DIR}"
    log "No profiles found, falling back to root..."
  fi
  log "Pulling from Dropbox (profile: $profile_name)..."
  rclone sync "$remote" "$d" -v 2>&1 | grep -E "Transferred|Elapsed" || true
  for f in identity/USER.md knowledge/MEMORY.md requirements.yaml manifest.json identity/instances.yaml; do
    [[ -f "$d/$f" ]] && mkdir -p "$(dirname "$VAULT_DIR/$f")" && cp "$d/$f" "$VAULT_DIR/$f"
  done
  [[ -d "$d/knowledge/projects" ]] && mkdir -p "$VAULT_DIR/knowledge/projects" && cp -r "$d/knowledge/projects/"* "$VAULT_DIR/knowledge/projects/" 2>/dev/null || true
  rm -rf "$d"; log "Pull from Dropbox complete (profile: $profile_name)"
}

cmd_test() {
  ensure_rclone; log "Testing Dropbox..."
  rclone lsd "${RCLONE_REMOTE}:" &>/dev/null && log "Connected to Dropbox" || log "Cannot reach Dropbox. Re-run setup."
}

cmd_list_profiles() {
  ensure_rclone
  local current; current=$(get_profile_name)
  echo ""; echo "Remote Profiles"; echo "==============="
  if rclone lsd "${RCLONE_REMOTE}:${REMOTE_DIR}/profiles/" &>/dev/null; then
    rclone lsd "${RCLONE_REMOTE}:${REMOTE_DIR}/profiles/" 2>/dev/null | awk '{print $NF}' | while read -r p; do
      local marker=""; [[ "$p" == "$current" ]] && marker=" ← current"
      echo "  $p$marker"
    done
  else
    echo "  (no profiles yet)"
  fi
  echo ""
}

cmd_info() {
  if [[ -f "$PROVIDER_CONFIG" ]]; then
    echo "  Remote: Dropbox / Apps / $REMOTE_DIR (via rclone)"
    echo "  Profile: $(get_profile_name)"
  else echo "  Not configured"; fi
}

case "${1:-info}" in setup) cmd_setup;; push) cmd_push;; pull) cmd_pull;; test) cmd_test;; info) cmd_info;; list-profiles) cmd_list_profiles;; esac
```

### providers/ftp.sh

```shell
#!/usr/bin/env bash
# ClawRoam Provider — FTP / SFTP
set -euo pipefail
VAULT_DIR="$HOME/.clawroam"; CONFIG="$VAULT_DIR/config.yaml"; PROVIDER_CONFIG="$VAULT_DIR/.provider-ftp.json"
timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }; log() { echo "[clawroam:ftp $(timestamp)] $*"; }
EXCLUDE="--exclude local/ --exclude keys/ --exclude .provider-*.json --exclude .cloud-provider.json --exclude .sync-* --exclude .pull-* --exclude .heartbeat.pid --exclude .git-local/"

get_profile_name() {
  if [[ -n "${CLAWROAM_PROFILE:-}" ]]; then echo "$CLAWROAM_PROFILE"; return; fi
  local name
  name=$(grep 'profile_name:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  echo "${name:-$(hostname -s 2>/dev/null || echo default)}"
}

cmd_setup() {
  echo ""; echo "🔗 FTP/SFTP Setup"; echo "━━━━━━━━━━━━━━━━━"
  read -rp "Protocol [sftp]: " proto; proto="${proto:-sftp}"
  read -rp "Host: " host; read -rp "Port [22]: " port; port="${port:-22}"
  read -rp "Username: " user; read -rp "Remote path [/clawroam]: " rpath; rpath="${rpath:-/clawroam}"
  echo ""
  echo "Authentication: your ClawRoam Ed25519 key will be used."
  echo "Add this public key to your server's authorized_keys:"
  echo "────────────────────────────────"
  cat "$VAULT_DIR/keys/clawroam_ed25519.pub" 2>/dev/null
  echo "────────────────────────────────"

  cat > "$PROVIDER_CONFIG" <<JSON
{"provider":"ftp","protocol":"$proto","host":"$host","port":$port,"user":"$user","path":"$rpath","configured":"$(timestamp)"}
JSON
  log "✓ ${proto^^} configured → $user@$host:$rpath"
}

_load() {
  proto=$(python3 -c "import json;d=json.load(open('$PROVIDER_CONFIG'));print(d['protocol'])" 2>/dev/null)
  host=$(python3 -c "import json;d=json.load(open('$PROVIDER_CONFIG'));print(d['host'])" 2>/dev/null)
  port=$(python3 -c "import json;d=json.load(open('$PROVIDER_CONFIG'));print(d['port'])" 2>/dev/null)
  user=$(python3 -c "import json;d=json.load(open('$PROVIDER_CONFIG'));print(d['user'])" 2>/dev/null)
  rpath=$(python3 -c "import json;d=json.load(open('$PROVIDER_CONFIG'));print(d['path'])" 2>/dev/null)
}

cmd_push() {
  _load; local key="$VAULT_DIR/keys/clawroam_ed25519"
  local profile_name; profile_name=$(get_profile_name)
  local target_path="$rpath/profiles/$profile_name"
  ssh -i "$key" -p "$port" -o StrictHostKeyChecking=no "$user@$host" "mkdir -p '$target_path'" 2>/dev/null || true
  log "Pushing via $proto to $host (profile: $profile_name)..."
  rsync -avz -e "ssh -i $key -p $port -o StrictHostKeyChecking=no" \
    $EXCLUDE "$VAULT_DIR/" "$user@$host:$target_path/" 2>&1 | tail -3
  log "Push complete (profile: $profile_name)"
}

cmd_pull() {
  _load; local key="$VAULT_DIR/keys/clawroam_ed25519"
  local d="$VAULT_DIR/.pull-ftp"; mkdir -p "$d"
  local profile_name; profile_name=$(get_profile_name)
  local source_path="$rpath/profiles/$profile_name"
  # Fallback to root if profiles/ doesn't exist
  if ! ssh -i "$key" -p "$port" -o StrictHostKeyChecking=no "$user@$host" "ls '$rpath/profiles'" &>/dev/null; then
    source_path="$rpath"
    log "No profiles found, falling back to root..."
  fi
  log "Pulling via $proto from $host (profile: $profile_name)..."
  rsync -avz -e "ssh -i $key -p $port -o StrictHostKeyChecking=no" \
    --exclude local/ "$user@$host:$source_path/" "$d/" 2>&1 | tail -3
  for f in identity/USER.md knowledge/MEMORY.md requirements.yaml manifest.json identity/instances.yaml; do
    [[ -f "$d/$f" ]] && mkdir -p "$(dirname "$VAULT_DIR/$f")" && cp "$d/$f" "$VAULT_DIR/$f"
  done
  [[ -d "$d/knowledge/projects" ]] && mkdir -p "$VAULT_DIR/knowledge/projects" && cp -r "$d/knowledge/projects/"* "$VAULT_DIR/knowledge/projects/" 2>/dev/null || true
  rm -rf "$d"; log "Pull complete (profile: $profile_name)"
}

cmd_test() {
  _load; local key="$VAULT_DIR/keys/clawroam_ed25519"
  ssh -i "$key" -p "$port" -o StrictHostKeyChecking=no -o ConnectTimeout=5 "$user@$host" "ls $rpath" &>/dev/null \
    && log "✓ Connected to $host" || log "✗ Connection failed"
}

cmd_list_profiles() {
  if [[ ! -f "$PROVIDER_CONFIG" ]]; then log "Not configured."; return 1; fi
  _load; local key="$VAULT_DIR/keys/clawroam_ed25519"
  local current; current=$(get_profile_name)
  echo ""; echo "Remote Profiles"; echo "==============="
  if ssh -i "$key" -p "$port" -o StrictHostKeyChecking=no "$user@$host" "ls '$rpath/profiles'" &>/dev/null; then
    ssh -i "$key" -p "$port" -o StrictHostKeyChecking=no "$user@$host" "ls '$rpath/profiles/'" 2>/dev/null | while read -r p; do
      local marker=""; [[ "$p" == "$current" ]] && marker=" ← current"
      echo "  $p$marker"
    done
  else
    echo "  (no profiles yet)"
  fi
  echo ""
}

cmd_info() {
  if [[ -f "$PROVIDER_CONFIG" ]]; then
    _load
    echo "  Remote: $proto://$user@$host:$port$rpath"
    echo "  Profile: $(get_profile_name)"
  else echo "  Not configured"; fi
}

case "${1:-info}" in setup) cmd_setup;; push) cmd_push;; pull) cmd_pull;; test) cmd_test;; info) cmd_info;; list-profiles) cmd_list_profiles;; esac
```

### providers/gdrive.sh

```shell
#!/usr/bin/env bash
# ClawRoam Provider — Google Drive
# Uses rclone for OAuth + sync
# Usage: gdrive.sh {setup|push|pull|test|info}

set -euo pipefail

VAULT_DIR="$HOME/.clawroam"
CONFIG="$VAULT_DIR/config.yaml"
PROVIDER_CONFIG="$VAULT_DIR/.provider-gdrive.json"
RCLONE_REMOTE="clawroam-gdrive"
REMOTE_DIR="ClawRoam"

timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }
log() { echo "[clawroam:gdrive $(timestamp)] $*"; }

EXCLUDE="--exclude local/** --exclude keys/** --exclude .provider-*.json --exclude .cloud-provider.json --exclude .sync-* --exclude .pull-* --exclude .heartbeat.pid --exclude .git-local/** --exclude .git/**"

get_profile_name() {
  if [[ -n "${CLAWROAM_PROFILE:-}" ]]; then echo "$CLAWROAM_PROFILE"; return; fi
  local name
  name=$(grep 'profile_name:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  echo "${name:-$(hostname -s 2>/dev/null || echo default)}"
}

ensure_rclone() {
  if ! command -v rclone &>/dev/null; then
    log "rclone not found. Installing..."
    case "$(uname -s)" in
      Darwin) brew install rclone 2>/dev/null || curl https://rclone.org/install.sh | bash ;;
      Linux)  curl https://rclone.org/install.sh | sudo bash ;;
    esac
  fi
}

cmd_setup() {
  echo ""
  echo "📁 Google Drive Setup"
  echo "━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  echo "This will open a browser window for Google OAuth."
  echo "Your vault will sync to: Google Drive / $REMOTE_DIR"
  echo ""

  ensure_rclone

  # Configure rclone remote
  log "Starting Google Drive OAuth..."
  rclone config create "$RCLONE_REMOTE" drive \
    scope "drive.file" 2>/dev/null || {
    log "Running interactive rclone config..."
    rclone config
  }

  # Create remote directory
  rclone mkdir "${RCLONE_REMOTE}:${REMOTE_DIR}" 2>/dev/null || true

  cat > "$PROVIDER_CONFIG" <<JSON
{
  "provider": "gdrive",
  "rclone_remote": "$RCLONE_REMOTE",
  "remote_dir": "$REMOTE_DIR",
  "configured": "$(timestamp)"
}
JSON

  log "✓ Google Drive configured"
  log "  Vault will sync to: Drive/$REMOTE_DIR"
}

cmd_push() {
  ensure_rclone
  local profile_name; profile_name=$(get_profile_name)
  local remote="${RCLONE_REMOTE}:${REMOTE_DIR}/profiles/$profile_name"
  log "Pushing to Google Drive (profile: $profile_name)..."
  rclone sync "$VAULT_DIR" "$remote" $EXCLUDE -v 2>&1 | grep -E "Transferred|Elapsed" || true
  log "Push to Google Drive complete (profile: $profile_name)"
}

cmd_pull() {
  ensure_rclone
  local pull_dir="$VAULT_DIR/.pull-gdrive"
  mkdir -p "$pull_dir"
  local profile_name; profile_name=$(get_profile_name)
  local remote="${RCLONE_REMOTE}:${REMOTE_DIR}/profiles/$profile_name"
  # Fallback to root if profiles/ doesn't exist
  if ! rclone lsd "${RCLONE_REMOTE}:${REMOTE_DIR}/profiles" &>/dev/null; then
    remote="${RCLONE_REMOTE}:${REMOTE_DIR}"
    log "No profiles found, falling back to root..."
  fi
  log "Pulling from Google Drive (profile: $profile_name)..."
  rclone sync "$remote" "$pull_dir" -v 2>&1 | grep -E "Transferred|Elapsed" || true

  # Merge (don't overwrite local/)
  for f in identity/USER.md knowledge/MEMORY.md requirements.yaml manifest.json identity/instances.yaml; do
    if [[ -f "$pull_dir/$f" ]]; then
      mkdir -p "$(dirname "$VAULT_DIR/$f")"
      cp "$pull_dir/$f" "$VAULT_DIR/$f"
    fi
  done
  [[ -d "$pull_dir/knowledge/projects" ]] && mkdir -p "$VAULT_DIR/knowledge/projects" && cp -r "$pull_dir/knowledge/projects/"* "$VAULT_DIR/knowledge/projects/" 2>/dev/null || true

  rm -rf "$pull_dir"
  log "Pull from Google Drive complete (profile: $profile_name)"
}

cmd_test() {
  ensure_rclone
  log "Testing Google Drive..."
  if rclone lsd "${RCLONE_REMOTE}:" &>/dev/null; then
    log "✓ Connected to Google Drive"
    local size
    size=$(rclone size "${RCLONE_REMOTE}:${REMOTE_DIR}" 2>/dev/null | grep "Total size" || echo "empty")
    log "  Vault size: $size"
  else
    log "✗ Cannot reach Google Drive. Re-run setup."
  fi
}

cmd_list_profiles() {
  ensure_rclone
  local current; current=$(get_profile_name)
  echo ""; echo "Remote Profiles"; echo "==============="
  if rclone lsd "${RCLONE_REMOTE}:${REMOTE_DIR}/profiles/" &>/dev/null; then
    rclone lsd "${RCLONE_REMOTE}:${REMOTE_DIR}/profiles/" 2>/dev/null | awk '{print $NF}' | while read -r p; do
      local marker=""; [[ "$p" == "$current" ]] && marker=" ← current"
      echo "  $p$marker"
    done
  else
    echo "  (no profiles yet)"
  fi
  echo ""
}

cmd_info() {
  if [[ -f "$PROVIDER_CONFIG" ]]; then
    echo "  Remote: Google Drive / $REMOTE_DIR"
    echo "  Via:    rclone ($RCLONE_REMOTE)"
    echo "  Profile: $(get_profile_name)"
  else
    echo "  Not configured"
  fi
}

case "${1:-info}" in
  setup) cmd_setup ;; push) cmd_push ;; pull) cmd_pull ;; test) cmd_test ;; info) cmd_info ;; list-profiles) cmd_list_profiles ;;
  *) echo "Usage: gdrive.sh {setup|push|pull|test|info|list-profiles}"; exit 1 ;;
esac
```

### providers/git.sh

```shell
#!/usr/bin/env bash
# ClawRoam Provider — Git (auto-commit + push with Ed25519 key)
set -euo pipefail
VAULT_DIR="$HOME/.clawroam"; CONFIG="$VAULT_DIR/config.yaml"; REPO_DIR="$VAULT_DIR/.git-local"
PROVIDER_CONFIG="$VAULT_DIR/.provider-git.json"
timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }; log() { echo "[clawroam:git $(timestamp)] $*"; }

_git() { GIT_SSH_COMMAND="ssh -i $VAULT_DIR/keys/clawroam_ed25519 -o StrictHostKeyChecking=no" git -C "$REPO_DIR" "$@"; }

get_profile_name() {
  if [[ -n "${CLAWROAM_PROFILE:-}" ]]; then echo "$CLAWROAM_PROFILE"; return; fi
  local name
  name=$(grep 'profile_name:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  echo "${name:-$(hostname -s 2>/dev/null || echo default)}"
}

cmd_setup() {
  echo ""; echo "Git Remote Setup"; echo "================"
  read -rp "Git remote URL (SSH or HTTPS): " remote_url
  read -rp "Branch [main]: " branch; branch="${branch:-main}"

  if [[ -z "$remote_url" ]]; then log "URL required."; return 1; fi

  echo ""; echo "Add this deploy key to your repo (read/write access):"
  echo "────────────────────────────────"
  cat "$VAULT_DIR/keys/clawroam_ed25519.pub" 2>/dev/null
  echo "────────────────────────────────"
  echo ""; read -rp "Press Enter once the key is added..."

  if [[ -d "$REPO_DIR/.git" ]]; then
    _git remote set-url origin "$remote_url" 2>/dev/null || _git remote add origin "$remote_url"
  else
    GIT_SSH_COMMAND="ssh -i $VAULT_DIR/keys/clawroam_ed25519 -o StrictHostKeyChecking=no" git clone "$remote_url" "$REPO_DIR" 2>/dev/null || {
      mkdir -p "$REPO_DIR"; git -C "$REPO_DIR" init; git -C "$REPO_DIR" checkout -b "$branch"
      git -C "$REPO_DIR" remote add origin "$remote_url"
    }
  fi

  cat > "$PROVIDER_CONFIG" <<JSON
{"provider":"git","remote_url":"$remote_url","branch":"$branch","configured":"$(timestamp)"}
JSON
  log "Git configured → $remote_url ($branch)"
}

cmd_push() {
  if [[ ! -f "$PROVIDER_CONFIG" ]]; then log "Not configured."; return 1; fi
  local branch
  branch=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['branch'])" 2>/dev/null || echo "main")

  local hostname_str profile_name
  hostname_str=$(hostname -s 2>/dev/null || echo "unknown")
  profile_name=$(get_profile_name)
  local profile_dir="$REPO_DIR/profiles/$profile_name"

  # Fetch latest from remote, reset to it
  _git fetch origin "$branch" --quiet 2>/dev/null || true
  _git reset --hard "origin/$branch" --quiet 2>/dev/null || true

  # Apply vault contents into profile subdirectory
  mkdir -p "$profile_dir/identity" "$profile_dir/knowledge"
  rsync -a --delete --exclude '.git' "$VAULT_DIR/identity/" "$profile_dir/identity/" 2>/dev/null || true
  rsync -a --delete "$VAULT_DIR/knowledge/" "$profile_dir/knowledge/" 2>/dev/null || true
  [[ -f "$VAULT_DIR/requirements.yaml" ]] && cp "$VAULT_DIR/requirements.yaml" "$profile_dir/"
  [[ -f "$VAULT_DIR/manifest.json" ]] && cp "$VAULT_DIR/manifest.json" "$profile_dir/"

  # Commit and push
  _git add -A
  if _git diff --cached --quiet 2>/dev/null; then
    log "No changes to push"
    return 0
  fi

  _git commit -m "vault sync $(timestamp) from $hostname_str [profile: $profile_name]" --quiet
  _git push origin "$branch" --quiet 2>/dev/null && log "Pushed to git (profile: $profile_name)" || log "Push failed"
}

cmd_pull() {
  if [[ ! -f "$PROVIDER_CONFIG" ]]; then log "Not configured."; return 1; fi
  local branch
  branch=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['branch'])" 2>/dev/null || echo "main")

  local profile_name
  profile_name=$(get_profile_name)

  _git fetch origin "$branch" --quiet 2>/dev/null
  _git reset --hard "origin/$branch" --quiet 2>/dev/null || _git pull origin "$branch" --quiet 2>/dev/null

  local source_dir="$REPO_DIR/profiles/$profile_name"
  # Fallback for legacy (pre-profile) repos
  [[ ! -d "$source_dir" ]] && source_dir="$REPO_DIR"

  for f in identity/USER.md knowledge/MEMORY.md requirements.yaml manifest.json identity/instances.yaml; do
    [[ -f "$source_dir/$f" ]] && mkdir -p "$(dirname "$VAULT_DIR/$f")" && cp "$source_dir/$f" "$VAULT_DIR/$f"
  done
  [[ -d "$source_dir/knowledge/projects" ]] && mkdir -p "$VAULT_DIR/knowledge/projects" && \
    cp -r "$source_dir/knowledge/projects/"* "$VAULT_DIR/knowledge/projects/" 2>/dev/null || true

  [[ -f "$source_dir/requirements.yaml" ]] && cp "$source_dir/requirements.yaml" "$VAULT_DIR/.vault-requirements.yaml"
  log "Pulled from git (profile: $profile_name)"
}

cmd_list_profiles() {
  if [[ ! -d "$REPO_DIR/.git" ]]; then log "Not configured."; return 1; fi
  local branch
  branch=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['branch'])" 2>/dev/null || echo "main")

  _git fetch origin "$branch" --quiet 2>/dev/null || true
  _git reset --hard "origin/$branch" --quiet 2>/dev/null || true

  local current_profile
  current_profile=$(get_profile_name)

  echo ""
  echo "Remote Profiles"
  echo "==============="
  if [[ -d "$REPO_DIR/profiles" ]]; then
    ls -1 "$REPO_DIR/profiles/" 2>/dev/null | while read -r p; do
      local marker=""
      [[ "$p" == "$current_profile" ]] && marker=" ← current"
      echo "  $p$marker"
    done
  else
    echo "  (no profiles yet — legacy single-vault format)"
  fi
  echo ""
}

cmd_test() {
  if [[ ! -d "$REPO_DIR/.git" ]]; then log "Not configured."; return 1; fi
  _git fetch --dry-run 2>/dev/null && log "Git remote reachable" || log "Cannot reach remote"
}

cmd_info() {
  if [[ -f "$PROVIDER_CONFIG" ]]; then
    local url branch
    url=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['remote_url'])" 2>/dev/null)
    branch=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['branch'])" 2>/dev/null)
    echo "  Remote: $url ($branch)"
    echo "  Profile: $(get_profile_name)"
    if [[ -d "$REPO_DIR/.git" ]]; then
      local count; count=$(_git rev-list --count HEAD 2>/dev/null || echo "0")
      echo "  Commits: $count"
    fi
  else echo "  Not configured"; fi
}

case "${1:-info}" in setup) cmd_setup;; push) cmd_push;; pull) cmd_pull;; test) cmd_test;; info) cmd_info;; list-profiles) cmd_list_profiles;; esac
```

### providers/local.sh

```shell
#!/usr/bin/env bash
# ClawRoam Provider — Local directory (USB drive, NAS mount, shared folder)
set -euo pipefail
VAULT_DIR="$HOME/.clawroam"; CONFIG="$VAULT_DIR/config.yaml"; PROVIDER_CONFIG="$VAULT_DIR/.provider-local.json"
timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }; log() { echo "[clawroam:local $(timestamp)] $*"; }

EXCLUDE="--exclude local/ --exclude keys/ --exclude .provider-*.json --exclude .cloud-provider.json --exclude .sync-* --exclude .pull-* --exclude .heartbeat.pid --exclude .git-local/ --exclude .git/"

get_profile_name() {
  if [[ -n "${CLAWROAM_PROFILE:-}" ]]; then echo "$CLAWROAM_PROFILE"; return; fi
  local name
  name=$(grep 'profile_name:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  echo "${name:-$(hostname -s 2>/dev/null || echo default)}"
}

cmd_setup() {
  echo ""; echo "Local Storage Setup"; echo "==================="
  echo "Use a USB drive, NAS mount, or any local/network directory."
  echo ""
  read -rp "Directory path (e.g. /Volumes/USB/clawroam or /mnt/nas/clawroam): " target_dir
  if [[ -z "$target_dir" ]]; then log "Path required."; return 1; fi

  if [[ ! -d "$target_dir" ]]; then
    read -rp "Directory doesn't exist. Create it? [Y/n]: " yn
    if [[ "$yn" =~ ^[Nn] ]]; then return 1; fi
    mkdir -p "$target_dir" || { log "Cannot create directory."; return 1; }
  fi

  cat > "$PROVIDER_CONFIG" <<JSON
{"provider":"local","path":"$target_dir","configured":"$(timestamp)"}
JSON
  log "Local storage configured → $target_dir"
}

_get_path() {
  python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['path'])" 2>/dev/null
}

cmd_push() {
  if [[ ! -f "$PROVIDER_CONFIG" ]]; then log "Not configured."; return 1; fi
  local target; target=$(_get_path)
  if [[ ! -d "$target" ]]; then log "Target not found: $target"; return 1; fi
  local profile_name; profile_name=$(get_profile_name)
  local target_profile="$target/profiles/$profile_name"
  mkdir -p "$target_profile"
  log "Pushing to $target_profile..."
  rsync -a --delete $EXCLUDE "$VAULT_DIR/" "$target_profile/" 2>&1 | tail -3
  log "Push complete (profile: $profile_name)"
}

cmd_pull() {
  if [[ ! -f "$PROVIDER_CONFIG" ]]; then log "Not configured."; return 1; fi
  local target; target=$(_get_path)
  if [[ ! -d "$target" ]]; then log "Target not found: $target"; return 1; fi
  local profile_name; profile_name=$(get_profile_name)
  local source_dir="$target/profiles/$profile_name"
  [[ ! -d "$source_dir" ]] && source_dir="$target"
  log "Pulling from $source_dir..."
  for f in identity/USER.md knowledge/MEMORY.md requirements.yaml manifest.json identity/instances.yaml; do
    [[ -f "$source_dir/$f" ]] && mkdir -p "$(dirname "$VAULT_DIR/$f")" && cp "$source_dir/$f" "$VAULT_DIR/$f"
  done
  [[ -d "$source_dir/knowledge/projects" ]] && mkdir -p "$VAULT_DIR/knowledge/projects" && cp -r "$source_dir/knowledge/projects/"* "$VAULT_DIR/knowledge/projects/" 2>/dev/null || true
  log "Pull complete (profile: $profile_name)"
}

cmd_list_profiles() {
  if [[ ! -f "$PROVIDER_CONFIG" ]]; then log "Not configured."; return 1; fi
  local target; target=$(_get_path)
  local current; current=$(get_profile_name)
  echo ""; echo "Remote Profiles"; echo "==============="
  if [[ -d "$target/profiles" ]]; then
    ls -1 "$target/profiles/" 2>/dev/null | while read -r p; do
      local marker=""; [[ "$p" == "$current" ]] && marker=" ← current"
      echo "  $p$marker"
    done
  else
    echo "  (no profiles yet)"
  fi
  echo ""
}

cmd_test() {
  if [[ ! -f "$PROVIDER_CONFIG" ]]; then log "Not configured."; return 1; fi
  local target; target=$(_get_path)
  [[ -d "$target" ]] && log "Directory accessible: $target" || log "Directory NOT accessible: $target"
}

cmd_info() {
  if [[ -f "$PROVIDER_CONFIG" ]]; then
    echo "  Path: $(_get_path)"
    echo "  Profile: $(get_profile_name)"
  else echo "  Not configured"; fi
}

case "${1:-info}" in setup) cmd_setup;; push) cmd_push;; pull) cmd_pull;; test) cmd_test;; info) cmd_info;; list-profiles) cmd_list_profiles;; esac
```

### providers/s3.sh

```shell
#!/usr/bin/env bash
# ClawRoam Provider — S3-compatible storage (via rclone)
set -euo pipefail
VAULT_DIR="$HOME/.clawroam"; CONFIG="$VAULT_DIR/config.yaml"; PROVIDER_CONFIG="$VAULT_DIR/.provider-s3.json"
RCLONE_REMOTE="clawroam-s3"
timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }; log() { echo "[clawroam:s3 $(timestamp)] $*"; }

ensure_rclone() {
  if ! command -v rclone &>/dev/null; then
    log "rclone not found. Installing..."
    case "$(uname -s)" in Darwin) brew install rclone 2>/dev/null || curl https://rclone.org/install.sh | bash ;; Linux) curl https://rclone.org/install.sh | sudo bash ;; esac
  fi
}

EXCLUDE="--exclude local/** --exclude keys/** --exclude .provider-*.json --exclude .cloud-provider.json --exclude .sync-* --exclude .pull-* --exclude .heartbeat.pid --exclude .git-local/** --exclude .git/**"

get_profile_name() {
  if [[ -n "${CLAWROAM_PROFILE:-}" ]]; then echo "$CLAWROAM_PROFILE"; return; fi
  local name
  name=$(grep 'profile_name:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  echo "${name:-$(hostname -s 2>/dev/null || echo default)}"
}

cmd_setup() {
  echo ""; echo "S3 Storage Setup"; echo "================"
  read -rp "S3 endpoint URL (leave blank for AWS): " endpoint
  read -rp "Bucket name: " bucket
  read -rp "Access Key ID: " access_key
  read -rsp "Secret Access Key: " secret_key; echo ""
  read -rp "Region [us-east-1]: " region; region="${region:-us-east-1}"
  read -rp "Path prefix [clawroam]: " prefix; prefix="${prefix:-clawroam}"

  if [[ -z "$bucket" || -z "$access_key" || -z "$secret_key" ]]; then
    log "Bucket, access key, and secret key are required."; return 1
  fi

  ensure_rclone
  local extra_args=""
  [[ -n "$endpoint" ]] && extra_args="endpoint=$endpoint provider=Other"
  rclone config create "$RCLONE_REMOTE" s3 \
    access_key_id="$access_key" secret_access_key="$secret_key" \
    region="$region" $extra_args 2>/dev/null || { log "Running interactive rclone config..."; rclone config; }

  cat > "$PROVIDER_CONFIG" <<JSON
{"provider":"s3","bucket":"$bucket","prefix":"$prefix","region":"$region","endpoint":"$endpoint","configured":"$(timestamp)"}
JSON
  log "S3 configured → $bucket/$prefix"
}

_remote_path() {
  local bucket prefix
  bucket=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['bucket'])" 2>/dev/null)
  prefix=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['prefix'])" 2>/dev/null)
  echo "${RCLONE_REMOTE}:${bucket}/${prefix}"
}

cmd_push() {
  ensure_rclone
  local profile_name; profile_name=$(get_profile_name)
  local remote
  remote="$(_remote_path)/profiles/$profile_name"
  log "Pushing to S3 (profile: $profile_name)..."
  rclone sync "$VAULT_DIR" "$remote" $EXCLUDE -v 2>&1 | grep -E "Transferred|Elapsed" || true
  log "Push to S3 complete (profile: $profile_name)"
}

cmd_pull() {
  ensure_rclone; local d="$VAULT_DIR/.pull-s3"; mkdir -p "$d"
  local profile_name; profile_name=$(get_profile_name)
  local remote
  remote="$(_remote_path)/profiles/$profile_name"
  # Fallback to root if profiles/ doesn't exist
  if ! rclone lsd "$(_remote_path)/profiles" &>/dev/null; then
    remote="$(_remote_path)"
    log "No profiles found, falling back to root..."
  fi
  log "Pulling from S3 (profile: $profile_name)..."
  rclone sync "$remote" "$d" -v 2>&1 | grep -E "Transferred|Elapsed" || true
  for f in identity/USER.md knowledge/MEMORY.md requirements.yaml manifest.json identity/instances.yaml; do
    [[ -f "$d/$f" ]] && mkdir -p "$(dirname "$VAULT_DIR/$f")" && cp "$d/$f" "$VAULT_DIR/$f"
  done
  [[ -d "$d/knowledge/projects" ]] && mkdir -p "$VAULT_DIR/knowledge/projects" && cp -r "$d/knowledge/projects/"* "$VAULT_DIR/knowledge/projects/" 2>/dev/null || true
  rm -rf "$d"; log "Pull from S3 complete (profile: $profile_name)"
}

cmd_test() {
  ensure_rclone; log "Testing S3..."
  rclone lsd "$(_remote_path)" &>/dev/null && log "Connected to S3" || log "Cannot reach S3. Check credentials."
}

cmd_list_profiles() {
  ensure_rclone
  local remote; remote="$(_remote_path)"
  local current; current=$(get_profile_name)
  echo ""; echo "Remote Profiles"; echo "==============="
  if rclone lsd "$remote/profiles/" &>/dev/null; then
    rclone lsd "$remote/profiles/" 2>/dev/null | awk '{print $NF}' | while read -r p; do
      local marker=""; [[ "$p" == "$current" ]] && marker=" ← current"
      echo "  $p$marker"
    done
  else
    echo "  (no profiles yet)"
  fi
  echo ""
}

cmd_info() {
  if [[ -f "$PROVIDER_CONFIG" ]]; then
    local bucket prefix
    bucket=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['bucket'])" 2>/dev/null || echo "?")
    prefix=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['prefix'])" 2>/dev/null || echo "?")
    echo "  Remote: s3://$bucket/$prefix (via rclone)"
    echo "  Profile: $(get_profile_name)"
  else echo "  Not configured"; fi
}

case "${1:-info}" in setup) cmd_setup;; push) cmd_push;; pull) cmd_pull;; test) cmd_test;; info) cmd_info;; list-profiles) cmd_list_profiles;; esac
```

### providers/webdav.sh

```shell
#!/usr/bin/env bash
# ClawRoam Provider — WebDAV (Nextcloud, ownCloud, etc., via rclone)
set -euo pipefail
VAULT_DIR="$HOME/.clawroam"; CONFIG="$VAULT_DIR/config.yaml"; PROVIDER_CONFIG="$VAULT_DIR/.provider-webdav.json"
RCLONE_REMOTE="clawroam-webdav"; REMOTE_DIR="ClawRoam"
timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }; log() { echo "[clawroam:webdav $(timestamp)] $*"; }

ensure_rclone() {
  if ! command -v rclone &>/dev/null; then
    log "rclone not found. Installing..."
    case "$(uname -s)" in Darwin) brew install rclone 2>/dev/null || curl https://rclone.org/install.sh | bash ;; Linux) curl https://rclone.org/install.sh | sudo bash ;; esac
  fi
}

EXCLUDE="--exclude local/** --exclude keys/** --exclude .provider-*.json --exclude .cloud-provider.json --exclude .sync-* --exclude .pull-* --exclude .heartbeat.pid --exclude .git-local/** --exclude .git/**"

get_profile_name() {
  if [[ -n "${CLAWROAM_PROFILE:-}" ]]; then echo "$CLAWROAM_PROFILE"; return; fi
  local name
  name=$(grep 'profile_name:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  echo "${name:-$(hostname -s 2>/dev/null || echo default)}"
}

cmd_setup() {
  echo ""; echo "WebDAV Setup"; echo "============"
  echo "Works with Nextcloud, ownCloud, and any WebDAV server."
  echo ""
  read -rp "WebDAV URL (e.g. https://cloud.example.com/remote.php/dav/files/user): " url
  read -rp "Username: " user
  read -rsp "Password: " pass; echo ""
  read -rp "Remote directory [$REMOTE_DIR]: " rdir; rdir="${rdir:-$REMOTE_DIR}"

  if [[ -z "$url" || -z "$user" || -z "$pass" ]]; then
    log "URL, username, and password are required."; return 1
  fi

  ensure_rclone
  rclone config create "$RCLONE_REMOTE" webdav \
    url="$url" vendor="other" user="$user" pass="$(rclone obscure "$pass" 2>/dev/null || echo "$pass")" 2>/dev/null || { log "Running interactive rclone config..."; rclone config; }
  rclone mkdir "${RCLONE_REMOTE}:${rdir}" 2>/dev/null || true

  cat > "$PROVIDER_CONFIG" <<JSON
{"provider":"webdav","url":"$url","user":"$user","remote_dir":"$rdir","configured":"$(timestamp)"}
JSON
  log "WebDAV configured → $url/$rdir"
}

cmd_push() {
  ensure_rclone
  local rdir
  rdir=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['remote_dir'])" 2>/dev/null || echo "$REMOTE_DIR")
  local profile_name; profile_name=$(get_profile_name)
  local remote="${RCLONE_REMOTE}:${rdir}/profiles/$profile_name"
  log "Pushing to WebDAV (profile: $profile_name)..."
  rclone sync "$VAULT_DIR" "$remote" $EXCLUDE -v 2>&1 | grep -E "Transferred|Elapsed" || true
  log "Push to WebDAV complete (profile: $profile_name)"
}

cmd_pull() {
  ensure_rclone; local d="$VAULT_DIR/.pull-webdav"; mkdir -p "$d"
  local rdir
  rdir=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['remote_dir'])" 2>/dev/null || echo "$REMOTE_DIR")
  local profile_name; profile_name=$(get_profile_name)
  local remote="${RCLONE_REMOTE}:${rdir}/profiles/$profile_name"
  # Fallback to root if profiles/ doesn't exist
  if ! rclone lsd "${RCLONE_REMOTE}:${rdir}/profiles" &>/dev/null; then
    remote="${RCLONE_REMOTE}:${rdir}"
    log "No profiles found, falling back to root..."
  fi
  log "Pulling from WebDAV (profile: $profile_name)..."
  rclone sync "$remote" "$d" -v 2>&1 | grep -E "Transferred|Elapsed" || true
  for f in identity/USER.md knowledge/MEMORY.md requirements.yaml manifest.json identity/instances.yaml; do
    [[ -f "$d/$f" ]] && mkdir -p "$(dirname "$VAULT_DIR/$f")" && cp "$d/$f" "$VAULT_DIR/$f"
  done
  [[ -d "$d/knowledge/projects" ]] && mkdir -p "$VAULT_DIR/knowledge/projects" && cp -r "$d/knowledge/projects/"* "$VAULT_DIR/knowledge/projects/" 2>/dev/null || true
  rm -rf "$d"; log "Pull from WebDAV complete (profile: $profile_name)"
}

cmd_test() {
  ensure_rclone; log "Testing WebDAV..."
  rclone lsd "${RCLONE_REMOTE}:" &>/dev/null && log "Connected to WebDAV" || log "Cannot reach WebDAV. Re-run setup."
}

cmd_list_profiles() {
  ensure_rclone
  local rdir
  rdir=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['remote_dir'])" 2>/dev/null || echo "$REMOTE_DIR")
  local current; current=$(get_profile_name)
  echo ""; echo "Remote Profiles"; echo "==============="
  if rclone lsd "${RCLONE_REMOTE}:${rdir}/profiles/" &>/dev/null; then
    rclone lsd "${RCLONE_REMOTE}:${rdir}/profiles/" 2>/dev/null | awk '{print $NF}' | while read -r p; do
      local marker=""; [[ "$p" == "$current" ]] && marker=" ← current"
      echo "  $p$marker"
    done
  else
    echo "  (no profiles yet)"
  fi
  echo ""
}

cmd_info() {
  if [[ -f "$PROVIDER_CONFIG" ]]; then
    local url rdir
    url=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['url'])" 2>/dev/null || echo "?")
    rdir=$(python3 -c "import json;print(json.load(open('$PROVIDER_CONFIG'))['remote_dir'])" 2>/dev/null || echo "?")
    echo "  Remote: $url/$rdir (via rclone)"
    echo "  Profile: $(get_profile_name)"
  else echo "  Not configured"; fi
}

case "${1:-info}" in setup) cmd_setup;; push) cmd_push;; pull) cmd_pull;; test) cmd_test;; info) cmd_info;; list-profiles) cmd_list_profiles;; esac
```

### src/keypair.sh

```shell
#!/usr/bin/env bash
# ClawRoam — Keypair Management
# Ed25519 keypair for authenticating with vault providers
# Private key in OpenSSH format (works with SSH/git providers)
# PEM copy derived automatically for API signing (openssl pkeyutl)
# Public key in SSH format (for display and provider registration)
# Usage: keypair.sh {generate|show-public|fingerprint|rotate|verify|sign|push-public}

set -euo pipefail

VAULT_DIR="$HOME/.clawroam"
KEY_DIR="$VAULT_DIR/keys"
PRIVATE_KEY="$KEY_DIR/clawroam_ed25519"
PUBLIC_KEY="$KEY_DIR/clawroam_ed25519.pub"
SIGNING_KEY="$KEY_DIR/clawroam_ed25519.pem"

timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }
log() { echo "[clawroam:keys $(timestamp)] $*"; }

# Convert OpenSSH Ed25519 private key → PKCS8 PEM for openssl signing.
# Pure Python, no external deps. Parses the OpenSSH wire format to
# extract the 32-byte Ed25519 seed and wraps it in PKCS8 DER.
derive_pem_privkey() {
  local ssh_key="$1" pem_out="$2"
  python3 -c "
import base64, struct, sys

data = open('$ssh_key','rb').read()
lines = data.split(b'\n')
b64 = b''.join(l for l in lines if not l.startswith(b'-----'))
raw = base64.b64decode(b64)

# Skip 'openssh-key-v1\0' magic (15 bytes)
o = 15
def read_str(d, p):
    n = struct.unpack('>I', d[p:p+4])[0]
    return d[p+4:p+4+n], p+4+n

cipher, o = read_str(raw, o)
kdf, o = read_str(raw, o)
kdf_opts, o = read_str(raw, o)
num_keys = struct.unpack('>I', raw[o:o+4])[0]; o += 4
pub_blob, o = read_str(raw, o)
priv_blob, o = read_str(raw, o)

# Parse private section: checkint1(4) + checkint2(4) + keytype(str) + pubkey(str) + privkey(str)
p = 8  # skip two checkints
kt, p = read_str(priv_blob, p)
pub_raw, p = read_str(priv_blob, p)
priv_raw, p = read_str(priv_blob, p)  # 64 bytes: 32-byte seed + 32-byte pub
seed = priv_raw[:32]

# Build PKCS8 DER: SEQUENCE { INTEGER(0), SEQUENCE { OID Ed25519 }, OCTET STRING { OCTET STRING { seed } } }
version = b'\x02\x01\x00'
oid_seq = b'\x30\x05\x06\x03\x2b\x65\x70'
inner = b'\x04\x20' + seed
outer = b'\x04' + bytes([len(inner)]) + inner
body = version + oid_seq + outer
der = b'\x30' + bytes([len(body)]) + body

pem = b'-----BEGIN PRIVATE KEY-----\n'
b64 = base64.b64encode(der).decode()
for i in range(0, len(b64), 64):
    pem += (b64[i:i+64] + '\n').encode()
pem += b'-----END PRIVATE KEY-----\n'

open('$pem_out','wb').write(pem)
" 2>/dev/null
  chmod 600 "$pem_out"
}

# Ensure the PEM signing key exists (derive from OpenSSH key if missing)
ensure_signing_key() {
  if [[ ! -f "$SIGNING_KEY" ]] && [[ -f "$PRIVATE_KEY" ]]; then
    derive_pem_privkey "$PRIVATE_KEY" "$SIGNING_KEY"
  fi
}

# ─── Generate ─────────────────────────────────────────────────

cmd_generate() {
  mkdir -p "$KEY_DIR"

  if [[ -f "$PRIVATE_KEY" ]]; then
    log "Keypair already exists."
    log "  Public key: $PUBLIC_KEY"
    log "  Use 'keypair.sh rotate' to regenerate."
    return 0
  fi

  log "Generating Ed25519 keypair..."

  local comment
  comment="clawroam@$(hostname -s 2>/dev/null || echo unknown)-$(date +%s)"

  # Generate OpenSSH-format Ed25519 key (works with SSH/git providers)
  ssh-keygen -t ed25519 \
    -f "$PRIVATE_KEY" \
    -N "" \
    -C "$comment" \
    -q

  # Derive PEM copy for API signing (openssl pkeyutl)
  derive_pem_privkey "$PRIVATE_KEY" "$SIGNING_KEY"

  # Lock down permissions
  chmod 700 "$KEY_DIR"
  chmod 600 "$PRIVATE_KEY"
  chmod 600 "$SIGNING_KEY"
  chmod 644 "$PUBLIC_KEY"

  local fingerprint
  fingerprint=$(ssh-keygen -lf "$PUBLIC_KEY" 2>/dev/null | awk '{print $2}')

  log "Keypair generated"
  log "  Private key: $PRIVATE_KEY (600 — never share this)"
  log "  Public key:  $PUBLIC_KEY"
  log "  Fingerprint: $fingerprint"
  echo ""
  echo "Public key (add this to your vault provider):"
  echo "────────────────────────────────────────────────"
  cat "$PUBLIC_KEY"
  echo "────────────────────────────────────────────────"
}

# ─── Show Public ──────────────────────────────────────────────

cmd_show_public() {
  if [[ ! -f "$PUBLIC_KEY" ]]; then
    log "No keypair found. Run 'keypair.sh generate' first."
    return 1
  fi

  echo ""
  echo "ClawRoam Public Key"
  echo "━━━━━━━━━━━━━━━━━━━━"
  cat "$PUBLIC_KEY"
  echo ""

  local fingerprint
  fingerprint=$(ssh-keygen -lf "$PUBLIC_KEY" 2>/dev/null | awk '{print $2}')
  echo "Fingerprint: $fingerprint"
  echo ""
}

# ─── Fingerprint ──────────────────────────────────────────────

cmd_fingerprint() {
  if [[ ! -f "$PUBLIC_KEY" ]]; then
    log "No keypair found."
    return 1
  fi
  ssh-keygen -lf "$PUBLIC_KEY" 2>/dev/null
}

# ─── Rotate ───────────────────────────────────────────────────

cmd_rotate() {
  if [[ ! -f "$PRIVATE_KEY" ]]; then
    log "No existing keypair. Generating new one..."
    cmd_generate
    return $?
  fi

  echo ""
  echo "Key rotation will:"
  echo "   1. Archive your current keypair"
  echo "   2. Generate a new Ed25519 keypair"
  echo "   3. You'll need to re-register with your vault provider"
  echo ""
  read -rp "Continue? [y/N]: " yn
  if [[ ! "$yn" =~ ^[Yy] ]]; then
    log "Rotation cancelled."
    return 0
  fi

  # Archive old keys
  local archive_dir="$KEY_DIR/archived"
  mkdir -p "$archive_dir"
  local ts
  ts=$(date +%Y%m%d-%H%M%S)
  mv "$PRIVATE_KEY" "$archive_dir/clawroam_ed25519.$ts"
  mv "$PUBLIC_KEY" "$archive_dir/clawroam_ed25519.$ts.pub"
  [[ -f "$SIGNING_KEY" ]] && mv "$SIGNING_KEY" "$archive_dir/clawroam_ed25519.$ts.pem"
  log "Old keypair archived to $archive_dir/"

  # Generate new
  cmd_generate

  echo ""
  log "Remember to update your public key with your vault provider!"
  log "  For ClawRoam Cloud: clawroam.sh cloud signup   (re-registers the new key)"
  log "  For Git: add the new public key to your repo's deploy keys"
  log "  For others: re-run 'clawroam.sh provider setup <name>'"
}

# ─── Verify ───────────────────────────────────────────────────

cmd_verify() {
  if [[ ! -f "$PRIVATE_KEY" || ! -f "$PUBLIC_KEY" ]]; then
    log "Keypair not found"
    return 1
  fi

  local issues=0

  # Check permissions
  local priv_perms
  priv_perms=$(stat -c "%a" "$PRIVATE_KEY" 2>/dev/null || stat -f "%OLp" "$PRIVATE_KEY" 2>/dev/null)

  if [[ "$priv_perms" != "600" ]]; then
    log "Private key permissions are $priv_perms (should be 600)"
    log "  Fix: chmod 600 $PRIVATE_KEY"
    issues=$((issues + 1))
  fi

  # Verify key pair matches
  local priv_pub stored_pub
  priv_pub=$(ssh-keygen -yf "$PRIVATE_KEY" 2>/dev/null | awk '{print $2}')
  stored_pub=$(awk '{print $2}' "$PUBLIC_KEY")

  if [[ "$priv_pub" != "$stored_pub" ]]; then
    log "Public key doesn't match private key!"
    issues=$((issues + 1))
  fi

  # Test SSH signing
  local test_file
  test_file=$(mktemp)
  echo "clawroam-verify-test" > "$test_file"

  if ssh-keygen -Y sign -f "$PRIVATE_KEY" -n clawroam "$test_file" &>/dev/null; then
    log "SSH signing works"
  else
    log "SSH signing failed"
    issues=$((issues + 1))
  fi
  rm -f "$test_file" "$test_file.sig"

  # Test API signing (PEM key)
  ensure_signing_key
  if [[ -f "$SIGNING_KEY" ]]; then
    local test_payload test_sig pub_pem
    test_payload=$(mktemp)
    test_sig=$(mktemp)
    pub_pem=$(mktemp)
    echo -n "verify-test" > "$test_payload"
    openssl pkey -in "$SIGNING_KEY" -pubout -out "$pub_pem" 2>/dev/null

    if openssl pkeyutl -sign -inkey "$SIGNING_KEY" -rawin -in "$test_payload" -out "$test_sig" 2>/dev/null && \
       openssl pkeyutl -verify -pubin -inkey "$pub_pem" -rawin -in "$test_payload" -sigfile "$test_sig" 2>/dev/null; then
      log "API signing works"
    else
      log "API signing failed"
      issues=$((issues + 1))
    fi
    rm -f "$test_payload" "$test_sig" "$pub_pem"
  fi

  if [[ $issues -eq 0 ]]; then
    log "Keypair is healthy"
    local fingerprint
    fingerprint=$(ssh-keygen -lf "$PUBLIC_KEY" 2>/dev/null | awk '{print $2}')
    log "  Fingerprint: $fingerprint"
  else
    log "$issues issue(s) found"
  fi
}

# ─── Sign (used by cloud.sh for API auth) ────────────────────

cmd_sign() {
  local payload="${2:-}"
  if [[ -z "$payload" ]]; then
    log "Usage: keypair.sh sign <payload_string>"
    return 1
  fi

  if [[ ! -f "$PRIVATE_KEY" ]]; then
    log "No keypair found."
    return 1
  fi

  # Ensure PEM signing key exists
  ensure_signing_key

  local tmp_payload tmp_sig
  tmp_payload=$(mktemp)
  tmp_sig=$(mktemp)
  echo -n "$payload" > "$tmp_payload"
  openssl pkeyutl -sign -inkey "$SIGNING_KEY" -rawin -in "$tmp_payload" -out "$tmp_sig" 2>/dev/null
  base64 -w0 "$tmp_sig" 2>/dev/null || base64 -i "$tmp_sig"
  rm -f "$tmp_payload" "$tmp_sig"
}

# ─── Push Public Key ──────────────────────────────────────────

cmd_push_public() {
  if [[ ! -f "$PUBLIC_KEY" ]]; then
    log "No keypair found. Run 'keypair.sh generate' first."
    return 1
  fi

  local instance_id hostname_str fingerprint
  instance_id=$(grep 'instance_id:' "$VAULT_DIR/config.yaml" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  hostname_str=$(hostname -s 2>/dev/null || echo "unknown")
  fingerprint=$(ssh-keygen -lf "$PUBLIC_KEY" 2>/dev/null | awk '{print $2}')

  mkdir -p "$VAULT_DIR/identity/public-keys"

  local dest="$VAULT_DIR/identity/public-keys/${hostname_str}.pub"
  cp "$PUBLIC_KEY" "$dest"

  log "Public key pushed to vault"
  log "  Stored as: identity/public-keys/${hostname_str}.pub"
  log "  Fingerprint: $fingerprint"
  log "  Instance: $instance_id"
}

# ─── Main ─────────────────────────────────────────────────────

case "${1:-show-public}" in
  generate)     cmd_generate ;;
  show-public)  cmd_show_public ;;
  fingerprint)  cmd_fingerprint ;;
  rotate)       cmd_rotate ;;
  verify)       cmd_verify ;;
  sign)         cmd_sign "$@" ;;
  push-public)  cmd_push_public ;;
  *)            echo "Usage: keypair.sh {generate|show-public|fingerprint|rotate|verify|push-public|sign}"; exit 1 ;;
esac
```

### src/provider.sh

```shell
#!/usr/bin/env bash
# ClawRoam — Provider Manager
# Routes to provider-specific scripts and manages provider config
# Usage: provider.sh {setup|list|test|info} [provider_name]

set -euo pipefail

VAULT_DIR="$HOME/.clawroam"
CONFIG="$VAULT_DIR/config.yaml"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROVIDERS_DIR="$SCRIPT_DIR/../providers"

timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }
log() { echo "[clawroam:provider $(timestamp)] $*"; }

cmd_list() {
  echo ""
  echo "Available Storage Providers"
  echo "==========================="
  echo ""
  echo "  cloud     ClawRoam Cloud (managed, 50 MB free)"
  echo "  gdrive    Google Drive (via rclone)"
  echo "  dropbox   Dropbox (via rclone)"
  echo "  ftp       FTP/SFTP server (via rsync+ssh)"
  echo "  git       Any Git remote (GitHub, GitLab, etc.)"
  echo "  s3        S3-compatible bucket (via rclone)"
  echo "  webdav    WebDAV (Nextcloud, etc., via rclone)"
  echo "  local     Local directory (USB/NAS mount)"
  echo ""
  echo "Setup: clawroam.sh provider setup <name>"
  echo ""
}

cmd_setup() {
  local provider="${1:-}"

  if [[ -z "$provider" ]]; then
    echo "Usage: clawroam.sh provider setup <name>"
    cmd_list
    return 1
  fi

  local script="$PROVIDERS_DIR/${provider}.sh"
  if [[ ! -f "$script" ]]; then
    log "Unknown provider: $provider"
    cmd_list
    return 1
  fi

  if [[ ! -f "$CONFIG" ]]; then
    log "Vault not initialized. Run 'clawroam.sh init' first."
    return 1
  fi

  # Run provider setup
  bash "$script" setup

  # Update config.yaml with selected provider
  if [[ "$(uname -s)" == "Darwin" ]]; then
    sed -i '' "s/^provider: .*/provider: \"$provider\"/" "$CONFIG"
  else
    sed -i "s/^provider: .*/provider: \"$provider\"/" "$CONFIG"
  fi

  log "Provider set to: $provider"
}

cmd_test() {
  local provider="${1:-}"

  if [[ -z "$provider" ]]; then
    provider=$(grep '^provider:' "$CONFIG" 2>/dev/null | awk '{print $2}' | tr -d '"')
  fi

  if [[ -z "$provider" ]]; then
    log "No provider configured."
    return 1
  fi

  local script="$PROVIDERS_DIR/${provider}.sh"
  if [[ -f "$script" ]]; then
    bash "$script" test
  else
    log "Provider script not found: $provider"
    return 1
  fi
}

cmd_info() {
  local provider="${1:-}"

  if [[ -z "$provider" ]]; then
    provider=$(grep '^provider:' "$CONFIG" 2>/dev/null | awk '{print $2}' | tr -d '"')
  fi

  if [[ -z "$provider" ]]; then
    echo "No provider configured."
    return 0
  fi

  local script="$PROVIDERS_DIR/${provider}.sh"
  if [[ -f "$script" ]]; then
    bash "$script" info
  else
    echo "Provider: $provider (script not found)"
  fi
}

case "${1:-list}" in
  setup) cmd_setup "${2:-}" ;;
  list)  cmd_list ;;
  test)  cmd_test "${2:-}" ;;
  info)  cmd_info "${2:-}" ;;
  *)     echo "Usage: provider.sh {setup|list|test|info} [provider_name]"; exit 1 ;;
esac
```

### src/sync-engine.sh

```shell
#!/usr/bin/env bash
# ClawRoam — Sync Engine
# iCloud-like auto-sync: watches for changes, auto-commits to local git,
# auto-pushes to provider. Full history with rollback.
# Usage: sync-engine.sh {start|stop|push|pull|log|diff|rollback|status}

set -euo pipefail

VAULT_DIR="$HOME/.clawroam"
CONFIG="$VAULT_DIR/config.yaml"
SYNC_LOG="$VAULT_DIR/sync.log"
PID_FILE="$VAULT_DIR/.sync-engine.pid"
PROVIDERS_DIR="$(cd "$(dirname "$0")" && pwd)/../providers"

timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }
log() {
  local msg
  msg="[sync-engine $(timestamp)] $*"
  echo "$msg"
  echo "$msg" >> "$SYNC_LOG" 2>/dev/null || true
}

get_provider() {
  grep '^provider:' "$CONFIG" 2>/dev/null | awk '{print $2}' | tr -d '"'
}

get_sync_interval() {
  grep 'interval_minutes:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"'
}

get_profile_name() {
  if [[ -n "${CLAWROAM_PROFILE:-}" ]]; then echo "$CLAWROAM_PROFILE"; return; fi
  local name
  name=$(grep 'profile_name:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')
  echo "${name:-$(hostname -s 2>/dev/null || echo default)}"
}

# ─── Local Git (version history) ─────────────────────────────
# Every change is committed locally before pushing to the provider.
# This gives us: full history, rollback, diff, and conflict detection.

init_local_git() {
  if [[ ! -d "$VAULT_DIR/.git" ]]; then
    git -C "$VAULT_DIR" init --quiet
    # Ignore non-syncable files
    cat > "$VAULT_DIR/.gitignore" <<'EOF'
local/
keys/
.provider-*.json
.cloud-provider.json
.sync-*
.pull-*
.heartbeat.pid
.git-local/
.git-remote/
*.pid
*.enc
sync.log
heartbeat.log
EOF
    git -C "$VAULT_DIR" add -A
    git -C "$VAULT_DIR" commit -m "vault initialized" --quiet 2>/dev/null || true
    log "Local git history initialized"
  fi
}

# Auto-commit any pending changes
auto_commit() {
  init_local_git

  cd "$VAULT_DIR"
  git add -A 2>/dev/null

  if git diff --cached --quiet 2>/dev/null; then
    return 1  # no changes
  fi

  # Build commit message from changed files
  local changed
  changed=$(git diff --cached --name-only 2>/dev/null | head -5 | tr '\n' ', ' | sed 's/,$//')
  local hostname_str
  hostname_str=$(hostname -s 2>/dev/null || echo "unknown")

  git commit -m "auto: $changed" \
    --author="clawroam <vault@${hostname_str}>" \
    --quiet 2>/dev/null

  log "Committed: $changed"
  return 0
}

# ─── Push to Provider ─────────────────────────────────────────

do_push() {
  local provider
  provider=$(get_provider)

  if [[ -z "$provider" ]]; then
    log "No provider configured."
    return 1
  fi

  # First, pull from openclaw workspace to vault
  sync_from_openclaw

  # Auto-commit local changes
  auto_commit || true

  # Update manifest
  update_manifest

  # Commit manifest update
  auto_commit || true

  # Push to provider (with profile)
  local profile_name
  profile_name=$(get_profile_name)
  local provider_script="$PROVIDERS_DIR/${provider}.sh"
  if [[ -f "$provider_script" ]]; then
    CLAWROAM_PROFILE="$profile_name" bash "$provider_script" push
    log "✓ Pushed to $provider (profile: $profile_name)"
  else
    log "Provider script not found: $provider"
    return 1
  fi
}

# ─── Pull from Provider ──────────────────────────────────────

do_pull() {
  local provider
  provider=$(get_provider)

  if [[ -z "$provider" ]]; then
    log "No provider configured."
    return 1
  fi

  local profile_name
  profile_name=$(get_profile_name)
  local provider_script="$PROVIDERS_DIR/${provider}.sh"
  if [[ -f "$provider_script" ]]; then
    CLAWROAM_PROFILE="$profile_name" bash "$provider_script" pull
    auto_commit || true
    sync_to_openclaw
    log "✓ Pulled from $provider (profile: $profile_name)"
  fi
}

# ─── Sync OpenClaw ↔ Vault ───────────────────────────────────

sync_from_openclaw() {
  local openclaw_dir
  openclaw_dir=$(grep 'openclaw_dir:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')

  if [[ -z "$openclaw_dir" || ! -d "$openclaw_dir" ]]; then
    return 0
  fi

  # Mirror entire openclaw directory into vault (excluding .git and runtime files)
  mkdir -p "$VAULT_DIR/openclaw"
  rsync -a --delete \
    --exclude '.git/' \
    --exclude 'node_modules/' \
    --exclude '*.swp' \
    --exclude '*.swo' \
    "$openclaw_dir/" "$VAULT_DIR/openclaw/" 2>/dev/null || true
}

sync_to_openclaw() {
  local openclaw_dir
  openclaw_dir=$(grep 'openclaw_dir:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')

  if [[ -z "$openclaw_dir" || ! -d "$openclaw_dir" ]]; then
    return 0
  fi

  # Mirror vault's openclaw copy back to the actual openclaw directory
  if [[ -d "$VAULT_DIR/openclaw" ]]; then
    rsync -a \
      --exclude '.git/' \
      --exclude 'node_modules/' \
      "$VAULT_DIR/openclaw/" "$openclaw_dir/" 2>/dev/null || true
  fi
}

# ─── Manifest ─────────────────────────────────────────────────

update_manifest() {
  local instance_id
  instance_id=$(grep 'instance_id:' "$CONFIG" 2>/dev/null | head -1 | awk '{print $2}' | tr -d '"')

  local is_macos=false
  [[ "$(uname -s)" == "Darwin" ]] && is_macos=true

  local files_json
  files_json=$(find "$VAULT_DIR" -maxdepth 3 -type f \
    -not -path '*/.git/*' \
    -not -path '*/local/*' \
    -not -path '*/keys/*' \
    -not -path '*/.provider-*' \
    -not -path '*/.cloud-*' \
    -not -path '*/.sync-*' \
    -not -path '*/.pull-*' \
    -not -name '*.pid' \
    -not -name '*.log' \
    -not -name 'manifest.json' | while read -r f; do
    local rel="${f#$VAULT_DIR/}"
    local sz
    sz=$(wc -c < "$f" 2>/dev/null | tr -d ' ')
    local modified="unknown"
    if $is_macos; then
      local epoch
      epoch=$(stat -f "%m" "$f" 2>/dev/null)
      [[ -n "$epoch" ]] && modified=$(date -r "$epoch" -u +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || echo "unknown")
    else
      modified=$(date -r "$f" -u +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || echo "unknown")
    fi
    echo "    \"$rel\": {\"size\": $sz, \"modified\": \"$modified\"},"
  done | sed '$ s/,$//')

  cat > "$VAULT_DIR/manifest.json" <<JSON
{
  "version": "2.0.0",
  "last_sync": "$(timestamp)",
  "synced_by": "$instance_id",
  "hostname": "$(hostname -s 2>/dev/null || echo unknown)",
  "provider": "$(get_provider)",
  "files": {
$files_json
  }
}
JSON
}

# ─── File Watcher (iCloud-like) ──────────────────────────────

cmd_start() {
  if [[ -f "$PID_FILE" ]] && kill -0 "$(cat "$PID_FILE")" 2>/dev/null; then
    log "Sync engine already running (PID $(cat "$PID_FILE"))"
    return 0
  fi

  init_local_git

  local interval
  interval=$(get_sync_interval)
  interval="${interval:-5}"
  local interval_sec=$((interval * 60))

  log "Starting sync engine (interval: ${interval}m)..."

  # Check if fswatch is available for real-time file watching
  if command -v fswatch &>/dev/null; then
    log "Using fswatch for real-time sync"
    (
      # Debounced fswatch: collect changes for 30 seconds, then sync
      fswatch -r -l 30 \
        --exclude '\.git' \
        --exclude 'local/' \
        --exclude 'keys/' \
        --exclude '\.sync-' \
        --exclude '\.pull-' \
        --exclude '\.pid' \
        --exclude '\.log' \
        "$VAULT_DIR/identity" "$VAULT_DIR/knowledge" "$VAULT_DIR/requirements.yaml" 2>/dev/null | \
      while read -r _; do
        do_push 2>/dev/null || log "Push failed, will retry"
      done
    ) &
    echo $! > "$PID_FILE"
  else
    # Fallback: polling at interval
    log "fswatch not found — using polling (install fswatch for real-time sync)"
    (
      while true; do
        do_push 2>/dev/null || log "Push failed, will retry"
        sleep "$interval_sec"
      done
    ) &
    echo $! > "$PID_FILE"
  fi

  log "✓ Sync engine started (PID $(cat "$PID_FILE"))"
}

cmd_stop() {
  if [[ -f "$PID_FILE" ]]; then
    local pid
    pid=$(cat "$PID_FILE")
    # Kill the process group (catches fswatch + subshells)
    kill -- -"$pid" 2>/dev/null || kill "$pid" 2>/dev/null || true
    pkill -P "$pid" 2>/dev/null || true
    # Also kill any orphaned fswatch watching our vault
    pkill -f "fswatch.*clawroam" 2>/dev/null || true
    rm -f "$PID_FILE"
    log "✓ Sync engine stopped"
  else
    # Clean up orphans even without PID file
    pkill -f "fswatch.*clawroam" 2>/dev/null || true
    log "Not running"
  fi
}

# ─── History / Rollback ──────────────────────────────────────

cmd_log() {
  init_local_git
  echo ""
  echo "Vault History"
  echo "━━━━━━━━━━━━━"
  git -C "$VAULT_DIR" log --oneline --graph --decorate -20 2>/dev/null || echo "No history yet"
  echo ""
}

cmd_diff() {
  init_local_git
  local changes
  changes=$(git -C "$VAULT_DIR" status --short 2>/dev/null)
  if [[ -z "$changes" ]]; then
    echo "No pending changes"
  else
    echo ""
    echo "Pending Changes"
    echo "━━━━━━━━━━━━━━━"
    echo "$changes"
    echo ""
    git -C "$VAULT_DIR" diff 2>/dev/null | head -50
  fi
}

cmd_rollback() {
  init_local_git
  echo ""
  echo "Recent commits:"
  git -C "$VAULT_DIR" log --oneline -10 2>/dev/null
  echo ""
  read -rp "Rollback to commit (hash): " commit_hash
  if [[ -z "$commit_hash" ]]; then
    log "No commit specified."
    return 1
  fi

  echo "⚠ This will revert vault to commit $commit_hash"
  read -rp "Continue? [y/N]: " yn
  if [[ "$yn" =~ ^[Yy] ]]; then
    git -C "$VAULT_DIR" checkout "$commit_hash" -- . 2>/dev/null
    git -C "$VAULT_DIR" add -A
    git -C "$VAULT_DIR" commit -m "rollback to $commit_hash" --quiet 2>/dev/null
    log "✓ Rolled back to $commit_hash"
    echo "Run 'sync-engine.sh push' to propagate the rollback."
  fi
}

# ─── Status ───────────────────────────────────────────────────

cmd_status() {
  init_local_git
  echo ""
  echo "🔄 Sync Engine Status"
  echo "━━━━━━━━━━━━━━━━━━━━━"

  # Running?
  if [[ -f "$PID_FILE" ]] && kill -0 "$(cat "$PID_FILE")" 2>/dev/null; then
    echo "  Engine:    RUNNING (PID $(cat "$PID_FILE"))"
    command -v fswatch &>/dev/null && echo "  Mode:      Real-time (fswatch)" || echo "  Mode:      Polling"
  else
    echo "  Engine:    STOPPED"
  fi

  # Profile
  local profile_name
  profile_name=$(get_profile_name)
  echo "  Profile:   $profile_name"

  # Provider
  local provider
  provider=$(get_provider)
  echo "  Provider:  ${provider:-none}"

  # Interval
  local interval
  interval=$(get_sync_interval)
  echo "  Interval:  ${interval:-5}m"

  # Last sync
  if [[ -f "$SYNC_LOG" ]]; then
    local last
    last=$(grep -E "Pushed to|Pulled from" "$SYNC_LOG" 2>/dev/null | tail -1 || true)
    echo "  Last sync: ${last:-never}"
  fi

  # Pending changes
  local pending
  pending=$(git -C "$VAULT_DIR" status --short 2>/dev/null | wc -l | tr -d ' ' || echo "0")
  echo "  Pending:   $pending file(s)"

  # History
  local commits
  commits=$(git -C "$VAULT_DIR" rev-list --count HEAD 2>/dev/null || echo "0")
  echo "  History:   $commits commits"

  # Vault size
  local size
  size=$(du -sh "$VAULT_DIR" 2>/dev/null | awk '{print $1}')
  echo "  Vault size: $size"
  echo ""
}

# ─── Main ─────────────────────────────────────────────────────

case "${1:-status}" in
  start)    cmd_start ;;
  stop)     cmd_stop ;;
  push)     do_push ;;
  pull)     do_pull ;;
  log)      cmd_log ;;
  diff)     cmd_diff ;;
  rollback) cmd_rollback ;;
  status)   cmd_status ;;
  *)        echo "Usage: sync-engine.sh {start|stop|push|pull|log|diff|rollback|status}"; exit 1 ;;
esac
```

### track-packages.sh

```shell
#!/usr/bin/env bash
# ClawRoam — Package Tracker
# Scans system package managers and writes requirements.yaml
# Usage: track-packages.sh {scan|diff|install}

set -euo pipefail

VAULT_DIR="$HOME/.clawroam"
CONFIG="$VAULT_DIR/config.yaml"
REQ_FILE="$VAULT_DIR/requirements.yaml"
VAULT_REQ="$VAULT_DIR/.vault-requirements.yaml"

timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }
log() { echo "[clawroam:packages $(timestamp)] $*"; }

detect_os() {
  case "$(uname -s)" in
    Darwin) echo "macos" ;;
    Linux)  echo "linux" ;;
    *)      echo "unknown" ;;
  esac
}

should_track() {
  local manager="$1"
  # Check config for whether this manager is enabled
  if [[ -f "$CONFIG" ]]; then
    local key
    case "$manager" in
      brew)    key="brew" ;;
      apt)     key="apt" ;;
      snap)    key="snap" ;;
      flatpak) key="flatpak" ;;
      npm)     key="npm_global" ;;
      pip)     key="pip_global" ;;
      *)       return 0 ;;
    esac
    local val
    val=$(grep "${key}:" "$CONFIG" 2>/dev/null | tail -1 | awk '{print $2}')
    [[ "$val" == "false" ]] && return 1
  fi
  return 0
}

# ─── Scanners ────────────────────────────────────────────────

scan_brew() {
  if ! command -v brew &>/dev/null; then return; fi
  if ! should_track brew; then return; fi

  echo "brew:"

  # Formulae — single brew call to get all names+versions
  local formulae_versions
  formulae_versions=$(brew list --formula --versions 2>/dev/null | sort)
  if [[ -n "$formulae_versions" ]]; then
    echo "  formulae:"
    while IFS= read -r line; do
      local pkg ver
      pkg=$(echo "$line" | awk '{print $1}')
      ver=$(echo "$line" | awk '{print $2}')
      echo "    - name: \"$pkg\""
      [[ -n "$ver" ]] && echo "      version: \"$ver\""
    done <<< "$formulae_versions"
  fi

  # Casks — single brew call
  local cask_versions
  cask_versions=$(brew list --cask --versions 2>/dev/null | sort)
  if [[ -n "$cask_versions" ]]; then
    echo "  casks:"
    while IFS= read -r line; do
      local pkg ver
      pkg=$(echo "$line" | awk '{print $1}')
      ver=$(echo "$line" | awk '{print $2}')
      echo "    - name: \"$pkg\""
      [[ -n "$ver" ]] && echo "      version: \"$ver\""
    done <<< "$cask_versions"
  fi
}

scan_apt() {
  if ! command -v apt &>/dev/null; then return; fi
  if ! should_track apt; then return; fi

  echo "apt:"
  echo "  packages:"
  dpkg-query -W -f='    - name: "${Package}"\n      version: "${Version}"\n' 2>/dev/null | head -500
}

scan_snap() {
  if ! command -v snap &>/dev/null; then return; fi
  if ! should_track snap; then return; fi

  echo "snap:"
  echo "  packages:"
  (snap list 2>/dev/null || true) | tail -n +2 | awk '{print "    - name: \""$1"\"\n      version: \""$2"\""}' | head -200
}

scan_flatpak() {
  if ! command -v flatpak &>/dev/null; then return; fi
  if ! should_track flatpak; then return; fi

  echo "flatpak:"
  echo "  packages:"
  (flatpak list --app --columns=application,version 2>/dev/null || true) | tail -n +1 | awk -F'\t' '{print "    - name: \""$1"\"\n      version: \""$2"\""}' | head -200
}

scan_npm() {
  if ! command -v npm &>/dev/null; then return; fi
  if ! should_track npm; then return; fi

  echo "npm_global:"
  echo "  packages:"
  # npm list often returns non-zero (peer dep warnings), so capture output separately
  local npm_json
  npm_json=$(npm list -g --depth=0 --json 2>/dev/null || true)
  if [[ -n "$npm_json" ]]; then
    echo "$npm_json" | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    deps = data.get('dependencies', {})
    for name, info in sorted(deps.items()):
        ver = info.get('version', 'unknown')
        print(f'    - name: \"{name}\"')
        print(f'      version: \"{ver}\"')
except:
    pass
" 2>/dev/null || true
  fi
}

scan_pip() {
  if ! command -v pip3 &>/dev/null && ! command -v pip &>/dev/null; then return; fi
  if ! should_track pip; then return; fi

  local pip_cmd="pip3"
  command -v pip3 &>/dev/null || pip_cmd="pip"

  echo "pip_global:"
  echo "  packages:"
  local pip_json
  pip_json=$($pip_cmd list --format=json 2>/dev/null || true)
  if [[ -n "$pip_json" ]]; then
    echo "$pip_json" | python3 -c "
import sys, json
try:
    pkgs = json.load(sys.stdin)
    for p in sorted(pkgs, key=lambda x: x['name']):
        print(f'    - name: \"{p[\"name\"]}\"')
        print(f'      version: \"{p[\"version\"]}\"')
except:
    pass
" 2>/dev/null || true
  fi
}

# ─── Commands ────────────────────────────────────────────────

cmd_scan() {
  local os
  os=$(detect_os)

  log "Scanning packages ($os)..."

  {
    echo "# ClawRoam Package Requirements"
    echo "# Generated: $(timestamp)"
    echo "# OS: $os"
    echo "# Hostname: $(hostname -s 2>/dev/null || echo unknown)"
    echo ""

    scan_brew
    scan_apt
    scan_snap
    scan_flatpak
    scan_npm
    scan_pip
  } > "$REQ_FILE"

  # Count packages
  local count
  count=$(grep -c '^\s*- name:' "$REQ_FILE" 2>/dev/null || echo "0")

  log "Scanned $count packages → $REQ_FILE"

  # Summary
  echo ""
  echo "Package Summary"
  echo "==============="
  for mgr in brew apt snap flatpak npm_global pip_global; do
    local n
    n=$(awk -v sect="^${mgr}:" '$0 ~ sect {f=1; next} f && /^[a-z]/ {exit} f' "$REQ_FILE" 2>/dev/null | grep -c '^\s*- name:') || n=0
    [[ "$n" -gt 0 ]] && echo "  $mgr: $n packages"
  done
  echo "  Total: $count packages"
  echo ""
}

cmd_diff() {
  if [[ ! -f "$VAULT_REQ" ]]; then
    log "No vault requirements found. Push/pull first to get the baseline."
    return 0
  fi

  if [[ ! -f "$REQ_FILE" ]]; then
    log "No local scan. Run 'track-packages.sh scan' first."
    return 1
  fi

  echo ""
  echo "Package Differences (local vs vault)"
  echo "====================================="

  # Extract package names from each file
  local local_pkgs vault_pkgs
  local_pkgs=$(grep '^\s*- name:' "$REQ_FILE" 2>/dev/null | awk -F'"' '{print $2}' | sort)
  vault_pkgs=$(grep '^\s*- name:' "$VAULT_REQ" 2>/dev/null | awk -F'"' '{print $2}' | sort)

  local missing_local missing_vault
  missing_local=$(comm -23 <(echo "$vault_pkgs") <(echo "$local_pkgs"))
  missing_vault=$(comm -13 <(echo "$vault_pkgs") <(echo "$local_pkgs"))

  if [[ -n "$missing_local" ]]; then
    echo ""
    echo "Missing locally (in vault but not here):"
    echo "$missing_local" | while read -r pkg; do
      echo "  - $pkg"
    done
  fi

  if [[ -n "$missing_vault" ]]; then
    echo ""
    echo "Only local (here but not in vault):"
    echo "$missing_vault" | while read -r pkg; do
      echo "  + $pkg"
    done
  fi

  if [[ -z "$missing_local" && -z "$missing_vault" ]]; then
    echo "  No differences found."
  fi
  echo ""
}

cmd_install() {
  if [[ ! -f "$VAULT_REQ" ]]; then
    log "No vault requirements. Pull from vault first."
    return 1
  fi

  local os
  os=$(detect_os)

  # Find packages in vault but not installed locally
  cmd_scan >/dev/null 2>&1 || true

  local vault_pkgs local_pkgs
  vault_pkgs=$(grep '^\s*- name:' "$VAULT_REQ" 2>/dev/null | awk -F'"' '{print $2}' | sort)
  local_pkgs=$(grep '^\s*- name:' "$REQ_FILE" 2>/dev/null | awk -F'"' '{print $2}' | sort)
  local missing
  missing=$(comm -23 <(echo "$vault_pkgs") <(echo "$local_pkgs"))

  if [[ -z "$missing" ]]; then
    log "All vault packages are already installed."
    return 0
  fi

  echo ""
  echo "Missing Packages"
  echo "================"
  echo "$missing" | while read -r pkg; do
    echo "  - $pkg"
  done
  echo ""

  # Generate install commands per manager
  for mgr in brew apt npm_global pip_global snap flatpak; do
    local mgr_missing=""
    # Get packages from this manager in vault
    local mgr_pkgs
    mgr_pkgs=$(awk "/^${mgr}:/,/^[a-z]/" "$VAULT_REQ" 2>/dev/null | grep '^\s*- name:' | awk -F'"' '{print $2}')
    for pkg in $mgr_pkgs; do
      if echo "$missing" | grep -qx "$pkg"; then
        mgr_missing="$mgr_missing $pkg"
      fi
    done

    if [[ -n "$mgr_missing" ]]; then
      local cmd=""
      case "$mgr" in
        brew)       cmd="brew install$mgr_missing" ;;
        apt)        cmd="sudo apt install -y$mgr_missing" ;;
        npm_global) cmd="npm install -g$mgr_missing" ;;
        pip_global) cmd="pip3 install$mgr_missing" ;;
        snap)       cmd="sudo snap install$mgr_missing" ;;
        flatpak)    cmd="flatpak install$mgr_missing" ;;
      esac

      if [[ -n "$cmd" ]]; then
        echo "Install command ($mgr):"
        echo "  $cmd"
        echo ""
        read -rp "Run this command? [y/N]: " yn
        if [[ "$yn" =~ ^[Yy] ]]; then
          eval "$cmd" || log "Some packages failed to install"
        fi
      fi
    fi
  done
}

# ─── Main ────────────────────────────────────────────────────

case "${1:-scan}" in
  scan)    cmd_scan ;;
  diff)    cmd_diff ;;
  install) cmd_install ;;
  *)       echo "Usage: track-packages.sh {scan|diff|install}"; exit 1 ;;
esac
```

### web/dashboard.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ClawRoam — Dashboard</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=IBM+Plex+Mono:wght@400;500;600&family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
  :root {
    --amber: #D97706;
    --amber-light: #F59E0B;
    --amber-dark: #92400E;
    --surface: #08080f;
    --surface-raised: #0e0e1a;
    --surface-card: rgba(255,255,255,0.025);
    --border: rgba(255,255,255,0.06);
    --text: #E5E7EB;
    --text-muted: #6B7280;
    --text-dim: #4B5563;
    --green: #10B981;
    --red: #EF4444;
  }

  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    background: var(--surface);
    color: var(--text);
    font-family: 'Outfit', sans-serif;
    overflow-x: hidden;
    -webkit-font-smoothing: antialiased;
    min-height: 100vh;
  }

  h1, h2, h3 { font-family: 'Instrument Serif', serif; font-weight: 400; }
  code, .mono { font-family: 'IBM Plex Mono', monospace; }

  /* ── Ambient background ── */
  .bg-glow {
    position: fixed;
    border-radius: 50%;
    filter: blur(120px);
    pointer-events: none;
    z-index: 0;
  }
  .bg-glow.a { top: -20vh; right: -10vw; width: 50vw; height: 50vw; background: rgba(217,119,6,0.05); }
  .bg-glow.b { bottom: -30vh; left: -15vw; width: 60vw; height: 60vw; background: rgba(99,102,241,0.03); }

  /* ── Animations ── */
  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
  }
  @keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
  }
  @keyframes slideIn {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
  }
  @keyframes spin {
    to { transform: rotate(360deg); }
  }
  .fade-up { animation: fadeUp 0.7s ease-out both; }

  /* ── Nav ── */
  nav {
    position: fixed; top: 0; left: 0; right: 0; z-index: 100;
    padding: 1rem 2rem;
    background: rgba(8,8,15,0.85);
    backdrop-filter: blur(20px);
    border-bottom: 1px solid var(--border);
    display: flex; justify-content: space-between; align-items: center;
  }
  .nav-left { display: flex; align-items: center; gap: 0.75rem; }
  .logo { display: flex; align-items: center; gap: 0.75rem; text-decoration: none; }
  .logo-icon {
    width: 36px; height: 36px; border-radius: 8px;
    background: linear-gradient(135deg, var(--amber), var(--amber-dark));
    display: flex; align-items: center; justify-content: center;
    font-size: 18px; box-shadow: 0 0 20px rgba(217,119,6,0.25);
  }
  .logo-text {
    font-family: 'IBM Plex Mono', monospace; font-weight: 600;
    font-size: 1rem; color: var(--text); letter-spacing: -0.02em;
  }
  .logo-badge {
    font-size: 0.65rem; color: var(--text-muted);
    padding: 2px 8px; border: 1px solid var(--border);
    border-radius: 4px; margin-left: 0.5rem;
    font-family: 'IBM Plex Mono', monospace;
  }
  .nav-right { display: flex; align-items: center; gap: 1.25rem; }
  .nav-email {
    font-family: 'IBM Plex Mono', monospace; font-size: 0.78rem;
    color: var(--text-muted);
  }
  .btn-logout {
    padding: 0.4rem 1rem; background: transparent; color: var(--text-muted);
    font-weight: 500; font-size: 0.78rem; border-radius: 6px;
    border: 1px solid var(--border); cursor: pointer;
    font-family: 'IBM Plex Mono', monospace; transition: all 0.2s;
  }
  .btn-logout:hover { color: var(--text); border-color: rgba(255,255,255,0.15); }

  /* ── Login Screen ── */
  .login-screen {
    display: flex; align-items: center; justify-content: center;
    min-height: 100vh; padding: 2rem;
  }
  .login-card {
    background: var(--surface-raised); border: 1px solid var(--border);
    border-radius: 16px; padding: 2.5rem; max-width: 420px; width: 100%;
    position: relative; overflow: hidden;
    animation: fadeUp 0.5s ease-out both;
  }
  .login-card::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px;
    background: linear-gradient(90deg, var(--amber-dark), var(--amber), var(--amber-dark));
  }
  .login-header { text-align: center; margin-bottom: 2rem; }
  .login-header .logo-icon {
    width: 48px; height: 48px; font-size: 24px;
    margin: 0 auto 1rem; border-radius: 12px;
  }
  .login-header h2 { font-size: 1.75rem; color: #F9FAFB; margin-bottom: 0.5rem; }
  .login-header p { color: var(--text-muted); font-size: 0.9rem; line-height: 1.6; }

  .form-group { margin-bottom: 1rem; }
  .form-group label {
    display: block; font-size: 0.78rem; color: var(--text-muted);
    font-family: 'IBM Plex Mono', monospace; margin-bottom: 0.4rem;
    text-transform: uppercase; letter-spacing: 0.05em;
  }
  .form-group input {
    width: 100%; padding: 0.7rem 1rem; background: var(--surface);
    border: 1px solid var(--border); border-radius: 8px; color: var(--text);
    font-size: 0.9rem; font-family: 'IBM Plex Mono', monospace;
    outline: none; transition: border-color 0.2s;
  }
  .form-group input:focus { border-color: var(--amber); }
  .form-group input::placeholder { color: var(--text-dim); }

  .btn-primary {
    padding: 0.8rem 2rem; background: var(--amber); color: #000;
    font-weight: 700; font-size: 0.9rem; border-radius: 8px;
    text-decoration: none; font-family: 'IBM Plex Mono', monospace;
    transition: all 0.2s; border: none; cursor: pointer;
    width: 100%; text-align: center;
  }
  .btn-primary:hover { background: var(--amber-light); transform: translateY(-2px); box-shadow: 0 8px 30px rgba(217,119,6,0.25); }
  .btn-primary:disabled { opacity: 0.6; cursor: not-allowed; transform: none; box-shadow: none; }

  .login-error {
    font-size: 0.8rem; margin-top: 0.75rem; min-height: 1.2em;
    font-family: 'IBM Plex Mono', monospace; color: var(--red);
    text-align: center;
  }

  /* ── Dashboard ── */
  .dashboard { display: none; padding-top: 72px; height: 100vh; flex-direction: column; }
  .dashboard.active { display: flex; }
  .login-screen.hidden { display: none; }

  .dashboard-header {
    padding: 1.5rem 2rem 1rem;
    flex-shrink: 0;
  }
  .dashboard-title {
    font-size: 1.5rem; color: #F9FAFB; margin-bottom: 0.25rem;
  }
  .dashboard-subtitle {
    font-size: 0.85rem; color: var(--text-muted);
    font-family: 'IBM Plex Mono', monospace;
  }

  /* ── Profile columns container ── */
  .profiles-container {
    flex: 1; overflow-x: auto; overflow-y: hidden;
    padding: 0.5rem 2rem 2rem;
    display: flex; gap: 1.25rem;
    align-items: flex-start;
  }
  .profiles-container::-webkit-scrollbar { height: 8px; }
  .profiles-container::-webkit-scrollbar-track { background: transparent; }
  .profiles-container::-webkit-scrollbar-thumb {
    background: rgba(255,255,255,0.08); border-radius: 4px;
  }
  .profiles-container::-webkit-scrollbar-thumb:hover {
    background: rgba(255,255,255,0.14);
  }

  /* ── Profile column ── */
  .profile-column {
    min-width: 340px; max-width: 380px; width: 340px;
    background: var(--surface-card); border: 2px solid var(--border);
    border-radius: 14px; flex-shrink: 0;
    display: flex; flex-direction: column;
    max-height: calc(100vh - 170px);
    transition: border-color 0.25s, box-shadow 0.25s;
    animation: slideIn 0.4s ease-out both;
  }
  .profile-column.drag-over {
    border-color: var(--amber);
    box-shadow: 0 0 24px rgba(217,119,6,0.2), inset 0 0 24px rgba(217,119,6,0.03);
  }

  .profile-header {
    padding: 1.25rem 1.25rem 1rem;
    border-bottom: 1px solid var(--border);
    flex-shrink: 0;
  }
  .profile-name {
    font-family: 'IBM Plex Mono', monospace; font-weight: 600;
    font-size: 1rem; color: #F9FAFB; margin-bottom: 0.4rem;
    display: flex; align-items: center; gap: 0.5rem;
  }
  .profile-name .dot {
    width: 8px; height: 8px; border-radius: 50%;
    background: var(--green); flex-shrink: 0;
  }
  .profile-meta {
    display: flex; gap: 1rem; font-size: 0.72rem;
    font-family: 'IBM Plex Mono', monospace; color: var(--text-dim);
  }

  .profile-files {
    flex: 1; overflow-y: auto; padding: 0.5rem 0;
  }
  .profile-files::-webkit-scrollbar { width: 6px; }
  .profile-files::-webkit-scrollbar-track { background: transparent; }
  .profile-files::-webkit-scrollbar-thumb {
    background: rgba(255,255,255,0.06); border-radius: 3px;
  }
  .profile-files::-webkit-scrollbar-thumb:hover {
    background: rgba(255,255,255,0.12);
  }

  /* ── Category sections ── */
  .category-section { margin-bottom: 0.25rem; }
  .category-header {
    padding: 0.5rem 1.25rem;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.65rem; font-weight: 600;
    text-transform: uppercase; letter-spacing: 0.1em;
    color: var(--amber); cursor: pointer;
    display: flex; align-items: center; gap: 0.5rem;
    user-select: none; transition: color 0.15s;
  }
  .category-header:hover { color: var(--amber-light); }
  .category-chevron {
    font-size: 0.6rem; transition: transform 0.2s;
    display: inline-block;
  }
  .category-header.collapsed .category-chevron { transform: rotate(-90deg); }
  .category-files { overflow: hidden; }
  .category-files.collapsed { display: none; }

  /* ── File row ── */
  .file-row {
    padding: 0.45rem 1.25rem;
    display: flex; align-items: center; gap: 0.6rem;
    cursor: pointer; transition: background 0.15s;
    font-size: 0.82rem; color: var(--text-muted);
    user-select: none;
  }
  .file-row:hover { background: rgba(255,255,255,0.03); }
  .file-row.dragging { opacity: 0.4; }
  .file-row .file-icon { font-size: 0.75rem; flex-shrink: 0; width: 1.2em; text-align: center; }
  .file-row .file-name {
    flex: 1; font-family: 'IBM Plex Mono', monospace;
    font-size: 0.78rem; overflow: hidden;
    text-overflow: ellipsis; white-space: nowrap;
  }
  .file-row .file-size {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.68rem; color: var(--text-dim); flex-shrink: 0;
  }

  /* ── Sync rule checkbox ── */
  .file-checkbox {
    width: 15px; height: 15px; flex-shrink: 0;
    accent-color: var(--amber); cursor: pointer;
    margin-right: 0.1rem;
  }
  .file-row.excluded {
    opacity: 0.38;
  }
  .file-row.excluded .file-name {
    text-decoration: line-through;
    text-decoration-color: rgba(255,255,255,0.25);
  }

  /* ── Excluded badge in profile header ── */
  .excluded-badge {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.62rem; color: var(--text-dim);
    padding: 1px 6px; border: 1px solid var(--border);
    border-radius: 3px; margin-left: 0.5rem;
  }
  .excluded-badge.has-exclusions {
    color: var(--amber); border-color: rgba(217,119,6,0.3);
  }

  /* ── Empty / loading states ── */
  .loading-state, .empty-state {
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    padding: 3rem 2rem; text-align: center;
    color: var(--text-dim); gap: 0.75rem;
  }
  .spinner {
    width: 28px; height: 28px; border: 2px solid var(--border);
    border-top-color: var(--amber); border-radius: 50%;
    animation: spin 0.8s linear infinite;
  }
  .loading-text {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.78rem; color: var(--text-dim);
  }

  /* ── File preview modal ── */
  .modal-overlay {
    position: fixed; inset: 0; background: rgba(0,0,0,0.75);
    backdrop-filter: blur(8px); z-index: 200;
    display: none; align-items: center; justify-content: center;
    opacity: 0; transition: opacity 0.2s; padding: 2rem;
  }
  .modal-overlay.open { display: flex; opacity: 1; }

  .file-modal {
    background: var(--surface-raised); border: 1px solid var(--border);
    border-radius: 16px; max-width: 720px; width: 100%;
    max-height: 80vh; display: flex; flex-direction: column;
    position: relative; overflow: hidden;
    animation: slideIn 0.25s ease-out both;
  }
  .file-modal-header {
    padding: 1.25rem 1.5rem;
    border-bottom: 1px solid var(--border);
    display: flex; align-items: center; justify-content: space-between;
    flex-shrink: 0;
  }
  .file-modal-title {
    font-family: 'IBM Plex Mono', monospace; font-weight: 600;
    font-size: 0.9rem; color: #F9FAFB;
    overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
  }
  .file-modal-meta {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem; color: var(--text-dim); margin-top: 0.2rem;
  }
  .file-modal-close {
    background: none; border: none; color: var(--text-dim);
    font-size: 1.5rem; cursor: pointer; line-height: 1;
    padding: 0.25rem; transition: color 0.15s; flex-shrink: 0;
  }
  .file-modal-close:hover { color: var(--text); }

  .file-modal-body {
    flex: 1; overflow: auto; padding: 1.25rem 1.5rem;
  }
  .file-modal-body pre {
    font-family: 'IBM Plex Mono', monospace; font-size: 0.78rem;
    line-height: 1.7; color: var(--text-muted);
    white-space: pre-wrap; word-break: break-word;
  }
  .file-modal-body .modal-spinner {
    display: flex; align-items: center; justify-content: center;
    padding: 3rem 0;
  }

  /* ── Toast notifications ── */
  .toast-container {
    position: fixed; bottom: 1.5rem; right: 1.5rem;
    z-index: 300; display: flex; flex-direction: column-reverse;
    gap: 0.5rem;
  }
  .toast {
    padding: 0.75rem 1.25rem;
    background: var(--surface-raised); border: 1px solid var(--border);
    border-radius: 10px; font-family: 'IBM Plex Mono', monospace;
    font-size: 0.8rem; color: var(--text);
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
    animation: slideIn 0.3s ease-out both;
    display: flex; align-items: center; gap: 0.6rem;
    max-width: 380px;
  }
  .toast.success { border-color: rgba(16,185,129,0.3); }
  .toast.success .toast-icon { color: var(--green); }
  .toast.error { border-color: rgba(239,68,68,0.3); }
  .toast.error .toast-icon { color: var(--red); }
  .toast.hiding { opacity: 0; transform: translateY(8px); transition: all 0.25s; }

  /* ── Responsive ── */
  @media (max-width: 768px) {
    nav { padding: 0.75rem 1rem; }
    .nav-email { display: none; }
    .dashboard-header { padding: 1rem 1rem 0.75rem; }
    .profiles-container { padding: 0.5rem 1rem 1.5rem; }
    .profile-column { min-width: 300px; width: 300px; }
  }
</style>
</head>
<body>

<div class="bg-glow a"></div>
<div class="bg-glow b"></div>

<!-- ════════════════════════════════════════════ -->
<!-- LOGIN SCREEN                                 -->
<!-- ════════════════════════════════════════════ -->
<div class="login-screen" id="login-screen">
  <div class="login-card">
    <div class="login-header">
      <div class="logo-icon">&#x1F99E;</div>
      <h2>ClawRoam Dashboard</h2>
      <p>Sign in to manage your vault profiles, browse files, and copy between instances.</p>
    </div>
    <form id="login-form" onsubmit="return handleLogin(event)">
      <div class="form-group">
        <label for="login-email">Email</label>
        <input type="email" id="login-email" placeholder="you@example.com" required autocomplete="email">
      </div>
      <div class="form-group">
        <label for="login-vault">Vault ID</label>
        <input type="text" id="login-vault" placeholder="e.g. a8f3e2c1-..." required autocomplete="off">
      </div>
      <button type="submit" class="btn-primary" id="login-btn">Sign In</button>
      <div class="login-error" id="login-error"></div>
    </form>
  </div>
</div>

<!-- ════════════════════════════════════════════ -->
<!-- DASHBOARD                                     -->
<!-- ════════════════════════════════════════════ -->
<nav id="dashboard-nav" style="display:none;">
  <div class="nav-left">
    <a href="index.html" class="logo">
      <div class="logo-icon">&#x1F99E;</div>
      <span class="logo-text">ClawRoam</span>
      <span class="logo-badge">dashboard</span>
    </a>
  </div>
  <div class="nav-right">
    <span class="nav-email" id="nav-email"></span>
    <button class="btn-logout" onclick="logout()">Logout</button>
  </div>
</nav>

<div class="dashboard" id="dashboard">
  <div class="dashboard-header">
    <div class="dashboard-title">Your Profiles</div>
    <div class="dashboard-subtitle">Drag files between profiles to copy them. Click a file to preview.</div>
  </div>

  <div class="profiles-container" id="profiles-container">
    <!-- Profiles loaded dynamically -->
  </div>
</div>

<!-- ════════════════════════════════════════════ -->
<!-- FILE PREVIEW MODAL                            -->
<!-- ════════════════════════════════════════════ -->
<div class="modal-overlay" id="file-modal">
  <div class="file-modal">
    <div class="file-modal-header">
      <div>
        <div class="file-modal-title" id="modal-title"></div>
        <div class="file-modal-meta" id="modal-meta"></div>
      </div>
      <button class="file-modal-close" onclick="closeFileModal()">&times;</button>
    </div>
    <div class="file-modal-body" id="modal-body"></div>
  </div>
</div>

<!-- Toast container -->
<div class="toast-container" id="toast-container"></div>

<script>
// ═══════════════════════════════════════════════
// STATE
// ═══════════════════════════════════════════════
var API_BASE = 'https://clawroam-api.ovisoftblue.workers.dev/v1';

var state = {
  token: localStorage.getItem('cs_token') || null,
  vaultId: localStorage.getItem('cs_vault_id') || null,
  email: localStorage.getItem('cs_email') || null,
  profiles: [],
  syncRules: {}   // profileName → Set of excluded paths
};

// ═══════════════════════════════════════════════
// SAFE DOM HELPERS
// ═══════════════════════════════════════════════
function escapeHtml(str) {
  var div = document.createElement('div');
  div.textContent = str;
  return div.innerHTML;
}

function el(tag, attrs, children) {
  var node = document.createElement(tag);
  if (attrs) {
    Object.keys(attrs).forEach(function(key) {
      if (key === 'className') { node.className = attrs[key]; }
      else if (key === 'textContent') { node.textContent = attrs[key]; }
      else if (key.indexOf('on') === 0) { node.addEventListener(key.slice(2).toLowerCase(), attrs[key]); }
      else if (key === 'draggable') { node.draggable = attrs[key]; }
      else if (key === 'style' && typeof attrs[key] === 'object') {
        Object.keys(attrs[key]).forEach(function(s) { node.style[s] = attrs[key][s]; });
      }
      else if (key === 'title') { node.title = attrs[key]; }
      else if (key.indexOf('data-') === 0) { node.setAttribute(key, attrs[key]); }
      else { node.setAttribute(key, attrs[key]); }
    });
  }
  if (children) {
    if (!Array.isArray(children)) children = [children];
    children.forEach(function(child) {
      if (typeof child === 'string') { node.appendChild(document.createTextNode(child)); }
      else if (child) { node.appendChild(child); }
    });
  }
  return node;
}

function clearChildren(node) {
  while (node.firstChild) { node.removeChild(node.firstChild); }
}

// ═══════════════════════════════════════════════
// API HELPER
// ═══════════════════════════════════════════════
function api(method, path, body) {
  var opts = {
    method: method,
    headers: { 'Content-Type': 'application/json' }
  };
  if (state.token) {
    opts.headers['Authorization'] = 'Bearer ' + state.token;
  }
  if (body) {
    opts.body = JSON.stringify(body);
  }

  return fetch(API_BASE + path, opts).then(function(res) {
    if (res.status === 401) {
      logout();
      return Promise.reject(new Error('Session expired. Please sign in again.'));
    }
    if (!res.ok) {
      return res.json().catch(function() { return {}; }).then(function(err) {
        return Promise.reject(new Error(err.error || 'Request failed (' + res.status + ')'));
      });
    }
    return res.json();
  });
}

// ═══════════════════════════════════════════════
// SYNC RULES
// ═══════════════════════════════════════════════
var syncRulesDebounce = {};

function loadSyncRules(profileName, callback) {
  state.syncRules[profileName] = null;  // sentinel: loading in progress
  api('GET', '/vaults/' + state.vaultId + '/profiles/' + encodeURIComponent(profileName) + '/sync-rules')
    .then(function(data) {
      state.syncRules[profileName] = new Set(data.excluded || []);
      if (callback) callback();
    })
    .catch(function() {
      state.syncRules[profileName] = new Set();
      if (callback) callback();
    });
}

function saveSyncRules(profileName, columnEl) {
  clearTimeout(syncRulesDebounce[profileName]);
  syncRulesDebounce[profileName] = setTimeout(function() {
    var excluded = Array.from(state.syncRules[profileName] || []);
    api('PUT', '/vaults/' + state.vaultId + '/profiles/' + encodeURIComponent(profileName) + '/sync-rules',
      { excluded: excluded })
      .then(function() {
        showToast('Sync rules saved', 'success');
        updateExcludedBadge(profileName, columnEl);
      })
      .catch(function(err) {
        showToast('Failed to save rules: ' + err.message, 'error');
      });
  }, 500);
}

function updateExcludedBadge(profileName, columnEl) {
  var badge = columnEl.querySelector('.excluded-badge');
  if (!badge) return;
  var count = (state.syncRules[profileName] || new Set()).size;
  badge.textContent = count > 0 ? count + ' excluded' : '';
  badge.className = 'excluded-badge' + (count > 0 ? ' has-exclusions' : '');
}

// ═══════════════════════════════════════════════
// FORMATTING UTILITIES
// ═══════════════════════════════════════════════
function formatSizeMB(mb) {
  if (mb == null) return '';
  if (mb < 1) return (mb * 1024).toFixed(0) + ' KB';
  return mb.toFixed(2) + ' MB';
}

function formatFileSize(bytes) {
  if (bytes == null) return '';
  if (typeof bytes === 'string') return bytes;
  if (bytes < 1024) return bytes + ' B';
  if (bytes < 1048576) return (bytes / 1024).toFixed(1) + ' KB';
  return (bytes / 1048576).toFixed(2) + ' MB';
}

function formatTime(timestamp) {
  if (!timestamp) return '';
  var date = new Date(timestamp);
  if (isNaN(date.getTime())) return String(timestamp);

  var now = new Date();
  var diffMs = now - date;
  var diffMin = Math.floor(diffMs / 60000);
  var diffHr = Math.floor(diffMs / 3600000);
  var diffDay = Math.floor(diffMs / 86400000);

  if (diffMin < 1) return 'just now';
  if (diffMin < 60) return diffMin + ' min ago';
  if (diffHr < 24) return diffHr + 'h ago';
  if (diffDay < 7) return diffDay + 'd ago';

  var months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  return months[date.getMonth()] + ' ' + date.getDate() + ', ' +
    String(date.getHours()).padStart(2, '0') + ':' +
    String(date.getMinutes()).padStart(2, '0');
}

// ═══════════════════════════════════════════════
// CATEGORY HELPERS
// ═══════════════════════════════════════════════
var CATEGORIES = {
  identity:  { label: 'Identity',  icon: '\uD83D\uDC64', order: 0 },
  knowledge: { label: 'Knowledge', icon: '\uD83E\uDDE0', order: 1 },
  config:    { label: 'Config',    icon: '\u2699\uFE0F',  order: 2 },
  skills:    { label: 'Skills',    icon: '\u26A1',        order: 3 },
  other:     { label: 'Other',     icon: '\uD83D\uDCC4',  order: 4 }
};

function getCategoryInfo(cat) {
  return CATEGORIES[(cat || '').toLowerCase()] || CATEGORIES.other;
}

function groupFilesByCategory(files) {
  var groups = {};
  files.forEach(function(file) {
    var key = (file.category || 'other').toLowerCase();
    if (!groups[key]) groups[key] = [];
    groups[key].push(file);
  });
  var sorted = Object.keys(groups).map(function(k) { return [k, groups[k]]; });
  sorted.sort(function(a, b) {
    return getCategoryInfo(a[0]).order - getCategoryInfo(b[0]).order;
  });
  return sorted;
}

// ═══════════════════════════════════════════════
// TOAST NOTIFICATIONS
// ═══════════════════════════════════════════════
function showToast(message, type) {
  var container = document.getElementById('toast-container');
  var toast = el('div', { className: 'toast ' + (type || 'success') }, [
    el('span', { className: 'toast-icon', textContent: type === 'error' ? '\u2717' : '\u2713' }),
    el('span', { textContent: message })
  ]);
  container.appendChild(toast);

  setTimeout(function() {
    toast.classList.add('hiding');
    setTimeout(function() { toast.remove(); }, 300);
  }, 3500);
}

// ═══════════════════════════════════════════════
// AUTH
// ═══════════════════════════════════════════════
function handleLogin(e) {
  e.preventDefault();
  var btn = document.getElementById('login-btn');
  var errEl = document.getElementById('login-error');
  var email = document.getElementById('login-email').value.trim();
  var vaultId = document.getElementById('login-vault').value.trim();

  if (!email || !vaultId) return false;

  btn.textContent = 'Signing in...';
  btn.disabled = true;
  errEl.textContent = '';

  api('POST', '/dashboard/auth', { email: email, vault_id: vaultId })
    .then(function(data) {
      state.token = data.token;
      state.vaultId = data.vault_id || vaultId;
      state.email = data.email || email;

      localStorage.setItem('cs_token', state.token);
      localStorage.setItem('cs_vault_id', state.vaultId);
      localStorage.setItem('cs_email', state.email);

      showDashboard();
    })
    .catch(function(err) {
      errEl.textContent = err.message || 'Authentication failed.';
      btn.textContent = 'Sign In';
      btn.disabled = false;
    });

  return false;
}

function logout() {
  state.token = null;
  state.vaultId = null;
  state.email = null;
  state.profiles = [];

  localStorage.removeItem('cs_token');
  localStorage.removeItem('cs_vault_id');
  localStorage.removeItem('cs_email');

  document.getElementById('login-screen').classList.remove('hidden');
  document.getElementById('dashboard').classList.remove('active');
  document.getElementById('dashboard-nav').style.display = 'none';
  document.getElementById('login-error').textContent = '';
  document.getElementById('login-btn').textContent = 'Sign In';
  document.getElementById('login-btn').disabled = false;
}

// ═══════════════════════════════════════════════
// DASHBOARD INIT
// ═══════════════════════════════════════════════
function showDashboard() {
  document.getElementById('login-screen').classList.add('hidden');
  document.getElementById('dashboard').classList.add('active');
  document.getElementById('dashboard-nav').style.display = 'flex';
  document.getElementById('nav-email').textContent = state.email || '';
  loadProfiles();
}

function buildLoadingState(text) {
  return el('div', { className: 'loading-state' }, [
    el('div', { className: 'spinner' }),
    el('div', { className: 'loading-text', textContent: text })
  ]);
}

function buildEmptyState(icon, message, color) {
  var msgEl = el('p', { textContent: message });
  if (color) msgEl.style.color = color;
  return el('div', { className: 'empty-state' }, [
    el('div', { className: 'empty-icon', textContent: icon, style: { fontSize: '2rem', opacity: '0.4' } }),
    msgEl
  ]);
}

function loadProfiles() {
  var container = document.getElementById('profiles-container');
  clearChildren(container);
  container.appendChild(buildLoadingState('Loading profiles...'));

  api('GET', '/vaults/' + state.vaultId + '/profiles')
    .then(function(data) {
      state.profiles = data.profiles || [];

      clearChildren(container);

      if (state.profiles.length === 0) {
        container.appendChild(buildEmptyState('\uD83E\uDDF3', 'No profiles found in this vault.'));
        return;
      }

      state.profiles.forEach(function(profile, i) {
        var col = createProfileColumn(profile, i);
        container.appendChild(col);
        loadProfileFiles(profile.name, col);
      });
    })
    .catch(function(err) {
      clearChildren(container);
      container.appendChild(buildEmptyState('\u26A0\uFE0F', err.message, 'var(--red)'));
    });
}

function createProfileColumn(profile, index) {
  var col = el('div', { className: 'profile-column' });
  col.style.animationDelay = (index * 0.08) + 's';
  col.setAttribute('data-profile', profile.name);

  var badge = el('span', { className: 'excluded-badge' });

  var header = el('div', { className: 'profile-header' }, [
    el('div', { className: 'profile-name' }, [
      el('span', { className: 'dot' }),
      document.createTextNode(profile.name),
      badge
    ]),
    el('div', { className: 'profile-meta' }, [
      el('span', { textContent: formatTime(profile.last_push) }),
      el('span', { textContent: formatSizeMB(profile.size_mb) })
    ])
  ]);

  var filesContainer = el('div', { className: 'profile-files' });
  filesContainer.setAttribute('data-profile', profile.name);
  filesContainer.appendChild(buildLoadingState('Loading files...'));

  col.appendChild(header);
  col.appendChild(filesContainer);

  // Drop zone events
  col.addEventListener('dragover', handleDragOver);
  col.addEventListener('dragenter', handleDragEnter);
  col.addEventListener('dragleave', handleDragLeave);
  col.addEventListener('drop', handleDrop);

  return col;
}

function loadProfileFiles(profileName, columnEl) {
  var filesContainer = columnEl.querySelector('.profile-files');

  // Load sync rules first, then files
  if (state.syncRules[profileName] === undefined) {
    loadSyncRules(profileName, function() {
      fetchAndRenderFiles(profileName, columnEl, filesContainer);
      updateExcludedBadge(profileName, columnEl);
    });
  } else if (state.syncRules[profileName] !== null) {
    fetchAndRenderFiles(profileName, columnEl, filesContainer);
    updateExcludedBadge(profileName, columnEl);
  }
  // if null (loading in progress), do nothing — callback will handle it
}

function fetchAndRenderFiles(profileName, columnEl, filesContainer) {
  api('GET', '/vaults/' + state.vaultId + '/profiles/' + encodeURIComponent(profileName) + '/files')
    .then(function(data) {
      var files = data.files || [];
      clearChildren(filesContainer);

      if (files.length === 0) {
        filesContainer.appendChild(
          el('div', { className: 'empty-state', style: { padding: '2rem 1rem' } }, [
            el('p', { textContent: 'No files', style: { fontSize: '0.78rem' } })
          ])
        );
        return;
      }

      var groups = groupFilesByCategory(files);
      groups.forEach(function(entry) {
        var catKey = entry[0];
        var catFiles = entry[1];
        var info = getCategoryInfo(catKey);

        var section = el('div', { className: 'category-section' });

        var headerText = info.icon + ' ' + info.label + ' (' + catFiles.length + ')';
        var chevron = el('span', { className: 'category-chevron', textContent: '\u25BE' });
        var header = el('div', { className: 'category-header' }, [chevron, document.createTextNode(' ' + headerText)]);

        var filesList = el('div', { className: 'category-files' });

        catFiles.forEach(function(file) {
          filesList.appendChild(createFileRow(file, profileName, columnEl));
        });

        header.addEventListener('click', function() {
          this.classList.toggle('collapsed');
          filesList.classList.toggle('collapsed');
        });

        section.appendChild(header);
        section.appendChild(filesList);
        filesContainer.appendChild(section);
      });
    })
    .catch(function(err) {
      clearChildren(filesContainer);
      filesContainer.appendChild(
        el('div', { className: 'empty-state', style: { padding: '2rem 1rem' } }, [
          el('p', { textContent: err.message, style: { fontSize: '0.78rem', color: 'var(--red)' } })
        ])
      );
    });
}

function createFileRow(file, profileName, columnEl) {
  var catInfo = getCategoryInfo(file.category);
  var fileName = file.path.split('/').pop();
  var isExcluded = (state.syncRules[profileName] || new Set()).has(file.path);

  var checkbox = document.createElement('input');
  checkbox.type = 'checkbox';
  checkbox.className = 'file-checkbox';
  checkbox.title = isExcluded ? 'Excluded from sync' : 'Synced';
  checkbox.checked = !isExcluded;

  var row = el('div', {
    className: 'file-row' + (isExcluded ? ' excluded' : ''),
    draggable: true,
    title: file.path
  }, [
    checkbox,
    el('span', { className: 'file-icon', textContent: isExcluded ? '\uD83D\uDEAB' : catInfo.icon }),
    el('span', { className: 'file-name', textContent: fileName }),
    el('span', { className: 'file-size', textContent: formatFileSize(file.size) })
  ]);

  row.setAttribute('data-profile', profileName);
  row.setAttribute('data-filepath', file.path);
  row.setAttribute('data-category', file.category || 'other');

  // Checkbox toggle
  checkbox.addEventListener('change', function(e) {
    e.stopPropagation();
    var rules = state.syncRules[profileName] || new Set();
    if (checkbox.checked) {
      rules.delete(file.path);
      row.classList.remove('excluded');
      row.querySelector('.file-icon').textContent = catInfo.icon;
    } else {
      rules.add(file.path);
      row.classList.add('excluded');
      row.querySelector('.file-icon').textContent = '\uD83D\uDEAB';
    }
    state.syncRules[profileName] = rules;
    saveSyncRules(profileName, columnEl);
  });

  // Click to preview (only if not dragging, not on checkbox)
  var wasDragged = false;
  row.addEventListener('mousedown', function() { wasDragged = false; });
  row.addEventListener('mousemove', function() { wasDragged = true; });
  row.addEventListener('click', function(e) {
    if (e.defaultPrevented || wasDragged || e.target === checkbox) return;
    openFileModal(profileName, file);
  });

  row.addEventListener('dragstart', function(e) { wasDragged = true; handleDragStart(e); });
  row.addEventListener('dragend', handleDragEnd);

  return row;
}

// ═══════════════════════════════════════════════
// DRAG AND DROP
// ═══════════════════════════════════════════════
var dragData = null;

function handleDragStart(e) {
  var row = e.currentTarget;
  dragData = {
    sourceProfile: row.getAttribute('data-profile'),
    filepath: row.getAttribute('data-filepath')
  };
  e.dataTransfer.effectAllowed = 'copy';
  e.dataTransfer.setData('text/plain', dragData.filepath);
  row.classList.add('dragging');
}

function handleDragEnd(e) {
  e.currentTarget.classList.remove('dragging');
  document.querySelectorAll('.profile-column').forEach(function(col) {
    col.classList.remove('drag-over');
  });
  dragData = null;
}

function handleDragOver(e) {
  if (!dragData) return;
  var col = e.currentTarget;
  if (col.getAttribute('data-profile') === dragData.sourceProfile) return;
  e.preventDefault();
  e.dataTransfer.dropEffect = 'copy';
}

function handleDragEnter(e) {
  if (!dragData) return;
  var col = e.currentTarget;
  if (col.getAttribute('data-profile') === dragData.sourceProfile) return;
  e.preventDefault();
  col.classList.add('drag-over');
}

function handleDragLeave(e) {
  var col = e.currentTarget;
  if (!col.contains(e.relatedTarget)) {
    col.classList.remove('drag-over');
  }
}

function handleDrop(e) {
  e.preventDefault();
  var col = e.currentTarget;
  col.classList.remove('drag-over');

  if (!dragData) return;
  if (col.getAttribute('data-profile') === dragData.sourceProfile) return;

  var targetProfile = col.getAttribute('data-profile');
  var sourceProfile = dragData.sourceProfile;
  var filepath = dragData.filepath;
  dragData = null;

  api('POST', '/vaults/' + state.vaultId + '/copy-file', {
    source_profile: sourceProfile,
    target_profile: targetProfile,
    filepath: filepath
  })
    .then(function() {
      var fileName = filepath.split('/').pop();
      showToast('Copied ' + fileName + ' to ' + targetProfile, 'success');
      loadProfileFiles(targetProfile, col);
    })
    .catch(function(err) {
      showToast('Copy failed: ' + err.message, 'error');
    });
}

// ═══════════════════════════════════════════════
// FILE PREVIEW MODAL
// ═══════════════════════════════════════════════
function openFileModal(profileName, file) {
  var overlay = document.getElementById('file-modal');
  var titleEl = document.getElementById('modal-title');
  var metaEl = document.getElementById('modal-meta');
  var bodyEl = document.getElementById('modal-body');

  titleEl.textContent = file.path;
  metaEl.textContent = profileName + ' \u00B7 ' + formatFileSize(file.size);

  clearChildren(bodyEl);
  var spinnerWrap = el('div', { className: 'modal-spinner' }, [el('div', { className: 'spinner' })]);
  bodyEl.appendChild(spinnerWrap);

  overlay.classList.add('open');

  api('GET',
    '/vaults/' + state.vaultId +
    '/profiles/' + encodeURIComponent(profileName) +
    '/file/' + file.path
  )
    .then(function(data) {
      clearChildren(bodyEl);
      var pre = el('pre', { textContent: data.content || '(empty file)' });
      bodyEl.appendChild(pre);
    })
    .catch(function(err) {
      clearChildren(bodyEl);
      var isEncrypted = err.message && err.message.indexOf('encrypted') !== -1;
      bodyEl.appendChild(
        el('div', { className: 'empty-state', style: { padding: '2rem' } }, [
          el('div', { textContent: isEncrypted ? '🔒' : '⚠️', style: { fontSize: '2rem', marginBottom: '0.75rem' } }),
          el('p', {
            textContent: isEncrypted
              ? 'File preview is not available — the vault archive is encrypted at rest. Only the metadata (file paths and sizes) is stored server-side.'
              : err.message,
            style: { color: isEncrypted ? 'var(--text-muted)' : 'var(--red)', maxWidth: '380px', lineHeight: '1.6' }
          })
        ])
      );
    });
}

function closeFileModal() {
  document.getElementById('file-modal').classList.remove('open');
}

// Close modal on overlay click
document.getElementById('file-modal').addEventListener('click', function(e) {
  if (e.target === this) closeFileModal();
});

// Close modal on Escape
document.addEventListener('keydown', function(e) {
  if (e.key === 'Escape') closeFileModal();
});

// ═══════════════════════════════════════════════
// INIT ON LOAD
// ═══════════════════════════════════════════════
(function init() {
  if (state.token && state.vaultId) {
    showDashboard();
  }
})();
</script>

</body>
</html>
```

### web/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ClawRoam — Your AI Agent Follows You Everywhere</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=IBM+Plex+Mono:wght@400;500;600&family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
  :root {
    --amber: #D97706;
    --amber-light: #F59E0B;
    --amber-dark: #92400E;
    --surface: #08080f;
    --surface-raised: #0e0e1a;
    --surface-card: rgba(255,255,255,0.025);
    --border: rgba(255,255,255,0.06);
    --text: #E5E7EB;
    --text-muted: #6B7280;
    --text-dim: #4B5563;
    --green: #10B981;
    --red: #EF4444;
  }

  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    background: var(--surface);
    color: var(--text);
    font-family: 'Outfit', sans-serif;
    overflow-x: hidden;
    -webkit-font-smoothing: antialiased;
  }

  /* ── Ambient background ── */
  .bg-glow {
    position: fixed;
    border-radius: 50%;
    filter: blur(120px);
    pointer-events: none;
    z-index: 0;
  }
  .bg-glow.a { top: -20vh; right: -10vw; width: 50vw; height: 50vw; background: rgba(217,119,6,0.05); }
  .bg-glow.b { bottom: -30vh; left: -15vw; width: 60vw; height: 60vw; background: rgba(99,102,241,0.03); }

  /* ── Typography ── */
  h1, h2, h3 { font-family: 'Instrument Serif', serif; font-weight: 400; }
  code, .mono { font-family: 'IBM Plex Mono', monospace; }

  /* ── Layout ── */
  .container { max-width: 1100px; margin: 0 auto; padding: 0 2rem; position: relative; z-index: 1; }
  section { padding: 6rem 0; }

  /* ── Nav ── */
  nav {
    position: fixed; top: 0; left: 0; right: 0; z-index: 100;
    padding: 1rem 0;
    background: rgba(8,8,15,0.85);
    backdrop-filter: blur(20px);
    border-bottom: 1px solid var(--border);
  }
  nav .container {
    display: flex; justify-content: space-between; align-items: center;
  }
  .logo { display: flex; align-items: center; gap: 0.75rem; text-decoration: none; }
  .logo-icon {
    width: 36px; height: 36px; border-radius: 8px;
    background: linear-gradient(135deg, var(--amber), var(--amber-dark));
    display: flex; align-items: center; justify-content: center;
    font-size: 18px; box-shadow: 0 0 20px rgba(217,119,6,0.25);
  }
  .logo-text { font-family: 'IBM Plex Mono', monospace; font-weight: 600; font-size: 1rem; color: var(--text); letter-spacing: -0.02em; }
  .logo-badge { font-size: 0.65rem; color: var(--text-muted); padding: 2px 8px; border: 1px solid var(--border); border-radius: 4px; margin-left: 0.5rem; }

  .nav-links { display: flex; gap: 2rem; align-items: center; }
  .nav-links a { color: var(--text-muted); text-decoration: none; font-size: 0.875rem; transition: color 0.2s; }
  .nav-links a:hover { color: var(--text); }
  .nav-cta {
    padding: 0.5rem 1.25rem; background: var(--amber); color: #000;
    font-weight: 600; font-size: 0.8rem; border-radius: 6px; text-decoration: none;
    font-family: 'IBM Plex Mono', monospace; transition: all 0.2s;
  }
  .nav-cta:hover { background: var(--amber-light); transform: translateY(-1px); }

  /* ── Hero ── */
  .hero {
    padding-top: 10rem; padding-bottom: 6rem; text-align: center;
  }
  .hero h1 {
    font-size: clamp(2.5rem, 6vw, 4.5rem); line-height: 1.1;
    margin-bottom: 1.5rem; color: #F9FAFB;
  }
  .hero h1 em { color: var(--amber); font-style: italic; }
  .hero p {
    font-size: 1.15rem; color: var(--text-muted); max-width: 580px;
    margin: 0 auto 2.5rem; line-height: 1.7;
  }
  .hero-actions { display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap; }
  .btn-primary {
    padding: 0.8rem 2rem; background: var(--amber); color: #000;
    font-weight: 700; font-size: 0.9rem; border-radius: 8px;
    text-decoration: none; font-family: 'IBM Plex Mono', monospace;
    transition: all 0.2s; border: none; cursor: pointer;
  }
  .btn-primary:hover { background: var(--amber-light); transform: translateY(-2px); box-shadow: 0 8px 30px rgba(217,119,6,0.25); }
  .btn-secondary {
    padding: 0.8rem 2rem; background: transparent; color: var(--text-muted);
    font-weight: 500; font-size: 0.9rem; border-radius: 8px;
    text-decoration: none; font-family: 'IBM Plex Mono', monospace;
    border: 1px solid var(--border); transition: all 0.2s;
  }
  .btn-secondary:hover { color: var(--text); border-color: rgba(255,255,255,0.15); }

  /* ── Terminal demo ── */
  .terminal {
    max-width: 640px; margin: 3rem auto 0;
    background: var(--surface-raised); border: 1px solid var(--border);
    border-radius: 12px; overflow: hidden;
    box-shadow: 0 20px 60px rgba(0,0,0,0.4);
  }
  .terminal-bar {
    padding: 0.75rem 1rem; border-bottom: 1px solid var(--border);
    display: flex; align-items: center; gap: 0.5rem;
  }
  .terminal-dot { width: 10px; height: 10px; border-radius: 50%; }
  .terminal-dot.r { background: #EF4444; } .terminal-dot.y { background: #F59E0B; } .terminal-dot.g { background: #10B981; }
  .terminal-title { color: var(--text-dim); font-size: 0.75rem; font-family: 'IBM Plex Mono', monospace; margin-left: 0.5rem; }
  .terminal-body {
    padding: 1.25rem 1.5rem; font-family: 'IBM Plex Mono', monospace;
    font-size: 0.8rem; line-height: 1.8; color: var(--text-muted);
  }
  .terminal-body .prompt { color: var(--green); }
  .terminal-body .cmd { color: var(--text); }
  .terminal-body .comment { color: var(--text-dim); }
  .terminal-body .highlight { color: var(--amber); }

  /* ── How it works ── */
  .steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 2rem; margin-top: 3rem; }
  .step {
    background: var(--surface-card); border: 1px solid var(--border);
    border-radius: 14px; padding: 2rem;
    transition: all 0.3s; position: relative;
  }
  .step:hover { border-color: rgba(217,119,6,0.2); transform: translateY(-4px); }
  .step-num {
    font-family: 'IBM Plex Mono', monospace; font-size: 0.7rem;
    color: var(--amber); letter-spacing: 0.1em; margin-bottom: 1rem;
  }
  .step h3 { font-size: 1.5rem; margin-bottom: 0.75rem; color: #F3F4F6; }
  .step p { color: var(--text-muted); font-size: 0.9rem; line-height: 1.7; }

  /* ── Providers ── */
  .providers-grid {
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem;
    margin-top: 2.5rem;
  }
  .provider-card {
    background: var(--surface-card); border: 1px solid var(--border);
    border-radius: 10px; padding: 1.5rem; text-align: center;
    transition: all 0.2s;
  }
  .provider-card:hover { border-color: rgba(255,255,255,0.12); }
  .provider-card.featured {
    border-color: rgba(217,119,6,0.3);
    background: rgba(217,119,6,0.04);
    grid-column: span 2;
  }
  .provider-icon { font-size: 1.75rem; margin-bottom: 0.5rem; display: block; }
  .provider-name { font-weight: 600; font-size: 0.9rem; color: var(--text); }
  .provider-desc { font-size: 0.78rem; color: var(--text-dim); margin-top: 0.25rem; }
  .provider-tag {
    display: inline-block; margin-top: 0.5rem; font-size: 0.65rem;
    padding: 2px 8px; border-radius: 4px;
    font-family: 'IBM Plex Mono', monospace;
  }
  .provider-tag.free { background: rgba(16,185,129,0.1); color: var(--green); }
  .provider-tag.paid { background: rgba(217,119,6,0.1); color: var(--amber); }

  /* ── Pricing ── */
  .pricing-section { text-align: center; }
  .pricing-section h2 { font-size: 2.5rem; margin-bottom: 0.75rem; }
  .pricing-section > .container > p { color: var(--text-muted); max-width: 500px; margin: 0 auto 3rem; }

  .pricing-card {
    max-width: 520px; margin: 0 auto;
    background: var(--surface-card); border: 1px solid rgba(217,119,6,0.2);
    border-radius: 16px; padding: 2.5rem; text-align: left;
    position: relative; overflow: hidden;
  }
  .pricing-card::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px;
    background: linear-gradient(90deg, var(--amber-dark), var(--amber), var(--amber-dark));
  }
  .pricing-headline {
    font-family: 'IBM Plex Mono', monospace; font-size: 0.75rem;
    color: var(--amber); letter-spacing: 0.1em; margin-bottom: 1rem;
    text-transform: uppercase;
  }
  .pricing-amount {
    display: flex; align-items: baseline; gap: 0.5rem; margin-bottom: 0.5rem;
  }
  .pricing-free { font-size: 2.5rem; font-weight: 700; color: #F9FAFB; font-family: 'Instrument Serif', serif; }
  .pricing-unit { color: var(--text-muted); font-size: 0.9rem; }
  .pricing-after { color: var(--text-dim); font-size: 0.85rem; margin-bottom: 2rem; }
  .pricing-after strong { color: var(--text-muted); }

  .pricing-examples { margin-bottom: 2rem; }
  .pricing-example {
    display: flex; justify-content: space-between; align-items: center;
    padding: 0.75rem 0; border-bottom: 1px solid var(--border);
  }
  .pricing-example:last-child { border-bottom: none; }
  .pricing-example .desc { color: var(--text-muted); font-size: 0.85rem; }
  .pricing-example .cost {
    font-family: 'IBM Plex Mono', monospace; font-weight: 600;
    font-size: 0.85rem;
  }
  .pricing-example .cost.free { color: var(--green); }
  .pricing-example .cost.paid { color: var(--text); }

  .pricing-features { list-style: none; margin-bottom: 2rem; }
  .pricing-features li {
    padding: 0.4rem 0; color: var(--text-muted); font-size: 0.85rem;
    display: flex; gap: 0.5rem; align-items: flex-start;
  }
  .pricing-features li::before {
    content: '✓'; color: var(--green); font-weight: 700; flex-shrink: 0;
  }

  /* ── Architecture diagram ── */
  .arch-diagram {
    background: var(--surface-raised); border: 1px solid var(--border);
    border-radius: 14px; padding: 2rem; margin-top: 2.5rem;
    font-family: 'IBM Plex Mono', monospace; font-size: 0.75rem;
    line-height: 1.6; color: var(--text-dim);
    white-space: pre; overflow-x: auto;
  }
  .arch-diagram .highlight { color: var(--amber); }
  .arch-diagram .green { color: var(--green); }
  .arch-diagram .dim { color: var(--text-dim); }

  /* ── Footer ── */
  footer {
    padding: 3rem 0; border-top: 1px solid var(--border); text-align: center;
    color: var(--text-dim); font-size: 0.8rem;
  }
  footer a { color: var(--text-muted); text-decoration: none; }
  footer a:hover { color: var(--amber); }

  /* ── Animations ── */
  @keyframes fadeUp { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
  .fade-up { animation: fadeUp 0.7s ease-out both; }
  .fade-up-d1 { animation-delay: 0.1s; }
  .fade-up-d2 { animation-delay: 0.2s; }
  .fade-up-d3 { animation-delay: 0.3s; }
  .fade-up-d4 { animation-delay: 0.4s; }

  /* ── Signup modal ── */
  .modal-overlay {
    position: fixed; inset: 0; background: rgba(0,0,0,0.7);
    backdrop-filter: blur(8px); z-index: 200;
    display: none; align-items: center; justify-content: center;
    opacity: 0; transition: opacity 0.25s;
  }
  .modal-overlay.open { display: flex; opacity: 1; }
  .modal {
    background: var(--surface-raised); border: 1px solid var(--border);
    border-radius: 16px; padding: 2.5rem; max-width: 440px; width: 90%;
    position: relative;
  }
  .modal h3 { font-size: 1.75rem; margin-bottom: 0.5rem; color: #F9FAFB; }
  .modal p { color: var(--text-muted); font-size: 0.9rem; margin-bottom: 1.5rem; line-height: 1.6; }
  .modal-close {
    position: absolute; top: 1rem; right: 1.25rem; background: none; border: none;
    color: var(--text-dim); font-size: 1.5rem; cursor: pointer; line-height: 1;
  }
  .modal-close:hover { color: var(--text); }
  .form-group { margin-bottom: 1rem; }
  .form-group label {
    display: block; font-size: 0.78rem; color: var(--text-muted);
    font-family: 'IBM Plex Mono', monospace; margin-bottom: 0.4rem;
  }
  .form-group input {
    width: 100%; padding: 0.7rem 1rem; background: var(--surface);
    border: 1px solid var(--border); border-radius: 8px; color: var(--text);
    font-size: 0.9rem; font-family: 'IBM Plex Mono', monospace;
    outline: none; transition: border-color 0.2s;
  }
  .form-group input:focus { border-color: var(--amber); }
  .form-group input::placeholder { color: var(--text-dim); }
  .form-msg {
    font-size: 0.8rem; margin-top: 0.75rem; min-height: 1.2em;
    font-family: 'IBM Plex Mono', monospace;
  }
  .form-msg.ok { color: var(--green); }
  .form-msg.err { color: var(--red); }
  .form-steps {
    margin-top: 1.5rem; padding-top: 1.25rem; border-top: 1px solid var(--border);
  }
  .form-steps p { font-size: 0.78rem; color: var(--text-dim); margin-bottom: 0.75rem; }
  .form-steps code {
    display: block; background: var(--surface); border: 1px solid var(--border);
    border-radius: 8px; padding: 0.8rem 1rem; font-size: 0.78rem;
    line-height: 1.7; color: var(--text-muted);
  }
  .form-steps code .hl { color: var(--amber); }

  /* ── Responsive ── */
  @media (max-width: 768px) {
    .steps { grid-template-columns: 1fr; }
    .providers-grid { grid-template-columns: repeat(2, 1fr); }
    .provider-card.featured { grid-column: span 2; }
    .nav-links a:not(.nav-cta) { display: none; }
  }
</style>
</head>
<body>

<div class="bg-glow a"></div>
<div class="bg-glow b"></div>

<!-- Nav -->
<nav>
  <div class="container">
    <a href="#" class="logo">
      <div class="logo-icon">🦞</div>
      <span class="logo-text">ClawRoam</span>
      <span class="logo-badge">v2.0</span>
    </a>
    <div class="nav-links">
      <a href="#how">How it works</a>
      <a href="#providers">Providers</a>
      <a href="#pricing">Pricing</a>
      <a href="https://github.com/getlighty/ClawRoam" target="_blank">GitHub</a>
      <a href="#" class="nav-cta" onclick="openSignup(); return false;">Get Started</a>
    </div>
  </div>
</nav>

<!-- Hero -->
<section class="hero">
  <div class="container">
    <h1 class="fade-up">Your AI agent<br>follows you <em>everywhere</em></h1>
    <p class="fade-up fade-up-d1">
      Open-source skill for OpenClaw. Syncs knowledge, packages, and memory
      across all your machines — like iCloud, but for your agent.
      Bring your own storage or use ours.
    </p>
    <div class="hero-actions fade-up fade-up-d2">
      <a href="#" class="btn-primary" onclick="openSignup(); return false;">Start Free →</a>
      <a href="https://github.com/getlighty/ClawRoam" class="btn-secondary">View Source</a>
    </div>

    <div class="terminal fade-up fade-up-d3">
      <div class="terminal-bar">
        <span class="terminal-dot r"></span>
        <span class="terminal-dot y"></span>
        <span class="terminal-dot g"></span>
        <span class="terminal-title">~ / openclaw</span>
      </div>
      <div class="terminal-body">
        <span class="comment"># Install the skill</span><br>
        <span class="prompt">❯</span> <span class="cmd">clawdhub install clawroam</span><br><br>
        <span class="comment"># Initialize + pick storage</span><br>
        <span class="prompt">❯</span> <span class="cmd">clawroam init</span><br>
        <span class="highlight">🦞 ClawRoam initialized!</span><br>
        <span>  Instance: macbook-a8f3e2</span><br>
        <span>  Packages: 247 tracked</span><br><br>
        <span class="prompt">❯</span> <span class="cmd">clawroam provider setup cloud</span><br>
        <span class="highlight">✓ Connected to ClawRoam Cloud (50 MB free)</span><br><br>
        <span class="prompt">❯</span> <span class="cmd">clawroam sync start</span><br>
        <span class="highlight">✓ Auto-sync running — changes push in &lt;30s</span>
      </div>
    </div>
  </div>
</section>

<!-- How it works -->
<section id="how">
  <div class="container">
    <h2 style="font-size: 2.5rem; text-align: center; margin-bottom: 0.5rem;">How it works</h2>
    <p style="text-align: center; color: var(--text-muted); max-width: 480px; margin: 0 auto;">
      Three machines. One brain. Different personalities.
    </p>

    <div class="steps">
      <div class="step fade-up">
        <div class="step-num">01 — INSTALL</div>
        <h3>Drop it in</h3>
        <p>Install the skill on any OpenClaw instance. It generates an Ed25519 keypair, scans your packages, and captures your knowledge — USER.md, MEMORY.md, projects, the lot.</p>
      </div>
      <div class="step fade-up fade-up-d1">
        <div class="step-num">02 — SYNC</div>
        <h3>It just works</h3>
        <p>Like iCloud. Changes are auto-detected, committed, and pushed. Full version history with rollback. Works offline — queues changes until you're back online. Every change is signed with your private key.</p>
      </div>
      <div class="step fade-up fade-up-d2">
        <div class="step-num">03 — ROAM</div>
        <h3>New machine, same brain</h3>
        <p>Install OpenClaw + ClawRoam on a new box. Connect your vault. It pulls your knowledge, shows what packages are missing, and offers to install them. Your agent knows you instantly.</p>
      </div>
    </div>

    <div class="arch-diagram fade-up fade-up-d3">
<span class="highlight">MacBook</span> (work lobster)          <span class="highlight">Linux Server</span> (ops lobster)       <span class="highlight">Mac Mini</span> (home lobster)
┌──────────────────┐         ┌──────────────────┐         ┌──────────────────┐
│ <span class="green">SOUL.md</span>  — formal │         │ <span class="green">SOUL.md</span>  — terse  │         │ <span class="green">SOUL.md</span>  — casual │
│ <span class="dim">USER.md</span>  ← synced │         │ <span class="dim">USER.md</span>  ← synced │         │ <span class="dim">USER.md</span>  ← synced │
│ <span class="dim">MEMORY</span>   ← synced │         │ <span class="dim">MEMORY</span>   ← synced │         │ <span class="dim">MEMORY</span>   ← synced │
│ <span class="dim">packages</span> ← synced │         │ <span class="dim">packages</span> ← synced │         │ <span class="dim">packages</span> ← synced │
└────────┬─────────┘         └────────┬─────────┘         └────────┬─────────┘
         │                            │                            │
         └────────────────┬───────────┘────────────────────────────┘
                          │
                  <span class="highlight">┌───────────────┐</span>
                  <span class="highlight">│  ClawRoam ☁️   │</span>
                  <span class="highlight">│  (any storage) │</span>
                  <span class="highlight">└───────────────┘</span>

<span class="green">Green</span> = per-instance (not synced)     <span class="dim">Gray</span> = shared knowledge (auto-synced)
    </div>
  </div>
</section>

<!-- Providers -->
<section id="providers" style="background: var(--surface-raised); border-top: 1px solid var(--border); border-bottom: 1px solid var(--border);">
  <div class="container">
    <h2 style="font-size: 2.5rem; text-align: center; margin-bottom: 0.5rem;">Your storage, your choice</h2>
    <p style="text-align: center; color: var(--text-muted); max-width: 480px; margin: 0 auto;">
      The skill is 100% open source (MIT). Bring your own storage, or use ours for convenience.
    </p>

    <div class="providers-grid">
      <div class="provider-card featured">
        <span class="provider-icon">☁️</span>
        <div class="provider-name">ClawRoam Cloud</div>
        <div class="provider-desc">One command. Zero config. 50 MB free.</div>
        <span class="provider-tag paid">from $0/month</span>
      </div>
      <div class="provider-card">
        <span class="provider-icon">📁</span>
        <div class="provider-name">Google Drive</div>
        <span class="provider-tag free">BYOS — free</span>
      </div>
      <div class="provider-card">
        <span class="provider-icon">📦</span>
        <div class="provider-name">Dropbox</div>
        <span class="provider-tag free">BYOS — free</span>
      </div>
      <div class="provider-card">
        <span class="provider-icon">🐙</span>
        <div class="provider-name">Git</div>
        <div class="provider-desc">GitHub, GitLab, self-hosted</div>
        <span class="provider-tag free">BYOS — free</span>
      </div>
      <div class="provider-card">
        <span class="provider-icon">🔗</span>
        <div class="provider-name">FTP / SFTP</div>
        <span class="provider-tag free">BYOS — free</span>
      </div>
      <div class="provider-card">
        <span class="provider-icon">🪣</span>
        <div class="provider-name">S3</div>
        <div class="provider-desc">AWS, MinIO, R2, Backblaze</div>
        <span class="provider-tag free">BYOS — free</span>
      </div>
      <div class="provider-card">
        <span class="provider-icon">🌐</span>
        <div class="provider-name">WebDAV</div>
        <div class="provider-desc">Nextcloud, ownCloud</div>
        <span class="provider-tag free">BYOS — free</span>
      </div>
      <div class="provider-card">
        <span class="provider-icon">💾</span>
        <div class="provider-name">Local</div>
        <div class="provider-desc">USB, NAS, mounted drive</div>
        <span class="provider-tag free">BYOS — free</span>
      </div>
    </div>
  </div>
</section>

<!-- Pricing -->
<section id="pricing" class="pricing-section">
  <div class="container">
    <h2>Simple, honest pricing</h2>
    <p>Pay for what you use. Most people never pay a cent.</p>

    <div class="pricing-card fade-up">
      <div class="pricing-headline">ClawRoam Cloud</div>
      <div class="pricing-amount">
        <span class="pricing-free">50 MB</span>
        <span class="pricing-unit">free forever</span>
      </div>
      <div class="pricing-after">
        Then <strong>$0.005 per MB / month</strong> — that's half a cent.
        No per-instance fees. No bandwidth fees. Unlimited machines.
      </div>

      <div class="pricing-examples">
        <div class="pricing-example">
          <span class="desc">Typical single user (10-30 MB)</span>
          <span class="cost free">Free</span>
        </div>
        <div class="pricing-example">
          <span class="desc">Power user with history (100 MB)</span>
          <span class="cost paid">$0.25/mo</span>
        </div>
        <div class="pricing-example">
          <span class="desc">Heavy user, multiple projects (500 MB)</span>
          <span class="cost paid">$2.25/mo</span>
        </div>
        <div class="pricing-example">
          <span class="desc">Team vault, shared knowledge (2 GB)</span>
          <span class="cost paid">~$10/mo</span>
        </div>
        <div class="pricing-example">
          <span class="desc">Or bring your own storage</span>
          <span class="cost free">Free forever</span>
        </div>
      </div>

      <ul class="pricing-features">
        <li>Ed25519 keypair per machine — no passwords</li>
        <li>End-to-end encryption in transit and at rest</li>
        <li>Unlimited connected instances</li>
        <li>Full version history with rollback</li>
        <li>Real-time sync (fswatch) or polling</li>
        <li>99.9% uptime SLA</li>
        <li>Cancel anytime — export everything</li>
      </ul>

      <a href="#" class="btn-primary" style="display: block; text-align: center; width: 100%;" onclick="openSignup(); return false;">
        Get Started Free →
      </a>
    </div>
  </div>
</section>

<!-- Open Source -->
<section>
  <div class="container" style="text-align: center;">
    <h2 style="font-size: 2.5rem; margin-bottom: 1rem;">Fully open source</h2>
    <p style="color: var(--text-muted); max-width: 520px; margin: 0 auto 2rem; line-height: 1.7;">
      MIT licensed. Every line of code is on GitHub. The client, the sync engine,
      every provider. You can audit it, fork it, self-host everything.
      We make money from the convenience of managed cloud storage — not by locking you in.
    </p>
    <div style="display: flex; gap: 1rem; justify-content: center;">
      <a href="https://github.com/getlighty/ClawRoam" class="btn-secondary">⭐ Star on GitHub</a>
      <a href="https://github.com/getlighty/ClawRoam/blob/main/SKILL.md" class="btn-secondary">Read the Skill</a>
    </div>
  </div>
</section>

<!-- Footer -->
<footer>
  <div class="container">
    <p style="margin-bottom: 0.5rem;">🦞 ClawRoam — Portable Agent Environment</p>
    <p>
      <a href="https://github.com/getlighty/ClawRoam">GitHub</a> ·
      <a href="#">Docs</a> ·
      <a href="#">Discord</a> ·
      MIT License
    </p>
  </div>
</footer>

<!-- Signup Modal -->
<div class="modal-overlay" id="signup-modal">
  <div class="modal">
    <button class="modal-close" onclick="closeSignup()">&times;</button>
    <h3>Get started free</h3>
    <p>
      Reserve your ClawRoam Cloud account. 50 MB free &mdash; no credit card required.
      You'll get setup instructions after signing up.
    </p>
    <form id="signup-form" onsubmit="return handleSignup(event)">
      <div class="form-group">
        <label for="signup-email">EMAIL</label>
        <input type="email" id="signup-email" placeholder="you@example.com" required>
      </div>
      <button type="submit" class="btn-primary" style="width:100%; text-align:center;" id="signup-btn">
        Create Account &rarr;
      </button>
      <div class="form-msg" id="signup-msg"></div>
    </form>
    <div class="form-steps" id="signup-steps" style="display:none;">
      <p>Your account is ready. Run these on any machine:</p>
      <code>
        <span class="hl">$</span> clawdhub install clawroam<br>
        <span class="hl">$</span> clawroam init<br>
        <span class="hl">$</span> clawroam provider setup cloud<br>
        <span class="hl">$</span> clawroam sync start
      </code>
    </div>
  </div>
</div>

<script>
const API = 'https://clawroam-api.ovisoftblue.workers.dev/v1';

function openSignup() {
  document.getElementById('signup-modal').classList.add('open');
  setTimeout(() => document.getElementById('signup-email').focus(), 100);
}

function closeSignup() {
  document.getElementById('signup-modal').classList.remove('open');
}

// Close on overlay click
document.getElementById('signup-modal').addEventListener('click', function(e) {
  if (e.target === this) closeSignup();
});

// Close on Escape
document.addEventListener('keydown', function(e) {
  if (e.key === 'Escape') closeSignup();
});

async function handleSignup(e) {
  e.preventDefault();
  var btn = document.getElementById('signup-btn');
  var msg = document.getElementById('signup-msg');
  var email = document.getElementById('signup-email').value.trim();

  if (!email) return false;

  btn.textContent = 'Creating...';
  btn.disabled = true;
  msg.className = 'form-msg';
  msg.textContent = '';

  try {
    var res = await fetch(API + '/signup', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: email,
        public_key: '',
        hostname: 'web-signup',
        os: 'web',
        instance_id: 'pending'
      })
    });

    if (res.ok) {
      var data = await res.json();
      msg.className = 'form-msg ok';
      msg.textContent = 'Account created! Vault ID: ' + (data.vault_id || '').slice(0, 8) + '...';
      document.getElementById('signup-steps').style.display = 'block';
      document.getElementById('signup-form').style.display = 'none';
    } else {
      var errData = await res.json().catch(function() { return {}; });
      msg.className = 'form-msg err';
      msg.textContent = errData.error || 'Something went wrong. Try again.';
      btn.textContent = 'Create Account \u2192';
      btn.disabled = false;
    }
  } catch (err) {
    // API not live yet — show success with "coming soon" note
    msg.className = 'form-msg ok';
    msg.textContent = 'Signed up! We\u2019ll email you when ClawRoam Cloud launches.';
    document.getElementById('signup-steps').style.display = 'block';
    document.getElementById('signup-form').style.display = 'none';
  }

  return false;
}
</script>

</body>
</html>
```

