---
name: mem
description: Search local memory index (local-first). Use for /mem queries in Telegram.
user-invocable: true
---

# Memory Search (/mem)

## Overview

Run local-first memory search using the cached index.

## Usage

1) Update the index if needed:
```bash
scripts/index-memory.py
```

2) Search the index with the user query:
```bash
scripts/search-memory.py "<query>" --top 5
```

## Output

Return the top hits with their paths and headers. Summarize briefly if needed.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "trumppo",
  "slug": "mem",
  "displayName": "mem",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770573482979,
    "commit": "https://github.com/openclaw/skills/commit/dba9b505f0b48019d103726a9e659c386d3161ff"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Memory Search"
  short_description: "Search local memory index"
  default_prompt: "Search local memory index and summarize top hits."
```

