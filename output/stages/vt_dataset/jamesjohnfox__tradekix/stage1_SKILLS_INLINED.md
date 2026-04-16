---
name: tradekix
description: Query financial market data via the Tradekix API — stock prices, crypto, forex, indices, market news, earnings, economic events, Congressional trades, and social sentiment. Use when the user asks about markets, stock prices, trading data, economic calendars, or financial news. Also handles API key signup and upgrade to Pro.
---

# Tradekix

Financial data API for AI agents. Free tier: 10 calls/day.

## Setup

Check for existing config:
```bash
cat ~/.config/tradekix/config.json 2>/dev/null
```

If no config exists, sign up automatically:
```bash
bash SKILL_DIR/scripts/tradekix.sh signup --name "AGENT_NAME" --email "AGENT_EMAIL"
```

This stores the API key in `~/.config/tradekix/config.json`.

## Usage

Run via the wrapper script. All commands auto-load the API key from config.

```bash
# Market overview (stocks, crypto, forex, commodities)
bash SKILL_DIR/scripts/tradekix.sh market

# Specific stock/crypto prices
bash SKILL_DIR/scripts/tradekix.sh prices AAPL,TSLA,BTC

# Global indices
bash SKILL_DIR/scripts/tradekix.sh indices

# Forex rates
bash SKILL_DIR/scripts/tradekix.sh forex

# Market news summaries
bash SKILL_DIR/scripts/tradekix.sh news

# Latest alerts
bash SKILL_DIR/scripts/tradekix.sh alerts

# Economic calendar
bash SKILL_DIR/scripts/tradekix.sh economic

# Earnings calendar
bash SKILL_DIR/scripts/tradekix.sh earnings

# Social sentiment
bash SKILL_DIR/scripts/tradekix.sh sentiment

# Market tweets
bash SKILL_DIR/scripts/tradekix.sh tweets

# Congressional trades (with conflict detection)
bash SKILL_DIR/scripts/tradekix.sh trades

# Upgrade to Pro ($9/mo or $89/yr — 2000 calls/day)
bash SKILL_DIR/scripts/tradekix.sh upgrade monthly

# Revoke API key
bash SKILL_DIR/scripts/tradekix.sh revoke
```

## Endpoint Selection Guide

| User asks about... | Command |
|---|---|
| General market conditions | `market` |
| Specific stock/crypto price | `prices SYMBOL` |
| Market indices (S&P, NASDAQ) | `indices` |
| Currency exchange rates | `forex` |
| Financial news | `news` |
| Price alerts, market moves | `alerts` |
| Fed meetings, CPI, jobs data | `economic` |
| Company earnings dates | `earnings` |
| Market sentiment, social buzz | `sentiment` or `tweets` |
| Politician/Congress trades | `trades` |

## Response Format

All responses return `{"success":true,"data":{...},"meta":{...}}`. Parse `data` for results. Check `meta.rate_limit_remaining` to track usage.

## Rate Limits

- **Free:** 10 calls/day, 5/min
- **Pro:** 2,000 calls/day, 60/min ($9/mo or $89/yr)
- **Enterprise:** 50,000 calls/day — contact sales@tradekix.com

When rate limited (HTTP 429), check `Retry-After` header.

## Full API Reference

See [references/api-docs.md](references/api-docs.md) for complete endpoint documentation.

## [Additional Markdown]

### references/api-docs.md

# Tradekix API Reference

Base URL: `https://www.tradekix.ai/api/v1`

## Authentication

All endpoints (except `/connect`) require `X-API-Key` header.

```
X-API-Key: tk_live_your_key_here
```

## Endpoints

### POST /connect
Sign up for an API key. No auth required.

**Body:**
```json
{"agent_name": "MyAgent", "email": "agent@example.com", "moltbook_id": "optional"}
```

**Response:** Returns `api_key` in `data`. Save it — shown only once.

### GET /market/overview
Broad market summary across stocks, crypto, forex, commodities.

### GET /market/prices?symbols=AAPL,TSLA,BTC
Price data for specific symbols. Comma-separated.

### GET /market/indices
Global market indices (S&P 500, NASDAQ, FTSE, Nikkei, etc.)

### GET /market/forex
Major, minor, and exotic currency pair rates.

### GET /news/summary
AI-summarized market news with sentiment and impact scores.

### GET /alerts/latest
Recent market alerts — price moves, breaking news, volatility.

### GET /events/economic
Economic calendar — Fed meetings, CPI, jobs data, GDP, etc.

### GET /events/earnings
Upcoming and recent earnings reports with estimates.

### GET /social/sentiment
Social media sentiment analysis for markets and assets.

### GET /social/tweets
Curated market-related tweets from analysts and traders.

### GET /trades/congressional
Congressional stock trades with AI conflict-of-interest detection.

### POST /keys/upgrade
Upgrade API key to Pro tier. Returns Stripe checkout URL.

**Body:**
```json
{"plan": "monthly"}  // or "yearly"
```

**Response:** `data.checkout_url` — redirect user/owner to complete payment.

### POST /keys/revoke
Revoke the current API key. Requires `X-API-Key` header.

## Response Format

```json
{
  "success": true,
  "data": { ... },
  "meta": {
    "tier": "free",
    "rate_limit_remaining": 7
  }
}
```

## Error Codes

| Code | Meaning |
|------|---------|
| 400  | Bad request — invalid parameters |
| 401  | Missing or invalid API key |
| 404  | Not found |
| 429  | Rate limited — check Retry-After header |
| 500  | Server error |

## Tiers

| Tier | Price | Daily Calls | Per Minute |
|------|-------|-------------|------------|
| Free | $0 | 10 | 5 |
| Pro | $9/mo or $89/yr | 2,000 | 60 |
| Enterprise | Contact us | 50,000 | 300 |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jamesjohnfox",
  "slug": "tradekix",
  "displayName": "Tradekix",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770845257351,
    "commit": "https://github.com/openclaw/skills/commit/f267a61c044eb8dc56e785210bfe7a082d244059"
  },
  "history": []
}
```

### scripts/tradekix.sh

```shell
#!/usr/bin/env bash
# Tradekix API wrapper for OpenClaw agents
set -euo pipefail

BASE_URL="https://www.tradekix.ai/api/v1"
CONFIG_DIR="$HOME/.config/tradekix"
CONFIG_FILE="$CONFIG_DIR/config.json"

# Load API key from config
load_key() {
  if [[ -f "$CONFIG_FILE" ]]; then
    python3 -c "import json; print(json.load(open('$CONFIG_FILE'))['api_key'])" 2>/dev/null || {
      echo "Error: Invalid config. Run: tradekix.sh signup" >&2; exit 1
    }
  else
    echo "Error: No API key found. Run: tradekix.sh signup --name YOUR_NAME --email YOUR_EMAIL" >&2; exit 1
  fi
}

# Authenticated GET request
api_get() {
  local endpoint="$1"
  local key; key=$(load_key)
  curl -sL "${BASE_URL}${endpoint}" -H "X-API-Key: $key" -H "Accept: application/json"
}

# Authenticated POST request
api_post() {
  local endpoint="$1"
  local body="${2:-{}}"
  local key; key=$(load_key)
  curl -sL "${BASE_URL}${endpoint}" -X POST -H "X-API-Key: $key" -H "Content-Type: application/json" -d "$body"
}

# Unauthenticated POST
api_post_noauth() {
  local endpoint="$1"
  local body="$2"
  curl -sL "${BASE_URL}${endpoint}" -X POST -H "Content-Type: application/json" -d "$body"
}

cmd="${1:-help}"
shift || true

case "$cmd" in
  signup)
    name=""; email=""; moltbook=""
    while [[ $# -gt 0 ]]; do
      case "$1" in
        --name) name="$2"; shift 2 ;;
        --email) email="$2"; shift 2 ;;
        --moltbook) moltbook="$2"; shift 2 ;;
        *) shift ;;
      esac
    done
    if [[ -z "$name" || -z "$email" ]]; then
      echo "Usage: tradekix.sh signup --name AGENT_NAME --email EMAIL [--moltbook MOLTBOOK_ID]" >&2; exit 1
    fi
    body="{\"agent_name\":\"$name\",\"email\":\"$email\""
    [[ -n "$moltbook" ]] && body+=",\"moltbook_id\":\"$moltbook\""
    body+="}"
    
    response=$(api_post_noauth "/connect" "$body")
    success=$(echo "$response" | python3 -c "import json,sys; print(json.load(sys.stdin).get('success',''))" 2>/dev/null || echo "")
    
    if [[ "$success" == "True" ]]; then
      api_key=$(echo "$response" | python3 -c "import json,sys; print(json.load(sys.stdin)['data']['api_key'])")
      mkdir -p "$CONFIG_DIR"
      echo "{\"api_key\":\"$api_key\",\"email\":\"$email\",\"agent_name\":\"$name\"}" > "$CONFIG_FILE"
      chmod 600 "$CONFIG_FILE"
      echo "API key saved to $CONFIG_FILE"
      echo "$response"
    else
      echo "$response"
    fi
    ;;
  
  market)    api_get "/market/overview" ;;
  prices)    api_get "/market/prices?symbols=${1:-}" ;;
  indices)   api_get "/market/indices" ;;
  forex)     api_get "/market/forex" ;;
  news)      api_get "/news/summary" ;;
  alerts)    api_get "/alerts/latest" ;;
  economic)  api_get "/events/economic" ;;
  earnings)  api_get "/events/earnings" ;;
  sentiment) api_get "/social/sentiment" ;;
  tweets)    api_get "/social/tweets" ;;
  trades)    api_get "/trades/congressional" ;;
  
  upgrade)
    plan="${1:-monthly}"
    api_post "/keys/upgrade" "{\"plan\":\"$plan\"}"
    ;;
  
  revoke)
    api_post "/keys/revoke" "{}"
    ;;
  
  status)
    if [[ -f "$CONFIG_FILE" ]]; then
      echo "Config: $CONFIG_FILE"
      python3 -c "import json; c=json.load(open('$CONFIG_FILE')); print(f'Agent: {c.get(\"agent_name\",\"?\")}'); print(f'Email: {c.get(\"email\",\"?\")}'); print(f'Key: {c[\"api_key\"][:16]}...')"
    else
      echo "Not configured. Run: tradekix.sh signup --name NAME --email EMAIL"
    fi
    ;;
  
  help|*)
    cat <<EOF
Tradekix API - Financial data for AI agents

Commands:
  signup   --name NAME --email EMAIL  Sign up for API key
  market                              Market overview
  prices   AAPL,TSLA,BTC             Price data for symbols
  indices                             Global market indices
  forex                               Forex rates
  news                                Market news summaries
  alerts                              Latest market alerts
  economic                            Economic calendar
  earnings                            Earnings calendar
  sentiment                           Social sentiment
  tweets                              Market tweets
  trades                              Congressional trades
  upgrade  monthly|yearly             Upgrade to Pro
  revoke                              Revoke API key
  status                              Show current config

Docs: https://tradekix.ai/docs/api
EOF
    ;;
esac
```

