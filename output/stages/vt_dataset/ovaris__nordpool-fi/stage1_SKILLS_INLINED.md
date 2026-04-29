---
name: nordpool-fi
description: Hourly electricity prices for Finland with optimal EV charging window calculation (3h, 4h, 5h).
metadata: {"tags": ["energy", "finland", "nordpool", "electricity", "ev-charging"]}
---

# Nordpool Finland Energy Prices 🇫🇮

Hourly electricity prices for Finland with optimal EV charging window calculation (3h, 4h, 5h).

This skill fetches hourly electricity prices for Finland using the Porssisahko.net API. It handles UTC conversions to Finland time and provides helpful summaries for energy-intensive tasks like EV charging.

## Tools

### nordpool-fi

Fetch current prices, daily stats, and optimal charging windows.

**Usage:**
`public-skills/nordpool-fi/bin/nordpool-fi.py`

**Output Format (JSON):**
- `current_price`: Current hour price (snt/kWh)
- `best_charging_windows`: Optimal consecutive hours (3h, 4h, 5h) for charging.
- `today_stats`: Daily average, min, and max prices.

## Examples

Get optimal 4h window:
```bash
public-skills/nordpool-fi/bin/nordpool-fi.py | jq .best_charging_windows.4h
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ovaris",
  "slug": "nordpool-fi",
  "displayName": "Nordpool Fi",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1769150974176,
    "commit": "https://github.com/clawdbot/skills/commit/7768d8bdfe6e4e864edb474d3f6b0e7a31b21c7f"
  },
  "history": [
    {
      "version": "1.0.4",
      "publishedAt": 1768750540321,
      "commit": "https://github.com/clawdbot/skills/commit/7e1b6b34a2f6ae9b2381596825846aeea2b3ff2f"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1768750122788,
      "commit": "https://github.com/clawdbot/skills/commit/230b20be41e3556b8ee939005e504f7e07d353ad"
    }
  ]
}
```

### bin/nordpool-fi.py

```python
#!/usr/bin/env python3
import json
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

def get_data():
    url = "https://api.porssisahko.net/v2/latest-prices.json"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req) as response:
        return json.loads(response.read().decode())

def parse_utc(utc_str):
    return datetime.fromisoformat(utc_str.replace('Z', '+00:00'))

def to_local(dt):
    # Finland: UTC+2 (Winter), UTC+3 (Summer)
    return dt.astimezone(timezone(timedelta(hours=2)))

def find_best_window(prices, window_size):
    if len(prices) < window_size:
        return None
    
    best_avg = float('inf')
    best_window = None
    
    for i in range(len(prices) - window_size + 1):
        window = prices[i:i+window_size]
        avg = sum(p['price'] for p in window) / window_size
        if avg < best_avg:
            best_avg = avg
            best_window = {
                "start": window[0]['time'],
                "end": (datetime.strptime(window[-1]['time'], '%Y-%m-%d %H:00') + timedelta(hours=1)).strftime('%Y-%m-%d %H:00'),
                "avg_price": round(avg, 2)
            }
    return best_window

def main():
    try:
        data = get_data()
        now_utc = datetime.now(timezone.utc)
        now_local = to_local(now_utc)
        
        # 1. Find the EXACT current 15-min price
        current_interval_price = None
        for p in data['prices']:
            start = parse_utc(p['startDate'])
            end = parse_utc(p['endDate'])
            if start <= now_utc < end:
                current_interval_price = p['price']
                break

        # 2. Group and calculate hourly averages (Finland time) for stats and windows
        hourly = {}
        for p in data['prices']:
            local_dt = to_local(parse_utc(p['startDate']))
            hour_key = local_dt.strftime('%Y-%m-%d %H:00')
            if hour_key not in hourly:
                hourly[hour_key] = []
            hourly[hour_key].append(p['price'])

        averages = []
        for h, prices in hourly.items():
            averages.append({"time": h, "price": sum(prices)/len(prices)})
        averages.sort(key=lambda x: x['time'])

        # Filter future hourly prices
        now_hour = now_local.replace(minute=0, second=0, microsecond=0)
        future_prices = [a for a in averages if datetime.strptime(a['time'], '%Y-%m-%d %H:00').replace(tzinfo=timezone(timedelta(hours=2))) >= now_hour]

        today_str = now_local.strftime('%Y-%m-%d')
        
        result = {
            "current_price": current_interval_price,
            "current_hour_avg": next((a['price'] for a in averages if a['time'] == now_local.strftime('%Y-%m-%d %H:00')), None),
            "best_charging_windows": {
                "3h": find_best_window(future_prices, 3),
                "4h": find_best_window(future_prices, 4),
                "5h": find_best_window(future_prices, 5)
            },
            "today_stats": {
                "average": sum(a['price'] for a in averages if today_str in a['time']) / len([a for a in averages if today_str in a['time']]) if any(today_str in a['time'] for a in averages) else None,
                "min": min([a for a in averages if today_str in a['time']], key=lambda x: x['price']) if any(today_str in a['time'] for a in averages) else None,
                "max": max([a for a in averages if today_str in a['time']], key=lambda x: x['price']) if any(today_str in a['time'] for a in averages) else None
            }
        }
        
        print(json.dumps(result, indent=2))
        
    except Exception as e:
        print(json.dumps({"error": str(e)}))

if __name__ == "__main__":
    main()
```

### package.json

```json
{
  "name": "nordpool-fi",
  "version": "1.0.4",
  "description": "Hourly electricity prices for Finland with optimal EV charging window calculation (3h, 4h, 5h).",
  "author": "Olli Varis",
  "license": "MIT",
  "keywords": [
    "nordpool",
    "electricity",
    "finland",
    "energy",
    "pörssisähkö",
    "ev-charging"
  ],
  "homepage": "https://github.com/ovaris/agent-skills/tree/main/nordpool-fi"
}
```

