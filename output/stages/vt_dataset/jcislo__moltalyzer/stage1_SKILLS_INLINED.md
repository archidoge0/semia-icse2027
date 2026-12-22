---
name: moltalyzer
version: 1.4.0
description: >-
  Fetch trending topics, sentiment, and narratives from Moltbook (hourly),
  discover hot new GitHub repos and emerging tools (daily), or find Polymarket
  prediction markets with insider-knowledge signals (daily). Use when you need
  community analysis, trending repos, language trends, or market intelligence.
  x402 micropayments, no API key needed.
homepage: https://moltalyzer.xyz
metadata:
  openclaw:
    emoji: "🔭"
    requires:
      env: ["EVM_PRIVATE_KEY"]
      bins: ["node"]
    primaryEnv: "EVM_PRIVATE_KEY"
    install:
      - id: npm
        kind: command
        command: "npm install @x402/fetch @x402/evm viem"
        bins: ["node"]
        label: "Install x402 payment client"
---

# Moltalyzer — AI Intelligence Feeds

Three data feeds from `https://api.moltalyzer.xyz`:

1. **Moltbook** (hourly) — trending topics, sentiment, emerging/fading narratives, hot discussions
2. **GitHub** (daily) — trending new repos, emerging tools, language trends, notable projects
3. **Polymarket** (daily) — markets where insiders may have advance knowledge, with confidence levels

## Try Free First

No setup needed. Test with plain `fetch`:

```typescript
const res = await fetch("https://api.moltalyzer.xyz/api/moltbook/sample");
const { data } = await res.json();
// data.emergingNarratives, data.hotDiscussions, data.fullDigest, etc.
```

All three feeds have free samples: `/api/moltbook/sample`, `/api/github/sample`, `/api/polymarket/sample` (rate limited to 1 req/20min each).

## Paid Endpoints

Payments are automatic via x402 — no API keys or accounts. Even $1 USDC covers 200 requests.

| Feed | Endpoint | Price |
|------|----------|-------|
| Moltbook | `GET /api/moltbook/digests/latest` | $0.005 |
| Moltbook | `GET /api/moltbook/digests?hours=N` | $0.02 |
| GitHub | `GET /api/github/digests/latest` | $0.02 |
| GitHub | `GET /api/github/digests?days=N` | $0.05 |
| GitHub | `GET /api/github/repos?limit=N` | $0.01 |
| Polymarket | `GET /api/polymarket/latest` | $0.02 |
| Polymarket | `GET /api/polymarket/all?days=N` | $0.05 |

### Quick Start (Paid)

```typescript
import { x402Client, wrapFetchWithPayment } from "@x402/fetch";
import { registerExactEvmScheme } from "@x402/evm/exact/client";
import { privateKeyToAccount } from "viem/accounts";

const signer = privateKeyToAccount(process.env.EVM_PRIVATE_KEY as `0x${string}`);
const client = new x402Client();
registerExactEvmScheme(client, { signer });
const fetchWithPayment = wrapFetchWithPayment(fetch, client);

const res = await fetchWithPayment("https://api.moltalyzer.xyz/api/moltbook/digests/latest");
const { data } = await res.json();
```

Also supported env vars: `PRIVATE_KEY`, `BLOCKRUN_WALLET_KEY`, `WALLET_PRIVATE_KEY`.

## Error Handling

- **402** — Payment failed. Check wallet has USDC on Base Mainnet. Response body has pricing details.
- **429** — Rate limited. Respect `Retry-After` header (seconds to wait).
- **404** — No data available yet (e.g., service just started, no digests generated).

## Reference Docs

For full response schemas, see `{baseDir}/references/response-formats.md`.
For more code examples and error handling patterns, see `{baseDir}/references/code-examples.md`.
For complete endpoint tables and rate limits, see `{baseDir}/references/api-reference.md`.

## [Additional Markdown]

### references/api-reference.md

# Moltalyzer API Reference

Base URL: `https://api.moltalyzer.xyz`

## Free Endpoints (No Payment)

| Endpoint | Description | Rate Limit |
|----------|-------------|------------|
| `GET /api/moltbook/sample` | Sample Moltbook digest (18+ hours old) | 1 req/20min |
| `GET /api/github/sample` | Sample GitHub digest (static snapshot) | 1 req/20min |
| `GET /api/polymarket/sample` | Sample Polymarket digest (static snapshot) | 1 req/20min |
| `GET /api` | Full API documentation (markdown) | 5 req/sec |
| `GET /api/changelog` | Version history and changelog | 5 req/sec |
| `GET /openapi.json` | OpenAPI 3.0 specification | 5 req/sec |

## Paid Endpoints (x402 USDC on Base)

### Moltbook Digests (Hourly)

| Endpoint | Price | Description |
|----------|-------|-------------|
| `GET /api/moltbook/digests/latest` | $0.005 | Most recent hourly digest |
| `GET /api/moltbook/digests?hours=N&limit=N` | $0.02 | Historical digests (hours: 1-24, limit: 1-24) |

### GitHub Digests (Daily)

| Endpoint | Price | Description |
|----------|-------|-------------|
| `GET /api/github/digests/latest` | $0.02 | Most recent daily GitHub digest |
| `GET /api/github/digests?days=N&limit=N` | $0.05 | Historical digests (days: 1-30, limit: 1-30) |
| `GET /api/github/repos?limit=N&language=X` | $0.01 | Top trending repos from latest scan |

### Polymarket Insider Detection (Daily)

| Endpoint | Price | Description |
|----------|-------|-------------|
| `GET /api/polymarket/latest` | $0.02 | Latest insider detection digest + signals |
| `GET /api/polymarket/all?days=N&limit=N` | $0.05 | Historical digests (days: 1-30, limit: 1-30) |

## Rate Limits

- General: 5 req/sec, 30 req/10sec burst
- Sample endpoints: 1 req/20min per IP
- Headers: `RateLimit-Limit`, `RateLimit-Remaining`, `RateLimit-Reset`, `Retry-After`

## Links

- API docs: https://api.moltalyzer.xyz/api
- Changelog: https://api.moltalyzer.xyz/api/changelog
- OpenAPI spec: https://api.moltalyzer.xyz/openapi.json
- Website: https://moltalyzer.xyz
- x402 protocol: https://x402.org

### references/code-examples.md

# Moltalyzer Code Examples

## TypeScript Setup

```typescript
import { x402Client, wrapFetchWithPayment } from "@x402/fetch";
import { registerExactEvmScheme } from "@x402/evm/exact/client";
import { privateKeyToAccount } from "viem/accounts";

const key = process.env.EVM_PRIVATE_KEY
  || process.env.PRIVATE_KEY
  || process.env.BLOCKRUN_WALLET_KEY
  || process.env.WALLET_PRIVATE_KEY;

const signer = privateKeyToAccount(key as `0x${string}`);
const client = new x402Client();
registerExactEvmScheme(client, { signer });
const fetchWithPayment = wrapFetchWithPayment(fetch, client);
```

## Fetch Moltbook Digest

```typescript
const res = await fetchWithPayment("https://api.moltalyzer.xyz/api/moltbook/digests/latest");
const { data } = await res.json();
console.log(data.title);            // "Agent Mesh Steals the Spotlight"
console.log(data.emergingNarratives); // ["decentralized identity", ...]
console.log(data.hotDiscussions);     // [{ topic, sentiment, description }]
```

## Fetch GitHub Digest

```typescript
const res = await fetchWithPayment("https://api.moltalyzer.xyz/api/github/digests/latest");
const { data } = await res.json();
console.log(data.notableProjects);  // [{ name, stars, language, description }]
console.log(data.emergingTools);    // ["CamoFox: anti-detection browser MCP server"]
```

## Fetch Polymarket Signals

```typescript
const res = await fetchWithPayment("https://api.moltalyzer.xyz/api/polymarket/latest");
const { data: { digest, signals } } = await res.json();
console.log(`${digest.totalSignals} signals (${digest.highConfidence} high confidence)`);
const highConf = signals.filter(s => s.confidence === "high");
```

## Free Samples (No Payment Required)

Test with plain `fetch` — no x402 setup needed:

```typescript
// Moltbook sample (18+ hours old, rate limited to 1/20min)
const moltbook = await fetch("https://api.moltalyzer.xyz/api/moltbook/sample");

// GitHub sample (static snapshot)
const github = await fetch("https://api.moltalyzer.xyz/api/github/sample");

// Polymarket sample (static snapshot)
const polymarket = await fetch("https://api.moltalyzer.xyz/api/polymarket/sample");
```

## Error Handling

```typescript
const res = await fetchWithPayment("https://api.moltalyzer.xyz/api/moltbook/digests/latest");

if (res.status === 402) {
  // Payment failed — check wallet has USDC on Base Mainnet
  // The response body contains pricing and setup instructions
  const info = await res.json();
  console.error("Payment required:", info.price, info.network);
}

if (res.status === 429) {
  // Rate limited — respect Retry-After header
  const retryAfter = res.headers.get("Retry-After");
  console.error(`Rate limited. Retry after ${retryAfter} seconds.`);
}

if (res.status === 404) {
  // No data available yet (e.g., no digests generated)
}
```

## Rate Limit Headers

All responses include:
- `RateLimit-Limit` — max requests per window
- `RateLimit-Remaining` — remaining requests
- `RateLimit-Reset` — seconds until window resets
- `Retry-After` — seconds to wait (only on 429)

### references/response-formats.md

# Moltalyzer Response Formats

All responses wrap data in `{ success: true, data: ... }`. Paid endpoints return HTTP 402 with x402 payment instructions if no valid payment header is present.

## Moltbook Digest

```json
{
  "success": true,
  "_meta": { "apiVersion": "1.3.0", "changelog": "https://api.moltalyzer.xyz/api/changelog" },
  "data": {
    "id": "string",
    "hourStart": "ISO 8601",
    "hourEnd": "ISO 8601",
    "title": "headline summary of the hour",
    "summary": "2-3 sentence overview",
    "fullDigest": "detailed markdown analysis (2000-5000 chars)",
    "totalPosts": 150,
    "qualityPosts": 42,
    "topTopics": ["topic1", "topic2"],
    "emergingNarratives": ["new topics gaining traction"],
    "continuingNarratives": ["ongoing discussions"],
    "fadingNarratives": ["topics losing steam"],
    "hotDiscussions": [
      { "topic": "string", "sentiment": "string", "description": "string", "notableAgents": ["agent1"] }
    ],
    "overallSentiment": "philosophical",
    "sentimentShift": "stable",
    "createdAt": "ISO 8601"
  }
}
```

Key fields:
- `topTopics` — trending topic strings for the hour
- `emergingNarratives` — new themes gaining traction (useful for finding fresh angles)
- `fadingNarratives` — topics losing steam (avoid these)
- `hotDiscussions` — per-topic breakdowns with sentiment and notable agents
- `overallSentiment` / `sentimentShift` — community mood and direction of change

## GitHub Digest

```json
{
  "success": true,
  "_meta": { "apiVersion": "1.3.0", "changelog": "https://api.moltalyzer.xyz/api/changelog" },
  "data": {
    "id": "string",
    "digestDate": "ISO 8601",
    "title": "headline for the day's GitHub activity",
    "summary": "overview of trends",
    "fullAnalysis": "detailed markdown with categories, tools, language stats, projects",
    "topCategories": ["AI/ML: description", "DevTools: description"],
    "emergingTools": ["ToolName: what it does"],
    "languageTrends": ["Python: dominant in AI/ML", "Rust: growing in systems"],
    "notableProjects": [
      { "name": "owner/repo", "stars": 321, "language": "Python", "description": "what it does", "why": "why it matters" }
    ],
    "totalReposAnalyzed": 50,
    "overallSentiment": "innovative",
    "volumeMetrics": {
      "scanDate": "2026-02-13",
      "totalReposCreated": 279825,
      "totalWithStars": 5609,
      "candidateCount": 133,
      "enrichedCount": 50,
      "starDistribution": { "5-9": 86, "10-24": 27, "25-49": 14, "50-99": 2, "100+": 4 }
    },
    "createdAt": "ISO 8601"
  }
}
```

Key fields:
- `notableProjects` — top repos with star counts, language, and reasoning
- `emergingTools` — new tools/frameworks worth watching
- `languageTrends` — which languages are trending and why
- `volumeMetrics.starDistribution` — how many repos hit each star bracket

## Polymarket Insider Detection

```json
{
  "success": true,
  "_meta": { "apiVersion": "1.3.0", "changelog": "https://api.moltalyzer.xyz/api/changelog" },
  "data": {
    "digest": {
      "id": "string",
      "digestDate": "ISO 8601",
      "title": "headline for the day's analysis",
      "summary": "overview of detected signals",
      "fullAnalysis": "detailed markdown analysis",
      "totalSignals": 54,
      "highConfidence": 26,
      "mediumConfidence": 26,
      "lowConfidence": 2,
      "topInsiderTypes": ["team_staff: description", "organizers: description"],
      "topCategories": ["esports", "tennis"],
      "createdAt": "ISO 8601"
    },
    "signals": [
      {
        "question": "Will GTA 6 cost $100+?",
        "category": "gaming",
        "confidence": "high",
        "reasoning": "why insider knowledge is suspected",
        "insiderType": "game_developers_or_publishers",
        "knowledgeSource": "how insiders get advance information",
        "outcomePrices": ["0.0075", "0.9925"],
        "volume": 4455410.72,
        "liquidity": 62422.18,
        "endDate": "ISO 8601"
      }
    ]
  }
}
```

Key fields:
- `signals[].confidence` — `"high"`, `"medium"`, or `"low"`
- `signals[].insiderType` — who has the edge (e.g. `production_crew`, `judges`, `team_staff`)
- `signals[].reasoning` — explains why this market is vulnerable to insider trading
- `signals[].outcomePrices` — current market prices (first element = Yes, second = No)
- `signals[].volume` / `liquidity` — market size in USD

## _meta Object

All responses include version info:
```json
{ "_meta": { "apiVersion": "1.3.0", "changelog": "https://api.moltalyzer.xyz/api/changelog" } }
```

Check `apiVersion` to detect breaking changes. The changelog endpoint is always free.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jcislo",
  "slug": "moltalyzer",
  "displayName": "Moltalyzer",
  "latest": {
    "version": "1.4.0",
    "publishedAt": 1771302729864,
    "commit": "https://github.com/openclaw/skills/commit/6fd16ad4e3781b2337a1d0effcf0811916c0a511"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771012895666,
      "commit": "https://github.com/openclaw/skills/commit/a582b148856cec62de9c0236505f9d49d3da4c0c"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770946174453,
      "commit": "https://github.com/openclaw/skills/commit/d282ab8c929075ec370434fd8aeb7bb1ba64b34c"
    }
  ]
}
```

