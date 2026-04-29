---
name: taildrop
description: Download files from Tailscale Taildrop inbox to local storage. Use when user wants to retrieve files sent via Tailscale or mentions Taildrop.
---

# Taildrop File Retrieval

Download files from Tailscale's Taildrop inbox to your local Downloads folder.

## Quick Usage

```bash
~/clawd/skills/taildrop/scripts/taildrop-get.sh
```

This will:
- Check for files in the Taildrop inbox
- Download them to `~/Downloads/`
- Handle filename conflicts (skip duplicates by default)
- Report what was downloaded

## Options

```bash
# Download to a custom directory
~/clawd/skills/taildrop/scripts/taildrop-get.sh /path/to/directory

# Overwrite existing files
~/clawd/skills/taildrop/scripts/taildrop-get.sh --overwrite

# Rename duplicates
~/clawd/skills/taildrop/scripts/taildrop-get.sh --rename
```

## Prerequisites

- Tailscale must be installed and running
- User must be set as Tailscale operator (run once): `sudo tailscale set --operator=$USER`
- Otherwise, sudo is required for each download

## Notes

- Unlike macOS/Windows, Linux Tailscale doesn't auto-save Taildrop files
- Files stay in the inbox until manually retrieved
- The script can run in loop mode to auto-receive files as they arrive

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cortexuvula",
  "slug": "taildrop",
  "displayName": "Taildrop",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771857470027,
    "commit": "https://github.com/openclaw/skills/commit/b974e19bba78a6db479fd9482bb913f7d425a819"
  },
  "history": []
}
```

### scripts/taildrop-get.sh

```shell
#!/usr/bin/env bash
# Download files from Tailscale Taildrop inbox

set -euo pipefail

# Default settings
TARGET_DIR="$HOME/Downloads"
CONFLICT_MODE="skip"  # skip|overwrite|rename
LOOP_MODE=false

# Parse options
while [[ $# -gt 0 ]]; do
    case $1 in
        --overwrite)
            CONFLICT_MODE="overwrite"
            shift
            ;;
        --rename)
            CONFLICT_MODE="rename"
            shift
            ;;
        --loop)
            LOOP_MODE=true
            shift
            ;;
        -*)
            echo "Unknown option: $1"
            echo "Usage: $0 [target-directory] [--overwrite|--rename] [--loop]"
            exit 1
            ;;
        *)
            TARGET_DIR="$1"
            shift
            ;;
    esac
done

# Create target directory if it doesn't exist
mkdir -p "$TARGET_DIR"

# Check if tailscale is available
if ! command -v tailscale &> /dev/null; then
    echo "Error: tailscale command not found"
    exit 1
fi

# Check if we need sudo
if ! tailscale file get --help &> /dev/null 2>&1; then
    echo "Error: Cannot access Tailscale file commands"
    echo "Run once: sudo tailscale set --operator=\$USER"
    exit 1
fi

# Build command
CMD="tailscale file get --conflict=$CONFLICT_MODE"
if [ "$LOOP_MODE" = true ]; then
    CMD="$CMD --loop"
fi
CMD="$CMD \"$TARGET_DIR\""

echo "Downloading Taildrop files to: $TARGET_DIR"
echo "Conflict mode: $CONFLICT_MODE"
if [ "$LOOP_MODE" = true ]; then
    echo "Running in loop mode (Ctrl+C to stop)..."
fi

# Execute
eval $CMD

echo "✅ Download complete"
```

