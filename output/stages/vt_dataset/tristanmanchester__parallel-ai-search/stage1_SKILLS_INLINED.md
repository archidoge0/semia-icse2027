---
name: parallel-ai-search
description: Web search + URL extraction via Parallel Search/Extract APIs. Use for up-to-date research, domain-scoped searching, and extracting LLM-ready excerpts/markdown from URLs.
homepage: https://docs.parallel.ai/search/search-quickstart
metadata: {"openclaw":{"emoji":"🔎","homepage":"https://docs.parallel.ai/","requires":{"bins":["node"],"env":["PARALLEL_API_KEY"]},"primaryEnv":"PARALLEL_API_KEY"}}
---

# Parallel AI Search (OpenClaw skill)

Use this skill to run web research through **Parallel Search** (ranked, LLM-optimised excerpts) and **Parallel Extract** (clean markdown from specific URLs, including JS-heavy pages and PDFs).

The skill ships tiny **Node .mjs** helpers so the agent can call the APIs deterministically via the OpenClaw **exec** tool.

## Quick start

### 1) Provide the API key

Prefer configuring it in `~/.openclaw/openclaw.json` (host runs):

```json5
{
  skills: {
    entries: {
      "parallel-ai-search": {
        enabled: true,
        apiKey: "YOUR_PARALLEL_API_KEY"
      }
    }
  }
}
```

Notes:
- If the agent run is **sandboxed**, the Docker sandbox does **not** inherit host env. Provide the key via `agents.defaults.sandbox.docker.env` (or bake it into the image).
- This skill is gated on `PARALLEL_API_KEY`. If it’s missing, OpenClaw won’t load the skill.

### 2) Run a search

Use **exec** to run:

```bash
node {baseDir}/scripts/parallel-search.mjs \
  --objective "When was the United Nations established? Prefer UN websites." \
  --query "Founding year UN" \
  --query "Year of founding United Nations" \
  --max-results 5 \
  --mode one-shot
```

### 3) Extract content from URLs

```bash
node {baseDir}/scripts/parallel-extract.mjs \
  --url "https://www.un.org/en/about-us/history-of-the-un" \
  --objective "When was the United Nations established?" \
  --excerpts \
  --no-full-content
```

### 4) One command: search → extract top results

```bash
node {baseDir}/scripts/parallel-search-extract.mjs \
  --objective "Find recent research on quantum error correction" \
  --query "quantum error correction 2024" \
  --query "QEC algorithms" \
  --max-results 6 \
  --top 3 \
  --excerpts
```

## When to use

Trigger this skill when the user asks for:
- “Parallel search”, “parallel.ai search”, “Parallel Extract”, “Search API”, “Extract API”
- “web research with Parallel”, “LLM-optimised excerpts”, “source_policy/include_domains”, “after_date”, “fetch_policy”
- “extract clean markdown from URL/PDF”, “crawl a JS-heavy page”, “get fresh web results”

## Default workflow

1. **Search** with an *objective* + a few *search_queries*.
2. **Inspect** titles/URLs/publish dates; choose the best sources.
3. **Extract** the specific pages you actually need (top N URLs).
4. **Answer** using the extracted excerpts/full content.

Use **Search** to discover; use **Extract** to read.

## Best-practice prompting for Parallel

### Objective
Write 1–3 sentences describing:
- the real task context (why you need the info)
- freshness constraints (“prefer 2025+”, “after 2024-01-01”, “use latest docs”)
- preferred sources (“official docs”, “standards bodies”, “GitHub releases”)

### search_queries
Add 3–8 keyword queries that include:
- the specific terms, version numbers, error strings
- common synonyms
- if relevant, date terms (“2025”, “2026”, “Jan 2026”)

### Mode
- Use `mode=one-shot` for single-pass questions (default).
- Use `mode=agentic` for multi-step research loops (shorter, more token-efficient excerpts).

### Source policy
When you need tight control, set `source_policy`:
- `include_domains`: allowlist (max 10)
- `exclude_domains`: denylist (max 10)
- `after_date`: RFC3339 date (`YYYY-MM-DD`) to filter for freshness

## Scripts

All scripts print a JSON response to stdout by default.

### `scripts/parallel-search.mjs`

Calls `POST https://api.parallel.ai/v1beta/search`.

Common flags:
- `--objective "..."`
- `--query "..."` (repeatable)
- `--mode one-shot|agentic`
- `--max-results N` (1–20)
- `--include-domain example.com` (repeatable)
- `--exclude-domain example.com` (repeatable)
- `--after-date YYYY-MM-DD`
- `--excerpt-max-chars N` (per result)
- `--excerpt-max-total-chars N` (across results)
- `--fetch-max-age-seconds N` (force freshness; 0 disables)
- `--request path/to/request.json` (advanced: full request passthrough)
- `--request-json '{"objective":"..."}'` (advanced)

### `scripts/parallel-extract.mjs`

Calls `POST https://api.parallel.ai/v1beta/extract`.

Common flags:
- `--url "https://..."` (repeatable, max 10)
- `--objective "..."`
- `--query "..."` (repeatable)
- `--excerpts` / `--no-excerpts`
- `--full-content` / `--no-full-content`
- `--excerpts-max-chars N` / `--excerpts-max-total-chars N`
- `--full-max-chars N`
- `--fetch-max-age-seconds N` (min 600 when set)
- `--fetch-timeout-seconds N`
- `--disable-cache-fallback`
- `--request path/to/request.json` (advanced)

### `scripts/parallel-search-extract.mjs`

Convenience pipeline:
1) Search
2) Extract the top N URLs from the search results (single Extract call)

Common flags:
- All `parallel-search.mjs` flags
- `--top N` (1–10)
- Extraction toggles: `--excerpts`, `--full-content`, plus the extract excerpt/full settings

## Output handling conventions

When turning API output into a user-facing answer:
- Prefer **official / primary sources** when possible.
- Quote or paraphrase **only** the relevant extracted text.
- Include **URL + publish_date** (when present) for transparency.
- If results disagree, present both and say what each source claims.

## Error handling

Scripts exit with:
- `0` success
- `1` unexpected error (network, JSON parse, etc.)
- `2` invalid arguments
- `3` API error (non-2xx) — response body is printed to stderr when possible

## References

Load these only when needed:
- `references/parallel-api.md` — compact API field/shape reference
- `references/openclaw-config.md` — OpenClaw config + sandbox env notes
- `references/prompting.md` — objective/query templates and research patterns

## [Additional Markdown]

### references/openclaw-config.md

# OpenClaw configuration notes

## Enabling and providing the API key (host runs)

OpenClaw injects per-skill env vars at the start of an agent run, then restores the environment afterwards.

Add this to `~/.openclaw/openclaw.json`:

```json5
{
  skills: {
    entries: {
      "parallel-ai-search": {
        enabled: true,
        apiKey: "YOUR_PARALLEL_API_KEY"
      }
    }
  }
}
```

Notes:
- The key under `entries` defaults to the skill name. Because the name contains hyphens, keep it quoted.
- `apiKey` is a convenience field: this skill declares `primaryEnv: "PARALLEL_API_KEY"`, so OpenClaw will inject it as that env var.

## Sandboxed sessions

If the agent is sandboxed, skill processes run inside Docker and **do not inherit host env**.

You have two options:
- Set the env var in the sandbox config:

```json5
{
  agents: {
    defaults: {
      sandbox: {
        docker: {
          env: {
            PARALLEL_API_KEY: "YOUR_PARALLEL_API_KEY"
          }
        }
      }
    }
  }
}
```

- Or bake the env var into your sandbox image.

## Tooling

The scripts assume:
- `node` is on PATH
- Node is new enough to provide the global `fetch` API (Node 18+)

### references/parallel-api.md

# Parallel Search/Extract API notes

This is a compact field reference for the OpenClaw `parallel-ai-search` skill.

## Auth + headers

- Base URL: `https://api.parallel.ai`
- Auth header: `x-api-key: $PARALLEL_API_KEY`
- Beta header (current): `parallel-beta: search-extract-2025-10-10`

The Node scripts set the beta header automatically (override via `PARALLEL_BETA_HEADER`).

## Endpoints

### Search

`POST /v1beta/search`

Typical request shape:
```json
{
  "objective": "...",
  "search_queries": ["..."],
  "mode": "one-shot",
  "max_results": 10,
  "excerpts": {
    "max_chars_per_result": 10000,
    "max_chars_total": 50000
  },
  "source_policy": {
    "include_domains": ["example.com"],
    "exclude_domains": ["spam.com"],
    "after_date": "2024-01-01"
  },
  "fetch_policy": { "max_age_seconds": 3600 }
}
```

Typical response shape:
```json
{
  "search_id": "search_...",
  "results": [
    {
      "url": "https://...",
      "title": "...",
      "publish_date": "YYYY-MM-DD" | null,
      "excerpts": ["..."]
    }
  ],
  "warnings": [...],
  "usage": [...]
}
```

### Extract

`POST /v1beta/extract`

Limits:
- `urls`: max **10** per request (the script auto-batches if you pass more).

Typical request shape:
```json
{
  "urls": ["https://..."],
  "objective": "...",
  "search_queries": ["..."],
  "excerpts": true,
  "full_content": false,
  "fetch_policy": {
    "max_age_seconds": 86400,
    "timeout_seconds": 60,
    "disable_cache_fallback": false
  }
}
```

Typical response shape:
```json
{
  "extract_id": "extract_...",
  "results": [
    {
      "url": "https://...",
      "title": "...",
      "publish_date": "YYYY-MM-DD" | null,
      "excerpts": ["..."],
      "full_content": "..." 
    }
  ],
  "errors": [...],
  "warnings": [...],
  "usage": [...]
}
```

## Source policy

For domain/date filtering, use `source_policy`:
- `include_domains`: allowlist domains (max 10)
- `exclude_domains`: denylist domains (max 10)
- `after_date`: filter for freshness (`YYYY-MM-DD`)

Recommendation: use apex domains without scheme (`example.com`, not `https://www.example.com/...`). The scripts normalise common forms.

## Fetch policy (freshness)

- Search defaults to indexed/cached content; add `fetch_policy.max_age_seconds` to ask for fresher content.
- Extract is more crawl-like; you can use `fetch_policy` to control recrawl vs cached fallback.

If you have to run many calls in a loop, respect account rate limits.

### references/prompting.md

# Prompting patterns for Parallel Search/Extract

Use these patterns when generating `objective` and `search_queries`.

## Objective templates

### General research

```
Find trustworthy sources that answer: <question>.
Prefer primary/official sources. If possible, include publish dates.
```

### Freshness constrained

```
I need the latest info about: <topic>.
Prefer sources published after <YYYY-MM-DD>.
If there are breaking changes or recent releases, prioritise those.
```

### Domain-scoped

```
Answer: <question>.
Prefer information from: <domain list>.
If multiple docs disagree, report both and explain.
```

## search_queries patterns

- Include the core nouns + synonyms:
  - `auth`, `authentication`, `login` ...
- Include version numbers / dates:
  - `v2`, `2025`, `Jan 2026` ...
- Include exact error strings when debugging:
  - `"EADDRINUSE"`, `"TypeError: ..."`

Example (OpenAI API change):
- `OpenAI responses API migration guide`
- `Chat completions deprecation timeline`
- `OpenAI SDK v4 breaking changes`

## Workflow: fast research loop

1. Search with `max_results=5`.
2. Pick the 2–3 best URLs.
3. Extract those URLs.
4. Answer with citations (URL + date), and quote only what you need.

## Workflow: compare sources

- Use `source_policy.include_domains` to force two competing sources (e.g. `developer.mozilla.org` vs vendor docs).
- Use Extract on both.
- Summarise the differences and recommend the safer/most official guidance.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tristanmanchester",
  "slug": "parallel-ai-search",
  "displayName": "Parallel AI search",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770112760378,
    "commit": "https://github.com/clawdbot/skills/commit/92412a8b2cee92e6d08f7c4b2b504cda0a37bc99"
  },
  "history": []
}
```

### scripts/_lib.mjs

```
// Shared helpers for the Parallel Search/Extract OpenClaw skill.
//
// Design goals:
// - Zero external dependencies
// - Stable CLI + JSON passthrough (future-proof against API changes)
// - Good error messages + deterministic exit codes

import fs from 'node:fs/promises';
import process from 'node:process';

export const DEFAULT_BASE_URL = process.env.PARALLEL_BASE_URL ?? 'https://api.parallel.ai';
export const DEFAULT_BETA_HEADER = process.env.PARALLEL_BETA_HEADER ?? 'search-extract-2025-10-10';
export const API_KEY_ENV = 'PARALLEL_API_KEY';

export function die(message, code = 1) {
  // eslint-disable-next-line no-console
  console.error(message);
  process.exit(code);
}

export function toInt(value, { name, min, max } = {}) {
  if (value === undefined || value === null || value === '') return undefined;
  const n = Number.parseInt(String(value), 10);
  if (!Number.isFinite(n)) throw new Error(`${name ?? 'value'} must be an integer`);
  if (min !== undefined && n < min) throw new Error(`${name ?? 'value'} must be >= ${min}`);
  if (max !== undefined && n > max) throw new Error(`${name ?? 'value'} must be <= ${max}`);
  return n;
}

export function toBool(value, { name } = {}) {
  if (typeof value === 'boolean') return value;
  if (value === undefined) return undefined;
  const s = String(value).trim().toLowerCase();
  if (['true', '1', 'yes', 'y', 'on'].includes(s)) return true;
  if (['false', '0', 'no', 'n', 'off'].includes(s)) return false;
  throw new Error(`${name ?? 'value'} must be a boolean`);
}

export function normaliseDomain(input) {
  // Parallel recommends apex domains without scheme or subdomain prefixes.
  // We accept slightly messy input and normalise.
  if (!input) return input;
  let s = String(input).trim();
  s = s.replace(/^https?:\/\//i, '');
  s = s.split('/')[0] ?? s;
  s = s.replace(/^www\./i, '');
  return s;
}

export function parseCli(argv, {
  multi = [],
  booleans = [],
  aliases = {},
} = {}) {
  const multiSet = new Set(multi);
  const boolSet = new Set(booleans);

  /** @type {Record<string, any>} */
  const out = { _: [] };

  for (let i = 2; i < argv.length; i += 1) {
    const token = argv[i];

    if (token === '--') {
      out._.push(...argv.slice(i + 1));
      break;
    }

    if (!token.startsWith('-')) {
      out._.push(token);
      continue;
    }

    // Short flags are allowed only via aliases (e.g. -q -> --query)
    if (token.startsWith('-') && !token.startsWith('--')) {
      const aliased = aliases[token];
      if (!aliased) throw new Error(`Unknown short flag: ${token}`);
      // Rewrite and re-process as long flag.
      argv.splice(i, 1, aliased);
      i -= 1;
      continue;
    }

    // Long flags
    const [rawKey, inlineValue] = token.split('=', 2);
    let key = rawKey.replace(/^--/, '');

    // Support --no-flag for booleans.
    if (key.startsWith('no-')) {
      key = key.slice(3);
      out[key] = false;
      continue;
    }

    const next = argv[i + 1];
    const hasNextValue = next !== undefined && !next.startsWith('-');

    let value;
    if (inlineValue !== undefined) {
      value = inlineValue;
    } else if (boolSet.has(key)) {
      // Plain --flag toggles true.
      value = true;
    } else if (hasNextValue) {
      value = next;
      i += 1;
    } else {
      // If not explicitly boolean but no value provided, treat as true.
      value = true;
    }

    if (multiSet.has(key)) {
      if (!Array.isArray(out[key])) out[key] = [];
      out[key].push(value);
    } else {
      out[key] = value;
    }
  }

  return out;
}

export async function readTextFile(filePath) {
  try {
    return await fs.readFile(filePath, 'utf8');
  } catch (err) {
    throw new Error(`Failed to read file: ${filePath} (${/** @type {any} */ (err)?.message ?? err})`);
  }
}

export async function readStdinText() {
  // Read stdin only if it isn't a TTY.
  if (process.stdin.isTTY) return '';

  const chunks = [];
  for await (const chunk of process.stdin) {
    chunks.push(Buffer.from(chunk));
  }
  return Buffer.concat(chunks).toString('utf8');
}

export function safeJsonParse(text, { name = 'JSON' } = {}) {
  try {
    return JSON.parse(text);
  } catch (err) {
    throw new Error(`Failed to parse ${name}: ${/** @type {any} */ (err)?.message ?? err}`);
  }
}

export async function loadRequestJson({ requestPath, requestJson, allowStdin = true } = {}) {
  if (requestPath) {
    const raw = await readTextFile(requestPath);
    return safeJsonParse(raw, { name: `JSON file ${requestPath}` });
  }
  if (requestJson) {
    return safeJsonParse(String(requestJson), { name: '--request-json' });
  }
  if (allowStdin) {
    const stdin = await readStdinText();
    if (stdin.trim()) return safeJsonParse(stdin, { name: 'stdin JSON' });
  }
  return null;
}

export function buildHeaders({ apiKey, betaHeader } = {}) {
  if (!apiKey) throw new Error(`${API_KEY_ENV} is required (set env or OpenClaw skills config)`);
  return {
    'Content-Type': 'application/json',
    'x-api-key': apiKey,
    'parallel-beta': betaHeader ?? DEFAULT_BETA_HEADER,
  };
}

export async function postJson(url, { headers, body, timeoutMs = 120_000 } = {}) {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), timeoutMs);

  try {
    const res = await fetch(url, {
      method: 'POST',
      headers,
      body: JSON.stringify(body),
      signal: controller.signal,
    });

    const text = await res.text();
    const contentType = res.headers.get('content-type') ?? '';

    let parsed;
    if (contentType.includes('application/json') && text.trim()) {
      try {
        parsed = JSON.parse(text);
      } catch {
        // Leave as text.
      }
    }

    if (!res.ok) {
      const message = parsed
        ? JSON.stringify(parsed, null, 2)
        : text || `HTTP ${res.status} ${res.statusText}`;
      const err = new Error(message);
      // @ts-ignore
      err.status = res.status;
      // @ts-ignore
      err.responseBody = parsed ?? text;
      throw err;
    }

    // Prefer parsed JSON but fall back to raw string.
    return parsed ?? (text.trim() ? text : null);
  } finally {
    clearTimeout(timeout);
  }
}

export function printJson(value, { pretty = true } = {}) {
  const text = pretty ? JSON.stringify(value, null, 2) : JSON.stringify(value);
  // eslint-disable-next-line no-console
  console.log(text);
}

export function printMarkdownSearchResults(searchResponse, { maxExcerptChars = 500 } = {}) {
  const results = searchResponse?.results ?? [];
  // eslint-disable-next-line no-console
  console.log(`# Search results\n`);
  for (const r of results) {
    const title = r?.title ?? '(no title)';
    const url = r?.url ?? '(no url)';
    const date = r?.publish_date ?? 'unknown';
    const excerpt = Array.isArray(r?.excerpts) && r.excerpts.length ? String(r.excerpts[0]) : '';
    const snippet = excerpt.length > maxExcerptChars ? `${excerpt.slice(0, maxExcerptChars)}…` : excerpt;

    // eslint-disable-next-line no-console
    console.log(`- **${title}** (${date})\n  - ${url}`);
    if (snippet.trim()) {
      // eslint-disable-next-line no-console
      console.log(`  - ${snippet.replace(/\s+/g, ' ').trim()}`);
    }
  }
}

export function printMarkdownExtractResults(extractResponse, { maxExcerptChars = 800 } = {}) {
  const results = extractResponse?.results ?? [];
  // eslint-disable-next-line no-console
  console.log(`# Extract results\n`);
  for (const r of results) {
    const title = r?.title ?? '(no title)';
    const url = r?.url ?? '(no url)';
    const date = r?.publish_date ?? 'unknown';
    // eslint-disable-next-line no-console
    console.log(`## ${title}\n- ${url}\n- publish_date: ${date}\n`);

    if (Array.isArray(r?.excerpts) && r.excerpts.length) {
      const excerpt = String(r.excerpts[0]);
      const snippet = excerpt.length > maxExcerptChars ? `${excerpt.slice(0, maxExcerptChars)}…` : excerpt;
      // eslint-disable-next-line no-console
      console.log(`**Excerpt (truncated):**\n\n${snippet}\n`);
    }

    if (typeof r?.full_content === 'string' && r.full_content.trim()) {
      // eslint-disable-next-line no-console
      console.log(`**Full content:**\n\n${r.full_content}\n`);
    }
  }
}
```

### scripts/parallel-extract.mjs

```
#!/usr/bin/env node

import process from 'node:process';

import {
  API_KEY_ENV,
  DEFAULT_BASE_URL,
  DEFAULT_BETA_HEADER,
  buildHeaders,
  die,
  loadRequestJson,
  parseCli,
  postJson,
  printJson,
  printMarkdownExtractResults,
  toBool,
  toInt,
} from './_lib.mjs';

function printHelp() {
  // eslint-disable-next-line no-console
  console.log(`Parallel Extract API CLI

Usage:
  node parallel-extract.mjs --url "https://..." [--url "https://..."] [options]
  node parallel-extract.mjs --request request.json
  echo '{"urls":["https://..."],"excerpts":true}' | node parallel-extract.mjs

Required:
  --url URL                        URL to extract (repeatable, batches of 10).

Common options:
  --objective TEXT                 Optional objective to focus excerpts.
  --query TEXT                     Optional search query (repeatable).

Excerpts:
  --excerpts                        Force excerpts=true.
  --no-excerpts                     Set excerpts=false.
  --excerpts-max-chars N            Per URL excerpt budget.
  --excerpts-max-total-chars N      Total excerpt budget across URLs.

Full content:
  --full-content                    Force full_content=true.
  --no-full-content                 Set full_content=false.
  --full-max-chars N                Per URL full content max chars.

Fetch policy (live crawling):
  --fetch-max-age-seconds N         When set, min 600.
  --fetch-timeout-seconds N         Crawl timeout (API-side).
  --disable-cache-fallback          If true, fail rather than returning cached.

Advanced:
  --request path/to/request.json    Use a full JSON request body.
  --request-json '{...}'            Same but inline.
  --base-url https://api.parallel.ai
  --beta-header search-extract-2025-10-10

Output:
  --format json|md                  Default: json
  --compact                         Minified JSON output.
  --dry-run                         Print request JSON and exit.

Env:
  ${API_KEY_ENV}                    Parallel API key (required).
  PARALLEL_BASE_URL                 Override API base URL.
  PARALLEL_BETA_HEADER              Override beta header value.
`);
}

function chunk(array, size) {
  const out = [];
  for (let i = 0; i < array.length; i += size) out.push(array.slice(i, i + size));
  return out;
}

async function main() {
  const args = parseCli(process.argv, {
    multi: ['url', 'query'],
    booleans: ['help', 'excerpts', 'full-content', 'disable-cache-fallback', 'compact', 'dry-run'],
    aliases: { '-h': '--help' },
  });

  if (args.help) {
    printHelp();
    process.exit(0);
  }

  const apiKey = process.env[API_KEY_ENV];
  const baseUrl = String(args['base-url'] ?? DEFAULT_BASE_URL).replace(/\/+$/, '');
  const betaHeader = String(args['beta-header'] ?? DEFAULT_BETA_HEADER);

  const requestFromJson = await loadRequestJson({
    requestPath: args.request,
    requestJson: args['request-json'],
    allowStdin: true,
  });

  /** @type {any} */
  let body;

  if (requestFromJson) {
    body = requestFromJson;
  } else {
    const urls = args.url
      ? (Array.isArray(args.url) ? args.url : [args.url]).map(String).filter(Boolean)
      : [];

    if (!urls.length) throw new Error('--url is required (or provide --request / stdin JSON)');

    body = {
      urls,
    };

    if (args.objective) body.objective = String(args.objective);

    if (args.query) {
      body.search_queries = Array.isArray(args.query) ? args.query.map(String) : [String(args.query)];
    }

    // Excerpts: boolean or settings object.
    const excerptsExplicit = args.excerpts !== undefined
      ? toBool(args.excerpts, { name: '--excerpts' })
      : undefined;
    const excerptsMaxChars = args['excerpts-max-chars'];
    const excerptsMaxTotal = args['excerpts-max-total-chars'];
    const excerptsSettingsProvided = excerptsMaxChars !== undefined || excerptsMaxTotal !== undefined;

    if (excerptsExplicit === false) {
      body.excerpts = false;
    } else if (excerptsSettingsProvided) {
      body.excerpts = {
        ...(excerptsMaxChars !== undefined
          ? { max_chars_per_result: toInt(excerptsMaxChars, { name: '--excerpts-max-chars', min: 1 }) }
          : {}),
        ...(excerptsMaxTotal !== undefined
          ? { max_chars_total: toInt(excerptsMaxTotal, { name: '--excerpts-max-total-chars', min: 1 }) }
          : {}),
      };
    } else if (excerptsExplicit === true) {
      body.excerpts = true;
    }

    // Full content: boolean or settings object.
    const fullExplicit = args['full-content'] !== undefined
      ? toBool(args['full-content'], { name: '--full-content' })
      : undefined;
    const fullMaxChars = args['full-max-chars'];

    if (fullExplicit === false) {
      body.full_content = false;
    } else if (fullMaxChars !== undefined) {
      body.full_content = {
        max_chars_per_result: toInt(fullMaxChars, { name: '--full-max-chars', min: 1 }),
      };
    } else if (fullExplicit === true) {
      body.full_content = true;
    }

    // Fetch policy
    const fetchMaxAge = args['fetch-max-age-seconds'];
    const fetchTimeout = args['fetch-timeout-seconds'];
    const disableCacheFallback = args['disable-cache-fallback'];

    if (fetchMaxAge !== undefined || fetchTimeout !== undefined || disableCacheFallback !== undefined) {
      body.fetch_policy = {
        ...(fetchMaxAge !== undefined
          ? { max_age_seconds: toInt(fetchMaxAge, { name: '--fetch-max-age-seconds', min: 600 }) }
          : {}),
        ...(fetchTimeout !== undefined
          ? { timeout_seconds: toInt(fetchTimeout, { name: '--fetch-timeout-seconds', min: 1 }) }
          : {}),
        ...(disableCacheFallback !== undefined
          ? { disable_cache_fallback: toBool(disableCacheFallback, { name: '--disable-cache-fallback' }) }
          : {}),
      };
    }
  }

  if (args['dry-run']) {
    printJson(body, { pretty: !args.compact });
    process.exit(0);
  }

  const headers = buildHeaders({ apiKey, betaHeader });
  const endpoint = `${baseUrl}/v1beta/extract`;

  // Extract API only supports up to 10 URLs per request.
  const urls = Array.isArray(body?.urls) ? body.urls.map(String).filter(Boolean) : null;

  if (!urls) throw new Error('Request must include urls[]');
  if (urls.length <= 10) {
    const res = await postJson(endpoint, { headers, body, timeoutMs: 180_000 });

    const format = String(args.format ?? 'json').toLowerCase();
    if (format === 'md' || format === 'markdown') {
      printMarkdownExtractResults(res);
    } else {
      printJson(res, { pretty: !args.compact });
    }
    return;
  }

  // Batch mode: chunk into groups of 10 and merge.
  const batches = chunk(urls, 10);
  const combined = {
    extract_id: null,
    results: [],
    errors: [],
    warnings: null,
    usage: [],
    batches: batches.length,
  };

  for (const urlsBatch of batches) {
    const bodyBatch = { ...body, urls: urlsBatch };
    // eslint-disable-next-line no-await-in-loop
    const res = await postJson(endpoint, { headers, body: bodyBatch, timeoutMs: 180_000 });

    if (combined.extract_id === null && res?.extract_id) combined.extract_id = res.extract_id;
    if (Array.isArray(res?.results)) combined.results.push(...res.results);
    if (Array.isArray(res?.errors)) combined.errors.push(...res.errors);
    if (res?.warnings && !combined.warnings) combined.warnings = res.warnings;
    if (Array.isArray(res?.usage)) combined.usage.push(...res.usage);
  }

  const format = String(args.format ?? 'json').toLowerCase();
  if (format === 'md' || format === 'markdown') {
    printMarkdownExtractResults(combined);
  } else {
    printJson(combined, { pretty: !args.compact });
  }
}

main().catch((err) => {
  const message = err?.message ? String(err.message) : String(err);

  // API error (non-2xx)
  if (typeof err?.status === 'number') {
    die(message, 3);
  }

  // Arg parsing / validation errors
  if (message.startsWith('Unknown') || message.includes('--') || message.includes('required')) {
    die(message, 2);
  }

  // Network/timeouts/etc
  die(message, 1);
});
```

### scripts/parallel-search-extract.mjs

```
#!/usr/bin/env node

import process from 'node:process';

import {
  API_KEY_ENV,
  DEFAULT_BASE_URL,
  DEFAULT_BETA_HEADER,
  buildHeaders,
  die,
  loadRequestJson,
  normaliseDomain,
  parseCli,
  postJson,
  printJson,
  printMarkdownExtractResults,
  printMarkdownSearchResults,
  toBool,
  toInt,
} from './_lib.mjs';

function printHelp() {
  // eslint-disable-next-line no-console
  console.log(`Parallel Search → Extract pipeline

Usage:
  node parallel-search-extract.mjs --objective "..." --query "..." --top 3 [options]

Search options:
  --objective TEXT
  --query TEXT (repeatable)
  --mode one-shot|agentic
  --max-results N (1–20)
  --include-domain example.com (repeatable)
  --exclude-domain example.com (repeatable)
  --after-date YYYY-MM-DD
  --excerpt-max-chars N
  --excerpt-max-total-chars N
  --fetch-max-age-seconds N

Extract options:
  --top N (1–10)                   How many search results to extract.
  --extract-objective TEXT          Defaults to the search objective.
  --excerpts / --no-excerpts
  --full-content / --no-full-content
  --excerpts-max-chars N
  --excerpts-max-total-chars N
  --full-max-chars N
  --extract-fetch-max-age-seconds N
  --extract-fetch-timeout-seconds N
  --disable-cache-fallback

Advanced:
  --search-request request.json     Full Search request body (JSON).
  --extract-request request.json    Full Extract request body (JSON).
  --base-url https://api.parallel.ai
  --beta-header search-extract-2025-10-10

Output:
  --format json|md                  Default: json
  --compact                         Minified JSON output.
  --dry-run                         Print request JSON and exit.

Env:
  ${API_KEY_ENV}                    Parallel API key (required).
`);
}

async function main() {
  const args = parseCli(process.argv, {
    multi: ['query', 'include-domain', 'exclude-domain'],
    booleans: ['help', 'excerpts', 'full-content', 'disable-cache-fallback', 'compact', 'dry-run'],
    aliases: { '-h': '--help' },
  });

  if (args.help) {
    printHelp();
    process.exit(0);
  }

  const apiKey = process.env[API_KEY_ENV];
  const baseUrl = String(args['base-url'] ?? DEFAULT_BASE_URL).replace(/\/+$/, '');
  const betaHeader = String(args['beta-header'] ?? DEFAULT_BETA_HEADER);

  const searchRequestFromJson = await loadRequestJson({
    requestPath: args['search-request'],
    requestJson: args['search-request-json'],
    allowStdin: false,
  });

  const extractRequestFromJson = await loadRequestJson({
    requestPath: args['extract-request'],
    requestJson: args['extract-request-json'],
    allowStdin: false,
  });

  const topN = toInt(args.top ?? 3, { name: '--top', min: 1, max: 10 });

  /** @type {any} */
  let searchBody;

  if (searchRequestFromJson) {
    searchBody = searchRequestFromJson;
  } else {
    if (!args.objective) throw new Error('--objective is required (or provide --search-request)');

    searchBody = {
      objective: String(args.objective),
    };

    if (args.query) {
      searchBody.search_queries = Array.isArray(args.query) ? args.query.map(String) : [String(args.query)];
    }

    if (args.mode) searchBody.mode = String(args.mode);

    if (args['max-results'] !== undefined) {
      searchBody.max_results = toInt(args['max-results'], { name: '--max-results', min: 1, max: 20 });
    }

    const includeDomainsRaw = args['include-domain'] ?? [];
    const excludeDomainsRaw = args['exclude-domain'] ?? [];

    const includeDomains = (Array.isArray(includeDomainsRaw) ? includeDomainsRaw : [includeDomainsRaw])
      .map(normaliseDomain)
      .filter(Boolean);

    const excludeDomains = (Array.isArray(excludeDomainsRaw) ? excludeDomainsRaw : [excludeDomainsRaw])
      .map(normaliseDomain)
      .filter(Boolean);

    if (includeDomains.length || excludeDomains.length || args['after-date']) {
      searchBody.source_policy = {};
      if (includeDomains.length) searchBody.source_policy.include_domains = includeDomains;
      if (excludeDomains.length) searchBody.source_policy.exclude_domains = excludeDomains;
      if (args['after-date']) searchBody.source_policy.after_date = String(args['after-date']);
    }

    const excerptMaxChars = args['excerpt-max-chars'];
    const excerptMaxTotal = args['excerpt-max-total-chars'];
    const excerptsExplicit = args.excerpts !== undefined ? toBool(args.excerpts, { name: '--excerpts' }) : undefined;

    const excerptSettingsProvided = excerptMaxChars !== undefined || excerptMaxTotal !== undefined;

    if (excerptsExplicit === false) {
      searchBody.excerpts = false;
    } else if (excerptSettingsProvided) {
      searchBody.excerpts = {
        ...(excerptMaxChars !== undefined
          ? { max_chars_per_result: toInt(excerptMaxChars, { name: '--excerpt-max-chars', min: 1 }) }
          : {}),
        ...(excerptMaxTotal !== undefined
          ? { max_chars_total: toInt(excerptMaxTotal, { name: '--excerpt-max-total-chars', min: 1 }) }
          : {}),
      };
    } else if (excerptsExplicit === true) {
      searchBody.excerpts = true;
    }

    if (args['fetch-max-age-seconds'] !== undefined) {
      searchBody.fetch_policy = {
        max_age_seconds: toInt(args['fetch-max-age-seconds'], { name: '--fetch-max-age-seconds', min: 0 }),
      };
    }
  }

  const headers = buildHeaders({ apiKey, betaHeader });
  const searchEndpoint = `${baseUrl}/v1beta/search`;
  const extractEndpoint = `${baseUrl}/v1beta/extract`;

  if (args['dry-run']) {
    const combined = {
      search: { endpoint: searchEndpoint, body: searchBody },
      extract: { endpoint: extractEndpoint, body: extractRequestFromJson ?? '(built after search)' },
    };
    printJson(combined, { pretty: !args.compact });
    process.exit(0);
  }

  const searchRes = await postJson(searchEndpoint, { headers, body: searchBody, timeoutMs: 120_000 });

  const urls = Array.isArray(searchRes?.results)
    ? searchRes.results
        .map((r) => r?.url)
        .filter(Boolean)
        .slice(0, topN)
        .map(String)
    : [];

  if (!urls.length) {
    throw new Error('Search returned no usable URLs to extract');
  }

  /** @type {any} */
  let extractBody;

  if (extractRequestFromJson) {
    extractBody = extractRequestFromJson;
    // Ensure urls are set to the selected search results unless the user explicitly provided their own.
    if (!Array.isArray(extractBody.urls) || !extractBody.urls.length) extractBody.urls = urls;
  } else {
    extractBody = {
      urls,
      objective: String(args['extract-objective'] ?? searchBody?.objective ?? ''),
    };

    // Reuse search queries if present.
    if (Array.isArray(searchBody?.search_queries) && searchBody.search_queries.length) {
      extractBody.search_queries = searchBody.search_queries;
    }

    const excerptsExplicit = args.excerpts !== undefined ? toBool(args.excerpts, { name: '--excerpts' }) : undefined;
    const fullExplicit = args['full-content'] !== undefined
      ? toBool(args['full-content'], { name: '--full-content' })
      : undefined;

    const excerptsMaxChars = args['excerpts-max-chars'];
    const excerptsMaxTotal = args['excerpts-max-total-chars'];
    const fullMaxChars = args['full-max-chars'];

    const excerptsSettingsProvided = excerptsMaxChars !== undefined || excerptsMaxTotal !== undefined;

    if (excerptsExplicit === false) {
      extractBody.excerpts = false;
    } else if (excerptsSettingsProvided) {
      extractBody.excerpts = {
        ...(excerptsMaxChars !== undefined
          ? { max_chars_per_result: toInt(excerptsMaxChars, { name: '--excerpts-max-chars', min: 1 }) }
          : {}),
        ...(excerptsMaxTotal !== undefined
          ? { max_chars_total: toInt(excerptsMaxTotal, { name: '--excerpts-max-total-chars', min: 1 }) }
          : {}),
      };
    } else if (excerptsExplicit === true) {
      extractBody.excerpts = true;
    }

    if (fullExplicit === false) {
      extractBody.full_content = false;
    } else if (fullMaxChars !== undefined) {
      extractBody.full_content = {
        max_chars_per_result: toInt(fullMaxChars, { name: '--full-max-chars', min: 1 }),
      };
    } else if (fullExplicit === true) {
      extractBody.full_content = true;
    }

    const fetchMaxAge = args['extract-fetch-max-age-seconds'];
    const fetchTimeout = args['extract-fetch-timeout-seconds'];
    const disableCacheFallback = args['disable-cache-fallback'];

    if (fetchMaxAge !== undefined || fetchTimeout !== undefined || disableCacheFallback !== undefined) {
      extractBody.fetch_policy = {
        ...(fetchMaxAge !== undefined
          ? { max_age_seconds: toInt(fetchMaxAge, { name: '--extract-fetch-max-age-seconds', min: 600 }) }
          : {}),
        ...(fetchTimeout !== undefined
          ? { timeout_seconds: toInt(fetchTimeout, { name: '--extract-fetch-timeout-seconds', min: 1 }) }
          : {}),
        ...(disableCacheFallback !== undefined
          ? { disable_cache_fallback: toBool(disableCacheFallback, { name: '--disable-cache-fallback' }) }
          : {}),
      };
    }
  }

  const extractRes = await postJson(extractEndpoint, { headers, body: extractBody, timeoutMs: 180_000 });

  const combined = {
    picked_urls: urls,
    search: searchRes,
    extract: extractRes,
  };

  const format = String(args.format ?? 'json').toLowerCase();
  if (format === 'md' || format === 'markdown') {
    printMarkdownSearchResults(searchRes);
    // eslint-disable-next-line no-console
    console.log('\n---\n');
    printMarkdownExtractResults(extractRes);
  } else {
    printJson(combined, { pretty: !args.compact });
  }
}

main().catch((err) => {
  const message = err?.message ? String(err.message) : String(err);

  // API error (non-2xx)
  if (typeof err?.status === 'number') {
    die(message, 3);
  }

  // Arg parsing / validation errors
  if (message.startsWith('Unknown') || message.includes('--') || message.includes('required')) {
    die(message, 2);
  }

  // Network/timeouts/etc
  die(message, 1);
});
```

### scripts/parallel-search.mjs

```
#!/usr/bin/env node

import process from 'node:process';

import {
  API_KEY_ENV,
  DEFAULT_BASE_URL,
  DEFAULT_BETA_HEADER,
  buildHeaders,
  die,
  loadRequestJson,
  normaliseDomain,
  parseCli,
  postJson,
  printJson,
  printMarkdownSearchResults,
  toInt,
  toBool,
} from './_lib.mjs';

function printHelp() {
  // eslint-disable-next-line no-console
  console.log(`Parallel Search API CLI

Usage:
  node parallel-search.mjs --objective "..." --query "..." [options]
  node parallel-search.mjs --request request.json
  echo '{"objective":"...","search_queries":["..."]}' | node parallel-search.mjs

Required:
  --objective TEXT                 Natural language objective (what you want).

Common options:
  --query TEXT                     Search query (repeatable).
  --mode one-shot|agentic          Defaults to one-shot.
  --max-results N                  1–20.

Source policy:
  --include-domain example.com     Allow only these domains (repeatable, max 10).
  --exclude-domain example.com     Block these domains (repeatable, max 10).
  --after-date YYYY-MM-DD          Filter results published on/after this date.

Excerpts:
  --excerpts                        Force excerpts=true.
  --no-excerpts                     Set excerpts=false.
  --excerpt-max-chars N             Per result excerpt budget.
  --excerpt-max-total-chars N       Total excerpt budget across results.

Freshness:
  --fetch-max-age-seconds N         Request content no older than N seconds.

Advanced:
  --request path/to/request.json    Use a full JSON request body.
  --request-json '{...}'            Same but inline.
  --base-url https://api.parallel.ai
  --beta-header search-extract-2025-10-10

Output:
  --format json|md                  Default: json
  --compact                         Minified JSON output.
  --dry-run                         Print request JSON and exit.

Env:
  ${API_KEY_ENV}                    Parallel API key (required).
  PARALLEL_BASE_URL                 Override API base URL.
  PARALLEL_BETA_HEADER              Override beta header value.
`);
}

async function main() {
  const args = parseCli(process.argv, {
    multi: ['query', 'include-domain', 'exclude-domain'],
    booleans: ['help', 'excerpts', 'compact', 'dry-run'],
    aliases: { '-h': '--help' },
  });

  if (args.help) {
    printHelp();
    process.exit(0);
  }

  const apiKey = process.env[API_KEY_ENV];
  const baseUrl = String(args['base-url'] ?? DEFAULT_BASE_URL).replace(/\/+$/, '');
  const betaHeader = String(args['beta-header'] ?? DEFAULT_BETA_HEADER);

  const requestFromJson = await loadRequestJson({
    requestPath: args.request,
    requestJson: args['request-json'],
    allowStdin: true,
  });

  /** @type {any} */
  let body;

  if (requestFromJson) {
    body = requestFromJson;
  } else {
    if (!args.objective) throw new Error('--objective is required (or provide --request / stdin JSON)');

    body = {
      objective: String(args.objective),
    };

    if (args.query) {
      body.search_queries = Array.isArray(args.query) ? args.query.map(String) : [String(args.query)];
    }

    if (args.mode) {
      body.mode = String(args.mode);
    }

    if (args['max-results'] !== undefined) {
      body.max_results = toInt(args['max-results'], { name: '--max-results', min: 1, max: 20 });
    }

    const includeDomainsRaw = args['include-domain'] ?? [];
    const excludeDomainsRaw = args['exclude-domain'] ?? [];

    const includeDomains = (Array.isArray(includeDomainsRaw) ? includeDomainsRaw : [includeDomainsRaw])
      .map(normaliseDomain)
      .filter(Boolean);

    const excludeDomains = (Array.isArray(excludeDomainsRaw) ? excludeDomainsRaw : [excludeDomainsRaw])
      .map(normaliseDomain)
      .filter(Boolean);

    if (includeDomains.length || excludeDomains.length || args['after-date']) {
      body.source_policy = {};
      if (includeDomains.length) body.source_policy.include_domains = includeDomains;
      if (excludeDomains.length) body.source_policy.exclude_domains = excludeDomains;
      if (args['after-date']) body.source_policy.after_date = String(args['after-date']);
    }

    const excerptsExplicit = args.excerpts !== undefined
      ? toBool(args.excerpts, { name: '--excerpts' })
      : undefined;
    const excerptMaxChars = args['excerpt-max-chars'];
    const excerptMaxTotal = args['excerpt-max-total-chars'];

    const excerptSettingsProvided = excerptMaxChars !== undefined || excerptMaxTotal !== undefined;

    if (excerptsExplicit === false) {
      body.excerpts = false;
    } else if (excerptSettingsProvided) {
      body.excerpts = {
        ...(excerptMaxChars !== undefined
          ? { max_chars_per_result: toInt(excerptMaxChars, { name: '--excerpt-max-chars', min: 1 }) }
          : {}),
        ...(excerptMaxTotal !== undefined
          ? { max_chars_total: toInt(excerptMaxTotal, { name: '--excerpt-max-total-chars', min: 1 }) }
          : {}),
      };
    } else if (excerptsExplicit === true) {
      body.excerpts = true;
    }

    if (args['fetch-max-age-seconds'] !== undefined) {
      body.fetch_policy = {
        max_age_seconds: toInt(args['fetch-max-age-seconds'], { name: '--fetch-max-age-seconds', min: 0 }),
      };
    }
  }

  if (args['dry-run']) {
    printJson(body, { pretty: !args.compact });
    process.exit(0);
  }

  const headers = buildHeaders({ apiKey, betaHeader });
  const endpoint = `${baseUrl}/v1beta/search`;

  const res = await postJson(endpoint, {
    headers,
    body,
    timeoutMs: 120_000,
  });

  const format = String(args.format ?? 'json').toLowerCase();
  if (format === 'md' || format === 'markdown') {
    printMarkdownSearchResults(res);
  } else {
    printJson(res, { pretty: !args.compact });
  }
}

main().catch((err) => {
  const message = err?.message ? String(err.message) : String(err);

  // API error (non-2xx)
  if (typeof err?.status === 'number') {
    die(message, 3);
  }

  // Arg parsing / validation errors
  if (message.startsWith('Unknown') || message.includes('--') || message.includes('required')) {
    die(message, 2);
  }

  // Network/timeouts/etc
  die(message, 1);
});
```

