---
name: raindrop
description: Sync and process bookmarks from Raindrop.io. Use when fetching new bookmarks, analyzing saved content, or syncing bookmarks to knowledge base. Triggers on "raindrop", "bookmarks", "sync bookmarks", "new saves".
---

# Raindrop Bookmark Sync

Fetch bookmarks from Raindrop.io API and process them for knowledge base integration.

## Setup

1. Get API token from https://app.raindrop.io/settings/integrations
2. Create test token (read-only is fine)
3. Save to `.secrets/raindrop.env`:
   ```
   RAINDROP_TOKEN=your_token_here
   ```

## Usage

### Fetch new bookmarks
```bash
source .secrets/raindrop.env
python3 skills/raindrop/scripts/fetch.py --since 24h
```

### Fetch from specific collection
```bash
python3 skills/raindrop/scripts/fetch.py --collection 12345678
```

### Process and add to knowledge base
```bash
python3 skills/raindrop/scripts/fetch.py --since 24h --output /tmp/raindrop-new.json
# Then process each item with web_fetch and add to memory/knowledge-base.md
```

## API Reference

- **Base URL:** `https://api.raindrop.io/rest/v1`
- **Auth:** Bearer token in header
- **Rate limit:** 120 req/min

### Key Endpoints
- `GET /raindrops/{collectionId}` — List bookmarks (use `0` for all)
- `GET /collections` — List collections
- `GET /raindrop/{id}` — Single bookmark details

### Bookmark Object
```json
{
  "_id": 123456,
  "title": "Article Title",
  "link": "https://example.com/article",
  "excerpt": "Short description...",
  "tags": ["tag1", "tag2"],
  "created": "2026-02-15T10:00:00Z",
  "collection": {"$id": 12345678}
}
```

## Workflow

1. **Fetch** — Get new bookmarks since last sync
2. **Filter** — Skip already-processed URLs (check `memory/kb-index.json`)
3. **Extract** — Use `web_fetch` to get content
4. **Analyze** — Summarize and tag
5. **Store** — Append to `memory/knowledge-base.md`
6. **Update index** — Add URL to `memory/kb-index.json`

## Cron Integration

Add to heartbeat or cron for automatic sync:
```
每天检查一次 Raindrop 新书签，处理后存入知识库
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zerone0x",
  "slug": "raindrop-sync",
  "displayName": "Raindrop Sync",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771161462504,
    "commit": "https://github.com/openclaw/skills/commit/14e8e925c50bb8faa5231810df3c5988b67b24e9"
  },
  "history": []
}
```

### scripts/fetch.py

```python
#!/usr/bin/env python3
"""
Fetch bookmarks from Raindrop.io API.

Usage:
    python3 fetch.py [--since 24h] [--collection ID] [--output FILE]

Environment:
    RAINDROP_TOKEN - API token from raindrop.io
"""

import argparse
import json
import os
import sys
from datetime import datetime, timedelta
from urllib.request import Request, urlopen
from urllib.error import HTTPError

API_BASE = "https://api.raindrop.io/rest/v1"

def parse_duration(s: str) -> timedelta:
    """Parse duration string like '24h', '7d', '1w'."""
    if s.endswith('h'):
        return timedelta(hours=int(s[:-1]))
    elif s.endswith('d'):
        return timedelta(days=int(s[:-1]))
    elif s.endswith('w'):
        return timedelta(weeks=int(s[:-1]))
    else:
        return timedelta(hours=int(s))

def fetch_raindrops(token: str, collection_id: int = 0, since: datetime = None) -> list:
    """Fetch raindrops from API."""
    url = f"{API_BASE}/raindrops/{collection_id}?perpage=50&sort=-created"
    
    req = Request(url)
    req.add_header("Authorization", f"Bearer {token}")
    
    try:
        with urlopen(req) as resp:
            data = json.loads(resp.read().decode())
    except HTTPError as e:
        print(f"API error: {e.code} {e.reason}", file=sys.stderr)
        sys.exit(1)
    
    items = data.get("items", [])
    
    if since:
        filtered = []
        for item in items:
            created = datetime.fromisoformat(item["created"].replace("Z", "+00:00"))
            if created.replace(tzinfo=None) >= since:
                filtered.append(item)
        return filtered
    
    return items

def main():
    parser = argparse.ArgumentParser(description="Fetch Raindrop.io bookmarks")
    parser.add_argument("--since", help="Fetch items newer than (e.g., 24h, 7d)")
    parser.add_argument("--collection", type=int, default=0, help="Collection ID (0 = all)")
    parser.add_argument("--output", "-o", help="Output file (default: stdout)")
    args = parser.parse_args()
    
    token = os.environ.get("RAINDROP_TOKEN")
    if not token:
        print("Error: RAINDROP_TOKEN not set", file=sys.stderr)
        sys.exit(1)
    
    since = None
    if args.since:
        since = datetime.utcnow() - parse_duration(args.since)
    
    items = fetch_raindrops(token, args.collection, since)
    
    output = []
    for item in items:
        output.append({
            "id": item["_id"],
            "title": item.get("title", ""),
            "url": item.get("link", ""),
            "excerpt": item.get("excerpt", ""),
            "tags": item.get("tags", []),
            "created": item.get("created", ""),
            "collection_id": item.get("collection", {}).get("$id")
        })
    
    result = json.dumps(output, indent=2, ensure_ascii=False)
    
    if args.output:
        with open(args.output, "w") as f:
            f.write(result)
        print(f"Wrote {len(output)} items to {args.output}", file=sys.stderr)
    else:
        print(result)

if __name__ == "__main__":
    main()
```

