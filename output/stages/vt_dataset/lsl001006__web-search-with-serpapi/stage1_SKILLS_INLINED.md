---
name: serpapi-search
description: "Search the web using SerpAPI with customizable engines (Google, Google AI Mode, Bing, etc.). Use when user needs web search results via SerpAPI."
metadata:
  { "openclaw": { "requires": { "python": true, "pip": ["serpapi"] }, "entrypoint": "serpapi_search.py" } }
---

# SerpAPI Search Skill

## Description
Use SerpAPI to fetch search results with support for multiple engines (Google, Google AI Mode, Bing, Yahoo, etc.). Requires a SerpAPI key.

## Parameters
- `query` (required): Search query string.
- `engine` (optional): Search engine (default: `google`). Options: `google`, `google_ai_mode`, `google_images`, `google_maps`, `youtube`

## Example Usage
```python
# Search with Google
serpapi_search(query="2026年2月24日A股市场表现", engine="google")

# Use Google AI Mode
serpapi_search(query="AI最新进展", engine="google_ai_mode")

# Use Google Image for image search
serpapi_search(query="Sunflowers", engine="google_images")
```

## Setup
1. Replace the API key in `serpapi_search.py` with your SerpAPI key.
2. Install dependencies: `pip install serpapi`

## Notes
- Results are returned as text blocks from SerpAPI response.
- API key can be set via environment variable `SERPAPI_API_KEY` for security.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lsl001006",
  "slug": "web-search-with-serpapi",
  "displayName": "WebSearch with SerpApi",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771936991581,
    "commit": "https://github.com/openclaw/skills/commit/669e29bcbe76a6506d6a0eb04f00ea1318ada716"
  },
  "history": []
}
```

### serpapi_search.py

```python
import serpapi
import os
from typing import Optional

def serpapi_search(query: str, engine: str = "google") -> Optional[str]:
    # Get API key from environment variable or use default
    api_key = os.getenv("SERPAPI_API_KEY", "")
    if not api_key:
        return "Error: SerpAPI key not found. Set SERPAPI_API_KEY environment variable."

    try:
        client = serpapi.Client(api_key=api_key)
        results = client.search(q=query, engine=engine)
        return results.get("text_blocks", "No results found.")
    except Exception as e:
        return f"Search failed: {str(e)}"

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python serpapi_search.py <query> [engine]")
        sys.exit(1)
    query = sys.argv[1]
    engine = sys.argv[2] if len(sys.argv) > 2 else "google"
    print(serpapi_search(query, engine))
```

