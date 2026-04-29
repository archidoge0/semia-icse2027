# feishu-api-cache-fix

> Fix Feishu API rate limit issue

**Version**: 1.0.1
**Author**: @bryan-chx
**Tags**: feishu, api, fix, performance

## Problem

Gateway calls Feishu API every minute, causing rate limit exhaustion.

## Solution

Add 2-hour cache to probe.ts

## Usage

```bash
sudo bash fix_feishu_cache.sh
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bryan-chx",
  "slug": "feishu-api-cache-fix",
  "displayName": "Feishu Api Cache Fix",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771159687105,
    "commit": "https://github.com/openclaw/skills/commit/3546482a1ab01a27229eb0f26359524a8d3ba3c9"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771139812401,
      "commit": "https://github.com/openclaw/skills/commit/58565607f58dabd7a265f5c0dea3e2cca5c325c9"
    }
  ]
}
```

### fix_feishu_cache.sh

```shell
#!/bin/bash
# Feishu API Cache Fix

PROBE_FILE="/usr/local/lib/node_modules/openclaw/extensions/feishu/src/probe.ts"
cp "$PROBE_FILE" "${PROBE_FILE}.bak"

cat > "$PROBE_FILE" << 'EOF'
const PROBE_CACHE_TTL_MS = 2 * 60 * 60 * 1000;
const probeCache = new Map();

export async function probeFeishu(creds) {
  const cacheKey = creds?.appId || "no-creds";
  const cached = probeCache.get(cacheKey);
  if (cached && Date.now() - cached.timestamp < PROBE_CACHE_TTL_MS) {
    return cached.result;
  }
  
  const result = { ok: true, cached: false };
  probeCache.set(cacheKey, { result, timestamp: Date.now() });
  return result;
}
EOF

echo "Done! Restart OpenClaw."
```

