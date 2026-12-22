---
name: dexscreener
description: Query DexScreener market data - search pairs, inspect liquidity/volume, check boosted tokens, and fetch token orders.
homepage: https://dexscreener.com
user-invocable: true
disable-model-invocation: true
metadata:
  openclaw:
    emoji: "📈"
    requires:
      bins: [node]
---

# DexScreener

Query [DexScreener](https://dexscreener.com) using the local CLI script.

## Quick Start

```bash
# Search pairs
node {baseDir}/scripts/dexscreener-cli.mjs search_pairs --query "solana" --limit 5

# Get pair details
node {baseDir}/scripts/dexscreener-cli.mjs get_pair --chain "solana" --pair "<pair_address>"

# Top boosted tokens
node {baseDir}/scripts/dexscreener-cli.mjs top_boosted_tokens --limit 10
```

---

## After Install - Suggested Setup

### 1. Add to daily market scan
Use in morning/evening briefs:
```
dexscreener search_pairs + top_boosted_tokens
```

### 2. Track specific tokens
```bash
node {baseDir}/scripts/dexscreener-cli.mjs pairs_by_tokens --token-addresses "<token1>,<token2>" --limit 10
```

### 3. Check order/boost status for candidates
```bash
node {baseDir}/scripts/dexscreener-cli.mjs token_orders --chain "solana" --token "<token_address>" --limit 10
node {baseDir}/scripts/dexscreener-cli.mjs latest_boosted_tokens --limit 20
```

---

## Commands

### Search and Pair Lookup

```bash
node {baseDir}/scripts/dexscreener-cli.mjs search_pairs --query "SOL/USDC" --limit 10
node {baseDir}/scripts/dexscreener-cli.mjs get_pair --chain "solana" --pair "<pair_address>"
node {baseDir}/scripts/dexscreener-cli.mjs pairs_by_tokens --token-addresses "<token1>,<token2>" --limit 10
```

### Profiles and Boosts

```bash
node {baseDir}/scripts/dexscreener-cli.mjs latest_token_profiles --limit 10
node {baseDir}/scripts/dexscreener-cli.mjs latest_boosted_tokens --limit 10
node {baseDir}/scripts/dexscreener-cli.mjs top_boosted_tokens --limit 10
```

### Token Orders

```bash
node {baseDir}/scripts/dexscreener-cli.mjs token_orders --chain "solana" --token "<token_address>" --limit 10
```

---

## Output Features

Typical payloads include:
- Pair metadata (chain, dex, pair address, symbols)
- Price and price change fields
- Liquidity and volume fields
- Boost/profile/order metadata

Default output is JSON for easy piping and automation.

---

## API

Uses DexScreener public API endpoints (read-only):
- Base URL: `https://api.dexscreener.com`
- CLI supports override via `DEXSCREENER_BASE_URL`

---

## Security and Permissions

No API key required.

What this skill does:
- Makes HTTPS GET requests to DexScreener API
- Reads public market/pair/profile/boost/order data

What this skill does not do:
- No wallet connections
- No transactions or trading
- No credential handling
- No autonomous invocation (`disable-model-invocation: true`)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "brs999",
  "slug": "dexscreener",
  "displayName": "Dexscreener API",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771867945518,
    "commit": "https://github.com/openclaw/skills/commit/89bf320bb209a674b8f8f312933e481bcdbf54a3"
  },
  "history": []
}
```

### scripts/dexscreener-cli.mjs

```
#!/usr/bin/env node

const BASE_URL = process.env.DEXSCREENER_BASE_URL || "https://api.dexscreener.com";
const TIMEOUT_MS = Number(process.env.DEXSCREENER_TIMEOUT_MS || 15000);

function usage() {
  console.error(
    [
      "Usage:",
      "  dexscreener-cli.mjs search_pairs --query <text> [--limit <n>]",
      "  dexscreener-cli.mjs get_pair --chain <chainId> --pair <pairAddress>",
      "  dexscreener-cli.mjs pairs_by_tokens --token-addresses <a,b,...> [--limit <n>]",
      "  dexscreener-cli.mjs latest_token_profiles [--limit <n>]",
      "  dexscreener-cli.mjs latest_boosted_tokens [--limit <n>]",
      "  dexscreener-cli.mjs top_boosted_tokens [--limit <n>]",
      "  dexscreener-cli.mjs token_orders --chain <chainId> --token <tokenAddress> [--limit <n>]",
    ].join("\n"),
  );
}

function getArg(args, key) {
  const i = args.indexOf(key);
  if (i === -1) return undefined;
  const next = args[i + 1];
  if (!next || next.startsWith("--")) return undefined;
  return next;
}

function requireArg(args, key) {
  const value = getArg(args, key);
  if (!value) {
    throw new Error(`Missing required arg: ${key}`);
  }
  return value;
}

function parseLimit(args, fallback = 20, max = 200) {
  const raw = getArg(args, "--limit");
  if (!raw) return fallback;
  const n = Number(raw);
  if (!Number.isFinite(n) || n <= 0) {
    throw new Error("Invalid --limit (must be > 0)");
  }
  return Math.min(Math.floor(n), max);
}

function maybeSlice(value, limit) {
  if (Array.isArray(value)) return value.slice(0, limit);
  if (value && typeof value === "object" && Array.isArray(value.pairs)) {
    return { ...value, pairs: value.pairs.slice(0, limit) };
  }
  return value;
}

async function fetchJson(path, query) {
  const url = new URL(path, BASE_URL);
  if (query) {
    for (const [k, v] of Object.entries(query)) {
      if (v != null && v !== "") url.searchParams.set(k, String(v));
    }
  }

  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), TIMEOUT_MS);

  try {
    const res = await fetch(url, { signal: controller.signal });
    if (!res.ok) {
      const body = await res.text().catch(() => "");
      throw new Error(`DexScreener HTTP ${res.status}: ${body || res.statusText}`);
    }
    return await res.json();
  } finally {
    clearTimeout(timeout);
  }
}

async function main() {
  const [, , command, ...args] = process.argv;
  if (!command || command === "--help" || command === "-h") {
    usage();
    process.exit(command ? 0 : 1);
  }

  let out;
  if (command === "search_pairs") {
    const query = requireArg(args, "--query");
    const limit = parseLimit(args, 20);
    out = maybeSlice(await fetchJson("/latest/dex/search", { q: query }), limit);
  } else if (command === "get_pair") {
    const chain = requireArg(args, "--chain");
    const pair = requireArg(args, "--pair");
    out = await fetchJson(`/latest/dex/pairs/${encodeURIComponent(chain)}/${encodeURIComponent(pair)}`);
  } else if (command === "pairs_by_tokens") {
    const tokenAddresses = requireArg(args, "--token-addresses");
    const limit = parseLimit(args, 20);
    out = maybeSlice(
      await fetchJson(`/latest/dex/tokens/${encodeURIComponent(tokenAddresses)}`),
      limit,
    );
  } else if (command === "latest_token_profiles") {
    const limit = parseLimit(args, 20);
    out = maybeSlice(await fetchJson("/token-profiles/latest/v1"), limit);
  } else if (command === "latest_boosted_tokens") {
    const limit = parseLimit(args, 20);
    out = maybeSlice(await fetchJson("/token-boosts/latest/v1"), limit);
  } else if (command === "top_boosted_tokens") {
    const limit = parseLimit(args, 20);
    out = maybeSlice(await fetchJson("/token-boosts/top/v1"), limit);
  } else if (command === "token_orders") {
    const chain = requireArg(args, "--chain");
    const token = requireArg(args, "--token");
    const limit = parseLimit(args, 20);
    out = maybeSlice(
      await fetchJson(`/orders/v1/${encodeURIComponent(chain)}/${encodeURIComponent(token)}`),
      limit,
    );
  } else {
    throw new Error(`Unknown command: ${command}`);
  }

  process.stdout.write(`${JSON.stringify(out, null, 2)}\n`);
}

main().catch((err) => {
  console.error(err instanceof Error ? err.message : String(err));
  process.exit(1);
});
```

