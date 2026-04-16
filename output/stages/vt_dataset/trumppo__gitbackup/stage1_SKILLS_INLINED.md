---
name: gitbackup
description: Create a local Git bundle backup of the OpenClaw workspace repository. Use when running /gitbackup in Telegram or when the user asks to back up Git history/refs to a local file.
---

# Git Backup (local bundle)

## Overview
Create a self-contained Git bundle of the workspace repo and store it in `/root/.openclaw/backups`.

## Quick start
Run the bundled script:
```bash
bash /root/.openclaw/workspace/skills/gitbackup/scripts/git-backup.sh
```

## Output
Print the bundle path and size. The bundle filename includes UTC timestamp.

## Notes
- If the workspace is not a Git repo, exit with a clear error.
- Do not delete older bundles.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "trumppo",
  "slug": "gitbackup",
  "displayName": "gitbackup",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770573475773,
    "commit": "https://github.com/openclaw/skills/commit/0195e9cb903736f708a5be37cc56f8ce62923a06"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Git Backup"
  short_description: "Create a local Git bundle backup"
  default_prompt: "Create a local Git bundle backup of the workspace repository and report the path and size."
```

### scripts/git-backup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="/root/.openclaw/workspace"
BACKUP_DIR="/root/.openclaw/backups"
TS="$(date -u +"%Y%m%dT%H%M%SZ")"
BUNDLE_PATH="${BACKUP_DIR}/openclaw-git-${TS}.bundle"

if ! git -C "$WORKSPACE" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Error: $WORKSPACE is not a Git repository." >&2
  exit 1
fi

mkdir -p "$BACKUP_DIR"

git -C "$WORKSPACE" bundle create "$BUNDLE_PATH" --all

BYTES=$(wc -c < "$BUNDLE_PATH" | tr -d ' ')

echo "Created git bundle: $BUNDLE_PATH"
echo "Size: ${BYTES} bytes"
```

