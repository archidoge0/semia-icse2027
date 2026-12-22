---
name: gumroad-admin
version: 1.0.0
description: Gumroad Admin CLI. Check sales, products, and manage discounts.
author: abakermi
metadata:
  openclaw:
    emoji: "💸"
    requires:
      env: ["GUMROAD_ACCESS_TOKEN"]
---

# Gumroad Admin

Manage your Gumroad store from OpenClaw.

## Setup

1. Get your Access Token from Gumroad (Settings > Advanced > Applications).
2. Set it: `export GUMROAD_ACCESS_TOKEN="your_token"`

## Commands

### Sales
```bash
gumroad-admin sales --day today
gumroad-admin sales --last 30
```

### Products
```bash
gumroad-admin products
```

### Discounts
```bash
gumroad-admin discounts create --product <id> --code "TWITTER20" --amount 20 --type percent
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abakermi",
  "slug": "gumroad-admin",
  "displayName": "Gumroad Admin",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769888318900,
    "commit": "https://github.com/clawdbot/skills/commit/c02dcfe1b948e0914e8841fed358f963acb7b309"
  },
  "history": []
}
```

