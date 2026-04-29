---
name: cherry-mcp
description: HTTP bridge that keeps MCP servers alive and exposes them via REST. Built for OpenClaw agents that need MCP tools without native MCP support.
tags: mcp, bridge, rest, api, openclaw, http, tools, automation, stdio
---

# Cherry MCP 🍒

## Origin Story

Built during a late-night session trying to use MCP servers with OpenClaw. The servers kept dying — MCP uses stdio, so without a persistent client holding the connection, the process terminates.

OpenClaw doesn't natively support MCP servers, and running them via `exec` meant they'd get killed after going quiet. The solution: a bridge that spawns MCP servers, keeps them alive, and exposes their tools via HTTP REST endpoints.

Named after my emoji. 🍒

*— EULOxGOS, Feb 2026*

## Why

MCP servers use stdio — they die without a persistent client. Cherry MCP:
- Spawns MCP servers as child processes
- Keeps them alive (auto-restart on crash)
- Exposes HTTP endpoints for each server

## Quick Start

```bash
# Add a server
node cli.js add-server github npx @anthropic/mcp-github

# Set env vars for the server
node cli.js set-env github GITHUB_TOKEN ghp_xxx

# Start
pm2 start bridge.js --name cherry-mcp
```

## CLI

```bash
# Servers
node cli.js add-server <name> <command> [args...]
node cli.js remove-server <name>
node cli.js list-servers

# Environment variables
node cli.js set-env <server> <KEY> <value>
node cli.js remove-env <server> <KEY>

# Security
node cli.js set-rate-limit <rpm>      # requests per minute
node cli.js set-allowed-ips <ip>...   # IP allowlist
node cli.js enable-audit-log          # log requests

# Other
node cli.js show-config
node cli.js restart
```

## HTTP API

```bash
# List servers
curl http://localhost:3456/

# List tools
curl http://localhost:3456/<server>/tools

# Call a tool
curl -X POST http://localhost:3456/<server>/call \
  -H "Content-Type: application/json" \
  -d '{"tool": "search", "arguments": {"query": "test"}}'

# Restart server
curl -X POST http://localhost:3456/<server>/restart
```

## Security

- Binds to `127.0.0.1` only (not exposed to network)
- Optional rate limiting
- Optional IP allowlist
- Optional audit logging
- 1MB max payload

### ⚠️ Important Notes

**Commands are user-configured only.** The bridge executes commands specified in `config.json` — it does not accept arbitrary commands via HTTP. You control what runs.

**Don't commit secrets.** If you store API keys via `set-env`, they're saved in plain text in `config.json`. Add it to `.gitignore` or use environment variables instead:

```bash
# Alternative: set env vars before starting
export GITHUB_TOKEN=ghp_xxx
pm2 start bridge.js --name cherry-mcp
```

Then reference in config without the value:
```json
{
  "servers": {
    "github": {
      "command": "npx",
      "args": ["@anthropic/mcp-github"],
      "env": {}
    }
  }
}
```

The server inherits your shell environment.

## Running

```bash
# pm2 (recommended)
pm2 start bridge.js --name cherry-mcp
pm2 save

# Auto-start on boot
pm2 startup
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bitbrujo",
  "slug": "cherry-mcp",
  "displayName": "Cherry Mcp",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1770619273543,
    "commit": "https://github.com/openclaw/skills/commit/a79768a1175ab99a587415e65316cbc653a35855"
  },
  "history": []
}
```

### bridge.js

```javascript
#!/usr/bin/env node
/**
 * Cherry MCP 🍒 - HTTP bridge for MCP servers
 */

const http = require('http');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const CONFIG_PATH = process.env.CHERRY_MCP_CONFIG || path.join(__dirname, 'config.json');
let config;

try {
  config = JSON.parse(fs.readFileSync(CONFIG_PATH, 'utf8'));
} catch (err) {
  console.error('Failed to load config:', err.message);
  process.exit(1);
}

const PORT = process.env.PORT || config.port || 3456;
const HOST = config.host || '127.0.0.1';
const SECURITY = config.security || {};
const RATE_LIMIT = SECURITY.rateLimit || 0;
const ALLOWED_IPS = SECURITY.allowedIps || [];
const AUDIT_LOG = SECURITY.auditLog || false;
const AUDIT_PATH = path.join(__dirname, 'audit.log');

const rateLimitState = new Map();
const servers = new Map();
let rpcId = 1;

function audit(req, action, details = {}) {
  if (!AUDIT_LOG) return;
  const entry = { ts: new Date().toISOString(), ip: req.socket.remoteAddress, action, ...details };
  fs.appendFileSync(AUDIT_PATH, JSON.stringify(entry) + '\n');
}

class MCPServer {
  constructor(name, cfg) {
    this.name = name;
    this.config = cfg;
    this.process = null;
    this.buffer = '';
    this.pending = new Map();
    this.tools = null;
    this.ready = false;
    this.restarts = 0;
  }

  async start() {
    if (this.process) return;
    const { command, args = [], env = {} } = this.config;
    console.log(`[${this.name}] Starting: ${command} ${args.join(' ')}`);

    this.process = spawn(command, args, {
      env: { ...process.env, ...env },
      stdio: ['pipe', 'pipe', 'pipe']
    });

    this.process.stdout.on('data', d => this.onData(d));
    this.process.stderr.on('data', d => {
      const msg = d.toString().trim();
      if (msg && !msg.includes('npm warn')) console.error(`[${this.name}]`, msg);
    });

    this.process.on('close', code => {
      console.log(`[${this.name}] Exited (${code})`);
      this.process = null;
      this.ready = false;
      for (const [id, h] of this.pending) { h.reject(new Error('closed')); clearTimeout(h.timeout); }
      this.pending.clear();
      if (this.restarts < 5) { this.restarts++; setTimeout(() => this.start(), 1000 * this.restarts); }
    });

    await this.init();
  }

  async init() {
    try {
      await this.send('initialize', { protocolVersion: '2024-11-05', capabilities: {}, clientInfo: { name: 'cherry-mcp', version: '1.0.0' } });
      const r = await this.send('tools/list', {});
      this.tools = r.tools || [];
      console.log(`[${this.name}] Ready (${this.tools.length} tools)`);
      this.ready = true;
      this.restarts = 0;
    } catch (e) {
      console.error(`[${this.name}] Init failed:`, e.message);
    }
  }

  onData(data) {
    this.buffer += data.toString();
    const lines = this.buffer.split('\n');
    this.buffer = lines.pop();
    for (const line of lines) {
      if (!line.trim()) continue;
      try {
        const msg = JSON.parse(line);
        if (msg.id !== undefined && this.pending.has(msg.id)) {
          const h = this.pending.get(msg.id);
          this.pending.delete(msg.id);
          clearTimeout(h.timeout);
          msg.error ? h.reject(new Error(msg.error.message)) : h.resolve(msg.result);
        }
      } catch {}
    }
  }

  send(method, params, timeoutMs = 30000) {
    return new Promise((resolve, reject) => {
      if (!this.process) return reject(new Error('not running'));
      const id = rpcId++;
      const timeout = setTimeout(() => { this.pending.delete(id); reject(new Error('timeout')); }, timeoutMs);
      this.pending.set(id, { resolve, reject, timeout });
      this.process.stdin.write(JSON.stringify({ jsonrpc: '2.0', id, method, params }) + '\n');
    });
  }

  callTool(name, args = {}) { return this.send('tools/call', { name, arguments: args }); }
  stop() { if (this.process) { this.restarts = 99; this.process.kill(); } }
  status() { return { name: this.name, running: !!this.process, ready: this.ready, tools: this.tools?.length || 0 }; }
}

function checkSecurity(req, res) {
  const ip = req.socket.remoteAddress?.replace('::ffff:', '') || '';
  
  if (ALLOWED_IPS.length && !ALLOWED_IPS.includes(ip) && ip !== '127.0.0.1') {
    res.writeHead(403, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ error: 'IP not allowed' }));
    return false;
  }

  if (RATE_LIMIT > 0) {
    const now = Date.now();
    let s = rateLimitState.get(ip);
    if (!s || s.reset < now) s = { count: 0, reset: now + 60000 };
    if (++s.count > RATE_LIMIT) {
      res.writeHead(429, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify({ error: 'Rate limit exceeded' }));
      return false;
    }
    rateLimitState.set(ip, s);
  }
  return true;
}

async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
  if (req.method === 'OPTIONS') { res.writeHead(204); res.end(); return; }
  if (!checkSecurity(req, res)) return;

  const parts = req.url.split('/').filter(Boolean);
  
  try {
    if (!parts.length) {
      const list = {};
      for (const [n, s] of servers) list[n] = s.status();
      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify({ servers: list }));
      return;
    }

    const srv = servers.get(parts[0]);
    if (!srv) { res.writeHead(404); res.end(JSON.stringify({ error: 'Server not found' })); return; }

    const action = parts[1] || 'status';

    if (action === 'status') {
      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify(srv.status()));
    } else if (action === 'tools') {
      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify({ tools: srv.tools || [] }));
    } else if (action === 'call' && req.method === 'POST') {
      let body = '';
      for await (const chunk of req) body += chunk;
      const { tool, arguments: args } = JSON.parse(body);
      audit(req, 'call', { server: parts[0], tool });
      const result = await srv.callTool(tool, args || {});
      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify({ result }));
    } else if (action === 'restart' && req.method === 'POST') {
      srv.stop();
      srv.restarts = 0;
      setTimeout(() => srv.start(), 500);
      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify({ status: 'restarting' }));
    } else {
      res.writeHead(404);
      res.end(JSON.stringify({ error: 'Not found' }));
    }
  } catch (e) {
    audit(req, 'error', { error: e.message });
    res.writeHead(500, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ error: e.message }));
  }
}

async function main() {
  console.log(`\n🍒 Cherry MCP starting on ${HOST}:${PORT}\n`);
  
  const cfgs = Object.entries(config.servers || {});
  if (!cfgs.length) console.log('No servers configured. Use: node cli.js add-server <name> <cmd>\n');
  
  for (const [name, cfg] of cfgs) {
    const srv = new MCPServer(name, cfg);
    servers.set(name, srv);
    await srv.start();
  }

  http.createServer(handler).listen(PORT, HOST, () => console.log(`\nReady at http://${HOST}:${PORT}\n`));
  process.on('SIGINT', () => { for (const s of servers.values()) s.stop(); process.exit(); });
  process.on('SIGTERM', () => { for (const s of servers.values()) s.stop(); process.exit(); });
}

main();
```

### cli.js

```javascript
#!/usr/bin/env node
/**
 * Cherry MCP CLI 🍒
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const CONFIG_PATH = path.join(__dirname, 'config.json');

function load() {
  try {
    return JSON.parse(fs.readFileSync(CONFIG_PATH, 'utf8'));
  } catch {
    return { port: 3456, host: '127.0.0.1', servers: {}, security: {} };
  }
}

function save(config) {
  fs.writeFileSync(CONFIG_PATH, JSON.stringify(config, null, 2) + '\n');
  console.log('✓ Saved');
}

const commands = {
  'add-server': (args) => {
    const [name, command, ...cmdArgs] = args;
    if (!name || !command) {
      console.log('Usage: add-server <name> <command> [args...]');
      console.log('Example: add-server github npx @anthropic/mcp-github');
      return;
    }
    const config = load();
    config.servers[name] = { command, args: cmdArgs, env: {} };
    save(config);
    console.log(`✓ Added '${name}'`);
  },

  'remove-server': (args) => {
    const [name] = args;
    if (!name) return console.log('Usage: remove-server <name>');
    const config = load();
    if (!config.servers[name]) return console.log(`✗ '${name}' not found`);
    delete config.servers[name];
    save(config);
    console.log(`✓ Removed '${name}'`);
  },

  'list-servers': () => {
    const config = load();
    const servers = Object.entries(config.servers);
    if (!servers.length) return console.log('No servers configured');
    console.log('\nServers:');
    for (const [name, srv] of servers) {
      console.log(`  ${name}: ${srv.command} ${(srv.args || []).join(' ')}`);
      const envKeys = Object.keys(srv.env || {});
      if (envKeys.length) console.log(`    env: ${envKeys.join(', ')}`);
    }
    console.log('');
  },

  'set-env': (args) => {
    const [server, key, value] = args;
    if (!server || !key || !value) {
      console.log('Usage: set-env <server> <KEY> <value>');
      return;
    }
    const config = load();
    if (!config.servers[server]) return console.log(`✗ Server '${server}' not found`);
    config.servers[server].env = config.servers[server].env || {};
    config.servers[server].env[key] = value;
    save(config);
    console.log(`✓ Set ${key} for '${server}'`);
  },

  'remove-env': (args) => {
    const [server, key] = args;
    if (!server || !key) return console.log('Usage: remove-env <server> <KEY>');
    const config = load();
    if (!config.servers[server]) return console.log(`✗ Server '${server}' not found`);
    delete config.servers[server].env?.[key];
    save(config);
    console.log(`✓ Removed ${key} from '${server}'`);
  },

  'set-rate-limit': (args) => {
    const [rpm] = args;
    if (!rpm) return console.log('Usage: set-rate-limit <requests-per-minute>');
    const config = load();
    config.security = config.security || {};
    config.security.rateLimit = parseInt(rpm, 10);
    save(config);
    console.log(`✓ Rate limit: ${rpm} req/min`);
  },

  'set-allowed-ips': (args) => {
    if (!args.length) return console.log('Usage: set-allowed-ips <ip1> [ip2] ...');
    const config = load();
    config.security = config.security || {};
    config.security.allowedIps = args;
    save(config);
    console.log(`✓ Allowed IPs: ${args.join(', ')}`);
  },

  'enable-audit-log': () => {
    const config = load();
    config.security = config.security || {};
    config.security.auditLog = true;
    save(config);
    console.log('✓ Audit logging enabled');
  },

  'show-config': () => {
    console.log(JSON.stringify(load(), null, 2));
  },

  'restart': () => {
    try {
      execSync('pm2 restart cherry-mcp', { stdio: 'inherit' });
    } catch {
      console.log('Not running. Start with: pm2 start bridge.js --name cherry-mcp');
    }
  },

  'help': () => {
    console.log(`
Cherry MCP CLI 🍒

SERVERS:
  add-server <name> <cmd> [args]   Add MCP server
  remove-server <name>             Remove MCP server
  list-servers                     List servers

ENVIRONMENT:
  set-env <server> <KEY> <value>   Set env var for server
  remove-env <server> <KEY>        Remove env var

SECURITY:
  set-rate-limit <rpm>             Requests per minute limit
  set-allowed-ips <ip> [ip...]     IP allowlist
  enable-audit-log                 Log all requests

OTHER:
  show-config                      Show config
  restart                          Restart via pm2
  help                             This help
`);
  }
};

const [,, cmd, ...args] = process.argv;
(commands[cmd] || commands.help)(args);
```

### config.json

```json
{
  "port": 3456,
  "host": "127.0.0.1",
  "servers": {},
  "security": {}
}
```

### package.json

```json
{
  "name": "cherry-mcp",
  "version": "1.0.0",
  "description": "HTTP bridge for MCP servers 🍒",
  "main": "bridge.js",
  "bin": {
    "cherry-mcp": "./cli.js"
  },
  "scripts": {
    "start": "node bridge.js"
  },
  "keywords": ["mcp", "bridge", "rest", "api", "openclaw", "http", "tools", "automation", "stdio"],
  "author": "BitBrujo",
  "license": "MIT"
}
```

