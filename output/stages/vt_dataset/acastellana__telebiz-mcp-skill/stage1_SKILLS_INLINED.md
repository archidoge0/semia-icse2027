---
name: telebiz-mcp
description: Access Telegram data via MCP using the telebiz-tt browser client. Lists chats, reads messages, searches, manages folders, and sends messages through an authenticated Telegram session.
metadata: {"clawdbot":{"emoji":"📱"}}
---

# telebiz-mcp

MCP integration for Telegram via telebiz-tt browser client.

## Quick Rules (read this first)
- **Rate limits are strict**: max 20 calls/request, 30 calls/min, 500ms between calls, heavy ops 1s.
- For adding many chats to folders: **do NOT use `batchAddToFolder` with multiple chatIds** (known bug). Loop `addChatToFolder` sequentially.
- For CRM linking: `linkEntityToChat` is **unstable** in our tests. We observed `company` failing with Validation error, and at one point `organization` succeeding — but later `organization` also failed. Treat `linkEntityToChat` as unreliable until upstream clarifies schema/feature flags.
- Prefer reversible operations and clean up test artifacts (folders, groups) immediately.

## Architecture

```
┌──────────────┐     ┌──────────────────┐     ┌─────────────────┐
│ Clawdbot     │────▶│ MCP Server       │────▶│ WebSocket Relay │
│ (mcporter)   │     │ (stdio)          │     │ (port 9716)     │
└──────────────┘     └──────────────────┘     └────────┬────────┘
                                                       │
                                                       ▼
                                              ┌─────────────────┐
                                              │ Browser         │
                                              │ (telebiz-tt)    │
                                              │ [executor]      │
                                              └─────────────────┘
```

## Quick Setup

### Prerequisites
- Node.js 18+
- Telegram account

### 1. Install telebiz-mcp

```bash
npm install -g @telebiz/telebiz-mcp
```

### 2. Open Telebiz in browser

Go to **https://telebiz.io** and login with your Telegram account.

### 3. Start the HTTP server

```bash
cd ~/clawd/skills/telebiz-mcp
./start-http.sh
```

This starts a persistent server that:
- Runs telebiz-mcp internally
- Keeps browser connection alive  
- Exposes HTTP API on port 9718

### 4. Enable MCP in Telebiz

In telebiz.io: **Settings → Agent → Local MCP**

The status should show "Connected" once the server is running.

### 4. Verify connection

```bash
# Quick health check
cd ~/clawd/skills/telebiz-mcp
npm run health

# Should show:
# 📱 Telebiz MCP Status
# ────────────────────
# Relay: ✅ Running
# Executor: ✅ Connected
# Tools: 31 available
```

### 5. Test via mcporter

```bash
cd ~/clawd
mcporter call telebiz.listChats limit:5
```

## Health Monitoring

### Manual Check

```bash
# Check status
npm run health

# JSON output for automation
node dist/health.js --json
```

### Monitor Script

The monitor tracks state changes and can be used with cron:

```bash
# Check and alert on changes
npm run monitor

# Quiet mode - only output on state change
node dist/monitor.js --quiet

# JSON output
node dist/monitor.js --json
```

Exit codes:
- `0` = Healthy (relay up, executor connected)
- `1` = Degraded (relay up, executor disconnected)
- `2` = Down (relay not running)
- `3` = State changed (for alerting)

### Cron Integration

Add to crontab for periodic monitoring:

```bash
# Check every 5 minutes, alert on changes
*/5 * * * * cd ~/clawd/skills/telebiz-mcp && node dist/monitor.js --quiet >> /var/log/telebiz-monitor.log 2>&1
```

### Heartbeat Integration

Add to `HEARTBEAT.md` for Clawdbot monitoring:

```markdown
### Telebiz MCP (every 2h)
- [ ] Run: `cd ~/clawd/skills/telebiz-mcp && npm run health`
- [ ] If degraded/down: Alert Albert via Telegram
```

## Available Tools

### Chat Tools
| Tool | Description |
|------|-------------|
| `listChats` | List chats with filters (type, unread, archived, etc.) |
| `getChatInfo` | Get detailed chat information |
| `getCurrentChat` | Get currently open chat |
| `openChat` | Navigate to a chat |
| `archiveChat` | Archive a chat |
| `unarchiveChat` | Unarchive a chat |
| `pinChat` | Pin a chat |
| `unpinChat` | Unpin a chat |
| `muteChat` | Mute notifications |
| `unmuteChat` | Unmute notifications |
| `deleteChat` | Delete/leave chat ⚠️ |

### Message Tools
| Tool | Description |
|------|-------------|
| `sendMessage` | Send text message (markdown supported) |
| `forwardMessages` | Forward messages between chats |
| `deleteMessages` | Delete messages ⚠️ |
| `searchMessages` | Search globally or in a chat |
| `getRecentMessages` | Get message history |
| `markChatAsRead` | Mark all messages as read |

### Folder Tools
| Tool | Description |
|------|-------------|
| `listFolders` | List all chat folders |
| `createFolder` | Create a new folder |
| `addChatToFolder` | Add chat to folders |
| `removeChatFromFolder` | Remove chat from folders |
| `deleteFolder` | Delete a folder ⚠️ |

### Member Tools
| Tool | Description |
|------|-------------|
| `getChatMembers` | List group/channel members |
| `addChatMembers` | Add users to group |
| `removeChatMember` | Remove user from group |
| `createGroup` | Create a new group |

### User Tools
| Tool | Description |
|------|-------------|
| `searchUsers` | Search by name/username |
| `getUserInfo` | Get user details |

### Batch Tools
| Tool | Description |
|------|-------------|
| `batchSendMessage` | Send to multiple chats |
| `batchAddToFolder` | Add multiple chats to folder |
| `batchArchive` | Archive multiple chats |

## Usage Examples

### Find chats waiting for my reply
```bash
mcporter call telebiz.listChats iAmLastSender=false hasUnread=true limit:20
```

### Find stale conversations I started
```bash
mcporter call telebiz.listChats iAmLastSender=true lastMessageOlderThanDays:7 limit:20
```

### Search all messages
```bash
mcporter call telebiz.searchMessages query="invoice" limit:20
```

### Search in specific chat
```bash
mcporter call telebiz.searchMessages query="meeting" chatId=-1001234567890 limit:10
```

### Send message
```bash
mcporter call telebiz.sendMessage chatId=-1001234567890 text="Hello from Clawdbot!"
```

### Get recent messages
```bash
mcporter call telebiz.getRecentMessages chatId=-1001234567890 limit:50
```

### Paginate through history
```bash
# Page 1 (newest 50)
mcporter call telebiz.getRecentMessages chatId=-1001234567890 limit:50 offset:0

# Page 2 (messages 51-100)
mcporter call telebiz.getRecentMessages chatId=-1001234567890 limit:50 offset:50
```

### Organize chats
```bash
# List folders
mcporter call telebiz.listFolders

# Add chats to folder
mcporter call telebiz.batchAddToFolder chatIds='["-1001234","-1001235"]' folderId:5
```

## Rate Limiting

The browser enforces rate limits to prevent Telegram flood protection:
- **Max calls per request**: 20
- **Max calls per minute**: 30
- **Min delay between calls**: 500ms
- **Delay for heavy operations** (send/forward/delete): 1s

(These values come from the Telebiz UI and are the effective limits we observed in practice.)

## Known Issues / Workarounds (Feb 2026)

### `batchAddToFolder` fails for multiple chatIds
Observed behavior:
- `batchAddToFolder(folderId, chatIds=[one])` works (or reports `alreadyIncluded`)
- `batchAddToFolder(folderId, chatIds=[two or more])` fails with: **"Error: Failed to update folder"**
- Repro confirmed for both:
  - Auto + another **group**
  - Auto + a **private** chat

**Workaround:** loop sequentially:
- `addChatToFolder(chatId=A, folderIds=[folderId])`
- `addChatToFolder(chatId=B, folderIds=[folderId])`

### `linkEntityToChat` is unstable / schema mismatch
Observed behavior (Feb 2026):
- `linkEntityToChat` returns **"Validation error"** for `entityType=deal`, `contact`, and `company`.
- In one run, using `entityType="organization"` successfully linked a HubSpot company to a chat — but later `organization` also returned **"Validation error"**.

**Implication:** this tool is either behind a feature flag, has changing server-side validation, or the published schema/enums don’t match what the backend expects.

**Workaround:**
- Prefer linking via `createContact/createDeal/createCompany` (these link to the chat at creation time).
- Use `associateEntities` to connect deal↔company/contact.
- Don’t depend on `linkEntityToChat` until upstream provides a stable contract + better error messages.

## Troubleshooting

### Relay not starting
```bash
# Check if port is in use
ss -tlnp | grep 9716

# Kill existing process
pkill -f "relay.js"

# Start fresh
./start-relay.sh
```

### Browser not connecting
1. Verify relay is running: `npm run health`
2. Check browser console (F12) for WebSocket errors
3. Ensure MCP is enabled in Settings → Agent → Enable MCP
4. Try refreshing the telebiz-tt page

### "Executor not connected" error
The browser tab with telebiz-tt must be:
- Open and visible (not suspended)
- Logged into Telegram
- MCP enabled in settings

### Rate limit errors
- Reduce batch sizes
- Add delays between operations
- Be more specific in filters to reduce API calls

### Session expired
If Telegram session expires:
1. Refresh the telebiz-tt browser page
2. Re-login if prompted
3. Re-enable MCP in settings

## Configuration

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `TELEBIZ_PORT` | `9716` | Relay WebSocket port |
| `TELEBIZ_RELAY_URL` | `ws://localhost:9716` | Relay URL for MCP server |
| `TELEBIZ_STATE_FILE` | `~/.telebiz-mcp-state.json` | Monitor state file |

### mcporter Config

Located at `~/clawd/config/mcporter.json`:

```json
{
  "mcpServers": {
    "telebiz": {
      "url": "http://localhost:9718/mcp"
    }
  }
}
```

**Note**: Use the HTTP URL (not stdio) to avoid spawning conflicts.

## Security Notes

- The browser holds your Telegram session - keep it secure
- Don't expose the relay port (9716) to the internet
- Review tool calls before executing destructive operations
- Rate limits help prevent accidental spam

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "acastellana",
  "slug": "telebiz-mcp-skill",
  "displayName": "Telebiz Mcp",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770055774497,
    "commit": "https://github.com/clawdbot/skills/commit/a99b818e86a80945ebfd66654136285486f54337"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "telebiz-mcp",
  "version": "1.0.0",
  "description": "MCP integration for Telegram via telebiz-tt browser client",
  "type": "module",
  "main": "dist/mcp-server.js",
  "bin": {
    "telebiz-health": "dist/health.js",
    "telebiz-monitor": "dist/monitor.js"
  },
  "scripts": {
    "build": "tsc",
    "relay": "node dist/relay.js",
    "mcp": "node dist/mcp-server.js",
    "health": "node dist/health.js",
    "monitor": "node dist/monitor.js",
    "dev:relay": "tsx src/relay.ts",
    "dev:mcp": "tsx src/mcp-server.ts",
    "test": "npm run health"
  },
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.0.0",
    "ws": "^8.18.0"
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "@types/ws": "^8.5.0",
    "tsx": "^4.19.0",
    "typescript": "^5.6.0"
  }
}
```

### src/daemon.ts

```typescript
#!/usr/bin/env node
/**
 * Telebiz MCP Daemon
 * 
 * Keeps telebiz-mcp running persistently and exposes an HTTP API for tool calls.
 * This solves the browser reconnection timing issue.
 * 
 * Usage:
 *   node daemon.js start   - Start the daemon
 *   node daemon.js stop    - Stop the daemon  
 *   node daemon.js status  - Check status
 *   node daemon.js call <tool> [args]  - Call a tool
 */

import { spawn, ChildProcess } from 'child_process';
import * as http from 'http';
import * as fs from 'fs';
import * as path from 'path';

const PORT = 9717;  // HTTP API port (9716 is WebSocket)
const PID_FILE = path.join(process.env.HOME || '/tmp', '.telebiz-daemon.pid');
const LOG_FILE = path.join(process.env.HOME || '/tmp', '.telebiz-daemon.log');

let mcpProcess: ChildProcess | null = null;
let isConnected = false;
let toolsLoaded = 0;
let pendingRequests: Map<string, { resolve: Function, reject: Function, timeout: NodeJS.Timeout }> = new Map();

function log(msg: string) {
  const line = `[${new Date().toISOString()}] ${msg}\n`;
  fs.appendFileSync(LOG_FILE, line);
  console.log(msg);
}

function generateId(): string {
  return `req_${Date.now()}_${Math.random().toString(36).slice(2, 9)}`;
}

function startMcpProcess(): Promise<void> {
  return new Promise((resolve, reject) => {
    log('Starting telebiz-mcp process...');
    
    mcpProcess = spawn('telebiz-mcp', [], {
      stdio: ['pipe', 'pipe', 'pipe'],
    });

    mcpProcess.stderr?.on('data', (data: Buffer) => {
      const msg = data.toString();
      log(`[MCP] ${msg.trim()}`);
      
      if (msg.includes('Loaded') && msg.includes('tools')) {
        const match = msg.match(/Loaded (\d+) tools/);
        if (match) {
          toolsLoaded = parseInt(match[1]);
          isConnected = true;
          log(`Browser connected with ${toolsLoaded} tools`);
        }
      }
      if (msg.includes('disconnected')) {
        isConnected = false;
        toolsLoaded = 0;
        log('Browser disconnected');
      }
    });

    mcpProcess.stdout?.on('data', (data: Buffer) => {
      try {
        const lines = data.toString().trim().split('\n');
        for (const line of lines) {
          if (!line) continue;
          const msg = JSON.parse(line);
          
          // Handle MCP responses
          if (msg.id && pendingRequests.has(msg.id.toString())) {
            const pending = pendingRequests.get(msg.id.toString())!;
            clearTimeout(pending.timeout);
            pendingRequests.delete(msg.id.toString());
            pending.resolve(msg);
          }
        }
      } catch (e) {
        // Ignore parse errors
      }
    });

    mcpProcess.on('error', (err) => {
      log(`MCP process error: ${err.message}`);
      reject(err);
    });

    mcpProcess.on('exit', (code) => {
      log(`MCP process exited with code ${code}`);
      isConnected = false;
      mcpProcess = null;
      
      // Auto-restart after 5 seconds
      setTimeout(() => {
        if (!mcpProcess) {
          log('Auto-restarting MCP process...');
          startMcpProcess().catch(log);
        }
      }, 5000);
    });

    // Wait for process to start
    setTimeout(resolve, 1000);
  });
}

async function callTool(tool: string, args: Record<string, unknown>): Promise<unknown> {
  if (!mcpProcess || !mcpProcess.stdin) {
    throw new Error('MCP process not running');
  }

  const id = generateId();
  
  // Build MCP request
  const request = {
    jsonrpc: '2.0',
    id,
    method: 'tools/call',
    params: {
      name: tool,
      arguments: args,
    },
  };

  return new Promise((resolve, reject) => {
    const timeout = setTimeout(() => {
      pendingRequests.delete(id);
      reject(new Error('Request timeout'));
    }, 30000);

    pendingRequests.set(id, { resolve, reject, timeout });
    
    mcpProcess!.stdin!.write(JSON.stringify(request) + '\n');
  });
}

function startHttpServer(): http.Server {
  const server = http.createServer(async (req, res) => {
    res.setHeader('Content-Type', 'application/json');
    
    if (req.url === '/status') {
      res.end(JSON.stringify({
        running: !!mcpProcess,
        connected: isConnected,
        tools: toolsLoaded,
        pid: mcpProcess?.pid,
      }));
      return;
    }

    if (req.url === '/call' && req.method === 'POST') {
      let body = '';
      req.on('data', chunk => body += chunk);
      req.on('end', async () => {
        try {
          const { tool, args } = JSON.parse(body);
          const result = await callTool(tool, args || {});
          res.end(JSON.stringify({ success: true, result }));
        } catch (err) {
          res.statusCode = 500;
          res.end(JSON.stringify({ 
            success: false, 
            error: err instanceof Error ? err.message : String(err) 
          }));
        }
      });
      return;
    }

    res.statusCode = 404;
    res.end(JSON.stringify({ error: 'Not found' }));
  });

  server.listen(PORT, () => {
    log(`HTTP API listening on port ${PORT}`);
  });

  return server;
}

async function main() {
  const cmd = process.argv[2];

  if (cmd === 'status') {
    try {
      const res = await fetch(`http://localhost:${PORT}/status`);
      const status = await res.json() as { connected: boolean };
      console.log(JSON.stringify(status, null, 2));
      process.exit(status.connected ? 0 : 1);
    } catch {
      console.log('Daemon not running');
      process.exit(2);
    }
    return;
  }

  if (cmd === 'stop') {
    if (fs.existsSync(PID_FILE)) {
      const pid = fs.readFileSync(PID_FILE, 'utf-8').trim();
      try {
        process.kill(parseInt(pid), 'SIGTERM');
        fs.unlinkSync(PID_FILE);
        console.log('Daemon stopped');
      } catch {
        console.log('Daemon not running');
      }
    }
    return;
  }

  if (cmd === 'call') {
    const tool = process.argv[3];
    const argsJson = process.argv[4] || '{}';
    
    try {
      const res = await fetch(`http://localhost:${PORT}/call`, {
        method: 'POST',
        body: JSON.stringify({ tool, args: JSON.parse(argsJson) }),
      });
      const result = await res.json() as { success: boolean };
      console.log(JSON.stringify(result, null, 2));
      process.exit(result.success ? 0 : 1);
    } catch (err) {
      console.error('Error:', err instanceof Error ? err.message : err);
      process.exit(1);
    }
    return;
  }

  // Default: start daemon
  log('Starting Telebiz MCP Daemon...');
  
  // Save PID
  fs.writeFileSync(PID_FILE, process.pid.toString());
  
  // Start MCP process
  await startMcpProcess();
  
  // Start HTTP server
  startHttpServer();
  
  // Handle shutdown
  process.on('SIGTERM', () => {
    log('Received SIGTERM, shutting down...');
    mcpProcess?.kill();
    process.exit(0);
  });
  
  process.on('SIGINT', () => {
    log('Received SIGINT, shutting down...');
    mcpProcess?.kill();
    process.exit(0);
  });

  log('Daemon started. Waiting for browser to connect...');
}

main().catch(err => {
  log(`Fatal error: ${err}`);
  process.exit(1);
});
```

### src/health.ts

```typescript
/**
 * Health Check Module for telebiz-mcp
 *
 * Provides status checking and health monitoring for the relay and executor.
 */

import WebSocket from 'ws';

const RELAY_URL = process.env.TELEBIZ_RELAY_URL || 'ws://localhost:9716';
const HEALTH_TIMEOUT = 5000;

export interface HealthStatus {
  relay: 'up' | 'down' | 'unknown';
  executor: 'connected' | 'disconnected' | 'unknown';
  timestamp: number;
  error?: string;
}

export interface DetailedStatus extends HealthStatus {
  relayUrl: string;
  tools?: number;
  lastCheck?: number;
}

/**
 * Check if the relay server is running and if an executor is connected
 */
export async function checkHealth(): Promise<HealthStatus> {
  return new Promise((resolve) => {
    const status: HealthStatus = {
      relay: 'unknown',
      executor: 'unknown',
      timestamp: Date.now(),
    };

    const timeout = setTimeout(() => {
      status.relay = 'down';
      status.error = 'Connection timeout';
      resolve(status);
    }, HEALTH_TIMEOUT);

    try {
      const ws = new WebSocket(RELAY_URL);

      ws.on('open', () => {
        status.relay = 'up';
        // Register as client and request status
        ws.send(JSON.stringify({ type: 'register', role: 'client' }));
        ws.send(JSON.stringify({ id: 'health-check', type: 'ping' }));
      });

      ws.on('message', (data: Buffer) => {
        try {
          const message = JSON.parse(data.toString());

          if (message.type === 'pong') {
            // Ping worked - executor is connected and responsive
            status.executor = 'connected';
            clearTimeout(timeout);
            ws.close();
            resolve(status);
          } else if (message.type === 'error' && message.error?.includes('Executor not connected')) {
            status.executor = 'disconnected';
            clearTimeout(timeout);
            ws.close();
            resolve(status);
          }
        } catch (e) {
          // Ignore parse errors
        }
      });

      ws.on('error', (error) => {
        status.relay = 'down';
        status.error = error.message;
        clearTimeout(timeout);
        resolve(status);
      });

      ws.on('close', () => {
        if (status.relay === 'unknown') {
          status.relay = 'down';
        }
        clearTimeout(timeout);
        resolve(status);
      });
    } catch (error) {
      status.relay = 'down';
      status.error = error instanceof Error ? error.message : 'Unknown error';
      clearTimeout(timeout);
      resolve(status);
    }
  });
}

/**
 * Get detailed status including tool count
 */
export async function getDetailedStatus(): Promise<DetailedStatus> {
  const health = await checkHealth();

  const detailed: DetailedStatus = {
    ...health,
    relayUrl: RELAY_URL,
  };

  if (health.relay === 'up' && health.executor === 'connected') {
    // Try to get tool list
    try {
      const tools = await listToolsQuick();
      detailed.tools = tools;
    } catch (e) {
      // Ignore
    }
  }

  return detailed;
}

/**
 * Quick tool count check
 */
async function listToolsQuick(): Promise<number> {
  return new Promise((resolve, reject) => {
    const timeout = setTimeout(() => reject(new Error('Timeout')), 3000);

    const ws = new WebSocket(RELAY_URL);

    ws.on('open', () => {
      ws.send(JSON.stringify({ type: 'register', role: 'client' }));
      ws.send(JSON.stringify({ id: 'list-tools', type: 'list_tools' }));
    });

    ws.on('message', (data: Buffer) => {
      try {
        const message = JSON.parse(data.toString());
        if (message.type === 'tools' && Array.isArray(message.tools)) {
          clearTimeout(timeout);
          ws.close();
          resolve(message.tools.length);
        }
      } catch (e) {
        // Ignore
      }
    });

    ws.on('error', (error) => {
      clearTimeout(timeout);
      reject(error);
    });
  });
}

/**
 * Format status for display
 */
export function formatStatus(status: DetailedStatus): string {
  const lines: string[] = [
    '📱 Telebiz MCP Status',
    '─'.repeat(20),
    `Relay: ${status.relay === 'up' ? '✅ Running' : '❌ Down'}`,
    `Executor: ${status.executor === 'connected' ? '✅ Connected' : '⚠️ Not connected'}`,
  ];

  if (status.tools !== undefined) {
    lines.push(`Tools: ${status.tools} available`);
  }

  if (status.error) {
    lines.push(`Error: ${status.error}`);
  }

  lines.push(`URL: ${status.relayUrl}`);
  lines.push(`Checked: ${new Date(status.timestamp).toISOString()}`);

  return lines.join('\n');
}

// CLI entry point
if (process.argv[1]?.endsWith('health.ts') || process.argv[1]?.endsWith('health.js')) {
  getDetailedStatus().then((status) => {
    console.log(formatStatus(status));

    // Exit with appropriate code
    if (status.relay === 'down') {
      process.exit(2);
    } else if (status.executor !== 'connected') {
      process.exit(1);
    } else {
      process.exit(0);
    }
  });
}
```

### src/http-server.ts

```typescript
#!/usr/bin/env node
/**
 * Telebiz HTTP MCP Server
 * 
 * Wraps telebiz-mcp in an HTTP server so mcporter can connect without spawning
 * a new process. This keeps the browser connection persistent.
 * 
 * Usage:
 *   node http-server.js [port]
 * 
 * mcporter config:
 *   { "telebiz": { "url": "http://localhost:9718/mcp" } }
 */

import * as http from 'http';
import { spawn, ChildProcess } from 'child_process';
import * as readline from 'readline';

const HTTP_PORT = parseInt(process.env.TELEBIZ_HTTP_PORT || '9718');
const LOG_PREFIX = '[telebiz-http]';

let mcpProcess: ChildProcess | null = null;
let isConnected = false;
let toolsCount = 0;
let requestId = 0;
const pendingRequests = new Map<number, { 
  resolve: (value: unknown) => void; 
  reject: (error: Error) => void;
  timer: NodeJS.Timeout;
}>();

function log(msg: string) {
  console.error(`${LOG_PREFIX} ${msg}`);
}

function startMcpProcess(): Promise<void> {
  return new Promise((resolve, reject) => {
    log('Starting telebiz-mcp subprocess...');
    
    mcpProcess = spawn('telebiz-mcp', [], {
      stdio: ['pipe', 'pipe', 'pipe'],
    });

    // Handle stderr (logs from telebiz-mcp)
    mcpProcess.stderr?.on('data', (data: Buffer) => {
      const msg = data.toString().trim();
      for (const line of msg.split('\n')) {
        log(`[mcp] ${line}`);
        
        if (line.includes('Loaded') && line.includes('tools')) {
          const match = line.match(/Loaded (\d+) tools/);
          if (match) {
            toolsCount = parseInt(match[1]);
            isConnected = true;
            log(`Browser connected with ${toolsCount} tools`);
          }
        }
        if (line.includes('disconnected')) {
          isConnected = false;
          toolsCount = 0;
          log('Browser disconnected');
        }
      }
    });

    // Handle stdout (MCP JSON-RPC responses)
    const rl = readline.createInterface({ input: mcpProcess.stdout! });
    rl.on('line', (line) => {
      try {
        const response = JSON.parse(line);
        if (response.id !== undefined && pendingRequests.has(response.id)) {
          const pending = pendingRequests.get(response.id)!;
          clearTimeout(pending.timer);
          pendingRequests.delete(response.id);
          pending.resolve(response);
        }
      } catch (e) {
        // Ignore non-JSON lines
      }
    });

    mcpProcess.on('error', (err) => {
      log(`MCP process error: ${err.message}`);
      reject(err);
    });

    mcpProcess.on('exit', (code) => {
      log(`MCP process exited with code ${code}`);
      isConnected = false;
      mcpProcess = null;
      
      // Auto-restart after delay
      setTimeout(() => {
        if (!mcpProcess) {
          log('Auto-restarting MCP process...');
          startMcpProcess().catch(e => log(`Restart failed: ${e}`));
        }
      }, 3000);
    });

    // Give it time to start
    setTimeout(() => resolve(), 500);
  });
}

function sendMcpRequest(method: string, params?: unknown): Promise<unknown> {
  return new Promise((resolve, reject) => {
    if (!mcpProcess || !mcpProcess.stdin) {
      reject(new Error('MCP process not running'));
      return;
    }

    const id = ++requestId;
    const request = {
      jsonrpc: '2.0',
      id,
      method,
      params: params || {},
    };

    const timer = setTimeout(() => {
      pendingRequests.delete(id);
      reject(new Error('Request timeout (30s)'));
    }, 30000);

    pendingRequests.set(id, { resolve, reject, timer });
    
    mcpProcess.stdin.write(JSON.stringify(request) + '\n');
  });
}

function makeTextResult(id: unknown, obj: unknown) {
  return {
    jsonrpc: '2.0',
    id,
    result: {
      content: [
        {
          type: 'text',
          text: JSON.stringify(obj, null, 2),
        },
      ],
    },
  };
}

async function callTool(name: string, args: Record<string, unknown>) {
  return sendMcpRequest('tools/call', { name, arguments: args });
}

async function handleMcpRequest(body: string): Promise<unknown> {
  const request = JSON.parse(body);

  // Intercept tool calls to apply local workarounds for known upstream issues.
  if (request?.method === 'tools/call' && request?.params?.name) {
    const toolName = request.params.name as string;
    const toolArgs = (request.params.arguments || {}) as Record<string, unknown>;

    // Workaround: upstream `batchAddToFolder` fails when chatIds.length > 1.
    // Implement it here as sequential `addChatToFolder` calls.
    if (toolName === 'batchAddToFolder') {
      const folderId = toolArgs.folderId as number | undefined;
      const chatIds = toolArgs.chatIds as string[] | undefined;

      if (folderId && Array.isArray(chatIds) && chatIds.length > 1) {
        const results: Array<{ chatId: string; success: boolean; error?: string }> = [];
        for (const chatId of chatIds) {
          try {
            await callTool('addChatToFolder', { chatId, folderIds: [folderId] });
            results.push({ chatId, success: true });
          } catch (e) {
            const msg = e instanceof Error ? e.message : String(e);
            results.push({ chatId, success: false, error: msg });
          }
        }

        return makeTextResult(request.id, {
          added: results.filter(r => r.success).length,
          total: results.length,
          folderId,
          results,
          note: 'Workaround applied: implemented batchAddToFolder as sequential addChatToFolder calls.',
        });
      }
    }

    // Workaround: `linkEntityToChat` appears to expect entityType="organization" instead of "company".
    if (toolName === 'linkEntityToChat') {
      const entityType = toolArgs.entityType;
      if (entityType === 'company') {
        request.params.arguments = { ...toolArgs, entityType: 'organization' };
      }
    }
  }

  // Default: forward to telebiz-mcp
  const response = await sendMcpRequest(request.method, request.params);
  return response;
}

function createHttpServer(): http.Server {
  const server = http.createServer(async (req, res) => {
    // CORS headers
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
    
    if (req.method === 'OPTIONS') {
      res.writeHead(204);
      res.end();
      return;
    }

    // Status endpoint
    if (req.url === '/status' && req.method === 'GET') {
      res.setHeader('Content-Type', 'application/json');
      res.end(JSON.stringify({
        running: !!mcpProcess,
        connected: isConnected,
        tools: toolsCount,
      }));
      return;
    }

    // MCP endpoint
    if (req.url === '/mcp' && req.method === 'POST') {
      let body = '';
      req.on('data', chunk => body += chunk);
      req.on('end', async () => {
        res.setHeader('Content-Type', 'application/json');
        
        try {
          const result = await handleMcpRequest(body);
          res.end(JSON.stringify(result));
        } catch (err) {
          const error = err instanceof Error ? err.message : String(err);
          res.end(JSON.stringify({
            jsonrpc: '2.0',
            error: { code: -32000, message: error },
            id: null,
          }));
        }
      });
      return;
    }

    // Not found
    res.writeHead(404);
    res.end('Not Found');
  });

  return server;
}

async function main() {
  log('Starting Telebiz HTTP MCP Server...');
  
  // Start the MCP subprocess
  await startMcpProcess();
  
  // Start HTTP server
  const server = createHttpServer();
  server.listen(HTTP_PORT, () => {
    log(`HTTP server listening on port ${HTTP_PORT}`);
    log(`MCP endpoint: http://localhost:${HTTP_PORT}/mcp`);
    log(`Status endpoint: http://localhost:${HTTP_PORT}/status`);
    log('Waiting for browser to connect to telebiz-mcp...');
  });

  // Handle shutdown
  const shutdown = () => {
    log('Shutting down...');
    mcpProcess?.kill();
    server.close();
    process.exit(0);
  };
  
  process.on('SIGTERM', shutdown);
  process.on('SIGINT', shutdown);
}

main().catch(err => {
  log(`Fatal error: ${err}`);
  process.exit(1);
});
```

### src/mcp-server.ts

```typescript
#!/usr/bin/env node
/**
 * MCP Server for telebiz-tt
 *
 * Connects to the local WebSocket relay and exposes telebiz tools
 * via the MCP protocol (stdio transport).
 *
 * Usage: node mcp-server.js
 * Configure in mcporter: { "command": "node", "args": ["path/to/mcp-server.js"] }
 */

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
  Tool,
} from '@modelcontextprotocol/sdk/types.js';
import WebSocket from 'ws';

const RELAY_URL = process.env.TELEBIZ_RELAY_URL || 'ws://localhost:9716';
const RECONNECT_INTERVAL = 5000;

// Tool definitions (matching telebiz-tt registry)
const TOOLS: Tool[] = [
  // Chat Tools
  {
    name: 'listChats',
    description: 'Get a list of chats with optional filters. Returns chat IDs, titles, types, and last message info.',
    inputSchema: {
      type: 'object',
      properties: {
        chatType: {
          type: 'string',
          enum: ['private', 'group', 'supergroup', 'channel', 'all'],
          description: 'Filter by chat type. Default: all',
        },
        hasUnread: {
          type: 'boolean',
          description: 'true = only unread chats, false = only read chats',
        },
        isArchived: {
          type: 'boolean',
          description: 'true = archived only, false = non-archived only',
        },
        lastMessageOlderThanDays: {
          type: 'number',
          description: 'Chats where last message is OLDER than N days',
        },
        lastMessageNewerThanDays: {
          type: 'number',
          description: 'Chats where last message is NEWER than N days',
        },
        iAmLastSender: {
          type: 'boolean',
          description: 'true = I sent last message, false = they sent last message',
        },
        titleContains: {
          type: 'string',
          description: 'Filter by chat title containing this text (case-insensitive)',
        },
        folderId: {
          type: 'number',
          description: 'Filter to chats in a specific folder ID',
        },
        limit: {
          type: 'number',
          description: 'Max chats to return (default: 50, max: 200)',
        },
      },
    },
  },
  {
    name: 'getChatInfo',
    description: 'Get detailed information about a specific chat including members count, description, and settings.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to get info for',
        },
      },
      required: ['chatId'],
    },
  },
  {
    name: 'getCurrentChat',
    description: 'Get info about the currently open chat in the browser.',
    inputSchema: {
      type: 'object',
      properties: {},
    },
  },
  {
    name: 'openChat',
    description: 'Navigate to and open a specific chat in the browser UI.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to open',
        },
      },
      required: ['chatId'],
    },
  },
  {
    name: 'archiveChat',
    description: 'Archive a chat to move it to the archived folder.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to archive',
        },
      },
      required: ['chatId'],
    },
  },
  {
    name: 'unarchiveChat',
    description: 'Unarchive a chat to move it back to the main chat list.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to unarchive',
        },
      },
      required: ['chatId'],
    },
  },
  {
    name: 'pinChat',
    description: 'Pin a chat to keep it at the top of the chat list.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to pin',
        },
      },
      required: ['chatId'],
    },
  },
  {
    name: 'unpinChat',
    description: 'Unpin a chat from the top of the chat list.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to unpin',
        },
      },
      required: ['chatId'],
    },
  },
  {
    name: 'muteChat',
    description: 'Mute notifications for a chat.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to mute',
        },
        muteUntil: {
          type: 'number',
          description: 'Unix timestamp until when to mute. Use 0 for forever.',
        },
      },
      required: ['chatId'],
    },
  },
  {
    name: 'unmuteChat',
    description: 'Unmute notifications for a chat.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to unmute',
        },
      },
      required: ['chatId'],
    },
  },
  {
    name: 'deleteChat',
    description: 'Delete a chat or leave a group/channel. WARNING: Destructive action.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to delete/leave',
        },
      },
      required: ['chatId'],
    },
  },

  // Message Tools
  {
    name: 'sendMessage',
    description: 'Send a text message to a chat. Supports Telegram markdown: **bold**, __italic__, ~~strike~~, `code`, ||spoiler||, [text](url).',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to send the message to',
        },
        username: {
          type: 'string',
          description: 'Username (without @) for private chats. Required if chat not previously opened.',
        },
        text: {
          type: 'string',
          description: 'The message text. Use @username format for mentions.',
        },
        replyToMessageId: {
          type: 'number',
          description: 'Optional message ID to reply to',
        },
      },
      required: ['chatId', 'text'],
    },
  },
  {
    name: 'forwardMessages',
    description: 'Forward messages from one chat to another.',
    inputSchema: {
      type: 'object',
      properties: {
        fromChatId: {
          type: 'string',
          description: 'The ID of the chat to forward messages from',
        },
        toChatId: {
          type: 'string',
          description: 'The ID of the chat to forward messages to',
        },
        messageIds: {
          type: 'array',
          items: { type: 'number' },
          description: 'Array of message IDs to forward',
        },
        withoutAuthor: {
          type: 'boolean',
          description: 'Forward without showing the original author',
        },
      },
      required: ['fromChatId', 'toChatId', 'messageIds'],
    },
  },
  {
    name: 'deleteMessages',
    description: 'Delete messages from a chat. WARNING: Destructive action.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat containing the messages',
        },
        messageIds: {
          type: 'array',
          items: { type: 'number' },
          description: 'Array of message IDs to delete',
        },
        forEveryone: {
          type: 'boolean',
          description: 'Delete for all participants (if allowed)',
        },
      },
      required: ['chatId', 'messageIds'],
    },
  },
  {
    name: 'searchMessages',
    description: 'Search for messages by text. Can search globally or in a specific chat.',
    inputSchema: {
      type: 'object',
      properties: {
        query: {
          type: 'string',
          description: 'The search query text',
        },
        chatId: {
          type: 'string',
          description: 'Optional chat ID to search within. If omitted, searches globally.',
        },
        limit: {
          type: 'number',
          description: 'Maximum results (default: 50, max: 100)',
        },
      },
      required: ['query'],
    },
  },
  {
    name: 'getRecentMessages',
    description: 'Get recent messages from a chat. Use offset to paginate through older messages.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to get messages from',
        },
        limit: {
          type: 'number',
          description: 'Maximum messages to return (default: 20, max: 100)',
        },
        offset: {
          type: 'number',
          description: 'Number of messages to skip from most recent (for pagination)',
        },
      },
      required: ['chatId'],
    },
  },
  {
    name: 'markChatAsRead',
    description: 'Mark all messages in a chat as read.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to mark as read',
        },
      },
      required: ['chatId'],
    },
  },

  // Folder Tools
  {
    name: 'listFolders',
    description: 'Get all chat folders with their IDs, names, and included chat counts.',
    inputSchema: {
      type: 'object',
      properties: {},
    },
  },
  {
    name: 'createFolder',
    description: 'Create a new chat folder. Must provide either includedChatIds or chat type filters.',
    inputSchema: {
      type: 'object',
      properties: {
        title: {
          type: 'string',
          description: 'The name of the folder',
        },
        includedChatIds: {
          type: 'array',
          items: { type: 'string' },
          description: 'Array of chat IDs to include',
        },
        excludedChatIds: {
          type: 'array',
          items: { type: 'string' },
          description: 'Array of chat IDs to exclude',
        },
        includeContacts: { type: 'boolean', description: 'Include all contacts' },
        includeNonContacts: { type: 'boolean', description: 'Include non-contacts' },
        includeGroups: { type: 'boolean', description: 'Include groups' },
        includeChannels: { type: 'boolean', description: 'Include channels' },
        includeBots: { type: 'boolean', description: 'Include bots' },
      },
      required: ['title'],
    },
  },
  {
    name: 'addChatToFolder',
    description: 'Add a chat to one or more folders.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to add',
        },
        folderIds: {
          type: 'array',
          items: { type: 'number' },
          description: 'Array of folder IDs to add the chat to',
        },
      },
      required: ['chatId', 'folderIds'],
    },
  },
  {
    name: 'removeChatFromFolder',
    description: 'Remove a chat from one or more folders.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to remove',
        },
        folderIds: {
          type: 'array',
          items: { type: 'number' },
          description: 'Array of folder IDs to remove the chat from',
        },
      },
      required: ['chatId', 'folderIds'],
    },
  },
  {
    name: 'deleteFolder',
    description: 'Delete a chat folder. WARNING: Destructive action.',
    inputSchema: {
      type: 'object',
      properties: {
        folderId: {
          type: 'number',
          description: 'The ID of the folder to delete',
        },
      },
      required: ['folderId'],
    },
  },

  // Member Tools
  {
    name: 'getChatMembers',
    description: 'Get the list of members in a group or channel.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the chat to get members for',
        },
        filter: {
          type: 'string',
          enum: ['all', 'admins', 'kicked', 'restricted', 'bots', 'recent'],
          description: 'Filter members by type',
        },
        limit: {
          type: 'number',
          description: 'Maximum members to return',
        },
      },
      required: ['chatId'],
    },
  },
  {
    name: 'addChatMembers',
    description: 'Add users to a group.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the group',
        },
        userIds: {
          type: 'array',
          items: { type: 'string' },
          description: 'Array of user IDs to add',
        },
      },
      required: ['chatId', 'userIds'],
    },
  },
  {
    name: 'removeChatMember',
    description: 'Remove a user from a group.',
    inputSchema: {
      type: 'object',
      properties: {
        chatId: {
          type: 'string',
          description: 'The ID of the group',
        },
        userId: {
          type: 'string',
          description: 'The ID of the user to remove',
        },
      },
      required: ['chatId', 'userId'],
    },
  },
  {
    name: 'createGroup',
    description: 'Create a new group chat.',
    inputSchema: {
      type: 'object',
      properties: {
        title: {
          type: 'string',
          description: 'The name of the group',
        },
        memberIds: {
          type: 'array',
          items: { type: 'string' },
          description: 'Array of user IDs to add as members',
        },
      },
      required: ['title', 'memberIds'],
    },
  },

  // User Tools
  {
    name: 'searchUsers',
    description: 'Search for users by name or username.',
    inputSchema: {
      type: 'object',
      properties: {
        query: {
          type: 'string',
          description: 'Search query',
        },
        limit: {
          type: 'number',
          description: 'Maximum results',
        },
      },
      required: ['query'],
    },
  },
  {
    name: 'getUserInfo',
    description: 'Get detailed information about a user.',
    inputSchema: {
      type: 'object',
      properties: {
        userId: {
          type: 'string',
          description: 'The ID of the user',
        },
      },
      required: ['userId'],
    },
  },

  // Batch Tools
  {
    name: 'batchSendMessage',
    description: 'Send the same message to multiple chats.',
    inputSchema: {
      type: 'object',
      properties: {
        chatIds: {
          type: 'array',
          items: { type: 'string' },
          description: 'Array of chat IDs to send to',
        },
        text: {
          type: 'string',
          description: 'The message text',
        },
        usernames: {
          type: 'array',
          items: { type: 'string' },
          description: 'Optional array of usernames (for private chats)',
        },
        delayMs: {
          type: 'number',
          description: 'Delay between sends in milliseconds',
        },
      },
      required: ['chatIds', 'text'],
    },
  },
  {
    name: 'batchAddToFolder',
    description: 'Add multiple chats to a folder.',
    inputSchema: {
      type: 'object',
      properties: {
        chatIds: {
          type: 'array',
          items: { type: 'string' },
          description: 'Array of chat IDs to add',
        },
        folderId: {
          type: 'number',
          description: 'The folder ID to add chats to',
        },
      },
      required: ['chatIds', 'folderId'],
    },
  },
  {
    name: 'batchArchive',
    description: 'Archive multiple chats at once.',
    inputSchema: {
      type: 'object',
      properties: {
        chatIds: {
          type: 'array',
          items: { type: 'string' },
          description: 'Array of chat IDs to archive',
        },
      },
      required: ['chatIds'],
    },
  },
];

// WebSocket connection to relay
let ws: WebSocket | null = null;
let isConnecting = false;
let pendingRequests = new Map<string, {
  resolve: (result: unknown) => void;
  reject: (error: Error) => void;
  timeout: ReturnType<typeof setTimeout>;
}>();

function generateId(): string {
  return `${Date.now()}-${Math.random().toString(36).slice(2, 11)}`;
}

function log(msg: string, ...args: unknown[]) {
  console.error(`[telebiz-mcp] ${msg}`, ...args);
}

function connectToRelay(): Promise<void> {
  return new Promise((resolve, reject) => {
    if (ws?.readyState === WebSocket.OPEN) {
      resolve();
      return;
    }

    if (isConnecting) {
      const checkInterval = setInterval(() => {
        if (ws?.readyState === WebSocket.OPEN) {
          clearInterval(checkInterval);
          resolve();
        }
      }, 100);
      return;
    }

    isConnecting = true;
    log(`Connecting to relay at ${RELAY_URL}`);

    ws = new WebSocket(RELAY_URL);

    ws.on('open', () => {
      isConnecting = false;
      log('Connected to relay');
      // Register as client
      ws!.send(JSON.stringify({ type: 'register', role: 'client' }));
      resolve();
    });

    ws.on('message', (data: Buffer) => {
      try {
        const message = JSON.parse(data.toString());
        if (message.id && pendingRequests.has(message.id)) {
          const pending = pendingRequests.get(message.id)!;
          clearTimeout(pending.timeout);
          pendingRequests.delete(message.id);
          if (message.success === false) {
            pending.reject(new Error(message.error || 'Unknown error'));
          } else {
            pending.resolve(message);
          }
        }
      } catch (e) {
        log('Failed to parse message:', e);
      }
    });

    ws.on('close', () => {
      isConnecting = false;
      ws = null;
      log('Disconnected from relay');
      // Reject all pending requests
      for (const [id, pending] of pendingRequests) {
        clearTimeout(pending.timeout);
        pending.reject(new Error('Connection closed'));
      }
      pendingRequests.clear();
    });

    ws.on('error', (error) => {
      isConnecting = false;
      log('WebSocket error:', error.message);
      if (!ws || ws.readyState !== WebSocket.OPEN) {
        reject(error);
      }
    });
  });
}

async function executeToolOnRelay(tool: string, args: Record<string, unknown>): Promise<unknown> {
  await connectToRelay();

  if (!ws || ws.readyState !== WebSocket.OPEN) {
    throw new Error('Not connected to relay');
  }

  return new Promise((resolve, reject) => {
    const id = generateId();
    const timeout = setTimeout(() => {
      pendingRequests.delete(id);
      reject(new Error('Request timeout'));
    }, 60000);

    pendingRequests.set(id, { resolve, reject, timeout });

    ws!.send(JSON.stringify({
      id,
      type: 'execute',
      tool,
      args,
    }));
  });
}

// Create MCP server
const server = new Server(
  {
    name: 'telebiz',
    version: '1.0.0',
  },
  {
    capabilities: {
      tools: {},
    },
  }
);

// Handle list tools
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return { tools: TOOLS };
});

// Handle call tool
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  try {
    const result = await executeToolOnRelay(name, args || {});
    return {
      content: [
        {
          type: 'text',
          text: JSON.stringify(result, null, 2),
        },
      ],
    };
  } catch (error) {
    return {
      content: [
        {
          type: 'text',
          text: `Error: ${error instanceof Error ? error.message : 'Unknown error'}`,
        },
      ],
      isError: true,
    };
  }
});

// Run server
async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  log('MCP server running on stdio');
}

main().catch((error) => {
  log('Fatal error:', error);
  process.exit(1);
});
```

### src/monitor.ts

```typescript
#!/usr/bin/env node
/**
 * Monitor Script for telebiz-mcp
 *
 * Checks health and maintains state file for status tracking.
 * Outputs alerts when state changes (for integration with notifications).
 *
 * Usage:
 *   node monitor.js              # Check and output status
 *   node monitor.js --json       # Output JSON
 *   node monitor.js --quiet      # Only output on state change
 *
 * Exit codes:
 *   0 = healthy (relay up, executor connected)
 *   1 = degraded (relay up, executor disconnected)
 *   2 = down (relay not running)
 *   3 = state changed (for alerting)
 */

import * as fs from 'fs';
import * as path from 'path';
import { checkHealth, type HealthStatus } from './health.js';

const STATE_FILE = process.env.TELEBIZ_STATE_FILE ||
  path.join(process.env.HOME || '/tmp', '.telebiz-mcp-state.json');

interface MonitorState {
  lastStatus: HealthStatus | null;
  lastChange: number | null;
  consecutiveFailures: number;
  lastAlert: number | null;
}

function loadState(): MonitorState {
  try {
    if (fs.existsSync(STATE_FILE)) {
      return JSON.parse(fs.readFileSync(STATE_FILE, 'utf-8'));
    }
  } catch (e) {
    // Ignore
  }
  return {
    lastStatus: null,
    lastChange: null,
    consecutiveFailures: 0,
    lastAlert: null,
  };
}

function saveState(state: MonitorState): void {
  try {
    fs.writeFileSync(STATE_FILE, JSON.stringify(state, null, 2));
  } catch (e) {
    console.error('Failed to save state:', e);
  }
}

function statusChanged(a: HealthStatus | null, b: HealthStatus): boolean {
  if (!a) return true;
  return a.relay !== b.relay || a.executor !== b.executor;
}

function getStatusEmoji(status: HealthStatus): string {
  if (status.relay === 'down') return '🔴';
  if (status.executor !== 'connected') return '🟡';
  return '🟢';
}

function formatAlert(status: HealthStatus, state: MonitorState): string {
  const emoji = getStatusEmoji(status);
  const lines: string[] = [];

  if (status.relay === 'down') {
    lines.push(`${emoji} **Telebiz MCP Down**`);
    lines.push('Relay server is not running.');
    lines.push('');
    lines.push('To fix: `~/clawd/skills/telebiz-mcp/start-relay.sh`');
  } else if (status.executor !== 'connected') {
    lines.push(`${emoji} **Telebiz MCP Degraded**`);
    lines.push('Relay running but browser not connected.');
    lines.push('');
    lines.push('To fix: Open telebiz-tt in browser and enable MCP.');
  } else {
    lines.push(`${emoji} **Telebiz MCP Healthy**`);
    lines.push('All systems operational.');
  }

  if (state.consecutiveFailures > 1) {
    lines.push(`(${state.consecutiveFailures} consecutive failures)`);
  }

  if (status.error) {
    lines.push(`Error: ${status.error}`);
  }

  return lines.join('\n');
}

async function main(): Promise<void> {
  const args = process.argv.slice(2);
  const jsonOutput = args.includes('--json');
  const quietMode = args.includes('--quiet');

  const state = loadState();
  const status = await checkHealth();

  // Track state changes
  const changed = statusChanged(state.lastStatus, status);
  const wasHealthy = state.lastStatus?.relay === 'up' && state.lastStatus?.executor === 'connected';
  const isHealthy = status.relay === 'up' && status.executor === 'connected';

  // Update failure counter
  if (!isHealthy) {
    state.consecutiveFailures++;
  } else {
    state.consecutiveFailures = 0;
  }

  // Update state
  if (changed) {
    state.lastChange = Date.now();
  }
  state.lastStatus = status;
  saveState(state);

  // Determine if we should alert
  // Alert on: state change, or first run, or recovery
  const shouldAlert = changed || (wasHealthy === false && isHealthy);

  // Output
  if (jsonOutput) {
    console.log(JSON.stringify({
      ...status,
      changed,
      shouldAlert,
      consecutiveFailures: state.consecutiveFailures,
      lastChange: state.lastChange,
    }, null, 2));
  } else if (!quietMode || shouldAlert) {
    console.log(formatAlert(status, state));
  }

  // Exit codes
  if (shouldAlert && changed) {
    process.exit(3); // State changed
  } else if (status.relay === 'down') {
    process.exit(2); // Down
  } else if (status.executor !== 'connected') {
    process.exit(1); // Degraded
  } else {
    process.exit(0); // Healthy
  }
}

main().catch((error) => {
  console.error('Monitor error:', error);
  process.exit(2);
});
```

### src/relay.ts

```typescript
/**
 * WebSocket Relay Server for telebiz-tt MCP Bridge
 *
 * This relay server connects:
 * - Browser (executor): has the authenticated Telegram session
 * - MCP clients: send tool execution requests
 *
 * Protocol:
 * - Executor sends: { type: 'register', role: 'executor' }
 * - Client sends: { type: 'register', role: 'client' }
 * - Client sends: { id, type: 'execute', tool, args }
 * - Relay forwards to executor, returns response to client
 *
 * Features:
 * - Connection tracking with metrics
 * - Heartbeat/ping support
 * - Graceful shutdown
 * - Status reporting
 */

import { WebSocketServer, WebSocket } from 'ws';

const PORT = parseInt(process.env.TELEBIZ_PORT || '9716', 10);

interface McpRequest {
  id?: string;
  type: 'execute' | 'list_tools' | 'list_skills' | 'ping' | 'register' | 'status';
  tool?: string;
  args?: Record<string, unknown>;
  role?: 'executor' | 'client';
}

interface McpResponse {
  id?: string;
  type: 'result' | 'tools' | 'skills' | 'pong' | 'error' | 'register';
  role?: 'executor' | 'client';
  success?: boolean;
  data?: unknown;
  error?: string;
  tools?: Array<{
    name: string;
    description: string;
    inputSchema: {
      type: 'object';
      properties: Record<string, unknown>;
      required: string[];
    };
  }>;
}

// Connection state
let executor: WebSocket | null = null;
const clients = new Set<WebSocket>();
const pendingRequests = new Map<string, {
  client: WebSocket;
  resolve: (response: McpResponse) => void;
  reject: (error: Error) => void;
  timeout: ReturnType<typeof setTimeout>;
}>();

const REQUEST_TIMEOUT = 60000; // 60 seconds
const HEARTBEAT_INTERVAL = 30000; // 30 seconds

// Metrics
const metrics = {
  startTime: Date.now(),
  totalRequests: 0,
  successfulRequests: 0,
  failedRequests: 0,
  executorConnects: 0,
  executorDisconnects: 0,
  clientConnects: 0,
  clientDisconnects: 0,
};

function generateId(): string {
  return `${Date.now()}-${Math.random().toString(36).slice(2, 11)}`;
}

function getStatus(): Record<string, unknown> {
  return {
    uptime: Math.floor((Date.now() - metrics.startTime) / 1000),
    executorConnected: executor !== null && executor.readyState === WebSocket.OPEN,
    clientCount: clients.size,
    pendingRequests: pendingRequests.size,
    metrics: { ...metrics },
  };
}

function log(msg: string, ...args: unknown[]) {
  console.log(`[relay] ${msg}`, ...args);
}

function sendToExecutor(request: McpRequest): Promise<McpResponse> {
  return new Promise((resolve, reject) => {
    if (!executor || executor.readyState !== WebSocket.OPEN) {
      reject(new Error('Executor not connected'));
      return;
    }

    const id = request.id || generateId();
    const requestWithId = { ...request, id };

    const timeout = setTimeout(() => {
      pendingRequests.delete(id);
      reject(new Error('Request timeout'));
    }, REQUEST_TIMEOUT);

    pendingRequests.set(id, {
      client: null as any, // We'll handle response directly
      resolve,
      reject,
      timeout,
    });

    executor.send(JSON.stringify(requestWithId));
  });
}

const wss = new WebSocketServer({ port: PORT });

log(`Starting relay server on port ${PORT}`);

wss.on('connection', (ws: WebSocket) => {
  log('New connection');

  ws.on('message', async (data: Buffer) => {
    let message: McpRequest;
    try {
      message = JSON.parse(data.toString());
    } catch (e) {
      ws.send(JSON.stringify({ type: 'error', error: 'Invalid JSON' }));
      return;
    }

    // Handle registration
    if (message.type === 'register') {
      if (message.role === 'executor') {
        if (executor) {
          log('Replacing existing executor');
          executor.close();
        }
        executor = ws;
        metrics.executorConnects++;
        log('Executor connected');
        ws.send(JSON.stringify({ type: 'register', success: true }));
      } else if (message.role === 'client') {
        clients.add(ws);
        metrics.clientConnects++;
        log(`Client connected (${clients.size} total)`);
        ws.send(JSON.stringify({ type: 'register', success: true }));
      }
      return;
    }

    // Handle status request
    if (message.type === 'status') {
      ws.send(JSON.stringify({ type: 'status', ...getStatus() }));
      return;
    }

    // Handle responses from executor
    if (ws === executor && message.id) {
      const pending = pendingRequests.get(message.id);
      if (pending) {
        clearTimeout(pending.timeout);
        pendingRequests.delete(message.id);
        pending.resolve(message as McpResponse);
      }
      return;
    }

    // Handle requests from clients
    if (clients.has(ws)) {
      try {
        const response = await sendToExecutor(message);
        ws.send(JSON.stringify(response));
      } catch (error) {
        ws.send(JSON.stringify({
          id: message.id,
          type: 'error',
          success: false,
          error: error instanceof Error ? error.message : 'Unknown error',
        }));
      }
      return;
    }

    // Unknown connection - reject
    ws.send(JSON.stringify({
      type: 'error',
      error: 'Please register first with { type: "register", role: "executor"|"client" }',
    }));
  });

  ws.on('close', () => {
    if (ws === executor) {
      log('Executor disconnected');
      executor = null;
      metrics.executorDisconnects++;
    } else if (clients.has(ws)) {
      clients.delete(ws);
      metrics.clientDisconnects++;
      log(`Client disconnected (${clients.size} remaining)`);
    }
  });

  ws.on('error', (error) => {
    log('WebSocket error:', error.message);
  });
});

// Handle graceful shutdown
process.on('SIGINT', () => {
  log('Shutting down...');
  wss.close(() => {
    process.exit(0);
  });
});

// Status endpoint via stdin (for debugging)
process.stdin.on('data', (data) => {
  const cmd = data.toString().trim();
  if (cmd === 'status') {
    console.log({
      executorConnected: executor !== null,
      clientCount: clients.size,
      pendingRequests: pendingRequests.size,
    });
  }
});

log(`Relay server running on ws://localhost:${PORT}`);
log('Waiting for executor (browser) and clients to connect...');
```

### start-http.sh

```shell
#!/bin/bash
# Start Telebiz HTTP MCP Server
# This keeps telebiz-mcp running persistently with HTTP API

cd "$(dirname "$0")"

# Check if already running
if curl -s http://localhost:9718/status > /dev/null 2>&1; then
    echo "Already running:"
    curl -s http://localhost:9718/status | jq .
    exit 0
fi

# Build if needed
if [ ! -f dist/http-server.js ]; then
    echo "Building..."
    npm run build
fi

echo "Starting Telebiz HTTP MCP Server..."
exec node dist/http-server.js
```

### start-relay.sh

```shell
#!/bin/bash
# Start the telebiz MCP relay server
# Keeps running in foreground - use with tmux, screen, or systemd

cd "$(dirname "$0")"

if ! [ -f dist/relay.js ]; then
    echo "Building..."
    npm run build
fi

echo "Starting relay on port ${TELEBIZ_PORT:-9716}..."
exec node dist/relay.js
```

### telebiz-service.sh

```shell
#!/bin/bash
# Telebiz MCP Service Manager
# Keeps telebiz-mcp running persistently for browser connection

LOG_FILE="$HOME/.telebiz-mcp.log"
PID_FILE="$HOME/.telebiz-mcp.pid"

start() {
    if [ -f "$PID_FILE" ] && kill -0 "$(cat $PID_FILE)" 2>/dev/null; then
        echo "Already running (PID $(cat $PID_FILE))"
        return 0
    fi
    
    echo "Starting telebiz-mcp..."
    nohup telebiz-mcp >> "$LOG_FILE" 2>&1 &
    echo $! > "$PID_FILE"
    echo "Started (PID $!)"
    echo "Waiting for browser to connect..."
    
    # Wait up to 30 seconds for browser
    for i in {1..30}; do
        sleep 1
        if grep -q "Loaded.*tools" "$LOG_FILE" 2>/dev/null; then
            TOOLS=$(grep "Loaded.*tools" "$LOG_FILE" | tail -1 | grep -oP '\d+(?= tools)')
            echo "✅ Browser connected with $TOOLS tools"
            return 0
        fi
    done
    
    echo "⚠️ Browser not connected yet. Make sure telebiz.io is open."
    return 1
}

stop() {
    if [ -f "$PID_FILE" ]; then
        PID=$(cat "$PID_FILE")
        if kill -0 "$PID" 2>/dev/null; then
            kill "$PID"
            echo "Stopped (PID $PID)"
        fi
        rm -f "$PID_FILE"
    else
        echo "Not running"
    fi
    # Also kill any strays
    pkill -f "telebiz-mcp" 2>/dev/null
}

status() {
    if [ -f "$PID_FILE" ] && kill -0 "$(cat $PID_FILE)" 2>/dev/null; then
        PID=$(cat "$PID_FILE")
        if ss -tlnp 2>/dev/null | grep -q ":9716"; then
            if grep -q "Loaded.*tools" "$LOG_FILE" 2>/dev/null; then
                TOOLS=$(grep "Loaded.*tools" "$LOG_FILE" | tail -1 | grep -oP '\d+(?= tools)')
                echo "✅ Running (PID $PID) - Browser connected with $TOOLS tools"
                return 0
            else
                echo "🟡 Running (PID $PID) - Waiting for browser"
                return 1
            fi
        else
            echo "❌ Process exists but port not listening"
            return 2
        fi
    else
        echo "❌ Not running"
        return 2
    fi
}

restart() {
    stop
    sleep 2
    start
}

logs() {
    tail -f "$LOG_FILE"
}

case "$1" in
    start)   start ;;
    stop)    stop ;;
    status)  status ;;
    restart) restart ;;
    logs)    logs ;;
    *)
        echo "Usage: $0 {start|stop|status|restart|logs}"
        exit 1
        ;;
esac
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "declaration": true,
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

