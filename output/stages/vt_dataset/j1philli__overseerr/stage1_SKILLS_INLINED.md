---
name: overseerr
description: Request movies/TV and monitor request status via the Overseerr API (stable Overseerr, not the beta Seerr rewrite).
homepage: https://overseerr.dev/
metadata: {"clawdbot":{"emoji":"🍿","requires":{"bins":["node"],"env":["OVERSEERR_URL","OVERSEERR_API_KEY"]},"primaryEnv":"OVERSEERR_API_KEY"}}
---

# Overseerr

Interact with a local/self-hosted Overseerr instance (search + request + status).

Note: This skill targets **Overseerr** (the current stable project), not the newer "Seerr" rewrite that is in beta.

## Setup

Set env vars (recommended via your Clawdbot config):

- `OVERSEERR_URL` (example: `http://localhost:5055`)
- `OVERSEERR_API_KEY` (Settings → General → API Key)

## Search

```bash
node {baseDir}/scripts/search.mjs "the matrix"
node {baseDir}/scripts/search.mjs "bluey" --type tv
node {baseDir}/scripts/search.mjs "dune" --limit 5
```

## Request

```bash
# movie
node {baseDir}/scripts/request.mjs "Dune" --type movie

# tv (optionally all seasons, default)
node {baseDir}/scripts/request.mjs "Bluey" --type tv --seasons all

# request specific seasons
node {baseDir}/scripts/request.mjs "Severance" --type tv --seasons 1,2

# 4K request
node {baseDir}/scripts/request.mjs "Oppenheimer" --type movie --is4k
```

## Status

```bash
node {baseDir}/scripts/requests.mjs --filter pending
node {baseDir}/scripts/requests.mjs --filter processing --limit 20
node {baseDir}/scripts/request-by-id.mjs 123
```

## Monitor (polling)

```bash
node {baseDir}/scripts/monitor.mjs --interval 30 --filter pending
```

Notes:
- This skill uses `X-Api-Key` auth.
- Overseerr can also push updates via webhooks; polling is a simple baseline.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "j1philli",
  "slug": "overseerr",
  "displayName": "Overseerr",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1768329253945,
    "commit": "https://github.com/clawdbot/skills/commit/6a10d595f7690d9556863db02e95fbea0cf88547"
  },
  "history": []
}
```

### scripts/lib.mjs

```
function requiredEnv(name) {
  const value = process.env[name];
  if (!value) throw new Error(`Missing required env var: ${name}`);
  return value;
}

export function getConfig() {
  const baseUrl = requiredEnv('OVERSEERR_URL').replace(/\/$/, '');
  const apiKey = requiredEnv('OVERSEERR_API_KEY');
  return { baseUrl, apiKey };
}

let cachedCsrf = null;

async function getCsrfContext({ baseUrl, apiKey }) {
  if (cachedCsrf) return cachedCsrf;

  const settingsUrl = new URL(`${baseUrl}/api/v1/settings/main`);
  const settingsRes = await fetch(settingsUrl, {
    headers: { 'X-Api-Key': apiKey, Accept: 'application/json' },
  });
  const settingsText = await settingsRes.text();
  const settings = settingsText ? JSON.parse(settingsText) : {};

  const enabled = Boolean(settings?.csrfProtection);
  if (!enabled) {
    cachedCsrf = { enabled: false };
    return cachedCsrf;
  }

  const meUrl = new URL(`${baseUrl}/api/v1/auth/me`);
  const meRes = await fetch(meUrl, {
    headers: { 'X-Api-Key': apiKey, Accept: 'application/json' },
  });

  const setCookies = meRes.headers.getSetCookie ? meRes.headers.getSetCookie() : [];
  const cookieHeader = setCookies.map((c) => c.split(';')[0]).join('; ');
  const xsrfCookie = setCookies.find((c) => c.startsWith('XSRF-TOKEN='));
  const xsrfToken = xsrfCookie ? xsrfCookie.split(';')[0].slice('XSRF-TOKEN='.length) : undefined;

  cachedCsrf = { enabled: true, cookieHeader, xsrfToken };
  return cachedCsrf;
}

export async function overseerrFetch(path, { method = 'GET', query, body } = {}) {
  const { baseUrl, apiKey } = getConfig();

  const url = new URL(`${baseUrl}/api/v1${path}`);
  if (query) {
    for (const [key, value] of Object.entries(query)) {
      if (value === undefined || value === null) continue;
      url.searchParams.set(key, String(value));
    }
    // Overseerr's backend validation expects strict URL encoding; URLSearchParams encodes spaces as '+',
    // which the API rejects. Normalize '+' to '%20'.
    url.search = url.search.replace(/\+/g, '%20');
  }

  const headers = {
    'X-Api-Key': apiKey,
    Accept: 'application/json',
  };

  const isMutation = method !== 'GET' && method !== 'HEAD';
  if (isMutation) {
    const csrf = await getCsrfContext({ baseUrl, apiKey });
    if (csrf.enabled) {
      if (csrf.cookieHeader) headers.Cookie = csrf.cookieHeader;
      if (csrf.xsrfToken) {
        headers['X-CSRF-Token'] = csrf.xsrfToken;
        headers['X-XSRF-TOKEN'] = csrf.xsrfToken;
      }
    }
  }

  let payload;
  if (body !== undefined) {
    headers['Content-Type'] = 'application/json';
    payload = JSON.stringify(body);
  }

  const res = await fetch(url, {
    method,
    headers,
    body: payload,
  });

  const text = await res.text();
  let json;
  try {
    json = text ? JSON.parse(text) : null;
  } catch {
    json = { raw: text };
  }

  if (!res.ok) {
    const msg = json?.message || json?.error || `${res.status} ${res.statusText}`;
    const detail = typeof json === 'string' ? json : JSON.stringify(json);
    throw new Error(`Overseerr API error: ${msg} (${res.status})\n${detail}`);
  }

  return json;
}

export function parseArgs(argv) {
  const args = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const token = argv[i];
    if (!token.startsWith('--')) {
      args._.push(token);
      continue;
    }

    const [rawKey, inlineValue] = token.split('=', 2);
    const key = rawKey.slice(2);

    if (inlineValue !== undefined) {
      args[key] = inlineValue;
      continue;
    }

    const next = argv[i + 1];
    if (next === undefined || next.startsWith('--')) {
      args[key] = true;
      continue;
    }

    args[key] = next;
    i++;
  }
  return args;
}

export function toInt(value, { name } = {}) {
  if (value === undefined || value === null) return undefined;
  const num = Number.parseInt(String(value), 10);
  if (!Number.isFinite(num)) throw new Error(`Invalid integer${name ? ` for ${name}` : ''}: ${value}`);
  return num;
}

export function parseCsvInts(value, { name } = {}) {
  if (value === undefined || value === null) return undefined;
  const str = String(value).trim();
  if (!str) return undefined;
  return str.split(',').map((v) => toInt(v.trim(), { name }));
}

export function printJson(data) {
  process.stdout.write(`${JSON.stringify(data, null, 2)}\n`);
}
```

### scripts/monitor.mjs

```
import { overseerrFetch, parseArgs } from './lib.mjs';

function usage() {
  process.stderr.write(
    [
      'Usage:',
      '  node monitor.mjs [--interval SECONDS] [--filter pending|processing|failed|...] [--requestedBy USER_ID] [--limit N]',
      '',
      'Prints a JSON line whenever a request changes status/updatedAt.',
      '',
    ].join('\n')
  );
}

const args = parseArgs(process.argv.slice(2));
if (args.help) {
  usage();
  process.exit(0);
}

const intervalSec = args.interval ? Number.parseInt(String(args.interval), 10) : 30;
const filter = args.filter;
const requestedBy = args.requestedBy ? Number.parseInt(String(args.requestedBy), 10) : undefined;
const take = args.limit ? Number.parseInt(String(args.limit), 10) : 50;

if (!Number.isFinite(intervalSec) || intervalSec <= 0) throw new Error('Invalid --interval');

const seen = new Map();

async function pollOnce() {
  const data = await overseerrFetch('/request', {
    query: {
      take,
      skip: 0,
      filter,
      sort: 'modified',
      requestedBy,
    },
  });

  const results = Array.isArray(data?.results) ? data.results : [];

  for (const r of results) {
    const key = String(r.id);
    const fingerprint = JSON.stringify({
      status: r.status,
      updatedAt: r.updatedAt,
      modifiedAt: r.modifiedAt,
      media: r.media?.id,
    });

    const prev = seen.get(key);
    if (prev !== fingerprint) {
      seen.set(key, fingerprint);
      process.stdout.write(`${JSON.stringify({ event: 'request', id: r.id, status: r.status, updatedAt: r.updatedAt, data: r })}\n`);
    }
  }
}

// eslint-disable-next-line no-constant-condition
while (true) {
  try {
    await pollOnce();
  } catch (err) {
    process.stdout.write(`${JSON.stringify({ event: 'error', message: err?.message || String(err) })}\n`);
  }
  await new Promise((r) => setTimeout(r, intervalSec * 1000));
}
```

### scripts/request-by-id.mjs

```
import { overseerrFetch, parseArgs, printJson } from './lib.mjs';

function usage() {
  process.stderr.write('Usage: node request-by-id.mjs REQUEST_ID\n');
}

const args = parseArgs(process.argv.slice(2));
const requestId = args._[0];
if (!requestId) {
  usage();
  process.exit(2);
}

const data = await overseerrFetch(`/request/${encodeURIComponent(requestId)}`);
printJson(data);
```

### scripts/request.mjs

```
import { overseerrFetch, parseArgs, parseCsvInts, printJson, toInt } from './lib.mjs';

function usage() {
  process.stderr.write(
    [
      'Usage:',
      '  node request.mjs "title" --type movie|tv [--seasons all|1,2] [--is4k] [--serverId N] [--profileId N] [--rootFolder PATH] [--languageProfileId N] [--userId N]',
      '',
      'Notes:',
      '- For TV, default is --seasons all unless you specify a list.',
      '',
    ].join('\n')
  );
}

const args = parseArgs(process.argv.slice(2));
const title = args._.join(' ').trim();
const type = args.type;

if (!title || !type || !['movie', 'tv'].includes(type)) {
  usage();
  process.exit(2);
}

const search = await overseerrFetch('/search', { query: { query: title, page: 1 } });
const candidates = (search?.results || []).filter((r) => r.mediaType === type);
if (candidates.length === 0) {
  throw new Error(`No ${type} results found for query: ${title}`);
}

const chosen = candidates[0];

let seasons;
if (type === 'tv') {
  if (!args.seasons || args.seasons === 'all') seasons = 'all';
  else seasons = parseCsvInts(args.seasons, { name: 'seasons' });
}

const body = {
  mediaType: type,
  mediaId: chosen.id,
  is4k: Boolean(args.is4k),
};

if (seasons !== undefined) body.seasons = seasons;
if (args.tvdbId !== undefined) body.tvdbId = toInt(args.tvdbId, { name: 'tvdbId' });
if (args.serverId !== undefined) body.serverId = toInt(args.serverId, { name: 'serverId' });
if (args.profileId !== undefined) body.profileId = toInt(args.profileId, { name: 'profileId' });
if (args.rootFolder !== undefined) body.rootFolder = String(args.rootFolder);
if (args.languageProfileId !== undefined)
  body.languageProfileId = toInt(args.languageProfileId, { name: 'languageProfileId' });
if (args.userId !== undefined) body.userId = toInt(args.userId, { name: 'userId' });

const created = await overseerrFetch('/request', { method: 'POST', body });

printJson({ requested: { title, type, chosen: { id: chosen.id, name: chosen.name, title: chosen.title } }, body, created });
```

### scripts/requests.mjs

```
import { overseerrFetch, parseArgs, printJson, toInt } from './lib.mjs';

function usage() {
  process.stderr.write(
    [
      'Usage:',
      '  node requests.mjs [--filter all|approved|available|pending|processing|unavailable|failed|deleted|completed] [--limit N] [--skip N] [--sort added|modified] [--requestedBy USER_ID]',
      '',
    ].join('\n')
  );
}

const args = parseArgs(process.argv.slice(2));
if (args.help) {
  usage();
  process.exit(0);
}

const take = args.limit ? toInt(args.limit, { name: 'limit' }) : 20;
const skip = args.skip ? toInt(args.skip, { name: 'skip' }) : 0;

const data = await overseerrFetch('/request', {
  query: {
    take,
    skip,
    filter: args.filter,
    sort: args.sort,
    requestedBy: args.requestedBy ? toInt(args.requestedBy, { name: 'requestedBy' }) : undefined,
  },
});

printJson(data);
```

### scripts/search.mjs

```
import { overseerrFetch, parseArgs, printJson } from './lib.mjs';

function usage() {
  process.stderr.write(
    [
      'Usage:',
      '  node search.mjs "query" [--type movie|tv] [--limit N]',
      '',
      'Examples:',
      '  node search.mjs "dune" --type movie',
      '  node search.mjs "bluey" --type tv --limit 5',
      '',
    ].join('\n')
  );
}

const args = parseArgs(process.argv.slice(2));
const query = args._.join(' ').trim();
if (!query) {
  usage();
  process.exit(2);
}

const type = args.type;
const limit = args.limit ? Number.parseInt(String(args.limit), 10) : 10;

const data = await overseerrFetch('/search', {
  query: { query, page: 1 },
});

let results = Array.isArray(data?.results) ? data.results : [];
if (type) results = results.filter((r) => r.mediaType === type);
results = results.slice(0, limit);

printJson({ query, count: results.length, results });
```

