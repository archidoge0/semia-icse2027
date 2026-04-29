---
name: openclaw-backup
description: Backup and restore OpenClaw data. Use when user asks to create backups, set up automatic backup schedules, restore from backup, or manage backup rotation. Handles ~/.openclaw directory archiving with proper exclusions.
---

# OpenClaw Backup

Backup and restore OpenClaw configuration, credentials, and workspace.

## Create Backup

Run the backup script:

```bash
./scripts/backup.sh [backup_dir]
```

Default backup location: `~/openclaw-backups/`

Output: `openclaw-YYYY-MM-DD_HHMM.tar.gz`

## What Gets Backed Up

- `openclaw.json` - main config
- `credentials/` - API keys, tokens
- `agents/` - agent configs, auth profiles
- `workspace/` - memory, SOUL.md, user files
- `telegram/` - session data
- `cron/` - scheduled tasks

## Excluded

- `completions/` - cache, regenerated automatically
- `*.log` - logs

## Setup Daily Backup with Cron

Use OpenClaw cron for daily backups with notification:

```json
{
  "name": "daily-backup",
  "schedule": {"kind": "cron", "expr": "0 3 * * *", "tz": "UTC"},
  "payload": {
    "kind": "agentTurn",
    "message": "Run ~/.openclaw/workspace/skills/openclaw-backup/scripts/backup.sh and report result to user."
  },
  "sessionTarget": "isolated",
  "delivery": {"mode": "announce"}
}
```

## Restore

See [references/restore.md](references/restore.md) for step-by-step restore instructions.

Quick restore:

```bash
openclaw gateway stop
mv ~/.openclaw ~/.openclaw-old
tar -xzf ~/openclaw-backups/openclaw-YYYY-MM-DD_HHMM.tar.gz -C ~
openclaw gateway start
```

## Rotation

Script keeps last 7 backups automatically.

## [Additional Markdown]

### references/restore.md

# Restore OpenClaw from Backup

## Safe Restore

```bash
# 1. Stop OpenClaw
openclaw gateway stop

# 2. Keep current data as safety copy
if [ -d ~/.openclaw ]; then
  mv ~/.openclaw ~/.openclaw-pre-restore-$(date +%Y%m%d-%H%M%S)
fi

# 3. Extract backup
cd ~
tar -xzf ~/openclaw-backups/openclaw-YYYY-MM-DD_HHMM.tar.gz

# 4. Start OpenClaw
openclaw gateway start

# 5. Verify
openclaw status
```

## Rollback if Restore Fails (No Destructive Delete)

```bash
# 1. Stop service
openclaw gateway stop

# 2. Move failed restore out of the way (if present)
if [ -d ~/.openclaw ]; then
  mv ~/.openclaw ~/.openclaw-failed-restore-$(date +%Y%m%d-%H%M%S)
fi

# 3. Put previous directory back
mv ~/.openclaw-old ~/.openclaw

# 4. Start service again
openclaw gateway start
```

## What Is in a Backup

```
~/.openclaw/
├── openclaw.json      # Main config
├── credentials/       # API keys, tokens
├── agents/            # Agent configs, auth
├── workspace/         # Memory, SOUL.md, files
├── telegram/          # Telegram session
└── cron/              # Scheduled tasks
```

## Excluded from Backup

- `completions/` - API response cache (regenerated)
- `*.log` - log files


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "alessandropcostabr",
  "slug": "openclaw-backup-safe",
  "displayName": "OpenClaw Backup Safe",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771291894091,
    "commit": "https://github.com/openclaw/skills/commit/83c47e15fa4a366d963302146ba5163c1584b7c5"
  },
  "history": []
}
```

### scripts/backup.sh

```shell
#!/usr/bin/env bash
# OpenClaw Backup Script
# Usage: ./backup.sh [backup_dir]

set -euo pipefail

BACKUP_DIR="${1:-$HOME/openclaw-backups}"
DATE="$(date +%Y-%m-%d_%H%M)"
BACKUP_FILE="$BACKUP_DIR/openclaw-$DATE.tar.gz"

mkdir -p "$BACKUP_DIR"

if [ ! -d "$HOME/.openclaw" ]; then
  echo "Backup failed: $HOME/.openclaw not found"
  exit 1
fi

# Create backup (exclude completions cache and logs)
tar -czf "$BACKUP_FILE" \
  --exclude="completions" \
  --exclude="*.log" \
  -C "$HOME" .openclaw/

SIZE="$(du -h "$BACKUP_FILE" | cut -f1)"

# Rotate: keep only the last 7 backups
mapfile -t backups < <(
  ls -1t "$BACKUP_DIR"/openclaw-*.tar.gz 2>/dev/null || true
)

if [ "${#backups[@]}" -gt 7 ]; then
  for old in "${backups[@]:7}"; do
    rm -f -- "$old"
  done
fi

COUNT="$(ls -1 "$BACKUP_DIR"/openclaw-*.tar.gz 2>/dev/null | wc -l)"

echo "Backup created: $BACKUP_FILE ($SIZE)"
echo "Total backups: $COUNT"
```

