---
name: whoop
description: WHOOP Central - OAuth + scripts to fetch WHOOP data (sleep, recovery, strain, workouts). Use when user asks about their sleep, recovery score, HRV, strain, or workout data.
version: 1.0.2
metadata:
  clawdbot:
    emoji: "🏋️"
    requires:
      bins: ["node", "openssl"]
---

# WHOOP Central

Access sleep, recovery, strain, and workout data from WHOOP via the v2 API.

## Quick Commands

```bash
# 1) One-time setup (writes ~/.clawdbot/whoop/credentials.json)
node src/setup.js

# 2) Recommended: Get tokens via Postman (see Auth section), then verify
node src/verify.js
node src/verify.js --refresh

# Prompt-friendly snapshot (includes last workout)
node src/today.js

# Daily summary (all metrics)
node src/summary.js

# Individual metrics
node src/recovery.js
node src/sleep.js
node src/strain.js
node src/workouts.js

# Bulk import to ~/clawd/health/logs/whoop/*
node src/import-historical.js
```

## Data Available

| Metric | Data Points |
|--------|-------------|
| **Recovery** | Score (0-100%), HRV, resting HR, SpO2, skin temp |
| **Sleep** | Duration, stages (REM/deep/light), efficiency, performance |
| **Strain** | Daily strain (0-21), calories, avg/max HR |
| **Workouts** | Activity type, duration, strain, calories, HR |

## Recovery Score Guide

- 💚 **67-100%** Green - Ready to perform
- 💛 **34-66%** Yellow - Moderate readiness
- ❤️ **0-33%** Red - Focus on recovery

## Setup

### 0. Requirements

- Node.js 18+ (this repo uses ESM)
- `openssl` (only needed for the optional `auth.js` flow when using `https://localhost`; Postman auth does not need it)

### 1. Create WHOOP Developer App

1. Go to https://developer.whoop.com/
2. Sign in with your WHOOP account
3. Create a new App
4. Add these Redirect URIs (exact match; no extra trailing slashes):
   - Postman browser callback (recommended auth path):
     ```
     https://oauth.pstmn.io/v1/browser-callback
     ```
   - Optional local callback (only used by `auth.js`):
     ```
     https://localhost:3000/callback
     ```
   You can keep both registered at the same time.
5. Copy the Client ID and Client Secret

Team note: this skill does **not** ship any client credentials. Each user can create their own WHOOP app,
or (if you trust each other) a team can share one app's `client_id`/`client_secret` and let multiple WHOOP
accounts authorize it.

### 2. Save Credentials (recommended: interactive)

Run:
```bash
node src/setup.js
```
This writes `~/.clawdbot/whoop/credentials.json` (and optionally `token.json` if you paste tokens).

### 3. Authenticate (Recommended: Postman)

Postman is the most reliable bootstrap for many accounts because WHOOP may block browser-like traffic
to the OAuth endpoints (or behave differently depending on headers).

Postman checklist (don’t skip these):
- WHOOP dashboard Redirect URIs include:
  - `https://oauth.pstmn.io/v1/browser-callback`
- Postman OAuth settings:
  - Scopes include `offline` (or you won’t get a `refresh_token`)
  - Client Authentication is **Send client credentials in body** (`client_secret_post`)

1) In WHOOP dashboard, ensure you registered the Postman callback Redirect URI:
```text
https://oauth.pstmn.io/v1/browser-callback
```

2) In Postman:
- Create an Environment and set variables:
  - `ClientId` = your WHOOP client id
  - `ClientSecret` = your WHOOP client secret
- Open the WHOOP API collection (or any request), then open the Authorization tab:
  - Type: OAuth 2.0
  - Add auth data to: Request Headers
  - Grant Type: Authorization Code
  - Callback URL: check **Authorize using browser**
  - Auth URL:
    ```
    https://api.prod.whoop.com/oauth/oauth2/auth
    ```
  - Access Token URL:
    ```
    https://api.prod.whoop.com/oauth/oauth2/token
    ```
  - Client ID: `{{ClientId}}`
  - Client Secret: `{{ClientSecret}}`
  - Scope (space-delimited): include `offline` plus any read scopes you need, e.g.:
    ```
    offline read:profile read:sleep read:recovery read:workout read:cycles read:body_measurement
    ```
  - State: any 8+ chars (e.g. `loomingState`)
  - Client Authentication: **Send client credentials in body**

3) Click "Get New Access Token", sign in to WHOOP, and click "Grant".

4) In Postman’s "Manage Access Tokens" modal:
- Click "Use Token" (so requests work)
- IMPORTANT: copy and save both:
  - `access_token`
  - `refresh_token`
  Postman often does not retain the refresh token for you later.

5) Save tokens to `~/.clawdbot/whoop/token.json`:
- Use `token.example.json` as a template
- Set:
  - `obtained_at` to current time in milliseconds
  - `redirect_uri` to:
    ```
    https://oauth.pstmn.io/v1/browser-callback
    ```

6) Verify (and test refresh):
```bash
node src/verify.js
node src/verify.js --refresh
```

### 4. Optional: Authenticate via `auth.js` (may fail on some accounts)

If you prefer a fully local OAuth loop (and WHOOP allows it), you can use `auth.js`.

Pre-req: add this redirect URI in WHOOP dashboard:
```text
https://localhost:3000/callback
```

Run:
```bash
WHOOP_REDIRECT_URI='https://localhost:3000/callback' node src/auth.js
```

If you need to do it from a phone/remote device:
```bash
WHOOP_REDIRECT_URI='https://localhost:3000/callback' node src/auth.js --manual
```

Note: for localhost HTTPS, the script generates a self-signed cert and your browser will show a TLS warning.
You must proceed past the warning so the redirect can complete.

### 4. Verify It Works

```bash
node src/verify.js
node src/summary.js
```

## Troubleshooting

### Browser shows `NotAuthorizedException` before the login page
This is a WHOOP-side block on browser User-Agents hitting `api.prod.whoop.com` OAuth endpoints.

- Use the updated `node src/auth.js` which bootstraps the login URL and sends your browser directly to `id.whoop.com`.
- If you still see it, try `node src/auth.js --manual` and open the printed URL.

### "redirect_uri not whitelisted"
1. Go to https://developer.whoop.com/
2. Edit your app
3. Ensure this EXACT URI is in Redirect URIs:
   ```
   https://oauth.pstmn.io/v1/browser-callback
   ```
   If you're using `auth.js` locally, also add:
   ```
   https://localhost:3000/callback
   ```
4. Save and try again

### Token Expired
Tokens auto-refresh on demand (no cron needed). If issues persist:
```bash
rm ~/.clawdbot/whoop/token.json
node src/auth.js
```

### "Authorization was not valid"
This usually means your access token is stale/invalidated (common if you re-auth or refresh tokens elsewhere; WHOOP refresh tokens rotate).

- Re-run `node src/auth.js`, or
- Copy the latest `access_token` + `refresh_token` from Postman into `~/.clawdbot/whoop/token.json` and update `obtained_at`.

### Auth from Phone/Remote Device
Use manual mode:
```bash
node src/auth.js --manual
```
Open the URL on any device, authorize, then copy the code from the callback URL.

### `error=request_forbidden` / "The request is not allowed"
This is WHOOP rejecting the authorization request after login/consent. Common causes:
- Redirect URI policy (WHOOP docs only mention `https://` or `whoop://` redirect URIs)
- App/account restrictions (membership/approval/test-user restrictions)
- Scope restrictions (try requesting fewer scopes)

If you suspect redirect URI policy, use an HTTPS tunnel:
```bash
# 1) Get a public HTTPS URL that forwards to localhost:3000 (example)
ngrok http 3000

# 2) Add the ngrok HTTPS URL + /callback to WHOOP dashboard Redirect URIs, then run:
WHOOP_REDIRECT_URI=https://YOUR-NGROK-DOMAIN.ngrok-free.app/callback node src/auth.js
```

If you suspect scope restrictions, try a minimal scope set:
```bash
WHOOP_SCOPES="read:profile" node src/auth.js
```

### If your WHOOP Redirect URL is `https://localhost:3000/callback`
This changes how the local callback server must run: it must be HTTPS (not HTTP).

The script supports this. Run:
```bash
WHOOP_REDIRECT_URI=https://localhost:3000/callback node src/auth.js
```
It will generate a self-signed cert locally and your browser will likely show a warning for `https://localhost`.
Proceed past the warning so the redirect can complete.

## JSON Output (for tooling)

These commands support:
- `--json` (single JSON blob)
- `--jsonl` (one JSON object per line; useful for piping)
- `--limit N` (where supported)
- Time filters (where supported): `--days N`, `--since 7d` / `12h`, `--start ISO`, `--end ISO`

```bash
node src/summary.js --json
node src/recovery.js --json --limit 1
node src/sleep.js --json --limit 1
node src/strain.js --json --limit 1
node src/workouts.js --json --limit 1

# Examples with filters
node src/sleep.js --json --days 7
node src/workouts.js --jsonl --since 30d
node src/recovery.js --json --start 2026-01-01T00:00:00Z --end 2026-02-01T00:00:00Z
```

## API Notes

- Uses WHOOP Developer API v2
- OAuth 2.0 authentication with refresh tokens
- Scopes: offline, read:recovery, read:sleep, read:workout, read:cycles, read:profile
- Token auto-refreshes when expired

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "4xiomdev",
  "slug": "whoop-central",
  "displayName": "WHOOP Central",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1769592641158,
    "commit": "https://github.com/clawdbot/skills/commit/e07a4003406dd68d89351372c2b0fda7117bbdd0"
  },
  "history": []
}
```

### credentials.example.json

```json
{
  "client_id": "YOUR_WHOOP_CLIENT_ID",
  "client_secret": "YOUR_WHOOP_CLIENT_SECRET"
}
```

### package.json

```json
{
  "name": "whoop-skill",
  "version": "1.0.2",
  "type": "module",
  "scripts": {
    "setup": "node src/setup.js",
    "auth": "node src/auth.js",
    "verify": "node src/verify.js",
    "today": "node src/today.js",
    "summary": "node src/summary.js",
    "recovery": "node src/recovery.js",
    "sleep": "node src/sleep.js",
    "strain": "node src/strain.js",
    "workouts": "node src/workouts.js",
    "import-historical": "node src/import-historical.js"
  }
}
```

### src/auth.js

```javascript
/**
 * WHOOP OAuth2 Authentication
 *
 * Two modes:
 * 1. Browser auth (default) - Opens browser, runs local callback server
 * 2. Manual mode (--manual) - Paste authorization code manually
 */

import { createServer as createHttpServer } from 'http';
import { createServer as createHttpsServer } from 'https';
import { URL } from 'url';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import readline from 'readline';
import { execFileSync } from 'child_process';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const DATA_DIR = process.env.WHOOP_DATA_DIR || path.join(process.env.HOME, '.clawdbot', 'whoop');
const LEGACY_CREDENTIALS_PATH = path.join(__dirname, '..', 'credentials.json');
const LEGACY_TOKEN_PATH = path.join(__dirname, '..', 'token.json');
const LEGACY_TLS_KEY_PATH = path.join(__dirname, '..', 'tls.key');
const LEGACY_TLS_CERT_PATH = path.join(__dirname, '..', 'tls.crt');

const CREDENTIALS_PATH = process.env.WHOOP_CREDENTIALS_PATH || path.join(DATA_DIR, 'credentials.json');
const TOKEN_PATH = process.env.WHOOP_TOKEN_PATH || path.join(DATA_DIR, 'token.json');

const WHOOP_AUTH_URL = 'https://api.prod.whoop.com/oauth/oauth2/auth';
const WHOOP_TOKEN_URL = 'https://api.prod.whoop.com/oauth/oauth2/token';
const DEFAULT_REDIRECT_URI = 'http://localhost:3000/callback';
const REDIRECT_URI = process.env.WHOOP_REDIRECT_URI || DEFAULT_REDIRECT_URI;
const REDIRECT_URL = new URL(REDIRECT_URI);
const CALLBACK_PATHNAME = REDIRECT_URL.pathname || '/callback';
// If you're using a public redirect URI (e.g. ngrok), WHOOP will redirect the browser to that domain
// and you must tunnel it back to this local port.
const LISTEN_PORT = Number(process.env.WHOOP_LISTEN_PORT || 3000);
const NON_BROWSER_UA = 'MyApp/1.0 (+whoop-oauth-bootstrap)';

const DEFAULT_SCOPES = [
  'offline',
  'read:recovery',
  'read:sleep',
  'read:workout',
  'read:cycles',
  'read:profile'
];
// Helpful for debugging account/app restrictions (e.g. try just "read:profile").
const SCOPES = process.env.WHOOP_SCOPES
  ? process.env.WHOOP_SCOPES.split(/[\s,]+/).map(s => s.trim()).filter(Boolean)
  : DEFAULT_SCOPES;

function openInBrowser(url) {
  try {
    if (process.platform === 'darwin') {
      execFileSync('open', [url], { stdio: 'ignore' });
      return;
    }
    if (process.platform === 'win32') {
      execFileSync('cmd', ['/c', 'start', '', url], { stdio: 'ignore' });
      return;
    }
    execFileSync('xdg-open', [url], { stdio: 'ignore' });
  } catch {
    // Fall back to printing the URL; manual mode is always available.
    console.log(`Open this URL in your browser: ${url}`);
  }
}

function ensureDataDir() {
  if (!fs.existsSync(DATA_DIR)) {
    fs.mkdirSync(DATA_DIR, { recursive: true });
  }
}

function migrateLegacyFile(srcPath, dstPath) {
  if (!fs.existsSync(srcPath) || fs.existsSync(dstPath)) return false;
  ensureDataDir();
  try {
    fs.renameSync(srcPath, dstPath);
    return true;
  } catch {
    // Fallback for cross-device renames (or permission issues).
    fs.copyFileSync(srcPath, dstPath);
    fs.unlinkSync(srcPath);
    return true;
  }
}

function migrateLegacyAuthFiles() {
  // Keep secrets/tokens out of the skill folder so the skill can be safely published.
  const moved = [];
  if (migrateLegacyFile(LEGACY_CREDENTIALS_PATH, CREDENTIALS_PATH)) moved.push('credentials.json');
  if (migrateLegacyFile(LEGACY_TOKEN_PATH, TOKEN_PATH)) moved.push('token.json');
  // TLS certs are regeneratable; migrate if present to avoid packaging them.
  const tlsKey = process.env.WHOOP_TLS_KEY_PATH || path.join(DATA_DIR, 'tls.key');
  const tlsCert = process.env.WHOOP_TLS_CERT_PATH || path.join(DATA_DIR, 'tls.crt');
  if (migrateLegacyFile(LEGACY_TLS_KEY_PATH, tlsKey)) moved.push('tls.key');
  if (migrateLegacyFile(LEGACY_TLS_CERT_PATH, tlsCert)) moved.push('tls.crt');
  if (moved.length) {
    console.log(`ℹ️  Migrated legacy WHOOP auth files to ${DATA_DIR}: ${moved.join(', ')}`);
  }
}

function ensureLocalTlsCert() {
  // If the redirect is https://localhost:PORT/..., we need an HTTPS callback server.
  // Use a self-signed cert by default; browsers will warn but you can proceed for localhost.
  const keyPath = process.env.WHOOP_TLS_KEY_PATH || path.join(DATA_DIR, 'tls.key');
  const certPath = process.env.WHOOP_TLS_CERT_PATH || path.join(DATA_DIR, 'tls.crt');

  if (fs.existsSync(keyPath) && fs.existsSync(certPath)) {
    return { key: fs.readFileSync(keyPath), cert: fs.readFileSync(certPath) };
  }

  try {
    ensureDataDir();
    console.log('🔐 Generating a local self-signed TLS cert for https://localhost callback...');
    execFileSync('openssl', [
      'req',
      '-x509',
      '-newkey',
      'rsa:2048',
      '-nodes',
      '-keyout',
      keyPath,
      '-out',
      certPath,
      '-days',
      '365',
      '-subj',
      '/CN=localhost'
    ], { stdio: 'ignore' });
    return { key: fs.readFileSync(keyPath), cert: fs.readFileSync(certPath) };
  } catch (e) {
    throw new Error(
      `Failed to generate TLS cert via openssl. Either install openssl or set WHOOP_TLS_KEY_PATH/WHOOP_TLS_CERT_PATH. Details: ${e?.message || e}`
    );
  }
}

async function resolveWhoopBrowserLoginUrl(authUrl) {
  // WHOOP currently returns a 401 NotAuthorizedException for browser UAs on api.prod.whoop.com.
  // Work around this by resolving the login_challenge server-side with a non-browser UA, then
  // opening the final id.whoop.com URL in the user's real browser.
  try {
    const r1 = await fetch(authUrl, {
      method: 'GET',
      redirect: 'manual',
      headers: { 'User-Agent': NON_BROWSER_UA }
    });

    const loc1 = r1.headers.get('location');
    if (!loc1) return null;

    const r2 = await fetch(loc1, {
      method: 'GET',
      redirect: 'manual',
      headers: { 'User-Agent': NON_BROWSER_UA }
    });

    const loc2 = r2.headers.get('location');
    if (!loc2) return null;

    // Expect: https://id.whoop.com/?login_challenge=...
    return loc2;
  } catch {
    return null;
  }
}

async function preflightAuthUrl(authUrl) {
  // Detect common hard-fail conditions (most importantly redirect_uri mismatch) with a non-browser UA.
  try {
    const r = await fetch(authUrl, {
      method: 'GET',
      redirect: 'manual',
      headers: { 'User-Agent': NON_BROWSER_UA }
    });

    const loc = r.headers.get('location');
    if (!loc) return { ok: false, reason: 'no_location' };

    if (loc.includes('/oauth/oauth2/fallbacks/error')) {
      const u = new URL(loc);
      return {
        ok: false,
        reason: 'oauth_error',
        error: u.searchParams.get('error'),
        description: u.searchParams.get('error_description'),
        hint: u.searchParams.get('error_hint')
      };
    }

    return { ok: true };
  } catch (e) {
    return { ok: false, reason: 'fetch_failed', error: String(e?.message || e) };
  }
}

function loadCredentials() {
  migrateLegacyAuthFiles();
  if (!fs.existsSync(CREDENTIALS_PATH)) {
    console.error('❌ credentials.json not found!\n');
    console.log('Setup instructions:');
    console.log('1. Go to: https://developer.whoop.com/');
    console.log('2. Create an App (or edit existing)');
    console.log('3. Add this EXACT Redirect URI:');
    console.log(`   ${REDIRECT_URI}`);
    console.log('4. Copy Client ID and Client Secret');
    console.log('5. Create credentials.json at:');
    console.log(`   ${CREDENTIALS_PATH}`);
    console.log('   Contents: {"client_id": "...", "client_secret": "..."}');
    console.log('\n   (You can override with WHOOP_DATA_DIR or WHOOP_CREDENTIALS_PATH.)');
    process.exit(1);
  }
  return JSON.parse(fs.readFileSync(CREDENTIALS_PATH, 'utf8'));
}

function buildAuthUrl(client_id, state) {
  return `${WHOOP_AUTH_URL}?` + new URLSearchParams({
    client_id,
    redirect_uri: REDIRECT_URI,
    response_type: 'code',
    scope: SCOPES.join(' '),
    state
  });
}

async function exchangeCodeForToken(code, client_id, client_secret) {
  console.log('\n🔄 Exchanging code for token...');

  const response = await fetch(WHOOP_TOKEN_URL, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      grant_type: 'authorization_code',
      code,
      client_id,
      client_secret,
      redirect_uri: REDIRECT_URI
    })
  });

  const tokens = await response.json();

  if (tokens.error) {
    console.error('\n❌ Token exchange failed!');
    console.error(`   Error: ${tokens.error}`);
    if (tokens.error_hint) {
      console.error(`   Hint: ${tokens.error_hint}`);
    }

    if (tokens.error_hint?.includes('redirect_uri')) {
      console.log('\n⚠️  REDIRECT URI MISMATCH');
      console.log('   Make sure your WHOOP app has this EXACT redirect URI:');
      console.log(`   ${REDIRECT_URI}`);
      console.log('\n   To fix:');
      console.log('   1. Go to https://developer.whoop.com/');
      console.log('   2. Select your app');
      console.log('   3. Edit Redirect URIs');
      console.log(`   4. Add: ${REDIRECT_URI}`);
      console.log('   5. Save and try again');
    }

    // Save error for debugging
    tokens.obtained_at = Date.now();
    ensureDataDir();
    fs.writeFileSync(TOKEN_PATH, JSON.stringify(tokens, null, 2));
    return null;
  }

  if (tokens.access_token) {
    tokens.obtained_at = Date.now();
    // Persist the redirect_uri used to obtain this token set. WHOOP's token endpoint may
    // validate redirect_uri on refresh as well.
    tokens.redirect_uri = REDIRECT_URI;
    ensureDataDir();
    fs.writeFileSync(TOKEN_PATH, JSON.stringify(tokens, null, 2));
    console.log('✅ WHOOP authenticated!');
    console.log(`   Token saved to: ${TOKEN_PATH}`);
    return tokens;
  }

  console.error('❌ Unexpected response:', tokens);
  return null;
}

async function manualAuth() {
  const { client_id, client_secret } = loadCredentials();
  const state = Math.random().toString(36).substring(2, 10);

  const authUrl = buildAuthUrl(client_id, state);
  const preflight = await preflightAuthUrl(authUrl);
  if (!preflight.ok) {
    console.error('\n❌ WHOOP authorization preflight failed.');
    if (preflight.reason === 'oauth_error') {
      console.error(`   Error: ${preflight.error}`);
      if (preflight.description) console.error(`   Description: ${preflight.description}`);
      if (preflight.hint) console.error(`   Hint: ${preflight.hint}`);
    } else {
      console.error(`   Reason: ${preflight.reason}`);
      if (preflight.error) console.error(`   Details: ${preflight.error}`);
    }
    console.error('\nMost common fix: update your WHOOP app Redirect URIs to match EXACTLY:');
    console.error(`   ${REDIRECT_URI}\n`);
    process.exit(1);
  }

  const startUrl = await resolveWhoopBrowserLoginUrl(authUrl);

  console.log('🔐 WHOOP Manual Authentication\n');
  console.log('Step 1: Open this URL in your browser:\n');
  console.log(startUrl ?? authUrl);
  if (startUrl) {
    console.log('\n   (Resolved via non-browser bootstrap to avoid WHOOP blocking browser UAs on api.prod.whoop.com)');
  }
  console.log('\n---');
  console.log('\nStep 2: After authorizing, you\'ll be redirected to a URL like:');
  console.log(`   ${REDIRECT_URI}?code=XXXXX&state=${state}`);
  console.log('\nStep 3: Copy the "code" value from that URL');
  console.log('   (It may show an error page - that\'s OK, just copy from the address bar)\n');

  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
  });

  const answer = await new Promise(resolve => {
    rl.question('Paste the code here: ', resolve);
  });
  rl.close();

  const code = answer.trim();
  if (!code) {
    console.error('❌ No code provided');
    process.exit(1);
  }

  const tokens = await exchangeCodeForToken(code, client_id, client_secret);
  if (tokens) {
    console.log('\n✅ Success! You can now use the WHOOP commands.');
  }
  process.exit(tokens ? 0 : 1);
}

async function browserAuth() {
  const { client_id, client_secret } = loadCredentials();
  const state = Math.random().toString(36).substring(2, 10);

  const authUrl = buildAuthUrl(client_id, state);
  const preflight = await preflightAuthUrl(authUrl);
  if (!preflight.ok) {
    console.error('\n❌ WHOOP authorization preflight failed.');
    if (preflight.reason === 'oauth_error') {
      console.error(`   Error: ${preflight.error}`);
      if (preflight.description) console.error(`   Description: ${preflight.description}`);
      if (preflight.hint) console.error(`   Hint: ${preflight.hint}`);
    } else {
      console.error(`   Reason: ${preflight.reason}`);
      if (preflight.error) console.error(`   Details: ${preflight.error}`);
    }
    console.error('\nMost common fix: update your WHOOP app Redirect URIs to match EXACTLY:');
    console.error(`   ${REDIRECT_URI}\n`);
    return false;
  }

  console.log('🔐 WHOOP Browser Authentication\n');
  console.log('Required redirect URI (must be in WHOOP app settings):');
  console.log(`   ${REDIRECT_URI}\n`);

  return new Promise((resolve) => {
    const isLocalRedirect = (REDIRECT_URL.hostname === 'localhost' || REDIRECT_URL.hostname === '127.0.0.1');
    // Important: when using a public HTTPS redirect (trycloudflare/ngrok/etc), the local listener is still plain HTTP
    // unless you're explicitly using https://localhost. Otherwise, tunnels like `cloudflared --url http://localhost:3000`
    // would break.
    const localProtocol = (isLocalRedirect && REDIRECT_URL.protocol === 'https:') ? 'https' : 'http';
    const serverOpts = localProtocol === 'https' ? ensureLocalTlsCert() : undefined;
    const server = (localProtocol === 'https' ? createHttpsServer(serverOpts, handler) : createHttpServer(handler));

    async function handler(req, res) {
      const url = new URL(req.url, `${localProtocol}://localhost:${LISTEN_PORT}`);

      if (url.pathname === CALLBACK_PATHNAME) {
        const code = url.searchParams.get('code');
        const error = url.searchParams.get('error');
        const errorDescription = url.searchParams.get('error_description');
        const errorHint = url.searchParams.get('error_hint');
        const returnedState = url.searchParams.get('state');

        if (error) {
          res.writeHead(400, { 'Content-Type': 'text/html' });
          res.end(
            `<h1>❌ Authorization Failed</h1>` +
            `<p><b>Error:</b> ${error}</p>` +
            (errorDescription ? `<p><b>Description:</b> ${errorDescription}</p>` : '') +
            (errorHint ? `<p><b>Hint:</b> ${errorHint}</p>` : '') +
            `<p>Check the terminal for details.</p>`
          );
          console.error(`\n❌ Authorization error: ${error}`);
          if (errorDescription) console.error(`   Description: ${errorDescription}`);
          if (errorHint) console.error(`   Hint: ${errorHint}`);
          server.close();
          resolve(false);
          return;
        }

        if (returnedState !== state) {
          res.writeHead(400, { 'Content-Type': 'text/html' });
          res.end('<h1>❌ State Mismatch</h1><p>Security check failed. Please try again.</p>');
          console.error('\n❌ State mismatch - possible CSRF attack');
          server.close();
          resolve(false);
          return;
        }

        if (code) {
          const tokens = await exchangeCodeForToken(code, client_id, client_secret);

          if (tokens) {
            res.writeHead(200, { 'Content-Type': 'text/html' });
            res.end('<h1>✅ WHOOP Connected!</h1><p>You can close this window.</p>');
            server.close();
            resolve(true);
          } else {
            res.writeHead(400, { 'Content-Type': 'text/html' });
            res.end('<h1>❌ Token Exchange Failed</h1><p>Check the terminal for details.</p>');
            server.close();
            resolve(false);
          }
        }
      }
    }

    server.listen(LISTEN_PORT, () => {
      console.log(`Waiting for callback on ${localProtocol}://localhost:${LISTEN_PORT}${CALLBACK_PATHNAME}...`);
      if (!isLocalRedirect) {
        console.log(`Public redirect will hit: ${REDIRECT_URI}`);
      }
      if (localProtocol === 'https') {
        console.log('Note: your browser may show a TLS warning for localhost (self-signed cert). You must proceed to continue.');
      }
      console.log('Opening browser...\n');
      (async () => {
        const startUrl = await resolveWhoopBrowserLoginUrl(authUrl);
        if (startUrl) {
          console.log('Bootstrap OK. Opening id.whoop.com login URL (avoids browser UA block on api.prod.whoop.com)...\n');
          openInBrowser(startUrl);
        } else {
          console.log('Bootstrap failed. Falling back to opening the raw authorization URL...\n');
          openInBrowser(authUrl);
        }
      })();

      console.log('💡 If the browser doesn\'t open or you\'re on a different device:');
      console.log('   Run: node src/auth.js --manual\n');
    });

    // Timeout after 5 minutes
    setTimeout(() => {
      console.log('\n⏰ Timeout - no callback received after 5 minutes');
      console.log('   Try: node src/auth.js --manual');
      server.close();
      resolve(false);
    }, 5 * 60 * 1000);
  });
}

export async function getAccessToken() {
  migrateLegacyAuthFiles();
  if (!fs.existsSync(TOKEN_PATH)) {
    throw new Error(`Not authenticated. Run: node src/auth.js (token path: ${TOKEN_PATH})`);
  }

  const tokens = JSON.parse(fs.readFileSync(TOKEN_PATH, 'utf8'));

  if (tokens.error) {
    throw new Error(`Auth failed: ${tokens.error}. Run: node src/auth.js`);
  }

  if (!tokens.access_token) {
    throw new Error('Invalid token. Run: node src/auth.js');
  }

  // Check if token is expired (tokens.expires_in is in seconds)
  const expiresAt = tokens.obtained_at + (tokens.expires_in * 1000);
  if (Date.now() >= expiresAt - 60000) { // Refresh 1 min before expiry
    return refreshAccessToken();
  }

  return tokens.access_token;
}

export async function refreshAccessToken() {
  migrateLegacyAuthFiles();
  if (!fs.existsSync(TOKEN_PATH)) {
    throw new Error(`Not authenticated. Missing token file: ${TOKEN_PATH}`);
  }

  const tokens = JSON.parse(fs.readFileSync(TOKEN_PATH, 'utf8'));
  if (!tokens.refresh_token) {
    throw new Error('Token has no refresh_token (did you request the "offline" scope?). Run: node src/auth.js');
  }

  console.log('🔄 Refreshing WHOOP token...');
  const { client_id, client_secret } = loadCredentials();
  const refreshRedirect = tokens.redirect_uri || REDIRECT_URI;

  const response = await fetch(WHOOP_TOKEN_URL, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      grant_type: 'refresh_token',
      refresh_token: tokens.refresh_token,
      client_id,
      client_secret,
      // WHOOP docs include scope in refresh requests.
      scope: 'offline',
      // In practice WHOOP may validate redirect_uri during refresh too.
      redirect_uri: refreshRedirect
    })
  });

  const newTokens = await response.json();
  if (newTokens.error) {
    throw new Error(`Token refresh failed: ${newTokens.error}. Run: node src/auth.js`);
  }

  newTokens.obtained_at = Date.now();
  // Preserve redirect_uri so future refreshes stay consistent, even if WHOOP doesn't echo it back.
  newTokens.redirect_uri = refreshRedirect;
  ensureDataDir();
  fs.writeFileSync(TOKEN_PATH, JSON.stringify(newTokens, null, 2));
  return newTokens.access_token;
}

// CLI entry point
if (import.meta.url === `file://${process.argv[1]}`) {
  const isManual = process.argv.includes('--manual') || process.argv.includes('-m');
  const isPrintUrl = process.argv.includes('--print-url');

  if (isPrintUrl) {
    const { client_id } = loadCredentials();
    const state = Math.random().toString(36).substring(2, 10);
    const authUrl = buildAuthUrl(client_id, state);
    const startUrl = await resolveWhoopBrowserLoginUrl(authUrl);
    // Print ONLY the URL for easy scripting: open "$(node src/auth.js --print-url)"
    console.log(startUrl ?? authUrl);
    process.exit(0);
  }

  if (isManual) {
    manualAuth();
  } else {
    const success = await browserAuth();
    process.exit(success ? 0 : 1);
  }
}
```

### src/import-historical.js

```javascript
#!/usr/bin/env node
/**
 * Import all historical WHOOP data to health-doctor logs
 * Fetches: recovery, sleep, strain, workouts
 */

import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { randomUUID } from 'crypto';
import { getAccessToken } from './auth.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const HEALTH_DIR = path.join(process.env.HOME, 'clawd', 'health', 'logs', 'whoop');
const WHOOP_API = 'https://api.prod.whoop.com/developer/v2';
const PAGE_LIMIT = 25; // WHOOP docs cap v2 collections at 25

// Helper to fetch with token
async function fetchWhoop(endpoint) {
  const accessToken = await getAccessToken();
  const response = await fetch(`${WHOOP_API}${endpoint}`, {
    headers: { 'Authorization': `Bearer ${accessToken}` }
  });
  
  const text = await response.text();
  if (!response.ok) {
    throw new Error(`API error ${response.status}: ${text}`);
  }

  try {
    return JSON.parse(text);
  } catch {
    throw new Error(`API returned non-JSON for ${endpoint}: ${text.slice(0, 200)}`);
  }
}

// Log entry to JSONL
const existingIdsByFile = new Map(); // logFile -> Set(whoop_id)

function loadExistingIds(logFile) {
  if (existingIdsByFile.has(logFile)) return existingIdsByFile.get(logFile);
  const ids = new Set();
  if (fs.existsSync(logFile)) {
    const lines = fs.readFileSync(logFile, 'utf8').split('\n');
    for (const line of lines) {
      if (!line) continue;
      try {
        const entry = JSON.parse(line);
        const whoopId = entry?.meta?.whoop_id;
        if (whoopId) ids.add(String(whoopId));
      } catch {
        // Ignore malformed lines.
      }
    }
  }
  existingIdsByFile.set(logFile, ids);
  return ids;
}

function logEntry(category, data, timestamp, whoopId) {
  const date = new Date(timestamp);
  const month = date.toISOString().slice(0, 7); // YYYY-MM
  const logDir = path.join(HEALTH_DIR, category);
  
  // Create directory if needed
  if (!fs.existsSync(logDir)) {
    fs.mkdirSync(logDir, { recursive: true });
  }
  
  const logFile = path.join(logDir, `${month}.jsonl`);
  const ids = loadExistingIds(logFile);
  const whoopIdStr = whoopId != null ? String(whoopId) : null;
  if (whoopIdStr && ids.has(whoopIdStr)) return null;
  
  const entry = {
    id: randomUUID(),
    ts: timestamp,
    type: category,
    source: 'whoop',
    data: data,
    meta: { imported_at: new Date().toISOString(), whoop_id: whoopIdStr }
  };
  
  fs.appendFileSync(logFile, JSON.stringify(entry) + '\n');
  if (whoopIdStr) ids.add(whoopIdStr);
  return entry;
}

// Fetch and import recovery data
async function importRecovery() {
  console.log('📊 Fetching recovery data...');
  let imported = 0;
  let nextToken = null;
  
  do {
    const endpoint = `/recovery?limit=${PAGE_LIMIT}${nextToken ? `&nextToken=${encodeURIComponent(nextToken)}` : ''}`;
    const data = await fetchWhoop(endpoint);
    
    if (data.records && data.records.length > 0) {
      for (const rec of data.records) {
        const score = rec.score || {};
        const entry = logEntry('recovery', {
          cycle_id: rec.cycle_id,
          sleep_id: rec.sleep_id,
          score_state: rec.score_state,
          recovery_score: score.recovery_score,
          hrv_rmssd_milli: score.hrv_rmssd_milli,
          resting_heart_rate: score.resting_heart_rate,
          spo2_percentage: score.spo2_percentage,
          skin_temp_celsius: score.skin_temp_celsius
        }, rec.created_at, rec.cycle_id);
        if (entry) imported++;
      }
    }
    
    nextToken = data.next_token || data.nextToken;
  } while (nextToken);
  
  console.log(`  ✅ Imported ${imported} recovery records`);
  return imported;
}

// Fetch and import sleep data
async function importSleep() {
  console.log('😴 Fetching sleep data...');
  let imported = 0;
  let nextToken = null;
  
  do {
    const endpoint = `/activity/sleep?limit=${PAGE_LIMIT}${nextToken ? `&nextToken=${encodeURIComponent(nextToken)}` : ''}`;
    const data = await fetchWhoop(endpoint);
    
    if (data.records && data.records.length > 0) {
      for (const sleep of data.records) {
        const score = sleep.score || {};
        const stages = score.stage_summary || {};
        const entry = logEntry('sleep', {
          id: sleep.id,
          nap: sleep.nap,
          score_state: sleep.score_state,
          start: sleep.start,
          end: sleep.end,
          sleep_performance_percentage: score.sleep_performance_percentage,
          sleep_efficiency_percentage: score.sleep_efficiency_percentage,
          sleep_consistency_percentage: score.sleep_consistency_percentage,
          respiratory_rate: score.respiratory_rate,
          total_in_bed_time_milli: stages.total_in_bed_time_milli,
          total_awake_time_milli: stages.total_awake_time_milli,
          total_rem_sleep_time_milli: stages.total_rem_sleep_time_milli,
          total_slow_wave_sleep_time_milli: stages.total_slow_wave_sleep_time_milli,
          total_light_sleep_time_milli: stages.total_light_sleep_time_milli,
          disturbance_count: stages.disturbance_count,
          stage_summary: stages
        }, sleep.start, sleep.id);
        if (entry) imported++;
      }
    }
    
    nextToken = data.next_token || data.nextToken;
  } while (nextToken);
  
  console.log(`  ✅ Imported ${imported} sleep records`);
  return imported;
}

// Fetch and import cycle (strain) data
async function importStrain() {
  console.log('💪 Fetching strain/cycle data...');
  let imported = 0;
  let nextToken = null;
  
  do {
    const endpoint = `/cycle?limit=${PAGE_LIMIT}${nextToken ? `&nextToken=${encodeURIComponent(nextToken)}` : ''}`;
    const data = await fetchWhoop(endpoint);
    
    if (data.records && data.records.length > 0) {
      for (const cycle of data.records) {
        const score = cycle.score || {};
        const entry = logEntry('strain', {
          id: cycle.id,
          score_state: cycle.score_state,
          strain: score.strain,
          kilojoule: score.kilojoule,
          average_heart_rate: score.average_heart_rate,
          max_heart_rate: score.max_heart_rate,
          start: cycle.start,
          end: cycle.end
        }, cycle.start, cycle.id);
        if (entry) imported++;
      }
    }
    
    nextToken = data.next_token || data.nextToken;
  } while (nextToken);
  
  console.log(`  ✅ Imported ${imported} strain records`);
  return imported;
}

// Fetch and import workout data
async function importWorkouts() {
  console.log('🏋️ Fetching workout data...');
  let imported = 0;
  let nextToken = null;
  
  do {
    const endpoint = `/activity/workout?limit=${PAGE_LIMIT}${nextToken ? `&nextToken=${encodeURIComponent(nextToken)}` : ''}`;
    const data = await fetchWhoop(endpoint);
    
    if (data.records && data.records.length > 0) {
      for (const workout of data.records) {
        const score = workout.score || {};
        const entry = logEntry('workouts', {
          id: workout.id,
          sport_name: workout.sport_name,
          sport_id: workout.sport_id,
          score_state: workout.score_state,
          strain: score.strain,
          kilojoule: score.kilojoule,
          average_heart_rate: score.average_heart_rate,
          max_heart_rate: score.max_heart_rate,
          percent_recorded: score.percent_recorded,
          distance_meter: score.distance_meter,
          altitude_gain_meter: score.altitude_gain_meter,
          altitude_change_meter: score.altitude_change_meter,
          zone_durations: score.zone_durations,
          duration_minutes: Math.round((new Date(workout.end) - new Date(workout.start)) / 60000),
          start: workout.start,
          end: workout.end
        }, workout.start, workout.id);
        if (entry) imported++;
      }
    }
    
    nextToken = data.next_token || data.nextToken;
  } while (nextToken);
  
  console.log(`  ✅ Imported ${imported} workout records`);
  return imported;
}

// Main import
async function main() {
  console.log('🔄 Starting WHOOP historical import...\n');
  
  try {
    const stats = {
      recovery: await importRecovery(),
      sleep: await importSleep(),
      strain: await importStrain(),
      workouts: await importWorkouts()
    };
    
    console.log('\n📈 Import complete!');
    console.log('─'.repeat(40));
    console.log(`  Recovery: ${stats.recovery} records`);
    console.log(`  Sleep: ${stats.sleep} records`);
    console.log(`  Strain: ${stats.strain} records`);
    console.log(`  Workouts: ${stats.workouts} records`);
    console.log(`  Total: ${Object.values(stats).reduce((a, b) => a + b, 0)} records`);
    console.log(`\n💾 Data saved to: ${HEALTH_DIR}`);
  } catch (error) {
    console.error('❌ Import failed:', error.message);
    process.exit(1);
  }
}

main();
```

### src/recovery.js

```javascript
/**
 * Get WHOOP Recovery Data (v2 API)
 */

import { getAccessToken } from './auth.js';

const WHOOP_API = 'https://api.prod.whoop.com/developer/v2';

function parseSince(s) {
  const m = String(s || '').trim().match(/^(\d+)([dh])$/i);
  if (!m) return null;
  const n = Number(m[1]);
  const unit = m[2].toLowerCase();
  const ms = unit === 'd' ? n * 86400_000 : n * 3600_000;
  return new Date(Date.now() - ms).toISOString();
}

async function getRecovery(limit = 3, opts = {}) {
  const accessToken = await getAccessToken();

  const params = new URLSearchParams({ limit: String(limit) });
  if (opts.start) params.set('start', opts.start);
  if (opts.end) params.set('end', opts.end);

  const response = await fetch(`${WHOOP_API}/recovery?${params}`, {
    headers: { 'Authorization': `Bearer ${accessToken}` }
  });

  if (!response.ok) {
    const text = await response.text();
    throw new Error(`API error ${response.status}: ${text}`);
  }

  const data = await response.json();
  const records = data.records || [];

  if (opts.json || opts.jsonl) {
    return records;
  }

  if (records.length > 0) {
    console.log('💚 WHOOP Recovery');
    console.log('─'.repeat(40));

    records.forEach((rec) => {
      const score = rec.score;
      const date = new Date(rec.created_at).toLocaleDateString();
      console.log(`\n[${date}]`);
      console.log(`  Recovery: ${score.recovery_score}%`);
      console.log(`  HRV: ${score.hrv_rmssd_milli?.toFixed(1)} ms`);
      console.log(`  Resting HR: ${score.resting_heart_rate} bpm`);
      console.log(`  SpO2: ${score.spo2_percentage?.toFixed(1)}%`);
      console.log(`  Skin Temp: ${score.skin_temp_celsius?.toFixed(1)}°C`);
    });

    return records;
  } else {
    console.log('No recovery data found');
    return [];
  }
}

export { getRecovery };

// Run if called directly
if (import.meta.url === `file://${process.argv[1]}`) {
  const isJson = process.argv.includes('--json');
  const isJsonl = process.argv.includes('--jsonl');
  const limitIdx = process.argv.findIndex(a => a === '--limit');
  const limit = limitIdx !== -1 ? Number(process.argv[limitIdx + 1]) : 3;

  try {
    const startIdx = process.argv.findIndex(a => a === '--start');
    const endIdx = process.argv.findIndex(a => a === '--end');
    const daysIdx = process.argv.findIndex(a => a === '--days');
    const sinceIdx = process.argv.findIndex(a => a === '--since');

    const start = startIdx !== -1 ? String(process.argv[startIdx + 1] || '').trim() : null;
    const end = endIdx !== -1 ? String(process.argv[endIdx + 1] || '').trim() : null;
    const days = daysIdx !== -1 ? Number(process.argv[daysIdx + 1]) : null;
    const since = sinceIdx !== -1 ? String(process.argv[sinceIdx + 1] || '').trim() : null;

    const computedStart = start || (Number.isFinite(days) ? new Date(Date.now() - days * 86400_000).toISOString() : null) || parseSince(since);

    const records = await getRecovery(limit, { json: isJson, jsonl: isJsonl, start: computedStart, end: end || null });
    if (isJson) process.stdout.write(JSON.stringify(records));
    if (isJsonl) {
      for (const rec of records) process.stdout.write(JSON.stringify(rec) + '\n');
    }
  } catch (err) {
    console.error(`❌ ${err.message}`);
    process.exit(1);
  }
}
```

### src/setup.js

```javascript
/**
 * WHOOP Skill Setup (no network calls)
 *
 * Creates files in ~/.clawdbot/whoop/:
 * - credentials.json
 * - token.json (optional, if user pastes Postman tokens)
 */

import fs from 'fs';
import path from 'path';
import readline from 'readline';

const DATA_DIR = process.env.WHOOP_DATA_DIR || path.join(process.env.HOME, '.clawdbot', 'whoop');
const CREDENTIALS_PATH = process.env.WHOOP_CREDENTIALS_PATH || path.join(DATA_DIR, 'credentials.json');
const TOKEN_PATH = process.env.WHOOP_TOKEN_PATH || path.join(DATA_DIR, 'token.json');

function ensureDir() {
  if (!fs.existsSync(DATA_DIR)) fs.mkdirSync(DATA_DIR, { recursive: true });
}

function rlQuestion(rl, q) {
  return new Promise(resolve => rl.question(q, resolve));
}

function nowMs() {
  return Date.now();
}

async function main() {
  ensureDir();

  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });

  console.log('🏋️  WHOOP Central Setup\n');
  console.log(`This will write:\n- ${CREDENTIALS_PATH}\n- ${TOKEN_PATH} (optional)\n`);

  const redirectDefault = 'https://localhost:3000/callback';
  const redirectUri = (await rlQuestion(rl, `Redirect URI [${redirectDefault}]: `)).trim() || redirectDefault;

  const clientId = (await rlQuestion(rl, 'WHOOP Client ID: ')).trim();
  const clientSecret = (await rlQuestion(rl, 'WHOOP Client Secret: ')).trim();

  if (!clientId || !clientSecret) {
    rl.close();
    console.error('\n❌ Missing client id/secret. Aborting.');
    process.exit(1);
  }

  const creds = { client_id: clientId, client_secret: clientSecret };
  fs.writeFileSync(CREDENTIALS_PATH, JSON.stringify(creds, null, 2) + '\n');
  console.log(`\n✅ Saved credentials: ${CREDENTIALS_PATH}`);

  const hasTokens = (await rlQuestion(rl, '\nDo you already have tokens (from Postman) to paste now? [y/N]: '))
    .trim()
    .toLowerCase()
    .startsWith('y');

  if (!hasTokens) {
    rl.close();
    console.log('\nNext: authenticate to generate tokens.\n');
    console.log('Option A (recommended):');
    console.log('  node src/auth.js\n');
    console.log('Option B (fallback): use Postman to obtain access_token + refresh_token, then paste into token.json.\n');
    console.log('Tip: when using Postman, make sure Client Authentication is "Send client credentials in body" (client_secret_post).\n');
    console.log(`When you have tokens, create: ${TOKEN_PATH}`);
    console.log('Then run:');
    console.log(`  WHOOP_REDIRECT_URI='${redirectUri}' node src/verify.js`);
    process.exit(0);
  }

  const accessToken = (await rlQuestion(rl, 'access_token: ')).trim();
  const refreshToken = (await rlQuestion(rl, 'refresh_token: ')).trim();
  const scopeDefault = 'offline read:profile';
  const scope = (await rlQuestion(rl, `scope [${scopeDefault}]: `)).trim() || scopeDefault;
  const expiresInRaw = (await rlQuestion(rl, 'expires_in seconds [3600]: ')).trim() || '3600';
  const expiresIn = Number(expiresInRaw);

  if (!accessToken || !refreshToken || !Number.isFinite(expiresIn)) {
    rl.close();
    console.error('\n❌ Missing/invalid token fields. Aborting.');
    process.exit(1);
  }

  const token = {
    access_token: accessToken,
    refresh_token: refreshToken,
    expires_in: expiresIn,
    scope,
    token_type: 'bearer',
    redirect_uri: redirectUri,
    obtained_at: nowMs()
  };

  fs.writeFileSync(TOKEN_PATH, JSON.stringify(token, null, 2) + '\n');
  rl.close();

  console.log(`\n✅ Saved token: ${TOKEN_PATH}`);
  console.log('\nVerify:');
  console.log(`  WHOOP_REDIRECT_URI='${redirectUri}' node src/verify.js`);
}

if (import.meta.url === `file://${process.argv[1]}`) {
  main().catch(err => {
    console.error(`❌ ${err.message}`);
    process.exit(1);
  });
}

```

### src/sleep.js

```javascript
/**
 * Get WHOOP Sleep Data (v2 API)
 */

import { getAccessToken } from './auth.js';

const WHOOP_API = 'https://api.prod.whoop.com/developer/v2';

function formatDuration(ms) {
  const hours = Math.floor(ms / 3600000);
  const mins = Math.floor((ms % 3600000) / 60000);
  return `${hours}h ${mins}m`;
}

function parseSince(s) {
  const m = String(s || '').trim().match(/^(\d+)([dh])$/i);
  if (!m) return null;
  const n = Number(m[1]);
  const unit = m[2].toLowerCase();
  const ms = unit === 'd' ? n * 86400_000 : n * 3600_000;
  return new Date(Date.now() - ms).toISOString();
}

async function getSleep(limit = 3, opts = {}) {
  const accessToken = await getAccessToken();

  const params = new URLSearchParams({ limit: String(limit) });
  if (opts.start) params.set('start', opts.start);
  if (opts.end) params.set('end', opts.end);

  const response = await fetch(`${WHOOP_API}/activity/sleep?${params}`, {
    headers: { 'Authorization': `Bearer ${accessToken}` }
  });

  if (!response.ok) {
    const text = await response.text();
    throw new Error(`API error ${response.status}: ${text}`);
  }

  const data = await response.json();
  const records = data.records || [];

  if (opts.json || opts.jsonl) {
    return records;
  }

  if (records.length > 0) {
    console.log('😴 WHOOP Sleep');
    console.log('─'.repeat(40));

    records.forEach((rec) => {
      const score = rec.score;
      const stages = score.stage_summary;
      const date = new Date(rec.start).toLocaleDateString();
      const isNap = rec.nap ? ' (nap)' : '';

      console.log(`\n[${date}]${isNap}`);
      console.log(`  Time in Bed: ${formatDuration(stages.total_in_bed_time_milli)}`);
      console.log(`  Time Asleep: ${formatDuration(stages.total_in_bed_time_milli - stages.total_awake_time_milli)}`);
      console.log(`  REM: ${formatDuration(stages.total_rem_sleep_time_milli)}`);
      console.log(`  Deep: ${formatDuration(stages.total_slow_wave_sleep_time_milli)}`);
      console.log(`  Light: ${formatDuration(stages.total_light_sleep_time_milli)}`);
      console.log(`  Efficiency: ${score.sleep_efficiency_percentage?.toFixed(1)}%`);
      console.log(`  Performance: ${score.sleep_performance_percentage}%`);
      console.log(`  Respiratory: ${score.respiratory_rate?.toFixed(1)} rpm`);
    });

    return records;
  } else {
    console.log('No sleep data found');
    return [];
  }
}

export { getSleep };

// Run if called directly
if (import.meta.url === `file://${process.argv[1]}`) {
  const isJson = process.argv.includes('--json');
  const isJsonl = process.argv.includes('--jsonl');
  const limitIdx = process.argv.findIndex(a => a === '--limit');
  const limit = limitIdx !== -1 ? Number(process.argv[limitIdx + 1]) : 3;

  try {
    const startIdx = process.argv.findIndex(a => a === '--start');
    const endIdx = process.argv.findIndex(a => a === '--end');
    const daysIdx = process.argv.findIndex(a => a === '--days');
    const sinceIdx = process.argv.findIndex(a => a === '--since');

    const start = startIdx !== -1 ? String(process.argv[startIdx + 1] || '').trim() : null;
    const end = endIdx !== -1 ? String(process.argv[endIdx + 1] || '').trim() : null;
    const days = daysIdx !== -1 ? Number(process.argv[daysIdx + 1]) : null;
    const since = sinceIdx !== -1 ? String(process.argv[sinceIdx + 1] || '').trim() : null;

    const computedStart = start || (Number.isFinite(days) ? new Date(Date.now() - days * 86400_000).toISOString() : null) || parseSince(since);

    const records = await getSleep(limit, { json: isJson, jsonl: isJsonl, start: computedStart, end: end || null });
    if (isJson) process.stdout.write(JSON.stringify(records));
    if (isJsonl) {
      for (const rec of records) process.stdout.write(JSON.stringify(rec) + '\n');
    }
  } catch (err) {
    console.error(`❌ ${err.message}`);
    process.exit(1);
  }
}
```

### src/strain.js

```javascript
/**
 * Get WHOOP Strain/Cycle Data (v2 API)
 */

import { getAccessToken } from './auth.js';

const WHOOP_API = 'https://api.prod.whoop.com/developer/v2';

function parseSince(s) {
  const m = String(s || '').trim().match(/^(\d+)([dh])$/i);
  if (!m) return null;
  const n = Number(m[1]);
  const unit = m[2].toLowerCase();
  const ms = unit === 'd' ? n * 86400_000 : n * 3600_000;
  return new Date(Date.now() - ms).toISOString();
}

async function getStrain(limit = 5, opts = {}) {
  const accessToken = await getAccessToken();

  const params = new URLSearchParams({ limit: String(limit) });
  if (opts.start) params.set('start', opts.start);
  if (opts.end) params.set('end', opts.end);

  const response = await fetch(`${WHOOP_API}/cycle?${params}`, {
    headers: { 'Authorization': `Bearer ${accessToken}` }
  });

  if (!response.ok) {
    const text = await response.text();
    throw new Error(`API error ${response.status}: ${text}`);
  }

  const data = await response.json();
  const records = data.records || [];

  if (opts.json || opts.jsonl) {
    return records;
  }

  if (records.length > 0) {
    console.log('🔥 WHOOP Strain');
    console.log('─'.repeat(40));

    records.forEach((cycle) => {
      const score = cycle.score;
      const date = new Date(cycle.start).toLocaleDateString();
      const isActive = !cycle.end;

      console.log(`\n[${date}]${isActive ? ' (active)' : ''}`);
      console.log(`  Strain: ${score.strain?.toFixed(1) || 'N/A'}`);
      console.log(`  Calories: ${Math.round(score.kilojoule / 4.184)} kcal`);
      console.log(`  Avg HR: ${score.average_heart_rate} bpm`);
      console.log(`  Max HR: ${score.max_heart_rate} bpm`);
    });

    return records;
  } else {
    console.log('No strain data found');
    return [];
  }
}

export { getStrain };

// Run if called directly
if (import.meta.url === `file://${process.argv[1]}`) {
  const isJson = process.argv.includes('--json');
  const isJsonl = process.argv.includes('--jsonl');
  const limitIdx = process.argv.findIndex(a => a === '--limit');
  const limit = limitIdx !== -1 ? Number(process.argv[limitIdx + 1]) : 5;

  try {
    const startIdx = process.argv.findIndex(a => a === '--start');
    const endIdx = process.argv.findIndex(a => a === '--end');
    const daysIdx = process.argv.findIndex(a => a === '--days');
    const sinceIdx = process.argv.findIndex(a => a === '--since');

    const start = startIdx !== -1 ? String(process.argv[startIdx + 1] || '').trim() : null;
    const end = endIdx !== -1 ? String(process.argv[endIdx + 1] || '').trim() : null;
    const days = daysIdx !== -1 ? Number(process.argv[daysIdx + 1]) : null;
    const since = sinceIdx !== -1 ? String(process.argv[sinceIdx + 1] || '').trim() : null;

    const computedStart = start || (Number.isFinite(days) ? new Date(Date.now() - days * 86400_000).toISOString() : null) || parseSince(since);

    const records = await getStrain(limit, { json: isJson, jsonl: isJsonl, start: computedStart, end: end || null });
    if (isJson) process.stdout.write(JSON.stringify(records));
    if (isJsonl) {
      for (const rec of records) process.stdout.write(JSON.stringify(rec) + '\n');
    }
  } catch (err) {
    console.error(`❌ ${err.message}`);
    process.exit(1);
  }
}
```

### src/summary.js

```javascript
/**
 * WHOOP Daily Summary (v2 API)
 */

import { getAccessToken } from './auth.js';

const WHOOP_API = 'https://api.prod.whoop.com/developer/v2';

function formatDuration(ms) {
  const hours = Math.floor(ms / 3600000);
  const mins = Math.floor((ms % 3600000) / 60000);
  return `${hours}h ${mins}m`;
}

function getRecoveryEmoji(score) {
  if (score >= 67) return '💚';
  if (score >= 34) return '💛';
  return '❤️';
}

async function getSummary(opts = {}) {
  const accessToken = await getAccessToken();
  const headers = { 'Authorization': `Bearer ${accessToken}` };

  // Fetch all data in parallel
  const [recoveryRes, sleepRes, cycleRes] = await Promise.all([
    fetch(`${WHOOP_API}/recovery?limit=1`, { headers }),
    fetch(`${WHOOP_API}/activity/sleep?limit=1`, { headers }),
    fetch(`${WHOOP_API}/cycle?limit=1`, { headers })
  ]);

  for (const [name, res] of [
    ['recovery', recoveryRes],
    ['sleep', sleepRes],
    ['cycle', cycleRes]
  ]) {
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`API error ${res.status} (${name}): ${text}`);
    }
  }

  const recovery = (await recoveryRes.json()).records?.[0];
  const sleep = (await sleepRes.json()).records?.[0];
  const cycle = (await cycleRes.json()).records?.[0];

  if (opts.json) {
    return { recovery, sleep, cycle };
  }

  console.log('╔════════════════════════════════════════╗');
  console.log('║         WHOOP DAILY SUMMARY            ║');
  console.log('╚════════════════════════════════════════╝');
  console.log('');

  // Recovery
  if (recovery?.score) {
    const r = recovery.score;
    const emoji = getRecoveryEmoji(r.recovery_score);
    console.log(`${emoji} RECOVERY: ${r.recovery_score}%`);
    console.log(`   HRV: ${r.hrv_rmssd_milli?.toFixed(1)} ms`);
    console.log(`   Resting HR: ${r.resting_heart_rate} bpm`);
    console.log(`   SpO2: ${r.spo2_percentage?.toFixed(1)}%`);
    console.log('');
  }

  // Sleep
  if (sleep?.score) {
    const s = sleep.score;
    const stages = s.stage_summary;
    const totalSleep = stages.total_in_bed_time_milli - stages.total_awake_time_milli;
    console.log(`😴 SLEEP: ${formatDuration(totalSleep)}`);
    console.log(`   Performance: ${s.sleep_performance_percentage}%`);
    console.log(`   REM: ${formatDuration(stages.total_rem_sleep_time_milli)}`);
    console.log(`   Deep: ${formatDuration(stages.total_slow_wave_sleep_time_milli)}`);
    console.log(`   Efficiency: ${s.sleep_efficiency_percentage?.toFixed(1)}%`);
    console.log('');
  }

  // Strain
  if (cycle?.score) {
    const c = cycle.score;
    console.log(`🔥 STRAIN: ${c.strain?.toFixed(1)}`);
    console.log(`   Calories: ${Math.round(c.kilojoule / 4.184)} kcal`);
    console.log(`   Avg HR: ${c.average_heart_rate} bpm`);
    console.log(`   Max HR: ${c.max_heart_rate} bpm`);
  }

  console.log('');
  console.log('─'.repeat(42));

  return { recovery, sleep, cycle };
}

export { getSummary };

// Run if called directly
if (import.meta.url === `file://${process.argv[1]}`) {
  const isJson = process.argv.includes('--json');
  const isJsonl = process.argv.includes('--jsonl');

  try {
    const result = await getSummary({ json: isJson || isJsonl });
    if (isJson) process.stdout.write(JSON.stringify(result));
    if (isJsonl) process.stdout.write(JSON.stringify(result) + '\n');
  } catch (err) {
    console.error(`❌ ${err.message}`);
    process.exit(1);
  }
}
```

### src/today.js

```javascript
/**
 * WHOOP "Today" Snapshot (prompt-friendly)
 *
 * Includes: recovery, sleep, strain (cycle), last workout.
 */

import { getAccessToken } from './auth.js';

const WHOOP_API = 'https://api.prod.whoop.com/developer/v2';

function fmtMins(mins) {
  const h = Math.floor(mins / 60);
  const m = mins % 60;
  return h > 0 ? `${h}h ${m}m` : `${m}m`;
}

function durationMinutes(start, end) {
  if (!start || !end) return null;
  const ms = new Date(end) - new Date(start);
  if (!Number.isFinite(ms) || ms < 0) return null;
  return Math.round(ms / 60000);
}

async function getToday(opts = {}) {
  const accessToken = await getAccessToken();
  const headers = { Authorization: `Bearer ${accessToken}` };

  const [recoveryRes, sleepRes, cycleRes, workoutRes] = await Promise.all([
    fetch(`${WHOOP_API}/recovery?limit=1`, { headers }),
    fetch(`${WHOOP_API}/activity/sleep?limit=1`, { headers }),
    fetch(`${WHOOP_API}/cycle?limit=1`, { headers }),
    fetch(`${WHOOP_API}/activity/workout?limit=1`, { headers })
  ]);

  for (const [name, res] of [
    ['recovery', recoveryRes],
    ['sleep', sleepRes],
    ['cycle', cycleRes],
    ['workout', workoutRes]
  ]) {
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`API error ${res.status} (${name}): ${text}`);
    }
  }

  const recovery = (await recoveryRes.json()).records?.[0] ?? null;
  const sleep = (await sleepRes.json()).records?.[0] ?? null;
  const cycle = (await cycleRes.json()).records?.[0] ?? null;
  const workout = (await workoutRes.json()).records?.[0] ?? null;

  const out = { recovery, sleep, cycle, workout };
  if (opts.json) return out;

  const lines = [];
  if (recovery?.score) {
    lines.push(`Recovery: ${recovery.score.recovery_score}% (HRV ${recovery.score.hrv_rmssd_milli?.toFixed(1)} ms, RHR ${recovery.score.resting_heart_rate} bpm)`);
  }
  if (sleep?.score?.stage_summary) {
    const st = sleep.score.stage_summary;
    const asleepMin = Math.round(((st.total_in_bed_time_milli || 0) - (st.total_awake_time_milli || 0)) / 60000);
    lines.push(`Sleep: ${fmtMins(asleepMin)} (Perf ${sleep.score.sleep_performance_percentage}%, Eff ${sleep.score.sleep_efficiency_percentage?.toFixed(1)}%)`);
  }
  if (cycle?.score) {
    lines.push(`Strain: ${cycle.score.strain?.toFixed(1)} (AvgHR ${cycle.score.average_heart_rate} / MaxHR ${cycle.score.max_heart_rate})`);
  }
  if (workout) {
    const mins = durationMinutes(workout.start, workout.end);
    const wStrain = workout.score?.strain;
    const name = workout.sport_name || `sport_id:${workout.sport_id ?? 'unknown'}`;
    lines.push(`Last workout: ${name} (${mins != null ? fmtMins(mins) : 'duration N/A'}, Strain ${wStrain != null ? wStrain.toFixed(1) : 'N/A'})`);
  }

  console.log(lines.join('\n'));
  return out;
}

export { getToday };

if (import.meta.url === `file://${process.argv[1]}`) {
  const isJson = process.argv.includes('--json');
  try {
    const result = await getToday({ json: isJson });
    if (isJson) process.stdout.write(JSON.stringify(result));
  } catch (err) {
    console.error(`❌ ${err.message}`);
    process.exit(1);
  }
}

```

### src/verify.js

```javascript
/**
 * WHOOP Skill Verification
 *
 * - Checks that the token works against the WHOOP API
 * - Optionally forces a refresh (useful to confirm refresh_token works)
 */

import fs from 'fs';
import path from 'path';
import { getAccessToken, refreshAccessToken } from './auth.js';

const DATA_DIR = process.env.WHOOP_DATA_DIR || path.join(process.env.HOME, '.clawdbot', 'whoop');
const TOKEN_PATH = process.env.WHOOP_TOKEN_PATH || path.join(DATA_DIR, 'token.json');
const WHOOP_API = 'https://api.prod.whoop.com/developer/v2';

async function verify(opts = {}) {
  if (!fs.existsSync(TOKEN_PATH)) {
    throw new Error(`Missing token file: ${TOKEN_PATH}`);
  }

  if (opts.refresh) {
    await refreshAccessToken();
  }

  const accessToken = await getAccessToken();
  const r = await fetch(`${WHOOP_API}/user/profile/basic`, {
    headers: { Authorization: `Bearer ${accessToken}` }
  });

  const text = await r.text();
  if (!r.ok) {
    throw new Error(`WHOOP API verify failed ${r.status}: ${text}`);
  }

  const profile = JSON.parse(text);
  const token = JSON.parse(fs.readFileSync(TOKEN_PATH, 'utf8'));

  return {
    ok: true,
    profile,
    token_meta: {
      obtained_at: token.obtained_at,
      expires_in: token.expires_in,
      scope: token.scope,
      redirect_uri: token.redirect_uri
    }
  };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const isJson = process.argv.includes('--json');
  const forceRefresh = process.argv.includes('--refresh');

  try {
    const result = await verify({ json: isJson, refresh: forceRefresh });
    if (isJson) {
      process.stdout.write(JSON.stringify(result));
    } else {
      console.log('✅ WHOOP verify OK');
      console.log(`   User: ${result.profile.first_name} ${result.profile.last_name} (${result.profile.email})`);
      console.log(`   Scopes: ${result.token_meta.scope}`);
    }
  } catch (err) {
    console.error(`❌ ${err.message}`);
    process.exit(1);
  }
}

```

### src/workouts.js

```javascript
/**
 * Get WHOOP Workout Data (v2 API)
 */

import { getAccessToken } from './auth.js';

const WHOOP_API = 'https://api.prod.whoop.com/developer/v2';

function formatDuration(ms) {
  const mins = Math.floor(ms / 60000);
  const hours = Math.floor(mins / 60);
  const remainMins = mins % 60;
  return hours > 0 ? `${hours}h ${remainMins}m` : `${mins}m`;
}

function parseSince(s) {
  const m = String(s || '').trim().match(/^(\d+)([dh])$/i);
  if (!m) return null;
  const n = Number(m[1]);
  const unit = m[2].toLowerCase();
  const ms = unit === 'd' ? n * 86400_000 : n * 3600_000;
  return new Date(Date.now() - ms).toISOString();
}

async function getWorkouts(limit = 5, opts = {}) {
  const accessToken = await getAccessToken();

  const params = new URLSearchParams({ limit: String(limit) });
  if (opts.start) params.set('start', opts.start);
  if (opts.end) params.set('end', opts.end);

  const response = await fetch(`${WHOOP_API}/activity/workout?${params}`, {
    headers: { 'Authorization': `Bearer ${accessToken}` }
  });

  if (!response.ok) {
    const text = await response.text();
    throw new Error(`API error ${response.status}: ${text}`);
  }

  const data = await response.json();
  const records = data.records || [];

  if (opts.json || opts.jsonl) {
    return records;
  }

  if (records.length > 0) {
    console.log('🏋️ WHOOP Workouts');
    console.log('─'.repeat(40));

    records.forEach((workout) => {
      const score = workout.score;
      const date = new Date(workout.start).toLocaleDateString();
      const duration = new Date(workout.end) - new Date(workout.start);

      console.log(`\n[${date}] ${workout.sport_id || 'Workout'}`);
      console.log(`  Duration: ${formatDuration(duration)}`);
      console.log(`  Strain: ${score?.strain?.toFixed(1) || 'N/A'}`);
      console.log(`  Calories: ${Math.round((score?.kilojoule || 0) / 4.184)} kcal`);
      console.log(`  Avg HR: ${score?.average_heart_rate || 'N/A'} bpm`);
      console.log(`  Max HR: ${score?.max_heart_rate || 'N/A'} bpm`);
    });

    return records;
  } else {
    console.log('No workout data found');
    return [];
  }
}

export { getWorkouts };

// Run if called directly
if (import.meta.url === `file://${process.argv[1]}`) {
  const isJson = process.argv.includes('--json');
  const isJsonl = process.argv.includes('--jsonl');
  const limitIdx = process.argv.findIndex(a => a === '--limit');
  const limit = limitIdx !== -1 ? Number(process.argv[limitIdx + 1]) : 5;

  try {
    const startIdx = process.argv.findIndex(a => a === '--start');
    const endIdx = process.argv.findIndex(a => a === '--end');
    const daysIdx = process.argv.findIndex(a => a === '--days');
    const sinceIdx = process.argv.findIndex(a => a === '--since');

    const start = startIdx !== -1 ? String(process.argv[startIdx + 1] || '').trim() : null;
    const end = endIdx !== -1 ? String(process.argv[endIdx + 1] || '').trim() : null;
    const days = daysIdx !== -1 ? Number(process.argv[daysIdx + 1]) : null;
    const since = sinceIdx !== -1 ? String(process.argv[sinceIdx + 1] || '').trim() : null;

    const computedStart = start || (Number.isFinite(days) ? new Date(Date.now() - days * 86400_000).toISOString() : null) || parseSince(since);

    const records = await getWorkouts(limit, { json: isJson, jsonl: isJsonl, start: computedStart, end: end || null });
    if (isJson) process.stdout.write(JSON.stringify(records));
    if (isJsonl) {
      for (const rec of records) process.stdout.write(JSON.stringify(rec) + '\n');
    }
  } catch (err) {
    console.error(`❌ ${err.message}`);
    process.exit(1);
  }
}
```

### token.example.json

```json
{
  "access_token": "PASTE_ACCESS_TOKEN",
  "refresh_token": "PASTE_REFRESH_TOKEN",
  "expires_in": 3600,
  "scope": "offline read:profile",
  "token_type": "bearer",
  "redirect_uri": "http://localhost:3000/callback",
  "obtained_at": 1700000000000
}
```

