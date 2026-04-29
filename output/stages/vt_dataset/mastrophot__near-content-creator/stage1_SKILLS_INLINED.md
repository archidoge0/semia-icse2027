---
name: near-content-creator
description: Generate NEAR-focused content (threads, market updates, ecosystem news, tutorials).
metadata: {"author":"mastrophot","version":"0.1.0","homepage":"https://github.com/mastrophot/near-content-creator"}
---

# NEAR Content Creator Skill

Generate publication-ready NEAR content in multiple formats for social and educational use.

Implementation entrypoint: `{baseDir}/dist/index.js`

## When to Use

Use this skill when you need:
- Educational social content for NEAR audience (threads).
- Daily NEAR market digest with timestamped metrics.
- Curated ecosystem news with links.
- Tutorial draft for a specific NEAR topic.

## Commands

```python
@skill.command("near_content_thread")
async def generate_thread(topic: str) -> list:
    """Generate educational Twitter thread"""

@skill.command("near_content_update")
async def market_update() -> str:
    """Generate daily market update"""

@skill.command("near_content_news")
async def ecosystem_news() -> list:
    """Compile ecosystem news"""

@skill.command("near_content_tutorial")
async def generate_tutorial(topic: str) -> str:
    """Generate tutorial content"""
```

## Notes

- Market updates include timestamped metrics and are informational only.
- News compilation prefers official NEAR and NEAR-adjacent sources with links, deduplication, and source ranking.
- Tutorials are structured for practical execution, not generic copywriting.
- Thread output is normalized into stable `1/8` ... `8/8` structure for direct publishing.

## [Additional Markdown]

### README.md

# NEAR Content Creator (OpenClaw Skill)

OpenClaw skill that generates NEAR-focused content in four formats:

- Educational threads (`near_content_thread`)
- Daily market updates (`near_content_update`)
- Ecosystem news digests (`near_content_news`)
- Tutorial content (`near_content_tutorial`)

## Install

```bash
npm install
```

## Build

```bash
npm run build
```

## Test

```bash
npm test
```

## Output formats

- `near_content_thread(topic)` -> `string[]`
- `near_content_update()` -> `string`
- `near_content_news()` -> `NewsItem[]`
- `near_content_tutorial(topic)` -> `string`

## Quality guardrails

- Thread output is always normalized to `1/8` ... `8/8`.
- Each thread line is kept within practical social-post length.
- News feed is deduplicated and ranked by source reliability + recency.
- Market update includes a data-quality line to show signal coverage.

## Publishing

Package metadata for MoltHub is in `molthub.json`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mastrophot",
  "slug": "near-content-creator",
  "displayName": "NEAR Content Creator",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771614697145,
    "commit": "https://github.com/openclaw/skills/commit/19e2ccfd2bcb46e17fe9a3dc3eae381cd2352280"
  },
  "history": []
}
```

### molthub.json

```json
{
  "name": "near-content-creator",
  "version": "0.1.0",
  "description": "OpenClaw skill that generates NEAR-focused content: educational threads, daily market updates, ecosystem news, and tutorials.",
  "author": "mastrophot",
  "repository": "https://github.com/mastrophot/near-content-creator",
  "main": "dist/index.js",
  "skills": [
    "near_content_thread",
    "near_content_update",
    "near_content_news",
    "near_content_tutorial"
  ]
}
```

### package.json

```json
{
  "name": "near-content-creator",
  "version": "0.1.0",
  "type": "module",
  "main": "dist/index.js",
  "description": "OpenClaw skill for generating NEAR-focused content: threads, market updates, news, and tutorials.",
  "scripts": {
    "build": "rm -rf dist && tsc",
    "test": "vitest run src/__tests__"
  },
  "keywords": [
    "near",
    "openclaw",
    "content",
    "thread",
    "news"
  ],
  "author": "mastrophot",
  "license": "MIT",
  "dependencies": {
    "node-fetch": "^2.7.0"
  },
  "devDependencies": {
    "@types/node": "^24.3.0",
    "@types/node-fetch": "^2.6.13",
    "typescript": "^5.9.2",
    "vitest": "^4.0.0"
  }
}
```

### src/__tests__/content-creator.test.ts

```typescript
import { beforeEach, describe, expect, it, vi } from 'vitest';
import fetch from 'node-fetch';
import {
  near_content_news,
  near_content_thread,
  near_content_tutorial,
  near_content_update
} from '../content-creator.js';

vi.mock('node-fetch', () => ({
  default: vi.fn()
}));

const mockedFetch = vi.mocked(fetch);

function jsonResponse(body: unknown): any {
  return {
    ok: true,
    json: async () => body,
    text: async () => JSON.stringify(body)
  };
}

function textResponse(body: string): any {
  return {
    ok: true,
    json: async () => ({}),
    text: async () => body
  };
}

describe('near content creator', () => {
  beforeEach(() => {
    mockedFetch.mockReset();
    mockedFetch.mockImplementation(async (url: any) => {
      const target = String(url);

      if (target.includes('coingecko')) {
        return jsonResponse({
          near: {
            usd: 4.2,
            usd_24h_change: 2.5,
            usd_market_cap: 5000000000,
            usd_24h_vol: 350000000
          }
        });
      }

      if (target.includes('rpc.mainnet.near.org')) {
        return jsonResponse({
          result: {
            chain_id: 'mainnet',
            sync_info: { latest_block_height: 123456789 }
          }
        });
      }

      if (target.includes('nearblocks.io/v1/stats')) {
        return jsonResponse({
          stats: [{ active_accounts_24h: 76543 }]
        });
      }

      if (target.includes('near.org/blog/rss.xml')) {
        return textResponse(`
          <rss><channel>
            <item>
              <title>NEAR ecosystem update</title>
              <link>https://near.org/blog/ecosystem-update</link>
              <pubDate>Fri, 20 Feb 2026 10:00:00 GMT</pubDate>
              <description>Major ecosystem progress and updates.</description>
            </item>
            <item>
              <title>NEAR ecosystem update</title>
              <link>https://near.org/blog/ecosystem-update</link>
              <pubDate>Fri, 20 Feb 2026 09:00:00 GMT</pubDate>
              <description>Duplicate item for dedupe test.</description>
            </item>
          </channel></rss>
        `);
      }

      if (target.includes('api.github.com/repos/near/nearcore/releases')) {
        return jsonResponse([
          {
            name: 'nearcore v2.2.0',
            html_url: 'https://github.com/near/nearcore/releases/tag/v2.2.0',
            published_at: '2026-02-19T10:00:00Z',
            body: 'Performance and reliability improvements'
          }
        ]);
      }

      if (target.includes('api.github.com/repos/near/near-api-js/releases')) {
        return jsonResponse([
          {
            name: 'near-api-js v4.1.0',
            html_url: 'https://github.com/near/near-api-js/releases/tag/v4.1.0',
            published_at: '2026-02-18T10:00:00Z',
            body: 'DX updates and fixes'
          }
        ]);
      }

      return {
        ok: false,
        json: async () => ({}),
        text: async () => ''
      } as any;
    });
  });

  it('creates thread format', async () => {
    const out = await near_content_thread('NEAR developer onboarding '.repeat(20));
    expect(out).toHaveLength(8);
    out.forEach((line, i) => {
      expect(line.startsWith(`${i + 1}/8 `)).toBe(true);
      expect(line.length).toBeLessThanOrEqual(280);
    });
  });

  it('creates market update text', async () => {
    const out = await near_content_update();
    expect(out).toContain('NEAR Daily Market Update');
    expect(out).toContain('Price: $4.2');
    expect(out).toContain('Data Quality:');
  });

  it('creates news list', async () => {
    const out = await near_content_news();
    expect(out.length).toBeGreaterThan(0);
    const urls = out.map((i) => i.url);
    expect(new Set(urls).size).toEqual(urls.length);
    expect(urls.some((u) => u.includes('near.org') || u.includes('github.com/near/nearcore'))).toBe(true);
  });

  it('creates tutorial text', async () => {
    const out = await near_content_tutorial('smart contract basics');
    expect(out).toContain('NEAR Tutorial');
    expect(out).toContain('smart contract basics');
  });

  it('returns fallback news when sources are unavailable', async () => {
    mockedFetch.mockImplementation(async () => {
      return {
        ok: false,
        json: async () => ({}),
        text: async () => ''
      } as any;
    });

    const out = await near_content_news();
    expect(out.length).toBeGreaterThan(0);
    expect(out[0].source).toBe('Fallback');
  });
});
```

### src/content-creator.ts

```typescript
import fetch from 'node-fetch';

const COINGECKO_NEAR =
  'https://api.coingecko.com/api/v3/simple/price?ids=near&vs_currencies=usd&include_24hr_change=true&include_market_cap=true&include_24hr_vol=true';
const NEAR_RPC = 'https://rpc.mainnet.near.org';
const NEARBLOCKS_STATS = 'https://api.nearblocks.io/v1/stats';
const THREAD_POST_COUNT = 8;
const MAX_THREAD_POST_LEN = 280;
const NEWS_MAX_ITEMS = 12;

const SOURCE_SCORE: Record<string, number> = {
  'NEAR Blog': 100,
  'NEAR Foundation': 95,
  'near/nearcore releases': 90,
  'near/near-api-js releases': 85,
  Fallback: 1
};

type NewsItem = {
  title: string;
  source: string;
  url: string;
  published_at: string | null;
  summary: string | null;
};

type RankedNewsItem = NewsItem & {
  source_score: number;
  published_ts: number;
};

type Snapshot = {
  price_usd: number | null;
  change_24h_pct: number | null;
  market_cap_usd: number | null;
  volume_24h_usd: number | null;
  chain_id: string | null;
  latest_block_height: number | null;
  active_accounts_24h: number | null;
  quality_score_pct: number;
  missing_signals: string[];
  captured_at: string;
};

async function getJson<T>(url: string, init?: Record<string, unknown>): Promise<T | null> {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 9000);
  try {
    const response = await fetch(url, { ...(init ?? {}), signal: controller.signal } as any);
    if (!response.ok) return null;
    return (await response.json()) as T;
  } catch {
    return null;
  } finally {
    clearTimeout(timeout);
  }
}

async function getText(url: string): Promise<string | null> {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 9000);
  try {
    const response = await fetch(url, { signal: controller.signal } as any);
    if (!response.ok) return null;
    return await response.text();
  } catch {
    return null;
  } finally {
    clearTimeout(timeout);
  }
}

function normalizeTopic(topic: string): string {
  const clean = String(topic ?? '').replace(/\s+/g, ' ').trim();
  return clean ? clean.slice(0, 120) : 'NEAR ecosystem';
}

function fmt(value: number | null, digits: number = 2): string {
  if (value === null || !Number.isFinite(value)) return 'n/a';
  return value.toLocaleString('en-US', { maximumFractionDigits: digits });
}

function trimToLen(text: string, maxLen: number): string {
  if (text.length <= maxLen) {
    return text;
  }
  return `${text.slice(0, maxLen - 1).trimEnd()}…`;
}

function normalizeUrl(url: string): string {
  return url.trim().replace(/\/+$/, '').toLowerCase();
}

function toTimestamp(value: string | null): number {
  if (!value) {
    return 0;
  }
  const ts = Date.parse(value);
  return Number.isFinite(ts) ? ts : 0;
}

function finalizeThread(lines: string[], total: number): string[] {
  const output: string[] = [];
  for (let i = 1; i <= total; i += 1) {
    const raw = lines[i - 1] ?? `Execution note ${i}.`;
    const body = raw.replace(/^\d+\/\d+\s+/, '');
    output.push(trimToLen(`${i}/${total} ${body}`, MAX_THREAD_POST_LEN));
  }
  return output;
}

function decodeHtml(input: string): string {
  return input
    .replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, '$1')
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'");
}

function stripHtml(input: string): string {
  return decodeHtml(input).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
}

function rssTag(block: string, tag: string): string | null {
  const m = block.match(new RegExp(`<${tag}[^>]*>([\\s\\S]*?)<\\/${tag}>`, 'i'));
  return m ? stripHtml(m[1]) : null;
}

function parseRss(xml: string, source: string, limit: number): NewsItem[] {
  const items = xml.match(/<item[\s\S]*?<\/item>/gi) ?? [];
  return items.slice(0, limit).map((it) => ({
    title: rssTag(it, 'title') ?? 'Untitled',
    source,
    url: rssTag(it, 'link') ?? '',
    published_at: rssTag(it, 'pubDate'),
    summary: rssTag(it, 'description')
  }));
}

async function collectRssNews(): Promise<NewsItem[]> {
  const feeds: Array<{ source: string; url: string }> = [
    { source: 'NEAR Blog', url: 'https://near.org/blog/rss.xml' },
    { source: 'NEAR Blog', url: 'https://pages.near.org/blog/rss.xml' },
    { source: 'NEAR Foundation', url: 'https://near.foundation/feed/' }
  ];

  const news: NewsItem[] = [];
  for (const feed of feeds) {
    const xml = await getText(feed.url);
    if (!xml || !xml.includes('<item')) {
      continue;
    }
    news.push(...parseRss(xml, feed.source, 6));
  }
  return news;
}

type GithubRelease = {
  name?: string;
  tag_name?: string;
  html_url?: string;
  published_at?: string;
  body?: string;
};

async function collectGithubReleaseNews(): Promise<NewsItem[]> {
  const endpoints: Array<{ source: string; url: string }> = [
    { source: 'near/nearcore releases', url: 'https://api.github.com/repos/near/nearcore/releases?per_page=3' },
    {
      source: 'near/near-api-js releases',
      url: 'https://api.github.com/repos/near/near-api-js/releases?per_page=3'
    }
  ];

  const items: NewsItem[] = [];
  for (const endpoint of endpoints) {
    const releases = await getJson<GithubRelease[]>(endpoint.url, {
      headers: {
        Accept: 'application/vnd.github+json'
      }
    });
    if (!Array.isArray(releases)) {
      continue;
    }
    for (const release of releases) {
      items.push({
        title: release.name || release.tag_name || 'Release update',
        source: endpoint.source,
        url: release.html_url ?? '',
        published_at: release.published_at ?? null,
        summary: release.body ? stripHtml(release.body).slice(0, 280) : null
      });
    }
  }
  return items;
}

function rankAndDeduplicateNews(items: NewsItem[]): RankedNewsItem[] {
  const dedup = new Map<string, RankedNewsItem>();

  for (const item of items) {
    const title = stripHtml(item.title || '');
    const url = item.url ? normalizeUrl(item.url) : '';
    if (!title || !url) {
      continue;
    }

    const candidate: RankedNewsItem = {
      title: trimToLen(title, 160),
      source: item.source,
      url,
      published_at: item.published_at,
      summary: item.summary ? trimToLen(stripHtml(item.summary), 280) : null,
      source_score: SOURCE_SCORE[item.source] ?? 10,
      published_ts: toTimestamp(item.published_at)
    };

    const key = `${url}|${candidate.title.toLowerCase()}`;
    const existing = dedup.get(key);
    if (!existing) {
      dedup.set(key, candidate);
      continue;
    }

    const existingRank = existing.source_score * 1_000_000_000 + existing.published_ts;
    const candidateRank = candidate.source_score * 1_000_000_000 + candidate.published_ts;
    if (candidateRank > existingRank) {
      dedup.set(key, candidate);
    }
  }

  return [...dedup.values()].sort((a, b) => {
    if (b.source_score !== a.source_score) {
      return b.source_score - a.source_score;
    }
    return b.published_ts - a.published_ts;
  });
}

async function fetchSnapshot(): Promise<Snapshot> {
  const [cg, rpc, stats] = await Promise.all([
    getJson<any>(COINGECKO_NEAR),
    getJson<any>(NEAR_RPC, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ jsonrpc: '2.0', id: 'near-content', method: 'status', params: [] })
    }),
    getJson<any>(NEARBLOCKS_STATS)
  ]);

  const near = cg?.near ?? {};
  const rpcResult = rpc?.result ?? {};
  const row = stats?.stats?.[0] ?? {};

  const priceUsd = Number.isFinite(Number(near.usd)) ? Number(near.usd) : null;
  const change24h = Number.isFinite(Number(near.usd_24h_change)) ? Number(near.usd_24h_change) : null;
  const marketCapUsd = Number.isFinite(Number(near.usd_market_cap)) ? Number(near.usd_market_cap) : null;
  const volume24hUsd = Number.isFinite(Number(near.usd_24h_vol)) ? Number(near.usd_24h_vol) : null;
  const chainId = rpcResult.chain_id ?? null;
  const latestBlockHeight = Number.isFinite(Number(rpcResult?.sync_info?.latest_block_height))
    ? Number(rpcResult.sync_info.latest_block_height)
    : null;
  const activeAccounts24h = Number.isFinite(Number(row.active_accounts_24h)) ? Number(row.active_accounts_24h) : null;

  const signals: Array<{ name: string; value: unknown }> = [
    { name: 'price_usd', value: priceUsd },
    { name: 'change_24h_pct', value: change24h },
    { name: 'market_cap_usd', value: marketCapUsd },
    { name: 'volume_24h_usd', value: volume24hUsd },
    { name: 'chain_id', value: chainId },
    { name: 'latest_block_height', value: latestBlockHeight },
    { name: 'active_accounts_24h', value: activeAccounts24h }
  ];
  const missingSignals = signals.filter((s) => s.value === null).map((s) => s.name);
  const qualityScore = Math.round(((signals.length - missingSignals.length) / signals.length) * 100);

  return {
    price_usd: priceUsd,
    change_24h_pct: change24h,
    market_cap_usd: marketCapUsd,
    volume_24h_usd: volume24hUsd,
    chain_id: chainId,
    latest_block_height: latestBlockHeight,
    active_accounts_24h: activeAccounts24h,
    quality_score_pct: qualityScore,
    missing_signals: missingSignals,
    captured_at: new Date().toISOString()
  };
}

function hashtags(topic: string): string {
  const low = topic.toLowerCase();
  const tags = new Set<string>(['#NEAR', '#NEARProtocol']);
  if (low.includes('defi')) tags.add('#DeFi');
  if (low.includes('ai')) tags.add('#AI');
  if (low.includes('security')) tags.add('#Security');
  if (low.includes('dev') || low.includes('developer')) tags.add('#BuildOnNEAR');
  return [...tags].slice(0, 5).join(' ');
}

export async function near_content_thread(topic: string): Promise<string[]> {
  const t = normalizeTopic(topic);
  const s = await fetchSnapshot();
  const change = s.change_24h_pct === null ? '24h change unavailable' : `24h change ${s.change_24h_pct.toFixed(2)}%`;
  const h = hashtags(t);

  const draft = [
    `${t}: practical NEAR guide for builders and users. ${h}`,
    `Why it matters: ${t} improves clarity, onboarding, and execution speed in the ecosystem.`,
    `Market pulse: NEAR $${fmt(s.price_usd, 3)}, ${change}.`,
    `Network pulse: chain=${s.chain_id ?? 'n/a'}, block=${fmt(s.latest_block_height, 0)}.`,
    `Adoption signal: active accounts (24h) ${fmt(s.active_accounts_24h, 0)}.`,
    'Execution tip: ship a narrow MVP, then iterate weekly from user behavior and support tickets.',
    'Common pitfall: too much scope early. Optimize one repeated user workflow first.',
    `Reply with your ${t} use case and I can outline a 7-day NEAR execution plan.`
  ];

  return finalizeThread(draft, THREAD_POST_COUNT);
}

export async function near_content_update(): Promise<string> {
  const s = await fetchSnapshot();
  const lines = [
    'NEAR Daily Market Update',
    `Timestamp (UTC): ${s.captured_at}`,
    `Price: $${fmt(s.price_usd, 3)}`,
    `24h Change: ${s.change_24h_pct === null ? 'n/a' : `${s.change_24h_pct.toFixed(2)}%`}`,
    `Market Cap: $${fmt(s.market_cap_usd, 0)}`,
    `24h Volume: $${fmt(s.volume_24h_usd, 0)}`,
    `Chain: ${s.chain_id ?? 'n/a'}`,
    `Latest Block: ${fmt(s.latest_block_height, 0)}`,
    `Active Accounts (24h): ${fmt(s.active_accounts_24h, 0)}`,
    `Data Quality: ${s.quality_score_pct}% (${7 - s.missing_signals.length}/7 signals available)`,
    'Note: informational update, not financial advice.'
  ];
  if (s.missing_signals.length > 0) {
    lines.push(`Missing Signals: ${s.missing_signals.join(', ')}`);
  }
  return lines.join('\n');
}

export async function near_content_news(): Promise<NewsItem[]> {
  const [rssNews, githubNews] = await Promise.all([collectRssNews(), collectGithubReleaseNews()]);
  const ranked = rankAndDeduplicateNews([...rssNews, ...githubNews]);
  if (ranked.length > 0) {
    return ranked.slice(0, NEWS_MAX_ITEMS).map(({ source_score: _, published_ts: __, ...item }) => item);
  }

  return [
    {
      title: 'Fallback: NEAR Blog updates',
      source: 'Fallback',
      url: 'https://near.org/blog',
      published_at: null,
      summary: 'Used when feed endpoints are temporarily unavailable.'
    },
    {
      title: 'Fallback: nearcore releases',
      source: 'Fallback',
      url: 'https://github.com/near/nearcore/releases',
      published_at: null,
      summary: 'Fallback source for ecosystem technical updates.'
    }
  ];
}

export async function near_content_tutorial(topic: string): Promise<string> {
  const t = normalizeTopic(topic);
  return `# NEAR Tutorial: ${t}

## Goal
Build a practical ${t} flow on NEAR with one measurable outcome.

## Prerequisites
- NEAR wallet
- Node.js 18+
- Basic transaction/account understanding

## Step 1: Scope
Pick one user action and one success metric.

## Step 2: Environment
\`\`\`bash
npm install near-api-js
\`\`\`

## Step 3: Core path
Implement a minimal end-to-end flow: input -> validation -> action -> output.

## Step 4: Reliability
Add input validation, retry policy, and structured error logs.

## Step 5: Real scenarios
Test happy path, invalid input, and temporary RPC outage.

## Step 6: Ship and iterate
Publish changelog, collect feedback, prioritize reliability improvements first.
`;
}
```

### src/index.ts

```typescript
export * from './content-creator.js';
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "outDir": "dist",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true
  },
  "include": ["src/**/*.ts"],
  "exclude": ["src/__tests__/**/*"]
}
```

