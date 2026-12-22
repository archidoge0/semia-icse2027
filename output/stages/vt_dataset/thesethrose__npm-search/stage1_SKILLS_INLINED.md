---
name: npm-search
description: Search npm packages. Use for finding Node.js/JavaScript packages, libraries, and tools.
metadata: {"clawdbot":{"emoji":"📦","requires":{"bins":["jq","npm-search-mcp-server"]}}}
---

# NPM Search

CLI wrapper for npm-search-mcp-server.

> **Note:** Examples show command syntax. Replace queries with the user's actual request.

## Search Packages

```bash
bash scripts/npmsearch "<query>"
```

## Command Reference

| Command | Description |
|---------|-------------|
| `npmsearch "<query>"` | Search npm packages |

## Notes

- Requires `npm-search-mcp-server` installed
- Requires `jq`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thesethrose",
  "slug": "npm-search",
  "displayName": "NPM Search",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768362936121,
    "commit": "https://github.com/clawdbot/skills/commit/7fa3e1fe4084b6e0ddce9654886558a0e89d4c58"
  },
  "history": []
}
```

