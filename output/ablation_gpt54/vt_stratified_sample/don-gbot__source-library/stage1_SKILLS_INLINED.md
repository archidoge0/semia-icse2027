---
name: source-library
description: >
  Searchable knowledge base that captures and cross-references everything users share.
  Auto-triggers when user shares ANY URL (article, tweet, thread, repo, video, paper).
  Saves structured summaries with key claims, quotes, analysis, tags, and decay tracking.
  Cross-references sources, maps connections, detects conflicts, and manages reading queue.
  Triggers on: shared URLs, "source library", "what have I read", "search sources",
  "find that article about", "remember when I shared", "conflicts", "connections".
  Do NOT use for general web browsing, bookmark management, or fetching pages without saving.
allowed-tools: "Bash(node:*)"
compatibility: >
  Requires Node.js 18+. Uses local markdown search for retrieval.
  No API keys needed. No external dependencies. Works on Linux/macOS.
metadata:
  author: DaDefiDon
  version: 2.0.0
  category: knowledge-management
  tags: [sources, research, knowledge-base, cross-reference]
---

# Source Library

A persistent, searchable knowledge base built from everything the user shares. Not a bookmark manager — a cross-referenced memory system with connection mapping, conflict detection, and confidence decay.

## Quick Start

1. `node scripts/source-library.js setup` — creates directories
2. Share any URL in chat — the agent auto-processes and saves it
3. Use `node scripts/source-library.js search "query"` to find past sources

## Auto-Trigger Behavior

When the user shares **any URL**, without being asked:

1. **Search first** — use local source search to find related existing sources. Surface specific connections.
2. **Analyze with context** — discuss the new source with existing knowledge layered in.
3. **Save with substance:**
   ```bash
   node scripts/source-library.js save --name "Title" --url "https://..." --author "Name" --type "article" --tags "topic1, topic2" --claims "Claim 1. Claim 2." --analysis "Why this matters" --context "How it came up"
   ```
4. Every entry must be useful months later without re-reading the original.

## Command Reference

All commands via `node scripts/source-library.js <command>`:

| Command | Description |
|---------|-------------|
| `setup` | Create directories, first-run welcome |
| `save --name "..." --url "..." [--author --type --tags --summary --claims --analysis --context --slug --related --decay --date --force]` | Save a source |
| `list [--type tweet] [--tag crypto] [--decay]` | List sources with optional filters |
| `search "query" [--limit 10]` | Search local source summaries with relevance scoring |
| `stats` | Library statistics (total, by type, by tag, disk usage) |
| `connections [--clusters\|--orphans]` | Map relationships between sources |
| `conflicts` | Detect contradictions via sentiment heuristics |
| `queue add "url" [--note "..."]` | Add URL to reading queue |
| `queue list` | Show queued items |
| `queue next` | Show oldest unprocessed item |
| `queue done "url-or-index"` | Remove from queue |
| `teach "topic" [--limit 20]` | Synthesize knowledge from related sources |
| `import file.json` | Bulk import from JSON (full objects or URL array) |

## Entry Format

Each source lives at `life/source/{slug}/summary.md`:

```markdown
# Title

**Source:** URL
**Author:** Name (@handle)
**Date:** YYYY-MM-DD
**Type:** tweet|thread|article|repo|video|paper
**Tags:** comma-separated
**Decay:** fast|normal|slow

## Key Claims
- Actual arguments, mechanics, data points
- Specific enough to be useful without re-reading original

## Notable Quotes
- Direct quotes worth remembering verbatim

## Analysis
What matters. Connections to other knowledge. Why it's significant.

## Context
Why it was shared. Decisions made based on this.

## Related Sources
- [[other-source-slug]]
```

## Quality Rules

1. **No vibes.** "Interesting macro take" is worthless. Capture specific claims, mechanics, data.
2. **Capture mechanics, not conclusions.** Store the reasoning, not just the takeaway.
3. **Include quotes.** Direct quotes are highest-fidelity knowledge.
4. **Tag generously.** Tags enable future discovery. Include topic, author, domain, entities.
5. **Record decisions.** If a source led to action, capture that in Context.
6. **Cross-reference.** A connected source is knowledge; an isolated source is a bookmark.

## Do NOT Use For

- General web browsing or page fetching without saving
- Bookmark management (no "save for later" without substance)
- Summarizing pages the user didn't ask to save
- Anything outside the user's knowledge base

## [Additional Markdown]

### README.md

# Source Library

A persistent, searchable knowledge base for OpenClaw agents. Every link you share gets analyzed, cross-referenced, and filed — building a personal research library that gets smarter over time.

## What It Does

- **Auto-captures URLs** — Share any link in chat and your agent saves it with structured metadata, key claims, and analysis
- **Cross-references everything** — Maps connections between sources, detects contradictions, clusters by topic
- **Local relevance search** — Searches your `life/source/*/summary.md` files by title, tags, key claims, and analysis with relevance scores. Zero API keys needed.
- **Confidence decay** — Tracks freshness so you know which sources are stale
- **Reading queue** — Save URLs to process later

## Install

```bash
clawhub install source-library
```

Then in chat, tell your agent to run setup:
```
Run: node scripts/source-library.js setup
```

That's it. Share a URL and your agent handles the rest.

## Requirements

- Node.js 18+
- OpenClaw workspace
- No API keys, no external dependencies

## Commands

All via `node scripts/source-library.js <command>`:

- `setup` — First-run directory creation
- `save` — Save a source with metadata, claims, analysis
- `list` — Browse your library with filters
- `search "query"` — Local relevance search across saved source summaries
- `stats` — Library stats
- `connections` — Map how sources relate to each other
- `conflicts` — Detect contradictions between sources
- `queue add|list|next|done` — Manage reading list
- `teach "topic"` — Synthesize knowledge across sources
- `import file.json` — Bulk import

## How It Works

Sources are stored as markdown files at `life/source/{slug}/summary.md` in your workspace. The built-in `search` command scans and ranks these local files directly — no separate database, no vector store to maintain, no API keys to configure.

Each source captures: title, URL, author, date, type, tags, key claims, notable quotes, analysis, and context. The agent fills these in automatically when you share a link.

The real value is in the cross-referencing. As your library grows, every new source gets connected to what you already know. "This echoes what Dalio said about capital wars" is more useful than a bookmark.

## Example

Here's what a saved source looks like with real content:

```markdown
# Ryan Carson - Code Factory: Agent Auto-Write + Review Setup

**Source:** https://x.com/ryancarson/status/2023452909883609111
**Author:** Ryan Carson (@ryancarson)
**Date:** 2026-02-16
**Type:** thread
**Tags:** ai-workflow, coding-agents, ci-cd, code-review

## Key Claims
- Risk-tier contracts (JSON defining high/low risk paths) remove ambiguity in agent PRs
- Current-head SHA matching is non-negotiable — stale review evidence leads to merging bad code
- Automated remediation loops (agent reads findings → patches → pushes) cut loop time significantly

## Analysis
Production-grade CI/CD for fully autonomous agent coding. The repo enforces quality
through risk tiers and deterministic review loops, not human reviewers.

## Context
Shared during workflow optimization session. Relevant pattern for future dev pipelines.
```

## Author

Built by [@DaDefiDon](https://x.com/DaDefiDon)

## License

ISC


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "don-gbot",
  "slug": "source-library",
  "displayName": "Source Library",
  "latest": {
    "version": "2.1.1",
    "publishedAt": 1771711731934,
    "commit": "https://github.com/openclaw/skills/commit/0ff1c01681d1a166c5211884e17c4c7afbec8530"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "source-library",
  "version": "2.1.1",
  "description": "Persistent searchable knowledge base for OpenClaw agents",
  "main": "scripts/source-library.js",
  "scripts": {
    "test": "node scripts/test.js"
  },
  "author": "DaDefiDon",
  "license": "ISC"
}
```

### scripts/source-library.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

function findWorkspaceRoot() {
  if (process.env.OPENCLAW_WORKSPACE) return process.env.OPENCLAW_WORKSPACE;
  const markers = ['SOUL.md', 'AGENTS.md'];
  let dir = path.resolve(__dirname, '..', '..', '..');
  for (let i = 0; i < 10; i++) {
    if (markers.some(m => fs.existsSync(path.join(dir, m)))) return dir;
    const parent = path.dirname(dir);
    if (parent === dir) break;
    dir = parent;
  }
  return process.cwd();
}

const WORKSPACE = findWorkspaceRoot();
const SOURCES_DIR = path.join(WORKSPACE, 'life', 'source');
const DATA_DIR = path.join(WORKSPACE, 'data');
const QUEUE_FILE = path.join(DATA_DIR, 'source-queue.json');

const SUMMARY_TEMPLATE = `# {TITLE}

**Source:** {URL}
**Author:** {AUTHOR}
**Date:** {DATE}
**Type:** {TYPE}
**Tags:** {TAGS}
**Decay:** {DECAY}

## Summary
{SUMMARY}

## Key Claims
{CLAIMS}

## Notable Quotes
{QUOTES}

## Analysis
{ANALYSIS}

## Context
{CONTEXT}

## Related Sources
{RELATED}
`;

const KEYWORD_TAG_MAP = {
  bitcoin: ['crypto', 'bitcoin'], btc: ['crypto', 'bitcoin'],
  ethereum: ['crypto', 'ethereum'], eth: ['crypto', 'ethereum'],
  solana: ['crypto', 'solana'], defi: ['crypto', 'defi'],
  ai: ['ai-agents'], llm: ['ai-agents'], agent: ['ai-agents'],
  macro: ['macro', 'economics'], fed: ['macro', 'economics'],
  inflation: ['macro', 'economics'], recession: ['macro', 'economics'],
  geopolitics: ['geopolitics'], war: ['geopolitics'],
  startup: ['venture', 'startups'], vc: ['venture', 'startups'],
  security: ['security'], exploit: ['security'],
  saas: ['saas', 'business'], trump: ['politics'], election: ['politics']
};

const TRACKING_PARAMS = new Set([
  'fbclid', 'gclid', 'dclid', 'msclkid', 'mc_cid', 'mc_eid', 'igshid', 'ref', 'ref_src', 'source'
]);

function slugify(text) {
  return String(text || '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
}

function ensureDir(p) {
  if (!fs.existsSync(p)) fs.mkdirSync(p, { recursive: true });
}

function suggestTags(text) {
  if (!text) return '';
  const lower = text.toLowerCase();
  const tags = new Set();
  for (const [kw, t] of Object.entries(KEYWORD_TAG_MAP)) {
    if (lower.includes(kw)) t.forEach(tag => tags.add(tag));
  }
  return Array.from(tags).join(', ');
}

function parseArgs(args) {
  const opts = {};
  const positional = [];
  for (let i = 0; i < args.length; i++) {
    if (args[i].startsWith('--')) {
      const key = args[i].slice(2);
      if (i + 1 < args.length && !args[i + 1].startsWith('--')) opts[key] = args[++i];
      else opts[key] = true;
    } else positional.push(args[i]);
  }
  return { opts, positional };
}

function extractMeta(content, key) {
  const m = content.match(new RegExp(`\\*\\*${key}\\*\\*\\s*(.+)`));
  return m ? m[1].trim() : '';
}

function parseSummary(content, slug) {
  const lines = content.split('\n');
  const source = { slug };
  source.title = lines.find(l => l.startsWith('# '))?.slice(2) || slug;
  source.url = extractMeta(content, 'Source:');
  source.author = extractMeta(content, 'Author:');
  source.date = extractMeta(content, 'Date:');
  source.type = extractMeta(content, 'Type:');
  source.tags = extractMeta(content, 'Tags:').split(',').map(t => t.trim()).filter(Boolean);
  source.decayRate = extractMeta(content, 'Decay:') || 'normal';
  return source;
}

function formatClaims(claims) {
  if (!claims) return '';
  if (typeof claims === 'string') return claims.split(/\n|\\n|\. /).map(c => c.trim()).filter(Boolean).map(c => `- ${c}`).join('\n');
  if (Array.isArray(claims)) return claims.map(c => `- ${c}`).join('\n');
  return '';
}

function formatQuotes(quotes) {
  if (!quotes) return '';
  if (typeof quotes === 'string') return quotes.split('\n').map(q => q.trim()).filter(Boolean).map(q => `- "${q}"`).join('\n');
  if (Array.isArray(quotes)) return quotes.map(q => `- "${q}"`).join('\n');
  return '';
}

function isValidDate(dateStr) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(String(dateStr || ''))) return false;
  const d = new Date(`${dateStr}T00:00:00Z`);
  return !Number.isNaN(d.getTime()) && d.toISOString().slice(0, 10) === dateStr;
}

function normalizeDateInput(dateStr, contextLabel = 'date') {
  const today = new Date().toISOString().split('T')[0];
  if (!dateStr) return today;
  if (isValidDate(dateStr)) return dateStr;
  console.warn(`Warning: invalid ${contextLabel} "${dateStr}". Falling back to ${today}. Expected YYYY-MM-DD.`);
  return today;
}

function sortDateValue(dateStr) {
  if (!isValidDate(dateStr)) return 0;
  return new Date(`${dateStr}T00:00:00Z`).getTime();
}

function calculateFreshness(dateStr, decayRate = 'normal') {
  if (!isValidDate(dateStr)) return { tier: '🔴', label: 'Stale', days: 999 };
  const days = Math.floor((Date.now() - new Date(`${dateStr}T00:00:00Z`).getTime()) / 86400000);
  let adj = days;
  if (decayRate === 'fast') adj *= 2;
  if (decayRate === 'slow') adj *= 0.5;
  if (adj <= 7) return { tier: '🟢', label: 'Fresh', days };
  if (adj <= 30) return { tier: '🟡', label: 'Recent', days };
  if (adj <= 90) return { tier: '🟠', label: 'Aging', days };
  return { tier: '🔴', label: 'Stale', days };
}

function canonicalizeUrl(rawUrl) {
  try {
    const u = new URL(String(rawUrl).trim());
    u.protocol = 'https:';
    u.hostname = u.hostname.toLowerCase().replace(/^www\./, '');
    for (const key of [...u.searchParams.keys()]) {
      const lower = key.toLowerCase();
      if (lower.startsWith('utm_') || TRACKING_PARAMS.has(lower)) u.searchParams.delete(key);
    }
    u.hash = '';
    const pathName = u.pathname.replace(/\/+$/, '');
    u.pathname = pathName || '/';
    u.searchParams.sort();
    return u.toString();
  } catch {
    return String(rawUrl || '').trim();
  }
}

function findPossibleDuplicateSlugByUrl(url) {
  if (!url || !fs.existsSync(SOURCES_DIR)) return null;
  const target = canonicalizeUrl(url);
  for (const entry of fs.readdirSync(SOURCES_DIR)) {
    if (entry === 'README.md') continue;
    const sp = path.join(SOURCES_DIR, entry, 'summary.md');
    if (!fs.existsSync(sp)) continue;
    try {
      const content = fs.readFileSync(sp, 'utf8');
      const existing = extractMeta(content, 'Source:');
      if (!existing) continue;
      if (canonicalizeUrl(existing) === target) return entry;
    } catch (e) {
      console.warn(`Warning: failed duplicate URL scan for ${sp}: ${e.message}`);
    }
  }
  return null;
}

function saveSource(name, data) {
  const slug = data.slug || slugify(name);
  const sourceDir = path.join(SOURCES_DIR, slug);
  ensureDir(sourceDir);

  const summaryPath = path.join(sourceDir, 'summary.md');
  if (fs.existsSync(summaryPath) && data.force !== true) {
    console.error(`Source already exists at ${summaryPath}. Use --force to overwrite.`);
    process.exit(1);
  }

  const normalizedDate = normalizeDateInput(data.date, 'date');

  let tags = data.tags;
  if (!tags && (data.claims || data.analysis || data.summary)) {
    tags = suggestTags(`${data.claims || ''} ${data.analysis || ''} ${data.summary || ''}`);
    if (tags) console.log(`Auto-generated tags: ${tags}`);
  }

  let related = '';
  if (data.related) related = data.related.split(',').map(s => `- [[${s.trim()}]]`).join('\n');

  const canonicalUrl = data.url ? canonicalizeUrl(data.url) : '';
  if (canonicalUrl) {
    const possibleDup = findPossibleDuplicateSlugByUrl(canonicalUrl);
    if (possibleDup && possibleDup !== slug) {
      console.warn(`Possible duplicate: ${possibleDup}`);
    }
  }

  const content = SUMMARY_TEMPLATE
    .replace('{TITLE}', data.title || name)
    .replace('{URL}', canonicalUrl)
    .replace('{AUTHOR}', data.author || '')
    .replace('{DATE}', normalizedDate)
    .replace('{TYPE}', data.type || '')
    .replace('{TAGS}', tags || '')
    .replace('{DECAY}', data.decay || 'normal')
    .replace('{SUMMARY}', data.summary || '')
    .replace('{CLAIMS}', formatClaims(data.claims))
    .replace('{QUOTES}', formatQuotes(data.quotes))
    .replace('{ANALYSIS}', data.analysis || '')
    .replace('{CONTEXT}', data.context || '')
    .replace('{RELATED}', related);

  fs.writeFileSync(summaryPath, content);
  console.log(`Saved source: ${slug}`);

  const tagList = (tags || '').split(',').map(t => t.trim()).filter(Boolean);
  if (tagList.length > 0) {
    const all = listSources();
    const rel = all.filter(s => s.slug !== slug && tagList.filter(t => s.tags.includes(t)).length >= 2);
    if (rel.length) {
      console.log('\nRelated sources:');
      rel.forEach(s => console.log(`  ${s.slug} - ${s.title}`));
    }
  }
  return slug;
}

function listSources(filter = {}) {
  if (!fs.existsSync(SOURCES_DIR)) return [];
  const sources = [];
  for (const entry of fs.readdirSync(SOURCES_DIR)) {
    if (entry === 'README.md') continue;
    const sp = path.join(SOURCES_DIR, entry, 'summary.md');
    if (!fs.existsSync(sp)) continue;
    const source = parseSummary(fs.readFileSync(sp, 'utf8'), entry);
    if (filter.type && source.type !== filter.type) continue;
    if (filter.tag && !source.tags.includes(filter.tag)) continue;
    if (filter.decay) source.freshness = calculateFreshness(source.date, source.decayRate);
    sources.push(source);
  }
  return sources.sort((a, b) => sortDateValue(b.date) - sortDateValue(a.date));
}

function getStats() {
  if (!fs.existsSync(SOURCES_DIR)) return { total: 0, byType: {}, byTag: {}, diskUsage: 0 };
  const stats = { total: 0, byType: {}, byTag: {}, diskUsage: 0 };
  for (const entry of fs.readdirSync(SOURCES_DIR)) {
    if (entry === 'README.md') continue;
    const sp = path.join(SOURCES_DIR, entry, 'summary.md');
    if (!fs.existsSync(sp)) continue;
    stats.total++;
    const s = parseSummary(fs.readFileSync(sp, 'utf8'), entry);
    stats.byType[s.type] = (stats.byType[s.type] || 0) + 1;
    s.tags.forEach(t => { stats.byTag[t] = (stats.byTag[t] || 0) + 1; });
    stats.diskUsage += fs.statSync(sp).size;
  }
  return stats;
}

function readAllSourcesFull() {
  if (!fs.existsSync(SOURCES_DIR)) return [];
  const sources = [];
  for (const entry of fs.readdirSync(SOURCES_DIR)) {
    if (entry === 'README.md') continue;
    const sp = path.join(SOURCES_DIR, entry, 'summary.md');
    if (!fs.existsSync(sp)) continue;
    try {
      const content = fs.readFileSync(sp, 'utf8');
      const lines = content.split('\n');
      const title = lines.find(l => l.startsWith('# '))?.slice(2).trim() || entry;
      const tagsStr = (lines.find(l => l.includes('**Tags:**')) || '').replace('**Tags:**', '').trim();
      const tags = tagsStr.split(',').map(t => t.trim().toLowerCase()).filter(Boolean);
      const ci = lines.findIndex(l => l.includes('## Key Claims'));
      const ce = lines.findIndex((l, i) => i > ci && l.startsWith('##'));
      const claims = (ce > -1 ? lines.slice(ci + 1, ce) : lines.slice(ci + 1)).join(' ').toLowerCase();
      sources.push({ slug: entry, title, tags, claims, content: content.toLowerCase() });
    } catch (e) {
      console.warn(`Warning: failed parsing source file ${sp}: ${e.message}`);
    }
  }
  return sources;
}

function runConnections(subCmd) {
  const sources = readAllSourcesFull();
  if (sources.length === 0) { console.log('No sources found.'); return; }

  const tagConns = [];
  for (let i = 0; i < sources.length; i++) {
    for (let j = i + 1; j < sources.length; j++) {
      const shared = sources[i].tags.filter(t => sources[j].tags.includes(t));
      if (shared.length > 0) tagConns.push({ s1: sources[i], s2: sources[j], sharedTags: shared, strength: shared.length });
    }
  }

  const keywords = ['agents', 'openclaw', 'crypto', 'bitcoin', 'ethereum', 'saas', 'macro', 'trading', 'venture', 'startup', 'llm', 'market', 'capital', 'inflation', 'geopolitics', 'platform'];
  const kwConns = [];
  for (let i = 0; i < sources.length; i++) {
    for (let j = i + 1; j < sources.length; j++) {
      const shared = keywords.filter(k => sources[i].claims.includes(k) && sources[j].claims.includes(k));
      if (shared.length >= 3) kwConns.push({ s1: sources[i], s2: sources[j], sharedKeywords: shared, strength: shared.length });
    }
  }

  const allConns = [...tagConns, ...kwConns];
  const visited = new Set();
  const graph = {};
  sources.forEach(s => graph[s.slug] = []);
  allConns.forEach(c => {
    if (c.strength >= 2) { graph[c.s1.slug].push(c.s2.slug); graph[c.s2.slug].push(c.s1.slug); }
  });

  const clusters = [];
  function dfs(node, cluster) {
    if (visited.has(node)) return;
    visited.add(node);
    cluster.push(node);
    graph[node].forEach(n => dfs(n, cluster));
  }

  sources.forEach(s => {
    if (!visited.has(s.slug)) {
      const cl = [];
      dfs(s.slug, cl);
      if (cl.length > 1) {
        const allTags = cl.flatMap(slug => sources.find(x => x.slug === slug).tags);
        const tc = {};
        allTags.forEach(t => tc[t] = (tc[t] || 0) + 1);
        const top = Object.entries(tc).sort((a, b) => b[1] - a[1]).slice(0, 3).map(([t]) => t);
        clusters.push({ topic: top.join(', ') || 'Mixed', sources: cl, size: cl.length });
      }
    }
  });

  const connectedSlugs = new Set();
  allConns.forEach(c => { connectedSlugs.add(c.s1.slug); connectedSlugs.add(c.s2.slug); });
  const orphans = sources.filter(s => !connectedSlugs.has(s.slug));

  if (subCmd === '--clusters') {
    console.log('# Source Clusters\n');
    clusters.forEach((cl, i) => {
      console.log(`## ${i + 1}. ${cl.topic} (${cl.size} sources)`);
      cl.sources.forEach(slug => console.log(`- ${sources.find(s => s.slug === slug).title}`));
      console.log();
    });
    if (!clusters.length) console.log('No clusters found.');
  } else if (subCmd === '--orphans') {
    console.log('# Orphan Sources\n');
    orphans.forEach(s => console.log(`- ${s.title} (${s.tags.join(', ') || 'no tags'})`));
    if (!orphans.length) console.log('All sources connected.');
  } else {
    console.log('# Source Connection Graph\n');
    console.log(`Total sources: ${sources.length}`);
    console.log(`Connections: ${allConns.length}`);
    console.log(`Clusters: ${clusters.length}`);
    console.log(`Orphans: ${orphans.length}\n`);
    if (clusters.length) {
      console.log('## Clusters');
      clusters.forEach((cl, i) => {
        console.log(`\n### ${i + 1}. ${cl.topic} (${cl.size})`);
        cl.sources.forEach(slug => console.log(`- ${sources.find(s => s.slug === slug).title}`));
      });
      console.log();
    }
    if (tagConns.length) {
      console.log('## Tag Connections\n');
      tagConns.forEach(c => console.log(`${c.s1.title} ↔ ${c.s2.title} (${c.sharedTags.join(', ')})`));
      console.log();
    }
    if (orphans.length) {
      console.log('## Orphans\n');
      orphans.forEach(s => console.log(`- ${s.title}`));
    }
  }
}

const POS_KW = ['bullish', 'growth', 'increase', 'rise', 'surge', 'rally', 'optimistic', 'positive', 'strong', 'recovery', 'expansion', 'success'];
const NEG_KW = ['bearish', 'decline', 'decrease', 'fall', 'crash', 'dump', 'pessimistic', 'negative', 'weak', 'recession', 'contraction', 'failure'];
const ENTITIES = ['bitcoin', 'btc', 'ethereum', 'eth', 'crypto', 'ai', 'agents', 'llm', 'fed', 'inflation', 'recession', 'economy', 'china', 'saas', 'startup', 'venture', 'tesla', 'nvidia', 'trump', 'solana'];

function runConflicts() {
  const sources = readAllSourcesFull().filter(s => s.claims.trim());
  if (sources.length < 2) { console.log('Need at least 2 sources with Key Claims.'); return; }
  console.log(`Analyzing ${sources.length} sources for conflicts...\n`);
  const conflicts = [];
  for (let i = 0; i < sources.length; i++) {
    for (let j = i + 1; j < sources.length; j++) {
      const s1 = sources[i], s2 = sources[j];
      const common = ENTITIES.filter(e => s1.claims.includes(e) && s2.claims.includes(e));
      const entityConflicts = [];
      for (const e of common) {
        const sent = (text) => {
          const hp = POS_KW.some(k => text.includes(k));
          const hn = NEG_KW.some(k => text.includes(k));
          return hp && !hn ? 'positive' : hn && !hp ? 'negative' : hp && hn ? 'mixed' : 'neutral';
        };
        const se1 = sent(s1.claims), se2 = sent(s2.claims);
        if ((se1 === 'positive' && se2 === 'negative') || (se1 === 'negative' && se2 === 'positive')) {
          entityConflicts.push({ entity: e, sentiment1: se1, sentiment2: se2 });
        }
      }
      if (entityConflicts.length) conflicts.push({ s1, s2, conflicts: entityConflicts });
    }
  }
  console.log('# Source Conflict Detection\n');
  console.log('**Note:** Heuristic — review manually.\n');
  if (!conflicts.length) { console.log('No conflicts detected.'); return; }
  console.log(`Found ${conflicts.length} potential conflict(s):\n`);
  conflicts.forEach((c, i) => {
    console.log(`## ${i + 1}. ${c.s1.title} vs ${c.s2.title}`);
    c.conflicts.forEach(ec => console.log(`  Conflicting on: ${ec.entity} (${ec.sentiment1} vs ${ec.sentiment2})`));
    console.log();
  });
}

function loadQueue() {
  try { return JSON.parse(fs.readFileSync(QUEUE_FILE, 'utf8')); } catch { return []; }
}
function saveQueue(q) {
  ensureDir(DATA_DIR);
  fs.writeFileSync(QUEUE_FILE, JSON.stringify(q, null, 2));
}

function runQueue(subCmd, args) {
  const { opts, positional } = parseArgs(args);
  switch (subCmd) {
    case 'add': {
      const url = positional[0];
      if (!url) { console.error('Usage: queue add "url" [--note "..."]'); process.exit(1); }
      const queue = loadQueue();
      if (queue.find(i => i.url === url)) { console.log('Already in queue.'); return; }
      queue.push({ id: Date.now(), url, note: opts.note || '', added: new Date().toISOString(), processed: false });
      saveQueue(queue);
      console.log(`Added to queue: ${url}`);
      break;
    }
    case 'list': {
      const q = loadQueue();
      if (!q.length) { console.log('Queue is empty.'); return; }
      console.log(`Reading Queue (${q.length} items)\n`);
      q.forEach((item, i) => {
        console.log(`${i + 1}. ${item.url}`);
        if (item.note) console.log(`   Note: ${item.note}`);
      });
      break;
    }
    case 'next': {
      const q = loadQueue();
      if (!q.length) { console.log('Queue is empty.'); return; }
      const next = q.find(i => !i.processed) || q[0];
      console.log(`Next: ${next.url}`);
      if (next.note) console.log(`Note: ${next.note}`);
      console.log(`${q.filter(i => !i.processed).length} remaining`);
      break;
    }
    case 'done': {
      const target = positional[0];
      if (!target) { console.error('Usage: queue done "url-or-index"'); process.exit(1); }
      const q = loadQueue();
      let item;
      if (/^\d+$/.test(target)) {
        const idx = Number.parseInt(target, 10) - 1;
        if (idx < 0 || idx >= q.length) {
          console.error(`Not found in queue: index ${target} out of bounds.`);
          return;
        }
        item = q[idx];
      } else {
        item = q.find(i => i.url === target);
      }
      if (!item) { console.error('Not found in queue.'); return; }
      const newQ = q.filter(i => i.id !== item.id);
      saveQueue(newQ);
      console.log(`Removed: ${item.url} (${newQ.length} remaining)`);
      break;
    }
    default:
      console.log('Usage: queue add|list|next|done');
  }
}

function runTeach(topic, limit = 20) {
  if (!topic) { console.error('Usage: teach "topic" [--limit 20]'); process.exit(1); }
  if (!fs.existsSync(SOURCES_DIR)) { console.log('No sources found.'); return; }

  const topicWords = topic.toLowerCase().split(/\s+/);
  const allSources = [];
  for (const entry of fs.readdirSync(SOURCES_DIR)) {
    if (entry === 'README.md') continue;
    const sp = path.join(SOURCES_DIR, entry, 'summary.md');
    if (!fs.existsSync(sp)) continue;
    const content = fs.readFileSync(sp, 'utf8');
    const lower = content.toLowerCase();
    const hasMatch = topicWords.some(w => lower.includes(w));
    if (!hasMatch) continue;
    const s = parseSummary(content, entry);
    const am = content.match(/## Analysis\n(.*?)(?:\n##|$)/s);
    s.fullAnalysis = am ? am[1].trim() : '';
    s.analysisSummary = s.fullAnalysis.split(/[.!?]/)[0]?.trim() + '.' || '';
    const cm = content.match(/## Key Claims\n(.*?)(?:\n##|$)/s);
    s.claims = cm ? cm[1].trim().split('\n').map(l => l.replace(/^- /, '').trim()).filter(Boolean) : [];
    allSources.push(s);
  }

  const sources = allSources.sort((a, b) => sortDateValue(b.date) - sortDateValue(a.date)).slice(0, limit);
  if (!sources.length) { console.log(`No sources found for: ${topic}`); return; }

  console.log(`# What you know about: ${topic}\n`);
  console.log(`## Sources (${sources.length})`);
  sources.forEach(s => console.log(`- ${s.title} (${s.date}) — ${s.analysisSummary}`));
  console.log();

  const STOPWORDS = new Set(['that', 'this', 'with', 'from', 'have', 'been', 'were', 'they', 'their', 'them', 'then', 'than', 'when', 'what', 'which', 'where', 'will', 'would', 'could', 'should', 'about', 'into', 'more', 'most', 'also', 'just', 'like', 'over', 'such', 'some', 'only', 'other', 'each', 'every', 'between', 'both', 'through', 'during', 'before', 'after', 'above', 'below']);
  const kwGroups = {};
  for (const s of sources) {
    for (const claim of s.claims) {
      const words = claim.toLowerCase().split(/\W+/).filter(w => w.length > 3 && !STOPWORDS.has(w));
      for (const w of words) {
        if (!kwGroups[w]) kwGroups[w] = [];
        kwGroups[w].push({ claim, source: s.slug });
      }
    }
  }
  const sig = Object.entries(kwGroups)
    .filter(([, v]) => new Set(v.map(c => c.source)).size >= 2)
    .sort((a, b) => b[1].length - a[1].length)
    .slice(0, 5);

  console.log('## Key Insights');
  if (sig.length) {
    sig.forEach(([kw, claims]) => {
      console.log(`**${kw.charAt(0).toUpperCase() + kw.slice(1)}:**`);
      Array.from(new Set(claims.map(c => c.claim))).slice(0, 3).forEach(c => console.log(`- ${c}`));
      console.log();
    });
  } else {
    console.log('- No significant patterns found\n');
  }

  console.log('## Timeline');
  sources.filter(s => s.claims.length).forEach(s => {
    console.log(`**${s.date}:** ${s.title}`);
    console.log(`- ${s.claims[0]}\n`);
  });
}

function extractSection(content, sectionName) {
  const m = content.match(new RegExp(`## ${sectionName}\\n([\\s\\S]*?)(?:\\n##|$)`));
  return m ? m[1].trim() : '';
}

function scoreTextMatches(text, words, weight) {
  const lower = text.toLowerCase();
  let score = 0;
  for (const w of words) {
    if (!w) continue;
    const matches = lower.split(w).length - 1;
    if (matches > 0) score += matches * weight;
  }
  return score;
}

function buildMatchSnippet(content, words) {
  const lines = content.split('\n').map(l => l.trim()).filter(Boolean);
  const lowerWords = words.map(w => w.toLowerCase());
  const line = lines.find(l => lowerWords.some(w => l.toLowerCase().includes(w)));
  if (!line) return '';
  return line.length > 180 ? `${line.slice(0, 177)}...` : line;
}

function runSearch(query, limit = 10) {
  if (!query) {
    console.error('Usage: search "query" [--limit 10]');
    process.exit(1);
  }
  if (!fs.existsSync(SOURCES_DIR)) {
    console.log('No sources found.');
    return;
  }

  const words = query.toLowerCase().split(/\s+/).map(w => w.trim()).filter(Boolean);
  const results = [];

  for (const entry of fs.readdirSync(SOURCES_DIR)) {
    if (entry === 'README.md') continue;
    const sp = path.join(SOURCES_DIR, entry, 'summary.md');
    if (!fs.existsSync(sp)) continue;
    try {
      const content = fs.readFileSync(sp, 'utf8');
      const meta = parseSummary(content, entry);
      const claims = extractSection(content, 'Key Claims');
      const analysis = extractSection(content, 'Analysis');

      let score = 0;
      score += scoreTextMatches(meta.title || '', words, 6);
      score += scoreTextMatches((meta.tags || []).join(' '), words, 5);
      score += scoreTextMatches(claims, words, 3);
      score += scoreTextMatches(analysis, words, 2);

      if (score > 0) {
        results.push({
          slug: entry,
          title: meta.title,
          url: meta.url,
          score,
          snippet: buildMatchSnippet(content, words)
        });
      }
    } catch (e) {
      console.warn(`Warning: failed to search ${sp}: ${e.message}`);
    }
  }

  const top = results.sort((a, b) => b.score - a.score).slice(0, limit);
  if (!top.length) {
    console.log(`No matches for: ${query}`);
    return;
  }

  console.log(`# Search results for: ${query}\n`);
  top.forEach((r, i) => {
    console.log(`${i + 1}. ${r.title} (${r.slug})`);
    console.log(`   URL: ${r.url || 'n/a'}`);
    if (r.snippet) console.log(`   Match: ${r.snippet}`);
    console.log(`   Score: ${r.score}`);
  });
}

function runImport(filePath) {
  if (!filePath || !fs.existsSync(filePath)) {
    console.error(`File not found: ${filePath}`);
    process.exit(1);
  }
  let data;
  try {
    data = JSON.parse(fs.readFileSync(filePath, 'utf8'));
  } catch (e) {
    console.error(`JSON parse error: ${e.message}`);
    process.exit(1);
  }
  if (!Array.isArray(data)) {
    console.error('JSON must be an array');
    process.exit(1);
  }

  let imported = 0;
  let skippedDuplicates = 0;
  let skippedInvalid = 0;
  let parseErrors = 0;

  for (const item of data) {
    try {
      if (typeof item === 'string') {
        const canonicalUrl = canonicalizeUrl(item);
        const finalSlug = slugify(canonicalUrl || item);
        const bySlugPath = path.join(SOURCES_DIR, finalSlug, 'summary.md');
        const dupByUrl = findPossibleDuplicateSlugByUrl(canonicalUrl);
        if (fs.existsSync(bySlugPath) || dupByUrl) {
          skippedDuplicates++;
          continue;
        }
        saveSource(item, {
          slug: finalSlug,
          title: item,
          url: canonicalUrl,
          type: 'article',
          context: 'needs-review',
          date: normalizeDateInput('', 'date'),
          force: false
        });
        imported++;
      } else if (item && item.url) {
        const canonicalUrl = canonicalizeUrl(item.url);
        const name = item.title || canonicalUrl;
        const slug = item.slug ? slugify(item.slug) : slugify(name);
        const bySlugPath = path.join(SOURCES_DIR, slug, 'summary.md');
        const dupByUrl = findPossibleDuplicateSlugByUrl(canonicalUrl);
        if (fs.existsSync(bySlugPath) || dupByUrl) {
          skippedDuplicates++;
          continue;
        }
        saveSource(name, {
          slug,
          title: item.title || '',
          url: canonicalUrl,
          author: item.author || '',
          type: item.type || 'article',
          tags: item.tags || '',
          summary: item.summary || '',
          claims: item.claims || '',
          analysis: item.analysis || '',
          context: item.context || '',
          date: normalizeDateInput(item.date, `date for ${canonicalUrl}`),
          force: false
        });
        imported++;
      } else {
        skippedInvalid++;
      }
    } catch (e) {
      parseErrors++;
      const detail = typeof item === 'string' ? item : (item && item.url ? item.url : JSON.stringify(item));
      console.warn(`Warning: failed importing item ${detail}: ${e.message}`);
    }
  }

  console.log(`\nImport: ${imported} imported, ${skippedDuplicates} skipped duplicates, ${skippedInvalid} skipped invalid, ${parseErrors} parse errors`);
}

function runSetup() {
  ensureDir(SOURCES_DIR);
  ensureDir(DATA_DIR);
  console.log('Source Library ready.');
  console.log(`  Sources: ${SOURCES_DIR}`);
  console.log(`  Queue: ${QUEUE_FILE}`);
  console.log('Share any URL to get started.');
}

function validateSaveFlags(opts) {
  const allowed = new Set(['name', 'url', 'slug', 'title', 'author', 'date', 'type', 'tags', 'decay', 'summary', 'claims', 'quotes', 'analysis', 'context', 'related', 'force']);
  const unknown = Object.keys(opts).filter(k => !allowed.has(k));
  if (unknown.length) {
    console.error(`Unknown flag(s): ${unknown.map(k => `--${k}`).join(', ')}.`);
    console.error('Run without args to see usage.');
    process.exit(1);
  }
}

function main() {
  const args = process.argv.slice(2);
  const command = args[0];
  const rest = args.slice(1);

  switch (command) {
    case 'save': {
      const { opts } = parseArgs(rest);
      validateSaveFlags(opts);
      if (!opts.name) {
        console.error('Error: --name is required');
        process.exit(1);
      }
      if (!opts.url) {
        console.warn('Warning: --url is missing. Saving anyway for backward compatibility.');
      }
      const force = opts.force === true || String(opts.force).toLowerCase() === 'true';
      saveSource(opts.name, {
        ...opts,
        title: opts.title || opts.name,
        slug: opts.slug ? slugify(opts.slug) : undefined,
        url: opts.url,
        date: normalizeDateInput(opts.date, 'date'),
        force
      });
      break;
    }
    case 'list': {
      const { opts } = parseArgs(rest);
      const filter = { type: opts.type, tag: opts.tag, decay: !!opts.decay };
      const sources = listSources(filter);
      if (!sources.length) {
        console.log('No sources found.');
        return;
      }
      sources.forEach(s => {
        let out = `${s.slug} (${s.type}) - ${s.title}`;
        if (s.freshness) out = `${s.freshness.tier} ${out} (${s.freshness.days}d ago)`;
        console.log(out);
      });
      break;
    }
    case 'search': {
      const { opts, positional } = parseArgs(rest);
      const query = positional.join(' ').trim();
      const limit = Number.parseInt(opts.limit, 10) || 10;
      runSearch(query, limit);
      break;
    }
    case 'stats': {
      const stats = getStats();
      console.log(`Total sources: ${stats.total}`);
      console.log(`Disk usage: ${(stats.diskUsage / 1024).toFixed(2)} KB`);
      if (Object.keys(stats.byType).length) {
        console.log('\nBy type:');
        Object.entries(stats.byType).forEach(([t, c]) => console.log(`  ${t}: ${c}`));
      }
      if (Object.keys(stats.byTag).length) {
        console.log('\nBy tag:');
        Object.entries(stats.byTag).forEach(([t, c]) => console.log(`  ${t}: ${c}`));
      }
      break;
    }
    case 'connections':
      runConnections(rest[0]);
      break;
    case 'conflicts':
      runConflicts();
      break;
    case 'queue':
      runQueue(rest[0], rest.slice(1));
      break;
    case 'teach': {
      const { opts, positional } = parseArgs(rest);
      runTeach(positional[0], Number.parseInt(opts.limit, 10) || 20);
      break;
    }
    case 'import': {
      const { positional } = parseArgs(rest);
      runImport(positional[0]);
      break;
    }
    case 'setup':
      runSetup();
      break;
    default:
      console.log(`Usage: node source-library.js <command> [options]

Commands:
  save --name "..." --url "..." --tags "..." [--summary "..."] [--force]
  list [--type tweet] [--tag crypto] [--decay]
  search "query" [--limit 10]
  stats                   Library statistics
  connections [--clusters|--orphans]
  conflicts               Detect contradictions
  queue add|list|next|done
  teach "topic" [--limit 20]
  import file.json
  setup                   First-run directory creation`);
  }
}

module.exports = {
  saveSource,
  listSources,
  getStats,
  slugify,
  parseSummary,
  canonicalizeUrl,
  SOURCES_DIR,
  WORKSPACE
};

if (require.main === module) main();
```

### scripts/test.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
const os = require('os');
const { execSync } = require('child_process');

const SCRIPT = path.join(__dirname, 'source-library.js');
let tmpDir;
let passed = 0, failed = 0;

function setup() {
  tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'srclib-test-'));
}

function cleanup() {
  fs.rmSync(tmpDir, { recursive: true, force: true });
}

function run(args) {
  return execSync(`node "${SCRIPT}" ${args}`, {
    env: { ...process.env, OPENCLAW_WORKSPACE: tmpDir },
    encoding: 'utf8',
    timeout: 10000
  });
}

function test(name, fn) {
  try {
    fn();
    console.log(`✓ ${name}`);
    passed++;
  } catch (e) {
    console.log(`✗ ${name}: ${e.message}`);
    failed++;
  }
}

function assert(cond, msg) { if (!cond) throw new Error(msg); }

setup();

try {
  test('setup creates directories', () => {
    run('setup');
    assert(fs.existsSync(path.join(tmpDir, 'life', 'source')), 'life/source not created');
    assert(fs.existsSync(path.join(tmpDir, 'data')), 'data not created');
  });

  test('save creates source file with correct format', () => {
    const out = run('save --name "Test Article" --url "https://example.com/?utm_source=x" --slug "test-article" --tags "test, demo" --summary "A test"');
    assert(out.includes('Saved source: test-article'), 'save output missing');
    const file = path.join(tmpDir, 'life', 'source', 'test-article', 'summary.md');
    assert(fs.existsSync(file), 'summary.md not created');
    const content = fs.readFileSync(file, 'utf8');
    assert(content.includes('# Test Article'), 'title missing');
    assert(content.includes('https://example.com/'), 'canonicalized url missing');
    assert(content.includes('test, demo'), 'tags missing');
    assert(content.includes('## Summary\nA test'), 'summary missing');
  });

  test('save blocks overwrite without --force', () => {
    let failed = false;
    try {
      run('save --name "Test Article" --url "https://example.com" --slug "test-article"');
    } catch (e) {
      failed = e.stdout.includes('Source already exists') || e.stderr.includes('Source already exists');
    }
    assert(failed, 'overwrite should fail without --force');
  });

  test('list returns saved sources', () => {
    const out = run('list');
    assert(out.includes('test-article'), 'list does not show saved source');
    assert(out.includes('Test Article'), 'list missing title');
  });

  test('save with --force overwrites existing source', () => {
    const out = run('save --name "Test Article" --url "https://example.com" --slug "test-article" --tags "updated" --summary "Overwritten" --force');
    assert(out.includes('Saved source: test-article'), 'force save output missing');
    const file = path.join(tmpDir, 'life', 'source', 'test-article', 'summary.md');
    const content = fs.readFileSync(file, 'utf8');
    assert(content.includes('updated'), 'tags not overwritten');
    assert(content.includes('Overwritten'), 'summary not overwritten');
  });

  test('search returns relevant results', () => {
    const out = run('search "Test Article" --limit 5');
    assert(out.includes('test-article'), 'search did not find saved source');
    assert(out.includes('Score:'), 'search missing score');
  });

  test('stats shows correct count', () => {
    const out = run('stats');
    assert(out.includes('Total sources: 1'), 'stats count wrong');
  });

  test('save rejects unknown flags', () => {
    let rejected = false;
    try {
      run('save --name "Bad" --url "https://x.com" --bogus "flag"');
    } catch (e) {
      rejected = (e.stderr || '').includes('Unknown flag');
    }
    assert(rejected, 'unknown flags should be rejected');
  });

  test('save warns on missing --url', () => {
    const out = run('save --name "No URL Source" --slug "no-url-test" --tags "test"');
    assert(out.includes('Warning') || out.includes('Saved'), 'should save with warning or succeed');
    const file = path.join(tmpDir, 'life', 'source', 'no-url-test', 'summary.md');
    assert(fs.existsSync(file), 'source without url not created');
  });

  test('list shows empty message when no sources', () => {
    // Create a fresh empty workspace
    const emptyDir = fs.mkdtempSync(path.join(os.tmpdir(), 'srclib-empty-'));
    try {
      const out = execSync(`node "${SCRIPT}" setup`, {
        env: { ...process.env, OPENCLAW_WORKSPACE: emptyDir },
        encoding: 'utf8', timeout: 10000
      });
      const listOut = execSync(`node "${SCRIPT}" list`, {
        env: { ...process.env, OPENCLAW_WORKSPACE: emptyDir },
        encoding: 'utf8', timeout: 10000
      });
      assert(listOut.includes('No sources found'), 'empty list should show message');
    } finally {
      fs.rmSync(emptyDir, { recursive: true, force: true });
    }
  });

  test('invalid date falls back to today', () => {
    const out = run('save --name "Bad Date" --url "https://example.com/bad" --slug "bad-date-test" --date "not-a-date"');
    const file = path.join(tmpDir, 'life', 'source', 'bad-date-test', 'summary.md');
    const content = fs.readFileSync(file, 'utf8');
    const today = new Date().toISOString().split('T')[0];
    assert(content.includes(today), 'invalid date should fall back to today');
  });
} finally {
  cleanup();
}

console.log(`\n${passed} passed, ${failed} failed`);
process.exit(failed > 0 ? 1 : 0);
```

