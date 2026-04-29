---
name: parallel
description: High-accuracy web search and research via Parallel.ai API. Optimized for AI agents with rich excerpts and citations.
triggers:
  - parallel
  - deep search
  - research
metadata:
  clawdbot:
    emoji: "🔬"
---

# Parallel.ai 🔬

High-accuracy web search API built for AI agents. Outperforms Perplexity/Exa on research benchmarks.

## Setup

```bash
pip install parallel-web
```

API key is configured. Uses Python SDK.

```python
from parallel import Parallel
client = Parallel(api_key="YOUR_KEY")
response = client.beta.search(
    mode="one-shot",
    max_results=10,
    objective="your query"
)
```

## Quick Usage

```bash
# Search with Python SDK
python3 {baseDir}/scripts/search.py "Who is the CEO of Anthropic?" --max-results 5

# JSON output
python3 {baseDir}/scripts/search.py "latest AI news" --json
```

## Response Format

Returns structured results with:
- `search_id` - unique search identifier
- `results[]` - array of results with:
  - `url` - source URL
  - `title` - page title
  - `excerpts[]` - relevant text excerpts
  - `publish_date` - when available
- `usage` - API usage stats

## When to Use

- **Deep research** requiring cross-referenced facts
- **Company/person research** with citations
- **Fact-checking** with evidence-based outputs
- **Complex queries** that need multi-hop reasoning
- Higher accuracy than traditional search for research tasks

## API Reference

Docs: https://docs.parallel.ai
Platform: https://platform.parallel.ai

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pntrivedy",
  "slug": "parallel-1-0-1",
  "displayName": "Parallel 1.0.1",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769438365894,
    "commit": "https://github.com/clawdbot/skills/commit/772e62802f5376b10ceb22de79f3caeeced0ff58"
  },
  "history": []
}
```

### scripts/parallel.sh

```shell
#!/bin/bash
# Parallel.ai Task API wrapper
# Usage: ./parallel.sh <command> [args]

set -e

API_KEY="${PARALLEL_API_KEY:-y2s_m4er5i6-5qCikOLUtmnkvOYRU24eDphq_jg1}"
BASE_URL="https://api.parallel.ai/v1"
MAX_WAIT="${PARALLEL_MAX_WAIT:-120}"

# Submit task and poll for result
run_task() {
  local input="$1"
  local processor="${2:-base}"
  
  # Submit
  local response=$(curl -s -X POST "$BASE_URL/tasks/runs" \
    -H "x-api-key: $API_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"processor\": \"$processor\", \"input\": \"$input\"}")
  
  local run_id=$(echo "$response" | jq -r '.run_id // empty')
  
  if [ -z "$run_id" ]; then
    echo "$response" | jq '.'
    return 1
  fi
  
  echo "⏳ Task: $run_id" >&2
  
  # Poll for completion
  local elapsed=0
  while [ $elapsed -lt $MAX_WAIT ]; do
    sleep 3
    elapsed=$((elapsed + 3))
    
    local status_response=$(curl -s -X GET "$BASE_URL/tasks/runs/$run_id" \
      -H "x-api-key: $API_KEY")
    
    local status=$(echo "$status_response" | jq -r '.status')
    local output=$(echo "$status_response" | jq -r '.output // empty')
    
    if [ "$status" = "completed" ]; then
      if [ -n "$output" ] && [ "$output" != "null" ]; then
        echo "$output"
      else
        echo "✅ Completed (no output in response)" >&2
        echo "$status_response" | jq '.'
      fi
      return 0
    elif [ "$status" = "failed" ] || [ "$status" = "error" ]; then
      echo "❌ Failed" >&2
      echo "$status_response" | jq '.'
      return 1
    fi
    
    printf "." >&2
  done
  
  echo "" >&2
  echo "⏰ Timeout. Run ID: $run_id" >&2
  return 1
}

command="${1:-help}"
shift || true

case "$command" in
  research)
    QUERY="$*"
    [ -z "$QUERY" ] && { echo "Usage: parallel.sh research <query>" >&2; exit 1; }
    run_task "$QUERY" "base"
    ;;
    
  company)
    COMPANY="$*"
    [ -z "$COMPANY" ] && { echo "Usage: parallel.sh company <name>" >&2; exit 1; }
    run_task "Research this company comprehensively: $COMPANY. Include: description, leadership, products, recent news, funding, competitors." "base"
    ;;
    
  person)
    PERSON="$*"
    [ -z "$PERSON" ] && { echo "Usage: parallel.sh person <name>" >&2; exit 1; }
    run_task "Research this person: $PERSON. Include: background, current role, achievements, recent news." "base"
    ;;
    
  status)
    RUN_ID="$1"
    [ -z "$RUN_ID" ] && { echo "Usage: parallel.sh status <run_id>" >&2; exit 1; }
    curl -s -X GET "$BASE_URL/tasks/runs/$RUN_ID" \
      -H "x-api-key: $API_KEY" | jq '.'
    ;;
    
  help|*)
    cat << 'EOF'
Parallel.ai Task API - Deep web research

Commands:
  research <query>     General research query
  company <name>       Company research  
  person <name>        Person research
  status <run_id>      Check task status

Examples:
  parallel.sh research "What are the latest developments in AI safety?"
  parallel.sh company "Anthropic"
  parallel.sh person "Dario Amodei"

Note: Search API requires separate product activation at platform.parallel.ai
EOF
    ;;
esac
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""
Parallel.ai Search API
Usage: python3 search.py <query> [--max-results N] [--mode one-shot|agentic]
"""

import os
import sys
import json
import argparse

from parallel import Parallel

API_KEY = os.environ.get("PARALLEL_API_KEY", "y2s_m4er5i6-5qCikOLUtmnkvOYRU24eDphq_jg1")

def search(objective: str, max_results: int = 10, mode: str = "one-shot"):
    """Search using Parallel SDK."""
    client = Parallel(api_key=API_KEY)
    return client.beta.search(
        mode=mode,
        max_results=max_results,
        objective=objective
    )

def format_results(response) -> str:
    """Format search results for display."""
    output = []
    output.append(f"🔍 Search ID: {response.search_id}\n")
    
    for i, result in enumerate(response.results, 1):
        title = result.title or "No title"
        url = result.url
        excerpts = result.excerpts or []
        date = f" ({result.publish_date})" if result.publish_date else ""
        
        output.append(f"**{i}. [{title}]({url})**{date}")
        
        if excerpts:
            # Clean and truncate excerpt
            excerpt = excerpts[0].replace("\n", " ").strip()[:400]
            output.append(f"   {excerpt}...")
        output.append("")
    
    if response.usage:
        usage = ", ".join(f"{u.name}: {u.count}" for u in response.usage)
        output.append(f"📊 Usage: {usage}")
    
    return "\n".join(output)

def main():
    parser = argparse.ArgumentParser(description="Parallel.ai Search")
    parser.add_argument("query", nargs="*", help="Search query")
    parser.add_argument("--max-results", "-n", type=int, default=10)
    parser.add_argument("--mode", "-m", default="one-shot", choices=["one-shot", "agentic"])
    parser.add_argument("--json", "-j", action="store_true", help="Output raw JSON")
    
    args = parser.parse_args()
    
    if not args.query:
        parser.print_help()
        sys.exit(1)
    
    query = " ".join(args.query)
    response = search(query, max_results=args.max_results, mode=args.mode)
    
    if args.json:
        # Convert to dict for JSON output
        print(json.dumps({
            "search_id": response.search_id,
            "results": [
                {
                    "url": r.url,
                    "title": r.title,
                    "publish_date": r.publish_date,
                    "excerpts": r.excerpts
                }
                for r in response.results
            ]
        }, indent=2))
    else:
        print(format_results(response))

if __name__ == "__main__":
    main()
```

