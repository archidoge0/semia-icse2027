---
name: m365-mailbox
description: MS365 / Microsoft365 mailbox automation via Microsoft Graph for Microsoft 365 (M365) Business (work/school, Exchange Online) and M365 Home/Consumer (hotmail.com, outlook.com, live.com). Use when listing unread emails, searching mail, reading messages, creating drafts, editing drafts, sending email, replying, forwarding, and troubleshooting Graph/MSAL device-code authentication for mailbox access. Related keywords: Outlook, Exchange Online, IMAP alternative, OneDrive, SharePoint, Teams (via Microsoft Graph), mail, inbox. Privacy note: no third-party API key required; authentication uses your own Microsoft login (device code) and tokens are stored locally per profile. **Token cost:** ~800-2k tokens per use (skill body ~3-4k tokens, Graph calls + parsing).
---

# M365 Mailbox (Microsoft Graph)

## Installation / runtime requirements

- Requires **Node.js** (scripts are Node ESM).
- This skill declares its npm dependency in `package.json`.
- After installing/updating the skill, install deps:

```bash
cd skills/m365-mailbox
npm install
```

## Security / boundaries

- Never commit or share token caches.
- Default secret location (per machine): `~/.openclaw/secrets/m365-mailbox/`

## Setup philosophy (permission-aware)

During setup, the user chooses:

1) **What Graph permissions to request** (minimal vs broad)
2) **What OpenClaw is allowed to do autonomously** vs what must ask for confirmation

Two modes:

- **Minimal-consent mode (more secure):** request only the scopes required for the chosen feature set.
- **Broad-consent mode (more flexible):** request a superset of scopes, but enforce an **autonomy policy** locally.

## Quick start

### 0) First question: connect **M365 Business** or **M365 Home/Consumer**?

- **Home/Consumer** = `hotmail.com`, `outlook.com`, `live.com`
- **Business** = Work/School account (Exchange Online)

### 1) Privacy / keys
- **No third-party API key required.**
- Auth is done via **your own Microsoft login** (device code flow).
- Tokens are stored **locally per profile** on the OpenClaw machine.

### 2) One-command setup (interactive)

```bash
node skills/m365-mailbox/scripts/setup.mjs --profile home --tenant consumers --email you@outlook.com --clientId <YOUR_APP_CLIENT_ID> --tz Europe/Vienna
node skills/m365-mailbox/scripts/setup.mjs --profile business --tenant organizations --email you@company.com --clientId <IT_PROVIDED_CLIENT_ID> --tz Europe/Vienna
```

### 3) Use (examples)

```bash
node skills/m365-mailbox/scripts/list-unread.mjs --profile home --top 20
node skills/m365-mailbox/scripts/search.mjs --profile home --query "invoice" --top 20
node skills/m365-mailbox/scripts/get-message.mjs --profile home --id <MSG_ID>
node skills/m365-mailbox/scripts/create-draft.mjs --profile home --to you@example.com --subject "Hi" --body "..."
node skills/m365-mailbox/scripts/send-draft.mjs --profile home --id <DRAFT_ID>
```

## Business note (users without IT admin rights)

Many tenants block:
- creating app registrations as a normal user
- user consent to new apps
- `Mail.Send` or `Mail.ReadWrite` without admin consent

In that case this skill can still work for Business accounts, but only if your **IT/SysAdmin** provides a `clientId` for an app registration configured with:
- Delegated Microsoft Graph permissions (depending on your chosen feature set): `Mail.Read`, `Mail.ReadWrite`, `Mail.Send`, (optional) `offline_access`
- **Public client flows enabled** (Device Code)
- (Often required) **Admin consent granted**

If you don’t get such a `clientId`/consent from IT, you can still use the skill with a **Consumer** account.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tradmangh",
  "slug": "m365-mailbox",
  "displayName": "M365 Mailbox (Graph)",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771456468068,
    "commit": "https://github.com/openclaw/skills/commit/67c119da5b36001f555a8f5608ba00da4fd9b917"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "m365-mailbox",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "description": "OpenClaw skill: Microsoft Graph mailbox automation (M365 business + consumer).",
  "dependencies": {
    "@azure/msal-node": "^5.0.4"
  }
}
```

### scripts/_graph.mjs

```
import fs from 'node:fs';
import { PublicClientApplication } from '@azure/msal-node';
import { profilePaths, readJson } from './_lib.mjs';

export async function getAccessToken(profile, scopes) {
  const { cfgPath, cachePath } = profilePaths(profile);
  if (!fs.existsSync(cfgPath)) throw new Error(`Missing profile config: ${cfgPath} (run setup.mjs)`);
  if (!fs.existsSync(cachePath)) throw new Error(`Missing token cache: ${cachePath} (run setup.mjs)`);

  const cfg = readJson(cfgPath);
  const cacheText = fs.readFileSync(cachePath, 'utf8');

  // Fallback: raw OAuth token JSON
  try {
    const raw = JSON.parse(cacheText);
    if (raw && typeof raw === 'object' && raw.access_token) return raw.access_token;
  } catch {}

  let cache = cacheText;
  const pca = new PublicClientApplication({
    auth: {
      clientId: cfg.clientId,
      authority: `https://login.microsoftonline.com/${cfg.tenant}`,
    },
    cache: {
      cachePlugin: {
        beforeCacheAccess: async (ctx) => ctx.tokenCache.deserialize(cache),
        afterCacheAccess: async (ctx) => {
          if (ctx.cacheHasChanged) {
            cache = ctx.tokenCache.serialize();
            fs.writeFileSync(cachePath, cache, 'utf8');
          }
        },
      },
    },
  });

  const accounts = await pca.getTokenCache().getAllAccounts();
  if (!accounts.length) throw new Error(`No accounts in token cache for profile ${profile} (re-run setup.mjs)`);

  const res = await pca.acquireTokenSilent({ account: accounts[0], scopes });
  return res.accessToken;
}

export async function graphFetch(url, { method = 'GET', headers = {}, body, token } = {}) {
  const res = await fetch(url, {
    method,
    headers: {
      ...headers,
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
    },
    body,
  });

  const text = await res.text();
  let data;
  try {
    data = text ? JSON.parse(text) : null;
  } catch {
    data = text;
  }

  if (!res.ok) {
    const msg = typeof data === 'object' ? JSON.stringify(data) : String(data);
    throw new Error(`Graph error ${res.status}: ${msg.slice(0, 800)}`);
  }

  return data;
}
```

### scripts/_lib.mjs

```
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';

export function secretsDir() {
  return path.join(os.homedir(), '.openclaw', 'secrets', 'm365-mailbox');
}

export function ensureSecretsDir() {
  const dir = secretsDir();
  fs.mkdirSync(dir, { recursive: true });
  return dir;
}

export function profilePaths(profile) {
  const dir = ensureSecretsDir();
  return {
    cfgPath: path.join(dir, `${profile}.json`),
    cachePath: path.join(dir, `${profile}-token-cache.json`),
  };
}

export function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

export function writeJson(p, obj) {
  fs.writeFileSync(p, JSON.stringify(obj, null, 2) + '\n', 'utf8');
}

export function mustGetArg(name) {
  const idx = process.argv.indexOf(`--${name}`);
  if (idx === -1 || !process.argv[idx + 1]) throw new Error(`Missing --${name}`);
  return process.argv[idx + 1];
}

export function getArg(name, def = undefined) {
  const idx = process.argv.indexOf(`--${name}`);
  if (idx === -1) return def;
  return process.argv[idx + 1] ?? def;
}

export function hasFlag(name) {
  return process.argv.includes(`--${name}`);
}

export function tzPreferHeader(tz) {
  return tz ? { Prefer: `outlook.timezone=\"${tz}\"` } : {};
}

export function csv(x) {
  if (!x) return [];
  return String(x)
    .split(',')
    .map(s => s.trim())
    .filter(Boolean);
}
```

### scripts/_policy.mjs

```
import fs from 'node:fs';
import { profilePaths, readJson } from './_lib.mjs';

// Actions
// - read: list/search/get message
// - draft: create/update draft
// - send: send mail / reply / forward

export function loadPolicy(profile) {
  const { cfgPath } = profilePaths(profile);
  const cfg = readJson(cfgPath);
  const policy = cfg.policy || { allow: ['read'], requireConfirm: ['send'] };
  return { cfg, policy };
}

export function assertAllowed(profile, action) {
  const { policy } = loadPolicy(profile);
  const allow = new Set(policy.allow || []);
  if (!allow.has(action)) {
    throw new Error(`Policy blocks action="${action}" for profile=${profile}. Update profile policy or re-run setup.`);
  }
}

export function needsConfirm(profile, action) {
  const { policy } = loadPolicy(profile);
  const req = new Set(policy.requireConfirm || []);
  return req.has(action);
}

export function writePolicy(profile, patch) {
  const { cfgPath } = profilePaths(profile);
  const cfg = readJson(cfgPath);
  cfg.policy = { ...(cfg.policy || {}), ...patch };
  fs.writeFileSync(cfgPath, JSON.stringify(cfg, null, 2) + '\n', 'utf8');
}
```

### scripts/create-draft.mjs

```
#!/usr/bin/env node
import { getArg, mustGetArg } from './_lib.mjs';
import { getAccessToken, graphFetch } from './_graph.mjs';
import { assertAllowed } from './_policy.mjs';

const profile = mustGetArg('profile');
const mailbox = getArg('mailbox', null);
const to = mustGetArg('to');
const subject = mustGetArg('subject');
const body = getArg('body', '');

assertAllowed(profile, 'draft');

const token = await getAccessToken(profile, ['Mail.ReadWrite']);
const base = mailbox
  ? `https://graph.microsoft.com/v1.0/users/${encodeURIComponent(mailbox)}`
  : 'https://graph.microsoft.com/v1.0/me';

const url = `${base}/messages`;
const payload = {
  subject,
  toRecipients: [{ emailAddress: { address: to } }],
  body: { contentType: 'Text', content: body },
};
const created = await graphFetch(url, {
  method: 'POST',
  token,
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(payload),
});
console.log(`OK: draft id=${created.id}`);
```

### scripts/get-message.mjs

```
#!/usr/bin/env node
import { getArg, mustGetArg } from './_lib.mjs';
import { getAccessToken, graphFetch } from './_graph.mjs';
import { assertAllowed } from './_policy.mjs';

const profile = mustGetArg('profile');
const mailbox = getArg('mailbox', null);
const id = mustGetArg('id');

assertAllowed(profile, 'read');

const token = await getAccessToken(profile, ['Mail.Read']);
const base = mailbox
  ? `https://graph.microsoft.com/v1.0/users/${encodeURIComponent(mailbox)}`
  : 'https://graph.microsoft.com/v1.0/me';

const url = `${base}/messages/${encodeURIComponent(id)}?$select=subject,from,toRecipients,ccRecipients,receivedDateTime,bodyPreview,isRead`;
const m = await graphFetch(url, { token });

console.log(`subject: ${m.subject}`);
console.log(`from: ${m.from?.emailAddress?.address || ''}`);
console.log(`received: ${m.receivedDateTime}`);
console.log(`isRead: ${m.isRead}`);
console.log(`preview: ${m.bodyPreview}`);
```

### scripts/list-unread.mjs

```
#!/usr/bin/env node
import { getArg, mustGetArg } from './_lib.mjs';
import { getAccessToken, graphFetch } from './_graph.mjs';
import { assertAllowed } from './_policy.mjs';

const profile = mustGetArg('profile');
const mailbox = getArg('mailbox', null); // email address of shared mailbox (optional)
const top = Number(getArg('top', '20'));

assertAllowed(profile, 'read');

const token = await getAccessToken(profile, ['Mail.Read']);
const qs = new URLSearchParams({
  '$top': String(top),
  '$select': 'id,subject,from,receivedDateTime,isRead',
  '$orderby': 'receivedDateTime desc',
  '$filter': 'isRead eq false',
});

// Use /users/{mailbox}/... for shared mailboxes, /me/ for primary
const base = mailbox
  ? `https://graph.microsoft.com/v1.0/users/${encodeURIComponent(mailbox)}`
  : 'https://graph.microsoft.com/v1.0/me';

const url = `${base}/mailFolders/Inbox/messages?${qs.toString()}`;
const data = await graphFetch(url, { token });

for (const m of data.value || []) {
  const from = m.from?.emailAddress?.address || '';
  console.log(`${m.receivedDateTime} | ${from} | ${m.subject} | id=${m.id}`);
}
```

### scripts/search.mjs

```
#!/usr/bin/env node
import { getArg, mustGetArg } from './_lib.mjs';
import { getAccessToken, graphFetch } from './_graph.mjs';
import { assertAllowed } from './_policy.mjs';

const profile = mustGetArg('profile');
const mailbox = getArg('mailbox', null);
const query = mustGetArg('query');
const top = Number(getArg('top', '20'));

assertAllowed(profile, 'read');

const token = await getAccessToken(profile, ['Mail.Read']);
const base = mailbox
  ? `https://graph.microsoft.com/v1.0/users/${encodeURIComponent(mailbox)}`
  : 'https://graph.microsoft.com/v1.0/me';

const url = `${base}/messages?$top=${top}&$select=id,subject,from,receivedDateTime,isRead`;
const data = await graphFetch(url, {
  token,
  headers: { 'ConsistencyLevel': 'eventual' },
});

const q = query.toLowerCase();
const hits = (data.value || []).filter(m => (m.subject || '').toLowerCase().includes(q));
for (const m of hits) {
  const from = m.from?.emailAddress?.address || '';
  console.log(`${m.receivedDateTime} | ${from} | ${m.subject} | id=${m.id}`);
}
if (!hits.length) process.exitCode = 2;
```

### scripts/send-draft.mjs

```
#!/usr/bin/env node
import { getArg, mustGetArg } from './_lib.mjs';
import { getAccessToken, graphFetch } from './_graph.mjs';
import { assertAllowed, needsConfirm } from './_policy.mjs';

const profile = mustGetArg('profile');
const mailbox = getArg('mailbox', null);
const id = mustGetArg('id');

assertAllowed(profile, 'send');
if (needsConfirm(profile, 'send')) {
  throw new Error('Policy requires confirmation for send. Update profile policy if you want autonomous sending.');
}

const token = await getAccessToken(profile, ['Mail.Send']);
const base = mailbox
  ? `https://graph.microsoft.com/v1.0/users/${encodeURIComponent(mailbox)}`
  : 'https://graph.microsoft.com/v1.0/me';

const url = `${base}/messages/${encodeURIComponent(id)}/send`;
await graphFetch(url, { method: 'POST', token });
console.log('OK: sent');
```

### scripts/setup.mjs

```
#!/usr/bin/env node
import fs from 'node:fs';
import readline from 'node:readline/promises';
import { stdin as input, stdout as output } from 'node:process';
import { PublicClientApplication } from '@azure/msal-node';
import { ensureSecretsDir, profilePaths, writeJson, getArg, mustGetArg, csv } from './_lib.mjs';

// Permission bundles
const bundles = {
  read: { allow: ['read'], scopes: ['Mail.Read'] },
  draft: { allow: ['read', 'draft'], scopes: ['Mail.ReadWrite'] },
  send: { allow: ['read', 'draft', 'send'], scopes: ['Mail.ReadWrite', 'Mail.Send'] },
  full: { allow: ['read', 'draft', 'send'], scopes: ['Mail.ReadWrite', 'Mail.Send'] },
};

function uniq(arr) {
  return [...new Set(arr)];
}

async function promptIfMissing(value, question) {
  if (value) return value;
  const rl = readline.createInterface({ input, output });
  const ans = (await rl.question(question)).trim();
  rl.close();
  return ans;
}

const profile = mustGetArg('profile');
let tenant = getArg('tenant', 'organizations'); // organizations|consumers|common|<tenantId>
let email = getArg('email', undefined);
let clientId = getArg('clientId', undefined);
const tz = getArg('tz', 'Europe/Vienna');

// User choice: minimal vs broad
// --consent minimal|broad
let consent = getArg('consent', undefined);
// User choice: allowed capabilities (read,draft,send)
let allowCsv = getArg('allow', undefined); // e.g. read,draft,send
let bundle = getArg('bundle', undefined); // read|draft|send|full
const offline = process.argv.includes('--offline');

clientId = await promptIfMissing(clientId, 'App (client) ID: ');
tenant = await promptIfMissing(tenant, 'Tenant (organizations|consumers|common or tenantId): ');

if (!consent) {
  consent = (await promptIfMissing(undefined, 'Consent mode (minimal|broad) [minimal]: ')) || 'minimal';
}

let allow;
let baseScopes;

if (bundle) {
  const b = bundles[bundle];
  if (!b) throw new Error(`Unknown --bundle ${bundle}`);
  allow = b.allow;
  baseScopes = b.scopes;
} else {
  if (!allowCsv) {
    allowCsv = (await promptIfMissing(undefined, 'Allow OpenClaw to do (comma list: read,draft,send) [read]: ')) || 'read';
  }
  allow = csv(allowCsv);
  if (allow.includes('send') || allow.includes('draft')) {
    baseScopes = allow.includes('send') ? ['Mail.ReadWrite', 'Mail.Send'] : ['Mail.ReadWrite'];
  } else {
    baseScopes = ['Mail.Read'];
  }
}

// Consent scopes decision
const requestedScopes = consent === 'broad'
  ? ['Mail.Read', 'Mail.ReadWrite', 'Mail.Send']  // broad = all permissions to avoid scope mismatches
  : baseScopes;

const scopes = uniq([
  ...requestedScopes,
  ...(offline ? ['offline_access'] : []),
  'openid',
  'profile',
  'email',
]);

ensureSecretsDir();
const { cfgPath, cachePath } = profilePaths(profile);
let cache = fs.existsSync(cachePath) ? fs.readFileSync(cachePath, 'utf8') : '';

const pca = new PublicClientApplication({
  auth: {
    clientId,
    authority: `https://login.microsoftonline.com/${tenant}`,
  },
  cache: {
    cachePlugin: {
      beforeCacheAccess: async (ctx) => {
        if (cache) ctx.tokenCache.deserialize(cache);
      },
      afterCacheAccess: async (ctx) => {
        if (ctx.cacheHasChanged) {
          cache = ctx.tokenCache.serialize();
          fs.writeFileSync(cachePath, cache, 'utf8');
        }
      },
    },
  },
});

await pca.acquireTokenByDeviceCode({
  scopes,
  deviceCodeCallback: (resp) => {
    const uri = resp.verificationUri || resp.verification_uri || 'https://microsoft.com/devicelogin';
    const code = resp.userCode || resp.user_code;
    console.log(`Open ${uri} and enter code: ${code}`);
  },
});

writeJson(cfgPath, {
  clientId,
  tenant,
  email,
  tz,
  consentMode: consent,
  requestedScopes,
  offlineAccess: offline,
  policy: {
    allow: uniq(allow),
    // Default safety: ask for confirmation for any write-like action.
    // (read is autonomous; draft/send require explicit confirmation by default)
    requireConfirm: uniq([
      ...(uniq(allow).includes('draft') ? ['draft'] : []),
      ...(uniq(allow).includes('send') ? ['send'] : []),
    ]),
  },
  createdAt: new Date().toISOString(),
});

console.log(`OK: profile=${profile} consent=${consent} allow=${uniq(allow).join(',')}`);
```

