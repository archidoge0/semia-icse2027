---
name: serper
description: Professional search (news, places, maps, reviews, scholar, patents) and bulk scraping via Serper API.
---

# Serper Search

## Usage
```bash
serperV search -q "Apple Inc" -t search --tbs qdr:h --page 3
serperV scrape -u "https://site1.com, https://site2.com"
```

- **All Types**: `search`, `places`, `maps`, `news`, `shopping`, `scholar`, `patents`.
- **Date Range (`--tbs`)**: `qdr:h` (hour), `qdr:d` (day), `qdr:w` (week), `qdr:m` (month), `qdr:y` (year).
- **Flags**: 
  - `-q` / `--query`: Search query (autocorrect enabled by default).
  - `-u` / `--url`: One or more URLs (comma-separated).
  - `-t` / `--type`: Endpoint (Default: `search`).
  - `-l` / `--limit`: Number of results.
  - `-g` / `--gl`: Country code.
  - `-h` / `--hl`: Language code.
  - `-p` / `--page`: Specific result page.

## Setup
1. `npm install -g @vinitngr/serper-v --force`
2. `serperV auth <api_key>`

## [Additional Markdown]

### SETUP.md

# Quick Setup

### 1. Global Install
```bash
npm install -g @vinitngr/serper-v
```

### 2. Set API Key
```bash
serperV auth YOUR_API_KEY_HERE
```

### 3. Verify
```bash
serperV search -q "Latest new about openClaw"
```

---
**Note:** Built for OpenClaw agents. Supports bulk scraping and date-range filters.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vinitngr",
  "slug": "serper-v",
  "displayName": "serper-v",
  "latest": {
    "version": "2.0.1",
    "publishedAt": 1770491574497,
    "commit": "https://github.com/openclaw/skills/commit/530eff81ef1386469afe6326f38ff4bc378975f4"
  },
  "history": []
}
```

