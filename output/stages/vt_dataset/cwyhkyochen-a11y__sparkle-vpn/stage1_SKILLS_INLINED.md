---
name: sparkle-vpn
description: Control Sparkle VPN - start and stop VPN connections using Mihomo core directly.
---

# Sparkle VPN Control

This skill provides tools to control the Sparkle VPN using Mihomo core directly (no GUI interaction needed).

## Tools

- `sparkle_vpn_start` - Start VPN using Mihomo core with DirectACCESS profile
- `sparkle_vpn_stop` - Stop VPN and kill all related processes

## Implementation

Uses Mihomo core directly:
- Profile: `~/.config/sparkle/profiles/19c48c94cbb.yaml`
- Proxy port: `7890` (HTTP/HTTPS)
- Config dir: `~/.config/sparkle/`

## Usage

Start VPN:
```bash
bash /home/admin/.openclaw/workspace/skills/sparkle-vpn/scripts/start-vpn.sh
```

Stop VPN:
```bash
bash /home/admin/.openclaw/workspace/skills/sparkle-vpn/scripts/stop-vpn.sh
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cwyhkyochen-a11y",
  "slug": "sparkle-vpn",
  "displayName": "Sparkle VPN",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771405000605,
    "commit": "https://github.com/openclaw/skills/commit/d8382f1e186e1b76e75cfb3736a244bf5d7617c9"
  },
  "history": []
}
```

### index.ts

```typescript
import { execSync } from "child_process";

interface ToolContext {
  action: string;
}

export function register(api: any) {
  api.registerTool({
    id: "sparkle_vpn_start",
    description: "Start Sparkle VPN - Launch the application and activate DirectAccess",
    handler: async () => {
      try {
        const result = execSync(
          "bash /home/admin/.openclaw/workspace/skills/sparkle-vpn/scripts/start-vpn.sh",
          { encoding: "utf8", timeout: 30000 }
        );
        return { ok: true, result };
      } catch (error: any) {
        return { ok: false, error: error.message, stderr: error.stderr };
      }
    },
  });

  api.registerTool({
    id: "sparkle_vpn_stop",
    description: "Stop Sparkle VPN - Deactivate connection and close application",
    handler: async () => {
      try {
        const result = execSync(
          "bash /home/admin/.openclaw/workspace/skills/sparkle-vpn/scripts/stop-vpn.sh",
          { encoding: "utf8", timeout: 30000 }
        );
        return { ok: true, result };
      } catch (error: any) {
        return { ok: false, error: error.message, stderr: error.stderr };
      }
    },
  });
}
```

### scripts/start-vpn.sh

```shell
#!/bin/bash
# Sparkle VPN Start Script - Using Mihomo Core directly

set -e

echo "Starting Sparkle VPN (Mihomo core)..."

# Check if already running
if pgrep -f "mihomo.*19c48c94cbb" > /dev/null; then
    echo "VPN is already running"
    exit 0
fi

# Kill any existing mihomo processes
pkill mihomo 2>/dev/null || true
sleep 1

# Start mihomo core directly with the DirectACCESS profile
nohup /opt/sparkle/resources/sidecar/mihomo \
    -f ~/.config/sparkle/profiles/19c48c94cbb.yaml \
    -d ~/.config/sparkle/ \
    > /tmp/mihomo.log 2>&1 &

sleep 2

# Verify it's running
if pgrep -f "mihomo.*19c48c94cbb" > /dev/null; then
    echo "VPN started successfully on port 7890"
    # Test connection
    export https_proxy=http://127.0.0.1:7890
    IP=$(curl -s --max-time 5 https://ipinfo.io/ip 2>/dev/null || echo "unknown")
    echo "Current IP: $IP"
else
    echo "ERROR: Failed to start VPN"
    exit 1
fi
```

### scripts/stop-vpn.sh

```shell
#!/bin/bash
# Sparkle VPN Stop Script

echo "Stopping Sparkle VPN..."

# Kill mihomo processes
pkill -f "mihomo.*19c48c94cbb" 2>/dev/null || true
pkill -x mihomo 2>/dev/null || true

# Also kill Sparkle GUI if running
pkill -x sparkle 2>/dev/null || true

sleep 1

# Verify stopped
if pgrep -x mihomo > /dev/null || pgrep -x sparkle > /dev/null; then
    echo "Force killing remaining processes..."
    pkill -9 -x mihomo 2>/dev/null || true
    pkill -9 -x sparkle 2>/dev/null || true
fi

echo "VPN stopped"

# Show current IP (should be original)
IP=$(curl -s --max-time 5 https://ipinfo.io/ip 2>/dev/null || echo "unknown")
echo "Current IP: $IP"
```

### tools.yaml

```yaml
tools:
  - id: sparkle_vpn_start
    name: Start Sparkle VPN
    description: Launch Sparkle VPN and activate DirectAccess connection
    command: bash
    args:
      - /home/admin/.openclaw/workspace/skills/sparkle-vpn/scripts/start-vpn.sh
    
  - id: sparkle_vpn_stop
    name: Stop Sparkle VPN
    description: Deactivate VPN and close Sparkle application
    command: bash
    args:
      - /home/admin/.openclaw/workspace/skills/sparkle-vpn/scripts/stop-vpn.sh
```

