---
name: openclaw-updater
description: Safely update OpenClaw with pre-flight checks and rollback support. Use when updating OpenClaw, checking for updates, or recovering from a failed update. Handles workspace git commits, config backups, version rollback, and post-update verification.
---

# OpenClaw Updater

Safely update OpenClaw with automatic pre-flight safety checks and rollback capability.

## Pre-Update Checklist

Before running `openclaw update`, always run the pre-update script:

```bash
bash scripts/pre-update.sh
```

Optional: specify a backup script to run during pre-flight:

```bash
BACKUP_SCRIPT=~/repo/scripts/backup-openclaw.sh bash scripts/pre-update.sh
```

The script will:
1. Find all `workspace*` directories under `~/.openclaw/`
2. Git commit any uncommitted changes (init git if missing)
3. Back up `openclaw.json` to `/tmp/openclaw.json.bak`
4. Run the backup script if provided
5. Save the current version to `/tmp/openclaw-prev-version.txt`

## Telegram Notification Setup

The update script sends success/failure notifications via Telegram Bot API (bypasses OpenClaw gateway, so it works even if the update breaks the gateway).

Create `~/.openclaw/.telegram-notify.env`:

```
TELEGRAM_BOT_TOKEN=<your-bot-token>
TELEGRAM_CHAT_ID=<your-chat-id>
```

```bash
chmod 600 ~/.openclaw/.telegram-notify.env
```

The bot token is the same one used by your OpenClaw Telegram channel. Chat ID can be found via `openclaw directory`.

## Update (with notification)

Run the full update with automatic pre-flight + notification:

```bash
bash scripts/update.sh
```

This will: pre-flight → update → wait for gateway → notify via Telegram.

## Update (manual)

After pre-flight passes:

```bash
openclaw update
```

## Post-Update Verification

After updating, verify:

```bash
openclaw status
openclaw gateway status
```

Check that:
- Version shows the new release
- Gateway is running
- All agents are responsive

## Rollback

If the update breaks something:

```bash
bash scripts/rollback.sh
```

The script will:
1. Read the saved previous version from `/tmp/openclaw-prev-version.txt`
2. Install that version via `npm install -g openclaw@<version>`
3. Optionally restore `openclaw.json` from backup
4. Restart the gateway

### Manual Rollback

If the rollback script isn't available:

```bash
# Install specific version
npm install -g openclaw@<version>

# Restore config
cp /tmp/openclaw.json.bak ~/.openclaw/openclaw.json

# Restart
openclaw gateway restart
```

### Restore from Full Backup

If config and workspaces are both corrupted:

```bash
# Find latest backup
ls -t ~/repo/backups/openclaw-*.tar.gz | head -1

# Restore (overwrites ~/.openclaw/)
tar xzf ~/repo/backups/openclaw-<timestamp>.tar.gz -C ~/
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bigsan",
  "slug": "openclaw-updater",
  "displayName": "OpenClaw Updater",
  "latest": {
    "version": "1.6.0",
    "publishedAt": 1771839346892,
    "commit": "https://github.com/openclaw/skills/commit/564fd4bae371f29679c211b856df579ec6a74d2e"
  },
  "history": []
}
```

### scripts/find-workspaces.sh

```shell
#!/bin/bash
# Find all OpenClaw workspace directories from config
# Outputs one path per line
set -e

CONFIG="${OPENCLAW_CONFIG:-$HOME/.openclaw/openclaw.json}"

if [ ! -f "$CONFIG" ]; then
  echo "❌ Config not found: $CONFIG" >&2
  exit 1
fi

# Extract workspace paths from config using node
node -e "
const c = require('$CONFIG');
const seen = new Set();
const defaultWs = c.agents?.defaults?.workspace || '$HOME/.openclaw/workspace';

// Check each agent
(c.agents?.list || []).forEach(a => {
  const ws = a.workspace || defaultWs;
  // For default workspace, agent-specific workspace is suffixed with -<id> (except default agent)
  if (!a.workspace && !a.default) {
    const agentWs = defaultWs + '-' + a.id;
    seen.add(agentWs);
  } else {
    seen.add(ws);
  }
});

// Always include the default workspace
seen.add(defaultWs);

// Output existing paths
const fs = require('fs');
for (const ws of seen) {
  if (fs.existsSync(ws)) console.log(ws);
}
" 2>/dev/null
```

### scripts/pre-update.sh

```shell
#!/bin/bash
# Pre-update safety checks: commit all workspaces + backup config
set -e

OPENCLAW_DIR="${OPENCLAW_DIR:-$HOME/.openclaw}"
BACKUP_SCRIPT="${BACKUP_SCRIPT:-}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "🔍 Finding workspaces from config..."
mapfile -t WORKSPACES < <(bash "$SCRIPT_DIR/find-workspaces.sh" 2>/dev/null)

if [ ${#WORKSPACES[@]} -eq 0 ]; then
  echo "⚠️  No workspaces found. Check your openclaw.json"
  exit 1
fi

# 1. Git commit all workspaces
for ws in "${WORKSPACES[@]}"; do
  name=$(basename "$ws")
  if [ ! -d "$ws/.git" ]; then
    echo "📦 $name: no git — initializing..."
    cd "$ws" && git init && git add -A && git commit -m "init before update $(date +%Y%m%d-%H%M%S)"
  else
    cd "$ws"
    git add -A 2>/dev/null
    if git diff --cached --quiet 2>/dev/null; then
      echo "✅ $name: clean"
    else
      git commit -m "pre-update snapshot $(date +%Y%m%d-%H%M%S)"
      echo "✅ $name: committed"
    fi
  fi
done

# 2. Backup openclaw.json
if [ -f "$OPENCLAW_DIR/openclaw.json" ]; then
  cp "$OPENCLAW_DIR/openclaw.json" /tmp/openclaw.json.bak
  echo "✅ Config backed up to /tmp/openclaw.json.bak"
fi

# 3. Run backup script if provided
if [ -n "$BACKUP_SCRIPT" ] && [ -x "$BACKUP_SCRIPT" ]; then
  echo "📦 Running backup script..."
  "$BACKUP_SCRIPT"
fi

# 4. Record current version for rollback
VERSION=$(openclaw --version 2>/dev/null || echo "unknown")
echo "$VERSION" > /tmp/openclaw-prev-version.txt
echo "✅ Current version: $VERSION (saved to /tmp/openclaw-prev-version.txt)"

echo ""
echo "🟢 Pre-update checks complete. Safe to run: openclaw update"
```

### scripts/rollback.sh

```shell
#!/bin/bash
# Rollback OpenClaw to previous version and restore config if needed
# Usage: bash rollback.sh [--confirm] [--help]
set -e

# --- Argument parsing ---
CONFIRMED=false
for arg in "$@"; do
  case "$arg" in
    --help|-h)
      echo "Usage: bash rollback.sh [OPTIONS]"
      echo ""
      echo "Options:"
      echo "  --confirm  Skip confirmation prompt and proceed"
      echo "  --help, -h Show this help"
      exit 0
      ;;
    --confirm)
      CONFIRMED=true
      ;;
    *)
      echo "❌ Unknown option: $arg (try --help)"
      exit 1
      ;;
  esac
done

# Auto-detect OpenClaw directory
if [ -n "${OPENCLAW_DIR:-}" ]; then
  :
elif [ -d "$HOME/.openclaw" ]; then
  OPENCLAW_DIR="$HOME/.openclaw"
elif [ -d "$HOME/clawd" ]; then
  OPENCLAW_DIR="$HOME/clawd"
else
  OPENCLAW_DIR="$HOME/.openclaw"
fi

# 1. Determine previous version
if [ -f /tmp/openclaw-prev-version.txt ]; then
  PREV_VERSION=$(cat /tmp/openclaw-prev-version.txt)
  echo "📌 Previous version: $PREV_VERSION"
else
  echo "❌ No previous version recorded. Specify manually:"
  echo "   npm install -g openclaw@<version>"
  exit 1
fi

CURRENT_VERSION=$(openclaw --version 2>/dev/null || echo "unknown")
echo "📌 Current version: $CURRENT_VERSION"

# 2. Confirmation
if [ "$CONFIRMED" != true ]; then
  read -p "⚠️  Rollback $CURRENT_VERSION → $PREV_VERSION? [y/N] " yn
  if [[ ! "$yn" =~ ^[Yy]$ ]]; then
    echo "❌ Aborted"
    exit 0
  fi
fi

# 3. Rollback package
echo "⏪ Rolling back to openclaw@$PREV_VERSION..."
npm install -g "openclaw@$PREV_VERSION"

# 4. Restore config if needed
if [ -f /tmp/openclaw.json.bak ]; then
  read -p "Restore openclaw.json from backup? [y/N] " yn
  if [[ "$yn" =~ ^[Yy]$ ]]; then
    cp /tmp/openclaw.json.bak "$OPENCLAW_DIR/openclaw.json"
    echo "✅ Config restored"
  fi
fi

# 5. Restart gateway
echo "🔄 Restarting gateway..."
openclaw gateway restart 2>/dev/null || echo "⚠️  Gateway restart failed — check manually"

echo ""
openclaw --version
echo "🟢 Rollback complete"
```

### scripts/update.sh

```shell
#!/bin/bash
# OpenClaw safe update with Telegram notification
# Usage: bash update.sh [--test-notify] [--dry-run] [--help]
set -euo pipefail

# Auto-detect OpenClaw directory
if [ -n "${OPENCLAW_DIR:-}" ]; then
  :
elif [ -d "$HOME/.openclaw" ]; then
  OPENCLAW_DIR="$HOME/.openclaw"
elif [ -d "$HOME/clawd" ]; then
  OPENCLAW_DIR="$HOME/clawd"
else
  OPENCLAW_DIR="$HOME/.openclaw"
fi
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# --- Argument parsing ---
ACTION="update"
for arg in "$@"; do
  case "$arg" in
    --help|-h)
      echo "Usage: bash update.sh [OPTIONS]"
      echo ""
      echo "Options:"
      echo "  --test-notify  Send a test notification and exit"
      echo "  --dry-run      Run pre-update checks only, do not update"
      echo "  --help, -h     Show this help"
      echo ""
      echo "Environment:"
      echo "  OPENCLAW_DIR       Override OpenClaw directory (default: auto-detect)"
      echo "  BACKUP_SCRIPT      Path to backup script to run during pre-flight"
      echo "  TELEGRAM_BOT_TOKEN Bot token (or set in $OPENCLAW_DIR/.telegram-notify.env)"
      echo "  TELEGRAM_CHAT_ID   Chat ID for notifications"
      exit 0
      ;;
    --test-notify)
      ACTION="test-notify"
      ;;
    --dry-run)
      ACTION="dry-run"
      ;;
    *)
      echo "❌ Unknown option: $arg (try --help)"
      exit 1
      ;;
  esac
done

# --- Load notification config ---
ENV_FILE="${OPENCLAW_DIR}/.telegram-notify.env"
if [ -f "$ENV_FILE" ]; then
  set -a; source "$ENV_FILE"; set +a
fi

if [ -z "${TELEGRAM_BOT_TOKEN:-}" ] || [ -z "${TELEGRAM_CHAT_ID:-}" ]; then
  echo "❌ Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID (or create $ENV_FILE)"
  exit 1
fi

notify() {
  local msg="$1"
  local result
  result=$(curl -s -X POST "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage" \
    -d chat_id="${TELEGRAM_CHAT_ID}" \
    -d text="${msg}" \
    -d parse_mode="Markdown" 2>&1)
  if echo "$result" | grep -q '"ok":true'; then
    echo "📨 Notification sent"
  else
    echo "⚠️  Notification failed: $result"
  fi
}

# --- Test notify ---
if [ "$ACTION" = "test-notify" ]; then
  VERSION=$(openclaw --version 2>/dev/null || echo "unknown")
  notify "🔔 *OpenClaw 通知測試*
版本: $VERSION
時間: $(date '+%Y-%m-%d %H:%M:%S')
✅ 通知功能正常"
  exit 0
fi

OLD_VERSION=$(openclaw --version 2>/dev/null || echo "unknown")

# 1. Pre-update checks
echo "🔍 Running pre-update checks..."
bash "$SCRIPT_DIR/pre-update.sh"

# --- Dry run ---
if [ "$ACTION" = "dry-run" ]; then
  echo "🟡 Dry run complete. No update performed."
  exit 0
fi

# 2. Update (don't rely on exit code — openclaw update may return non-zero even on success)
echo "⬆️  Updating OpenClaw..."
openclaw update 2>&1 || true

# 3. Wait for binary + gateway to come back
echo "⏳ Waiting for OpenClaw to be available..."
NEW_VERSION="unknown"
for i in $(seq 1 60); do
  NEW_VERSION=$(openclaw --version 2>/dev/null || echo "")
  if [ -n "$NEW_VERSION" ]; then
    break
  fi
  sleep 2
done

if [ -z "$NEW_VERSION" ] || [ "$NEW_VERSION" = "" ]; then
  notify "❌ *OpenClaw 更新失敗*
版本: $OLD_VERSION
openclaw 指令在 120 秒後仍無法執行
請手動檢查，或執行 rollback.sh 回退"
  echo "🔴 Update failed — openclaw binary not available"
  exit 1
fi

# 4. Wait for gateway
echo "⏳ Waiting for gateway..."
for i in $(seq 1 30); do
  if openclaw gateway status >/dev/null 2>&1; then
    break
  fi
  sleep 2
done

# 5. Determine success by comparing versions
GATEWAY_STATUS=$(openclaw gateway status 2>&1 | grep -o 'running\|stopped' | head -1 || echo 'unknown')

if [ "$NEW_VERSION" != "$OLD_VERSION" ]; then
  notify "✅ *OpenClaw 更新成功*
$OLD_VERSION → $NEW_VERSION
Gateway: $GATEWAY_STATUS"
  echo "🟢 Update complete: $OLD_VERSION → $NEW_VERSION"
elif [ "$NEW_VERSION" = "$OLD_VERSION" ]; then
  notify "ℹ️ *OpenClaw 版本未變*
版本: $NEW_VERSION（可能已是最新）
Gateway: $GATEWAY_STATUS"
  echo "🟡 Version unchanged: $NEW_VERSION (already up to date?)"
fi
```

