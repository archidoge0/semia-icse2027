---
name: clarity-clinical
description: >
  Query clinical variant data from ClinVar and gnomAD via Clarity Protocol.
  Use when the user asks about ClinVar classification, clinical significance,
  pathogenicity, gnomAD frequency, population genetics, or clinical data for gene.
  Capabilities: search clinical variants by gene, get detailed variant annotations.
license: MIT
compatibility: Requires internet access to clarityprotocol.io. Optional CLARITY_API_KEY env var for 100 req/min (vs 10 req/min).
metadata:
  author: clarity-protocol
  version: "1.0.0"
  homepage: https://clarityprotocol.io
---

# Clarity Clinical Skill

Access clinical variant annotations from ClinVar and population frequency data from gnomAD through Clarity Protocol's integrated database.

## Quick Start

List all clinical variants:

```bash
python scripts/query_clinical.py
```

Filter by gene symbol:

```bash
python scripts/query_clinical.py --gene-symbol MAPT
```

Get details for a specific variant:

```bash
python scripts/query_clinical.py --gene MAPT --variant NM_005910.6:c.926C>T
```

Get variant details in readable format:

```bash
python scripts/query_clinical.py --gene MAPT --variant NM_005910.6:c.926C>T --format summary
```

## Clinical Variant Fields

Each clinical variant includes:

- `gene_symbol`: HGNC gene symbol
- `variant_notation`: Full HGVS notation (transcript-based)
- `clinvar_significance`: Clinical significance classification (e.g., "Pathogenic", "Benign")
- `clinvar_review_status`: Review status stars (e.g., "criteria provided, multiple submitters")
- `clinvar_last_evaluated`: Date of last ClinVar evaluation
- `gnomad_af`: Allele frequency in gnomAD (population prevalence)
- `gnomad_ac`: Allele count in gnomAD
- `gnomad_an`: Total allele number in gnomAD
- `fetched_at`: When this data was retrieved from ClinVar/gnomAD

## ClinVar Significance Values

- **Pathogenic**: Strong evidence for disease causation
- **Likely pathogenic**: Moderate evidence for disease causation
- **Benign**: Strong evidence of no disease causation
- **Likely benign**: Moderate evidence of no disease causation
- **Uncertain significance**: Insufficient evidence
- **Conflicting interpretations**: Disagreement among submitters

## gnomAD Frequency Interpretation

- **af < 0.0001**: Very rare (< 0.01%)
- **af < 0.001**: Rare (< 0.1%)
- **af < 0.01**: Uncommon (< 1%)
- **af >= 0.01**: Common (>= 1%)

## Rate Limits

- **Anonymous (no API key)**: 10 requests/minute
- **With API key**: 100 requests/minute

To use an API key, set the `CLARITY_API_KEY` environment variable:

```bash
export CLARITY_API_KEY=your_key_here
python scripts/query_clinical.py --gene-symbol MAPT
```

Get your API key at https://clarityprotocol.io

## Error Handling

**404 Not Found**: The specified gene/variant combination does not exist in the clinical database.

**429 Rate Limit**: You've exceeded the rate limit. The script will display how long to wait.

**500 Server Error**: The API server encountered an error. Try again later.

**Timeout**: The request took longer than 30 seconds.

## Pagination

Clinical variant lists are paginated. The API returns a `next_cursor` field if more results are available.

## Use Cases

- Check if a variant is pathogenic in ClinVar
- Get population frequency data for a mutation
- Compare clinical significance across variants in a gene
- Assess variant review status quality
- Filter common vs. rare variants using gnomAD

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "clarityprotocol",
  "slug": "clarity-clinical",
  "displayName": "Clarity Clinical",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772051512630,
    "commit": "https://github.com/openclaw/skills/commit/ed1b8cb87fbc4fb692df256bbfa7e2698d9ceae8"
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

### scripts/query_clinical.py

```python
#!/usr/bin/env python3
"""
Query clinical variant data from ClinVar and gnomAD.

Usage:
  python query_clinical.py                             # List all variants
  python query_clinical.py --gene-symbol MAPT          # Filter by gene
  python query_clinical.py --gene MAPT --variant NM_005910.6:c.926C>T  # Specific variant
"""

import argparse
import json
from api_client import api_get


def main():
    parser = argparse.ArgumentParser(
        description="Query clinical variant data from Clarity Protocol"
    )
    parser.add_argument(
        "--gene-symbol",
        help="Filter by gene symbol (e.g., 'MAPT', 'APP')"
    )
    parser.add_argument(
        "--gene",
        help="Gene symbol for specific variant lookup (requires --variant)"
    )
    parser.add_argument(
        "--variant",
        help="HGVS variant notation for specific lookup (requires --gene)"
    )
    parser.add_argument(
        "--format",
        choices=["json", "summary"],
        default="json",
        help="Output format (default: json)"
    )

    args = parser.parse_args()

    # Validate gene/variant pairing
    if (args.gene and not args.variant) or (args.variant and not args.gene):
        parser.error("--gene and --variant must be used together")

    # Determine endpoint and parameters
    if args.gene and args.variant:
        # Specific variant lookup
        result = api_get(f"/clinical/{args.gene}/{args.variant}")
        results = [result]  # Wrap in list for uniform processing
        is_single = True
    elif args.gene_symbol:
        # Filter by gene symbol
        result = api_get("/clinical", params={"gene_symbol": args.gene_symbol})
        results = result.get("items", [])
        is_single = False
    else:
        # List all
        result = api_get("/clinical")
        results = result.get("items", [])
        is_single = False

    # Output results
    if args.format == "json":
        if is_single:
            print(json.dumps(results[0], indent=2))
        else:
            print(json.dumps(result, indent=2))
    else:
        # Summary format
        if not is_single:
            print(f"Found {len(results)} clinical variants\n")

        for item in results:
            print(f"Gene: {item['gene_symbol']}")
            print(f"Variant: {item['variant_notation']}")
            print(f"ClinVar Significance: {item.get('clinvar_significance', 'N/A')}")
            print(f"Review Status: {item.get('clinvar_review_status', 'N/A')}")

            if item.get('clinvar_last_evaluated'):
                print(f"Last Evaluated: {item['clinvar_last_evaluated']}")

            if item.get('gnomad_af') is not None:
                af = item['gnomad_af']
                af_percent = af * 100
                print(f"gnomAD Frequency: {af:.6f} ({af_percent:.4f}%)")
                print(f"gnomAD Counts: {item.get('gnomad_ac', 0)}/{item.get('gnomad_an', 0)}")

            print(f"Fetched: {item.get('fetched_at', 'N/A')}")
            print()

        if not is_single:
            next_cursor = result.get("next_cursor")
            if next_cursor:
                print(f"More results available (next_cursor: {next_cursor})")


if __name__ == "__main__":
    main()
```

