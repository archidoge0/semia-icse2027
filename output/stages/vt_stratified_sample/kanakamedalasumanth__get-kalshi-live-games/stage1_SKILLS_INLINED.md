# Skill: Get Kalshi Live Games

## Purpose
Fetch currently live Kalshi sports markets using the browser.

## Tool Policy
- MUST use the browser tool
- MUST NOT use web_search or web_fetch for live market data

## Steps
1. Start browser if not running.
2. Open https://kalshi.com
3. Navigate to live sports markets.
4. Extract up to 5 currently running games.
5. Return only:
   - Game name
   - Probability


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kanakamedalasumanth",
  "slug": "get-kalshi-live-games",
  "displayName": "Get Kalshi Live Games",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771370569706,
    "commit": "https://github.com/openclaw/skills/commit/5a05019355ff143306685e064018f6f97fc4a7bf"
  },
  "history": []
}
```

