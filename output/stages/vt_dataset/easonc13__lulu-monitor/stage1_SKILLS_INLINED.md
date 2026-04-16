---
name: lulu-monitor
description: AI-powered LuLu Firewall companion for macOS. Monitors firewall alerts, analyzes connections with AI, sends Telegram notifications with Allow/Block buttons. Use when setting up LuLu integration, handling firewall callbacks, or troubleshooting LuLu Monitor issues.
---

# LuLu Monitor

AI-powered companion for [LuLu Firewall](https://objective-see.org/products/lulu.html) on macOS.

![LuLu Monitor Screenshot](screenshot.png)

## What It Does

1. Monitors LuLu firewall alert popups
2. Extracts connection info (process, IP, port, DNS)
3. Spawns a fast AI (haiku) to analyze the connection
4. Sends Telegram notification with risk assessment
5. Provides 4 action buttons: Always Allow, Allow Once, Always Block, Block Once
6. Executes the action on LuLu when user taps a button

## Auto-Execute Mode (Optional)

For reduced interruptions, enable auto-execute mode. When the AI has high confidence (known safe programs like curl, brew, node, git connecting to normal destinations), it will:
1. Automatically execute the Allow action
2. Still send a Telegram notification explaining what was auto-allowed

**To enable:**
```bash
# Create config.json in install directory
cat > ~/.openclaw/lulu-monitor/config.json << 'EOF'
{
  "telegramId": "YOUR_TELEGRAM_ID",
  "autoExecute": true,
  "autoExecuteAction": "allow-once"
}
EOF
```

**Options:**
- `autoExecute`: `false` (default) - all alerts require manual button press
- `autoExecuteAction`: `"allow-once"` (default, conservative) or `"allow"` (permanent rule)

## Installation

### Prerequisites

Run the check script first:
```bash
bash scripts/check-prerequisites.sh
```

Required:
- **LuLu Firewall**: `brew install --cask lulu`
- **Node.js**: `brew install node`
- **OpenClaw Gateway**: Running with Telegram channel configured
- **Accessibility Permission**: System Settings > Privacy > Accessibility > Enable Terminal/osascript

### Gateway Configuration (Required)

The monitor calls `sessions_spawn` via OpenClaw's `/tools/invoke` HTTP API. This tool is blocked by default. Add it to the allowlist in `~/.openclaw/openclaw.json`:

```json5
{
  "gateway": {
    "tools": {
      "allow": ["sessions_spawn"]
    }
  }
}
```

Without this, alerts will be detected but fail to forward (404 in logs).

### Install

```bash
bash scripts/install.sh
```

This will:
1. Clone the repo to `~/.openclaw/lulu-monitor/`
2. Install npm dependencies
3. Set up launchd for auto-start
4. Start the service

### Verify

```bash
curl http://127.0.0.1:4441/status
```

Should return `{"running":true,...}`

## Sending Alerts with Inline Buttons

⚠️ **The `message` tool's `buttons`/`components` parameter does NOT work for Telegram inline buttons.** You must use the CLI via `exec`:

```bash
openclaw message send --channel telegram --target <chat_id> \
  --message "🔔 LuLu Alert: <summary>" \
  --buttons '[[{"text":"✅ Always Allow","callback_data":"lulu:allow"},{"text":"✅ Allow Once","callback_data":"lulu:allow-once"}],[{"text":"❌ Always Block","callback_data":"lulu:block"},{"text":"❌ Block Once","callback_data":"lulu:block-once"}]]'
```

After sending via CLI, reply with `NO_REPLY` to avoid duplicate messages.

## Handling Callbacks

When user clicks a Telegram button, OpenClaw receives a callback like:
```
callback_data: lulu:allow
callback_data: lulu:allow-once
callback_data: lulu:block
callback_data: lulu:block-once
```

To handle it, call the local endpoint:
```bash
curl -X POST http://127.0.0.1:4441/callback \
  -H "Content-Type: application/json" \
  -d '{"action":"allow"}'  # or "block", "allow-once", "block-once"
```

This will:
1. Click the appropriate button on LuLu alert
2. Set Rule Scope to "endpoint"
3. Set Rule Duration to "Always" or "Process lifetime"
4. Edit the Telegram message to show result

## Troubleshooting

### Service not running
```bash
# Check status
launchctl list | grep lulu-monitor

# View logs
tail -f ~/.openclaw/lulu-monitor/logs/stdout.log

# Restart
launchctl unload ~/Library/LaunchAgents/com.openclaw.lulu-monitor.plist
launchctl load ~/Library/LaunchAgents/com.openclaw.lulu-monitor.plist
```

### Accessibility permission issues
AppleScript needs permission to control LuLu. Go to:
System Settings > Privacy & Security > Accessibility
Enable: Terminal, iTerm, or whatever terminal you use

### Alert not detected
- Ensure LuLu is running: `pgrep -x LuLu`
- Check if alert window exists: `osascript -e 'tell application "System Events" to tell process "LuLu" to get every window'`

## Uninstall

```bash
bash ~/.openclaw/lulu-monitor/skill/scripts/uninstall.sh
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "easonc13",
  "slug": "lulu-monitor",
  "displayName": "LuLu Monitor",
  "latest": {
    "version": "1.1.2",
    "publishedAt": 1772111624176,
    "commit": "https://github.com/openclaw/skills/commit/304b997f6275610a946ae77159a59680264ab4f2"
  },
  "history": [
    {
      "version": "1.4.0",
      "publishedAt": 1771088134026,
      "commit": "https://github.com/openclaw/skills/commit/cf36ed90e85664c58b8691cbab917088de85b95d"
    },
    {
      "version": "1.3.0",
      "publishedAt": 1770562489639,
      "commit": "https://github.com/openclaw/skills/commit/2beef15279836fdc5e57f3bda75181f9ec784b4c"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1770526485250,
      "commit": "https://github.com/openclaw/skills/commit/c6272135c62fe1520b9ea2a7e72eb99c3ff3974f"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770471212698,
      "commit": "https://github.com/openclaw/skills/commit/38d16135490fe5c286c1e59fee4e22c40354fc48"
    }
  ]
}
```

### scripts/check-prerequisites.sh

```shell
#!/bin/bash
# Check prerequisites for LuLu Monitor

set -e

echo "🔍 Checking prerequisites for LuLu Monitor..."
echo ""

ERRORS=0

# 1. Check LuLu Firewall
echo -n "1. LuLu Firewall: "
if [ -d "/Applications/LuLu.app" ]; then
    echo "✅ Installed"
else
    echo "❌ Not installed"
    echo "   → Install with: brew install --cask lulu"
    echo "   → Or download from: https://objective-see.org/products/lulu.html"
    ERRORS=$((ERRORS + 1))
fi

# 2. Check LuLu running
echo -n "2. LuLu Running: "
if pgrep -x "LuLu" > /dev/null; then
    echo "✅ Running"
else
    echo "⚠️  Not running"
    echo "   → Start with: open -a LuLu"
fi

# 3. Check Node.js
echo -n "3. Node.js: "
if command -v node &> /dev/null; then
    NODE_VERSION=$(node -v)
    echo "✅ Installed ($NODE_VERSION)"
else
    echo "❌ Not installed"
    echo "   → Install with: brew install node"
    ERRORS=$((ERRORS + 1))
fi

# 4. Check Accessibility permission (can only hint, can't verify programmatically)
echo -n "4. Accessibility Permission: "
echo "⚠️  Manual check required"
echo "   → System Settings > Privacy & Security > Accessibility"
echo "   → Enable: Terminal (or your terminal app)"
echo "   → Enable: osascript"

# 5. Check OpenClaw Gateway
echo -n "5. OpenClaw Gateway: "
if curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:18789/health 2>/dev/null | grep -q "200"; then
    echo "✅ Running"
else
    # Try to find port from config
    OPENCLAW_CONFIG="$HOME/.openclaw/openclaw.json"
    if [ -f "$OPENCLAW_CONFIG" ]; then
        PORT=$(grep -o '"port":[0-9]*' "$OPENCLAW_CONFIG" | head -1 | cut -d: -f2)
        if [ -n "$PORT" ] && curl -s -o /dev/null -w "%{http_code}" "http://127.0.0.1:$PORT/health" 2>/dev/null | grep -q "200"; then
            echo "✅ Running on port $PORT"
        else
            echo "⚠️  Not running or not reachable"
            echo "   → Start OpenClaw Gateway first"
        fi
    else
        echo "⚠️  Config not found"
        echo "   → Ensure OpenClaw is installed and configured"
    fi
fi

# 6. Check Telegram configured
echo -n "6. Telegram Channel: "
OPENCLAW_CONFIG="$HOME/.openclaw/openclaw.json"
if [ -f "$OPENCLAW_CONFIG" ] && grep -q '"telegram"' "$OPENCLAW_CONFIG"; then
    echo "✅ Configured"
else
    echo "⚠️  Not configured"
    echo "   → Add Telegram channel to OpenClaw config"
    echo "   → See: https://docs.openclaw.ai/channels/telegram"
fi

echo ""
if [ $ERRORS -eq 0 ]; then
    echo "✅ All critical prerequisites met! You can proceed with installation."
    exit 0
else
    echo "❌ $ERRORS critical prerequisite(s) missing. Please install them first."
    exit 1
fi
```

### scripts/configure.sh

```shell
#!/bin/bash
# Configure LuLu Monitor settings

INSTALL_DIR="$HOME/.openclaw/lulu-monitor"
CONFIG_FILE="$INSTALL_DIR/config.json"

echo "⚙️  LuLu Monitor Configuration"
echo ""

# Check if installed
if [ ! -d "$INSTALL_DIR" ]; then
    echo "❌ LuLu Monitor not installed."
    echo "   Run install.sh first."
    exit 1
fi

# Load existing config or create default
if [ -f "$CONFIG_FILE" ]; then
    CURRENT_TG_ID=$(grep -o '"telegramId":"[^"]*"' "$CONFIG_FILE" 2>/dev/null | cut -d'"' -f4)
else
    CURRENT_TG_ID=""
fi

echo "Current Telegram ID: ${CURRENT_TG_ID:-not set}"
echo ""
read -p "Enter your Telegram user ID (or press Enter to keep current): " NEW_TG_ID

if [ -n "$NEW_TG_ID" ]; then
    # Update config
    cat > "$CONFIG_FILE" << EOF
{
  "telegramId": "$NEW_TG_ID"
}
EOF
    echo ""
    echo "✅ Configuration saved!"
    echo ""
    echo "🔄 Restarting service..."
    launchctl unload "$HOME/Library/LaunchAgents/com.openclaw.lulu-monitor.plist" 2>/dev/null || true
    launchctl load "$HOME/Library/LaunchAgents/com.openclaw.lulu-monitor.plist"
    echo "✅ Service restarted"
else
    echo ""
    echo "⏭️  No changes made"
fi

echo ""
echo "To find your Telegram ID:"
echo "  1. Message @userinfobot on Telegram"
echo "  2. It will reply with your user ID"
```

### scripts/install.sh

```shell
#!/bin/bash
# Install LuLu Monitor service

set -e

REPO_URL="https://github.com/EasonC13-agent/lulu-monitor.git"
INSTALL_DIR="$HOME/.openclaw/lulu-monitor"
PLIST_NAME="com.openclaw.lulu-monitor.plist"
LAUNCH_AGENTS="$HOME/Library/LaunchAgents"

echo "🚀 Installing LuLu Monitor..."
echo ""

# Check prerequisites first
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
if [ -f "$SCRIPT_DIR/check-prerequisites.sh" ]; then
    bash "$SCRIPT_DIR/check-prerequisites.sh" || {
        echo ""
        echo "❌ Prerequisites check failed. Please resolve the issues above."
        exit 1
    }
fi

echo ""
echo "📦 Cloning repository..."
if [ -d "$INSTALL_DIR" ]; then
    echo "   Directory exists, pulling latest..."
    cd "$INSTALL_DIR"
    git pull origin main
else
    git clone "$REPO_URL" "$INSTALL_DIR"
    cd "$INSTALL_DIR"
fi

echo ""
echo "📥 Installing dependencies..."
npm install --production

echo ""
echo "📝 Setting up launchd service..."
mkdir -p "$LAUNCH_AGENTS"

# Create launchd plist
cat > "$LAUNCH_AGENTS/$PLIST_NAME" << EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.openclaw.lulu-monitor</string>
    <key>ProgramArguments</key>
    <array>
        <string>$(which node)</string>
        <string>$INSTALL_DIR/src/index.js</string>
        <string>--verbose</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
    <key>StandardOutPath</key>
    <string>$INSTALL_DIR/logs/stdout.log</string>
    <key>StandardErrorPath</key>
    <string>$INSTALL_DIR/logs/stderr.log</string>
    <key>WorkingDirectory</key>
    <string>$INSTALL_DIR</string>
    <key>EnvironmentVariables</key>
    <dict>
        <key>PATH</key>
        <string>/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$(dirname $(which node))</string>
    </dict>
</dict>
</plist>
EOF

echo ""
echo "🔄 Starting service..."
mkdir -p "$INSTALL_DIR/logs"
launchctl unload "$LAUNCH_AGENTS/$PLIST_NAME" 2>/dev/null || true
launchctl load "$LAUNCH_AGENTS/$PLIST_NAME"

# Verify service is running
sleep 2
if curl -s http://127.0.0.1:4441/status | grep -q '"running":true'; then
    echo ""
    echo "✅ LuLu Monitor installed and running!"
    echo ""
    echo "📍 Install location: $INSTALL_DIR"
    echo "📡 Status endpoint:  http://127.0.0.1:4441/status"
    echo "📋 Logs:             $INSTALL_DIR/logs/"
    echo ""
    echo "🔔 When a LuLu alert appears, you'll receive a Telegram notification"
    echo "   with Allow/Block buttons."
    echo ""
    echo "To uninstall: bash $INSTALL_DIR/skill/scripts/uninstall.sh"
else
    echo ""
    echo "⚠️  Service may not have started correctly."
    echo "   Check logs: tail -f $INSTALL_DIR/logs/stderr.log"
    exit 1
fi
```

### scripts/uninstall.sh

```shell
#!/bin/bash
# Uninstall LuLu Monitor service

set -e

INSTALL_DIR="$HOME/.openclaw/lulu-monitor"
PLIST_NAME="com.openclaw.lulu-monitor.plist"
LAUNCH_AGENTS="$HOME/Library/LaunchAgents"

echo "🗑️  Uninstalling LuLu Monitor..."
echo ""

# Stop service
echo "⏹️  Stopping service..."
launchctl unload "$LAUNCH_AGENTS/$PLIST_NAME" 2>/dev/null || true

# Remove launchd plist
if [ -f "$LAUNCH_AGENTS/$PLIST_NAME" ]; then
    rm "$LAUNCH_AGENTS/$PLIST_NAME"
    echo "✅ Removed launchd plist"
fi

# Ask before removing install directory
if [ -d "$INSTALL_DIR" ]; then
    echo ""
    read -p "Remove install directory ($INSTALL_DIR)? [y/N] " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf "$INSTALL_DIR"
        echo "✅ Removed install directory"
    else
        echo "⏭️  Kept install directory"
    fi
fi

echo ""
echo "✅ LuLu Monitor uninstalled!"
echo ""
echo "Note: LuLu Firewall itself was not modified."
```

