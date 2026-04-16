---
name: search-memory
description: Local-first memory search and indexing for Openclaw. Use when you need to (1) index memory files, (2) search memory from the CLI, or (3) wire a slash command for memory lookup.
---

# Search Memory

## Overview

Index local memory files and run fast keyword search with recency boost.

## Quick Start

1) Build/update index (incremental cache):
```bash
scripts/index-memory.py
```

2) Search the index:
```bash
scripts/search-memory.py "your query" --top 5
```

## Notes

- Index includes `MEMORY.md` plus `memory/**/*.md`.
- Cache lives under `memory/cache/`.
- Search uses keyword scoring + recency boost (last 30/90 days).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "trumppo",
  "slug": "search-memory",
  "displayName": "search-memory",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770573491171,
    "commit": "https://github.com/openclaw/skills/commit/d116415e5c0d178b409944e3ed10852b7c73d93e"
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

