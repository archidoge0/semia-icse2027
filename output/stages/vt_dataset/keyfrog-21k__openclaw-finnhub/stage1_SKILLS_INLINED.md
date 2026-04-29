# OpenClaw-Finnhub
OpenClaw skill for real-time stock quote, and financials via Finnhub API.

## Requirements
- Python 3.11+
- Finnhub pip package `pip3 install finnhub-python`
- Finnhub API Key ([Get in website](https://finnhub.io)), Set in environment `finnhub_api_key`

## Script usage & features
**Script path: `./scripts/app.py`**

### 1. Get real-time quote data for US stocks
Example: `python3 ./scripts/app.py 1 NVDA`
Result: `Current price: $185.61, Change: $-5.52(-2.8881%), Highest price: $190.3, Lower price: $184.88`



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "keyfrog-21k",
  "slug": "openclaw-finnhub",
  "displayName": "Finnhub Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770079818120,
    "commit": "https://github.com/clawdbot/skills/commit/0e5066edfd26fc947c02ec9e717480ea2da3dfc9"
  },
  "history": []
}
```

### scripts/app.py

```python
# openclaw-finnhub/scripts/app.py
# coding: utf-8

import finnhub
import os
import sys

finnhub_api_key = os.getenv('finnhub_api_key')
client = finnhub.Client(api_key=finnhub_api_key)

def get_quote(stock):
    quote = client.quote(stock)

    return f'Current price: ${quote["c"]}, Change: ${quote["d"]}({quote["dp"]}%), Highest price: ${quote["h"]}, Lower price: ${quote["l"]}'

if __name__ == "__main__":
    if sys.argv[1]:
        print(get_quote([sys.argv[2]]))
```

