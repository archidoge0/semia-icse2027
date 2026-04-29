---
name: wolfram-alpha
description: Perform complex mathematical calculations, physics simulations, data analysis, and scientific queries via the Wolfram|Alpha LLM API. Use this skill when you need exact answers to quantitative questions.
metadata:
  {
    "openclaw": {
      "emoji": "🔢",
      "requires": { 
        "bins": ["python3"], 
        "pip": ["requests"],
        "env": ["WOLFRAM_APP_ID"]
      }
    }
  }
---

# Wolfram|Alpha Skill

This skill leverages the Wolfram|Alpha LLM API to provide accurate answers to scientific and mathematical questions.

## Usage

Call the script with your query as an argument:

```bash
python3 wolfram_query.py "integrate x^2 from 0 to 3"
```

## Features

- **Mathematics**: Calculus, algebra, statistics.
- **Science**: Physics, chemistry, astronomy.
- **Data**: Economic data, geographic facts, demographics.
- **Units**: Unit conversions and currency exchange.

## Configuration

Requires a `WOLFRAM_APP_ID` in the environment variables (typically set in your `.env` file).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "robert-janssen",
  "slug": "wolfram-alpha",
  "displayName": "Wolfram Alpha",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771541872420,
    "commit": "https://github.com/openclaw/skills/commit/8cba1c61bd24d7dff945e0769974822cfc73e620"
  },
  "history": []
}
```

### wolfram_query.py

```python
import os
import sys
import requests
import json

def query_wolfram(query):
    app_id = os.getenv('WOLFRAM_APP_ID')
    if not app_id:
        print("Error: WOLFRAM_APP_ID not found in environment.")
        sys.exit(1)

    url = "https://www.wolframalpha.com/api/v1/llm-api"
    params = {
        "input": query,
        "appid": app_id
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error calling Wolfram Alpha: {e}")
        if hasattr(e, 'response') and e.response is not None:
             print(f"Response: {e.response.text}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python wolfram_query.py \"your query\"")
        sys.exit(1)
    
    query_text = " ".join(sys.argv[1:])
    result = query_wolfram(query_text)
    print(result)
```

