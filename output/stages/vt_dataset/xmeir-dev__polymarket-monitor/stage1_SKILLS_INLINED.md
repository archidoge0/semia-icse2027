---
name: polymarket-monitor
description: Monitor Polymarket prediction markets and alert when odds cross a threshold. Use when a user wants to track any Polymarket market probability, set up recurring price checks, or get notified when a market's Yes/No probability exceeds a specific percentage. Covers searching for markets by topic, fetching current odds, and setting up cron-based alerts via Slack or other channels.
---

# Polymarket Monitor

Set up ongoing monitoring for any Polymarket prediction market with threshold-based alerts.

## Workflow

### 1. Find the market(s)

Search the Gamma API for active markets matching the user's topic:

```bash
curl "https://gamma-api.polymarket.com/events?search=<topic>&limit=10&active=true"
```

Parse the response to find relevant markets. For each, note:
- `conditionId` — needed to fetch prices
- `question` — market title
- `outcomePrices` — current Yes/No probabilities (JSON string)

See `references/api.md` for full API details.

### 2. Check current odds

Use the bundled script to fetch current prices for one or more markets:

```bash
python3 scripts/check_markets.py <conditionId1> [conditionId2 ...]
```

Output: JSON with `question`, `yes_prob` (0–1 float), and `url` per market.

### 3. Report current state

Show the user the markets found and their current probabilities before setting up monitoring.

### 4. Set up the cron alert

Create a cron job that runs every N minutes (default: 30) with `sessionTarget: "isolated"` and `payload.kind: "agentTurn"`. The agent task should:

1. Fetch each market via `web_fetch` using the Gamma API (conditionId endpoint)
2. Parse `outcomePrices[0]` as the Yes probability
3. If any market exceeds the threshold: send a Slack DM alert via the `message` tool (channel=slack, target=<user_id>)
4. If none exceed threshold: do nothing (no output)

Use `delivery.mode: "none"` to suppress default cron delivery — the agent handles its own alerting.

**Template cron task message:**

```
Check these Polymarket markets. For each, fetch:
  https://clob.polymarket.com/markets/<conditionId>
Parse tokens array: find outcome=="Yes" and use its price as probability (0–1).
If any exceeds <threshold> (e.g. 0.70):
  Send Slack DM to <user_slack_id> with: market question, current %, and Polymarket URL.
If none exceed threshold, do nothing.

Markets:
- <question>: https://clob.polymarket.com/markets/<conditionId> | https://polymarket.com/event/<slug>
```

### 5. Confirm setup

Tell the user:
- Which markets are being monitored
- Current odds for each
- Alert threshold and check frequency
- How to cancel (cron job ID + `cron remove <id>`)

## Notes

- Polymarket has no "today" daily markets — use the nearest deadline market for short-term signals
- `outcomePrices` is always `["yes", "no"]` — first value is Yes
- Closed markets return prices of 0 or 1; skip them
- No API key needed

## [Additional Markdown]

### references/api.md

# Polymarket API Reference

## Search for markets

```
GET https://gamma-api.polymarket.com/events?search=<query>&limit=10&active=true
```

Response: array of event objects. Each event has a `markets` array. Relevant fields per market:
- `question` — market title
- `conditionId` — unique ID used to fetch prices
- `outcomePrices` — JSON string: `["<yes_prob>", "<no_prob>"]` (decimals, e.g. `"0.68"`)
- `slug` — URL slug
- `active` / `closed` — filter to open markets only

## Fetch a specific market by conditionId (use this for price checks)

```
GET https://clob.polymarket.com/markets/<conditionId>
```

Returns a single market object. Key fields:
- `question` — market title
- `tokens` — array of `{outcome, price, token_id}`. Find `outcome == "Yes"` for Yes probability.
- `active`, `closed` — market state
- `market_slug` — use to build URL: `https://polymarket.com/event/<market_slug>`

Note: The Gamma API (`gamma-api.polymarket.com/markets?conditionId=`) does NOT filter reliably by conditionId. Always use the CLOB API for individual market lookups.

## Market URL

```
https://polymarket.com/event/<event-slug>
```

The event slug comes from the event object, not the market. If you only have the market slug, use:
```
https://polymarket.com/event/<market-slug>
```

## Notes

- `outcomePrices` is always `["yes_price", "no_price"]` — first value is Yes
- Prices are decimals 0–1 (0.68 = 68%)
- Closed/resolved markets still return data with fixed prices (0 or 1)
- No API key required for read-only access


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xmeir-dev",
  "slug": "polymarket-monitor",
  "displayName": "Polymarket Monitor",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771848475768,
    "commit": "https://github.com/openclaw/skills/commit/6ad54abf63362d1a9034900dbe86163c78d7967b"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771512927047,
      "commit": "https://github.com/openclaw/skills/commit/f91b8e00b80740eb99e08c27c0183edd64d74ec4"
    }
  ]
}
```

### scripts/check_markets.py

```python
#!/usr/bin/env python3
"""
Fetch current Yes probabilities for Polymarket markets by conditionId.
Uses the CLOB API: https://clob.polymarket.com/markets/<conditionId>

Usage: python3 check_markets.py <conditionId1> [conditionId2 ...]
Output: JSON array of {conditionId, question, yes_prob, no_prob, url}
"""
import sys, json, urllib.request, re

CLOB_BASE = "https://clob.polymarket.com/markets/"
MARKET_URL = "https://polymarket.com/event/"
CONDITIONID_RE = re.compile(r'^[0-9a-fA-F]{64}$')

results = []
for cid in sys.argv[1:]:
    if not CONDITIONID_RE.match(cid):
        results.append({"conditionId": cid, "error": "invalid conditionId format"})
        continue
    url = CLOB_BASE + cid
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "polymarket-monitor-skill/1.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            m = json.loads(r.read())
        tokens = m.get("tokens", [])
        yes_price = next((t["price"] for t in tokens if t["outcome"] == "Yes"), None)
        no_price = next((t["price"] for t in tokens if t["outcome"] == "No"), None)
        results.append({
            "conditionId": cid,
            "question": m.get("question", ""),
            "yes_prob": yes_price,
            "no_prob": no_price,
            "url": MARKET_URL + m.get("market_slug", cid),
            "active": m.get("active", True),
            "closed": m.get("closed", False),
        })
    except Exception as e:
        results.append({"conditionId": cid, "error": str(e)})

print(json.dumps(results, indent=2))
```

