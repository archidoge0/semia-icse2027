---
name: lan-media-server
description: Share images, screenshots, and files from the AI workspace to users on the local network via HTTP. Use when the agent needs to show images, browser screenshots, or any files to the user and the current channel doesn't support inline media (e.g., webchat, CLI). Starts a lightweight Node.js static file server on LAN, managed by systemd. Drop files in the shared directory and send the user a clickable URL.
---

# LAN Media Server

Lightweight HTTP file server for sharing agent-generated media (screenshots, images, documents) with users on the local network.

## Why

Many AI assistant channels (webchat, CLI, SSH) can't display inline images. This skill solves that by serving files over HTTP on your LAN — drop a file, send a link.

## Quick Start

```bash
bash scripts/setup.sh
```

This creates the shared directory, installs the server script, creates a systemd user service, and starts it.

**Default config:**
- Port: `18801`
- Serve directory: `$HOME/projects/shared-media`
- Accessible at: `http://<LAN_IP>:18801/<filename>`

Override with environment variables:
```bash
MEDIA_PORT=9090 MEDIA_ROOT=/tmp/media bash scripts/setup.sh
```

## Usage Pattern

When you need to show an image or file to the user:

1. Save/copy the file to the shared media directory
2. Send the user a link: `http://<server-LAN-IP>:<port>/<filename>`

Example for browser screenshots:
```bash
cp /path/to/screenshot.jpg ~/projects/shared-media/my-screenshot.jpg
# Then send: http://192.168.1.91:18801/my-screenshot.jpg
```

Use descriptive filenames — the directory is flat and user-visible.

## Management

```bash
# Check status
systemctl --user status media-server

# Restart
systemctl --user restart media-server

# View logs
journalctl --user -u media-server -f

# Stop and disable
systemctl --user stop media-server
systemctl --user disable media-server
```

## Security Notes

- Serves files only on LAN (0.0.0.0 but typically behind NAT)
- No authentication — don't put sensitive files in the shared directory
- Path traversal is blocked (files must be under MEDIA_ROOT)
- No directory listing — must know the exact filename

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nagellack5c",
  "slug": "lan-media-server",
  "displayName": "LAN Media Server",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770648434763,
    "commit": "https://github.com/openclaw/skills/commit/3ab023991c8b247dc6fcaa529fb15efdcf7f8102"
  },
  "history": []
}
```

### scripts/server.js

```javascript
#!/usr/bin/env node
// LAN Media Server — lightweight static file server for AI agent media sharing
const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = parseInt(process.env.MEDIA_PORT || '18801', 10);
const MEDIA_ROOT = path.resolve(process.env.MEDIA_ROOT || path.join(process.env.HOME, 'projects/shared-media'));

const MIME = {
  '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png',
  '.gif': 'image/gif', '.webp': 'image/webp', '.svg': 'image/svg+xml',
  '.mp4': 'video/mp4', '.webm': 'video/webm', '.mp3': 'audio/mpeg',
  '.ogg': 'audio/ogg', '.wav': 'audio/wav', '.pdf': 'application/pdf',
  '.html': 'text/html', '.json': 'application/json', '.txt': 'text/plain',
  '.css': 'text/css', '.js': 'application/javascript', '.zip': 'application/zip',
};

const server = http.createServer((req, res) => {
  if (req.method !== 'GET') {
    res.writeHead(405); res.end('Method Not Allowed'); return;
  }

  let urlPath;
  try {
    urlPath = decodeURIComponent(req.url.split('?')[0]);
  } catch {
    res.writeHead(400); res.end('Bad request'); return;
  }

  // Block null bytes and double-encoded traversal
  if (urlPath.includes('\0') || urlPath.includes('..')) {
    res.writeHead(403); res.end('Forbidden'); return;
  }

  const safePath = path.normalize(urlPath);
  const filePath = path.join(MEDIA_ROOT, safePath);

  // Block path traversal
  if (!filePath.startsWith(MEDIA_ROOT + path.sep) && filePath !== MEDIA_ROOT) {
    res.writeHead(403); res.end('Forbidden'); return;
  }

  // Block directory listing (root path returns simple status)
  if (filePath === MEDIA_ROOT || filePath === MEDIA_ROOT + '/') {
    res.writeHead(200, { 'Content-Type': 'text/plain' });
    res.end('LAN Media Server OK\n');
    return;
  }

  fs.stat(filePath, (err, stats) => {
    if (err || !stats.isFile()) {
      res.writeHead(404); res.end('Not found'); return;
    }
    const ext = path.extname(filePath).toLowerCase();
    res.writeHead(200, {
      'Content-Type': MIME[ext] || 'application/octet-stream',
      'Content-Length': stats.size,
      'Cache-Control': 'public, max-age=3600',
      'X-Content-Type-Options': 'nosniff',
      'Content-Security-Policy': "default-src 'none'; img-src 'self'; media-src 'self'; style-src 'unsafe-inline'",
    });
    fs.createReadStream(filePath).pipe(res);
  });
});

server.listen(PORT, '0.0.0.0', () => {
  console.log(`LAN Media Server running on http://0.0.0.0:${PORT}`);
  console.log(`Serving: ${MEDIA_ROOT}`);
});
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# Setup LAN Media Server as a systemd user service
set -euo pipefail

PORT="${MEDIA_PORT:-18801}"
MEDIA_ROOT="${MEDIA_ROOT:-$HOME/projects/shared-media}"
SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SERVER_SCRIPT="$SKILL_DIR/scripts/server.js"
SERVICE_DIR="$HOME/.config/systemd/user"
SERVICE_FILE="$SERVICE_DIR/media-server.service"

# Detect node
NODE_BIN="$(command -v node 2>/dev/null || echo '/usr/bin/node')"
if [[ ! -x "$NODE_BIN" ]]; then
  echo "❌ Node.js not found. Install it first." >&2
  exit 1
fi

# Create shared media directory
mkdir -p "$MEDIA_ROOT"
echo "📁 Media directory: $MEDIA_ROOT"

# Create systemd user service
mkdir -p "$SERVICE_DIR"
cat > "$SERVICE_FILE" <<EOF
[Unit]
Description=LAN Media Server (port $PORT)
After=network.target

[Service]
ExecStart=$NODE_BIN $SERVER_SCRIPT
Restart=always
RestartSec=3
Environment=NODE_ENV=production
Environment="MEDIA_PORT=$PORT"
Environment="MEDIA_ROOT=$MEDIA_ROOT"

[Install]
WantedBy=default.target
EOF

echo "📝 Created service: $SERVICE_FILE"

# Enable and start
systemctl --user daemon-reload
systemctl --user enable media-server.service
systemctl --user restart media-server.service

echo ""
echo "✅ LAN Media Server running!"
echo "   Port: $PORT"
echo "   Directory: $MEDIA_ROOT"

# Detect LAN IP
LAN_IP=$(hostname -I 2>/dev/null | awk '{print $1}' || echo "localhost")
echo "   URL: http://$LAN_IP:$PORT/"
echo ""
echo "💡 Drop files into $MEDIA_ROOT and share links like:"
echo "   http://$LAN_IP:$PORT/my-screenshot.jpg"

# Check lingering (needed for services to survive logout)
if ! loginctl show-user "$(whoami)" 2>/dev/null | grep -q 'Linger=yes'; then
  echo ""
  echo "⚠️  User lingering not enabled. Run this to survive reboots:"
  echo "   sudo loginctl enable-linger $(whoami)"
fi
```

