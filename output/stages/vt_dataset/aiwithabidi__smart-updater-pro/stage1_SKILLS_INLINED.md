---
name: auto-updater
description: OpenClaw auto-update checker and safe applier. Checks for new versions, compares changelogs, and applies updates with rollback safety. Designed to run as a cron job for hands-free maintenance. Use for keeping OpenClaw up to date automatically.
homepage: https://www.agxntsix.ai
license: MIT
compatibility: OpenClaw gateway, git
metadata: {"openclaw": {"emoji": "\ud83d\udd04", "requires": {"bins": ["git"]}, "homepage": "https://www.agxntsix.ai"}}
---

# Auto-Updater 🔄

**Keep OpenClaw up to date automatically and safely.**

Checks for new OpenClaw versions via git tags, compares with your current version, shows what's new, and optionally applies the update with safe rollback support.

## Quick Start

```bash
# Check for updates (safe, read-only)
bash {baseDir}/scripts/check_update.sh

# Check and apply if available
bash {baseDir}/scripts/check_update.sh --apply

# JSON output (for cron/automation)
bash {baseDir}/scripts/check_update.sh --json

# Check + apply + JSON
bash {baseDir}/scripts/check_update.sh --apply --json
```

## Setting Up as a Cron Job

### Via OpenClaw Cron
Add to your cron jobs to check daily:

```json
{
  "name": "auto-update-check",
  "schedule": "0 1 * * *",
  "command": "bash skills/auto-updater/{baseDir}/scripts/check_update.sh --json",
  "description": "Daily OpenClaw update check at 1 AM"
}
```

### Via System Crontab
```bash
# Check daily at 1 AM, log results
0 1 * * * cd /root/.openclaw/workspace && bash skills/auto-updater/{baseDir}/scripts/check_update.sh >> /var/log/openclaw-updates.log 2>&1
```

## How It Works

1. **Fetch** — `git fetch --tags` from the OpenClaw repo
2. **Compare** — Current version vs latest git tag (semver sorted)
3. **Report** — Shows version diff and changelog/commits between versions
4. **Apply** (optional) — Checkout new tag → pnpm install → pnpm build → docker build → docker compose up -d
5. **Verify** — Checks gateway starts successfully after update

## Safe Update Practices

- **Always** runs `git fetch` before comparing (fresh data)
- **Shows** what changed before applying
- **Records** the previous version for rollback
- **Verifies** gateway health after update
- **Never** force-pushes or modifies git history

## Rollback Procedure

If an update breaks something:

```bash
# 1. See recent tags
cd /host/openclaw && git tag --sort=-v:refname | head -5

# 2. Checkout previous version
git checkout <previous-tag>

# 3. Rebuild
pnpm install && pnpm build
docker build -t openclaw:latest .
docker compose up -d

# 4. Verify
docker compose logs --tail=20
```

The script outputs rollback instructions automatically when applying updates.

## Credits
Built by [M. Abidi](https://www.linkedin.com/in/mohammad-ali-abidi) | [agxntsix.ai](https://www.agxntsix.ai)
[YouTube](https://youtube.com/@aiwithabidi) | [GitHub](https://github.com/aiwithabidi)
Part of the **AgxntSix Skill Suite** for OpenClaw agents.

📅 **Need help setting up OpenClaw for your business?** [Book a free consultation](https://cal.com/agxntsix/abidi-openclaw)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aiwithabidi",
  "slug": "smart-updater-pro",
  "displayName": "Smart Auto-Updater Pro",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771143881237,
    "commit": "https://github.com/openclaw/skills/commit/c4a20a1704a606cfc14824d68d728d3f10998e14"
  },
  "history": []
}
```

### scripts/check_update.sh

```shell
#!/usr/bin/env bash
# OpenClaw Auto-Update Checker & Applier
# Usage: check_update.sh [--apply] [--json]

set -euo pipefail

OPENCLAW_REPO="${OPENCLAW_REPO:-/host/openclaw}"
COMPOSE_FILE="${OPENCLAW_REPO}/docker-compose.yml"
JSON_OUTPUT=false
APPLY=false

for arg in "$@"; do
    case "$arg" in
        --json) JSON_OUTPUT=true ;;
        --apply) APPLY=true ;;
        --help|-h)
            echo "Usage: check_update.sh [--apply] [--json]"
            echo "  --apply  Apply update if available"
            echo "  --json   Output as JSON"
            exit 0
            ;;
    esac
done

log() {
    if [ "$JSON_OUTPUT" = false ]; then
        echo "$@"
    fi
}

error_exit() {
    if [ "$JSON_OUTPUT" = true ]; then
        echo "{\"error\": \"$1\"}"
    else
        echo "ERROR: $1" >&2
    fi
    exit 1
}

# Check repo exists
if [ ! -d "$OPENCLAW_REPO/.git" ]; then
    error_exit "OpenClaw repo not found at $OPENCLAW_REPO"
fi

cd "$OPENCLAW_REPO"

# Get current version
CURRENT_TAG=$(git describe --tags --abbrev=0 2>/dev/null || echo "unknown")

# Fetch latest tags
git fetch --tags --quiet 2>/dev/null || error_exit "Failed to fetch tags"

# Get latest tag (semver sorted)
LATEST_TAG=$(git tag --sort=-v:refname | head -1)

if [ -z "$LATEST_TAG" ]; then
    error_exit "No tags found in repository"
fi

# Compare
if [ "$CURRENT_TAG" = "$LATEST_TAG" ]; then
    UPDATE_AVAILABLE=false
else
    UPDATE_AVAILABLE=true
fi

# Get changes between versions
CHANGES=""
CHANGES_JSON="[]"
if [ "$UPDATE_AVAILABLE" = true ] && [ "$CURRENT_TAG" != "unknown" ]; then
    CHANGES=$(git log --oneline "${CURRENT_TAG}..${LATEST_TAG}" 2>/dev/null || echo "")
    if [ -n "$CHANGES" ]; then
        # Build JSON array of changes
        CHANGES_JSON=$(echo "$CHANGES" | while IFS= read -r line; do
            # Extract just the message (after short hash)
            msg=$(echo "$line" | sed 's/^[a-f0-9]* //')
            printf '%s\n' "$msg"
        done | python3 -c "
import sys, json
lines = [l.strip() for l in sys.stdin if l.strip()]
print(json.dumps(lines))
" 2>/dev/null || echo "[]")
    fi
fi

# Check for changelog
CHANGELOG=""
if [ "$UPDATE_AVAILABLE" = true ]; then
    if [ -f "CHANGELOG.md" ]; then
        # Extract section for latest version
        CHANGELOG=$(sed -n "/^## .*${LATEST_TAG}/,/^## /p" CHANGELOG.md 2>/dev/null | head -30 || echo "")
    fi
fi

# Output results (check only)
if [ "$JSON_OUTPUT" = true ] && [ "$APPLY" = false ]; then
    cat <<EOF
{
  "current": "$CURRENT_TAG",
  "latest": "$LATEST_TAG",
  "update_available": $UPDATE_AVAILABLE,
  "changes": $CHANGES_JSON,
  "applied": false
}
EOF
    exit 0
fi

if [ "$APPLY" = false ]; then
    echo ""
    echo "═══ OpenClaw Update Check ═══"
    echo "Current version: $CURRENT_TAG"
    echo "Latest version:  $LATEST_TAG"
    if [ "$UPDATE_AVAILABLE" = true ]; then
        echo "Status: ⬆️  UPDATE AVAILABLE"
        echo ""
        if [ -n "$CHANGES" ]; then
            echo "Changes ($CURRENT_TAG → $LATEST_TAG):"
            echo "$CHANGES" | while IFS= read -r line; do
                echo "  - $(echo "$line" | sed 's/^[a-f0-9]* //')"
            done
        fi
        if [ -n "$CHANGELOG" ]; then
            echo ""
            echo "Changelog:"
            echo "$CHANGELOG"
        fi
        echo ""
        echo "Run with --apply to update."
    else
        echo "Status: ✅ Up to date"
    fi
    echo "═════════════════════════════"
    exit 0
fi

# Apply update
if [ "$UPDATE_AVAILABLE" = false ]; then
    log "Already up to date ($CURRENT_TAG)."
    if [ "$JSON_OUTPUT" = true ]; then
        echo "{\"current\": \"$CURRENT_TAG\", \"latest\": \"$LATEST_TAG\", \"update_available\": false, \"applied\": false}"
    fi
    exit 0
fi

log "Applying update: $CURRENT_TAG → $LATEST_TAG"
ROLLBACK_TAG="$CURRENT_TAG"

# Step 1: Checkout new tag
log "  [1/4] Checking out $LATEST_TAG..."
git checkout "$LATEST_TAG" 2>/dev/null || error_exit "Failed to checkout $LATEST_TAG"

# Step 2: Install dependencies
log "  [2/4] Installing dependencies..."
if command -v pnpm &>/dev/null; then
    pnpm install --frozen-lockfile 2>/dev/null || pnpm install 2>/dev/null || error_exit "pnpm install failed"
elif command -v npm &>/dev/null; then
    npm ci 2>/dev/null || npm install 2>/dev/null || error_exit "npm install failed"
else
    error_exit "Neither pnpm nor npm found"
fi

# Step 3: Build
log "  [3/4] Building..."
if command -v pnpm &>/dev/null; then
    pnpm build 2>/dev/null || error_exit "Build failed"
else
    npm run build 2>/dev/null || error_exit "Build failed"
fi

# Step 4: Docker rebuild
log "  [4/4] Rebuilding Docker image..."
if command -v docker &>/dev/null; then
    docker build -t openclaw:latest "$OPENCLAW_REPO" 2>/dev/null || error_exit "Docker build failed"
    if [ -f "$COMPOSE_FILE" ]; then
        docker compose -f "$COMPOSE_FILE" up -d 2>/dev/null || error_exit "Docker compose up failed"
    fi
fi

# Verify
sleep 5
HEALTHY=true
if command -v docker &>/dev/null && [ -f "$COMPOSE_FILE" ]; then
    if ! docker compose -f "$COMPOSE_FILE" ps 2>/dev/null | grep -q "Up"; then
        HEALTHY=false
    fi
fi

if [ "$JSON_OUTPUT" = true ]; then
    cat <<EOF
{
  "current": "$ROLLBACK_TAG",
  "latest": "$LATEST_TAG",
  "update_available": true,
  "applied": true,
  "healthy": $HEALTHY,
  "rollback_tag": "$ROLLBACK_TAG",
  "changes": $CHANGES_JSON
}
EOF
else
    echo ""
    echo "═══ Update Applied ═══"
    echo "Updated: $ROLLBACK_TAG → $LATEST_TAG"
    if [ "$HEALTHY" = true ]; then
        echo "Status: ✅ Healthy"
    else
        echo "Status: ⚠️  Health check inconclusive — verify manually"
    fi
    echo ""
    echo "Rollback instructions (if needed):"
    echo "  cd $OPENCLAW_REPO"
    echo "  git checkout $ROLLBACK_TAG"
    echo "  pnpm install && pnpm build"
    echo "  docker build -t openclaw:latest ."
    echo "  docker compose up -d"
    echo "═══════════════════════"
fi
```

