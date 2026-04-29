---
name: ddg-search
description: Search the web using DuckDuckGo. Free, no API key required. Use when the user asks to search the web, look something up, find information online, research a topic, or when you need to find current information that isn't in your training data. Also use when web_search tool is unavailable or has no API key configured.
---

# DuckDuckGo Web Search

Search the web via DuckDuckGo using the `ddgs` Python library. No API key needed.

## Quick Usage

```bash
python3 skills/ddg-search/scripts/search.py "your search query" [count]
```

- `query` (required): Search terms
- `count` (optional): Number of results, default 5, max 20

## Output Format

Each result includes:
- **Title** — Page title
- **URL** — Direct link
- **Snippet** — Text excerpt

## Examples

```bash
# Basic search
python3 skills/ddg-search/scripts/search.py "latest AI news"

# More results
python3 skills/ddg-search/scripts/search.py "Python async tutorial" 10
```

## Follow-up

After searching, use `web_fetch` to read full content from any result URL.

## Dependencies

- `ddgs` Python package (install: `pip install --break-system-packages ddgs`)

## Limitations

- Unofficial scraping — may break if DuckDuckGo changes their frontend
- Rate limits possible under heavy use
- English-biased results by default

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "neobotjan2026",
  "slug": "neo-ddg-search",
  "displayName": "DuckDuckGo Web Search",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770549957374,
    "commit": "https://github.com/openclaw/skills/commit/936a403e9d5812609072c2866e9898e4d62c8af6"
  },
  "history": []
}
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""DuckDuckGo web search. Usage: search.py "query" [count]"""
import sys
from ddgs import DDGS

query = sys.argv[1] if len(sys.argv) > 1 else ""
count = int(sys.argv[2]) if len(sys.argv) > 2 else 5

if not query:
    print("Usage: search.py 'query' [count]", file=sys.stderr)
    sys.exit(1)

try:
    results = list(DDGS().text(query, max_results=count))
    if not results:
        print("No results found.")
    for i, r in enumerate(results, 1):
        print(f"\n[{i}] {r.get('title','')}")
        print(f"    {r.get('href','')}")
        print(f"    {r.get('body','')}")
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
```

