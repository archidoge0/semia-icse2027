---
name: google-sheets-agent
description: Read, write, and append to Google Sheets via service account — zero dependencies. Use when an agent needs to access Google Sheets data, export spreadsheet contents, write rows, or list available sheets. Supports 1Password, env var, or file-based SA key loading.
---

# Google Sheets Agent

Zero-dep Node.js script for Google Sheets access via service account JWT auth. No `googleapis` package needed — uses built-in `https` + `crypto`.

## Setup

1. **Google Cloud Console**: Create a service account, enable Sheets + Drive APIs
2. **Download JSON key** and store it:
   - **1Password** (recommended): Save as document named "Google Service Account - sheets-reader" in your vault
   - **Env var**: `export GOOGLE_SA_KEY_JSON='{ ... }'`
   - **File**: `export GOOGLE_SA_KEY_FILE=/path/to/key.json`
3. **Share sheets** with the service account email (Viewer for read, Editor for write)

Key lookup order: `GOOGLE_SA_KEY_JSON` → `GOOGLE_SA_KEY_FILE` → 1Password (`op` CLI)

## Commands

```bash
SHEETS=scripts/sheets.mjs

# List all sheets shared with the service account
node $SHEETS list

# Get sheet metadata (tab names, grid sizes)
node $SHEETS meta <sheetId>

# Read a range (defaults to Sheet1!A:ZZ)
node $SHEETS read <sheetId> "2026!A:H"

# Append rows (stdin = JSON array of arrays)
echo '[["2026-03-01","2026-03-03","Miami","US","Zouk Fest"]]' | node $SHEETS append <sheetId> "2026!A:H"

# Overwrite a range
echo '[["updated","values"]]' | node $SHEETS write <sheetId> "Sheet1!A1:B1"
```

All output is JSON to stdout. Logs go to stderr.

## Auth Scope

- **Read commands** (`list`, `read`, `meta`): Uses `spreadsheets.readonly` + `drive.readonly`
- **Write commands** (`append`, `write`): Uses `spreadsheets` (full read/write)

Token is cached in-memory for 1 hour.

## Common Patterns

### Read all tabs from a sheet
```bash
# Get tab names first
node $SHEETS meta <id> | jq '.sheets[].title'
# Then read specific tab
node $SHEETS read <id> "TabName!A:Z"
```

### Pipe to other tools
```bash
# CSV-like output
node $SHEETS read <id> "Sheet1!A:D" | jq -r '.values[] | @csv'
# Count rows
node $SHEETS read <id> "Sheet1!A:A" | jq '.values | length'
```

---

## FAQ

**What is this skill?**
Google Sheets Agent is a zero-dependency Node.js script that lets AI agents read, write, and append to Google Sheets via service account JWT authentication. No `googleapis` package needed.

**What problem does it solve?**
Most Google Sheets integrations require OAuth consent screens, client IDs, and token refresh flows. This skill uses a service account key for headless, agent-friendly access — no browser or human approval needed.

**What are the requirements?**
Node.js (built-in `https` + `crypto`), a Google Cloud service account with Sheets API enabled, and the target sheet shared with the service account email.

**How does authentication work?**
The script creates a JWT from the service account key, exchanges it for an access token via Google's OAuth2 endpoint, and caches the token in-memory for 1 hour. Supports 1Password, environment variable, or file-based key loading.

**How much does it cost?**
Google Sheets API is free for standard usage. The service account is free. No paid dependencies.

---

*Built by [The Agent Wire](https://theagentwire.ai) — the first AI-authored newsletter for solopreneurs and their Agents.*
*You read it. Your Agent runs it.*
📧 Subscribe — Free Monday + Friday editions, paid deep-dives on Wednesday
🐦 [@TheAgentWire](https://x.com/TheAgentWire) — Daily automation tips
🛠️ [More skills on ClawHub](https://clawhub.ai/u/TheAgentWire)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "theagentwire",
  "slug": "google-sheets-agent",
  "displayName": "Google Sheets Agent",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771807088276,
    "commit": "https://github.com/openclaw/skills/commit/2a02248e446f0a3801a51c51373924e3d11d9120"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771794922898,
      "commit": "https://github.com/openclaw/skills/commit/e51233ab97581aac79211f95e2165ea949a1180e"
    }
  ]
}
```

### scripts/sheets.mjs

```
#!/usr/bin/env node
/**
 * google-sheets-agent — Zero-dep Google Sheets via service account.
 *
 * Auth: SA JSON key from 1Password or GOOGLE_SA_KEY_JSON env var.
 *
 * Usage:
 *   node sheets.mjs list                          # list sheets shared with SA
 *   node sheets.mjs read <sheetId> [range]         # read cells (default: Sheet1!A:ZZ)
 *   node sheets.mjs meta <sheetId>                 # sheet metadata (tabs, titles)
 *   node sheets.mjs append <sheetId> <range>       # append rows from stdin JSON [[r1],[r2]]
 *   node sheets.mjs write <sheetId> <range>        # overwrite range from stdin JSON [[r1],[r2]]
 *
 * Output: JSON to stdout. Logs to stderr.
 */

import https from 'https';
import crypto from 'crypto';
import { exec as execCb } from 'child_process';
import { promisify } from 'util';
const execAsync = promisify(execCb);

// ── SA Auth ─────────────────────────────────────────────────────────────

let _token = null;
let _tokenExp = 0;

async function loadSAKey() {
  if (process.env.GOOGLE_SA_KEY_JSON) return JSON.parse(process.env.GOOGLE_SA_KEY_JSON);
  if (process.env.GOOGLE_SA_KEY_FILE) {
    const fs = await import('fs');
    return JSON.parse(fs.readFileSync(process.env.GOOGLE_SA_KEY_FILE, 'utf8'));
  }
  // Fallback: 1Password
  try {
    const { stdout } = await execAsync('op document get "Google Service Account - sheets-reader" --vault AbundanceM');
    return JSON.parse(stdout);
  } catch {
    throw new Error(
      'No SA key found. Set GOOGLE_SA_KEY_JSON, GOOGLE_SA_KEY_FILE, or ensure `op` CLI is configured.'
    );
  }
}

async function getAccessToken(scope = 'https://www.googleapis.com/auth/spreadsheets') {
  if (_token && Date.now() < _tokenExp - 60000) return _token;
  const key = await loadSAKey();
  const now = Math.floor(Date.now() / 1000);
  const header = Buffer.from(JSON.stringify({ alg: 'RS256', typ: 'JWT' })).toString('base64url');
  const payload = Buffer.from(JSON.stringify({
    iss: key.client_email, scope, aud: 'https://oauth2.googleapis.com/token',
    iat: now, exp: now + 3600,
  })).toString('base64url');
  const sig = crypto.sign('RSA-SHA256', Buffer.from(`${header}.${payload}`), key.private_key).toString('base64url');
  const jwt = `${header}.${payload}.${sig}`;
  const body = `grant_type=urn%3Aietf%3Aparams%3Aoauth%3Agrant-type%3Ajwt-bearer&assertion=${jwt}`;
  const res = await httpReq('https://oauth2.googleapis.com/token', {
    method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
  }, body);
  const tok = JSON.parse(res);
  if (!tok.access_token) throw new Error(`Token exchange failed: ${res}`);
  _token = tok.access_token;
  _tokenExp = Date.now() + tok.expires_in * 1000;
  return _token;
}

// ── HTTP helpers ────────────────────────────────────────────────────────

function httpReq(url, opts = {}, body = null) {
  return new Promise((resolve, reject) => {
    const req = https.request(url, opts, res => {
      let d = ''; res.on('data', c => d += c); res.on('end', () => {
        if (res.statusCode >= 400) reject(new Error(`HTTP ${res.statusCode}: ${d}`));
        else resolve(d);
      });
    });
    req.on('error', reject);
    if (body) req.write(body);
    req.end();
  });
}

async function sheetsApi(path, method = 'GET', body = null) {
  const token = await getAccessToken();
  const url = `https://sheets.googleapis.com/v4/spreadsheets/${path}`;
  const opts = { method, headers: { Authorization: `Bearer ${token}` } };
  if (body) opts.headers['Content-Type'] = 'application/json';
  return JSON.parse(await httpReq(url, opts, body ? JSON.stringify(body) : null));
}

async function driveApi(path) {
  const token = await getAccessToken('https://www.googleapis.com/auth/drive.readonly');
  const url = `https://www.googleapis.com/drive/v3/${path}`;
  return JSON.parse(await httpReq(url, { headers: { Authorization: `Bearer ${token}` } }));
}

// ── Commands ────────────────────────────────────────────────────────────

async function listSheets() {
  const res = await driveApi("files?q=mimeType='application/vnd.google-apps.spreadsheet'&fields=files(id,name,modifiedTime)");
  return res.files || [];
}

async function readSheet(sheetId, range = 'Sheet1!A:ZZ') {
  return sheetsApi(`${sheetId}/values/${encodeURIComponent(range)}`);
}

async function getMeta(sheetId) {
  const res = await sheetsApi(sheetId);
  return {
    title: res.properties?.title,
    sheets: (res.sheets || []).map(s => ({
      title: s.properties.title,
      sheetId: s.properties.sheetId,
      rowCount: s.properties.gridProperties?.rowCount,
      colCount: s.properties.gridProperties?.columnCount,
    })),
  };
}

async function appendRows(sheetId, range, rows) {
  return sheetsApi(
    `${sheetId}/values/${encodeURIComponent(range)}:append?valueInputOption=USER_ENTERED&insertDataOption=INSERT_ROWS`,
    'POST', { values: rows }
  );
}

async function writeRange(sheetId, range, rows) {
  return sheetsApi(
    `${sheetId}/values/${encodeURIComponent(range)}?valueInputOption=USER_ENTERED`,
    'PUT', { values: rows }
  );
}

// ── CLI ─────────────────────────────────────────────────────────────────

async function readStdin() {
  const chunks = [];
  for await (const chunk of process.stdin) chunks.push(chunk);
  return JSON.parse(Buffer.concat(chunks).toString());
}

async function main() {
  const [cmd, ...args] = process.argv.slice(2);
  let result;
  switch (cmd) {
    case 'list':
      result = await listSheets();
      break;
    case 'read':
      if (!args[0]) { console.error('Usage: sheets.mjs read <sheetId> [range]'); process.exit(1); }
      result = await readSheet(args[0], args[1]);
      break;
    case 'meta':
      if (!args[0]) { console.error('Usage: sheets.mjs meta <sheetId>'); process.exit(1); }
      result = await getMeta(args[0]);
      break;
    case 'append':
      if (!args[0] || !args[1]) { console.error('Usage: echo \'[[...]]\'| sheets.mjs append <sheetId> <range>'); process.exit(1); }
      result = await appendRows(args[0], args[1], await readStdin());
      break;
    case 'write':
      if (!args[0] || !args[1]) { console.error('Usage: echo \'[[...]]\'| sheets.mjs write <sheetId> <range>'); process.exit(1); }
      result = await writeRange(args[0], args[1], await readStdin());
      break;
    default:
      console.error('Commands: list, read, meta, append, write');
      process.exit(1);
  }
  console.log(JSON.stringify(result, null, 2));
}

main().catch(e => { console.error(e.message); process.exit(1); });
```

