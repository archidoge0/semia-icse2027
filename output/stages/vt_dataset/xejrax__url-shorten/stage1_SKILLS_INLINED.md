---
name: url-shorten
description: "Shorten URLs via tinyurl or bitly API"
metadata:
  {
    "openclaw":
      {
        "emoji": "🔗",
        "requires": { "bins": ["curl"] },
        "install": [],
      },
  }
---

# URL Shorten

Shorten URLs via tinyurl or bitly API. Requires `BITLY_TOKEN` env var for bitly; falls back to tinyurl if not set.

## Commands

```bash
# Shorten a URL (uses tinyurl by default, bitly if BITLY_TOKEN is set)
url-shorten "https://example.com/very/long/path/to/resource"
```

## Install

No installation needed. `curl` is always present on the system. Optionally set `BITLY_TOKEN` environment variable to use the bitly API instead of tinyurl.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xejrax",
  "slug": "url-shorten",
  "displayName": "Url Shorten",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770135668849,
    "commit": "https://github.com/clawdbot/skills/commit/e7b4435b0a665e0af16f0143a81f65677b0e2286"
  },
  "history": []
}
```

