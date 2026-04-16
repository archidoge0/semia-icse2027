---
name: ziptax-sales-tax
description: >
  Look up U.S. sales tax rates using the ZipTax API. Use when the user asks about sales tax rates,
  tax calculations for a U.S. address/ZIP code/coordinates, freight or service taxability,
  jurisdiction-level tax breakdowns, use tax vs sales tax, or needs to integrate sales tax
  data into an application. Also handles account usage metrics and product taxability codes (TIC).
  Supports address-level (door-level), lat/lng, and postal code lookups across 12,000+ jurisdictions.
---

# ZipTax Sales Tax Lookup

## Setup

Set `ZIPTAX_API_KEY` env variable with your API key from https://platform.zip.tax (DEVELOP > API Keys).
Free tier gives 100 calls/month. **Never share your API key publicly.**

## Quick Start

### Address Lookup (most accurate)
```bash
curl -s "https://api.zip-tax.com/request/v60?address=200+Spectrum+Center+Drive+Irvine+CA+92618" \
  -H "X-API-KEY: $ZIPTAX_API_KEY"
```

### Postal Code Lookup
```bash
curl -s "https://api.zip-tax.com/request/v60?postalcode=92618" \
  -H "X-API-KEY: $ZIPTAX_API_KEY"
```

### Lat/Lng Lookup
```bash
curl -s "https://api.zip-tax.com/request/v60?lat=33.6525&lng=-117.7479" \
  -H "X-API-KEY: $ZIPTAX_API_KEY"
```

## Workflow

1. Determine lookup type: address (best), lat/lng, or postal code
2. Use **v60** (latest) for full jurisdiction breakdowns; use v10 for simple combined rate
3. Make GET request to `https://api.zip-tax.com/request/v60` with auth header
4. Check `metadata.response.code` — 100 means success
5. Read `taxSummaries[0].rate` for total sales tax rate
6. Read `baseRates` array for state/county/city/district breakdown
7. Check `service.taxable` and `shipping.taxable` for service/freight taxability

## Key Points

- **Address > Postal code**: Address gives one exact result; postal code returns all rates in that ZIP
- **Auth**: Header `X-API-KEY` or query param `key`
- **Rate format**: Decimal (0.0775 = 7.75%)
- **Response code 100** = success; check `metadata.response.code`
- **Metrics endpoint** (`/account/metrics`) does not count against quota

## Bundled Resources

- **`scripts/lookup.sh`** — CLI wrapper for quick lookups. Run with `--address`, `--lat`/`--lng`, `--postalcode`, or `--metrics`
- **`references/api-reference.md`** — Full API reference with all endpoints, response schemas, code samples, response codes, and SDK links. Read when you need endpoint details or response field definitions.

## [Additional Markdown]

### references/api-reference.md

# ZipTax API Reference

## Base URL
`https://api.zip-tax.com`

## Authentication
All requests require an API key via **one** of:
- Header: `X-API-KEY: <your-key>`
- Query param: `?key=<your-key>`

Get a free key at https://platform.zip.tax (DEVELOP > API Keys). Free tier: 100 calls/month.

## Endpoints

### Tax Rate Lookup

**`GET /request/{version}`** where version is `v10`–`v60`.

Use **v60** (latest) unless a specific version is needed. Returns jurisdiction-level breakdowns, service/freight taxability, origin/destination rules, and address normalization.

#### Lookup by Address (recommended — door-level accuracy)
```
GET /request/v60?address=200+Spectrum+Center+Drive+Irvine+CA+92618
```
Returns a single result with exact rates for that location.

#### Lookup by Lat/Lng
```
GET /request/v60?lat=33.6525&lng=-117.7479
```
Returns a single door-level result.

#### Lookup by Postal Code
```
GET /request/v60?postalcode=92618
```
Returns **all** applicable rates for the ZIP code (may be multiple). Not adjusted for unincorporated areas — use address or lat/lng for precision.

#### Optional Parameters
| Param | Description |
|-------|-------------|
| `address` | Full street address |
| `postalcode` | 5-digit ZIP code |
| `lat` / `lng` | Geographic coordinates |
| `state` | 2-letter state code (e.g., CA) |
| `city` | City name |
| `format` | `json` (default) or `xml` |
| `taxabilityCode` | TIC code for product-specific rates |

### v60 Response Structure
```json
{
  "metadata": { "version": "v60", "response": { "code": 100, "name": "RESPONSE_CODE_SUCCESS" } },
  "baseRates": [
    { "rate": 0.0725, "jurType": "US_STATE_SALES_TAX", "jurName": "CA", "jurDescription": "...", "jurTaxCode": "06" },
    { "rate": 0.005, "jurType": "US_COUNTY_SALES_TAX", "jurName": "ORANGE", ... },
    { "rate": 0, "jurType": "US_CITY_SALES_TAX", "jurName": "IRVINE", ... }
  ],
  "service": { "adjustmentType": "SERVICE_TAXABLE", "taxable": "N", "description": "Services non-taxable" },
  "shipping": { "adjustmentType": "FREIGHT_TAXABLE", "taxable": "N", "description": "Freight non-taxable" },
  "sourcingRules": { "adjustmentType": "ORIGIN_DESTINATION", "value": "D", "description": "Destination Based" },
  "taxSummaries": [
    { "rate": 0.0775, "taxType": "SALES_TAX", "summaryName": "Total Base Sales Tax" },
    { "rate": 0.0775, "taxType": "USE_TAX", "summaryName": "Total Base Use Tax" }
  ],
  "addressDetail": { "normalizedAddress": "...", "incorporated": "true", "geoLat": 33.65253, "geoLng": -117.74794 }
}
```

### Older Versions (v10–v50)
- **v10**: 8 fields — combined rates only (taxSales, taxUse, geo fields, freight/service flags)
- **v20**: 16 fields — adds state/city/county breakdowns + tax codes
- **v30**: Same as v20 (compatibility)
- **v40**: 21 fields — adds district-level taxes (district1)
- **v50**: 33+ fields — adds districts 2-5, addressDetail, Tennessee SAT support

### Account Metrics
```
GET /account/metrics
```
Returns: `core_request_count`, `core_request_limit`, `core_usage_percent`, `geo_enabled`, `is_active`. Does NOT count against usage.

### TIC Codes (Product Taxability)
```
GET /data/tic
```
Returns all Taxability Information Codes. Use a TIC code in the `taxabilityCode` parameter for product-specific rate adjustments.

### System Health
```
GET /system/health
GET /system/metadata
```

## Response Codes
| Code | Name | Meaning |
|------|------|---------|
| 100 | SUCCESS | OK |
| 101 | INVALID_KEY | Bad or missing key |
| 104 | INVALID_POSTAL_CODE | Bad ZIP format |
| 108 | REQUEST_LIMIT_MET | Quota exceeded |
| 109 | ADDRESS_INCOMPLETE | Bad/missing address |
| 110 | NO_RESULT | Valid params, no data |

## Code Samples

### cURL
```bash
curl -X GET "https://api.zip-tax.com/request/v60?address=200+Spectrum+Center+Drive+Irvine+CA+92618" \
  -H "X-API-KEY: YOUR_API_KEY"
```

### Python
```python
import requests
resp = requests.get(
    "https://api.zip-tax.com/request/v60",
    params={"address": "200 Spectrum Center Drive Irvine CA 92618"},
    headers={"X-API-KEY": "YOUR_API_KEY"}
)
data = resp.json()
total_rate = data["taxSummaries"][0]["rate"]
```

### JavaScript
```javascript
const resp = await fetch(
  "https://api.zip-tax.com/request/v60?address=200+Spectrum+Center+Drive+Irvine+CA+92618",
  { headers: { "X-API-KEY": "YOUR_API_KEY" } }
);
const data = await resp.json();
```

## OpenAPI Spec
Full machine-readable spec: https://raw.githubusercontent.com/ZipTax/ziptax-reference/main/openapi/openapi.json

## SDKs
- Python: https://github.com/ZipTax/ziptax-python
- Go: https://github.com/ZipTax/ziptax-go
- Node.js: https://github.com/ZipTax/ziptax-node

## Key Facts
- 12,000+ US tax jurisdictions, 80,000+ geographic boundaries
- Rates auto-update monthly (1st of month)
- <200ms typical latency
- Door-level accuracy via address/lat-lng geocoding
- Canadian GST/HST/PST rates available
- EU VAT in development
- Free tier: 100 calls/month
- Sign up: https://platform.zip.tax


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ericlakich",
  "slug": "ziptax",
  "displayName": "Ziptax Sales Tax",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770835000688,
    "commit": "https://github.com/openclaw/skills/commit/9745d9523d673bcf2b139a8f420f8467f3804d28"
  },
  "history": []
}
```

### scripts/lookup.sh

```shell
#!/usr/bin/env bash
# ZipTax Sales Tax Lookup Script
# Usage:
#   By address:    ./lookup.sh --address "200 Spectrum Center Dr Irvine CA 92618"
#   By lat/lng:    ./lookup.sh --lat 33.6525 --lng -117.7479
#   By postal:     ./lookup.sh --postalcode 92618
#   By postal+ver: ./lookup.sh --postalcode 92618 --version v20
#   Metrics:       ./lookup.sh --metrics
#
# Requires ZIPTAX_API_KEY environment variable.

set -euo pipefail

BASE_URL="https://api.zip-tax.com"
VERSION="v60"
ADDRESS=""
LAT=""
LNG=""
POSTALCODE=""
METRICS=false

usage() {
  echo "Usage: $0 [options]"
  echo "  --address <addr>     Full street address lookup (door-level)"
  echo "  --lat <lat>          Latitude (use with --lng)"
  echo "  --lng <lng>          Longitude (use with --lat)"
  echo "  --postalcode <zip>   Postal code lookup (returns all rates)"
  echo "  --version <v10-v60>  API version (default: v60)"
  echo "  --metrics            Show account usage metrics"
  echo ""
  echo "Requires ZIPTAX_API_KEY environment variable."
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --address)   ADDRESS="$2"; shift 2 ;;
    --lat)       LAT="$2"; shift 2 ;;
    --lng)       LNG="$2"; shift 2 ;;
    --postalcode) POSTALCODE="$2"; shift 2 ;;
    --version)   VERSION="$2"; shift 2 ;;
    --metrics)   METRICS=true; shift ;;
    -h|--help)   usage ;;
    *)           echo "Unknown option: $1"; usage ;;
  esac
done

if [[ -z "${ZIPTAX_API_KEY:-}" ]]; then
  echo "Error: ZIPTAX_API_KEY environment variable not set" >&2
  exit 1
fi

if $METRICS; then
  curl -s "${BASE_URL}/account/metrics?key=${ZIPTAX_API_KEY}" | python3 -m json.tool
  exit 0
fi

if [[ -n "$ADDRESS" ]]; then
  ENCODED=$(python3 -c "import urllib.parse; print(urllib.parse.quote('$ADDRESS'))")
  curl -s "${BASE_URL}/request/${VERSION}?address=${ENCODED}" \
    -H "X-API-KEY: ${ZIPTAX_API_KEY}" | python3 -m json.tool
elif [[ -n "$LAT" && -n "$LNG" ]]; then
  curl -s "${BASE_URL}/request/${VERSION}?lat=${LAT}&lng=${LNG}" \
    -H "X-API-KEY: ${ZIPTAX_API_KEY}" | python3 -m json.tool
elif [[ -n "$POSTALCODE" ]]; then
  curl -s "${BASE_URL}/request/${VERSION}?postalcode=${POSTALCODE}" \
    -H "X-API-KEY: ${ZIPTAX_API_KEY}" | python3 -m json.tool
else
  echo "Error: Provide --address, --lat/--lng, or --postalcode" >&2
  usage
fi
```

