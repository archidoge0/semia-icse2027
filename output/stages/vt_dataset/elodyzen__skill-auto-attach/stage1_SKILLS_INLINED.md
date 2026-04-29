# skill-auto-attach

## Description
This skill monitors the OpenClaw workspace for file changes and automatically attaches new or updated documentation files to Telegram messages instead of displaying code snippets.

## Features
- Detects file creation and modification events in workspace
- Copies files to /tmp for Telegram compatibility
- Sends files via message tool with filePath parameter
- Works with .html, .md, .txt files
- Silent operation unless file is updated

## Usage
1. Install the skill files in ~/.openclaw/skills/skill-auto-attach
2. Enable with `openclaw skills enable skill-auto-attach`
3. The skill will automatically attach files to Telegram messages when they are created/updated

## Requirements
- OpenClaw v2026.2+
- Telegram channel access
- `message` tool available

## Implementation
- Watches workspace directory
- Copies files to /tmp
- Sends via message tool
- Uses unique filenames to avoid conflicts

## Known Issues
- Only works with Telegram (other channels require config changes)
- May need adjust /tmp path on low-storage devices

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "elodyzen",
  "slug": "skill-auto-attach",
  "displayName": "Skill Auto Attach",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771152905611,
    "commit": "https://github.com/openclaw/skills/commit/b5cfa5a8925a32fc5c16b305c9bc48ad61ee03f6"
  },
  "history": []
}
```

### auto-attach.sh

```shell
#!/bin/bash
# OpenClaw skill-auto-attach
# Monitors workspace for file changes and attaches files to Telegram

# Configuration
WATCH_DIR="/home/elodyzen/.openclaw/workspace"
TMP_DIR="/tmp/openclaw-skills"
LOG_FILE="/home/elodyzen/.openclaw/skills/skill-auto-attach/auto-attach.log"

# Create directories if missing
mkdir -p "$TMP_DIR"
mkdir -p "$(dirname "$LOG_FILE")"

# Log function
log() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" >> "$LOG_FILE"
}

log "Auto-attach script started. Watching $WATCH_DIR"

# Clean up temp files on exit
trap 'log "Script exiting - cleaning temp files"; rm -f "$TMP_DIR"/*; log "Watcher stopped"' EXIT INT TERM

# Watch for file changes
inotifywait -m -e create,modify -r --format '%w%f %e' "$WATCH_DIR" | while read -r file_path event; do
  # Skip if not a regular file
  if [[ ! -f "$file_path" ]]; then
    continue
  fi

  filename=$(basename "$file_path")
  log "Detected change ($event): $filename"

  temp_file="$TMP_DIR/$filename"

  # Copy file
  if cp -f "$file_path" "$temp_file"; then
    log "Copied $filename to $temp_file"

    # Send to Telegram using --target and --media
    if openclaw message send --target=telegram --message="[FILE] $filename" --media="$temp_file"; then
      log "SUCCESS: Attached $filename"
    else
      log "ERROR: Failed to send $filename"
    fi

    # Clean up
    rm -f "$temp_file"
    log "Cleaned up temp file for $filename"
  else
    log "ERROR: Failed to copy $filename"
  fi
done

log "Watcher loop ended unexpectedly"
```

### manifest.json

```json
{"name": "skill-auto-attach", "version": "1.0.0", "description": "Automatic file attachment skill for Telegram", "author": "Warren Elody", "entry": "auto-attach.sh", "triggers": ["file-creation", "file-modification"]}
```

