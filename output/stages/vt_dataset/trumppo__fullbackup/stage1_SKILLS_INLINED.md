---
name: fullbackup
description: Create a full local backup of the OpenClaw workspace and configuration using the existing backup-local.sh script. Use for /fullbackup in Telegram or when the user asks for a complete local backup.
---

# Full Backup (local archive)

## Overview
Run the local full-backup script and store the archive in `/root/.openclaw/backups`.

## Quick start
Run the bundled wrapper:
```bash
bash /root/.openclaw/workspace/skills/fullbackup/scripts/full-backup.sh
```

## Output
Print the archive path and size.

## Notes
- The backup script already applies safe exclusions (caches/logs).
- Do not delete older archives.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "trumppo",
  "slug": "fullbackup",
  "displayName": "fullbackup",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770573477691,
    "commit": "https://github.com/openclaw/skills/commit/68ad48d83880be8104e75557b6cee28ce4361e20"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Full Backup"
  short_description: "Create a full local backup archive"
  default_prompt: "Run the local full backup script and report the archive path and size."
```

### scripts/full-backup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

BACKUP_SCRIPT="/root/.openclaw/workspace/scripts/backup-local.sh"

if [ ! -x "$BACKUP_SCRIPT" ]; then
  echo "Error: backup script not found or not executable: $BACKUP_SCRIPT" >&2
  exit 1
fi

"$BACKUP_SCRIPT"
```

