---
name: agent-defibrillator
description: Watchdog that monitors your AI agent gateway and restarts it when it crashes. Triggers on "install defibrillator", "agent watchdog", "gateway monitor", "auto-restart agent", or "keep agent alive". macOS launchd service with optional Discord notifications.
---

# Agent Defibrillator

Watchdog service that monitors your AI agent gateway and restarts it when it crashes.

## What It Does

- Checks gateway health every 10 minutes
- Detects crashes and stale processes
- Auto-restarts with cooldown protection
- Optional Discord notifications on restart
- Detects version mismatches after updates

## Install

**Recommended (review code first):**
```bash
git clone https://github.com/hazy2go/agent-defibrillator.git
cd agent-defibrillator
./install.sh
```

## Verify

```bash
launchctl list | grep defib
```

## Configure

Edit `~/.openclaw/scripts/defibrillator.sh`:

| Variable | Default | Description |
|----------|---------|-------------|
| `DEFIB_GATEWAY_LABEL` | `ai.openclaw.gateway` | launchd service label |
| `DEFIB_RETRY_DELAY` | `10` | Seconds between retries |
| `DEFIB_MAX_RETRIES` | `3` | Retries before restart |
| `DEFIB_COOLDOWN` | `300` | Seconds between restarts |
| `DISCORD_CHANNEL` | (empty) | Your channel ID for notifications |

## Commands

```bash
# View logs
tail -f ~/.openclaw/logs/defibrillator.log

# Manual check
~/.openclaw/scripts/defibrillator.sh

# Stop watchdog
launchctl bootout gui/$(id -u)/com.openclaw.defibrillator

# Restart watchdog
launchctl kickstart -k gui/$(id -u)/com.openclaw.defibrillator
```

## Uninstall

```bash
launchctl bootout gui/$(id -u)/com.openclaw.defibrillator
rm ~/Library/LaunchAgents/com.openclaw.defibrillator.plist
rm ~/.openclaw/scripts/defibrillator.sh
```

## Requirements

- macOS (uses launchd)
- AI agent running via launchd (OpenClaw, etc.)

## [Additional Markdown]

### README.md

# 🫀⚡ Agent Defibrillator

> *"CLEAR!"* — Every sysadmin, eventually

Your AI agent is amazing. It writes code, sends messages, automates your life. But sometimes... it just *dies*. Gateway stuck. Process frozen. Flatline.

And you're not home. Or you're asleep. Or you're touching grass (good for you).

**Agent Defibrillator** is a watchdog that monitors your AI agent gateway and automatically shocks it back to life when it crashes. No more coming home to a dead agent. No more "why didn't you reply for 6 hours?"

## How It Works

```
Every 10 minutes:
    │
    ├─ Agent alive?
    │       │
    │       └─ Version match? → 😴 (sleep)
    │               │
    │               └─ Stale version? → 🔄 Restart + 📢 Notify
    │
    └─ Agent dead?
           │
           ├─ Wait & retry (maybe it's just slow)
           │
           └─ Still dead after 3 checks?
                  │
                  └─ 🫀⚡ "CLEAR!" → Full restart + 📢 Notify
                         │
                         ├─ ✅ Pulse restored!
                         │
                         └─ 💀 Manual intervention needed
```

**Safety features:**
- 🔄 5-minute cooldown between shocks (no restart loops)
- 🔒 Lock file prevents concurrent runs
- 🧹 Kills orphaned processes before restart
- 📝 Only logs when something goes wrong (no spam)

**v2 features:**
- 🔍 **Version mismatch detection** — catches stale gateway processes running old code after npm updates
- 📢 **Discord notifications** — get pinged when your agent gets shocked back to life
- ⏰ 1-hour cooldown for version-based restarts (separate from crash cooldown)

## Quick Install

### Option 1: One-liner (recommended)
```bash
curl -fsSL https://raw.githubusercontent.com/hazy2go/agent-defibrillator/main/install.sh | bash
```

### Option 2: Clone & Install
```bash
git clone https://github.com/hazy2go/agent-defibrillator.git
cd agent-defibrillator
chmod +x install.sh
./install.sh
```

### Option 3: Ask Your Agent! 🤖

Just paste this prompt to your AI agent:

> **Prompt:**
> ```
> Install the Agent Defibrillator watchdog from https://github.com/hazy2go/agent-defibrillator
> 
> This is a macOS launchd service that monitors the OpenClaw gateway process and
> automatically restarts it if it crashes. 
> 
> Steps:
> 1. Clone the repo to a temp directory
> 2. Run the install.sh script
> 3. Verify the service is running with: launchctl list | grep defib
> 4. The watchdog checks every 10 minutes by default
> 
> After install, show me the status and explain what was set up.
> ```

Your agent will literally install its own life support. How's that for self-preservation?

## Configuration

### Custom Gateway Label
If your gateway service has a different name:
```bash
./install.sh "your.gateway.label" 600
```

### Environment Variables
Set these before running, or edit the script:

| Variable | Default | Description |
|----------|---------|-------------|
| `DEFIB_GATEWAY_LABEL` | `ai.openclaw.gateway` | launchd service label |
| `DEFIB_GATEWAY_PROCESS` | `openclaw-gateway` | Process name in `ps aux` |
| `DEFIB_RETRY_DELAY` | `10` | Seconds between retries |
| `DEFIB_MAX_RETRIES` | `3` | Retries before restarting |
| `DEFIB_COOLDOWN` | `300` | Seconds between restarts |
| `DEFIB_VERSION_COOLDOWN` | `3600` | Seconds between version restarts |

### Discord Notifications (v2)
Edit the script to set your Discord channel ID:
```bash
DISCORD_CHANNEL="your-channel-id-here"
```
Uses `openclaw message send` — requires OpenClaw to be configured with Discord.

### Change Check Interval
Edit the plist or reinstall:
```bash
./install.sh ai.openclaw.gateway 300  # Check every 5 minutes
```

## Manual Commands

```bash
# View logs
tail -f ~/.openclaw/logs/defibrillator.log

# Check if watchdog is running
launchctl list | grep defib

# Manually trigger a check
~/.openclaw/scripts/defibrillator.sh

# Stop the watchdog
launchctl bootout gui/$(id -u)/com.openclaw.defibrillator

# Restart the watchdog
launchctl kickstart -k gui/$(id -u)/com.openclaw.defibrillator
```

## Uninstall

```bash
launchctl bootout gui/$(id -u)/com.openclaw.defibrillator
rm ~/Library/LaunchAgents/com.openclaw.defibrillator.plist
rm ~/.openclaw/scripts/defibrillator.sh
```

## Why "Defibrillator"?

Because your agent has a heart. And sometimes hearts stop. And when they do, you need 200 joules of `launchctl bootstrap` straight to the chest.

Also, "watchdog" was boring.

## Requirements

- macOS (uses launchd)
- An AI agent running via launchd (OpenClaw, etc.)
- A sense of humor about your agent's mortality

## Troubleshooting

### "Gateway plist not found"
Check your gateway's plist location:
```bash
ls ~/Library/LaunchAgents/*gateway* ~/Library/LaunchAgents/*openclaw*
```

### Watchdog isn't starting
```bash
launchctl list | grep defib  # Should show a PID or "-"
cat ~/.openclaw/logs/defibrillator.log  # Check for errors
```

### Agent keeps dying anyway
The defibrillator can restart your agent, but it can't fix *why* it's dying. Check:
- Memory usage (`top -l 1 | grep openclaw`)
- Disk space (`df -h`)
- Your agent's logs

## Contributing

Found a bug? Agent still dying? PRs welcome.

## License

MIT — because even death should be free.

---

*Made with 🫀 by [hazy2go](https://github.com/hazy2go) and their agent Rem, who kept dying until they built this.*

*P.S. - If you're reading this, your agent is probably still alive. For now.* ⚡


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hazy2go",
  "slug": "agent-defibrillator",
  "displayName": "Agent Defibrillator",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771241724894,
    "commit": "https://github.com/openclaw/skills/commit/f4895cfd6a967881e028b952e9a0be72db5c99f8"
  },
  "history": []
}
```

### defibrillator.sh

```shell
#!/bin/bash
# =============================================================
# OpenClaw Gateway Watchdog (v2 - with version check)
# Monitors gateway process and restarts if stuck/dead OR stale version.
# Designed to run via launchd every 10 minutes.
# =============================================================

export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"

LOG_DIR="$HOME/.openclaw/logs"
LOG_FILE="$LOG_DIR/gateway-watchdog.log"
LOCKFILE="/tmp/openclaw-gateway-watchdog.lock"
COOLDOWN_FILE="/tmp/openclaw-gateway-last-restart"
VERSION_RESTART_FILE="/tmp/openclaw-gateway-last-version-restart"

# Gateway config
GATEWAY_PLIST="$HOME/Library/LaunchAgents/ai.openclaw.gateway.plist"
GATEWAY_LABEL="ai.openclaw.gateway"

# Notification config
DISCORD_CHANNEL=""  # Set your Discord channel ID here for notifications

# Timing config
HEALTH_TIMEOUT=10         # seconds to wait for process check
RETRY_DELAY=10            # seconds between retries
MAX_RETRIES=3             # retries before restarting
COOLDOWN_SECONDS=300      # 5 min cooldown between restarts
VERSION_COOLDOWN=3600     # 1 hour cooldown for version restarts
STALE_THRESHOLD=300       # 5 min - consider gateway stuck if no session activity

mkdir -p "$LOG_DIR"

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') [watchdog] $1" >> "$LOG_FILE"
}

# Send Discord notification
notify() {
    local message="$1"
    openclaw message send --channel discord --to "$DISCORD_CHANNEL" --message "$message" 2>> "$LOG_FILE" &
}

# Check for version mismatch
check_version() {
    # Get CLI version
    CLI_VERSION=$(openclaw --version 2>/dev/null | head -1)
    if [ -z "$CLI_VERSION" ]; then
        return 0  # Can't determine, assume OK
    fi
    
    # Get running gateway version via status
    GATEWAY_VERSION=$(curl -sf "http://localhost:18789/health" 2>/dev/null | grep -o '"version":"[^"]*"' | cut -d'"' -f4)
    if [ -z "$GATEWAY_VERSION" ]; then
        return 0  # Can't determine, assume OK
    fi
    
    if [ "$CLI_VERSION" != "$GATEWAY_VERSION" ]; then
        log "VERSION MISMATCH: CLI=$CLI_VERSION Gateway=$GATEWAY_VERSION"
        return 1
    fi
    return 0
}

# Rotate log if > 100KB
if [ -f "$LOG_FILE" ] && [ $(stat -f%z "$LOG_FILE" 2>/dev/null || echo 0) -gt 102400 ]; then
    mv "$LOG_FILE" "$LOG_FILE.old"
fi

# --- Prevent concurrent runs ---
if [ -f "$LOCKFILE" ]; then
    LOCK_PID=$(cat "$LOCKFILE" 2>/dev/null)
    if [ -n "$LOCK_PID" ] && kill -0 "$LOCK_PID" 2>/dev/null; then
        exit 0  # Silent exit, another instance running
    else
        rm -f "$LOCKFILE"
    fi
fi
echo $$ > "$LOCKFILE"
trap 'rm -f "$LOCKFILE"' EXIT

# --- Check cooldown (prevent restart loops) ---
if [ -f "$COOLDOWN_FILE" ]; then
    LAST_RESTART=$(cat "$COOLDOWN_FILE" 2>/dev/null)
    NOW=$(date +%s)
    ELAPSED=$((NOW - LAST_RESTART))
    if [ "$ELAPSED" -lt "$COOLDOWN_SECONDS" ]; then
        # Still in cooldown, silent exit
        exit 0
    fi
fi

# --- Health check: Is gateway process running? ---
check_process() {
    # Use ps + grep instead of pgrep (more reliable on macOS)
    ps aux | grep -q "[o]penclaw-gateway"
}

# --- Health check: Is gateway responsive? (session file recently modified) ---
check_responsive() {
    SESSION_FILE="$HOME/.openclaw/agents/main/sessions/sessions.json"
    if [ ! -f "$SESSION_FILE" ]; then
        return 0  # No session file yet, assume OK
    fi
    
    # Check if session file was modified in last STALE_THRESHOLD seconds
    NOW=$(date +%s)
    MTIME=$(stat -f%m "$SESSION_FILE" 2>/dev/null || echo 0)
    AGE=$((NOW - MTIME))
    
    if [ "$AGE" -gt "$STALE_THRESHOLD" ]; then
        return 1  # Stale - gateway might be stuck
    fi
    return 0
}

# --- Combined health check ---
check_health() {
    if ! check_process; then
        return 1  # Process not running
    fi
    # Process running - that's enough for basic health
    # (responsive check can give false positives during idle periods)
    return 0
}

# --- Restart the gateway ---
restart_gateway() {
    log "RESTART: Initiating gateway restart..."

    if [ ! -f "$GATEWAY_PLIST" ]; then
        log "ERROR: Gateway plist not found at $GATEWAY_PLIST"
        return 1
    fi

    # Step 1: Try launchctl kickstart -k (cleanest method)
    log "RESTART: Trying kickstart -k..."
    if launchctl kickstart -k "gui/$(id -u)/$GATEWAY_LABEL" 2>> "$LOG_FILE"; then
        sleep 10
        if check_process; then
            log "RESTART: SUCCESS via kickstart"
            date +%s > "$COOLDOWN_FILE"
            return 0
        fi
    fi

    # Step 2: Fallback - bootout then bootstrap
    log "RESTART: Kickstart failed, trying bootout/bootstrap..."
    launchctl bootout "gui/$(id -u)/$GATEWAY_LABEL" 2>> "$LOG_FILE" || true
    sleep 3

    # Kill any orphaned gateway processes
    ORPHAN_PIDS=$(ps aux | grep "[o]penclaw-gateway" | awk '{print $2}')
    if [ -n "$ORPHAN_PIDS" ]; then
        log "RESTART: Killing orphaned processes: $ORPHAN_PIDS"
        echo "$ORPHAN_PIDS" | xargs kill -9 2>/dev/null
        sleep 2
    fi

    # Bootstrap
    launchctl bootstrap "gui/$(id -u)" "$GATEWAY_PLIST" 2>> "$LOG_FILE"
    sleep 10

    if check_process; then
        log "RESTART: SUCCESS via bootstrap"
        date +%s > "$COOLDOWN_FILE"
        return 0
    else
        log "RESTART: FAILED - manual intervention needed"
        date +%s > "$COOLDOWN_FILE"
        return 1
    fi
}

# =============================================================
# Main watchdog logic
# =============================================================

# Quick health check
if check_health; then
    # Process is running - now check version
    if ! check_version; then
        # Version mismatch - check cooldown
        if [ -f "$VERSION_RESTART_FILE" ]; then
            LAST_VER_RESTART=$(cat "$VERSION_RESTART_FILE" 2>/dev/null)
            NOW=$(date +%s)
            ELAPSED=$((NOW - LAST_VER_RESTART))
            if [ "$ELAPSED" -lt "$VERSION_COOLDOWN" ]; then
                log "VERSION: Mismatch detected but in cooldown (${ELAPSED}s/${VERSION_COOLDOWN}s)"
                touch "$LOG_FILE"
                exit 0
            fi
        fi
        
        log "VERSION: Restarting gateway due to version mismatch..."
        CLI_VERSION=$(openclaw --version 2>/dev/null | head -1)
        
        if restart_gateway; then
            date +%s > "$VERSION_RESTART_FILE"
            notify "🔄 Gateway watchdog restarted due to version mismatch. Now running **$CLI_VERSION**"
            log "VERSION: Restart complete, notification sent"
        fi
        exit 0
    fi
    
    # All good - touch log file so dashboard knows we ran
    touch "$LOG_FILE"
    exit 0
fi

# Health check failed - start retry sequence
log "ALERT: Gateway health check failed (process not found)"

# Retry with delays
ATTEMPT=1
while [ "$ATTEMPT" -le "$MAX_RETRIES" ]; do
    log "RETRY: Attempt $ATTEMPT/$MAX_RETRIES (waiting ${RETRY_DELAY}s)..."
    sleep "$RETRY_DELAY"

    if check_health; then
        log "RECOVERED: Gateway process found on retry $ATTEMPT"
        exit 0
    fi

    ATTEMPT=$((ATTEMPT + 1))
done

# All retries exhausted - restart
log "FAILED: Gateway unresponsive after $MAX_RETRIES retries. Restarting..."
if restart_gateway; then
    notify "🚨 Gateway watchdog restarted OpenClaw — process was unresponsive"
    log "RESTART: Notification sent"
fi
exit $?
```

### install.sh

```shell
#!/bin/bash
# ============================================================
#  🫀⚡ Agent Defibrillator - Installer
#  
#  Installs the watchdog script and launchd service.
#  Your agent will never flatline for long again!
# ============================================================

set -e

echo ""
echo "  🫀⚡ Agent Defibrillator Installer"
echo "  =================================="
echo ""

# Configuration
INSTALL_DIR="${HOME}/.openclaw/scripts"
PLIST_DIR="${HOME}/Library/LaunchAgents"
LOG_DIR="${HOME}/.openclaw/logs"
SCRIPT_NAME="defibrillator.sh"
PLIST_NAME="com.openclaw.defibrillator.plist"

# Default settings (can be overridden)
GATEWAY_LABEL="${1:-ai.openclaw.gateway}"
CHECK_INTERVAL="${2:-600}"  # 10 minutes default

echo "📋 Configuration:"
echo "   Gateway label: $GATEWAY_LABEL"
echo "   Check interval: ${CHECK_INTERVAL}s ($(( CHECK_INTERVAL / 60 )) min)"
echo ""

# Verify gateway exists
if ! launchctl list 2>/dev/null | grep -q "$GATEWAY_LABEL"; then
    echo "⚠️  Warning: Gateway '$GATEWAY_LABEL' not found in launchctl."
    echo "   Available OpenClaw services:"
    launchctl list 2>/dev/null | grep -i openclaw | awk '{print "   - " $3}'
    echo ""
    read -p "Continue anyway? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Aborted."
        exit 1
    fi
fi

# Create directories
mkdir -p "$INSTALL_DIR" "$LOG_DIR"

# Download or copy script
SCRIPT_URL="https://raw.githubusercontent.com/hazy2go/agent-defibrillator/main/defibrillator.sh"
echo "📥 Installing defibrillator script..."

if command -v curl &> /dev/null; then
    curl -fsSL "$SCRIPT_URL" -o "$INSTALL_DIR/$SCRIPT_NAME" 2>/dev/null || {
        # Fallback: copy from local if curl fails (for local installs)
        if [ -f "$(dirname "$0")/defibrillator.sh" ]; then
            cp "$(dirname "$0")/defibrillator.sh" "$INSTALL_DIR/$SCRIPT_NAME"
        else
            echo "❌ Failed to download script"
            exit 1
        fi
    }
else
    cp "$(dirname "$0")/defibrillator.sh" "$INSTALL_DIR/$SCRIPT_NAME"
fi

chmod +x "$INSTALL_DIR/$SCRIPT_NAME"
echo "✅ Script installed at $INSTALL_DIR/$SCRIPT_NAME"

# Create launchd plist
echo "📝 Creating launchd service..."
cat > "$PLIST_DIR/$PLIST_NAME" << EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.openclaw.defibrillator</string>
    <key>ProgramArguments</key>
    <array>
        <string>/bin/bash</string>
        <string>${INSTALL_DIR}/${SCRIPT_NAME}</string>
    </array>
    <key>EnvironmentVariables</key>
    <dict>
        <key>DEFIB_GATEWAY_LABEL</key>
        <string>${GATEWAY_LABEL}</string>
        <key>DEFIB_LOG_DIR</key>
        <string>${LOG_DIR}</string>
    </dict>
    <key>StartInterval</key>
    <integer>${CHECK_INTERVAL}</integer>
    <key>RunAtLoad</key>
    <true/>
    <key>Nice</key>
    <integer>10</integer>
    <key>StandardOutPath</key>
    <string>${LOG_DIR}/defibrillator.log</string>
    <key>StandardErrorPath</key>
    <string>${LOG_DIR}/defibrillator.log</string>
</dict>
</plist>
EOF
echo "✅ Launchd plist created"

# Load service
echo "🚀 Starting defibrillator service..."
launchctl bootout "gui/$(id -u)/com.openclaw.defibrillator" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST_DIR/$PLIST_NAME"

# Verify
if launchctl list 2>/dev/null | grep -q "defibrillator"; then
    echo "✅ Service is running!"
else
    echo "⚠️  Service may not have started. Check: launchctl list | grep defib"
fi

echo ""
echo "  🎉 Installation complete!"
echo ""
echo "  Your agent now has a defibrillator! If it flatlines,"
echo "  it will be shocked back to life within ~$(( CHECK_INTERVAL / 60 )) minutes."
echo ""
echo "  📊 Commands:"
echo "     View logs:    tail -f ~/.openclaw/logs/defibrillator.log"
echo "     Check status: launchctl list | grep defib"
echo "     Uninstall:    ~/.openclaw/scripts/defibrillator.sh --uninstall"
echo ""
echo "  🫀⚡ Stay alive out there!"
echo ""
```

