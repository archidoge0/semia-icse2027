---
name: wallet-api
description: Interact with the BudgetBakers Wallet API for personal finance data. Use when the user needs to query accounts, categories, transactions (records), budgets, or templates from their Wallet app via the REST API. Requires WALLET_API_TOKEN environment variable.
---

# Wallet API Skill

Interact with the BudgetBakers Wallet personal finance API.

## Prerequisites

1. **Premium Wallet plan** required for API access
2. **API Token** from [web.budgetbakers.com/settings/apiTokens](https://web.budgetbakers.com/settings/apiTokens)
3. Set `WALLET_API_TOKEN` environment variable

## Quick Start

```bash
export WALLET_API_TOKEN="your_token_here"
./scripts/wallet-api.sh me
```

## API Reference

See [references/api-reference.md](references/api-reference.md) for:
- Authentication details
- Rate limiting (500 req/hour)
- Query filter syntax (text and range filters)
- Pagination parameters
- Data synchronization behavior
- Agent hints

## Available Commands

| Command | Description |
|---------|-------------|
| `me` | Current user info |
| `accounts` | List accounts |
| `categories` | List categories |
| `records` | List transactions |
| `budgets` | List budgets |
| `templates` | List templates |

## Query Parameters

All list endpoints support:
- `limit` (default 30, max 100)
- `offset` (default 0)

### Filter Examples

**Recent transactions:**
```bash
./wallet-api.sh records "recordDate=gte.2025-02-01&limit=50"
```

**Amount range:**
```bash
./wallet-api.sh records "amount=gte.100&amount=lte.500"
```

**Text search:**
```bash
./wallet-api.sh records "note=contains-i.grocery"
```

**Category + date:**
```bash
./wallet-api.sh records "categoryId=eq.<id>&recordDate=gte.2025-01-01"
```

### Filter Prefixes

| Prefix | Meaning |
|--------|---------|
| `eq.` | Exact match |
| `contains.` | Contains (case-sensitive) |
| `contains-i.` | Contains (case-insensitive) |
| `gt.` | Greater than |
| `gte.` | Greater than or equal |
| `lt.` | Less than |
| `lte.` | Less than or equal |

## Common Workflows

### Get Account Balances
```bash
./wallet-api.sh accounts
```

### List Categories for Organization
```bash
./wallet-api.sh categories
```

### Recent Spending
```bash
./wallet-api.sh records "recordDate=gte.2025-02-01&limit=100"
```

### Filter by Payee
```bash
./wallet-api.sh records "payee=contains-i.amazon"
```

## Data Sync Considerations

- Initial sync returns 409 Conflict — wait and retry
- Recent app changes may not appear immediately
- Check `X-Last-Data-Change-At` header for freshness

## Rate Limit Handling

Watch for:
- `429 Too Many Requests` when exceeding 500/hour
- `X-RateLimit-Remaining` header
- Add `agentHints=true` for rate limit warnings

## [Additional Markdown]

### references/api-reference.md

# BudgetBakers Wallet API Reference

## Overview

The Wallet API provides programmatic access to personal finance data from the BudgetBakers Wallet app.

- **Base URL:** `https://rest.budgetbakers.com/wallet`
- **OpenAPI Spec:** `https://rest.budgetbakers.com/wallet/openapi/ui`
- **Authentication:** Bearer token (API key from web app settings)

## Authentication

All endpoints require an API token in the Authorization header:

```
Authorization: Bearer <your_api_token>
```

Tokens are generated in the [Web app](https://web.budgetbakers.com/settings/apiTokens). **Premium plan required.**

## Rate Limiting

Token Bucket algorithm:
- **Capacity:** 500 requests/hour per client
- **Exceeded:** Returns 429 Too Many Requests

**Headers:**
- `X-RateLimit-Limit`: 500
- `X-RateLimit-Remaining`: 487

## Pagination

Supported on all User Data endpoints:

| Parameter | Default | Max | Description |
|-----------|---------|-----|-------------|
| `limit`   | 30      | 100 | Items per page |
| `offset`  | 0       | -   | Items to skip |

Response includes `nextOffset` when more results available.

## Query Filters

### Text Filters

Format: `prefix.value`

| Prefix | Meaning | Example |
|--------|---------|---------|
| `eq.` | Exact match | `payee=eq.Amazon` |
| `contains.` | Contains (case-sensitive) | `note=contains.Bill` |
| `contains-i.` | Contains (case-insensitive) | `note=contains-i.grocery` |

Up to 2 filters for AND logic: `note=contains-i.grocery&note=contains-i.market`

### Range Filters

For numeric and datetime fields (`amount`, `recordDate`, `createdAt`):

| Prefix | Meaning | Example |
|--------|---------|---------|
| `eq.` | Equals | `amount=eq.100` |
| `gt.` | Greater than | `amount=gt.100` |
| `gte.` | Greater than or equal | `amount=gte.100` |
| `lt.` | Less than | `amount=lt.500` |
| `lte.` | Less than or equal | `amount=lte.500` |

**Date-only semantics:**
- `gt.2025-01-14` → `gte.2025-01-15T00:00:00Z`
- `eq.2025-01-13` → full day of Jan 13

**AND logic:** Up to 2 conditions or comma-separated: `amount=gte.100,lte.500`

## Data Synchronization

Data syncs from Wallet app to API. Changes may not appear immediately.

### Initial Sync

Returns 409 Conflict during first sync:
```json
{
  "error": "init_sync_in_progress",
  "message": "Data synchronization in progress. Please retry later.",
  "retry_after_minutes": 5
}
```

### Ongoing Sync Headers

| Header | Example | Description |
|--------|---------|-------------|
| `X-Last-Data-Change-At` | 2024-01-28T14:23:45Z | Last modification timestamp |
| `X-Last-Data-Change-Rev` | r1234 | Revision counter |
| `X-Sync-In-Progress` | false | More changes may follow |

## Agent Hints

Add `agentHints=true` to any request for advisory information:

| Type | Severity | When Generated |
|------|----------|----------------|
| `pagination.has_more` | instruction | More results available |
| `result.partial_match` | info | Some IDs not found |
| `result.empty` | info | No records match filters |
| `param.inferred` | info | Date bound auto-inferred |
| `rate_limit.warning` | warning | Approaching rate limit |
| `data.recency` | info | Data recently modified |

## Endpoints Overview

### User Data

- `GET /accounts` - List accounts
- `GET /categories` - List categories
- `GET /records` - List transactions
- `GET /budgets` - List budgets
- `GET /templates` - List templates

### User Info

- `GET /me` - Current user info

## Common Patterns

### Fetch Recent Transactions

```
GET /records?recordDate=gte.2025-01-01&limit=50&agentHints=true
```

### Filter by Amount Range

```
GET /records?amount=gte.100&amount=lte.500
```

### Filter by Category and Date

```
GET /records?categoryId=eq.<id>&recordDate=gte.2025-01-01
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "andresubri",
  "slug": "wallet-api",
  "displayName": "Wallet (By Budgetbakers)",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1771263415176,
    "commit": "https://github.com/openclaw/skills/commit/b79c055f8dcf426974137362f6d0ae73275420e3"
  },
  "history": []
}
```

### scripts/wallet-api.sh

```shell
#!/bin/bash
# Wallet API CLI helper
# Usage: ./wallet-api.sh <command> [options]

set -e

API_BASE="https://rest.budgetbakers.com/wallet"
TOKEN="${WALLET_API_TOKEN:-}"

if [ -z "$TOKEN" ]; then
    echo "Error: WALLET_API_TOKEN environment variable not set"
    echo "Get your token from: https://web.budgetbakers.com/settings/apiTokens"
    exit 1
fi

# Helper function for API calls
api_call() {
    local method="$1"
    local endpoint="$2"
    local params="${3:-}"
    
    local url="${API_BASE}${endpoint}"
    [ -n "$params" ] && url="${url}?${params}"
    
    curl -s \
        -H "Authorization: Bearer ${TOKEN}" \
        -H "Accept: application/json" \
        "$url"
}

# Commands
case "${1:-}" in
    me)
        api_call GET "/me"
        ;;
    accounts)
        api_call GET "/accounts" "${2:-}"
        ;;
    categories)
        api_call GET "/categories" "${2:-}"
        ;;
    records)
        api_call GET "/records" "${2:-}"
        ;;
    budgets)
        api_call GET "/budgets" "${2:-}"
        ;;
    templates)
        api_call GET "/templates" "${2:-}"
        ;;
    *)
        echo "Wallet API CLI"
        echo ""
        echo "Usage: $0 <command> [query-params]"
        echo ""
        echo "Commands:"
        echo "  me          Get current user info"
        echo "  accounts    List accounts [?limit=30&offset=0]"
        echo "  categories  List categories [?limit=30&offset=0]"
        echo "  records     List transactions [?limit=30&offset=0&recordDate=gte.2025-01-01]"
        echo "  budgets     List budgets [?limit=30&offset=0]"
        echo "  templates   List templates [?limit=30&offset=0]"
        echo ""
        echo "Environment:"
        echo "  WALLET_API_TOKEN    Your API token (required)"
        echo ""
        echo "Examples:"
        echo "  $0 me"
        echo "  $0 records 'limit=50&recordDate=gte.2025-02-01'"
        echo "  $0 records 'amount=gte.100&amount=lte.500'"
        exit 1
        ;;
esac
```

