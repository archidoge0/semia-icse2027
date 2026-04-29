# ClawKeep — Agent Skill

> Git-powered versioned backups for your workspace. Every change tracked, every state recoverable.

## Overview

ClawKeep gives you version-controlled backups of your workspace files. You can go back to any point in time if something goes wrong — a bad memory update, corrupted config, accidental deletion.

## Prerequisites

ClawKeep must be installed globally:
```bash
npm install -g clawkeep
```

Verify: `clawkeep --version`

## Setup (One Time)

Initialize ClawKeep on your workspace:

```bash
cd /path/to/your/workspace
clawkeep init
```

This creates:
- `.clawkeep/config.json` — minimal config
- `.clawkeepignore` — patterns for files to skip (node_modules, .env, logs, etc.)
- `.gitignore` — auto-synced from .clawkeepignore
- An initial snapshot of all tracked files

## Taking Snapshots

### Watch Daemon (Recommended)

Start a background daemon that auto-snapshots on every file change:

```bash
clawkeep watch --daemon -d /path/to/workspace --interval 10000
```

- Runs in background, survives terminal close
- Debounces writes (default 10s) to avoid spam commits
- Stop with: `clawkeep watch --stop -d /path/to/workspace`

### Manual Snapshots

```bash
# Quick snapshot (only commits if files changed)
clawkeep snap -d /path/to/workspace -q

# Named snapshot
clawkeep snap -d /path/to/workspace -m "before risky changes"
```

## Recovery

```bash
# See available snapshots
clawkeep log -d /path/to/workspace

# Restore to a specific snapshot (non-destructive — creates new commit)
clawkeep restore <hash> -d /path/to/workspace

# Restore to N snapshots ago
clawkeep restore HEAD~3 -d /path/to/workspace
```

Restores are safe — they check out the old state and commit it as a new snapshot. Your full history is preserved.

## Checking Status

```bash
# Quick status
clawkeep status -d /path/to/workspace

# See what changed since last snapshot
clawkeep diff -d /path/to/workspace

# View timeline
clawkeep log -d /path/to/workspace -n 10
```

## Ignore Patterns

Edit `.clawkeepignore` in your workspace root to exclude files from tracking. Patterns are auto-synced to `.gitignore`.

## Web Dashboard

```bash
clawkeep ui --daemon -d /path/to/workspace --port 3333
```

Visual timeline, file browser with time-travel, side-by-side diffs, one-click restore. Token-based auth is auto-generated.

## Encrypted Backup Targets

For off-site encrypted backups, choose a target and follow its dedicated skill:

| Target | Skill | Description |
|---|---|---|
| **Local path** | [skills/local/SKILL.md](local/SKILL.md) | NAS, USB drive, external disk, network share |
| **S3 / R2** | [skills/s3/SKILL.md](s3/SKILL.md) | Cloudflare R2, AWS S3, Backblaze B2, MinIO, Wasabi |
| **ClawKeep Cloud** | [skills/clawkeep-cloud/SKILL.md](clawkeep-cloud/SKILL.md) | Managed zero-knowledge backup with browser-based setup |

All targets use AES-256-GCM encryption. Your backup destination only sees opaque `.enc` chunk files — no file names, no metadata, no structure.

## Quick Reference

| Action | Command |
|---|---|
| Initialize | `clawkeep init -d <dir>` |
| Auto-backup daemon | `clawkeep watch --daemon -d <dir>` |
| Stop daemon | `clawkeep watch --stop -d <dir>` |
| Manual backup | `clawkeep snap -d <dir> -m "message"` |
| View history | `clawkeep log -d <dir>` |
| Restore | `clawkeep restore <hash> -d <dir>` |
| See changes | `clawkeep diff -d <dir>` |
| Launch dashboard | `clawkeep ui --daemon -d <dir> --port 3333` |
| Stop dashboard | `clawkeep ui --stop -d <dir>` |
| Export encrypted | `clawkeep export -d <dir> -p "password"` |

## [Additional Markdown]

### clawkeep-cloud/SKILL.md

# ClawKeep Cloud Skill

Encrypted backup storage with zero-knowledge encryption. Your keys, your data.

## When to Use

- Backing up agent workspaces, memory files, configs
- Syncing state across machines
- Point-in-time restore of any file
- Secure off-site backups without trusting the provider

## Prerequisites

1. ClawKeep CLI installed (`npm install -g clawkeep`)
2. ClawKeep Cloud account at https://clawkeep.com

## Quick Setup (Keyless Daemon)

One command connects everything — **no password in environment needed**:

```bash
# Opens browser → login → set encryption password in browser
clawkeep cloud setup

# Start auto-sync daemon (NO CLAWKEEP_PASSWORD needed!)
clawkeep watch --sync --daemon
```

The encryption password is set in the browser during setup. The CLI receives only encrypted key material — it never sees your plaintext password.

## Full Setup Flow

### 1. Connect to Cloud (Browser Flow)

```bash
clawkeep cloud setup
# -> Opens browser
# -> Login/Register
# -> Set your encryption password in the browser
# -> Click Connect
# -> CLI receives encrypted key material
```

**Security:** The password is derived into an encryption key in your browser. The plaintext password never leaves the browser, never hits the API, and the CLI never sees it.

### 2. Start Auto-Sync Daemon

```bash
# No password environment variable needed!
clawkeep watch --sync --daemon

# Works with PM2, systemd, or any process manager
pm2 start "clawkeep watch --sync" --name clawkeep-watch
pm2 save
```

### 3. Verify Status

```bash
clawkeep status
clawkeep cloud status
```

## Headless Setup (CI/Agents)

For environments without a browser:

```bash
# Use API key + workspace (password still set via browser first)
clawkeep cloud setup --api-key ck_live_xxxxx --workspace ws_xxxxx
```

## Common Operations

### Sync

```bash
# Manual sync (no password needed if cloud setup done)
clawkeep backup sync

# Check sync status
clawkeep backup status

# Compact backup chunks (reclaim space)
clawkeep backup compact
```

### Cloud Status

```bash
# Show connection info
clawkeep cloud status

# Disconnect from cloud
clawkeep cloud logout
```

### Restore

```bash
# List backup history
clawkeep log

# Restore from a backup snapshot
clawkeep restore <hash>
```

## Agent Integration

Add to your agent's startup sequence:

```bash
# One-time setup (human does this in browser)
clawkeep cloud setup

# Start auto-backup daemon (no password needed!)
pm2 start "clawkeep watch --sync --interval 10000 -d /path/to/workspace" --name clawkeep-watch
pm2 save
```

## Local/S3 Targets (Non-Cloud)

For local path or S3 targets, set the password once:

```bash
# Set password (stores encrypted key material)
clawkeep backup set-password

# Configure target
clawkeep backup local /mnt/nas/backups
# or
clawkeep backup s3 --endpoint https://... --bucket my-backups

# Start daemon (no password in env needed after set-password)
clawkeep watch --sync --daemon
```

## Troubleshooting

### "No encrypted key material found"

Run the cloud setup again:
```bash
clawkeep cloud setup
```

### "Cannot decrypt chunk" 

Password mismatch. You may need to re-run cloud setup if the password was changed.

### Watch daemon not syncing

Check PM2 logs:
```bash
pm2 logs clawkeep-watch
```

## Security Notes

- **Zero-knowledge:** Server stores only encrypted chunks
- **Keyless daemon:** No password in environment variables
- **Browser-based password:** Plaintext password never leaves your browser
- **Client-side encryption:** All encryption happens locally before upload
- **API keys:** Can be rotated from the dashboard
- **Unrecoverable:** If you lose your password, your data is unrecoverable (true zero-knowledge)

### local/SKILL.md

# ClawKeep Local Backup Skill

Encrypted backups to any local path — NAS, USB drive, external disk, network share.

## When to Use

- Backing up agent workspaces, memory files, configs to a local/mounted path
- Air-gapped or offline encrypted backups
- NAS, USB drive, or network share backup targets
- Point-in-time restore from local encrypted backups

## Prerequisites

1. ClawKeep CLI installed (`npm install -g clawkeep`)
2. A mounted local path (NAS, USB, external drive, network share)

## Quick Setup

```bash
# Set your encryption password (once — stores encrypted key material)
clawkeep backup set-password -d /path/to/workspace

# Configure local backup target
clawkeep backup local /mnt/nas/backups -d /path/to/workspace

# Start auto-sync daemon (no password in env needed after set-password!)
clawkeep watch --sync --daemon -d /path/to/workspace
```

After `set-password`, the daemon runs without any password in the environment.

## Full Setup Flow

### 1. Initialize ClawKeep

```bash
cd /path/to/workspace
clawkeep init
```

### 2. Set Encryption Password

```bash
clawkeep backup set-password -d /path/to/workspace
```

This stores encrypted key material locally. You won't need the password in your environment again.

### 3. Configure Local Target

```bash
clawkeep backup local /mnt/nas/backups -d /path/to/workspace
```

The target path only receives opaque `.enc` chunk files — no file names, no metadata, no structure leaked.

### 4. Test Connection

```bash
clawkeep backup test -d /path/to/workspace
```

### 5. Start Auto-Sync Daemon

```bash
# No CLAWKEEP_PASSWORD needed!
clawkeep watch --sync --daemon -d /path/to/workspace

# Works with PM2, systemd, or any process manager
pm2 start "clawkeep watch --sync -d /path/to/workspace" --name clawkeep-watch
pm2 save
```

## Common Operations

### Sync

```bash
# Manual sync
clawkeep backup sync -d /path/to/workspace

# Check backup status
clawkeep backup status -d /path/to/workspace
```

### Restore from Backup

```bash
# Restore from encrypted local backup
clawkeep backup restore /mnt/nas/backups/workspace-id/ -d /path/to/workspace
```

### Snapshots

```bash
# Manual named snapshot
clawkeep snap -d /path/to/workspace -m "before risky changes"

# View history
clawkeep log -d /path/to/workspace

# Restore to a specific snapshot
clawkeep restore <hash> -d /path/to/workspace

# Restore to N snapshots ago
clawkeep restore HEAD~3 -d /path/to/workspace
```

## Agent Integration

Add to your agent's startup sequence:

```bash
# One-time setup
clawkeep backup set-password -d /path/to/workspace
clawkeep backup local /mnt/nas/backups -d /path/to/workspace

# Start auto-backup daemon (no password needed!)
pm2 start "clawkeep watch --sync --interval 10000 -d /path/to/workspace" --name clawkeep-watch
pm2 save
```

## Troubleshooting

### "No encrypted key material found"

Run set-password again:
```bash
clawkeep backup set-password -d /path/to/workspace
```

### "Target path not accessible"

Verify the mount is available:
```bash
ls /mnt/nas/backups
```

### Watch daemon not syncing

Check PM2 logs:
```bash
pm2 logs clawkeep-watch
```

## Security Notes

- **AES-256-GCM encryption** — All data encrypted before leaving your machine
- **Zero-knowledge target** — Backup path only sees numbered `.enc` chunks
- **No metadata leaked** — File names, sizes, and directory structure are all encrypted
- **Keyless daemon** — No password in environment variables after `set-password`
- **Unrecoverable** — If you lose your password, your data is unrecoverable

### s3/SKILL.md

# ClawKeep S3 / R2 Backup Skill

Encrypted backups to any S3-compatible object storage — Cloudflare R2, AWS S3, Backblaze B2, MinIO, Wasabi.

## When to Use

- Backing up agent workspaces, memory files, configs to cloud object storage
- Off-site encrypted backups with S3-compatible providers
- Cloudflare R2 (zero egress fees), AWS S3, Backblaze B2, MinIO, Wasabi
- Point-in-time restore from encrypted S3 backups

## Prerequisites

1. ClawKeep CLI installed (`npm install -g clawkeep`)
2. An S3-compatible bucket with access credentials

## Quick Setup

```bash
# Set your encryption password (once — stores encrypted key material)
clawkeep backup set-password -d /path/to/workspace

# Configure S3-compatible target
clawkeep backup s3 \
  --endpoint https://your-account.r2.cloudflarestorage.com \
  --bucket my-backups \
  --access-key YOUR_ACCESS_KEY \
  --secret-key YOUR_SECRET_KEY \
  --region auto \
  --prefix clawkeep/ \
  -d /path/to/workspace

# Start auto-sync daemon (no password in env needed after set-password!)
clawkeep watch --sync --daemon -d /path/to/workspace
```

After `set-password`, the daemon runs without any password in the environment.

## Full Setup Flow

### 1. Initialize ClawKeep

```bash
cd /path/to/workspace
clawkeep init
```

### 2. Set Encryption Password

```bash
clawkeep backup set-password -d /path/to/workspace
```

This stores encrypted key material locally. You won't need the password in your environment again.

### 3. Configure S3 Target

Provide credentials inline:

```bash
clawkeep backup s3 \
  --endpoint https://your-account.r2.cloudflarestorage.com \
  --bucket my-backups \
  --access-key YOUR_ACCESS_KEY \
  --secret-key YOUR_SECRET_KEY \
  --region auto \
  --prefix clawkeep/ \
  -d /path/to/workspace
```

Or use environment variables for credentials:

```bash
export CLAWKEEP_S3_ACCESS_KEY=your-access-key
export CLAWKEEP_S3_SECRET_KEY=your-secret-key

clawkeep backup s3 \
  --endpoint https://your-account.r2.cloudflarestorage.com \
  --bucket my-backups \
  --region auto \
  --prefix clawkeep/ \
  -d /path/to/workspace
```

The bucket only receives opaque `.enc` chunk files — no file names, no metadata, no structure leaked.

### 4. Test Connection

```bash
clawkeep backup test -d /path/to/workspace
```

### 5. Start Auto-Sync Daemon

```bash
# No CLAWKEEP_PASSWORD needed!
clawkeep watch --sync --daemon -d /path/to/workspace

# Works with PM2, systemd, or any process manager
pm2 start "clawkeep watch --sync -d /path/to/workspace" --name clawkeep-watch
pm2 save
```

## Provider Examples

### Cloudflare R2 (Recommended — zero egress fees)

```bash
clawkeep backup s3 \
  --endpoint https://<ACCOUNT_ID>.r2.cloudflarestorage.com \
  --bucket my-backups \
  --access-key <R2_ACCESS_KEY> \
  --secret-key <R2_SECRET_KEY> \
  --region auto \
  -d /path/to/workspace
```

### AWS S3

```bash
clawkeep backup s3 \
  --endpoint https://s3.<REGION>.amazonaws.com \
  --bucket my-backups \
  --access-key <AWS_ACCESS_KEY_ID> \
  --secret-key <AWS_SECRET_ACCESS_KEY> \
  --region <REGION> \
  -d /path/to/workspace
```

### Backblaze B2

```bash
clawkeep backup s3 \
  --endpoint https://s3.<REGION>.backblazeb2.com \
  --bucket my-backups \
  --access-key <B2_KEY_ID> \
  --secret-key <B2_APPLICATION_KEY> \
  --region <REGION> \
  -d /path/to/workspace
```

### MinIO (Self-Hosted)

```bash
clawkeep backup s3 \
  --endpoint http://localhost:9000 \
  --bucket my-backups \
  --access-key <MINIO_ACCESS_KEY> \
  --secret-key <MINIO_SECRET_KEY> \
  --region us-east-1 \
  -d /path/to/workspace
```

## Common Operations

### Sync

```bash
# Manual sync
clawkeep backup sync -d /path/to/workspace

# Check backup status
clawkeep backup status -d /path/to/workspace
```

### Restore from Backup

```bash
# Restore from encrypted S3 backup
clawkeep backup restore s3://my-backups/clawkeep/workspace-id/ -d /path/to/workspace
```

### Snapshots

```bash
# Manual named snapshot
clawkeep snap -d /path/to/workspace -m "before risky changes"

# View history
clawkeep log -d /path/to/workspace

# Restore to a specific snapshot
clawkeep restore <hash> -d /path/to/workspace

# Restore to N snapshots ago
clawkeep restore HEAD~3 -d /path/to/workspace
```

## Agent Integration

Add to your agent's startup sequence:

```bash
# One-time setup (provide S3 credentials)
clawkeep backup set-password -d /path/to/workspace
clawkeep backup s3 \
  --endpoint https://your-account.r2.cloudflarestorage.com \
  --bucket my-backups \
  --access-key $CLAWKEEP_S3_ACCESS_KEY \
  --secret-key $CLAWKEEP_S3_SECRET_KEY \
  --region auto \
  -d /path/to/workspace

# Start auto-backup daemon (no password needed!)
pm2 start "clawkeep watch --sync --interval 10000 -d /path/to/workspace" --name clawkeep-watch
pm2 save
```

## Troubleshooting

### "No encrypted key material found"

Run set-password again:
```bash
clawkeep backup set-password -d /path/to/workspace
```

### "Access Denied" or "NoSuchBucket"

Verify your credentials and bucket name:
```bash
clawkeep backup test -d /path/to/workspace
```

### "Endpoint not reachable"

Check the endpoint URL. Common formats:
- Cloudflare R2: `https://<ACCOUNT_ID>.r2.cloudflarestorage.com`
- AWS S3: `https://s3.<REGION>.amazonaws.com`
- MinIO: `http://localhost:9000`

### Watch daemon not syncing

Check PM2 logs:
```bash
pm2 logs clawkeep-watch
```

## Security Notes

- **AES-256-GCM encryption** — All data encrypted before upload
- **Zero-knowledge bucket** — Object storage only sees numbered `.enc` chunks
- **No metadata leaked** — File names, sizes, and directory structure are all encrypted
- **Keyless daemon** — No password in environment variables after `set-password`
- **Credentials stored locally** — S3 credentials saved in `.clawkeep/config.json`
- **Unrecoverable** — If you lose your password, your data is unrecoverable


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "taco-devs",
  "slug": "clawkeep",
  "displayName": "Clawkeep",
  "latest": {
    "version": "0.2.9",
    "publishedAt": 1771521969063,
    "commit": "https://github.com/openclaw/skills/commit/3fcf5f6a9c56bff7b6f978594702ec433b6457b4"
  },
  "history": []
}
```

