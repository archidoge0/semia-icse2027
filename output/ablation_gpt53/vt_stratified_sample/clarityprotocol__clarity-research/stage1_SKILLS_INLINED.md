---
name: clarity-research
description: >
  Search protein folding research data from Clarity Protocol.
  Use when the user asks to search variants, query protein research,
  find fold results, or explore disease-specific protein data.
  Capabilities: list variants by disease or protein name, get API info.
license: MIT
compatibility: Requires internet access to clarityprotocol.io. Optional CLARITY_API_KEY env var for 100 req/min (vs 10 req/min).
metadata:
  author: clarity-protocol
  version: "1.0.0"
  homepage: https://clarityprotocol.io
---

# Clarity Research Skill

Search protein folding research data from Clarity Protocol, a community-driven platform for protein mutation analysis using AlphaFold2 via ColabFold.

## Quick Start

List all available variants:

```bash
python scripts/query_variants.py
```

Filter by disease:

```bash
python scripts/query_variants.py --disease Alzheimer
```

Filter by protein name:

```bash
python scripts/query_variants.py --protein-name MAPT
```

## Output Fields

Each variant result includes:

- `id`: Unique fold identifier
- `protein_name`: Protein name (e.g., "tau", "APP")
- `variant`: Mutation notation (e.g., "P301L", "A246E")
- `disease`: Associated disease
- `uniprot_id`: UniProt database identifier
- `average_confidence`: AlphaFold confidence score (0-100)
- `created_at`: When the fold was created

## Rate Limits

- **Anonymous (no API key)**: 10 requests/minute
- **With API key**: 100 requests/minute

To use an API key, set the `CLARITY_API_KEY` environment variable:

```bash
export CLARITY_API_KEY=your_key_here
python scripts/query_variants.py
```

Get your API key at https://clarityprotocol.io

## Error Handling

**404 Not Found**: The endpoint or resource does not exist.

**429 Rate Limit**: You've exceeded the rate limit. The script will display how long to wait before retrying.

**500 Server Error**: The API server encountered an error. Try again later.

**Timeout**: The request took longer than 30 seconds. The server may be under heavy load.

## Pagination

Results are paginated. The API returns a `next_cursor` field if more results are available. The script automatically handles pagination for typical queries.

## Use Cases

- Explore available protein variants for a specific disease
- Find all folded mutations for a particular protein
- Get an overview of research data available in Clarity Protocol
- Identify fold IDs for detailed analysis with other skills

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "clarityprotocol",
  "slug": "clarity-research",
  "displayName": "Clarity Research",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772055683384,
    "commit": "https://github.com/openclaw/skills/commit/638028b2f30cff2f3857143cb193fd465cca4d57"
  },
  "history": []
}
```

### scripts/api_client.py

```python
#!/usr/bin/env python3
"""
Shared API client for Clarity Protocol skills.

Provides:
- API_BASE: Base URL for Clarity Protocol API
- get_headers(): Get HTTP headers including optional API key from env var
- api_get(): Perform GET request with error handling and rate limit management
"""

import os
import sys
import requests
from typing import Optional, Dict, Any


API_BASE = "https://clarityprotocol.io/api/v1"


def get_headers() -> Dict[str, str]:
    """
    Get HTTP headers for API requests.

    Reads CLARITY_API_KEY from environment variable if present.

    Returns:
        Dict with Accept header and optional X-API-Key header
    """
    headers = {
        "Accept": "application/json"
    }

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

    Raises:
        SystemExit: On error (prints user-friendly message and exits)
    """
    url = API_BASE + endpoint

    try:
        response = requests.get(
            url,
            params=params,
            headers=get_headers(),
            timeout=30
        )

        # Handle rate limiting
        if response.status_code == 429:
            retry_after = response.headers.get("Retry-After", "unknown")
            print(f"Error: Rate limit exceeded.", file=sys.stderr)
            print(f"Retry after: {retry_after} seconds", file=sys.stderr)
            print(f"\nTip: Set CLARITY_API_KEY environment variable for higher rate limits.", file=sys.stderr)
            print(f"  Anonymous: 10 requests/minute", file=sys.stderr)
            print(f"  With API key: 100 requests/minute", file=sys.stderr)
            print(f"\nGet your API key at: https://clarityprotocol.io", file=sys.stderr)
            sys.exit(1)

        # Handle not found
        if response.status_code == 404:
            print(f"Error: Resource not found: {endpoint}", file=sys.stderr)
            print(f"The requested resource does not exist.", file=sys.stderr)
            sys.exit(1)

        # Handle other errors
        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        print(f"Error: Request timed out after 30 seconds.", file=sys.stderr)
        print(f"The API server may be unavailable or under heavy load.", file=sys.stderr)
        sys.exit(1)

    except requests.exceptions.RequestException as e:
        print(f"Error: API request failed: {e}", file=sys.stderr)
        sys.exit(1)

    except ValueError as e:
        print(f"Error: Failed to parse API response as JSON: {e}", file=sys.stderr)
        sys.exit(1)
```

### scripts/query_variants.py

```python
#!/usr/bin/env python3
"""
Query protein variants from Clarity Protocol.

Usage:
  python query_variants.py                    # List all variants
  python query_variants.py --disease Alzheimer  # Filter by disease
  python query_variants.py --protein-name MAPT  # Filter by protein
"""

import argparse
import json
from api_client import api_get


def main():
    parser = argparse.ArgumentParser(
        description="Query protein variants from Clarity Protocol"
    )
    parser.add_argument(
        "--disease",
        help="Filter by disease name (e.g., 'Alzheimer', 'Parkinson')"
    )
    parser.add_argument(
        "--protein-name",
        help="Filter by protein name (e.g., 'MAPT', 'APP', 'SOD1')"
    )
    parser.add_argument(
        "--format",
        choices=["json", "summary"],
        default="json",
        help="Output format (default: json)"
    )

    args = parser.parse_args()

    # Build query parameters
    params = {}
    if args.disease:
        params["disease"] = args.disease
    if args.protein_name:
        params["protein_name"] = args.protein_name

    # Make API request
    result = api_get("/variants", params=params if params else None)

    # Output results
    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        # Summary format
        items = result.get("items", [])
        print(f"Found {len(items)} variants\n")

        for item in items:
            print(f"ID: {item['id']}")
            print(f"  Protein: {item['protein_name']}")
            print(f"  Variant: {item['variant']}")
            print(f"  Disease: {item['disease']}")
            print(f"  Confidence: {item['average_confidence']:.1f}%")
            print(f"  Created: {item['created_at']}")
            print()

        next_cursor = result.get("next_cursor")
        if next_cursor:
            print(f"More results available (next_cursor: {next_cursor})")


if __name__ == "__main__":
    main()
```

