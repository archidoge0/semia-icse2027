---
name: aoi-hackathon-scout-lite
version: 0.1.6
description: Public-safe hackathon source registry + filtering output (no crawling, no submissions).
author: Aoineco & Co.
license: MIT
---

# AOI Hackathon Scout (Lite)

S-DNA: `AOI-2026-0215-SDNA-HACK01`

## Quick Start (copy/paste)
```bash
# 1) install
clawhub install aoi-hackathon-scout-lite

# 2) shortlist view / best-effort recommendations
# (reads context/HACKATHON_SHORTLIST.md)
aoi-hackathon recommend --n 5

# 3) browse sources (no API keys)
aoi-hackathon sources
openclaw browser start
openclaw browser open https://devpost.com/c/artificial-intelligence
openclaw browser snapshot --efficient
```

## Scope (public-safe)
- ✅ Outputs curated **source list** for hackathons / builder programs / grants
- ✅ Provides a filtering view: online-only preference, type tags
- ✅ Provides a paste-ready summary template for the user
- ❌ No crawling, no login, no form-fill, no submission automation
- ❌ No Notion API usage in the public skill (paste template only)

## Data source
- Uses the local registry file:
  - `context/HACKATHON_SOURCES_REGISTRY.md`

## Commands
### Show sources
```bash
aoi-hackathon sources
```

### Filter (best-effort)
```bash
# show only likely-online sources
# (filters Online-only fit = ✅ or ⚠️)
aoi-hackathon sources --online ok

# show only web3 sources
aoi-hackathon sources --type web3
```

### Recommend from shortlist (best-effort)
```bash
# reads context/HACKATHON_SHORTLIST.md and prints top N online-eligible items
# (excludes rejected; prioritizes 🔥 markers and 'applying/watching')
aoi-hackathon recommend --n 5
```

### Print Notion paste template (text only)
```bash
aoi-hackathon template
```

## Setup (early users)
This skill is **public-safe** and does not require API keys by default.

### Recommended default: Browser/web_fetch (no keys)
- Use OpenClaw Browser to open sources and inspect deadlines/details.
- Quick start:
  ```bash
  openclaw browser start
  openclaw browser open https://devpost.com/c/artificial-intelligence
  openclaw browser snapshot --efficient
  ```

### Optional: Brave Search API (fast keyword search)
If you want ultra-fast keyword search, you can enable Brave Search for `web_search`.

- Get key: https://brave.com/search/api/ (choose **Data for Search** plan)
- Configure (example):
  ```bash
  openclaw config set tools.web.search.provider brave
  openclaw config set tools.web.search.apiKey "BRAVE_API_KEY_HERE"
  openclaw config set tools.web.search.enabled true
  ```
- Disable again:
  ```bash
  openclaw config set tools.web.search.enabled false
  ```

(Full setup guide in repo SSOT: `context/HACKATHON_SEARCH_SETUP_GUIDE_V0_1.md`)

## Support
- Issues / bugs / requests: https://github.com/edmonddantesj/aoi-skills/issues
- Please include the skill slug: `aoi-hackathon-scout-lite`

## Provenance / originality
- AOI implementation is original code.
- Registry content is a curated link list.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "edmonddantesj",
  "slug": "aoi-hackathon-scout-lite",
  "displayName": "AOI Hackathon Scout (Lite)",
  "latest": {
    "version": "0.1.6",
    "publishedAt": 1771394292715,
    "commit": "https://github.com/openclaw/skills/commit/146257696473a28fa1217ba1934e1d848ab91c30"
  },
  "history": [
    {
      "version": "0.1.3",
      "publishedAt": 1771221252587,
      "commit": "https://github.com/openclaw/skills/commit/4b74064b3cf16e453a22921a84434ede7d423c86"
    },
    {
      "version": "0.1.2",
      "publishedAt": 1771138633599,
      "commit": "https://github.com/openclaw/skills/commit/8effa2822080d8712a7c5bd90e2552f09feac44a"
    }
  ]
}
```

### package.json

```json
{
  "name": "aoi-hackathon-scout-lite",
  "version": "0.1.6",
  "private": true,
  "type": "module",
  "bin": {
    "aoi-hackathon": "./skill.js"
  },
  "dependencies": {}
}
```

### skill.js

```javascript
#!/usr/bin/env node
/**
 * AOI Hackathon Scout (Lite)
 * S-DNA: AOI-2026-0215-SDNA-HACK01
 */

import fs from 'node:fs';
import path from 'node:path';

const __sdna__ = {
  protocol: 'aoineco-sdna-v1',
  id: 'AOI-2026-0215-SDNA-HACK01',
  org: 'aoineco-co',
  classification: 'public-safe',
};

function die(msg, code = 1) {
  console.error(msg);
  process.exit(code);
}

function parseArgs(argv) {
  const [cmd, ...rest] = argv;
  const args = {};
  for (let i = 0; i < rest.length; i++) {
    const a = rest[i];
    if (!a.startsWith('--')) continue;
    const key = a.slice(2);
    const next = rest[i + 1];
    if (next && !next.startsWith('--')) {
      args[key] = next;
      i++;
    } else {
      args[key] = 'true';
    }
  }
  return { cmd, args };
}

function workspaceRoot() {
  return process.env.WORKSPACE || process.cwd();
}

function readRegistry() {
  const root = workspaceRoot();
  const file = path.join(root, 'context', 'HACKATHON_SOURCES_REGISTRY.md');
  if (!fs.existsSync(file)) die(`Registry not found: ${file}`);
  const text = fs.readFileSync(file, 'utf8');
  return { file, text };
}

function extractSources(text) {
  // Best-effort parsing: each source section starts with ### Name and has fields.
  const lines = text.split('\n');
  const out = [];
  let cur = null;
  for (const line of lines) {
    const m = line.match(/^###\s+(.+)$/);
    if (m) {
      if (cur) out.push(cur);
      cur = { name: m[1].trim() };
      continue;
    }
    if (!cur) continue;
    const f = line.match(/^\-\s*([^:]+):\s*(.+)\s*$/);
    if (f) {
      const k = f[1].trim().toLowerCase();
      const v = f[2].trim();
      if (k === 'url') cur.url = v;
      if (k === 'type') cur.type = v.toLowerCase();
      if (k.includes('online-only fit')) cur.online = v;
      if (k.includes('discovery mode')) cur.discovery = v;
      continue;
    }
  }
  if (cur) out.push(cur);
  return out.filter(s => s.url);
}

function sources({ online, type }) {
  const { file, text } = readRegistry();
  let items = extractSources(text);

  if (type) {
    const t = String(type).toLowerCase();
    items = items.filter(s => (s.type || '').includes(t));
  }

  if (online) {
    const o = String(online).toLowerCase();
    if (o === 'ok') items = items.filter(s => (s.online || '').includes('✅') || (s.online || '').includes('⚠️'));
    if (o === 'good') items = items.filter(s => (s.online || '').includes('✅'));
  }

  console.log(JSON.stringify({ __sdna__, kind: 'sources', registry: file, count: items.length, items }, null, 2));
}

function readShortlist() {
  const root = workspaceRoot();
  const file = path.join(root, 'context', 'HACKATHON_SHORTLIST.md');
  if (!fs.existsSync(file)) die(`Shortlist not found: ${file}`);
  const text = fs.readFileSync(file, 'utf8');
  return { file, text };
}

function parseDeadlineTs(deadlineStr) {
  // Best-effort parsing.
  // Strong preference: ISO-8601 with timezone (e.g., 2026-07-07T23:59:00-12:00)
  // Fallback: anything Date.parse understands.
  if (!deadlineStr) return { ts: null, parseable: false };
  const s = String(deadlineStr).trim();

  // Extract ISO-like substring if present
  const iso = s.match(/\d{4}-\d{2}-\d{2}(?:[ T]\d{2}:\d{2}(?::\d{2})?)?(?:Z|[\+\-]\d{2}:?\d{2})?/);
  const candidate = iso ? iso[0].replace(' ', 'T') : s;
  const t = Date.parse(candidate);
  if (Number.isFinite(t)) return { ts: t, parseable: true };
  return { ts: null, parseable: false };
}

function extractShortlistItems(text) {
  // Very lightweight parser for the existing markdown template blocks.
  // Extracts: Name, URL, Location, Apply deadline, Status.
  const blocks = text.split(/\n\n(?=\- \*\*Name:\*\*)/g);
  const items = [];
  for (const b of blocks) {
    const name = (b.match(/\- \*\*Name:\*\*\s*(.+)/) || [])[1];
    const url = (b.match(/\- \*\*URL:\*\*\s*(https?:\/\/\S+)/) || [])[1];
    if (!name || !url) continue;
    const location = (b.match(/\- \*\*Location:\*\*\s*(.+)/) || [])[1] || '';
    // IMPORTANT: use [ \t]* instead of \s* so we don't accidentally consume newlines.
    const deadlineHuman = (b.match(/\- \*\*Apply deadline \(human\):\*\*[ \t]*(.+)/) || [])[1]
      || (b.match(/\- \*\*Apply deadline:\*\*[ \t]*(.+)/) || [])[1]
      || '';
    const deadlineIso = (b.match(/\- \*\*Apply deadline \(ISO\+TZ\):\*\*[ \t]*(.+)/) || [])[1] || '';
    const verifiedRaw = (b.match(/\- \*\*Deadline verified\?:\*\*[ \t]*(.+)/) || [])[1] || '';
    const verified = String(verifiedRaw).trim().toLowerCase().startsWith('yes') ? 'yes' : String(verifiedRaw).trim().toLowerCase().startsWith('no') ? 'no' : String(verifiedRaw).trim();
    const status = (b.match(/\- \*\*Status:\*\*\s*(.+)/) || [])[1] || '';

    const isRejected = /rejected/i.test(status);
    const onlineEligible = /online/i.test(location) && !/offline/i.test(location);
    const isHot = /🔥/.test(b) || /asap/i.test(String(deadlineHuman).toLowerCase());

    const d = parseDeadlineTs((deadlineIso || deadlineHuman).trim());
    const now = Date.now();
    const isExpired = d.ts !== null ? d.ts < now : false;

    items.push({
      name: name.trim(),
      url,
      location: location.trim(),
      deadline: String(deadlineHuman).trim(),
      deadlineIso: String(deadlineIso).trim(),
      deadlineVerified: String(verified).trim(),
      deadlineTs: d.ts,
      deadlineParseable: d.parseable,
      isExpired,
      status: status.trim(),
      onlineEligible,
      isHot,
      isRejected,
    });
  }
  return items;
}

function recommend({ n }) {
  const limit = Number(n || 5);
  const { file, text } = readShortlist();
  let items = extractShortlistItems(text);

  // Exclude rejected and (if parseable) expired deadlines.
  items = items.filter(i => !i.isRejected);
  items = items.filter(i => !(i.deadlineParseable && i.isExpired));

  // Prefer online-eligible; if none, still show.
  const online = items.filter(i => i.onlineEligible);
  const pool = online.length ? online : items;

  pool.sort((a, b) => {
    // 1) hot first
    const hot = (b.isHot ? 1 : 0) - (a.isHot ? 1 : 0);
    if (hot) return hot;

    // 2) earliest known deadline first (so we don't miss near due)
    const ad = a.deadlineTs ?? Number.POSITIVE_INFINITY;
    const bd = b.deadlineTs ?? Number.POSITIVE_INFINITY;
    if (ad !== bd) return ad - bd;

    // 3) status priority
    const rank = (s) => /applying/i.test(s) ? 0 : /watching/i.test(s) ? 1 : /new/i.test(s) ? 2 : 3;
    return rank(a.status) - rank(b.status);
  });

  const top = pool.slice(0, limit);
  console.log(JSON.stringify({ __sdna__, kind: 'recommend', shortlist: file, count: top.length, items: top }, null, 2));
}

function template() {
  const root = workspaceRoot();
  const file = path.join(root, 'context', 'HACKATHON_NOTION_PASTE_TEMPLATE.md');
  const text = fs.existsSync(file) ? fs.readFileSync(file, 'utf8') : 'Template not found.';
  console.log(JSON.stringify({ __sdna__, kind: 'template', file, text }, null, 2));
}

function help() {
  console.log(JSON.stringify({
    __sdna__,
    usage: {
      sources: 'aoi-hackathon sources [--online ok|good] [--type web3|platform|calendar|challenge|os/bounties|accelerator/grant]',
      recommend: 'aoi-hackathon recommend --n 5',
      template: 'aoi-hackathon template'
    },
    notes: [
      'Public-safe: this skill does not crawl websites or submit forms.',
      'Update sources by editing context/HACKATHON_SOURCES_REGISTRY.md'
    ]
  }, null, 2));
}

function main() {
  const { cmd, args } = parseArgs(process.argv.slice(2));
  if (!cmd || ['help', '-h', '--help'].includes(cmd)) return help();
  if (cmd === 'sources') return sources({ online: args.online, type: args.type });
  if (cmd === 'recommend') return recommend({ n: args.n });
  if (cmd === 'template') return template();
  die(`Unknown command: ${cmd}`);
}

main();
```

