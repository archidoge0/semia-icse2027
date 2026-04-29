---
name: generect-api
description: Search B2B leads and companies, find/validate emails via Generect Live API. Use when the user needs to find people by job title/company/industry, search companies by ICP, generate business emails from name+domain, or validate email addresses. Covers lead generation, prospecting, enrichment, and email discovery workflows.
---

# Generect Live API

Real-time B2B data from LinkedIn, Crunchbase, and AI-powered email discovery.

**Base URL:** `https://api.generect.com`
**Auth:** `Authorization: Token <GENERECT_API_KEY>`
**Docs:** https://liveapi.generect.com

## Setup

Requires `GENERECT_API_KEY` environment variable. Get a key at https://beta.generect.com

## Endpoints

### Search Leads by ICP
`POST /api/linkedin/leads/by_icp/`

Find people by ICP filters. Returns enriched LinkedIn profiles with job history, education, skills.

```json
{
  "job_title": ["CEO", "CTO"],
  "location": ["United States"],
  "industry": ["Software Development"],
  "company_headcount_range": ["11-50", "51-200"],
  "page": 1,
  "per_page": 10
}
```

Key filters: `job_title`, `location`, `industry`, `company_headcount_range`, `seniority_level`, `job_function` (arrays). `company_name` is a **string** (not array). At least one of `company_name`, `company_link`, or `company_id` is required.

> **Note:** This endpoint queries LinkedIn in real-time and can take 15-60+ seconds to respond.

Response: `{ "amount": N, "leads": [...] }` — each lead has `full_name`, `headline`, `job_title`, `company_name`, `company_website`, `linkedin_url`, `jobs[]`, `educations[]`, `skills[]`.

### Count Leads by ICP
`POST /api/linkedin/leads/count/`

Estimate the number of leads matching ICP filters (same body as search, no results returned).

### Search Companies by ICP
`POST /api/linkedin/companies/by_icp/`

Find companies by ICP. Returns company profiles with headcount, industry, location, funding.

```json
{
  "industry": ["Software Development"],
  "location": ["San Francisco"],
  "headcount_range": ["51-200"],
  "page": 1,
  "per_page": 10
}
```

Key filters: `industry`, `location`, `headcount_range`, `company_type`, `founded_year_min`, `founded_year_max`, `keyword`.

Response: `{ "amount": N, "companies": [...] }` — each has `name`, `domain`, `industry`, `headcount_range`, `headcount_exact`, `location`, `description`, `linkedin_link`, `website`, `founded_year`.

### Count Companies by ICP
`POST /api/linkedin/companies/count/`

Estimate the number of companies matching ICP filters.

### Get Lead by LinkedIn URL
`POST /api/linkedin/leads/by_link/`

```json
{ "url": "https://www.linkedin.com/in/username/" }
```

Returns full enriched profile for a specific LinkedIn URL.

### Get Company by LinkedIn URL
`POST /api/linkedin/companies/by_link/`

```json
{ "url": "https://www.linkedin.com/company/company-name/" }
```

Returns full company profile for a specific LinkedIn company URL.

### Email Finder (Generate Email)
`POST /api/linkedin/email_finder/`

AI-powered email discovery from name + domain. Generated emails are automatically validated.

```json
[
  {
    "first_name": "John",
    "last_name": "Doe",
    "domain": "example.com"
  }
]
```

Response: `{ "email": "...", "result": "valid|risky|invalid", "catch_all": bool, "valid_email": "...", "source": "...", "mx_domain": "..." }`

### Email Validator
`POST /api/linkedin/email_validator/`

```json
[{ "email": "john@example.com" }]
```

Response: `{ "result": "valid|invalid|risky", "catch_all": bool, "mx_domain": "...", "exist": "yes|no" }`

### Get User Info
`GET /api/linkedin/user/me/`

Returns current user info and balance.

### Get Transactions
`GET /api/linkedin/transactions/`

Returns list of API usage transactions.

## Usage via curl

```bash
curl -X POST https://api.generect.com/api/linkedin/leads/by_icp/ \
  -H "Authorization: Token $GENERECT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"job_title":["VP Sales"],"location":["United States"],"per_page":5}'
```

## MCP Server (Alternative)

Generect also provides an MCP server for AI tool integrations:
- Remote: `mcp-remote https://mcp.generect.com/mcp --header "Authorization: Bearer Token API_KEY"`
- Local: `npx -y generect-ultimate-mcp@latest` with env `GENERECT_API_KEY`

Tools: `search_leads`, `search_companies`, `generate_email`, `get_lead_by_url`, `health`

## Tips

- `amount: -1` in response means exact count unavailable; iterate pages until empty
- Leads endpoint is live — each request queries LinkedIn in real-time (may take 5-15s)
- Email finder uses AI permutations + validation; `valid` results are safe to send
- Combine lead search → email generation for full prospecting pipeline
- Rate limits apply per API key tier

## [Additional Markdown]

### references/api-filters.md

# Generect API Filter Reference

## Lead Search Filters (`/leads/by_icp/`)

| Filter | Type | Example |
|--------|------|---------|
| `job_title` | string[] | `["CEO", "Founder"]` |
| `location` | string[] | `["United States", "Germany"]` |
| `industry` | string[] | `["Software Development"]` |
| `company_headcount_range` | string[] | `["1-10", "11-50", "51-200", "201-500", "501-1000", "1001-5000", "5001-10000", "10001+"]` |
| `company_name` | string[] | `["Google", "Meta"]` |
| `seniority_level` | string[] | `["Director", "VP", "C-Suite", "Manager"]` |
| `job_function` | string[] | `["Sales", "Marketing", "Engineering"]` |
| `keyword` | string | Free-text search across profiles |
| `page` | int | Pagination (starts at 1) |
| `per_page` | int | Results per page (max 25) |

## Company Search Filters (`/companies/by_icp/`)

| Filter | Type | Example |
|--------|------|---------|
| `industry` | string[] | `["Information Technology"]` |
| `location` | string[] | `["San Francisco"]` |
| `headcount_range` | string[] | `["51-200"]` |
| `company_type` | string[] | `["Privately Held", "Public Company"]` |
| `founded_year_min` | int | `2020` |
| `founded_year_max` | int | `2025` |
| `keyword` | string | Free-text company search |
| `page` | int | Pagination |
| `per_page` | int | Results per page |

## Lead Response Fields

Each lead object contains:
- **Identity:** `full_name`, `first_name`, `last_name`, `headline`, `linkedin_url`
- **Current job:** `job_title`, `company_name`, `company_website`, `company_industry`, `company_headcount_range`, `job_started_on`, `job_description`
- **Company:** `company_city`, `company_country`, `company_state`, `company_location`
- **History:** `jobs[]` (all positions), `educations[]`, `certifications[]`
- **Other:** `skills[]`, `languages[]`, `is_premium`, `is_job_seeker`

## Company Response Fields

Each company object contains:
- **Identity:** `name`, `domain`, `linkedin_link`, `linkedin_id`, `website`
- **Profile:** `description`, `tagline`, `industry`, `company_type`, `founded_year`
- **Size:** `headcount_exact`, `headcount_range`
- **Location:** `hq_city`, `hq_country`, `hq_state`, `hq_street`, `hq_postal_code`
- **Other:** `logo_url`, `specialities[]`, `hashtags[]`, `crunchbase_urn`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vokaplok",
  "slug": "generect",
  "displayName": "Generect API",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770819865257,
    "commit": "https://github.com/openclaw/skills/commit/fa46534d504109bd0862aa0a2b7c9416a2b1e9dc"
  },
  "history": []
}
```

### scripts/generect.sh

```shell
#!/usr/bin/env bash
# generect.sh — Quick CLI wrapper for Generect Live API
# Usage:
#   generect.sh leads '{"job_title":["CEO"],"location":["US"],"per_page":5}'
#   generect.sh companies '{"industry":["SaaS"],"per_page":5}'
#   generect.sh email '{"first_name":"John","last_name":"Doe","domain":"example.com"}'
#   generect.sh validate '{"email":"john@example.com"}'
#   generect.sh lead-url '{"url":"https://linkedin.com/in/someone"}'

set -euo pipefail

BASE="https://api.generect.com/api/linkedin"
AUTH="Authorization: Token ${GENERECT_API_KEY:?Set GENERECT_API_KEY}"

cmd="${1:?Usage: generect.sh <leads|companies|email|validate|lead-url> '<json>'}"
body="${2:?Provide JSON body as second argument}"

case "$cmd" in
  leads)      endpoint="$BASE/leads/by_icp/" ;;
  companies)  endpoint="$BASE/companies/by_icp/" ;;
  email)      endpoint="$BASE/email_finder/" ;;
  validate)   endpoint="$BASE/email_validator/" ;;
  lead-url)   endpoint="$BASE/leads/by_link/" ;;
  *) echo "Unknown command: $cmd" >&2; exit 1 ;;
esac

curl -sS -X POST "$endpoint" \
  -H "$AUTH" \
  -H "Content-Type: application/json" \
  -d "$body"
```

