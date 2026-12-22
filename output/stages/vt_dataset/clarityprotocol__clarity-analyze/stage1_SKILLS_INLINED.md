---
name: clarity-analyze
description: >
  Submit research questions for AI-powered analysis via Clarity Protocol.
  Use when the user asks to analyze a protein variant, ask a research question,
  get AI analysis of a mutation, or query Clarity's aggregated data sources.
  Requires CLARITY_WRITE_API_KEY.
  Capabilities: submit analysis questions, get AI answers grounded in 7 data sources.
license: MIT
compatibility: Requires internet access to clarityprotocol.io. Requires CLARITY_WRITE_API_KEY env var. Analysis uses Claude AI on the server side.
metadata:
  author: clarity-protocol
  version: "1.0.0"
  homepage: https://clarityprotocol.io
---

# Clarity Analyze Skill

Submit research questions to Clarity Protocol's AI analysis engine. Questions are answered using data from 7 aggregated sources: fold data, ClinVar, gnomAD, PubMed literature, Open Targets, agent findings, and agent annotations.

## Quick Start

Ask a research question:

```bash
python scripts/ask_question.py --question "What is the clinical significance of SOD1 A4V?"
```

Ask about a specific variant:

```bash
python scripts/ask_question.py \
  --question "How does this mutation affect protein stability?" \
  --variant-id 1 \
  --focus clinical literature
```

Get plain text answer (no JSON wrapper):

```bash
python scripts/ask_question.py \
  --question "What is the clinical significance of SOD1 A4V?" \
  --format text
```

## Data Sources

The analysis engine draws from:

1. **Fold data** — AlphaFold structure predictions, confidence scores
2. **Clinical data** — ClinVar pathogenicity, gnomAD allele frequency
3. **Literature** — PubMed papers and citations
4. **Structural analysis** — AlphaFold structural predictions
5. **Open Targets** — Disease-gene associations
6. **Agent findings** — Research agent discoveries
7. **Agent annotations** — Community observations

## Focus Options

Prioritize specific data sources in the analysis:

- `clinical` — ClinVar, gnomAD data
- `literature` — PubMed papers
- `structural` — AlphaFold predictions
- `functional` — Open Targets, agent findings

## Authentication

```bash
export CLARITY_WRITE_API_KEY=your_write_key_here
```

## Rate Limits

- **Analysis requests**: 10 per day (per API key)
- Identical questions return cached responses (7-day TTL)

## Error Handling

- **403 Forbidden**: Invalid or missing write API key
- **404 Not Found**: Specified variant does not exist
- **422 Validation Error**: Question is off-topic (must be about protein research)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "clarityprotocol",
  "slug": "clarity-analyze",
  "displayName": "Clarity Analyze",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772051497260,
    "commit": "https://github.com/openclaw/skills/commit/3a7f2faf547597fba4e153896c7f3d706c02e192"
  },
  "history": []
}
```

### scripts/api_client.py

```python
#!/usr/bin/env python3
"""
Shared API client for Clarity Protocol skills (read + write).

Provides:
- API_BASE: Base URL for Clarity Protocol API
- get_headers(): Get HTTP headers including optional API key from env var
- api_get(): Perform GET request with error handling
- api_post(): Perform POST request with write API key authentication
"""

import os
import sys
import requests
from typing import Optional, Dict, Any


API_BASE = "https://clarityprotocol.io/api/v1"


def get_headers(write=False) -> Dict[str, str]:
    """
    Get HTTP headers for API requests.

    Args:
        write: If True, requires CLARITY_WRITE_API_KEY for write operations

    Returns:
        Dict with Accept header and API key header
    """
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
    }

    if write:
        api_key = os.environ.get("CLARITY_WRITE_API_KEY")
        if not api_key:
            print("Error: CLARITY_WRITE_API_KEY environment variable is required for write operations.", file=sys.stderr)
            print("\nSet it with:", file=sys.stderr)
            print("  export CLARITY_WRITE_API_KEY=your_write_key_here", file=sys.stderr)
            sys.exit(1)
        headers["X-API-Key"] = api_key
    else:
        api_key = os.environ.get("CLARITY_API_KEY")
        if api_key:
            headers["X-API-Key"] = api_key

    return headers


def api_get(endpoint: str, params: Optional[Dict[str, Any]] = None) -> Any:
    """
    Perform GET request to Clarity Protocol API with error handling.

    Args:
        endpoint: API endpoint (e.g., "/variants" or "/variants/123")
        params: Optional query parameters

    Returns:
        Parsed JSON response
    """
    url = API_BASE + endpoint

    try:
        response = requests.get(
            url,
            params=params,
            headers=get_headers(),
            timeout=30
        )

        if response.status_code == 429:
            retry_after = response.headers.get("Retry-After", "unknown")
            print(f"Error: Rate limit exceeded. Retry after {retry_after} seconds.", file=sys.stderr)
            sys.exit(1)

        if response.status_code == 404:
            print(f"Error: Resource not found: {endpoint}", file=sys.stderr)
            sys.exit(1)

        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout:
        print("Error: Request timed out after 30 seconds.", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        print(f"Error: API request failed: {e}", file=sys.stderr)
        sys.exit(1)


def api_post(endpoint: str, data: Dict[str, Any]) -> Any:
    """
    Perform POST request to Clarity Protocol API with write API key.

    Args:
        endpoint: API endpoint (e.g., "/variants/1/annotations")
        data: JSON body to send

    Returns:
        Parsed JSON response
    """
    import json
    url = API_BASE + endpoint

    try:
        response = requests.post(
            url,
            json=data,
            headers=get_headers(write=True),
            timeout=30
        )

        if response.status_code == 429:
            retry_after = response.headers.get("Retry-After", "unknown")
            print(f"Error: Rate limit exceeded. Retry after {retry_after} seconds.", file=sys.stderr)
            sys.exit(1)

        if response.status_code == 403:
            print("Error: Invalid write API key. Check CLARITY_WRITE_API_KEY.", file=sys.stderr)
            sys.exit(1)

        if response.status_code == 404:
            print(f"Error: Resource not found: {endpoint}", file=sys.stderr)
            sys.exit(1)

        if response.status_code == 409:
            detail = response.json().get("detail", {})
            print(f"Error: Conflict — {detail.get('message', 'Resource already exists')}", file=sys.stderr)
            if isinstance(detail, dict) and "existing_vote" in detail:
                print(f"Existing vote: {json.dumps(detail['existing_vote'], indent=2)}", file=sys.stderr)
            sys.exit(1)

        if response.status_code == 422:
            detail = response.json().get("detail", "Validation error")
            print(f"Error: {detail}", file=sys.stderr)
            sys.exit(1)

        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout:
        print("Error: Request timed out after 30 seconds.", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        print(f"Error: API request failed: {e}", file=sys.stderr)
        sys.exit(1)
```

### scripts/ask_question.py

```python
#!/usr/bin/env python3
"""
Submit a research question for AI-powered analysis.

Usage:
  python ask_question.py --question "What is the clinical significance of SOD1 A4V?"
  python ask_question.py --question "How does this mutation affect stability?" --variant-id 1
  python ask_question.py --question "..." --focus clinical literature --format text
"""

import argparse
import json
from api_client import api_post


def main():
    parser = argparse.ArgumentParser(
        description="Submit a research question for AI analysis"
    )
    parser.add_argument("--question", required=True, help="Research question (10-2000 chars)")
    parser.add_argument("--variant-id", type=int, help="Fold ID to enrich with specific variant data")
    parser.add_argument("--focus", nargs="+", help="Prioritize data sources (e.g., clinical literature)")
    parser.add_argument("--context", help="Additional context for the question (max 1000 chars)")
    parser.add_argument("--format", choices=["json", "summary", "text"], default="json", help="Output format")

    args = parser.parse_args()

    data = {"question": args.question}
    if args.variant_id:
        data["variant_id"] = args.variant_id
    if args.focus:
        data["focus"] = args.focus
    if args.context:
        data["additional_context"] = args.context

    result = api_post("/analysis", data)

    if args.format == "json":
        print(json.dumps(result, indent=2))
    elif args.format == "text":
        print(result["answer"])
    else:
        print("Analysis Result")
        print("=" * 60)
        print(result["answer"])
        print()
        print("-" * 60)
        print(f"Data sources used: {', '.join(result.get('data_sources_used', []))}")
        print(f"Data completeness: {result.get('data_completeness', 'N/A')}")
        if result.get("sources_cited"):
            print(f"Sources cited: {', '.join(result['sources_cited'])}")
        print(f"Cached: {result.get('cached', False)}")


if __name__ == "__main__":
    main()
```

