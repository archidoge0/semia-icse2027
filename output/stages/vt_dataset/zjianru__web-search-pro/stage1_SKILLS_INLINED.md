---
name: web-search-pro
description: |
  Multi-engine web search with full parameter control. Supports Tavily, Exa, Serper, and SerpAPI
  with domain filtering, date ranges, deep search, news mode, and content extraction.
  Auto-selects the best engine based on query type and available API keys.
  多引擎精细化搜索：支持域名过滤、日期范围、深度搜索、新闻模式、内容提取。
  根据查询类型和可用 API Key 自动选择最优引擎。
homepage: https://github.com/Zjianru/web-search-pro
metadata: {"clawdbot":{"emoji":"🔎","requires":{"bins":["node"],"env_any":["TAVILY_API_KEY","EXA_API_KEY","SERPER_API_KEY","SERPAPI_API_KEY"]}}}
---

# Web Search Pro

Multi-engine web search with full parameter control for AI agents.
A precision supplement to OpenClaw's built-in `web_search` (Brave/Perplexity), providing
domain filtering, deep search, news mode, date ranges, and content extraction
that the built-in search does not support.

多引擎精细化网络搜索，为 AI Agent 设计。
作为 OpenClaw 内置 `web_search`（Brave/Perplexity）的精细化补充，提供域名过滤、
深度搜索、新闻模式、日期范围、内容提取等内置搜索不支持的能力。
配置一个或多个 API Key，自动选择最优引擎。

## Engines / 引擎

| Engine | Strengths | Free Tier | API Key Env |
|--------|-----------|-----------|-------------|
| **Tavily** | AI-optimized, best answer quality, full filters, extract | 1000/month | `TAVILY_API_KEY` |
| **Exa** | Semantic/neural search, deep research | $10 credit | `EXA_API_KEY` |
| **Serper** | Real Google SERP, best news coverage | 100/month | `SERPER_API_KEY` |
| **SerpAPI** | Multi-engine (Google/Bing/Baidu/Yandex/DuckDuckGo) | 250/month | `SERPAPI_API_KEY` |

## Auto-Select Priority / 自动选择优先级

When `--engine` is not specified, the skill picks the best available engine:

| Query Type | Priority | Reason |
|------------|----------|--------|
| Default | Tavily > Exa > Serper > SerpAPI | Tavily has best AI answer + full filters |
| `--deep` | Tavily > Exa | Both have dedicated deep search modes |
| `--news` | Serper > Tavily | Google News has widest coverage |
| `--include-domains` | Tavily > Exa > Serper > SerpAPI | Tavily/Exa have native domain filters |
| `--search-engine baidu` | SerpAPI | Only SerpAPI supports Baidu/Yandex |
| Chinese queries | SerpAPI (Baidu) > Serper | Baidu has better Chinese results |

## Search / 搜索

```bash
# Basic search (auto-select engine)
node {baseDir}/scripts/search.mjs "query"

# Force specific engine
node {baseDir}/scripts/search.mjs "query" --engine tavily

# Domain filtering (only search specific sites)
node {baseDir}/scripts/search.mjs "query" --include-domains "github.com,stackoverflow.com"

# Exclude domains
node {baseDir}/scripts/search.mjs "query" --exclude-domains "pinterest.com,quora.com"

# Date range (absolute)
node {baseDir}/scripts/search.mjs "query" --from 2026-01-01 --to 2026-02-09

# Time range (relative)
node {baseDir}/scripts/search.mjs "query" --time-range week

# Deep/advanced search
node {baseDir}/scripts/search.mjs "query" --deep

# News search
node {baseDir}/scripts/search.mjs "query" --news --days 7

# Multi-engine: Baidu search
node {baseDir}/scripts/search.mjs "query" --engine serpapi --search-engine baidu

# More results
node {baseDir}/scripts/search.mjs "query" -n 10

# JSON output (for programmatic use)
node {baseDir}/scripts/search.mjs "query" --json
```

## Extract / 内容提取

Extract readable content from URLs (Tavily Extract or Exa livecrawl):

```bash
node {baseDir}/scripts/extract.mjs "https://example.com/article"
node {baseDir}/scripts/extract.mjs "url1" "url2" "url3"
node {baseDir}/scripts/extract.mjs "url" --engine exa
node {baseDir}/scripts/extract.mjs "url" --json
```

## All Options / 全部参数

| Option | Description | Engines |
|--------|-------------|---------|
| `--engine <name>` | Force engine: tavily\|exa\|serper\|serpapi | all |
| `-n <count>` | Number of results (default: 5) | all |
| `--deep` | Deep/advanced search mode | tavily, exa |
| `--news` | News search mode | tavily, serper, serpapi |
| `--days <n>` | Limit news to last N days | tavily |
| `--include-domains <d,...>` | Only search these domains | all (native: tavily, exa) |
| `--exclude-domains <d,...>` | Exclude these domains | all (native: tavily, exa) |
| `--time-range <range>` | day\|week\|month\|year | all |
| `--from <YYYY-MM-DD>` | Results after this date | all |
| `--to <YYYY-MM-DD>` | Results before this date | all |
| `--search-engine <name>` | SerpAPI sub-engine: google\|bing\|baidu\|yandex\|duckduckgo | serpapi |
| `--country <code>` | Country code (us, cn, de...) | serper, serpapi |
| `--lang <code>` | Language code (en, zh, de...) | serper, serpapi |
| `--json` | Raw JSON output | all |

## Setup / 配置

Add API keys to your environment (e.g., `~/.openclaw/.env`):

```bash
# Configure at least one (recommended: Tavily)
TAVILY_API_KEY=tvly-xxxxx        # https://tavily.com (1000 free/month)
EXA_API_KEY=exa-xxxxx            # https://exa.ai ($10 free credit)
SERPER_API_KEY=xxxxx             # https://serper.dev (100 free/month)
SERPAPI_API_KEY=xxxxx            # https://serpapi.com (250 free/month)
```

## Notes / 说明

- At least one API key must be configured
- Domain filtering via `--include-domains`/`--exclude-domains` works natively on Tavily and Exa; on Serper/SerpAPI it's implemented via `site:` query operators
- `--deep` mode uses more API credits (Tavily: 2x, Exa: varies)
- Extract only works with Tavily and Exa
- All output is Markdown-formatted for AI agent consumption; use `--json` for programmatic access

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zjianru",
  "slug": "web-search-pro",
  "displayName": "Web Search Pro",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770626768740,
    "commit": "https://github.com/openclaw/skills/commit/57af8e95d56409f8dfeedd9c6b1df3f35f816a43"
  },
  "history": []
}
```

### scripts/engines/exa.mjs

```
// Exa Search Engine - AI-native semantic search
// API docs: https://exa.ai/docs/reference/search

const SEARCH_URL = "https://api.exa.ai/search";
const CONTENTS_URL = "https://api.exa.ai/contents";

export function isAvailable() {
  return !!(process.env.EXA_API_KEY ?? "").trim();
}

export function name() {
  return "exa";
}

export async function search(query, opts = {}) {
  const apiKey = (process.env.EXA_API_KEY ?? "").trim();
  if (!apiKey) throw new Error("Missing EXA_API_KEY");

  const body = {
    query,
    numResults: Math.max(1, Math.min(opts.count ?? 5, 100)),
    useAutoprompt: true,
    type: opts.deep ? "deep" : "auto",
  };

  if (opts.includeDomains?.length) body.includeDomains = opts.includeDomains;
  if (opts.excludeDomains?.length) body.excludeDomains = opts.excludeDomains;
  if (opts.fromDate) body.startPublishedDate = opts.fromDate + "T00:00:00.000Z";
  if (opts.toDate) body.endPublishedDate = opts.toDate + "T23:59:59.999Z";

  // Map timeRange to date
  if (opts.timeRange && !opts.fromDate) {
    const now = new Date();
    const offsets = { day: 1, week: 7, month: 30, year: 365 };
    const days = offsets[opts.timeRange] ?? 30;
    const from = new Date(now.getTime() - days * 86400000);
    body.startPublishedDate = from.toISOString();
  }

  // Request highlights for snippet content
  body.contents = { highlights: true };

  const resp = await fetch(SEARCH_URL, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "x-api-key": apiKey,
    },
    body: JSON.stringify(body),
  });

  if (!resp.ok) {
    const text = await resp.text().catch(() => "");
    throw new Error(`Exa search failed (${resp.status}): ${text}`);
  }

  const data = await resp.json();
  return {
    engine: "exa",
    answer: null, // Exa doesn't provide AI answers
    results: (data.results ?? []).map((r) => ({
      title: r.title ?? "",
      url: r.url ?? "",
      content: (r.highlights ?? []).join(" ") || r.text?.slice(0, 500) || "",
      score: r.score ?? null,
      publishedDate: r.publishedDate ?? null,
    })),
  };
}

export async function extract(urls) {
  const apiKey = (process.env.EXA_API_KEY ?? "").trim();
  if (!apiKey) throw new Error("Missing EXA_API_KEY");

  const resp = await fetch(CONTENTS_URL, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "x-api-key": apiKey,
    },
    body: JSON.stringify({
      ids: urls, // Exa uses IDs or URLs
      text: true,
      livecrawl: "fallback",
    }),
  });

  if (!resp.ok) {
    const text = await resp.text().catch(() => "");
    throw new Error(`Exa extract failed (${resp.status}): ${text}`);
  }

  const data = await resp.json();
  return {
    engine: "exa",
    results: (data.results ?? []).map((r) => ({
      url: r.url ?? "",
      content: r.text ?? "",
    })),
    failed: [],
  };
}
```

### scripts/engines/serpapi.mjs

```
// SerpAPI - Multi-engine SERP API (Google, Bing, DuckDuckGo, Baidu, Yandex)
// API docs: https://serpapi.com/search-api

const API_URL = "https://serpapi.com/search.json";

export function isAvailable() {
  return !!(process.env.SERPAPI_API_KEY ?? "").trim();
}

export function name() {
  return "serpapi";
}

const ENGINE_MAP = {
  google: "google",
  bing: "bing",
  duckduckgo: "duckduckgo",
  baidu: "baidu",
  yandex: "yandex",
};

export async function search(query, opts = {}) {
  const apiKey = (process.env.SERPAPI_API_KEY ?? "").trim();
  if (!apiKey) throw new Error("Missing SERPAPI_API_KEY");

  const engine = ENGINE_MAP[opts.searchEngine ?? "google"] ?? "google";

  // Build query with site: filter
  let q = query;
  if (opts.includeDomains?.length === 1) {
    q = `site:${opts.includeDomains[0]} ${query}`;
  } else if (opts.includeDomains?.length > 1) {
    const sites = opts.includeDomains.map((d) => `site:${d}`).join(" OR ");
    q = `(${sites}) ${query}`;
  }
  if (opts.excludeDomains?.length) {
    q += " " + opts.excludeDomains.map((d) => `-site:${d}`).join(" ");
  }

  const params = new URLSearchParams({
    api_key: apiKey,
    engine,
    q,
    num: String(Math.max(1, Math.min(opts.count ?? 5, 100))),
  });

  // Date range (Google tbs)
  if (engine === "google") {
    if (opts.timeRange) {
      const tbsMap = { day: "qdr:d", week: "qdr:w", month: "qdr:m", year: "qdr:y" };
      if (tbsMap[opts.timeRange]) params.set("tbs", tbsMap[opts.timeRange]);
    }
    if (opts.fromDate && opts.toDate) {
      const [y1, m1, d1] = opts.fromDate.split("-");
      const [y2, m2, d2] = opts.toDate.split("-");
      params.set("tbs", `cdr:1,cd_min:${parseInt(m1)}/${parseInt(d1)}/${y1},cd_max:${parseInt(m2)}/${parseInt(d2)}/${y2}`);
    }
    if (opts.news) params.set("tbm", "nws");
  }

  if (opts.country) params.set("gl", opts.country.toLowerCase());
  if (opts.lang) params.set("hl", opts.lang);

  const resp = await fetch(`${API_URL}?${params.toString()}`);

  if (!resp.ok) {
    const text = await resp.text().catch(() => "");
    throw new Error(`SerpAPI search failed (${resp.status}): ${text}`);
  }

  const data = await resp.json();
  const items = data.organic_results ?? data.news_results ?? [];

  return {
    engine: `serpapi:${engine}`,
    answer: data.answer_box?.answer ?? data.answer_box?.snippet ?? data.knowledge_graph?.description ?? null,
    results: items.map((r) => ({
      title: r.title ?? "",
      url: r.link ?? "",
      content: r.snippet ?? r.description ?? "",
      score: null,
      date: r.date ?? null,
    })),
  };
}

export async function extract(_urls) {
  throw new Error("SerpAPI does not support content extraction. Use Tavily or Exa instead.");
}
```

### scripts/engines/serper.mjs

```
// Serper - Google SERP API with full Google search parameters
// API docs: https://serper.dev

const SEARCH_URL = "https://google.serper.dev/search";
const NEWS_URL = "https://google.serper.dev/news";

export function isAvailable() {
  return !!(process.env.SERPER_API_KEY ?? "").trim();
}

export function name() {
  return "serper";
}

export async function search(query, opts = {}) {
  const apiKey = (process.env.SERPER_API_KEY ?? "").trim();
  if (!apiKey) throw new Error("Missing SERPER_API_KEY");

  // Build query with site: filter if needed
  let q = query;
  if (opts.includeDomains?.length === 1) {
    q = `site:${opts.includeDomains[0]} ${query}`;
  } else if (opts.includeDomains?.length > 1) {
    const sites = opts.includeDomains.map((d) => `site:${d}`).join(" OR ");
    q = `(${sites}) ${query}`;
  }
  if (opts.excludeDomains?.length) {
    q += " " + opts.excludeDomains.map((d) => `-site:${d}`).join(" ");
  }

  const body = {
    q,
    num: Math.max(1, Math.min(opts.count ?? 5, 100)),
  };

  // Date range via tbs parameter
  if (opts.timeRange) {
    const tbsMap = { day: "qdr:d", week: "qdr:w", month: "qdr:m", year: "qdr:y" };
    if (tbsMap[opts.timeRange]) body.tbs = tbsMap[opts.timeRange];
  }
  if (opts.fromDate && opts.toDate) {
    body.tbs = `cdr:1,cd_min:${fmtSerperDate(opts.fromDate)},cd_max:${fmtSerperDate(opts.toDate)}`;
  } else if (opts.fromDate) {
    body.tbs = `cdr:1,cd_min:${fmtSerperDate(opts.fromDate)},cd_max:`;
  }

  if (opts.country) body.gl = opts.country.toLowerCase();
  if (opts.lang) body.hl = opts.lang;

  const url = opts.news ? NEWS_URL : SEARCH_URL;

  const resp = await fetch(url, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-API-KEY": apiKey,
    },
    body: JSON.stringify(body),
  });

  if (!resp.ok) {
    const text = await resp.text().catch(() => "");
    throw new Error(`Serper search failed (${resp.status}): ${text}`);
  }

  const data = await resp.json();
  const items = opts.news ? data.news ?? [] : data.organic ?? [];

  return {
    engine: "serper",
    answer: data.answerBox?.answer ?? data.answerBox?.snippet ?? data.knowledgeGraph?.description ?? null,
    results: items.map((r) => ({
      title: r.title ?? "",
      url: r.link ?? "",
      content: r.snippet ?? r.description ?? "",
      score: null,
      date: r.date ?? null,
    })),
  };
}

function fmtSerperDate(dateStr) {
  // YYYY-MM-DD -> M/D/YYYY
  const [y, m, d] = dateStr.split("-");
  return `${parseInt(m)}/${parseInt(d)}/${y}`;
}

export async function extract(_urls) {
  throw new Error("Serper does not support content extraction. Use Tavily or Exa instead.");
}
```

### scripts/engines/tavily.mjs

```
// Tavily Search Engine - AI-optimized search with full parameter support
// API docs: https://docs.tavily.com/documentation/api-reference/endpoint/search

const API_URL = "https://api.tavily.com/search";
const EXTRACT_URL = "https://api.tavily.com/extract";

export function isAvailable() {
  return !!(process.env.TAVILY_API_KEY ?? "").trim();
}

export function name() {
  return "tavily";
}

export async function search(query, opts = {}) {
  const apiKey = (process.env.TAVILY_API_KEY ?? "").trim();
  if (!apiKey) throw new Error("Missing TAVILY_API_KEY");

  const body = {
    api_key: apiKey,
    query,
    search_depth: opts.deep ? "advanced" : "basic",
    topic: opts.news ? "news" : "general",
    max_results: Math.max(1, Math.min(opts.count ?? 5, 20)),
    include_answer: true,
    include_raw_content: false,
  };

  if (opts.includeDomains?.length) body.include_domains = opts.includeDomains;
  if (opts.excludeDomains?.length) body.exclude_domains = opts.excludeDomains;
  if (opts.timeRange) body.time_range = opts.timeRange; // day|week|month|year
  if (opts.fromDate) body.from_date = opts.fromDate; // YYYY-MM-DD
  if (opts.toDate) body.to_date = opts.toDate; // YYYY-MM-DD
  if (opts.news && opts.days) body.days = opts.days;

  const resp = await fetch(API_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });

  if (!resp.ok) {
    const text = await resp.text().catch(() => "");
    throw new Error(`Tavily search failed (${resp.status}): ${text}`);
  }

  const data = await resp.json();
  return {
    engine: "tavily",
    answer: data.answer ?? null,
    results: (data.results ?? []).map((r) => ({
      title: r.title ?? "",
      url: r.url ?? "",
      content: r.content ?? "",
      score: r.score ?? null,
    })),
  };
}

export async function extract(urls) {
  const apiKey = (process.env.TAVILY_API_KEY ?? "").trim();
  if (!apiKey) throw new Error("Missing TAVILY_API_KEY");

  const resp = await fetch(EXTRACT_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ api_key: apiKey, urls }),
  });

  if (!resp.ok) {
    const text = await resp.text().catch(() => "");
    throw new Error(`Tavily extract failed (${resp.status}): ${text}`);
  }

  const data = await resp.json();
  return {
    engine: "tavily",
    results: (data.results ?? []).map((r) => ({
      url: r.url ?? "",
      content: r.raw_content ?? "",
    })),
    failed: data.failed_results ?? [],
  };
}
```

### scripts/extract.mjs

```
#!/usr/bin/env node

// web-search-pro extract: Extract readable content from URLs
// Supports: Tavily Extract, Exa livecrawl

import * as tavily from "./engines/tavily.mjs";
import * as exa from "./engines/exa.mjs";

function usage() {
  console.error(`web-search-pro extract — Extract readable content from URLs

Usage:
  extract.mjs "url1" ["url2" ...] [options]

Options:
  --engine <name>    Force engine: tavily|exa (default: auto)
  --json             Output raw JSON instead of Markdown

Environment variables (at least one):
  TAVILY_API_KEY     Tavily Extract API
  EXA_API_KEY        Exa contents API with livecrawl`);
  process.exit(2);
}

const args = process.argv.slice(2);
if (args.length === 0 || args[0] === "-h" || args[0] === "--help") usage();

let engineName = null;
let json = false;
const urls = [];

for (let i = 0; i < args.length; i++) {
  if (args[i] === "--engine") { engineName = args[++i]; continue; }
  if (args[i] === "--json") { json = true; continue; }
  if (!args[i].startsWith("-")) { urls.push(args[i]); continue; }
  console.error(`Unknown option: ${args[i]}`);
  usage();
}

if (urls.length === 0) {
  console.error("No URLs provided");
  usage();
}

const engines = [tavily, exa];

function selectEngine() {
  if (engineName) {
    const eng = engines.find((e) => e.name() === engineName);
    if (!eng) { console.error(`Unknown extract engine: ${engineName}`); process.exit(1); }
    if (!eng.isAvailable()) { console.error(`${engineName} API key not configured`); process.exit(1); }
    return eng;
  }
  // Prefer Tavily for extraction (purpose-built)
  for (const eng of engines) {
    if (eng.isAvailable()) return eng;
  }
  console.error("No extract engine available. Set TAVILY_API_KEY or EXA_API_KEY");
  process.exit(1);
}

try {
  const engine = selectEngine();
  const result = await engine.extract(urls);

  if (json) {
    console.log(JSON.stringify(result, null, 2));
  } else {
    for (const r of result.results) {
      console.log(`# ${r.url}\n`);
      console.log(r.content || "(no content extracted)");
      console.log("\n---\n");
    }
    if (result.failed?.length) {
      console.log("## Failed URLs\n");
      for (const f of result.failed) {
        console.log(`- ${f.url}: ${f.error}`);
      }
    }
  }
} catch (err) {
  console.error(`Error: ${err.message}`);
  process.exit(1);
}
```

### scripts/search.mjs

```
#!/usr/bin/env node

// web-search-pro: Unified multi-engine search with full parameter support
// Engines: Tavily, Exa, Serper, SerpAPI
// Priority: Tavily > Exa > Serper > SerpAPI (auto-select based on query + available keys)

import * as tavily from "./engines/tavily.mjs";
import * as exa from "./engines/exa.mjs";
import * as serper from "./engines/serper.mjs";
import * as serpapi from "./engines/serpapi.mjs";

const ENGINES = { tavily, exa, serper, serpapi };
const ENGINE_LIST = [tavily, exa, serper, serpapi]; // priority order

function usage() {
  console.error(`web-search-pro — Multi-engine AI search with full parameter control

Usage:
  search.mjs "query" [options]

Options:
  --engine <name>           Force engine: tavily|exa|serper|serpapi (default: auto)
  -n <count>                Number of results (default: 5)
  --deep                    Deep/advanced search mode
  --news                    News search mode
  --days <n>                Limit news to last N days (Tavily only)
  --include-domains <d,...> Only search these domains (comma-separated)
  --exclude-domains <d,...> Exclude these domains (comma-separated)
  --time-range <range>      Time filter: day|week|month|year
  --from <YYYY-MM-DD>       Results published after this date
  --to <YYYY-MM-DD>         Results published before this date
  --search-engine <name>    SerpAPI sub-engine: google|bing|baidu|yandex|duckduckgo
  --country <code>          Country code (e.g., us, cn, de)
  --lang <code>             Language code (e.g., en, zh, de)
  --json                    Output raw JSON instead of Markdown

Environment variables (configure at least one):
  TAVILY_API_KEY            Tavily API key (recommended, AI-optimized)
  EXA_API_KEY               Exa API key (semantic search)
  SERPER_API_KEY             Serper API key (Google SERP)
  SERPAPI_API_KEY             SerpAPI key (multi-engine)`);
  process.exit(2);
}

// Parse arguments
const args = process.argv.slice(2);
if (args.length === 0 || args[0] === "-h" || args[0] === "--help") usage();

const query = args[0];
const opts = {
  engine: null,
  count: 5,
  deep: false,
  news: false,
  days: null,
  includeDomains: null,
  excludeDomains: null,
  timeRange: null,
  fromDate: null,
  toDate: null,
  searchEngine: null,
  country: null,
  lang: null,
  json: false,
};

for (let i = 1; i < args.length; i++) {
  const a = args[i];
  switch (a) {
    case "--engine": opts.engine = args[++i]; break;
    case "-n": opts.count = parseInt(args[++i], 10); break;
    case "--deep": opts.deep = true; break;
    case "--news": opts.news = true; break;
    case "--days": opts.days = parseInt(args[++i], 10); break;
    case "--include-domains": opts.includeDomains = args[++i].split(",").map(s => s.trim()); break;
    case "--exclude-domains": opts.excludeDomains = args[++i].split(",").map(s => s.trim()); break;
    case "--time-range": opts.timeRange = args[++i]; break;
    case "--from": opts.fromDate = args[++i]; break;
    case "--to": opts.toDate = args[++i]; break;
    case "--search-engine": opts.searchEngine = args[++i]; break;
    case "--country": opts.country = args[++i]; break;
    case "--lang": opts.lang = args[++i]; break;
    case "--json": opts.json = true; break;
    default:
      console.error(`Unknown option: ${a}`);
      usage();
  }
}

// Engine selection logic
function selectEngine(opts) {
  // Explicit engine choice
  if (opts.engine) {
    const eng = ENGINES[opts.engine];
    if (!eng) {
      console.error(`Unknown engine: ${opts.engine}. Available: ${Object.keys(ENGINES).join(", ")}`);
      process.exit(1);
    }
    if (!eng.isAvailable()) {
      console.error(`Engine ${opts.engine} selected but API key not configured.`);
      process.exit(1);
    }
    return eng;
  }

  // SerpAPI sub-engine requested → force SerpAPI
  if (opts.searchEngine && opts.searchEngine !== "google") {
    if (serpapi.isAvailable()) return serpapi;
    console.error(`--search-engine ${opts.searchEngine} requires SERPAPI_API_KEY`);
    process.exit(1);
  }

  // News search → prefer Serper (Google News best coverage), then Tavily
  if (opts.news) {
    if (serper.isAvailable()) return serper;
    if (tavily.isAvailable()) return tavily;
  }

  // Deep search → prefer Tavily advanced, then Exa deep
  if (opts.deep) {
    if (tavily.isAvailable()) return tavily;
    if (exa.isAvailable()) return exa;
  }

  // Domain filtering → prefer Tavily/Exa (native support), then Serper/SerpAPI (query hack)
  if (opts.includeDomains?.length || opts.excludeDomains?.length) {
    if (tavily.isAvailable()) return tavily;
    if (exa.isAvailable()) return exa;
  }

  // Default priority: Tavily > Exa > Serper > SerpAPI
  for (const eng of ENGINE_LIST) {
    if (eng.isAvailable()) return eng;
  }

  console.error("No search engine configured. Set at least one API key:");
  console.error("  TAVILY_API_KEY, EXA_API_KEY, SERPER_API_KEY, or SERPAPI_API_KEY");
  process.exit(1);
}

// Format output
function formatMarkdown(result, query) {
  const lines = [];
  lines.push(`## Search: ${query}`);
  lines.push(`**Engine**: ${result.engine}\n`);

  if (result.answer) {
    lines.push(`### Answer\n`);
    lines.push(result.answer);
    lines.push("\n---\n");
  }

  lines.push(`### Results (${result.results.length})\n`);
  for (const r of result.results) {
    const score = r.score ? ` (${(r.score * 100).toFixed(0)}%)` : "";
    const date = r.date ? ` [${r.date}]` : r.publishedDate ? ` [${r.publishedDate.slice(0, 10)}]` : "";
    lines.push(`- **${r.title}**${score}${date}`);
    lines.push(`  ${r.url}`);
    if (r.content) {
      lines.push(`  ${r.content.slice(0, 400)}${r.content.length > 400 ? "..." : ""}`);
    }
    lines.push("");
  }
  return lines.join("\n");
}

// Main
try {
  const engine = selectEngine(opts);
  const result = await engine.search(query, opts);

  if (opts.json) {
    console.log(JSON.stringify(result, null, 2));
  } else {
    console.log(formatMarkdown(result, query));
  }
} catch (err) {
  console.error(`Error: ${err.message}`);
  process.exit(1);
}
```

