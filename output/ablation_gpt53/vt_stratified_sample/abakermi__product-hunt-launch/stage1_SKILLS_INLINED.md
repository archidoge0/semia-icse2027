---
name: product-hunt-launch
version: 1.0.0
description: Track your Product Hunt launch stats (Rank, Upvotes, Comments) in real-time via CLI.
author: abakermi
metadata:
  openclaw:
    emoji: "🚀"
    requires:
      env: ["PH_API_TOKEN"]
---

# Product Hunt Launch 🚀

Track your launch day metrics from the terminal.

## Setup

1. Get a Developer Token from [Product Hunt API Dashboard](https://www.producthunt.com/v2/oauth/applications).
2. Set it: `export PH_API_TOKEN="your_token"`

## Commands

### Check Post Stats
```bash
ph-launch stats --slug "your-product-slug"
# Output: Rank #4 | 🔼 450 | 💬 56
```

### Monitor Launch (Live Dashboard)
```bash
ph-launch monitor --slug "your-product-slug" --interval 60
```

### List Today's Leaderboard
```bash
ph-launch leaderboard
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abakermi",
  "slug": "product-hunt-launch",
  "displayName": "Product Hunt Launch",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769888672891,
    "commit": "https://github.com/clawdbot/skills/commit/d3561c98c1110596775139b8874f8786b185bd43"
  },
  "history": []
}
```

