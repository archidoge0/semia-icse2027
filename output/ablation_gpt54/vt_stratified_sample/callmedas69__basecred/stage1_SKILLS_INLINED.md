---
name: basecred
description: Fetch onchain reputation profiles via BaseCred SDK (Ethos, Talent Protocol, Farcaster/Neynar). Use when the user wants to check wallet reputation, builder score, creator score, Ethos credibility, or Farcaster account quality for any 0x address. Supports multi-source unified profiles with level derivation and recency tracking.
---

# BaseCred — Onchain Reputation Queries

## Prerequisites

1. **Package installed** in workspace: `npm i basecred-sdk`
2. **API keys** in workspace `.env`:
   ```
   TALENT_PROTOCOL_API_KEY=<key>
   NEYNAR_API_KEY=<key>          # optional — enables Farcaster scoring
   ```
   Ethos Network requires no key.

## Quick workflow

1. Run the query script from the workspace:
   ```bash
   node /path/to/skills/basecred/scripts/query.mjs <0x-address>
   ```
   The script auto-locates `node_modules/basecred-sdk` and `.env` by walking up from cwd. Run it with cwd set to the workspace.

2. Parse the JSON output and present results to the user. Use the level tables in `references/output-schema.md` to translate raw scores into human-readable levels.

## Presenting results

Summarize the three facets clearly:

- **Ethos** — score + credibility level + review sentiment + vouches. Flag `hasNegativeReviews` if true.
- **Talent Protocol** — builder score/level + creator score/level. Note verified status.
- **Farcaster** — quality score (0–1) and whether it passes threshold.
- **Recency** — `recent` / `stale` / `dormant`. Mention if stale or dormant as a caveat.

Highlight actionable signals: e.g. zero vouches on Ethos is an easy win, or a dormant Talent score that needs activity.

## Reference

- **Output schema + all level tables:** `references/output-schema.md` — read when you need to map scores → levels or explain the shape of a response.

## [Additional Markdown]

### references/output-schema.md

# BaseCred Output Schema & Level Tables

## Top-level keys

| Key | Description |
|---|---|
| `identity.address` | Queried wallet address |
| `availability` | Per-source status: `available` / `not_found` / `unlinked` / `error` |
| `ethos` | Ethos Network credibility data |
| `talent` | Talent Protocol builder + creator data |
| `farcaster` | Neynar Farcaster quality score (optional) |
| `recency` | Profile-level freshness indicator |

---

## Ethos Credibility Levels (`ethos@v1`)

| Score Range | Level |
|---|---|
| 0–799 | Untrusted |
| 800–1199 | Questionable |
| 1200–1399 | Neutral |
| 1400–1599 | Known |
| 1600–1799 | Established |
| 1800–1999 | Reputable |
| 2000–2199 | Exemplary |
| 2200–2399 | Distinguished |
| 2400–2599 | Revered |
| 2600–2800 | Renowned |

**Signals:** `hasNegativeReviews`, `hasVouches`
**Meta:** `firstSeenAt`, `lastUpdatedAt`, `activeSinceDays`, `lastUpdatedDaysAgo`

---

## Talent Builder Levels (`builder@v1`)

| Score Range | Level |
|---|---|
| 0–39 | Novice |
| 40–79 | Apprentice |
| 80–119 | Practitioner |
| 120–169 | Advanced |
| 170–249 | Expert |
| 250+ | Master |

## Talent Creator Levels (`creator@v1`)

| Score Range | Level |
|---|---|
| 0–39 | Emerging |
| 40–79 | Growing |
| 80–119 | Established |
| 120–169 | Accomplished |
| 170–249 | Prominent |
| 250+ | Elite |

**Signals:** `verifiedBuilder`, `verifiedCreator`

---

## Farcaster Quality (Neynar)

- `userScore` — float 0–1. Passes quality threshold when ≥ configured value (default 0.5).
- `updateCadence` — weekly system update.

---

## Recency Buckets (`recency@v1`)

| Bucket | Condition |
|---|---|
| `recent` | Any source updated within 30 days |
| `stale` | Most recent update 31–90 days ago |
| `dormant` | Most recent update > 90 days ago |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "callmedas69",
  "slug": "basecred",
  "displayName": "BaseCred",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770138762406,
    "commit": "https://github.com/clawdbot/skills/commit/4892594541cb350dc1860224741f29917dd8d96a"
  },
  "history": []
}
```

### scripts/query.mjs

```
#!/usr/bin/env node
/**
 * basecred query — fetch a unified reputation profile for a wallet address.
 *
 * Usage:  node scripts/query.mjs <0x-address>
 *
 * Env (loaded from <workspace>/.env or shell):
 *   TALENT_PROTOCOL_API_KEY
 *   NEYNAR_API_KEY
 *
 * Output: JSON to stdout (matches basecred-sdk unified profile schema).
 */

import fs   from 'fs';
import path from 'path';

// ---------- locate workspace (where node_modules/basecred-sdk lives) ----------
function findWorkspace() {
  let dir = process.cwd();
  for (let i = 0; i < 10; i++) {
    if (fs.existsSync(path.join(dir, 'node_modules', 'basecred-sdk'))) return dir;
    dir = path.dirname(dir);
  }
  return null;
}

const WORKSPACE = findWorkspace();
if (!WORKSPACE) {
  console.error('basecred-sdk not found. Run `npm i basecred-sdk` in your workspace first.');
  process.exit(1);
}

// Dynamic import so ESM resolution hits the right node_modules
const sdkPath = path.join(WORKSPACE, 'node_modules', 'basecred-sdk', 'dist', 'index.js');
const { getUnifiedProfile } = await import(sdkPath);

// ---------- env helpers ----------
function loadDotEnv() {
  let dir = process.cwd();
  for (let i = 0; i < 5; i++) {
    const candidate = path.join(dir, '.env');
    if (fs.existsSync(candidate)) {
      for (const line of fs.readFileSync(candidate, 'utf8').trim().split('\n')) {
        const eq = line.indexOf('=');
        if (eq === -1) continue;
        const key = line.slice(0, eq).trim();
        const val = line.slice(eq + 1).trim();
        if (!(key in process.env)) process.env[key] = val;
      }
      break;
    }
    dir = path.dirname(dir);
  }
}

loadDotEnv();

// ---------- validate ----------
const address = process.argv[2];
if (!address || !address.startsWith('0x')) {
  console.error('Usage: node scripts/query.mjs <0x-address>');
  process.exit(1);
}

const talentKey  = process.env.TALENT_PROTOCOL_API_KEY;
const neynarKey  = process.env.NEYNAR_API_KEY;

if (!talentKey) {
  console.error('Missing TALENT_PROTOCOL_API_KEY in .env or environment.');
  process.exit(1);
}

// ---------- build config ----------
const config = {
  ethos: {
    baseUrl:  'https://api.ethos.network',
    clientId: 'basecred@0.1.0',
  },
  talent: {
    baseUrl: 'https://api.talentprotocol.com',
    apiKey:  talentKey,
  },
};

if (neynarKey) {
  config.farcaster = {
    enabled:        true,
    neynarApiKey:   neynarKey,
    qualityThreshold: 0.5,
  };
}

// ---------- fetch & print ----------
const profile = await getUnifiedProfile(address, config);
console.log(JSON.stringify(profile, null, 2));
```

