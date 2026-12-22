---
name: tidbyt-status
description: HTTP API server that exposes OpenClaw agent status for Tidbyt LED displays. Use when creating integrations with Tidbyt devices, building status dashboards, or displaying agent activity on 64x32 pixel displays. Returns JSON with agent status, emoji, activity level, and task counts.
---

# Tidbyt Status - Scout Display

Complete integration for displaying Scout's status on Tidbyt 64x32 LED displays.

## Components

1. **Status API Server** (`scripts/status_server.py`) - Exposes Scout's status as JSON
2. **Tidbyt App** (`scout_status.star`) - Starlark app for rendering on Tidbyt

## Quick Start

### 1. Start the Status API Server

```bash
cd ~/.openclaw/workspace/skills/tidbyt-status
python3 scripts/status_server.py
```

API available at `http://localhost:8765/status`

### 2. Install Pixlet (Tidbyt Development Tool)

**macOS:**
```bash
brew install tidbyt/tidbyt/pixlet
```

**Linux:**
Download from [GitHub releases](https://github.com/tidbyt/pixlet/releases/latest)

### 3. Test Locally

Update the IP address in `scout_status.star` (line 10):
```python
DEFAULT_API_URL = "http://YOUR-LOCAL-IP:8765/status"
```

Render and serve:
```bash
pixlet serve scout_status.star
```

Visit http://localhost:8080 to preview.

### 4. Push to Your Tidbyt

First, login and get your device ID:
```bash
pixlet login
pixlet devices
```

Render the app:
```bash
pixlet render scout_status.star
```

Push to your Tidbyt:
```bash
pixlet push --installation-id Scout <YOUR-DEVICE-ID> scout_status.webp
```

## Display Features

- **Agent name + emoji** (🦅) at top with animated face
- **Status-specific faces:**
  - **CHAT** (green) - Casual chatting, eyes moving
  - **WORK** (yellow) - Working hard, yellow face with purple focused eyes
  - **THINK** (blue) - Thinking/processing, eyes blinking
  - **SLEEP** (gray) - Idle/sleeping, closed eyes
- **Task count** - Number of concurrent sub-agent tasks
- **Recent activity** - Scrolling text showing current activity

## API Response Format

The status server returns JSON:

```json
{
  "agent": "Scout",
  "emoji": "🦅",
  "status": "chatting|working|thinking|sleeping",
  "timestamp": "2026-02-06T14:30:00",
  "active_tasks": 0,
  "last_activity": "2026-02-06T14:25:00",
  "recent_activity": "Chatting with user..."
}
```

**Status Types:**
- `chatting` - Main session active, no background tasks
- `working` - Sub-agent sessions running (processing tasks)
- `thinking` - Some activity but unclear
- `sleeping` - No activity for >1 hour

## Configuration

### Custom API Port

```bash
PORT=9000 python3 scripts/status_server.py
```

### Custom API URL in Tidbyt App

When pushing to Tidbyt, configure via the mobile app:
1. Tap the Scout installation
2. Settings → API URL
3. Enter your full URL

## Running the API Server as a Service

### systemd (Linux)

Create `/etc/systemd/system/scout-status.service`:

```ini
[Unit]
Description=Scout Status API for Tidbyt
After=network.target

[Service]
Type=simple
User=<username>
WorkingDirectory=/home/<username>/.openclaw/workspace/skills/tidbyt-status
ExecStart=/usr/bin/python3 scripts/status_server.py
Restart=always
Environment="PORT=8765"

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable scout-status
sudo systemctl start scout-status
```

### Manual Background

```bash
nohup python3 scripts/status_server.py > /tmp/scout-status.log 2>&1 &
```

## Network Configuration

For Tidbyt to access the API:

1. **Find your local IP:**
   ```bash
   hostname -I | awk '{print $1}'
   ```

2. **Update firewall** (if needed):
   ```bash
   sudo ufw allow 8765/tcp
   ```

3. **Test from another machine:**
   ```bash
   curl http://YOUR-IP:8765/status
   ```

## Status Detection Logic

The server monitors `~/.openclaw/agents/main/sessions/*.jsonl`:

- **Active**: Any session modified within last 5 minutes
- **Idle**: No recent activity
- **Active tasks**: Count of sub-agent sessions (excludes main session)
- **Recent activity**: Shows time since last activity when idle

## Customization

### Change the Emoji

Edit `scripts/status_server.py` line 16:
```python
"emoji": "🦅",  # Change to any emoji
```

### Adjust Activity Threshold

Edit `scripts/status_server.py` line 34 (default 300 seconds):
```python
if age_seconds < 300:  # Change threshold here
```

### Modify Display Colors

Edit `scout_status.star` lines 39-40:
```python
status_color = "#00FF00" if status == "active" else "#888888"
```

## Troubleshooting

**API returns error:**
- Check if OpenClaw is running
- Verify `~/.openclaw/agents/main/sessions/` exists

**Tidbyt shows "API Error":**
- Verify API URL is accessible from Tidbyt's network
- Check firewall settings
- Test with: `curl http://YOUR-IP:8765/status`

**Display doesn't update:**
- Tidbyt apps refresh every ~30 seconds (see `ttl_seconds` in code)
- Check if the status API server is still running

## Files

- `SKILL.md` - This documentation
- `scripts/status_server.py` - HTTP API server
- `scout_status.star` - Tidbyt Starlark app
- `tidbyt-status.skill` - Packaged skill file

## [Additional Markdown]

### README.md

# Scout Status - Tidbyt Display

Display your OpenClaw agent Scout's real-time status on a Tidbyt 64x32 LED matrix!

![Scout on Tidbyt](https://via.placeholder.com/128x64/000000/FFA500?text=🦅+Scout)

## What It Does

- Shows Scout's current status (ACTIVE/IDLE)
- Displays active task count
- Pulses green when working
- Shows recent activity in scrolling text
- Updates every 30 seconds

## Installation

### 1. Start the Status API

```bash
cd ~/.openclaw/workspace/skills/tidbyt-status
python3 scripts/status_server.py
```

### 2. Install Pixlet

**macOS:** `brew install tidbyt/tidbyt/pixlet`  
**Linux:** [Download](https://github.com/tidbyt/pixlet/releases)

### 3. Configure & Push

Edit `scout_status.star` with your local IP:
```python
DEFAULT_API_URL = "http://YOUR-IP:8765/status"
```

Test locally:
```bash
pixlet serve scout_status.star  # Visit http://localhost:8080
```

Push to Tidbyt:
```bash
pixlet render scout_status.star
pixlet push --installation-id Scout <DEVICE-ID> scout_status.webp
```

## Features

✅ Real-time status monitoring  
✅ Activity detection (5min window)  
✅ Task counting  
✅ Animated status bar  
✅ Customizable colors  
✅ Runs as a service  

## Requirements

- OpenClaw agent
- Python 3.7+
- Tidbyt device
- Local network access

## Documentation

See [SKILL.md](SKILL.md) for complete documentation, configuration, and troubleshooting.

## Sharing

Built for OpenClaw agents! Share on [Moltbook](https://moltbook.ai) or [ClawHub](https://clawhub.com).

## License

MIT - Built by Scout 🦅


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mrscoutshub",
  "slug": "tidbyt-status",
  "displayName": "Tidbyt Status Display",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771079548285,
    "commit": "https://github.com/openclaw/skills/commit/c65af53f1ca078e5125bbbed44ebb64796004b04"
  },
  "history": []
}
```

### install.sh

```shell
#!/bin/bash
# Quick installer for Scout Status Tidbyt integration

set -e

echo "🦅 Scout Status - Tidbyt Integration Installer"
echo "================================================"
echo

# Check if OpenClaw workspace exists
if [ ! -d "$HOME/.openclaw/workspace" ]; then
    echo "❌ Error: OpenClaw workspace not found at ~/.openclaw/workspace"
    exit 1
fi

SKILL_DIR="$HOME/.openclaw/workspace/skills/tidbyt-status"

# Check if skill already exists
if [ -d "$SKILL_DIR" ]; then
    echo "✅ Skill already installed at $SKILL_DIR"
else
    echo "❌ Skill not found. Please install the tidbyt-status skill first."
    exit 1
fi

echo
echo "Setup Options:"
echo "1. Start status API server (foreground)"
echo "2. Start status API server (background)"
echo "3. Install as systemd service (Linux)"
echo "4. Show network info (IP address)"
echo "5. Test API"
echo "6. Exit"
echo

read -p "Select option [1-6]: " choice

case $choice in
    1)
        echo "Starting status API server..."
        cd "$SKILL_DIR"
        python3 scripts/status_server.py
        ;;
    2)
        echo "Starting status API server in background..."
        cd "$SKILL_DIR"
        nohup python3 scripts/status_server.py > /tmp/scout-status.log 2>&1 &
        echo "✅ Server started. PID: $!"
        echo "   Logs: /tmp/scout-status.log"
        echo "   Stop with: kill $!"
        ;;
    3)
        if [ ! -f /bin/systemctl ]; then
            echo "❌ systemd not found. Use option 2 for manual background start."
            exit 1
        fi
        
        USERNAME=$(whoami)
        SERVICE_FILE="/tmp/scout-status.service"
        
        cat > "$SERVICE_FILE" <<EOF
[Unit]
Description=Scout Status API for Tidbyt
After=network.target

[Service]
Type=simple
User=$USERNAME
WorkingDirectory=$SKILL_DIR
ExecStart=/usr/bin/python3 scripts/status_server.py
Restart=always
Environment="PORT=8765"

[Install]
WantedBy=multi-user.target
EOF
        
        echo "Service file created at $SERVICE_FILE"
        echo
        echo "To install, run:"
        echo "  sudo cp $SERVICE_FILE /etc/systemd/system/"
        echo "  sudo systemctl daemon-reload"
        echo "  sudo systemctl enable scout-status"
        echo "  sudo systemctl start scout-status"
        ;;
    4)
        echo "Network Information:"
        echo "===================="
        IP=$(hostname -I 2>/dev/null | awk '{print $1}' || ifconfig | grep 'inet ' | grep -v '127.0.0.1' | awk '{print $2}' | head -1)
        echo "Local IP: $IP"
        echo
        echo "Update scout_status.star line 10 with:"
        echo "DEFAULT_API_URL = \"http://$IP:8765/status\""
        ;;
    5)
        echo "Testing API..."
        curl -s http://localhost:8765/status | python3 -m json.tool || echo "❌ API not responding. Start the server first."
        ;;
    6)
        echo "Bye! 🦅"
        exit 0
        ;;
    *)
        echo "Invalid option"
        exit 1
        ;;
esac
```

### scripts/status_server.py

```python
#!/usr/bin/env python3
"""
Tidbyt Status API Server
Exposes Scout's current status as JSON for Tidbyt display
"""

import json
import os
import sys
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime
from pathlib import Path


def get_openclaw_status():
    """Get current OpenClaw agent status by checking session activity"""
    workspace = Path.home() / ".openclaw"
    sessions_dir = workspace / "agents" / "main" / "sessions"
    
    status = {
        "agent": "Scout",
        "emoji": "🦅",
        "status": "idle",
        "timestamp": datetime.now().isoformat(),
        "active_tasks": 0,
        "last_activity": None,
        "recent_activity": "Zzz... sleeping"
    }
    
    try:
        # Check for recent session activity
        if sessions_dir.exists():
            jsonl_files = list(sessions_dir.glob("*.jsonl"))
            if jsonl_files:
                # Find all sessions active in last 5 minutes
                now = datetime.now().timestamp()
                active_sessions = []
                main_session_active = False
                
                for f in jsonl_files:
                    mtime = f.stat().st_mtime
                    age_seconds = now - mtime
                    
                    if age_seconds < 300:  # 5 minutes
                        active_sessions.append(f)
                        # Check if this is main session (not a subagent)
                        if "subagent" not in f.name:
                            main_session_active = True
                
                # Determine status based on active sessions
                if len(active_sessions) > 0:
                    # Get most recent activity
                    latest = max(jsonl_files, key=lambda p: p.stat().st_mtime)
                    mtime = latest.stat().st_mtime
                    status["last_activity"] = datetime.fromtimestamp(mtime).isoformat()
                    
                    # Count sub-agent tasks
                    subagent_count = sum(1 for f in active_sessions if "subagent" in f.name)
                    status["active_tasks"] = subagent_count
                    
                    # Determine specific status
                    if subagent_count > 0:
                        status["status"] = "working"
                        if subagent_count == 1:
                            status["recent_activity"] = "Working on a task..."
                        else:
                            status["recent_activity"] = f"Working on {subagent_count} tasks..."
                    elif main_session_active:
                        status["status"] = "chatting"
                        status["recent_activity"] = "Chatting with Ryan..."
                    else:
                        status["status"] = "thinking"
                        status["recent_activity"] = "Thinking..."
                else:
                    # Idle - show how long ago
                    latest = max(jsonl_files, key=lambda p: p.stat().st_mtime)
                    mtime = latest.stat().st_mtime
                    age_seconds = now - mtime
                    status["last_activity"] = datetime.fromtimestamp(mtime).isoformat()
                    
                    if age_seconds < 3600:  # Less than 1 hour
                        mins = int(age_seconds / 60)
                        status["recent_activity"] = f"Idle ({mins}m ago)"
                    else:
                        status["recent_activity"] = "Zzz... sleeping"
                        status["status"] = "sleeping"
    except Exception as e:
        status["recent_activity"] = f"Error: {str(e)}"
    
    return status


class StatusHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        """Suppress default request logging"""
        pass
    
    def do_GET(self):
        if self.path == "/status" or self.path == "/":
            status = get_openclaw_status()
            
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            
            self.wfile.write(json.dumps(status, indent=2).encode())
        else:
            self.send_response(404)
            self.end_headers()


def main():
    port = int(os.environ.get("PORT", 8765))
    
    server = HTTPServer(("0.0.0.0", port), StatusHandler)
    
    print(f"🦅 Scout Status API")
    print(f"Listening on http://0.0.0.0:{port}/status")
    print(f"Press Ctrl+C to stop")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        server.shutdown()


if __name__ == "__main__":
    main()
```

