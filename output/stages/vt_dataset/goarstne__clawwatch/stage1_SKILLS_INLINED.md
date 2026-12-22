---
name: clawwatch
description: >
  Crypto and stock price watchlist tracker. Use when the user asks about their watchlist,
  wants to add/remove assets to track, check prices, set price alerts, or get a market overview.
  Supports BTC, ETH, and all major crypto via CoinPaprika + stocks via Yahoo Finance.
  Also provides the Crypto Fear & Greed Index.
tools: Bash, Read
---

# ClawWatch — Watchlist Skill

## Quick Reference

| User says... | You run... |
|---|---|
| "Füg Bitcoin zur Watchlist hinzu" | `clawwatch add BTC` |
| "Add NVIDIA and Tesla" | `clawwatch add NVDA TSLA --tag portfolio` |
| "Wie steht meine Watchlist?" | `clawwatch check --json` → parse & summarize |
| "Zeig mir nur die Kryptos" | `clawwatch list --type crypto --json` |
| "Alert wenn BTC über 100k geht" | `clawwatch alert add BTC above 100000` |
| "Alert if ETH drops 5% in a day" | `clawwatch alert add ETH change 5` |
| "Wie ist die Marktstimmung?" | `clawwatch feargreed` |
| "Entferne TSLA" | `clawwatch remove TSLA` |
| "Check my alerts" | `clawwatch alert check --json` |
| "Export als CSV" | `clawwatch export --format csv` |

## How to Use

1. Run commands via Bash tool: `bash clawwatch <command>`
2. Use `--json` flag to get machine-readable output you can parse
3. Summarize results in natural language for the user
4. For deep analysis, pass the JSON data to market-analyst agent

## Important Rules

- **Always use `--json` flag** when you need to parse the output programmatically
- **Don't run `clawwatch check` too frequently** — respect API rate limits (max every 60 seconds)
- **Auto-detection:** Just pass symbols like `BTC`, `ETH`, `NVDA`, `SAP.DE` — the tool auto-detects crypto vs stock
- **Alert exit codes:** `clawwatch alert check` returns exit code 0 (no alerts) or 1 (triggered)

## Combining with market-analyst

When the user asks for analysis (not just prices), chain:
1. `clawwatch check --json` → get current prices
2. Pass relevant data to market-analyst for interpretation
3. Deliver combined response

## Reading Cached Data

Instead of running CLI commands, you can read cached data directly:
- `~/.clawwatch/latest.json` — Last fetched prices
- `~/.clawwatch/watchlist.json` — Full watchlist state

## Installation

```bash
pip install clawwatch
# No API keys needed for crypto! Works out of the box.
# Optional: set CoinCap key for higher rate limits
clawwatch config --coincap-key YOUR_KEY  # optional
```

## [Additional Markdown]

### references/api-notes.md

# ClawWatch API Notes & Quirks

## CoinPaprika (Primary Crypto)

- **Free tier:** No API key needed. 10 calls/sec, 20,000 credits/month.
- **Use CoinPaprika IDs** (e.g., `btc-bitcoin`) not symbols (`BTC`). ClawWatch handles this mapping automatically.
- **Batch prices:** `/tickers` returns ALL ~2,500 coins in one call → filter locally. ONE API call regardless of watchlist size.
- **ID format:** `{symbol_lowercase}-{name_lowercase_hyphenated}` — e.g., `btc-bitcoin`, `eth-ethereum`, `sol-solana`.
- **Coin list:** Cache `/coins` response locally, refresh weekly.
- **Supports EUR:** Add `?quotes=USD,EUR` to `/tickers`.
- **Extra data:** 1h, 24h, 7d, 30d percent changes, ATH price and date.

## CoinCap (Fallback Crypto)

- **Free tier:** 200 req/min without key, 500/min with free key from coincap.io.
- **No API key required** — works out of the box.
- **IDs are lowercase names:** `bitcoin`, `ethereum`, `solana`.
- **⚠️ Returns numbers as strings** — always parse to float.
- **Supports `ids` param:** `GET /assets?ids=bitcoin,ethereum` for filtered requests.
- **No EUR prices** — USD only. Use as fallback, not primary.
- **Convert from CoinPaprika IDs:** Strip the symbol prefix: `btc-bitcoin` → `bitcoin`.

## yfinance (Yahoo Finance)

- **No API key required** — scrapes Yahoo Finance public endpoints.
- **Fragile:** Can break when Yahoo changes their page layout. Always wrapped in try/except.
- **Rate limits:** Undocumented. Random 1-3s delays between calls. Can get 429 errors.
- **Batch:** Use `yf.download()` for batch fetching, not individual `Ticker` objects.
- **`.info` is slow:** ~1-2 sec per ticker (full page scrape). Only use for deep info, not routine price checks.
- **International stocks:** Append exchange suffix: `SAP.DE` (XETRA), `7203.T` (Tokyo), etc.
- **Personal use only** per Yahoo ToS.

## Alternative.me Fear & Greed

- **Completely free**, no key needed.
- **60 requests/minute** limit.
- **Updates daily** — cache for 1 hour is plenty.
- **Scale:** 0-24 Extreme Fear, 25-49 Fear, 50-74 Greed, 75-100 Extreme Greed.

## Finnhub (Stock Fallback)

- **Free API key** required (60 calls/min).
- **No batching** — one call per ticker.
- **Use only as fallback** when yfinance fails.
- **Quote fields:** `c`=current, `d`=change, `dp`=percent change, `h`=high, `l`=low, `o`=open.

## Monthly Budget (20 assets, check every 4h)

| API | Daily Calls | Monthly Calls | Free Limit |
|-----|-------------|---------------|------------|
| CoinPaprika | ~6 | ~180 | 20,000 credits/mo |
| CoinCap | 0 (fallback) | ~0 | 200/min |
| yfinance | ~60 | ~1,800 | Unofficial |
| Fear & Greed | ~6 | ~180 | Unlimited |
| Finnhub | 0 (fallback) | ~0 | 60/min |

### references/cli-reference.md

# ClawWatch CLI Reference

## Global Options

| Flag | Description |
|------|-------------|
| `--version`, `-v` | Show version |
| `--help` | Show help |

---

## `clawwatch add <SYMBOLS...>`

Add one or more assets to the watchlist. Auto-detects crypto vs stock.

| Option | Description |
|--------|-------------|
| `--tag`, `-t` | Tags to apply (repeatable) |
| `--note`, `-n` | Note to attach |

**Examples:**
```bash
clawwatch add BTC ETH NVDA SAP.DE
clawwatch add BTC --tag portfolio --note "Bought at $92k"
clawwatch add AAPL MSFT --tag tech --tag us-stocks
```

---

## `clawwatch remove <SYMBOLS...>`

Remove one or more assets from the watchlist. Also removes associated alerts.

**Examples:**
```bash
clawwatch remove TSLA
clawwatch remove BTC ETH
```

---

## `clawwatch list`

Show all watchlist assets (without fetching prices).

| Option | Description |
|--------|-------------|
| `--tag`, `-t` | Filter by tag |
| `--type` | Filter by type: `crypto` or `stock` |
| `--json` | Output as JSON |

**Examples:**
```bash
clawwatch list
clawwatch list --type crypto
clawwatch list --tag portfolio --json
```

---

## `clawwatch check [SYMBOLS...]`

Fetch latest prices for watchlist assets.

| Option | Description |
|--------|-------------|
| `--json` | Output as JSON (for agent parsing) |

**Examples:**
```bash
clawwatch check                    # All assets
clawwatch check BTC NVDA           # Specific assets
clawwatch check --json             # JSON output for agent
```

---

## `clawwatch feargreed`

Show the Crypto Fear & Greed Index.

| Option | Description |
|--------|-------------|
| `--json` | Output as JSON |

---

## `clawwatch alert add <SYMBOL> <CONDITION> <VALUE>`

Set a price alert.

| Condition | Description | Example |
|-----------|-------------|---------|
| `above` | Trigger when price goes above value | `alert add BTC above 100000` |
| `below` | Trigger when price drops below value | `alert add ETH below 2000` |
| `change` | Trigger on ±X% 24h change | `alert add SOL change 5` |

---

## `clawwatch alert list`

Show all alerts (active and triggered).

| Option | Description |
|--------|-------------|
| `--json` | Output as JSON |

---

## `clawwatch alert remove <ALERT_ID>`

Remove a specific alert by its ID.

---

## `clawwatch alert check`

Check all active alerts against current prices.

| Option | Description |
|--------|-------------|
| `--json` | Output as JSON |

**Exit codes:** 0 = no alerts triggered, 1 = alerts triggered.

---

## `clawwatch export`

Export watchlist data.

| Option | Description |
|--------|-------------|
| `--format`, `-f` | Export format: `json` (default) or `csv` |

---

## `clawwatch config`

Set or show configuration.

| Option | Description |
|--------|-------------|
| `--coincap-key` | Set CoinCap API key (optional) |
| `--finnhub-key` | Set Finnhub API key |
| `--currency` | Set default currency (`usd`/`eur`) |
| `--show` | Display current config |

---

## `clawwatch update-cache`

Force refresh the CoinPaprika coin list cache.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "goarstne",
  "slug": "clawwatch",
  "displayName": "ClawWatch",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771084816385,
    "commit": "https://github.com/openclaw/skills/commit/a7024575d22099310da5722b344c7cf22e774da7"
  },
  "history": []
}
```

