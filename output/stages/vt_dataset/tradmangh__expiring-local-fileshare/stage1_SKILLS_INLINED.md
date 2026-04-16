---
name: expiring-local-fileshare
description: Lets OpenClaw safely share single files from its local workspace via expiring, tokenized HTTP links (local-network/VPN only). Hours are configurable (default 1h). Optional one-time access. **Token cost:** ~200-500 tokens per use (skill body ~1k tokens, minimal execution overhead).
read_when:
  - User asks for a shareable link to a file
  - User mentions "link", "share file", or wants to access a workspace file from browser
  - User needs to open/view a file (especially images, markdown, PDFs)
metadata:
  openclaw:
    emoji: "📤"
    requires:
      bins: ["node"]
---

# Internal Fileshare

Share single workspace files via expiring HTTP links (tokenized, local-network only).

## Features

- ✅ **Single-file sharing** (no directory browsing)
- ✅ **Time-limited tokens** (default **1h**, configurable; max 24h)
- ✅ **Optional one-time access** (token invalid after first successful download)
- ✅ **Local/VPN-only** (RFC1918 private ranges + localhost)
- ✅ **UTF-8 encoding** (proper display of German umlauts, etc.)
- ✅ **No-cache headers** (always fresh content)
- ✅ **Auto-cleanup** (servers can be killed when done)

## Install / Update (ClawHub)

Install:
```bash
clawhub install expiring-local-fileshare
```

Update:
```bash
clawhub update expiring-local-fileshare
```

---

## Usage

### Share a single file

```bash
{baseDir}/scripts/share.sh /path/to/file.md [port] [hours] [once]
```

**Parameters:**
- `file-path` (required): Absolute path to file
- `port` (optional): Port number (default: auto-assigned 8888+)
- `hours` (optional): Validity in hours (default: **1**, max: 24)
- `once` (optional): Set to `once` or `1` for one-time access

**Output:**
Returns clickable HTTP link with token, valid for specified duration.

### Example

```bash
# Share a markdown file (1h, auto-port)
{baseDir}/scripts/share.sh ~/.openclaw/workspace/projects/my-project/README.md

# Share an image (12h, port 9000)
{baseDir}/scripts/share.sh ~/image.png 9000 12

# Share a file (one-time access, 1h)
{baseDir}/scripts/share.sh ~/secrets.txt 9001 1 once
```

## How It Works

1. Starts a lightweight Node.js HTTP server on specified port
2. Generates random 32-char hex token
3. Returns URL: `http://192.168.0.219:PORT/?token=XXXXX`
4. Validates:
   - Source IP (must be LAN or VPN)
   - Token match
   - Expiry time
5. Serves file with correct MIME type and UTF-8 encoding
6. Logs all access attempts

## Security

- **Workspace-only by default**: refuses to share files outside `~/.openclaw/workspace` (override via `FILESHARE_ALLOW_ANY_PATH=1`, not recommended)
- **Local-only**: Only serves to private IP ranges (RFC1918) + localhost (VPN counts).
- **Token-based**: 128-bit random tokens (computationally infeasible to guess)
- **Time-limited**: Hard expiry after N hours (default 1h, max 24h)
- **Optional one-time**: Token invalid after first successful download
- **No listing**: Only serves the specified file, no directory browsing
- **No caching**: Forces fresh content load

## Supported File Types

Auto-detected MIME types:
- `.png` → `image/png`
- `.jpg`, `.jpeg` → `image/jpeg`
- `.md` → `text/markdown; charset=utf-8`
- `.txt` → `text/plain; charset=utf-8`
- Others → `application/octet-stream`

## Disable / Uninstall

There is no background service by default.

### Stop active shares
```bash
# Kill a specific port
kill $(lsof -t -i:8888)

# Kill all fileshare servers started via this skill
pkill -f "share-file.js"
```

### Uninstall (ClawHub)
If installed into `~/.openclaw/skills`:
```bash
rm -rf ~/.openclaw/skills/expiring-local-fileshare
```

---

## Stopping Shares

```bash
# Kill a specific port
kill $(lsof -t -i:8888)

# Kill all fileshare servers started via this skill
pkill -f "share-file.js"
```

## Policy / Defaults

- **Single files only** (no folder shares)
- **Default validity: 1h**
- **Max validity: 24h**
- **Local/VPN only** (RFC1918 + localhost)
- **No public "anyone with link"**

## Troubleshooting

**Wrong encoding (umlauts broken)?**
→ Fixed in latest version (UTF-8 charset in headers)

**Old version served?**
→ Kill old server + restart (no-cache headers prevent browser caching)

**Can't access from outside?**
→ VPN required (home network topology uses NAT/masquerade, see `docs/internal-fileshare.md`)

**Port already in use?**
→ Use different port or kill existing server

## [Inlined Source Files]

### METADATA.json

```json
{
  "slug": "expiring-local-fileshare",
  "name": "Expiring Local Fileshare",
  "version": "1.0.2",
  "description": "Lets OpenClaw safely share files with the user from its local workspace via expiring, tokenized links (default 1h). Optional one-time access.",
  "author": "tradmangh",
  "tags": ["utility", "fileshare", "local", "expiring", "one-time", "security"],
  "homepage": "https://github.com/tradmangh",
  "license": "MIT",
  "requires": {
    "bins": ["node", "bash", "lsof"],
    "openclaw": ">=2025.1.0"
  },
  "permissions": ["filesystem", "network"],
  "cron": false
}
```

### _meta.json

```json
{
  "owner": "tradmangh",
  "slug": "expiring-local-fileshare",
  "displayName": "Expiring Local Fileshare",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771363834076,
    "commit": "https://github.com/openclaw/skills/commit/33677c8bacf77fa08a99855341871343d0258c46"
  },
  "history": []
}
```

### scripts/share-file.js

```javascript
#!/usr/bin/env node

/**
 * Internal Single-File Share (Tom-only)
 * - Serves a single file with a time-limited token URL
 * - Max 24h validity
 * - LAN-only (192.168.0.0/24)
 */

const http = require('http');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const os = require('os');

const args = process.argv.slice(2);
const filePath = args[0];
const port = parseInt(args[1] || '8888');
const validityHours = parseInt(args[2] || '1');
const oneTime = (args[3] || '0') === '1';

if (!filePath || !fs.existsSync(filePath)) {
    console.error('Usage: node share-file.js <file-path> [port=8888] [validity-hours=1] [one-time=0|1]');
    process.exit(1);
}

// Max 24h
if (validityHours > 24) {
    console.error('⚠️  Max validity is 24h, capping at 24h');
}
const effectiveHours = Math.min(validityHours, 24);

const WORKSPACE_DIR = process.env.OPENCLAW_WORKSPACE || path.join(os.homedir(), '.openclaw', 'workspace');

// Enforce that only files under the OpenClaw workspace can be shared by default.
// Override ONLY if you explicitly know what you're doing.
const allowAnyPath = (process.env.FILESHARE_ALLOW_ANY_PATH || '0') === '1';
const resolved = fs.realpathSync(filePath);
const workspaceResolved = fs.realpathSync(WORKSPACE_DIR);

if (!allowAnyPath && !resolved.startsWith(workspaceResolved + path.sep)) {
    console.error(`❌ Refusing to share file outside workspace: ${resolved}`);
    console.error(`   Workspace: ${workspaceResolved}`);
    console.error('   Set FILESHARE_ALLOW_ANY_PATH=1 to override (not recommended).');
    process.exit(2);
}

const token = crypto.randomBytes(16).toString('hex');
const expiresAt = Date.now() + (effectiveHours * 60 * 60 * 1000);
let consumed = false;
const fileName = path.basename(filePath);
const fileSize = fs.statSync(resolved).size;

function normalizeIp(rawIp) {
    if (!rawIp) return '';
    // Handle IPv6-mapped IPv4 addresses like ::ffff:192.168.0.10
    if (rawIp.startsWith('::ffff:')) return rawIp.replace('::ffff:', '');
    return rawIp;
}

function isPrivateIPv4(ip) {
    const parts = ip.split('.').map(n => parseInt(n, 10));
    if (parts.length !== 4 || parts.some(n => Number.isNaN(n))) return false;

    const [a, b] = parts;
    if (a === 10) return true;
    if (a === 192 && b === 168) return true;
    if (a === 172 && b >= 16 && b <= 31) return true;
    return false;
}

const server = http.createServer((req, res) => {
    const clientIpRaw = req.socket.remoteAddress;
    const clientIp = normalizeIp(clientIpRaw);

    // Local-only check (RFC1918 + localhost)
    const isLocalhost = clientIp === '127.0.0.1' || clientIp === '::1';
    const isAllowed = isLocalhost || isPrivateIPv4(clientIp);

    if (!isAllowed) {
        res.writeHead(403, { 'Content-Type': 'text/plain; charset=utf-8' });
        res.end('Access denied: local-network/VPN only');
        console.log(`❌ Blocked access from ${clientIpRaw}`);
        return;
    }

    const url = new URL(req.url, `http://localhost:${port}`);

    // Check token
    if (url.searchParams.get('token') !== token) {
        res.writeHead(403, { 'Content-Type': 'text/plain; charset=utf-8' });
        res.end('Invalid or missing token');
        console.log(`❌ Invalid token from ${clientIpRaw}`);
        return;
    }

    // One-time token support
    if (oneTime && consumed) {
        res.writeHead(410, { 'Content-Type': 'text/plain; charset=utf-8' });
        res.end('Link already used (one-time access)');
        console.log(`⛔ One-time link already used; blocked ${clientIpRaw}`);
        return;
    }

    // Expiry check
    if (Date.now() > expiresAt) {
        res.writeHead(410, { 'Content-Type': 'text/plain; charset=utf-8' });
        res.end('Link expired');
        console.log(`⏰ Expired link access from ${clientIpRaw}`);
        return;
    }

    // Serve file
    const mimeType = fileName.endsWith('.png') ? 'image/png' :
                     fileName.endsWith('.jpg') || fileName.endsWith('.jpeg') ? 'image/jpeg' :
                     fileName.endsWith('.md') ? 'text/markdown; charset=utf-8' :
                     fileName.endsWith('.txt') ? 'text/plain; charset=utf-8' :
                     'application/octet-stream';

    res.writeHead(200, {
        'Content-Type': mimeType,
        'Content-Length': fileSize,
        'Content-Disposition': `inline; filename="${fileName}"`,
        'Cache-Control': 'no-cache, no-store, must-revalidate'
    });

    const fileStream = fs.createReadStream(resolved);
    fileStream.pipe(res);

    fileStream.on('end', () => {
        if (oneTime) consumed = true;
    });

    console.log(`✅ Served ${fileName} to ${clientIpRaw}${oneTime ? ' (one-time)' : ''}`);
});

server.listen(port, '0.0.0.0', () => {
    const ifaces = os.networkInterfaces();
    const allAddrs = Object.values(ifaces).flat().filter(Boolean);
    const ipv4 = allAddrs.find(a => a.family === 'IPv4' && !a.internal);
    const localIp = ipv4?.address || '127.0.0.1';
    const shareUrl = `http://${localIp}:${port}/?token=${token}`;
    const expiresIn = Math.round((expiresAt - Date.now()) / 1000 / 60 / 60);

    console.log(`\n📤 File Share Active`);
    console.log(`   File: ${fileName} (${(fileSize / 1024).toFixed(1)} KB)`);
    console.log(`   Link: ${shareUrl}`);
    console.log(`   Expires: ${new Date(expiresAt).toISOString()} (in ${expiresIn}h)`);
    console.log(`   Scope: local-network/VPN only (RFC1918 + localhost)`);
    console.log(`   One-time: ${oneTime ? 'yes' : 'no'}\n`);
    console.log(`Press Ctrl+C to stop.\n`);
});
```

### scripts/share.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SHARE_SCRIPT="$SCRIPT_DIR/share-file.js"

FILE_PATH="${1:-}"
PORT="${2:-8888}"
HOURS="${3:-1}"

if [[ -z "$FILE_PATH" ]] || [[ ! -f "$FILE_PATH" ]]; then
    echo "Usage: $0 <file-path> [port=8888] [hours=1] [once]"
    exit 1
fi

# Max 24h
if [[ "$HOURS" -gt 24 ]]; then
    echo "⚠️  Max validity is 24h, capping at 24h"
    HOURS=24
fi

# Find next available port if default is in use
while lsof -i:"$PORT" >/dev/null 2>&1; do
    echo "⚠️  Port $PORT in use, trying $((PORT+1))"
    PORT=$((PORT+1))
done

# Start server in background
ONCE_ARG="${4:-}"
ONCE="0"
if [[ "$ONCE_ARG" == "once" || "$ONCE_ARG" == "1" || "$ONCE_ARG" == "true" ]]; then
    ONCE="1"
fi

node "$SHARE_SCRIPT" "$FILE_PATH" "$PORT" "$HOURS" "$ONCE" > /tmp/share-$PORT.log 2>&1 &
PID=$!

# Wait for server to start
sleep 1

# Extract link from log
if [[ -f /tmp/share-$PORT.log ]]; then
    LINK=$(grep "Link:" /tmp/share-$PORT.log | sed -E 's/^.*Link:[[:space:]]*//')
    FULL_PATH=$(realpath "$FILE_PATH")
    
    # Extract path relative to workspace
    WORKSPACE_PATH="${HOME}/.openclaw/workspace"
    REL_PATH="${FULL_PATH#$WORKSPACE_PATH/}"
    
    echo "📂 $REL_PATH"
    echo "🔗 $LINK"
    echo ""
    echo "Server PID: $PID | Stop: kill $PID"
else
    echo "❌ Failed to start share server (see /tmp/share-$PORT.log)"
    exit 1
fi
```

