---
name: apewisdom
description: Scan Reddit for trending stocks and sentiment spikes using the ApeWisdom API (free). Use this to find "meme stocks", retail momentum, and sentiment shifts on r/wallstreetbets.
---

# ApeWisdom Reddit Scanner

Scan Reddit (r/wallstreetbets, r/stocks, etc.) for trending tickers and sentiment spikes.

## Usage

This skill uses a Python script to fetch live data from ApeWisdom.

### Basic Scan (Top Mentions)
Get the top 20 most discussed stocks right now.

```bash
skills/apewisdom/scripts/scan_reddit.py
```

### Find Spikes (Momentum)
Find stocks with the biggest **24h increase** in mentions (ignoring low volume noise). This is the best way to find "breaking" meme stocks like $SNDK.

```bash
skills/apewisdom/scripts/scan_reddit.py --sort spike
```

### Specific Subreddits
Filter by specific communities.

```bash
# WallStreetBets only
skills/apewisdom/scripts/scan_reddit.py --filter wallstreetbets

# SPACs
skills/apewisdom/scripts/scan_reddit.py --filter SPACs

# Crypto
skills/apewisdom/scripts/scan_reddit.py --filter all-crypto
```

## Output Fields

- `ticker`: Stock symbol
- `mentions`: Mentions in the last 24h
- `mentions_24h_ago`: Mentions in the previous 24h period
- `change_pct`: Percentage increase/decrease in chatter
- `upvotes`: Total upvotes on posts mentioning the ticker

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "stuhorsman",
  "slug": "apewisdom",
  "displayName": "ApeWisdom Reddit Scanner",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769729941420,
    "commit": "https://github.com/clawdbot/skills/commit/04d49676e69b14232306a488f09fd6d2b24256d8"
  },
  "history": []
}
```

### scripts/scan_reddit.py

```python
#!/usr/bin/env python3
import requests
import json
import argparse
import sys

BASE_URL = "https://apewisdom.io/api/v1.0/filter"

def get_trending(filter_name="all-stocks", limit=20):
    url = f"{BASE_URL}/{filter_name}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return data.get("results", [])[:limit]
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}", file=sys.stderr)
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Scan Reddit sentiment via ApeWisdom")
    parser.add_argument("--filter", default="all-stocks", choices=["all-stocks", "wallstreetbets", "all-crypto", "SPACs"], help="Subreddit filter")
    parser.add_argument("--limit", type=int, default=20, help="Number of results to return")
    parser.add_argument("--sort", choices=["mentions", "spike"], default="mentions", help="Sort by raw mentions or 24h spike")
    args = parser.parse_args()

    results = get_trending(args.filter, 100) # Fetch more to sort properly

    # Process data types
    cleaned_results = []
    for r in results:
        try:
            item = {
                "rank": int(r.get("rank", 0)),
                "ticker": r.get("ticker"),
                "name": r.get("name"),
                "mentions": int(r.get("mentions", 0)),
                "upvotes": int(r.get("upvotes", 0)),
                "mentions_24h_ago": int(r.get("mentions_24h_ago", 0)),
            }
            # Calculate % change
            if item["mentions_24h_ago"] > 0:
                item["change_pct"] = ((item["mentions"] - item["mentions_24h_ago"]) / item["mentions_24h_ago"]) * 100
            else:
                item["change_pct"] = 100.0 if item["mentions"] > 0 else 0.0
            
            cleaned_results.append(item)
        except ValueError:
            continue

    # Sort
    if args.sort == "spike":
        # Sort by % change, but filter out low volume noise (must have >10 mentions)
        cleaned_results = [r for r in cleaned_results if r["mentions"] > 10]
        cleaned_results.sort(key=lambda x: x["change_pct"], reverse=True)
    else:
        # Default API sort is usually rank/mentions, but ensure it
        cleaned_results.sort(key=lambda x: x["mentions"], reverse=True)

    # Output JSON
    print(json.dumps(cleaned_results[:args.limit], indent=2))

if __name__ == "__main__":
    main()
```

