---
name: baidu-baike-data
description: The Baidu Baike Component is a knowledge service tool designed to query authoritative encyclopedia explanations for various nouns. Its core function is given a specific "noun" (object, person, location, concept, event, etc.) provided by the user, it returns a standardized, detailed entry explanation sourced from Baidu Baike.
homepage: https://baike.baidu.com/
metadata: { "openclaw": { "emoji": "📖", "requires": { "bins": ["python3"] ,"env":["BAIDU_API_KEY"]},"primaryEnv":"BAIDU_API_KEY" } }
---

# Baidu Baike

Query encyclopedia entries from Baidu Baike.

## Two Usage Scenarios

### Scenario 1: Direct Search
Get default matching entry for a keyword.
```bash
python3 scripts/baidu_baike.py --search_type=lemmaTitle --search_key="keyword"
```

### Scenario 2: Homonym Resolution
When term has multiple entries, list them and select by ID.
```bash
# List entries with same name
python3 scripts/baidu_baike.py --search_type=lemmaList --search_key="keyword" --top_k=5

# Get specific entry by ID
python3 scripts/baidu_baike.py --search_type=lemmaId --search_key="entry_id"
```

## API
- LemmaList: List entries with same title
- LemmaContent: Get entry details by title or ID

## Setup
```bash
export BAIDU_API_KEY="your_api_key"
```

## Workflow
1. Extract noun from query
2. For ambiguous terms, call LemmaList first
3. User selects entry from list
4. Call LemmaContent with selected ID
5. Return structured data

## [Additional Markdown]

### README.md

# Baidu Baike Skill

Query Baidu Baike encyclopedia entries from OpenClaw.

## Purpose

This skill enables two main scenarios:

1. **Direct search by keyword** - Get the default matching entry for a term
2. **Homonym resolution** - When multiple entries share the same name, list them and let user select specific one

## Quick Start

```bash
export BAIDU_API_KEY="your_api_key"

# Scenario 1: Direct search
python3 scripts/baidu_baike.py --search_type=lemmaTitle --search_key="Andy Lau"

# Scenario 2: List homonyms
python3 scripts/baidu_baike.py --search_type=lemmaList --search_key="Liu Dehua" --top_k=5

# Then query specific entry by ID
python3 scripts/baidu_baike.py --search_type=lemmaId --search_key="114923"
```

## API

- `LemmaList`: List entries with same title (for homonym resolution)
- `LemmaContent`: Get detailed entry content by title or ID

## Workflow for OpenClaw Agent

1. Extract noun from user query
2. If term likely has homonyms (common names, ambiguous terms), call `LemmaList` first
3. Show user the list with IDs and descriptions
4. User selects entry ID (or agent uses default entry)
5. Call `LemmaContent` with selected ID
6. Return structured entry data to user

## Response Format

Returns JSON with:
- `lemma_id`: Entry ID
- `lemma_title`: Entry title
- `lemma_desc`: Short description
- `url`: Baike page URL
- `abstract_plain`: Plain text summary
- `card`: Information cards (attributes)
- `albums`: Image albums
- `pic_url`: Main image URL


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ide-rea",
  "slug": "baidu-baike-data",
  "displayName": "baidu baike search",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770955934667,
    "commit": "https://github.com/openclaw/skills/commit/8ad0bee32dce24e610a4d0a6743788b36bdecf10"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770632549062,
      "commit": "https://github.com/openclaw/skills/commit/8b69db62948fa347c37c0688fcd6edfd028df3de"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770608939510,
      "commit": "https://github.com/openclaw/skills/commit/651250b5d7319ae0214e06226f96f009af99a5de"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770567436797,
      "commit": "https://github.com/openclaw/skills/commit/bb17771051441c9f6f5e88d707b634e8e3b1514d"
    }
  ]
}
```

### scripts/baidu_baike.py

```python
#!/usr/bin/env python3
"""
Baidu Baike Query Script
Query encyclopedia entries from Baidu Baike.
"""

import os
import sys
import requests
import json
import argparse
from typing import Dict, Any, List


class BaiduBaikeClient:
    """Baidu Baike API Client"""
    
    BASE_URL = "https://appbuilder.baidu.com/v2/baike"
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "X-Appbuilder-From": "openclaw",
        }
    
    def get_lemma_content(self, search_type: str, search_key: str) -> Dict[str, Any]:
        """Get detailed entry content by title or ID."""
        url = f"{self.BASE_URL}/lemma/get_content"
        params = {"search_type": search_type, "search_key": search_key}
        
        response = requests.get(url, params=params, headers=self.headers, timeout=30)
        response.raise_for_status()
        result = response.json()
        
        self._check_error(result)
        
        if "result" in result:
            # Remove large fields to reduce output size
            exclude_keys = {"summary", "abstract_html", "abstract_structured", 
                           "square_pic_url_wap", "videos", "relations", "star_map"}
            return {k: v for k, v in result["result"].items() 
                    if k not in exclude_keys and v is not None}
        return {}
    
    def get_lemma_list(self, lemma_title: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """List entries with same title (for homonym resolution)."""
        url = f"{self.BASE_URL}/lemma/get_list_by_title"
        params = {"lemma_title": lemma_title, "top_k": top_k}
        
        response = requests.get(url, params=params, headers=self.headers, timeout=30)
        response.raise_for_status()
        result = response.json()
        
        self._check_error(result)
        return result.get("result", [])
    
    def _check_error(self, result: Dict[str, Any]) -> None:
        if "errno" in result and result["errno"] != 0:
            errmsg = result.get("errmsg", "Unknown error")
            raise RuntimeError(f"API error: {errmsg} (code: {result['errno']})")


def main():
    parser = argparse.ArgumentParser(description="Query Baidu Baike entries")
    parser.add_argument(
        "--search_type", "-st", 
        required=True,
        choices=["lemmaTitle", "lemmaId", "lemmaList"],
        help="Search type: lemmaTitle, lemmaId, or lemmaList"
    )
    parser.add_argument(
        "--search_key", "-sk", 
        required=True, 
        help="Search keyword (entry title or ID)"
    )
    parser.add_argument(
        "--top_k", "-tk", 
        type=int, 
        default=5, 
        help="Max results for lemmaList (default: 5)"
    )
    
    args = parser.parse_args()
    
    api_key = os.getenv("BAIDU_API_KEY")
    if not api_key:
        print("Error: BAIDU_API_KEY environment variable not set", file=sys.stderr)
        sys.exit(1)
    
    try:
        client = BaiduBaikeClient(api_key)
        
        if args.search_type == "lemmaList":
            results = client.get_lemma_list(args.search_key, args.top_k)
        else:
            results = client.get_lemma_content(args.search_type, args.search_key)
        
        print(json.dumps(results, ensure_ascii=False, indent=2))
        
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}", file=sys.stderr)
        sys.exit(1)
    except RuntimeError as e:
        print(f"API error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

