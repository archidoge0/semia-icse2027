---
name: hyperliquid
description: Read-only Hyperliquid market data assistant (perps + spot optional) with support for natural-language requests and deterministic command parsing (terminal-style `hl ...` and slash-style `/hl ...`). Use to fetch quotes (mark/mid/oracle/funding/OI/volume), top movers, funding rankings, L2 order book, and candle snapshots via https://api.hyperliquid.xyz/info, and to format results for chat.
---

# Hyperliquid (read-only)

Implement read-only market-data queries for Hyperliquid using the **Info** HTTP endpoint:

- `POST https://api.hyperliquid.xyz/info`
- `Content-Type: application/json`

Prefer **HTTP snapshot** flows for v1. WebSocket streaming can be added later.

## Supported user input styles

Treat these as equivalent:

- Natural language: “Hyperliquid quote BTC”, “top movers 24h”, “book ETH”, “1h candles for SOL last 48”
- Terminal style: `hl quote BTC`, `hl movers --top 10 --window 24h`
- Slash style: `/hl quote BTC`, `/hl overview`

Parse `/hl` and `hl` first (deterministic). If no prefix, fall back to intent extraction from natural language.

## Canonical commands (v1)

Market data:
- `quote <coin>`: show mark/mid/oracle, 24h change (prevDayPx), 24h notional volume, open interest (perps), funding (perps), premium, impact prices
- `movers [--window 24h] [--top N]`: rank by 24h % change (markPx vs prevDayPx)
- `funding-top|funding-bottom [--n N]`: rank by funding (perps only)
- `book <coin>`: show top 20 levels per side (and spread)
- `candles <coin> --interval <1m|...|1M> (--last N | --start <ms> --end <ms>)`
- `overview`: concise dashboard: top movers, top funding, top OI, top volume

Account (read-only):
- `positions <HL:0x..|0x..|label>`: show perp positions + margin summary
- `balances <HL:0x..|0x..|label>`: show spot balances
- `orders <HL:0x..|0x..|label>`: show open orders
- `fills <HL:0x..|0x..|label> [--n N]`: show recent fills

Saved account aliases (stored locally in `~/.clawdbot/hyperliquid/config.json`):
- `account list`
- `account add "sub account 1" HL:0x... [--default]`
- `account remove "sub account 1"`
- `account default "sub account 1"`

Natural language equivalents should work too:
- “store this address HL:0x... as sub account 1”
- “show me positions of sub account 1”

## Data sources

Perpetuals:
- `metaAndAssetCtxs` (preferred): universe + asset contexts for all perps
- `l2Book`
- `candleSnapshot`

Spot (optional later):
- `spotMetaAndAssetCtxs`, `spotMeta`

See `references/hyperliquid-api.md` for request bodies and field meanings.

## Implementation guidance

Use the bundled scripts:

- `scripts/hyperliquid_api.mjs`: thin HTTP client + helpers (safe defaults, timeouts)
- `scripts/hyperliquid_chat.mjs`: parses user text into an intent + args, calls API helpers, and prints a compact chat-friendly response

When responding:
- Prefer short bullet output.
- Show units and timeframes.
- Handle missing fields gracefully (e.g., midPx sometimes null).

## Quick manual test

Run locally:

```bash
node skills/hyperliquid/scripts/hyperliquid_chat.mjs "hl quote BTC"
node skills/hyperliquid/scripts/hyperliquid_chat.mjs "/hl movers --top 5"
```

## [Additional Markdown]

### README.md

# Hyperliquid Skill (Clawdbot)

Read-only Hyperliquid assistant for market data + account views.

- Supports **natural language**, **terminal-style** (`hl ...`), and **slash-style** (`/hl ...`).
- Uses Hyperliquid **Info** endpoint: `POST https://api.hyperliquid.xyz/info`
- **No trading**, no private keys.

## Features

### Market data (perps)
- Quotes: mark/mid/oracle, 24h change, 24h notional volume, open interest, funding, premium, impact prices
- Movers (24h)
- Funding rankings (top/bottom)
- L2 order book (top levels)
- Candle snapshots (common intervals)
- Overview dashboard

### Account (read-only)
Given an EVM address (master or sub-account), you can view:
- Perp positions + margin summary
- Spot balances
- Open orders
- Recent fills

> Note: Use the address that actually owns the account/positions. Using an **agent wallet** address may return empty results.

## Usage

### Natural language examples
- “What are the top movers on Hyperliquid today?”
- “Hyperliquid quote BTC”
- “Show me the order book for ETH”
- “Give me 1h candles for SOL for the last 48 bars”
- “Show my Hyperliquid positions HL:0x….”

### Terminal / slash commands

#### Market
- `hl quote BTC`
- `/hl movers --top 10`
- `hl funding-top --n 10`
- `hl funding-bottom --n 10`
- `hl book ETH`
- `hl candles SOL --interval 1h --last 48`
- `hl overview`

#### Account (read-only)
- `hl positions HL:0x...`
- `hl balances HL:0x...`
- `hl orders HL:0x...`
- `hl fills HL:0x... --n 10`

## Saved account aliases (recommended)

Accounts are stored locally in:

- `~/.clawdbot/hyperliquid/config.json`

### Add / list / remove
- `hl account add "sub account 1" HL:0x... --default`
- `hl account list`
- `hl account remove "sub account 1"`
- `hl account default "sub account 1"`

### Use by label
- `hl positions "sub account 1"`
- `hl balances "sub account 1"`
- `hl orders "sub account 1"`
- `hl fills "sub account 1" --n 5`

If a default account is set, you can omit the argument:
- `hl positions`

## Local dev

Run the chat script directly:

```bash
node scripts/hyperliquid_chat.mjs "hl quote BTC"
node scripts/hyperliquid_chat.mjs "What are the top movers on Hyperliquid today?"
node scripts/hyperliquid_chat.mjs "hl positions HL:0x..."
```

## Files

- `SKILL.md` — skill instructions/triggering
- `scripts/hyperliquid_api.mjs` — HTTP client + helpers
- `scripts/hyperliquid_chat.mjs` — parser + command dispatcher + formatting
- `scripts/hyperliquid_config.mjs` — saved account aliases
- `references/hyperliquid-api.md` — API notes

### references/hyperliquid-api.md

# Hyperliquid Info API (read-only)

Base URL:
- `POST https://api.hyperliquid.xyz/info`
- Header: `Content-Type: application/json`

Docs:
- Info endpoint: https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint
- Perps: https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals
- Spot: https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/spot

## Core request bodies used in v1

### Perps: universe + contexts (preferred)

```json
{ "type": "metaAndAssetCtxs", "dex": "" }
```

Response shape:
- `[ meta, assetCtxs ]`
- `meta.universe[]` aligns by index with `assetCtxs[]`

Common perps ctx fields:
- `markPx`, `midPx`, `oraclePx`, `prevDayPx`
- `dayNtlVlm`
- `openInterest`
- `funding`
- `premium`
- `impactPxs`: `[buyImpactPx, sellImpactPx]`

### Order book

```json
{ "type": "l2Book", "coin": "BTC" }
```

Optional:
- `nSigFigs`: 2|3|4|5|null
- `mantissa`: 1|2|5 (only if `nSigFigs` is 5)

### Candles

```json
{
  "type": "candleSnapshot",
  "req": {
    "coin": "BTC",
    "interval": "1h",
    "startTime": 1700000000000,
    "endTime": 1700100000000
  }
}
```

Intervals: `1m, 3m, 5m, 15m, 30m, 1h, 2h, 4h, 8h, 12h, 1d, 3d, 1w, 1M`

Candle fields:
- `t` open ms, `T` close ms
- `o,h,l,c` prices
- `v` base volume, `n` trades

### Quick prices (optional)

```json
{ "type": "allMids", "dex": "" }
```

## Account (read-only)

### Perps positions + margin

```json
{ "type": "clearinghouseState", "user": "0x...", "dex": "" }
```

Key fields:
- `assetPositions[]` (per-coin positions)
- `marginSummary` / `crossMarginSummary`
- `withdrawable`

### Spot balances

```json
{ "type": "spotClearinghouseState", "user": "0x..." }
```

### Open orders

```json
{ "type": "openOrders", "user": "0x...", "dex": "" }
```

### Fills

```json
{ "type": "userFills", "user": "0x...", "aggregateByTime": true }
```

## Notes

- Some responses have element limits for time ranges; paginate by advancing `startTime`.
- Spot coin naming can require `@<index>` mapping from `spotMeta.universe`.
- Common pitfall: using an **agent wallet** address can return empty results; query the address that actually owns the account/positions (master or sub-account).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "k0nkupa",
  "slug": "hyperliquid",
  "displayName": "Hyperliquid",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769399507857,
    "commit": "https://github.com/clawdbot/skills/commit/d87084ac1a16c34c57bc1f41d34afc4d7d82a177"
  },
  "history": []
}
```

### scripts/hyperliquid_api.mjs

```
// Thin Hyperliquid Info API client (read-only)
// Node >=18 has global fetch.

const DEFAULT_URL = process.env.HYPERLIQUID_INFO_URL || "https://api.hyperliquid.xyz/info";
const DEFAULT_TIMEOUT_MS = Number(process.env.HYPERLIQUID_TIMEOUT_MS || 10_000);

function withTimeout(ms) {
  const controller = new AbortController();
  const t = setTimeout(() => controller.abort(), ms);
  return { controller, done: () => clearTimeout(t) };
}

export async function postInfo(body, { url = DEFAULT_URL, timeoutMs = DEFAULT_TIMEOUT_MS } = {}) {
  const { controller, done } = withTimeout(timeoutMs);
  try {
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
      signal: controller.signal,
    });
    if (!res.ok) {
      const text = await res.text().catch(() => "");
      throw new Error(`Hyperliquid HTTP ${res.status}: ${text?.slice(0, 400)}`);
    }
    return await res.json();
  } finally {
    done();
  }
}

export async function metaAndAssetCtxs({ dex = "" } = {}) {
  return postInfo({ type: "metaAndAssetCtxs", dex });
}

export async function l2Book({ coin, nSigFigs = null, mantissa = undefined } = {}) {
  if (!coin) throw new Error("l2Book: coin is required");
  const body = { type: "l2Book", coin };
  if (nSigFigs !== undefined) body.nSigFigs = nSigFigs;
  if (mantissa !== undefined) body.mantissa = mantissa;
  return postInfo(body);
}

export async function candleSnapshot({ coin, interval, startTime, endTime } = {}) {
  if (!coin) throw new Error("candleSnapshot: coin is required");
  if (!interval) throw new Error("candleSnapshot: interval is required");
  if (startTime == null) throw new Error("candleSnapshot: startTime is required (ms)");
  if (endTime == null) throw new Error("candleSnapshot: endTime is required (ms)");
  return postInfo({ type: "candleSnapshot", req: { coin, interval, startTime, endTime } });
}

// --- account (read-only) ---

export async function clearinghouseState({ user, dex = "" } = {}) {
  if (!user) throw new Error("clearinghouseState: user is required");
  return postInfo({ type: "clearinghouseState", user, dex });
}

export async function spotClearinghouseState({ user } = {}) {
  if (!user) throw new Error("spotClearinghouseState: user is required");
  return postInfo({ type: "spotClearinghouseState", user });
}

export async function openOrders({ user, dex = "" } = {}) {
  if (!user) throw new Error("openOrders: user is required");
  return postInfo({ type: "openOrders", user, dex });
}

export async function userFills({ user, aggregateByTime = undefined } = {}) {
  if (!user) throw new Error("userFills: user is required");
  const body = { type: "userFills", user };
  if (aggregateByTime !== undefined) body.aggregateByTime = aggregateByTime;
  return postInfo(body);
}

export function pctChange(current, prev) {
  const c = Number(current);
  const p = Number(prev);
  if (!isFinite(c) || !isFinite(p) || p === 0) return null;
  return ((c - p) / p) * 100;
}

export function fmtNum(x, { dp = 2 } = {}) {
  const n = Number(x);
  if (!isFinite(n)) return String(x ?? "");
  return n.toLocaleString(undefined, { maximumFractionDigits: dp, minimumFractionDigits: 0 });
}

export function fmtPx(x) {
  // Keep more precision for small prices.
  const n = Number(x);
  if (!isFinite(n)) return String(x ?? "");
  const abs = Math.abs(n);
  const dp = abs >= 1000 ? 2 : abs >= 1 ? 4 : 6;
  return n.toLocaleString(undefined, { maximumFractionDigits: dp, minimumFractionDigits: 0 });
}

export function fmtPct(x) {
  const n = Number(x);
  if (!isFinite(n)) return "";
  const sign = n > 0 ? "+" : "";
  return `${sign}${n.toFixed(2)}%`;
}

export function nowMs() {
  return Date.now();
}

export function intervalToMs(interval) {
  const map = {
    "1m": 60_000,
    "3m": 180_000,
    "5m": 300_000,
    "15m": 900_000,
    "30m": 1_800_000,
    "1h": 3_600_000,
    "2h": 7_200_000,
    "4h": 14_400_000,
    "8h": 28_800_000,
    "12h": 43_200_000,
    "1d": 86_400_000,
    "3d": 259_200_000,
    "1w": 604_800_000,
    // 1M is variable; approximate to 30d for sizing windows.
    "1M": 2_592_000_000,
  };
  return map[interval] ?? null;
}
```

### scripts/hyperliquid_chat.mjs

```
#!/usr/bin/env node
// hyperliquid_chat.mjs
// Minimal intent parser + formatter for v1.

import {
  metaAndAssetCtxs,
  l2Book,
  candleSnapshot,
  clearinghouseState,
  spotClearinghouseState,
  openOrders,
  userFills,
  pctChange,
  fmtNum,
  fmtPx,
  fmtPct,
  intervalToMs,
  nowMs,
} from "./hyperliquid_api.mjs";

import {
  loadConfig,
  setAccountAlias,
  removeAccountAlias,
  setDefaultAccount,
  resolveAccountRef,
  extractEvmAddress,
} from "./hyperliquid_config.mjs";

function stripPrefix(s) {
  const t = s.trim();
  if (t.toLowerCase().startsWith("/hl ")) return t.slice(4).trim();
  if (t.toLowerCase() === "/hl") return "";
  if (t.toLowerCase().startsWith("hl ")) return t.slice(3).trim();
  if (t.toLowerCase() === "hl") return "";
  return null;
}

function tokenize(s) {
  // Split like a shell: keep quoted segments together.
  const out = [];
  const re = /"([^"]*)"|'([^']*)'|(\S+)/g;
  for (const m of s.matchAll(re)) {
    out.push(m[1] ?? m[2] ?? m[3]);
  }
  return out.filter(Boolean);
}

function parseArgs(tokens) {
  // extremely small flag parser
  const args = { _: [] };
  for (let i = 0; i < tokens.length; i++) {
    const tok = tokens[i];
    if (tok.startsWith("--")) {
      const key = tok.slice(2);
      const next = tokens[i + 1];
      if (next && !next.startsWith("--")) {
        args[key] = next;
        i++;
      } else {
        args[key] = true;
      }
    } else {
      args._.push(tok);
    }
  }
  return args;
}

function guessIntentFromNL(text) {
  const t = text.toLowerCase();

  // account/positions + account aliasing
  if ((t.includes("store") || t.includes("save")) && t.includes("0x") && t.includes(" as ")) return { cmd: "account-save" };
  if ((t.includes("list") || t.includes("show")) && (t.includes("saved accounts") || t.includes("saved account") || t.includes("accounts list"))) {
    return { cmd: "account-list" };
  }

  if (t.includes("position") || t.includes("positions") || t.includes("margin")) return { cmd: "positions" };
  if (t.includes("balance") || t.includes("balances")) return { cmd: "balances" };
  if (t.includes("open orders") || t.includes("open order")) return { cmd: "orders" };
  if (t.includes("fills") || t.includes("trades") || t.includes("executions")) return { cmd: "fills" };

  // market data
  if (t.includes("overview")) return { cmd: "overview" };
  if (t.includes("mover")) return { cmd: "movers" };
  if (t.includes("funding")) {
    if (t.includes("top") || t.includes("highest")) return { cmd: "funding-top" };
    if (t.includes("bottom") || t.includes("lowest")) return { cmd: "funding-bottom" };
    return { cmd: "funding" };
  }
  if (t.includes("order book") || t.includes("book") || t.includes("l2")) return { cmd: "book" };
  if (t.includes("candle")) return { cmd: "candles" };
  if (t.includes("quote") || t.includes("price")) return { cmd: "quote" };
  return { cmd: "overview" };
}

function extractCoin(text) {
  // naive: first ALLCAPS token 2-10 chars
  const m = text.match(/\b[A-Z][A-Z0-9]{1,9}\b/);
  return m ? m[0] : null;
}

function extractUserAddress(text) {
  // Deprecated wrapper; keep for older code paths.
  return extractEvmAddress(text);
}

function shortAddr(addr) {
  if (!addr) return "";
  return `${addr.slice(0, 6)}…${addr.slice(-4)}`;
}

async function getPerpsTable() {
  const [meta, ctxs] = await metaAndAssetCtxs({ dex: "" });
  const universe = meta?.universe ?? [];
  const rows = universe.map((u, i) => {
    const c = ctxs?.[i] ?? {};
    return { u, c };
  });
  return rows;
}

function formatQuote(coin, row) {
  const c = row.c;
  const chg = pctChange(c.markPx, c.prevDayPx);
  const lines = [];
  lines.push(`Hyperliquid ${coin} (perp)`);
  lines.push(`- mark: ${fmtPx(c.markPx)} | mid: ${c.midPx == null ? "—" : fmtPx(c.midPx)} | oracle: ${c.oraclePx == null ? "—" : fmtPx(c.oraclePx)}`);
  lines.push(`- 24h: ${c.prevDayPx == null ? "—" : fmtPct(chg)} (prev ${fmtPx(c.prevDayPx)})`);
  if (c.funding != null) lines.push(`- funding: ${fmtNum(Number(c.funding) * 100, { dp: 4 })}%`);
  if (c.openInterest != null) lines.push(`- OI: ${fmtNum(c.openInterest, { dp: 2 })}`);
  if (c.dayNtlVlm != null) lines.push(`- 24h notional: ${fmtNum(c.dayNtlVlm, { dp: 0 })}`);
  if (c.premium != null) lines.push(`- premium: ${fmtNum(Number(c.premium) * 100, { dp: 4 })}%`);
  if (Array.isArray(c.impactPxs)) lines.push(`- impact: buy ${fmtPx(c.impactPxs[0])} | sell ${fmtPx(c.impactPxs[1])}`);
  return lines.join("\n");
}

async function cmdQuote({ coin }) {
  const rows = await getPerpsTable();
  const row = rows.find((r) => r.u?.name?.toUpperCase() === coin.toUpperCase());
  if (!row) throw new Error(`Unknown perp coin: ${coin}`);
  return formatQuote(coin.toUpperCase(), row);
}

async function cmdMovers({ top = 10 }) {
  const n = Number(top);
  const rows = await getPerpsTable();
  const movers = rows
    .map((r) => {
      const c = r.c;
      const chg = pctChange(c.markPx, c.prevDayPx);
      return { coin: r.u?.name, chg, mark: c.markPx, vol: c.dayNtlVlm };
    })
    .filter((x) => x.coin && x.chg != null)
    .sort((a, b) => Math.abs(b.chg) - Math.abs(a.chg))
    .slice(0, isFinite(n) ? n : 10);

  const lines = [];
  lines.push(`Hyperliquid movers (perps, by |24h %|)`);
  for (const m of movers) {
    lines.push(`- ${m.coin}: ${fmtPct(m.chg)} | mark ${fmtPx(m.mark)} | 24h vol ${m.vol == null ? "—" : fmtNum(m.vol, { dp: 0 })}`);
  }
  return lines.join("\n");
}

async function cmdFundingRank({ n = 10, dir = "top" }) {
  const N = Number(n);
  const rows = await getPerpsTable();
  const ranked = rows
    .map((r) => ({ coin: r.u?.name, funding: Number(r.c?.funding) }))
    .filter((x) => x.coin && isFinite(x.funding))
    .sort((a, b) => (dir === "top" ? b.funding - a.funding : a.funding - b.funding))
    .slice(0, isFinite(N) ? N : 10);

  const lines = [];
  lines.push(`Hyperliquid funding (${dir})`);
  for (const x of ranked) {
    lines.push(`- ${x.coin}: ${fmtNum(x.funding * 100, { dp: 4 })}%`);
  }
  return lines.join("\n");
}

async function cmdBook({ coin }) {
  const book = await l2Book({ coin });
  const levels = book?.levels;
  if (!levels) throw new Error("No book levels returned");
  const [bids, asks] = levels;
  const bestBid = bids?.[0];
  const bestAsk = asks?.[0];
  const spread = bestBid && bestAsk ? Number(bestAsk.px) - Number(bestBid.px) : null;

  const lines = [];
  lines.push(`Hyperliquid L2 book: ${coin}`);
  if (bestBid && bestAsk) lines.push(`- best bid ${fmtPx(bestBid.px)} | best ask ${fmtPx(bestAsk.px)} | spread ${spread == null ? "—" : fmtPx(spread)}`);
  lines.push(`- bids:`);
  for (const l of (bids ?? []).slice(0, 10)) lines.push(`  - ${fmtPx(l.px)} x ${fmtNum(l.sz, { dp: 6 })} (n=${l.n})`);
  lines.push(`- asks:`);
  for (const l of (asks ?? []).slice(0, 10)) lines.push(`  - ${fmtPx(l.px)} x ${fmtNum(l.sz, { dp: 6 })} (n=${l.n})`);
  return lines.join("\n");
}

async function cmdCandles({ coin, interval = "1h", last = 48, start, end }) {
  let startTime, endTime;
  if (start && end) {
    startTime = Number(start);
    endTime = Number(end);
  } else {
    const ms = intervalToMs(interval);
    const L = Number(last);
    if (!ms || !isFinite(L)) throw new Error("Provide --start/--end (ms) or a valid --interval and --last N");
    endTime = nowMs();
    startTime = endTime - ms * L;
  }
  const candles = await candleSnapshot({ coin, interval, startTime, endTime });
  const lines = [];
  lines.push(`Hyperliquid candles: ${coin} (${interval})`);
  const tail = (candles ?? []).slice(-10);
  for (const c of tail) {
    lines.push(`- ${new Date(c.t).toISOString()} o:${fmtPx(c.o)} h:${fmtPx(c.h)} l:${fmtPx(c.l)} c:${fmtPx(c.c)} v:${fmtNum(c.v, { dp: 4 })}`);
  }
  lines.push(`(showing last ${tail.length} of ${candles?.length ?? 0})`);
  return lines.join("\n");
}

async function cmdOverview() {
  const [movers, fTop, oiTop] = await Promise.all([
    cmdMovers({ top: 5 }),
    cmdFundingRank({ n: 5, dir: "top" }),
    (async () => {
      const rows = await getPerpsTable();
      const ranked = rows
        .map((r) => ({ coin: r.u?.name, oi: Number(r.c?.openInterest) }))
        .filter((x) => x.coin && isFinite(x.oi))
        .sort((a, b) => b.oi - a.oi)
        .slice(0, 5);
      const lines = [];
      lines.push(`Hyperliquid OI (top)`);
      for (const x of ranked) lines.push(`- ${x.coin}: ${fmtNum(x.oi, { dp: 2 })}`);
      return lines.join("\n");
    })(),
  ]);

  return [movers, "", fTop, "", oiTop].join("\n");
}

function liqDistancePct({ side, markPx, liquidationPx }) {
  const m = Number(markPx);
  const l = Number(liquidationPx);
  if (!isFinite(m) || !isFinite(l) || m === 0) return null;
  // Distance as percent move from mark to liquidation.
  if (side === "long") return ((m - l) / m) * 100;
  if (side === "short") return ((l - m) / m) * 100;
  return null;
}

function formatPositions(user, st, markByCoin = new Map()) {
  const ms = st?.marginSummary;
  const cms = st?.crossMarginSummary;
  const lines = [];
  lines.push(`Hyperliquid positions (${shortAddr(user)})`);

  if (ms) {
    const av = Number(ms.accountValue);
    const mu = Number(ms.totalMarginUsed);
    const free = isFinite(av) && isFinite(mu) ? av - mu : null;
    lines.push(
      `- margin acct: value ${fmtNum(ms.accountValue, { dp: 2 })} | notional ${fmtNum(ms.totalNtlPos, { dp: 2 })} | margin used ${fmtNum(ms.totalMarginUsed, { dp: 2 })}${free == null ? "" : ` | free ${fmtNum(free, { dp: 2 })}`}`
    );
  }
  if (cms) {
    lines.push(`- cross acct: value ${fmtNum(cms.accountValue, { dp: 2 })} | notional ${fmtNum(cms.totalNtlPos, { dp: 2 })}`);
  }
  if (st?.withdrawable != null) lines.push(`- withdrawable: ${fmtNum(st.withdrawable, { dp: 2 })}`);

  const aps = st?.assetPositions ?? [];
  if (!aps.length) {
    lines.push(`- no open perp positions`);
    return lines.join("\n");
  }

  lines.push(`- open positions:`);
  for (const ap of aps) {
    const p = ap?.position;
    if (!p) continue;

    const szi = Number(p.szi);
    const side = isFinite(szi) ? (szi > 0 ? "long" : szi < 0 ? "short" : "flat") : "";
    const absSz = isFinite(szi) ? Math.abs(szi) : p.szi;

    const mark = markByCoin.get(p.coin);
    const dist = liqDistancePct({ side, markPx: mark, liquidationPx: p.liquidationPx });

    const headerBits = [
      `${p.coin} ${side}`,
      `sz ${absSz}`,
      `mark ${mark == null ? "—" : fmtPx(mark)}`,
      `entry ${fmtPx(p.entryPx)}`,
      `liq ${p.liquidationPx == null ? "—" : fmtPx(p.liquidationPx)}`,
      dist == null ? null : `liq dist ${fmtPct(dist)}`,
    ].filter(Boolean);

    const pnlBits = [
      `uPnL ${fmtNum(p.unrealizedPnl, { dp: 2 })}`,
      p.returnOnEquity == null ? null : `ROE ${fmtPct(Number(p.returnOnEquity) * 100)}`,
      p.positionValue == null ? null : `pos ${fmtNum(p.positionValue, { dp: 2 })}`,
    ].filter(Boolean);

    lines.push(`  - ${headerBits.join(" | ")}`);
    lines.push(`    - ${pnlBits.join(" | ")}`);

    if (p.leverage) {
      lines.push(
        `    - lev: ${p.leverage.type} ${p.leverage.value}x | marginUsed ${fmtNum(p.marginUsed, { dp: 2 })}${p.cumFunding?.sinceOpen == null ? "" : ` | funding since open ${fmtNum(p.cumFunding.sinceOpen, { dp: 4 })}`}`
      );
    }
  }

  return lines.join("\n");
}

async function cmdPositions({ user }) {
  const st = await clearinghouseState({ user, dex: "" });
  // Also pull current marks for nicer display.
  let markByCoin = new Map();
  try {
    const rows = await getPerpsTable();
    for (const r of rows) markByCoin.set(r.u?.name, r.c?.markPx);
  } catch {
    // ignore market-data failures; still show positions
  }
  return formatPositions(user, st, markByCoin);
}

async function cmdBalances({ user }) {
  const st = await spotClearinghouseState({ user });
  const bals = st?.balances ?? [];
  const lines = [];
  lines.push(`Hyperliquid spot balances (${shortAddr(user)})`);
  if (!bals.length) {
    lines.push(`- none`);
    return lines.join("\n");
  }
  for (const b of bals) {
    if (!b) continue;
    lines.push(`- ${b.coin}: total ${fmtNum(b.total, { dp: 8 })} | hold ${fmtNum(b.hold, { dp: 8 })}`);
  }
  return lines.join("\n");
}

async function cmdOrders({ user }) {
  const orders = await openOrders({ user, dex: "" });
  const lines = [];
  lines.push(`Hyperliquid open orders (${shortAddr(user)})`);
  if (!orders?.length) {
    lines.push(`- none`);
    return lines.join("\n");
  }
  for (const o of orders.slice(0, 20)) {
    lines.push(`- ${o.coin} ${o.side} ${o.sz} @ ${o.limitPx} (oid ${o.oid})`);
  }
  if (orders.length > 20) lines.push(`(showing 20 of ${orders.length})`);
  return lines.join("\n");
}

async function cmdFills({ user, n = 10 }) {
  const fills = await userFills({ user, aggregateByTime: true });
  const lines = [];
  lines.push(`Hyperliquid fills (${shortAddr(user)})`);
  if (!fills?.length) {
    lines.push(`- none`);
    return lines.join("\n");
  }
  for (const f of fills.slice(0, Number(n) || 10)) {
    const ts = f.time ? new Date(f.time).toISOString() : "";
    lines.push(`- ${ts} ${f.coin} ${f.side} ${f.sz} @ ${f.px} | fee ${f.fee} ${f.feeToken}`);
  }
  return lines.join("\n");
}

async function main() {
  const raw = process.argv.slice(2).join(" ").trim();
  if (!raw) {
    console.log("Usage: hyperliquid_chat.mjs \"hl quote BTC\"");
    process.exit(0);
  }

  const pref = stripPrefix(raw);
  if (pref != null) {
    const tokens = tokenize(pref);
    const args = parseArgs(tokens);
    const cmd = (args._[0] ?? "overview").toLowerCase();
    const rest0 = args._[1];

    if (cmd === "quote") return console.log(await cmdQuote({ coin: rest0 }));
    if (cmd === "movers") return console.log(await cmdMovers({ top: args.top ?? args.n ?? 10 }));
    if (cmd === "funding-top") return console.log(await cmdFundingRank({ n: args.n ?? 10, dir: "top" }));
    if (cmd === "funding-bottom") return console.log(await cmdFundingRank({ n: args.n ?? 10, dir: "bottom" }));
    if (cmd === "book") return console.log(await cmdBook({ coin: rest0 }));
    if (cmd === "candles") {
      return console.log(
        await cmdCandles({
          coin: rest0,
          interval: args.interval ?? "1h",
          last: args.last ?? 48,
          start: args.start,
          end: args.end,
        })
      );
    }

    // account (read-only) + saved aliases
    if (cmd === "positions" || cmd === "balances" || cmd === "orders" || cmd === "fills") {
      const ref = extractUserAddress(pref) ?? rest0 ?? "";
      const resolved = await resolveAccountRef(ref);
      if (!resolved.address) {
        if (resolved.source === "missing") throw new Error("No address provided and no default account set. Add one with: hl account add \"sub account 1\" HL:0x... --default");
        throw new Error(`Unknown saved account: ${resolved.label ?? ref}`);
      }
      if (cmd === "positions") return console.log(await cmdPositions({ user: resolved.address }));
      if (cmd === "balances") return console.log(await cmdBalances({ user: resolved.address }));
      if (cmd === "orders") return console.log(await cmdOrders({ user: resolved.address }));
      if (cmd === "fills") return console.log(await cmdFills({ user: resolved.address, n: args.n ?? 10 }));
    }

    if (cmd === "account") {
      const sub = (args._[1] ?? "list").toLowerCase();
      const label = args._[2];
      const addr = args._[3];

      if (sub === "list") {
        const cfg = await loadConfig();
        const keys = Object.keys(cfg.accounts || {}).sort();
        const lines = [];
        lines.push(`Hyperliquid saved accounts`);
        if (!keys.length) {
          lines.push(`- none`);
          return console.log(lines.join("\n"));
        }
        for (const k of keys) {
          const def = cfg.defaultAccount === k ? " (default)" : "";
          lines.push(`- ${k}: ${cfg.accounts[k]}${def}`);
        }
        return console.log(lines.join("\n"));
      }

      if (sub === "add") {
        if (!label || !addr) throw new Error('Usage: hl account add "sub account 1" HL:0x... [--default]');
        await setAccountAlias({ label, address: addr, makeDefault: Boolean(args.default) });
        return console.log(`Saved ${shortAddr(extractUserAddress(addr))} as "${label}"${args.default ? " (default)" : ""}`);
      }

      if (sub === "remove" || sub === "rm" || sub === "delete" || sub === "del") {
        if (!label) throw new Error('Usage: hl account remove "sub account 1"');
        await removeAccountAlias({ label });
        return console.log(`Removed saved account "${label}"`);
      }

      if (sub === "default") {
        if (!label) throw new Error('Usage: hl account default "sub account 1"');
        await setDefaultAccount({ label });
        return console.log(`Default account set to "${label}"`);
      }

      throw new Error(`Unknown account subcommand: ${sub}`);
    }

    if (cmd === "overview") return console.log(await cmdOverview());

    throw new Error(`Unknown command: ${cmd}`);
  }

  // NL fallback
  const { cmd } = guessIntentFromNL(raw);
  const coin = extractCoin(raw);

  // Natural-language account aliasing (simple v1):
  // "store this address 0x... as sub account 1" / "save ... as ..."
  if (cmd === "account-save") {
    const addr = extractUserAddress(raw);
    const m = raw.match(/\bas\s+(.+)$/i);
    const label = m ? m[1].trim() : null;
    if (!addr || !label) throw new Error('Usage: "store this address HL:0x... as sub account 1"');
    await setAccountAlias({ label, address: addr });
    return console.log(`Saved ${shortAddr(addr)} as "${label}"`);
  }

  if (cmd === "account-list") {
    const cfg = await loadConfig();
    const keys = Object.keys(cfg.accounts || {}).sort();
    const lines = [];
    lines.push(`Hyperliquid saved accounts`);
    if (!keys.length) {
      lines.push(`- none`);
      return console.log(lines.join("\n"));
    }
    for (const k of keys) {
      const def = cfg.defaultAccount === k ? " (default)" : "";
      lines.push(`- ${k}: ${cfg.accounts[k]}${def}`);
    }
    return console.log(lines.join("\n"));
  }

  // Account views: allow address OR saved label OR default.
  if (cmd === "positions" || cmd === "balances" || cmd === "orders" || cmd === "fills") {
    const ref = extractUserAddress(raw) ?? null;
    // If no explicit address, try to infer label after keywords.
    const labelGuess = (() => {
      // e.g. "show me positions of sub account 1"
      const m = raw.match(/\b(?:of|for)\s+(.+)$/i);
      return m ? m[1].trim() : "";
    })();

    const resolved = await resolveAccountRef(ref || labelGuess || "");
    if (!resolved.address) {
      if (resolved.source === "missing") {
        throw new Error('Provide an address (HL:0x...) or save one first: "store this address HL:0x... as sub account 1"');
      }
      throw new Error(`Unknown saved account: ${resolved.label}`);
    }

    if (cmd === "positions") return console.log(await cmdPositions({ user: resolved.address }));
    if (cmd === "balances") return console.log(await cmdBalances({ user: resolved.address }));
    if (cmd === "orders") return console.log(await cmdOrders({ user: resolved.address }));
    if (cmd === "fills") return console.log(await cmdFills({ user: resolved.address, n: 10 }));
  }

  if (cmd === "quote") return console.log(await cmdQuote({ coin: coin ?? "BTC" }));
  if (cmd === "movers") return console.log(await cmdMovers({ top: 10 }));
  if (cmd === "funding-top") return console.log(await cmdFundingRank({ n: 10, dir: "top" }));
  if (cmd === "funding-bottom") return console.log(await cmdFundingRank({ n: 10, dir: "bottom" }));
  if (cmd === "book") return console.log(await cmdBook({ coin: coin ?? "BTC" }));
  if (cmd === "candles") return console.log(await cmdCandles({ coin: coin ?? "BTC" }));
  return console.log(await cmdOverview());
}

main().catch((err) => {
  console.error(err?.stack || String(err));
  process.exit(1);
});
```

### scripts/hyperliquid_config.mjs

```
// hyperliquid_config.mjs
// Store per-user settings (account aliases) in ~/.clawdbot/hyperliquid/config.json

import os from "node:os";
import path from "node:path";
import fs from "node:fs/promises";

export function defaultConfigPath() {
  return process.env.CLAWDBOT_HYPERLIQUID_CONFIG ||
    path.join(os.homedir(), ".clawdbot", "hyperliquid", "config.json");
}

export async function loadConfig({ configPath = defaultConfigPath() } = {}) {
  try {
    const raw = await fs.readFile(configPath, "utf8");
    const cfg = JSON.parse(raw);
    return normalizeConfig(cfg);
  } catch (e) {
    if (e && (e.code === "ENOENT" || e.code === "ENOTDIR")) return normalizeConfig({});
    throw e;
  }
}

export async function saveConfig(cfg, { configPath = defaultConfigPath() } = {}) {
  const dir = path.dirname(configPath);
  await fs.mkdir(dir, { recursive: true });
  const normalized = normalizeConfig(cfg);
  await fs.writeFile(configPath, JSON.stringify(normalized, null, 2) + "\n", "utf8");
}

export function normalizeConfig(cfg) {
  const c = cfg && typeof cfg === "object" ? cfg : {};
  if (!c.accounts || typeof c.accounts !== "object") c.accounts = {};
  if (c.defaultAccount != null && typeof c.defaultAccount !== "string") delete c.defaultAccount;
  return c;
}

export function normalizeLabel(label) {
  return String(label ?? "").trim().toLowerCase();
}

export function extractEvmAddress(text) {
  const m = String(text ?? "").match(/(?:HL:)?(0x[a-fA-F0-9]{40})/);
  return m ? m[1].toLowerCase() : null;
}

export function assertAddress(addr) {
  const a = extractEvmAddress(addr);
  if (!a) throw new Error("Invalid address. Expected HL:0x... or 0x... (40 hex)");
  return a;
}

export async function setAccountAlias({ label, address, makeDefault = false, configPath } = {}) {
  const cfg = await loadConfig({ configPath });
  const key = normalizeLabel(label);
  if (!key) throw new Error("Missing label (e.g. 'sub account 1')");
  cfg.accounts[key] = assertAddress(address);
  if (makeDefault) cfg.defaultAccount = key;
  await saveConfig(cfg, { configPath });
  return cfg;
}

export async function removeAccountAlias({ label, configPath } = {}) {
  const cfg = await loadConfig({ configPath });
  const key = normalizeLabel(label);
  if (!key) throw new Error("Missing label");
  delete cfg.accounts[key];
  if (cfg.defaultAccount === key) delete cfg.defaultAccount;
  await saveConfig(cfg, { configPath });
  return cfg;
}

export async function setDefaultAccount({ label, configPath } = {}) {
  const cfg = await loadConfig({ configPath });
  const key = normalizeLabel(label);
  if (!key) throw new Error("Missing label");
  if (!cfg.accounts[key]) throw new Error(`Unknown saved account: ${label}`);
  cfg.defaultAccount = key;
  await saveConfig(cfg, { configPath });
  return cfg;
}

export async function resolveAccountRef(ref, { configPath } = {}) {
  // ref can be:
  // - HL:0x... / 0x...
  // - a saved label
  // - empty => defaultAccount if configured
  const asAddr = extractEvmAddress(ref);
  if (asAddr) return { address: asAddr, label: null, source: "address" };

  const cfg = await loadConfig({ configPath });

  const r = String(ref ?? "").trim();
  const key = normalizeLabel(r);

  if (!key) {
    if (cfg.defaultAccount && cfg.accounts[cfg.defaultAccount]) {
      return { address: cfg.accounts[cfg.defaultAccount], label: cfg.defaultAccount, source: "default" };
    }
    return { address: null, label: null, source: "missing" };
  }

  if (cfg.accounts[key]) return { address: cfg.accounts[key], label: key, source: "alias" };

  return { address: null, label: key, source: "unknown" };
}
```

