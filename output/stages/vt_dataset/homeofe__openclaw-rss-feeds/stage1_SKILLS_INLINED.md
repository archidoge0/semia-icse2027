---
name: openclaw-rss-feeds
description: "RSS/Atom feed digest with optional CVE enrichment, Ghost CMS drafts, and channel notifications"
---

# @elvatis_com/openclaw-rss-feeds

OpenClaw plugin for RSS and Atom security digests with optional NVD CVE enrichment, Ghost CMS draft publishing, and channel notifications.

## Installation

```bash
npm install @elvatis_com/openclaw-rss-feeds
```

Then enable the plugin in your OpenClaw plugin config.

## Configuration

The plugin schema is defined in `openclaw.plugin.json`.

Example with all supported options:

```json
{
  "plugins": {
    "openclaw-rss-feeds": {
      "feeds": [
        {
          "id": "fortinet",
          "name": "Fortinet PSIRT",
          "url": "https://www.fortiguard.com/rss/ir.xml",
          "keywords": ["fortinet", "fortigate", "fortios"],
          "enrichCve": true,
          "cvssThreshold": 7,
          "tags": ["fortinet", "security", "digest"],
          "docsUrlTemplate": "https://docs.fortinet.com/product/{product}/{version}/release-notes",
          "productHighlightPattern": "Forti(?:Gate|OS|Analyzer|Manager|Client|Proxy)"
        },
        {
          "id": "m365",
          "name": "Microsoft 365 Message Center",
          "url": "https://www.microsoft.com/en-us/microsoft-365/roadmap?filters=&searchterms=&rss=1",
          "keywords": ["security", "vulnerability", "defender"],
          "enrichCve": true,
          "cvssThreshold": 6.5,
          "tags": ["microsoft-365", "security"]
        },
        {
          "id": "bsi",
          "name": "BSI CERT-Bund",
          "url": "https://wid.cert-bund.de/portal/wid/securityadvisory?rss",
          "keywords": ["kritisch", "critical", "cve"],
          "enrichCve": false,
          "tags": ["bsi", "cert-bund"]
        },
        {
          "id": "heise-security",
          "name": "Heise Security",
          "url": "https://www.heise.de/security/rss/news-atom.xml",
          "keywords": ["cve", "security", "ransomware"],
          "enrichCve": false,
          "tags": ["heise", "security-news"]
        }
      ],
      "schedule": "0 9 1 * *",
      "lookbackDays": 31,
      "ghost": {
        "url": "https://blog.example.com",
        "adminKey": "<ghost-admin-key-id>:<ghost-admin-key-secret-hex>"
      },
      "notify": [
        "whatsapp:<phone>",
        "telegram:123456789"
      ],
      "nvdApiKey": "<nvd-api-key-optional>"
    }
  }
}
```

## Usage

### Automatic run via cron schedule

If `schedule` is set, the plugin registers a scheduler and runs automatically.

Example:

- `0 9 1 * *` runs at 09:00 on day 1 of every month
- `0 8 * * 1` runs every Monday at 08:00

### Manual run via tool

You can trigger digest generation manually with the registered tool:

- Tool name: `rss_run_digest`
- Optional parameter: `dryRun: true`

`dryRun` fetches and formats the digest but skips Ghost publishing and notifications.

## CVE Enrichment

If a feed has `enrichCve: true`, the plugin calls the NVD CVE API and enriches the digest with:

- CVE ID
- CVSS score (filtered by `cvssThreshold`)
- CVE description
- Link to NVD details

Notes:

- CVE enrichment is keyword-driven via each feed's `keywords`
- Requests are rate-limited between keyword lookups
- NVD failures are handled as non-fatal, feed processing continues

## Ghost CMS Integration

If `ghost` is configured, the digest is published as a draft post through the Ghost Admin API.

Implementation details:

- HS256 JWT is generated from `adminKey` (`id:secret` format)
- API endpoint: `/ghost/api/admin/posts/?source=html`
- Digest is sent as HTML body
- Tags are merged from all configured feed `tags`

If Ghost fails, digest generation still succeeds and the error is reported in result metadata and optional notifications.

## Notifications

If `notify` contains targets (format `channel:target`), a summary notification is sent after the run.

Example targets:

- `whatsapp:<phone>`
- `telegram:123456789`
- `discord:#security`

## Development

```bash
npm install
npx tsc --noEmit
npm test
npm run build
```

## License

MIT

## [Additional Markdown]

### README.md

# @elvatis_com/openclaw-rss-feeds

OpenClaw plugin for RSS and Atom security digests with optional NVD CVE enrichment, Ghost CMS draft publishing, and channel notifications.

## Installation

```bash
npm install @elvatis_com/openclaw-rss-feeds
```

Then enable the plugin in your OpenClaw plugin config.

## Configuration

The plugin schema is defined in `openclaw.plugin.json`.

Example with all supported options:

```json
{
  "plugins": {
    "openclaw-rss-feeds": {
      "feeds": [
        {
          "id": "fortinet",
          "name": "Fortinet PSIRT",
          "url": "https://www.fortiguard.com/rss/ir.xml",
          "keywords": ["fortinet", "fortigate", "fortios"],
          "enrichCve": true,
          "cvssThreshold": 7,
          "tags": ["fortinet", "security", "digest"],
          "docsUrlTemplate": "https://docs.fortinet.com/product/{product}/{version}/release-notes",
          "productHighlightPattern": "Forti(?:Gate|OS|Analyzer|Manager|Client|Proxy)"
        },
        {
          "id": "m365",
          "name": "Microsoft 365 Message Center",
          "url": "https://www.microsoft.com/en-us/microsoft-365/roadmap?filters=&searchterms=&rss=1",
          "keywords": ["security", "vulnerability", "defender"],
          "enrichCve": true,
          "cvssThreshold": 6.5,
          "tags": ["microsoft-365", "security"]
        },
        {
          "id": "bsi",
          "name": "BSI CERT-Bund",
          "url": "https://wid.cert-bund.de/portal/wid/securityadvisory?rss",
          "keywords": ["kritisch", "critical", "cve"],
          "enrichCve": false,
          "tags": ["bsi", "cert-bund"]
        },
        {
          "id": "heise-security",
          "name": "Heise Security",
          "url": "https://www.heise.de/security/rss/news-atom.xml",
          "keywords": ["cve", "security", "ransomware"],
          "enrichCve": false,
          "tags": ["heise", "security-news"]
        }
      ],
      "schedule": "0 9 1 * *",
      "lookbackDays": 31,
      "ghost": {
        "url": "https://blog.example.com",
        "adminKey": "<ghost-admin-key-id>:<ghost-admin-key-secret-hex>"
      },
      "notify": [
        "whatsapp:<phone>",
        "telegram:123456789"
      ],
      "nvdApiKey": "<nvd-api-key-optional>"
    }
  }
}
```

## Usage

### Automatic run via cron schedule

If `schedule` is set, the plugin registers a scheduler and runs automatically.

Example:

- `0 9 1 * *` runs at 09:00 on day 1 of every month
- `0 8 * * 1` runs every Monday at 08:00

### Manual run via tool

You can trigger digest generation manually with the registered tool:

- Tool name: `rss_run_digest`
- Optional parameter: `dryRun: true`

`dryRun` fetches and formats the digest but skips Ghost publishing and notifications.

## CVE Enrichment

If a feed has `enrichCve: true`, the plugin calls the NVD CVE API and enriches the digest with:

- CVE ID
- CVSS score (filtered by `cvssThreshold`)
- CVE description
- Link to NVD details

Notes:

- CVE enrichment is keyword-driven via each feed's `keywords`
- Requests are rate-limited between keyword lookups
- NVD failures are handled as non-fatal, feed processing continues

## Ghost CMS Integration

If `ghost` is configured, the digest is published as a draft post through the Ghost Admin API.

Implementation details:

- HS256 JWT is generated from `adminKey` (`id:secret` format)
- API endpoint: `/ghost/api/admin/posts/?source=html`
- Digest is sent as HTML body
- Tags are merged from all configured feed `tags`

If Ghost fails, digest generation still succeeds and the error is reported in result metadata and optional notifications.

## Notifications

If `notify` contains targets (format `channel:target`), a summary notification is sent after the run.

Example targets:

- `whatsapp:<phone>`
- `telegram:123456789`
- `discord:#security`

## Development

```bash
npm install
npx tsc --noEmit
npm test
npm run build
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "homeofe",
  "slug": "openclaw-rss-feeds",
  "displayName": "OpenClaw RSS Feeds",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771953489928,
    "commit": "https://github.com/openclaw/skills/commit/5fcaa6e3885972dafeee5b23429808c2af72e040"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1771857301034,
      "commit": "https://github.com/openclaw/skills/commit/763875926a96de7d917f266f8a7c358b5efb196f"
    }
  ]
}
```

### openclaw.plugin.json

```json
{
  "id": "openclaw-rss-feeds",
  "name": "RSS Feeds",
  "description": "RSS/Atom feed digest with optional CVE enrichment, Ghost CMS drafts, and channel notifications",
  "version": "0.1.2",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "feeds": {
        "type": "array",
        "description": "List of RSS/Atom feeds to monitor",
        "items": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "id": { "type": "string", "description": "Unique feed identifier" },
            "name": { "type": "string", "description": "Human-readable feed name" },
            "url": { "type": "string", "description": "RSS/Atom feed URL" },
            "keywords": {
              "type": "array",
              "items": { "type": "string" },
              "description": "Keywords to filter feed items (empty = all items)"
            },
            "enrichCve": {
              "type": "boolean",
              "default": false,
              "description": "Enable NVD CVE enrichment for this feed"
            },
            "cvssThreshold": {
              "type": "number",
              "default": 6.5,
              "description": "Minimum CVSS score for CVE inclusion (only if enrichCve=true)"
            },
            "tags": {
              "type": "array",
              "items": { "type": "string" },
              "description": "Ghost post tags for this feed's digest"
            }
          },
          "required": ["id", "name", "url"]
        }
      },
      "schedule": {
        "type": "string",
        "description": "Cron expression for automatic digest (empty = manual only), e.g. '0 9 1 * *'"
      },
      "lookbackDays": {
        "type": "number",
        "default": 31,
        "description": "Number of days to look back for feed items"
      },
      "ghost": {
        "type": "object",
        "additionalProperties": false,
        "description": "Ghost CMS configuration for draft publishing",
        "properties": {
          "url": { "type": "string", "description": "Ghost site URL (e.g. https://blog.example.com)" },
          "adminKey": { "type": "string", "description": "Ghost Admin API key (format: id:secret)" }
        },
        "required": ["url", "adminKey"]
      },
      "notify": {
        "type": "array",
        "items": { "type": "string" },
        "description": "Notification targets (format: channel:target, e.g. 'whatsapp:<phone>')"
      },
      "nvdApiKey": {
        "type": "string",
        "description": "NVD API key for higher rate limits (optional, free from nvd.nist.gov)"
      }
    },
    "required": ["feeds"]
  },
  "uiHints": {
    "ghost.adminKey": { "label": "Ghost Admin Key", "sensitive": true },
    "nvdApiKey": { "label": "NVD API Key", "sensitive": true }
  }
}
```

### package.json

```json
{
  "name": "@elvatis_com/openclaw-rss-feeds",
  "version": "0.1.2",
  "description": "OpenClaw plugin — RSS/Atom feed digest with CVE enrichment and Ghost CMS drafts",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "test": "vitest run",
    "test:watch": "vitest"
  },
  "keywords": ["openclaw", "openclaw-plugin", "rss", "feeds", "cve", "security", "digest", "ghost"],
  "author": "Elvatis <hello@example.invalid>",
  "license": "MIT",
  "openclaw": {
    "extensions": ["./dist/index.js"]
  },
  "dependencies": {
    "jsonwebtoken": "^9.0.0",
    "node-cron": "^3.0.0",
    "rss-parser": "^3.13.0"
  },
  "devDependencies": {
    "@types/jest": "^29.0.0",
    "@types/jsonwebtoken": "^9.0.0",
    "@types/node": "^20.0.0",
    "@types/node-cron": "^3.0.0",
    "typescript": "^5.0.0",
    "vitest": "^1.0.0"
  }
}
```

### src/__tests__/cveFetcher.test.ts

```typescript
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { fetchCves } from '../cveFetcher';

describe('fetchCves', () => {
  const originalFetch = global.fetch;
  const originalSetTimeout = global.setTimeout;

  beforeEach(() => {
    vi.restoreAllMocks();
    global.setTimeout = ((cb: (...args: unknown[]) => void) => {
      cb();
      return 0 as unknown as NodeJS.Timeout;
    }) as typeof setTimeout;
  });

  afterEach(() => {
    global.fetch = originalFetch;
    global.setTimeout = originalSetTimeout;
  });

  it('filters by CVSS threshold, vendor match, and deduplicates across keywords', async () => {
    global.fetch = vi.fn().mockResolvedValue({
      ok: true,
      json: async () => ({
        vulnerabilities: [
          {
            cve: {
              id: 'CVE-2026-0001',
              descriptions: [{ lang: 'en', value: 'Fortinet product allows remote attacker.' }],
              metrics: { cvssMetricV31: [{ cvssData: { baseScore: 9.1 } }] },
              configurations: [{ nodes: [{ cpeMatch: [{ criteria: 'cpe:2.3:a:fortinet:fortios:*:*:*:*:*:*:*:*' }] }] }],
            },
          },
          {
            cve: {
              id: 'CVE-2026-0002',
              descriptions: [{ lang: 'en', value: 'Fortinet info leak.' }],
              metrics: { cvssMetricV31: [{ cvssData: { baseScore: 5.0 } }] },
            },
          },
          {
            cve: {
              id: 'CVE-2026-0003',
              descriptions: [{ lang: 'en', value: 'Unrelated vendor issue.' }],
              metrics: { cvssMetricV31: [{ cvssData: { baseScore: 9.8 } }] },
            },
          },
          {
            cve: {
              id: 'CVE-2026-0001',
              descriptions: [{ lang: 'en', value: 'Duplicate entry should be deduped.' }],
              metrics: { cvssMetricV31: [{ cvssData: { baseScore: 9.1 } }] },
            },
          },
        ],
      }),
    } as Response);

    const results = await fetchCves(
      ['fortinet', 'fortios'],
      new Date('2026-02-01T00:00:00.000Z'),
      new Date('2026-03-01T00:00:00.000Z'),
      7.0,
      'fortinet-feed',
      'test-api-key'
    );

    expect(results).toHaveLength(1);
    expect(results[0]).toMatchObject({
      id: 'CVE-2026-0001',
      score: 9.1,
      feedId: 'fortinet-feed',
      url: 'https://nvd.nist.gov/vuln/detail/CVE-2026-0001',
    });

    expect(global.fetch).toHaveBeenCalledTimes(2);
    const callUrl = (global.fetch as ReturnType<typeof vi.fn>).mock.calls[0][0] as string;
    expect(callUrl).toContain('keywordSearch=fortinet');
    const firstOptions = (global.fetch as ReturnType<typeof vi.fn>).mock.calls[0][1] as RequestInit;
    expect((firstOptions.headers as Record<string, string>).apiKey).toBe('test-api-key');
  });

  it('continues on NVD API errors and returns partial results', async () => {
    global.fetch = vi
      .fn()
      .mockResolvedValueOnce({ ok: false, status: 503 } as Response)
      .mockResolvedValueOnce({
        ok: true,
        json: async () => ({
          vulnerabilities: [
            {
              cve: {
                id: 'CVE-2026-0100',
                descriptions: [{ lang: 'en', value: 'Microsoft product vulnerability.' }],
                metrics: { cvssMetricV30: [{ cvssData: { baseScore: 8.0 } }] },
              },
            },
          ],
        }),
      } as Response);

    const results = await fetchCves(
      ['fortinet', 'microsoft'],
      new Date('2026-02-01T00:00:00.000Z'),
      new Date('2026-03-01T00:00:00.000Z'),
      7.0,
      'mixed-feed'
    );

    expect(results).toHaveLength(1);
    expect(results[0].id).toBe('CVE-2026-0100');
  });
});
```

### src/__tests__/fetcher.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest';

const parseURLMock = vi.fn();

vi.mock('rss-parser', () => {
  return {
    default: vi.fn().mockImplementation(() => ({
      parseURL: parseURLMock,
    })),
  };
});

import { fetchFeed } from '../fetcher';
import type { FeedConfig } from '../types';

describe('fetchFeed', () => {
  beforeEach(() => {
    parseURLMock.mockReset();
  });

  it('filters by date and keywords, deduplicates, and builds firmware/docs metadata', async () => {
    parseURLMock.mockResolvedValue({
      items: [
        {
          title: 'FortiGate 7.4.2 release notes',
          link: 'https://example.com/a',
          isoDate: '2026-02-10T10:00:00.000Z',
          contentSnippet: 'critical security fix',
        },
        {
          title: 'FortiGate 7.4.2 release notes',
          link: 'https://example.com/a',
          isoDate: '2026-02-10T10:00:00.000Z',
          contentSnippet: 'critical security fix',
        },
        {
          title: 'FortiGate 7.4.4 release notes',
          link: 'https://example.com/b',
          isoDate: '2026-02-12T10:00:00.000Z',
          contentSnippet: 'critical patch release',
        },
        {
          title: 'FortiAnalyzer 7.0.0 release notes',
          link: 'https://example.com/c',
          isoDate: '2026-01-01T10:00:00.000Z',
          contentSnippet: 'critical but too old',
        },
        {
          title: 'General advisory',
          link: 'https://example.com/d',
          isoDate: '2026-02-11T10:00:00.000Z',
          contentSnippet: 'informational only',
        },
      ],
    });

    const feed: FeedConfig = {
      id: 'fortinet',
      name: 'Fortinet',
      url: 'https://example.com/rss.xml',
      keywords: ['critical'],
      docsUrlTemplate: 'https://docs.example.com/{product}/{version}',
    };

    const startDate = new Date('2026-02-01T00:00:00.000Z');
    const endDate = new Date('2026-03-01T00:00:00.000Z');

    const result = await fetchFeed(feed, startDate, endDate);

    expect(result.items).toHaveLength(2);
    expect(result.items.map(i => i.link)).toEqual([
      'https://example.com/a',
      'https://example.com/b',
    ]);

    expect(result.firmware).toHaveLength(2);
    expect(result.firmware[0]).toMatchObject({
      product: 'FORTIGATE',
      version: '7.4.4',
      type: 'Feature',
      docsUrl: 'https://docs.example.com/fortigate/7.4.4',
    });
    expect(result.firmware[1]).toMatchObject({
      product: 'FORTIGATE',
      version: '7.4.2',
      type: 'Feature',
      docsUrl: 'https://docs.example.com/fortigate/7.4.2',
    });

    expect(parseURLMock).toHaveBeenCalledWith('https://example.com/rss.xml');
  });

  it('returns empty arrays for empty feeds', async () => {
    parseURLMock.mockResolvedValue({ items: [] });

    const result = await fetchFeed(
      {
        id: 'empty',
        name: 'Empty Feed',
        url: 'https://example.com/empty.xml',
      },
      new Date('2026-02-01T00:00:00.000Z'),
      new Date('2026-03-01T00:00:00.000Z')
    );

    expect(result.items).toEqual([]);
    expect(result.firmware).toEqual([]);
  });
});
```

### src/__tests__/formatter.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { formatDigestBody } from '../formatter';
import type { FeedResult } from '../types';

describe('formatDigestBody', () => {
  it('renders feed sections, escapes html, and includes combined CVE section', () => {
    const feedResults: FeedResult[] = [
      {
        feedId: 'f1',
        feedName: 'Fortinet <Feed>',
        enrichCve: true,
        productHighlightPattern: 'FortiGate',
        items: [
          {
            title: 'General <News>',
            link: 'https://example.com/news',
            pubDate: new Date('2026-02-10T10:00:00.000Z'),
            feedId: 'f1',
            feedName: 'Fortinet <Feed>',
          },
        ],
        firmware: [
          {
            product: 'FORTIGATE',
            version: '7.4.2',
            type: 'Feature',
            pubDate: '2026-02-10T10:00:00.000Z',
            docsUrl: 'https://docs.example.com/fortigate/7.4.2',
            feedId: 'f1',
            feedName: 'Fortinet <Feed>',
          },
        ],
        cves: [
          {
            id: 'CVE-2026-1111',
            score: 9.2,
            description: 'FortiGate allows remote attacker to execute code <script>',
            url: 'https://nvd.nist.gov/vuln/detail/CVE-2026-1111',
            feedId: 'f1',
          },
        ],
      },
      {
        feedId: 'f2',
        feedName: 'BSI',
        items: [],
        firmware: [],
        cves: [
          {
            id: 'CVE-2026-2222',
            score: 7.5,
            description: 'BSI related issue',
            url: 'https://nvd.nist.gov/vuln/detail/CVE-2026-2222',
            feedId: 'f2',
          },
        ],
      },
    ];

    const html = formatDigestBody(feedResults, {
      startDate: new Date('2026-02-01T00:00:00.000Z'),
      endDate: new Date('2026-03-01T00:00:00.000Z'),
      generatedAt: new Date('2026-03-01T09:00:00.000Z'),
    });

    expect(html).toContain('Digest Summary');
    expect(html).toContain('Feeds monitored: <strong>2</strong>');
    expect(html).toContain('Fortinet &lt;Feed&gt;');
    expect(html).toContain('General &lt;News&gt;');
    expect(html).toContain('Documentation');
    expect(html).toContain('CVE-2026-1111');
    expect(html).toContain('All CVEs — Combined View');

    expect(html).not.toContain('<script>');
    expect(html).toContain('&lt;script&gt;');
  });
});
```

### src/__tests__/ghostPublisher.test.ts

```typescript
import { describe, it, expect, vi, afterEach } from 'vitest';
import jwt from 'jsonwebtoken';
import { publishDraft } from '../ghostPublisher';

describe('publishDraft', () => {
  const originalFetch = global.fetch;

  afterEach(() => {
    global.fetch = originalFetch;
    vi.restoreAllMocks();
  });

  it('generates valid Ghost JWT and posts draft payload', async () => {
    const fetchMock = vi.fn().mockResolvedValue({
      ok: true,
      json: async () => ({
        posts: [{ id: 'post_1', url: 'https://blog.example.com/p/post_1/' }],
      }),
    } as Response);
    global.fetch = fetchMock;

    const keyId = 'abcd1234';
    const hexSecret = '00112233445566778899aabbccddeeff';

    const result = await publishDraft(
      {
        url: 'https://blog.example.com/',
        adminKey: `${keyId}:${hexSecret}`,
      },
      'Digest title',
      '<h1>Hello</h1>',
      [{ name: 'security' }],
      'excerpt'
    );

    expect(result.success).toBe(true);
    expect(result.postId).toBe('post_1');

    expect(fetchMock).toHaveBeenCalledTimes(1);
    const [url, options] = fetchMock.mock.calls[0] as [string, RequestInit];
    expect(url).toBe('https://blog.example.com/ghost/api/admin/posts/?source=html');
    expect(options.method).toBe('POST');

    const auth = (options.headers as Record<string, string>).Authorization;
    expect(auth.startsWith('Ghost ')).toBe(true);

    const token = auth.replace('Ghost ', '');
    const decoded = jwt.verify(token, Buffer.from(hexSecret, 'hex'), {
      algorithms: ['HS256'],
      audience: '/admin/',
    }) as jwt.JwtPayload;

    expect(decoded.aud).toBe('/admin/');

    const decodedComplete = jwt.decode(token, { complete: true }) as {
      header: { kid: string };
    };
    expect(decodedComplete.header.kid).toBe(keyId);

    const body = JSON.parse(options.body as string) as { posts: Array<{ title: string; status: string; custom_excerpt?: string }> };
    expect(body.posts[0].title).toBe('Digest title');
    expect(body.posts[0].status).toBe('draft');
    expect(body.posts[0].custom_excerpt).toBe('excerpt');
  });

  it('fails gracefully when admin key format is invalid', async () => {
    const result = await publishDraft(
      {
        url: 'https://blog.example.com',
        adminKey: 'invalid-key',
      },
      'Title',
      '<p>Body</p>'
    );

    expect(result.success).toBe(false);
    expect(result.error).toContain('adminKey must be in format');
  });
});
```

### src/cveFetcher.ts

```typescript
// @elvatis/openclaw-rss-feeds — NVD CVE API v2.0 fetcher
import type { CveEntry } from './types';

const NVD_API_BASE = 'https://services.nvd.nist.gov/rest/json/cves/2.0';

// Sleep helper for rate limiting
function sleep(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms));
}

// Format a Date for NVD API: "YYYY-MM-DDTHH:mm:ss.sss"
function toNvdDate(d: Date): string {
  return d.toISOString().replace('Z', '');
}

interface NvdVulnerability {
  cve: {
    id: string;
    descriptions: Array<{ lang: string; value: string }>;
    metrics?: {
      cvssMetricV31?: Array<{ cvssData: { baseScore: number } }>;
      cvssMetricV30?: Array<{ cvssData: { baseScore: number } }>;
      cvssMetricV2?: Array<{ cvssData: { baseScore: number } }>;
    };
    configurations?: Array<{
      nodes: Array<{
        cpeMatch?: Array<{ criteria?: string }>;
      }>;
    }>;
  };
}

interface NvdApiResponse {
  vulnerabilities?: NvdVulnerability[];
  totalResults?: number;
  resultsPerPage?: number;
  startIndex?: number;
}

function extractScore(vuln: NvdVulnerability): number | undefined {
  const metrics = vuln.cve.metrics;
  if (!metrics) return undefined;

  if (metrics.cvssMetricV31 && metrics.cvssMetricV31.length > 0) {
    return metrics.cvssMetricV31[0].cvssData.baseScore;
  }
  if (metrics.cvssMetricV30 && metrics.cvssMetricV30.length > 0) {
    return metrics.cvssMetricV30[0].cvssData.baseScore;
  }
  if (metrics.cvssMetricV2 && metrics.cvssMetricV2.length > 0) {
    return metrics.cvssMetricV2[0].cvssData.baseScore;
  }
  return undefined;
}

function isVendorMatch(vuln: NvdVulnerability, keywords: string[]): boolean {
  const cve = vuln.cve;
  const desc = cve.descriptions.find(d => d.lang === 'en')?.value ?? '';

  // Check description
  for (const kw of keywords) {
    if (desc.toLowerCase().includes(kw.toLowerCase())) return true;
  }

  // Check CPE configurations
  for (const cfg of cve.configurations ?? []) {
    for (const node of cfg.nodes) {
      for (const cpe of node.cpeMatch ?? []) {
        const criteria = cpe.criteria ?? '';
        for (const kw of keywords) {
          if (criteria.toLowerCase().includes(`:${kw.toLowerCase()}:`)) return true;
        }
      }
    }
  }

  return false;
}

export async function fetchCves(
  keywords: string[],
  startDate: Date,
  endDate: Date,
  cvssThreshold: number,
  feedId: string,
  apiKey?: string
): Promise<CveEntry[]> {
  if (!keywords || keywords.length === 0) return [];

  const cves: CveEntry[] = [];
  const seen = new Set<string>();

  for (const keyword of keywords) {
    try {
      const params = new URLSearchParams({
        keywordSearch: keyword,
        pubStartDate: toNvdDate(startDate),
        pubEndDate: toNvdDate(endDate),
      });

      const url = `${NVD_API_BASE}?${params.toString()}`;
      const headers: Record<string, string> = {
        'Content-Type': 'application/json',
      };
      if (apiKey) {
        headers['apiKey'] = apiKey;
      }

      const response = await fetch(url, {
        headers,
        signal: AbortSignal.timeout(30000),
      });

      if (!response.ok) {
        console.warn(`[cveFetcher] NVD API returned ${response.status} for keyword "${keyword}"`);
        // Still sleep to respect rate limits
        await sleep(6000);
        continue;
      }

      const data = (await response.json()) as NvdApiResponse;
      const vulns = data.vulnerabilities ?? [];

      for (const vuln of vulns) {
        const cveId = vuln.cve.id;
        if (seen.has(cveId)) continue;

        const score = extractScore(vuln);
        if (score === undefined || score < cvssThreshold) continue;

        // Vendor/keyword matching via description OR CPE
        if (!isVendorMatch(vuln, keywords)) continue;

        seen.add(cveId);

        const description =
          vuln.cve.descriptions.find(d => d.lang === 'en')?.value ?? '';

        cves.push({
          id: cveId,
          score,
          description,
          url: `https://nvd.nist.gov/vuln/detail/${cveId}`,
          feedId,
        });
      }

      // Rate limit: 6s between requests (NVD recommendation)
      await sleep(6000);
    } catch (err) {
      // Non-fatal: log and continue
      console.warn(`[cveFetcher] Failed to fetch CVEs for keyword "${keyword}":`, err);
      // Still sleep to avoid hammering NVD on retry scenarios
      await sleep(6000);
    }
  }

  // Sort by score descending
  cves.sort((a, b) => b.score - a.score);

  return cves;
}
```

### src/fetcher.ts

```typescript
// @elvatis/openclaw-rss-feeds — RSS/Atom feed fetcher
import Parser from 'rss-parser';
import type { FeedConfig, FeedItem, FirmwareEntry } from './types';

// Determine firmware release type from version string
function getFirmwareType(version: string): 'Major' | 'Feature' | 'Patch' {
  const parts = version.split('.');
  const lastPart = parts[parts.length - 1];
  if (lastPart === '0') return 'Major';
  if (lastPart === '2' || lastPart === '4') return 'Feature';
  return 'Patch';
}

// Extract version from a title string (e.g. "FortiGate 7.4.2" → "7.4.2")
function extractVersion(title: string): string | undefined {
  const match = title.match(/(\d+\.\d+\.\d+(?:\.\d+)?)/);
  return match ? match[1] : undefined;
}

// Extract product slug from title (e.g. "FortiGate" → "fortigate")
function extractProduct(title: string): string {
  const match = title.match(/^([A-Za-z]+(?:-[A-Za-z0-9]+)?)/);
  return match ? match[1].toLowerCase() : 'unknown';
}

// Build a documentation URL from a template, substituting {product} and {version}
function buildDocsUrl(template: string, product: string, version: string): string {
  return template
    .replace(/\{product\}/g, product)
    .replace(/\{version\}/g, version);
}

// Check if a title/content matches any of the configured keywords (case-insensitive)
function matchesKeywords(text: string, keywords?: string[]): boolean {
  if (!keywords || keywords.length === 0) return true;
  const lower = text.toLowerCase();
  return keywords.some(kw => lower.includes(kw.toLowerCase()));
}

export interface FetchFeedResult {
  items: FeedItem[];
  firmware: FirmwareEntry[];
}

export async function fetchFeed(
  feedConfig: FeedConfig,
  startDate: Date,
  endDate: Date
): Promise<FetchFeedResult> {
  type CustomItem = {
    'content:encoded'?: string;
    'dc:date'?: string;
  };

  const parser = new Parser<Record<string, unknown>, CustomItem>({
    customFields: {
      item: ['content:encoded', 'dc:date'],
    },
    timeout: 20000,
  });

  const feed = await parser.parseURL(feedConfig.url);

  const items: FeedItem[] = [];
  const firmware: FirmwareEntry[] = [];
  const seenKeys = new Set<string>();

  for (const raw of feed.items) {
    const title = (raw.title ?? '').trim();
    const link = (raw.link ?? '').trim();
    const content = (raw['content:encoded'] ?? raw.content ?? raw.contentSnippet ?? '').trim() as string;

    // Resolve publication date
    let pubDate: Date | undefined;
    if (raw.isoDate) {
      pubDate = new Date(raw.isoDate);
    } else if (raw.pubDate) {
      pubDate = new Date(raw.pubDate as string);
    } else if ((raw as Record<string, unknown>)['dc:date']) {
      pubDate = new Date((raw as Record<string, unknown>)['dc:date'] as string);
    }

    if (!pubDate || isNaN(pubDate.getTime())) continue;
    if (pubDate < startDate || pubDate >= endDate) continue;

    // Keyword filtering (title + content)
    const searchText = `${title} ${content}`;
    if (!matchesKeywords(searchText, feedConfig.keywords)) continue;

    // Dedup by title+link
    const dedupKey = `${title}::${link}`;
    if (seenKeys.has(dedupKey)) continue;
    seenKeys.add(dedupKey);

    const version = extractVersion(title);
    const rawProduct = extractProduct(title);

    const item: FeedItem = {
      title,
      link,
      pubDate,
      version,
      product: rawProduct,
      content,
      feedId: feedConfig.id,
      feedName: feedConfig.name,
    };

    // If the item has a version, treat it as a firmware/release entry
    if (version) {
      const firmwareKey = `${rawProduct}-${version}`;
      if (!seenKeys.has(firmwareKey)) {
        seenKeys.add(firmwareKey);

        // Build docs URL from template if configured
        const docsUrl = feedConfig.docsUrlTemplate
          ? buildDocsUrl(feedConfig.docsUrlTemplate, rawProduct, version)
          : undefined;

        firmware.push({
          product: rawProduct.toUpperCase(),
          version,
          type: getFirmwareType(version),
          pubDate: pubDate.toISOString(),
          docsUrl,
          feedId: feedConfig.id,
          feedName: feedConfig.name,
        });

        item.docsUrl = docsUrl;
      }
    }

    items.push(item);
  }

  // Sort firmware: by product asc, version desc
  firmware.sort((a, b) => {
    if (a.product !== b.product) return a.product.localeCompare(b.product);
    const aParts = a.version.split('.').map(Number);
    const bParts = b.version.split('.').map(Number);
    for (let i = 0; i < Math.max(aParts.length, bParts.length); i++) {
      const diff = (bParts[i] ?? 0) - (aParts[i] ?? 0);
      if (diff !== 0) return diff;
    }
    return 0;
  });

  return { items, firmware };
}
```

### src/formatter.ts

```typescript
// @elvatis/openclaw-rss-feeds — HTML digest builder
import type { FeedResult, CveEntry, FirmwareEntry } from './types';

interface DigestMetadata {
  startDate: Date;
  endDate: Date;
  generatedAt?: Date;
}

// Escape HTML entities for safe embedding
function escapeHtml(text: string): string {
  return text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

// Format a date as "Month YYYY" (e.g. "January 2026")
function formatMonthYear(d: Date): string {
  const months = [
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December',
  ];
  return `${months[d.getMonth()]} ${d.getFullYear()}`;
}

// Format short date "DD.MM.YYYY"
function formatDate(d: Date): string {
  return d.toLocaleDateString('de-DE', { day: '2-digit', month: '2-digit', year: 'numeric' });
}

// Format CVE description: optionally highlight product names and break on "allows attacker"
function formatCveDescription(desc: string, productHighlightPattern?: string): string {
  let result = desc;

  // Highlight product names if a pattern is configured
  if (productHighlightPattern) {
    try {
      const re = new RegExp(`\\b(${productHighlightPattern})\\b`, 'g');
      result = result.replace(re, '<strong>$1</strong>');
    } catch {
      // Invalid regex — skip highlighting
    }
  }

  // Break before "allows ... attacker"
  result = result.replace(
    /\s+(allows\s+(?:an?\s+)?(?:remote\s+)?attacker)/gi,
    '<br><br>$1'
  );
  return result;
}

function buildSummaryHeader(
  feedResults: FeedResult[],
  metadata: DigestMetadata
): string {
  const totalFirmware = feedResults.reduce((acc, fr) => acc + fr.firmware.length, 0);
  const totalCves = feedResults.reduce((acc, fr) => acc + fr.cves.length, 0);
  const generatedAt = metadata.generatedAt ?? new Date();

  return `
<div style="background:#f8f9fa;border-left:4px solid #1976d2;padding:16px;margin-bottom:24px;font-family:sans-serif;">
  <h3 style="margin:0 0 8px 0;color:#1976d2;">📋 Digest Summary</h3>
  <p style="margin:4px 0;">Period: <strong>${formatDate(metadata.startDate)}</strong> – <strong>${formatDate(metadata.endDate)}</strong></p>
  <p style="margin:4px 0;">Feeds monitored: <strong>${feedResults.length}</strong></p>
  <p style="margin:4px 0;">Firmware updates: <strong>${totalFirmware}</strong></p>
  <p style="margin:4px 0;">CVEs (above threshold): <strong>${totalCves}</strong></p>
  <p style="margin:4px 0;font-size:0.8em;color:#888;">Generated: ${generatedAt.toISOString()}</p>
</div>`;
}

function buildFirmwareSection(firmware: FirmwareEntry[], feedName: string): string {
  if (firmware.length === 0) {
    return `<p style="color:#666;font-style:italic;">No firmware updates for this period.</p>`;
  }

  const rows = firmware
    .map(fw => {
      const typeBg =
        fw.type === 'Major' ? '#e3f2fd' : fw.type === 'Feature' ? '#e8f5e9' : '#fff3e0';
      const typeColor =
        fw.type === 'Major' ? '#1565c0' : fw.type === 'Feature' ? '#2e7d32' : '#e65100';

      const docsCell = fw.docsUrl
        ? `<a href="${escapeHtml(fw.docsUrl)}" target="_blank" style="color:#1976d2;text-decoration:none;">Documentation</a>`
        : `<span style="color:#aaa;">—</span>`;

      return `<tr style="border-bottom:1px solid #eee;">
  <td style="padding:8px;vertical-align:middle;"><strong>${escapeHtml(fw.product)}</strong></td>
  <td style="padding:8px;vertical-align:middle;font-family:monospace;">${escapeHtml(fw.version)}</td>
  <td style="padding:8px;vertical-align:middle;text-align:center;">
    <span style="background:${typeBg};color:${typeColor};padding:2px 8px;border-radius:4px;font-size:0.85em;font-weight:bold;">${fw.type}</span>
  </td>
  <td style="padding:8px;vertical-align:middle;">${docsCell}</td>
</tr>`;
    })
    .join('\n');

  return `<table cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;font-size:0.9em;margin-bottom:8px;">
<thead style="background:#f5f5f5;">
  <tr>
    <th style="padding:8px;text-align:left;border-bottom:2px solid #ddd;">Product</th>
    <th style="padding:8px;text-align:left;border-bottom:2px solid #ddd;">Version</th>
    <th style="padding:8px;text-align:center;border-bottom:2px solid #ddd;">Type</th>
    <th style="padding:8px;text-align:left;border-bottom:2px solid #ddd;">Documentation</th>
  </tr>
</thead>
<tbody>
${rows}
</tbody>
</table>`;
}

function buildCveSection(cves: CveEntry[], cvssThreshold: number, productHighlightPattern?: string): string {
  if (cves.length === 0) {
    return `<p style="color:#666;font-style:italic;">No CVEs above the CVSS threshold (${cvssThreshold}) for this period.</p>`;
  }

  const rows = cves
    .map(cve => {
      const score = cve.score;
      const scoreColor = score >= 9.0 ? '#b71c1c' : score >= 7.0 ? '#d32f2f' : '#e65100';
      const scoreBg = score >= 9.0 ? '#ffcdd2' : score >= 7.0 ? '#ffebee' : '#fff3e0';

      return `<tr style="border-bottom:1px solid #ffebee;">
  <td style="padding:8px;vertical-align:top;white-space:nowrap;">
    <a href="${escapeHtml(cve.url)}" target="_blank" style="color:#d32f2f;font-weight:bold;text-decoration:none;">${escapeHtml(cve.id)}</a>
  </td>
  <td style="padding:8px;vertical-align:top;text-align:center;">
    <span style="background:${scoreBg};color:${scoreColor};padding:2px 8px;border-radius:4px;font-weight:bold;">${score.toFixed(1)}</span>
  </td>
  <td style="padding:8px;vertical-align:top;font-size:0.88em;line-height:1.5;">${formatCveDescription(escapeHtml(cve.description), productHighlightPattern)}</td>
</tr>`;
    })
    .join('\n');

  return `<table cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;font-size:0.9em;margin-bottom:8px;">
<thead style="background:#ffebee;">
  <tr>
    <th style="padding:8px;text-align:left;border-bottom:2px solid #ffcdd2;width:15%;">CVE ID</th>
    <th style="padding:8px;text-align:center;border-bottom:2px solid #ffcdd2;width:10%;">Score</th>
    <th style="padding:8px;text-align:left;border-bottom:2px solid #ffcdd2;">Description</th>
  </tr>
</thead>
<tbody>
${rows}
</tbody>
</table>`;
}

function buildFeedSection(feedResult: FeedResult, cvssThreshold: number): string {
  const hasFirmware = feedResult.firmware.length > 0;
  const hasCves = feedResult.cves.length > 0 && feedResult.enrichCve !== false;

  let section = `<div style="margin-bottom:40px;">
<h2 style="color:#333;border-bottom:2px solid #1976d2;padding-bottom:8px;">📡 ${escapeHtml(feedResult.feedName)}</h2>`;

  if (feedResult.error) {
    section += `<div style="background:#fff3e0;border-left:4px solid #ff9800;padding:12px;margin-bottom:16px;">
  <strong>⚠️ Feed Error:</strong> ${escapeHtml(feedResult.error)}
</div>`;
  }

  // Firmware section
  section += `<h3 style="color:#555;">📦 Firmware Updates</h3>`;
  section += buildFirmwareSection(feedResult.firmware, feedResult.feedName);

  // Items without version (general news items)
  const nonFirmwareItems = feedResult.items.filter(item => !item.version);
  if (nonFirmwareItems.length > 0) {
    section += `<h3 style="color:#555;">📰 Feed Items</h3><ul style="font-size:0.9em;line-height:1.8;">`;
    for (const item of nonFirmwareItems) {
      section += `<li><a href="${escapeHtml(item.link)}" target="_blank" style="color:#1976d2;">${escapeHtml(item.title)}</a>`;
      section += ` <span style="color:#999;font-size:0.85em;">(${formatDate(item.pubDate)})</span></li>`;
    }
    section += `</ul>`;
  }

  if (!hasFirmware && nonFirmwareItems.length === 0 && !feedResult.error) {
    section += `<p style="color:#666;font-style:italic;">No items found for this feed in the selected period.</p>`;
  }

  // CVE section (only if enrichCve is enabled for this feed)
  if (hasCves || feedResult.cveError) {
    section += `<h3 style="color:#555;">⚠️ Security Advisories (CVEs)</h3>`;
    if (feedResult.cveError) {
      section += `<div style="background:#fff3e0;border-left:4px solid #ff9800;padding:12px;margin-bottom:16px;">
  <strong>⚠️ CVE Fetch Warning:</strong> ${escapeHtml(feedResult.cveError)}
</div>`;
    }
    section += buildCveSection(feedResult.cves, cvssThreshold, feedResult.productHighlightPattern);
  }

  section += `</div>`;
  return section;
}

export function formatDigest(
  feedResults: FeedResult[],
  metadata: DigestMetadata,
  cvssThreshold = 6.5
): string {
  const monthYear = formatMonthYear(metadata.startDate);

  // Collect all CVEs across all feeds for the global summary section
  const allCves = feedResults.flatMap(fr => fr.cves);
  allCves.sort((a, b) => b.score - a.score);

  let html = `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width,initial-scale=1.0">
  <style>
    body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; line-height:1.6; color:#333; max-width:960px; margin:0 auto; padding:20px; }
    a { color:#1976d2; }
    h1 { color:#1a1a1a; }
  </style>
</head>
<body>
<h1>🛡️ Security &amp; Firmware Digest | ${escapeHtml(monthYear)}</h1>
`;

  html += buildSummaryHeader(feedResults, metadata);

  // Per-feed sections
  for (const feedResult of feedResults) {
    html += buildFeedSection(feedResult, cvssThreshold);
  }

  // Global CVE summary (if multiple feeds had CVEs)
  if (feedResults.length > 1 && allCves.length > 0) {
    html += `<div style="margin-top:40px;padding-top:20px;border-top:2px solid #eee;">
<h2 style="color:#333;">🔐 All CVEs — Combined View</h2>
<p style="color:#666;font-size:0.9em;">All CVEs from all feeds above the CVSS threshold (${cvssThreshold}), sorted by severity:</p>
${buildCveSection(allCves, cvssThreshold)}
</div>`;
  }

  html += `\n</body>\n</html>`;
  return html;
}

// Also export a plain-body variant (without full HTML document wrapper) for Ghost
export function formatDigestBody(
  feedResults: FeedResult[],
  metadata: DigestMetadata,
  cvssThreshold = 6.5
): string {
  const monthYear = formatMonthYear(metadata.startDate);
  const allCves = feedResults.flatMap(fr => fr.cves);
  allCves.sort((a, b) => b.score - a.score);

  let html = `<h1>🛡️ Security &amp; Firmware Digest | ${escapeHtml(monthYear)}</h1>\n`;
  html += buildSummaryHeader(feedResults, metadata);

  for (const feedResult of feedResults) {
    html += buildFeedSection(feedResult, cvssThreshold);
  }

  if (feedResults.length > 1 && allCves.length > 0) {
    html += `<div style="margin-top:40px;padding-top:20px;border-top:2px solid #eee;">
<h2 style="color:#333;">🔐 All CVEs — Combined View</h2>
${buildCveSection(allCves, cvssThreshold)}
</div>`;
  }

  return html;
}

// Re-export type for index.ts
export type { DigestMetadata };
```

### src/ghostPublisher.ts

```typescript
// @elvatis/openclaw-rss-feeds — Ghost Admin API draft publisher
import jwt from 'jsonwebtoken';
import type { GhostConfig } from './types';

// Generate a Ghost Admin API JWT token (valid for 5 minutes)
function makeGhostToken(adminKey: string): string {
  const colonIdx = adminKey.indexOf(':');
  if (colonIdx === -1) {
    throw new Error('Ghost adminKey must be in format "id:secret" (hex secret)');
  }

  const id = adminKey.substring(0, colonIdx);
  const hexSecret = adminKey.substring(colonIdx + 1);

  const secretBytes = Buffer.from(hexSecret, 'hex');
  const now = Math.floor(Date.now() / 1000);

  const token = jwt.sign(
    {
      iat: now,
      exp: now + 300,
      aud: '/admin/',
    },
    secretBytes,
    {
      algorithm: 'HS256',
      keyid: id,
    }
  );

  return token;
}

export interface GhostPublishResult {
  success: boolean;
  postId?: string;
  postUrl?: string;
  error?: string;
}

export interface GhostTag {
  name: string;
}

export async function publishDraft(
  config: GhostConfig,
  title: string,
  html: string,
  tags: GhostTag[] = [],
  customExcerpt?: string
): Promise<GhostPublishResult> {
  try {
    const token = makeGhostToken(config.adminKey);

    const ghostUrl = config.url.replace(/\/$/, '');
    const endpoint = `${ghostUrl}/ghost/api/admin/posts/?source=html`;

    const payload = {
      posts: [
        {
          title,
          html,
          status: 'draft' as const,
          tags,
          ...(customExcerpt ? { custom_excerpt: customExcerpt } : {}),
        },
      ],
    };

    const response = await fetch(endpoint, {
      method: 'POST',
      headers: {
        Authorization: `Ghost ${token}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(payload),
      signal: AbortSignal.timeout(15000),
    });

    if (!response.ok) {
      const errorBody = await response.text().catch(() => '(could not read response body)');
      const truncated = errorBody.substring(0, 500);
      return {
        success: false,
        error: `Ghost API returned ${response.status}: ${truncated}`,
      };
    }

    const data = (await response.json()) as {
      posts: Array<{
        id: string;
        url?: string;
      }>;
    };

    const post = data.posts[0];
    if (!post) {
      return {
        success: false,
        error: 'Ghost API returned empty posts array',
      };
    }

    return {
      success: true,
      postId: post.id,
      postUrl: post.url ?? `${ghostUrl}/ghost/#/posts`,
    };
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    return {
      success: false,
      error: `Ghost publish failed: ${message}`,
    };
  }
}
```

### src/index.ts

```typescript
// @elvatis/openclaw-rss-feeds — Plugin entry point
import cron from 'node-cron';
import { fetchFeed } from './fetcher';
import { fetchCves } from './cveFetcher';
import { formatDigestBody } from './formatter';
import { publishDraft } from './ghostPublisher';
import { notify, buildDigestNotification } from './notifier';
import type {
  PluginApi,
  PluginConfig,
  FeedResult,
  DigestResult,
} from './types';

// Resolve date range from config
function resolveDateRange(config: PluginConfig): { startDate: Date; endDate: Date } {
  const now = new Date();
  const lookbackDays = config.lookbackDays ?? 31;

  const endDate = new Date(now);
  endDate.setHours(0, 0, 0, 0); // Start of today

  const startDate = new Date(endDate);
  startDate.setDate(startDate.getDate() - lookbackDays);

  return { startDate, endDate };
}

// Main digest runner
async function runDigest(api: PluginApi): Promise<DigestResult> {
  const config = api.config;
  const feeds = Array.isArray(config.feeds) ? config.feeds : [];
  const { startDate, endDate } = resolveDateRange(config);

  api.logger.info(
    `[rss-feeds] Running digest for period ${startDate.toISOString()} → ${endDate.toISOString()}`
  );

  const feedResults: FeedResult[] = [];

  // Process each feed sequentially (NVD rate limits require sequential CVE fetches)
  for (const feedConfig of feeds) {
    api.logger.info(`[rss-feeds] Fetching feed: ${feedConfig.name} (${feedConfig.url})`);

    const feedResult: FeedResult = {
      feedId: feedConfig.id,
      feedName: feedConfig.name,
      enrichCve: feedConfig.enrichCve ?? false,
      productHighlightPattern: feedConfig.productHighlightPattern,
      items: [],
      firmware: [],
      cves: [],
    };

    // Fetch RSS/Atom items
    try {
      const { items, firmware } = await fetchFeed(feedConfig, startDate, endDate);
      feedResult.items = items;
      feedResult.firmware = firmware;
      api.logger.info(
        `[rss-feeds] Feed "${feedConfig.name}": ${items.length} items, ${firmware.length} firmware entries`
      );
    } catch (err) {
      const errMsg = err instanceof Error ? err.message : String(err);
      api.logger.error(`[rss-feeds] Feed "${feedConfig.name}" fetch failed: ${errMsg}`);
      feedResult.error = errMsg;
      // Continue to next feed — don't abort the whole digest
    }

    // Optionally enrich with CVE data
    if (feedConfig.enrichCve && feedConfig.keywords && feedConfig.keywords.length > 0) {
      api.logger.info(`[rss-feeds] Fetching CVEs for feed "${feedConfig.name}"...`);
      try {
        const cves = await fetchCves(
          feedConfig.keywords,
          startDate,
          endDate,
          feedConfig.cvssThreshold ?? 6.5,
          feedConfig.id,
          config.nvdApiKey
        );
        feedResult.cves = cves;
        api.logger.info(`[rss-feeds] CVEs found for "${feedConfig.name}": ${cves.length}`);
      } catch (err) {
        // NVD failure is non-fatal
        const errMsg = err instanceof Error ? err.message : String(err);
        api.logger.warn(`[rss-feeds] CVE fetch failed for "${feedConfig.name}": ${errMsg}`);
        feedResult.cveError = errMsg;
      }
    }

    feedResults.push(feedResult);
  }

  // Build digest HTML
  const html = formatDigestBody(feedResults, { startDate, endDate, generatedAt: new Date() });

  const totalFirmware = feedResults.reduce((acc, fr) => acc + fr.firmware.length, 0);
  const totalCves = feedResults.reduce((acc, fr) => acc + fr.cves.length, 0);
  const totalItems = feedResults.reduce((acc, fr) => acc + fr.items.length, 0);

  // Build a title
  const months = [
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December',
  ];
  const period = `${months[startDate.getMonth()]} ${startDate.getFullYear()}`;
  const feedNames = feeds.map(f => f.name).join(' & ');
  const titlePrefix = feedNames || 'Configured Feeds';
  const title = `🛡️ ${titlePrefix} — Security & Firmware Digest | ${period}`;

  let ghostUrl: string | undefined;
  let ghostError: string | undefined;

  // Publish to Ghost (if configured)
  if (config.ghost) {
    api.logger.info(`[rss-feeds] Publishing draft to Ghost: ${config.ghost.url}`);

    try {
      // Collect all tags from all feed configs
      const allTags = Array.from(
        new Set(feeds.flatMap(f => f.tags ?? []))
      ).map(name => ({ name }));

      const result = await publishDraft(
        config.ghost,
        title,
        html,
        allTags,
        `Monthly security digest for ${period}.`
      );

      if (result.success) {
        ghostUrl = result.postUrl;
        api.logger.info(`[rss-feeds] Ghost draft created: ${ghostUrl}`);
      } else {
        ghostError = result.error;
        api.logger.error(`[rss-feeds] Ghost publish failed: ${ghostError}`);
      }
    } catch (err) {
      ghostError = err instanceof Error ? err.message : String(err);
      api.logger.error(`[rss-feeds] Ghost publish crashed: ${ghostError}`);
    }
  } else {
    api.logger.info('[rss-feeds] No Ghost config — skipping draft creation');
  }

  // Send notifications (if configured)
  let notified = false;
  if (config.notify && config.notify.length > 0) {
    const message = buildDigestNotification({
      title,
      firmwareCount: totalFirmware,
      cveCount: totalCves,
      ghostUrl,
      ghostError,
      period,
    });

    try {
      await notify(config.notify, message);
      notified = true;
      api.logger.info(`[rss-feeds] Notifications sent to ${config.notify.length} target(s)`);
    } catch (err) {
      const errMsg = err instanceof Error ? err.message : String(err);
      api.logger.warn(`[rss-feeds] Notification failed: ${errMsg}`);
    }
  }

  const result: DigestResult = {
    success: true,
    feedsProcessed: feedResults.length,
    totalItems,
    totalCves,
    totalFirmware,
    ghostUrl,
    ghostError,
    notified,
    startDate,
    endDate,
    feedResults,
  };

  api.logger.info(
    `[rss-feeds] Digest complete. Feeds: ${result.feedsProcessed}, ` +
    `Items: ${result.totalItems}, Firmware: ${result.totalFirmware}, CVEs: ${result.totalCves}`
  );

  return result;
}

// Plugin entry point
export default function (api: PluginApi): void {
  const config = api.config;
  const feeds = Array.isArray(config.feeds) ? config.feeds : [];

  if (feeds.length === 0) {
    api.logger.warn('[rss-feeds] No feeds configured. The digest will run but produce empty output.');
  }

  // Register scheduled service (if cron schedule is configured)
  if (config.schedule && config.schedule.trim() !== '') {
    let cronTask: ReturnType<typeof cron.schedule> | undefined;

    api.registerService({
      id: 'rss-digest-scheduler',
      start() {
        api.logger.info(`[rss-feeds] Starting scheduled digest service (${config.schedule})`);

        if (!cron.validate(config.schedule!)) {
          api.logger.error(`[rss-feeds] Invalid cron expression: "${config.schedule}"`);
          return;
        }

        cronTask = cron.schedule(config.schedule!, () => {
          api.logger.info('[rss-feeds] Scheduled digest triggered by cron');
          runDigest(api).catch(err => {
            api.logger.error('[rss-feeds] Scheduled digest failed:', err);
          });
        });

        api.logger.info(`[rss-feeds] Digest scheduled: ${config.schedule}`);
      },
      stop() {
        api.logger.info('[rss-feeds] Stopping scheduled digest service');
        cronTask?.stop();
        cronTask = undefined;
      },
    });
  } else {
    api.logger.info('[rss-feeds] No schedule configured — manual trigger only');
  }

  // Register manual tool trigger
  api.registerTool({
    name: 'rss_run_digest',
    description:
      'Manually trigger the RSS feed digest. Fetches configured feeds, ' +
      'optionally enriches with NVD CVE data, publishes to Ghost as draft, ' +
      'and sends notifications.',
    parameters: {
      type: 'object',
      properties: {
        dryRun: {
          type: 'boolean',
          description:
            'If true, fetch and format the digest but skip Ghost publish and notifications.',
        },
      },
      additionalProperties: false,
    },
    async execute(args: Record<string, unknown>) {
      const dryRun = args['dryRun'] === true;

      if (dryRun) {
        api.logger.info('[rss-feeds] Running digest in DRY RUN mode (no publish, no notify)');

        // Temporarily override config to skip publish/notify
        const dryRunApi: PluginApi = {
          ...api,
          config: {
            ...config,
            ghost: undefined,
            notify: [],
          },
        };

        const result = await runDigest(dryRunApi);
        return {
          ...result,
          dryRun: true,
          message: 'Dry run complete — digest generated but not published or notified.',
        };
      }

      const result = await runDigest(api);
      return {
        feedsProcessed: result.feedsProcessed,
        totalItems: result.totalItems,
        totalFirmware: result.totalFirmware,
        totalCves: result.totalCves,
        ghostUrl: result.ghostUrl ?? null,
        ghostError: result.ghostError ?? null,
        notified: result.notified,
        startDate: result.startDate.toISOString(),
        endDate: result.endDate.toISOString(),
        success: result.success,
      };
    },
  });

  api.logger.info(
    `[rss-feeds] Plugin loaded. Feeds: ${feeds.length}. ` +
    `Schedule: ${config.schedule || 'none (manual only)'}.`
  );
}
```

### src/notifier.ts

```typescript
// @elvatis/openclaw-rss-feeds — Channel notifier via openclaw CLI subprocess
import { execFileSync } from 'child_process';

/**
 * Parse a notification target string in format "channel:target"
 * Examples:
 *   "whatsapp:+49xxxxxxxxxx"
 *   "telegram:123456789"
 *   "discord:#general"
 */
interface ParsedTarget {
  channel: string;
  target: string;
}

function parseTarget(raw: string): ParsedTarget | null {
  const colonIdx = raw.indexOf(':');
  if (colonIdx === -1) {
    console.warn(`[notifier] Invalid target format (expected "channel:target"): ${raw}`);
    return null;
  }
  return {
    channel: raw.substring(0, colonIdx).trim(),
    target: raw.substring(colonIdx + 1).trim(),
  };
}

/**
 * Send a notification to one or more targets via the openclaw CLI.
 * Uses execFileSync (no shell) to prevent shell injection.
 *
 * @param targets - Array of "channel:target" strings
 * @param message - Message text to send
 */
export async function notify(targets: string[], message: string): Promise<void> {
  if (!targets || targets.length === 0) return;

  for (const raw of targets) {
    const parsed = parseTarget(raw);
    if (!parsed) continue;

    try {
      execFileSync('openclaw', [
        'message',
        'send',
        '--channel',
        parsed.channel,
        '--target',
        parsed.target,
        '--message',
        message,
      ], {
        timeout: 30000,
        stdio: 'pipe',
      });

      console.info(`[notifier] Notification sent to ${raw}`);
    } catch (err) {
      // Non-fatal: log and continue to next target
      const errMsg = err instanceof Error ? err.message : String(err);
      console.warn(`[notifier] Failed to notify ${raw}: ${errMsg}`);
    }
  }
}

/**
 * Build a standard digest notification message.
 */
export function buildDigestNotification(params: {
  title: string;
  firmwareCount: number;
  cveCount: number;
  ghostUrl?: string;
  ghostError?: string;
  period: string;
}): string {
  const { title, firmwareCount, cveCount, ghostUrl, ghostError, period } = params;

  let msg = `📋 Digest ready: ${title}\n\n`;
  msg += `📅 Period: ${period}\n`;
  msg += `📦 Firmware updates: ${firmwareCount}\n`;
  msg += `⚠️ CVEs (above threshold): ${cveCount}\n`;

  if (ghostUrl) {
    msg += `\n✅ Draft published: ${ghostUrl}`;
  } else if (ghostError) {
    msg += `\n❌ Ghost publish failed: ${ghostError}`;
  }

  return msg;
}
```

### src/types.ts

```typescript
// @elvatis/openclaw-rss-feeds — Shared TypeScript types

export interface FeedConfig {
  id: string;
  name: string;
  url: string;
  keywords?: string[];
  enrichCve?: boolean;
  cvssThreshold?: number;
  tags?: string[];
  /** URL template for documentation links. Use {product} and {version} as placeholders.
   *  Example: "https://docs.example.com/{product}/{version}/release-notes" */
  docsUrlTemplate?: string;
  /** Optional regex string to highlight product names in CVE descriptions.
   *  Example: "Forti(?!net)[a-zA-Z0-9]+(?:\\s+Cloud)?" */
  productHighlightPattern?: string;
}

export interface GhostConfig {
  url: string;
  adminKey: string; // format: "id:secret" (hex secret)
}

export interface PluginConfig {
  feeds: FeedConfig[];
  schedule?: string; // cron expression, e.g. "0 9 1 * *"
  lookbackDays?: number; // default 31
  ghost?: GhostConfig;
  notify?: string[]; // format: "channel:target", e.g. "whatsapp:+49..."
  nvdApiKey?: string;
}

export interface FeedItem {
  title: string;
  link: string;
  pubDate: Date;
  version?: string;
  product?: string;
  content?: string;
  docsUrl?: string;
  feedId: string;
  feedName: string;
}

// Subset used for firmware/versioned release entries
export interface FirmwareEntry {
  product: string;
  version: string;
  type: 'Major' | 'Feature' | 'Patch';
  pubDate: string; // ISO string
  docsUrl?: string;
  feedId: string;
  feedName: string;
}

export interface CveEntry {
  id: string;
  score: number;
  description: string;
  url: string;
  feedId: string; // which feed triggered this CVE lookup
}

export interface FeedResult {
  feedId: string;
  feedName: string;
  enrichCve?: boolean;
  productHighlightPattern?: string;
  items: FeedItem[];
  firmware: FirmwareEntry[];
  cves: CveEntry[];
  error?: string;
  cveError?: string;
}

export interface DigestResult {
  success: boolean;
  feedsProcessed: number;
  totalItems: number;
  totalCves: number;
  totalFirmware: number;
  ghostUrl?: string;
  ghostError?: string;
  notified: boolean;
  startDate: Date;
  endDate: Date;
  feedResults: FeedResult[];
}

// OpenClaw plugin API (minimal typing for what we use)
export interface PluginApi {
  config: PluginConfig;
  logger: {
    info(message: string, ...args: unknown[]): void;
    warn(message: string, ...args: unknown[]): void;
    error(message: string, ...args: unknown[]): void;
  };
  registerService(service: PluginService): void;
  registerTool(tool: PluginTool): void;
}

export interface PluginService {
  id: string;
  start(): void | Promise<void>;
  stop(): void | Promise<void>;
}

export interface PluginTool {
  name: string;
  description: string;
  parameters?: Record<string, unknown>;
  execute(args: Record<string, unknown>): Promise<unknown>;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "declaration": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

