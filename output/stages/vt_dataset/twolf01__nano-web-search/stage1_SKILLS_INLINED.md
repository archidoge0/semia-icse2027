---
name: nano-web-search
description: AI-powered web search via NanoGPT API with multiple providers (linkup, tavily, exa, kagi, perplexity, valyu, brave). Supports searchResults, sourcedAnswer, and structured output formats.
homepage: https://nano-gpt.com
metadata: {"clawdbot":{"requires":{"bins":["python3","curl"],"packages":["requests"],"env":["NANOGPT_API_KEY"]},"primaryEnv":"NANOGPT_API_KEY"}}
---

# NanoGPT Web Search

AI-powered web search via NanoGPT API with multiple providers.

## Requirements

- `python3` - For payload building and output formatting
- `curl` - For HTTP requests
- `requests` Python package - For Python API usage

## Setup

Install the requests package:

```bash
pip install requests
```

Set your NanoGPT API key as an environment variable:

```bash
export NANOGPT_API_KEY="sk-nano-your-key-here"
```

Get your API key from [nano-gpt.com](https://nano-gpt.com).

## Usage

```bash
# Basic search
./search.sh "your query"

# With specific provider
./search.sh "AI trends 2025" --provider tavily

# Deep search
./search.sh "quantum computing" --depth deep

# Search with date filter
./search.sh "climate news" --from-date 2025-01-01 --to-date 2025-02-18

# Sourced answer (synthesized response with citations)
./search.sh "what is RAG" --output-type sourcedAnswer

# JSON output (for scripting)
./search.sh "python tutorials" --json
```

## Providers

- `linkup` (default) - $0.006 standard, $0.06 deep
- `tavily` - $0.008 standard, $0.016 deep
- `exa` - $0.005 base + per-page
- `kagi` - $0.002 web/news, $0.025 search
- `perplexity` - $0.005 flat
- `valyu` - ~$0.0015/result
- `brave` - $0.005 flat

## Options

- `--provider` - Search provider (default: linkup)
- `--depth` - Search depth: standard or deep
- `--output-type` - Output format: searchResults, sourcedAnswer, structured
- `--from-date` - Start date filter (YYYY-MM-DD)
- `--to-date` - End date filter (YYYY-MM-DD)
- `--include-domains` - Comma-separated domains to include
- `--exclude-domains` - Comma-separated domains to exclude
- `--max-results` - Max results (provider-specific)
- `--json` - Output raw JSON

## Python API

```python
from search import NanoWebSearch

# Pass API key explicitly (recommended)
search = NanoWebSearch(api_key="sk-nano-your-key")

# Or use NANOGPT_API_KEY environment variable
search = NanoWebSearch()

results = search.search("AI trends", provider="tavily", depth="deep")
for r in results['data']:
    print(f"{r['title']}: {r['url']}")
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "twolf01",
  "slug": "nano-web-search",
  "displayName": "NanoGPT Web Search",
  "latest": {
    "version": "1.2.3",
    "publishedAt": 1771792881619,
    "commit": "https://github.com/openclaw/skills/commit/b93f0cd6f186f7580a7babfbacc4893e85cfc908"
  },
  "history": []
}
```

### build_payload.py

```python
#!/usr/bin/env python3
"""Build JSON payload for search.sh with proper escaping."""

import argparse
import json
import sys


def main():
    parser = argparse.ArgumentParser(description='Build search payload')
    parser.add_argument('--query', required=True)
    parser.add_argument('--provider', default='linkup')
    parser.add_argument('--depth', default='standard')
    parser.add_argument('--output-type', dest='output_type', default='searchResults')
    parser.add_argument('--from-date', dest='from_date')
    parser.add_argument('--to-date', dest='to_date')
    parser.add_argument('--include-domains', dest='include_domains')
    parser.add_argument('--exclude-domains', dest='exclude_domains')
    parser.add_argument('--max-results', dest='max_results', type=int)
    
    args = parser.parse_args()
    
    payload = {
        "query": args.query,
        "provider": args.provider,
        "depth": args.depth,
        "outputType": args.output_type,
    }
    
    if args.from_date:
        payload["fromDate"] = args.from_date
    if args.to_date:
        payload["toDate"] = args.to_date
    if args.include_domains:
        payload["includeDomains"] = [d.strip() for d in args.include_domains.split(',')]
    if args.exclude_domains:
        payload["excludeDomains"] = [d.strip() for d in args.exclude_domains.split(',')]
    if args.max_results:
        payload["maxResults"] = args.max_results
    
    # json.dumps properly escapes all special characters
    print(json.dumps(payload))


if __name__ == "__main__":
    main()
```

### format_output.py

```python
#!/usr/bin/env python3
"""Format NanoGPT web search output."""

import sys
import json


def format_output(data):
    """Format search results for display."""
    if "error" in data:
        print(f"Error: {data['error']}")
        sys.exit(1)
    
    metadata = data.get("metadata", {})
    print(f"\n🔍 Query: {metadata.get('query', 'N/A')}")
    print(f"📡 Provider: {metadata.get('provider', 'N/A')} ({metadata.get('depth', 'standard')})")
    print(f"💰 Cost: ${metadata.get('cost', 0)}")
    print("-" * 60)
    
    output_type = metadata.get("outputType", "searchResults")
    
    if output_type == "searchResults":
        results = data.get("data", [])
        for i, r in enumerate(results, 1):
            if r.get("type") == "text":
                print(f"\n{i}. {r.get('title', 'No title')}")
                print(f"   🔗 {r.get('url', '')}")
                snippet = r.get("snippet", "")
                if snippet:
                    print(f"   📝 {snippet[:200]}{'...' if len(snippet) > 200 else ''}")
            elif r.get("type") == "image":
                print(f"\n{i}. 🖼️ {r.get('title', 'Image')}")
                print(f"   🔗 {r.get('imageUrl', r.get('url', ''))}")
    
    elif output_type == "sourcedAnswer":
        answer_data = data.get("data", {})
        print(f"\n{answer_data.get('answer', 'No answer')}\n")
        sources = answer_data.get("sources", [])
        if sources:
            print("📚 Sources:")
            for s in sources:
                print(f"   • {s.get('name', 'Unknown')}: {s.get('url', '')}")


if __name__ == "__main__":
    try:
        data = json.load(sys.stdin)
        format_output(data)
    except json.JSONDecodeError:
        print("Error: Invalid JSON response")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
```

### search.py

```python
#!/usr/bin/env python3
"""NanoGPT Web Search API wrapper."""

import os
import json
import requests
from typing import Optional, List, Dict, Any


class NanoWebSearch:
    """NanoGPT Web Search API client."""
    
    API_URL = "https://nano-gpt.com/api/web"
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the search client.
        
        Args:
            api_key: NanoGPT API key. If not provided, reads from NANOGPT_API_KEY env var.
        
        Raises:
            ValueError: If no API key is provided or found in environment.
        """
        self.api_key = api_key or os.environ.get("NANOGPT_API_KEY")
        if not self.api_key:
            raise ValueError(
                "No API key provided. Set NANOGPT_API_KEY environment variable "
                "or pass api_key parameter. Get your key at https://nano-gpt.com"
            )
    
    def search(
        self,
        query: str,
        provider: str = "linkup",
        depth: str = "standard",
        output_type: str = "searchResults",
        from_date: Optional[str] = None,
        to_date: Optional[str] = None,
        include_domains: Optional[List[str]] = None,
        exclude_domains: Optional[List[str]] = None,
        max_results: Optional[int] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """Perform a web search.
        
        Args:
            query: Search query
            provider: Search provider (linkup, tavily, exa, kagi, perplexity, valyu, brave)
            depth: Search depth (standard or deep)
            output_type: Output format (searchResults, sourcedAnswer, structured)
            from_date: Start date filter (YYYY-MM-DD)
            to_date: End date filter (YYYY-MM-DD)
            include_domains: Domains to search exclusively
            exclude_domains: Domains to exclude
            max_results: Maximum number of results
            **kwargs: Additional provider-specific options
            
        Returns:
            Search results as dict with 'data' and 'metadata' keys
        """
        payload = {
            "query": query,
            "provider": provider,
            "depth": depth,
            "outputType": output_type,
        }
        
        if from_date:
            payload["fromDate"] = from_date
        if to_date:
            payload["toDate"] = to_date
        if include_domains:
            payload["includeDomains"] = include_domains
        if exclude_domains:
            payload["excludeDomains"] = exclude_domains
        if max_results:
            payload["maxResults"] = max_results
        
        # Add any additional provider-specific options
        payload.update(kwargs)
        
        headers = {
            "Content-Type": "application/json",
            "x-api-key": self.api_key,
        }
        
        response = requests.post(self.API_URL, headers=headers, json=payload)
        response.raise_for_status()
        
        return response.json()
    
    def search_results(self, query: str, **kwargs) -> List[Dict[str, Any]]:
        """Search and return just the results list.
        
        Args:
            query: Search query
            **kwargs: Additional search options
            
        Returns:
            List of search result items
        """
        result = self.search(query, output_type="searchResults", **kwargs)
        return result.get("data", [])
    
    def sourced_answer(self, query: str, **kwargs) -> Dict[str, Any]:
        """Search and return a sourced answer.
        
        Args:
            query: Search query
            **kwargs: Additional search options
            
        Returns:
            Dict with 'answer' and 'sources' keys
        """
        result = self.search(query, output_type="sourcedAnswer", **kwargs)
        return result.get("data", {})
    
    def structured_search(
        self,
        query: str,
        schema: Dict[str, Any],
        **kwargs
    ) -> Dict[str, Any]:
        """Search and return structured data matching a schema.
        
        Args:
            query: Search query
            schema: JSON schema for the output
            **kwargs: Additional search options
            
        Returns:
            Structured data matching the schema
        """
        result = self.search(
            query,
            output_type="structured",
            structuredOutputSchema=json.dumps(schema),
            **kwargs
        )
        return result.get("data", {})


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python search.py <query> [--provider PROVIDER] [--depth DEPTH]")
        print("\nSet NANOGPT_API_KEY environment variable before using.")
        sys.exit(1)
    
    # Simple CLI
    search = NanoWebSearch()
    
    # Parse args
    query_parts = []
    kwargs = {}
    
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        if arg.startswith("--"):
            key = arg[2:].replace("-", "_")
            if i + 1 < len(sys.argv):
                kwargs[key] = sys.argv[i + 1]
                i += 2
                continue
        query_parts.append(arg)
        i += 1
    
    query = " ".join(query_parts)
    
    # Perform search
    try:
        result = search.search(query, **kwargs)
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
```

### search.sh

```shell
#!/bin/bash
# NanoGPT Web Search CLI

set -e

# API endpoint
API_URL="https://nano-gpt.com/api/web"

# Default values
QUERY=""
PROVIDER="linkup"
DEPTH="standard"
OUTPUT_TYPE="searchResults"
FROM_DATE=""
TO_DATE=""
INCLUDE_DOMAINS=""
EXCLUDE_DOMAINS=""
MAX_RESULTS=""
JSON_OUTPUT=false

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        --depth)
            DEPTH="$2"
            shift 2
            ;;
        --output-type)
            OUTPUT_TYPE="$2"
            shift 2
            ;;
        --from-date)
            FROM_DATE="$2"
            shift 2
            ;;
        --to-date)
            TO_DATE="$2"
            shift 2
            ;;
        --include-domains)
            INCLUDE_DOMAINS="$2"
            shift 2
            ;;
        --exclude-domains)
            EXCLUDE_DOMAINS="$2"
            shift 2
            ;;
        --max-results)
            MAX_RESULTS="$2"
            shift 2
            ;;
        --json)
            JSON_OUTPUT=true
            shift
            ;;
        -*)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
        *)
            if [ -z "$QUERY" ]; then
                QUERY="$1"
            fi
            shift
            ;;
    esac
done

if [ -z "$QUERY" ]; then
    echo "Usage: search.sh <query> [options]" >&2
    echo "Options:" >&2
    echo "  --provider PROVIDER       Search provider (default: linkup)" >&2
    echo "  --depth DEPTH             Search depth: standard or deep" >&2
    echo "  --output-type TYPE        Output format: searchResults, sourcedAnswer" >&2
    echo "  --from-date DATE          Start date (YYYY-MM-DD)" >&2
    echo "  --to-date DATE            End date (YYYY-MM-DD)" >&2
    echo "  --include-domains DOMAINS Comma-separated domains to include" >&2
    echo "  --exclude-domains DOMAINS Comma-separated domains to exclude" >&2
    echo "  --max-results N           Max results" >&2
    echo "  --json                    Output raw JSON" >&2
    echo "" >&2
    echo "Set NANOGPT_API_KEY environment variable before using." >&2
    exit 1
fi

# Check for API key
if [ -z "$NANOGPT_API_KEY" ]; then
    echo "Error: NANOGPT_API_KEY environment variable not set." >&2
    echo "Get your API key at https://nano-gpt.com" >&2
    exit 1
fi

# Build JSON payload safely using Python to escape all values
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

JSON_PAYLOAD=$(python3 "$SCRIPT_DIR/build_payload.py" \
    --query "$QUERY" \
    --provider "$PROVIDER" \
    --depth "$DEPTH" \
    --output-type "$OUTPUT_TYPE" \
    ${FROM_DATE:+--from-date "$FROM_DATE"} \
    ${TO_DATE:+--to-date "$TO_DATE"} \
    ${INCLUDE_DOMAINS:+--include-domains "$INCLUDE_DOMAINS"} \
    ${EXCLUDE_DOMAINS:+--exclude-domains "$EXCLUDE_DOMAINS"} \
    ${MAX_RESULTS:+--max-results "$MAX_RESULTS"})

# Make request
RESPONSE=$(curl -s -X POST "$API_URL" \
    -H "Content-Type: application/json" \
    -H "x-api-key: $NANOGPT_API_KEY" \
    -d "$JSON_PAYLOAD")

# Output
if [ "$JSON_OUTPUT" = true ]; then
    echo "$RESPONSE"
else
    echo "$RESPONSE" | python3 "$SCRIPT_DIR/format_output.py"
fi
```

