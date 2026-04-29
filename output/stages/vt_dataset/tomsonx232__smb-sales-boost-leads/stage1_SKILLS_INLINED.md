---
name: smb-sales-boost
description: Query and manage leads from the SMB Sales Boost B2B lead database. Search newly registered businesses, filter by location/industry/keywords, export leads, manage filter presets, and use AI-powered category suggestions. Requires an active SMB Sales Boost subscription (Pro, Platinum, Enterprise, or Agency) and API key.
---

# SMB Sales Boost Skill

This skill enables natural language interaction with the SMB Sales Boost API — a B2B lead generation platform providing access to newly registered small and medium businesses across the United States.

## Setup

The user must provide their API key. Keys have a `smbk_` prefix and are generated from the Dashboard > API tab. The key is passed as a Bearer token in the Authorization header of every request.

**Base URL:** `https://smbsalesboost.com/api/v1`

**Important:** API access requires a Pro, Platinum, Enterprise, or Agency subscription plan.

## Authentication

All requests must include:
```
Authorization: Bearer <API_KEY>
```

If the user hasn't provided their API key yet, ask them for it before making any requests. Store it in a variable for reuse throughout the session.

## Rate Limits

- Exports: 1 per 5 minutes
- Email schedule trigger: 1 per 5 minutes
- AI category suggestions: 5 per minute
- AI keyword generation: 5 per minute
- AI auto-refine enable: 5 per minute
- AI auto-refine disable: 60 per minute
- AI auto-refine status: 60 per minute
- AI keyword status: 60 per minute

Rate limit headers are returned on every response: `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`. If rate limited, check the `Retry-After` header for seconds to wait.

## Two Database Types

SMB Sales Boost has two separate databases with different contact information available:

1. **`home_improvement`** — Home improvement/contractor businesses with **phone numbers**, star ratings, review counts, review snippets, profile URLs, and categories
2. **`other`** — General newly registered businesses with **phone numbers and email addresses**, registered URLs, crawled URLs, short/long descriptions, and redirect status

The Home Improvement database provides phone numbers as the primary contact method. The Other database provides both phone numbers and email addresses, making it ideal for cold email and multi-channel outreach campaigns.

Some filter parameters only work with one database type. The user's account has a default database setting. Always check which database the user wants to query.

---

## Core Endpoints

### 1. Search Leads — `GET /leads`

The primary endpoint. Translates natural language queries into filtered lead searches.

**Key Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `page` | integer | Page number (default: 1) |
| `limit` | integer | Results per page (max 1000, default 100) |
| `database` | string | `home_improvement` or `other` |
| `positiveKeywords` | JSON array string | Keywords to include (OR logic). Supports `*` wildcard for pattern matching (e.g., `["*dental*", "*ortho*"]`). Without wildcards, performs substring matching by default. |
| `negativeKeywords` | JSON array string | Keywords to exclude (AND logic). Also supports `*` wildcard (e.g., `["*franchise*"]`). |
| `orColumns` | JSON array string | Column names to search keywords against |
| `stateInclude` | string | Comma-separated state codes: `CA,NY,TX` |
| `stateExclude` | string | Comma-separated state codes to exclude |
| `cityInclude` | JSON array string | Cities to include |
| `cityExclude` | JSON array string | Cities to exclude |
| `zipInclude` | JSON array string | ZIP codes to include |
| `zipExclude` | JSON array string | ZIP codes to exclude |
| `nameIncludeTerms` | JSON array string | Business name include terms |
| `nameExcludeTerms` | JSON array string | Business name exclude terms |
| `lastUpdatedFrom` | date string | Filter by Last Updated date (after this date) |
| `lastUpdatedTo` | date string | Filter by Last Updated date (before this date) |

**Understanding "Last Updated" — this is critical for finding the freshest leads:**
- **Home Improvement leads:** Last Updated means a new phone number was detected
- **Other leads:** Last Updated means the primary phone number and/or primary email address was updated
- Both databases also include newly added records in this date
- Many businesses launch a website before adding contact info, so the Last Updated date captures when that information first becomes available — making it the primary way to identify the most actionable leads

| Parameter | Type | Description |
|-----------|------|-------------|
| `countryInclude` | JSON array string | Countries to include |
| `countryExclude` | JSON array string | Countries to exclude |
| `sortBy` | string | Field to sort by |
| `sortOrder` | string | `asc` or `desc` (default: `desc`) |

**Wildcard Keyword Tips:**
- Use `*` to match any characters: `"*dental*"` matches "dental clinic", "pediatric dentistry", etc.
- Combine wildcards for compound terms: `"*auto*repair*"` matches "auto body repair", "automotive repair shop", etc.
- Use multiple keyword variations for broader coverage: `["*dental*", "*dentist*", "*orthodont*"]`
- Keywords without wildcards still perform substring matching by default

**Home Improvement Only:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `minStars` / `maxStars` | number | Star rating range |
| `minReviewCount` / `maxReviewCount` | integer | Review count range |
| `categoriesIncludeTerms` / `categoriesExcludeTerms` | JSON array string | Category filters |
| `reviewSnippetIncludeTerms` / `reviewSnippetExcludeTerms` | JSON array string | Review text filters |
| `profileUrlIncludeTerms` / `profileUrlExcludeTerms` | JSON array string | Profile URL filters |

**Other Database Only:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `urlIncludeTerms` / `urlExcludeTerms` | JSON array string | Registered URL filters |
| `crawledUrlIncludeTerms` / `crawledUrlExcludeTerms` | JSON array string | Crawled URL filters |
| `descriptionIncludeTerms` / `descriptionExcludeTerms` | JSON array string | Short description filters |
| `descriptionLongIncludeTerms` / `descriptionLongExcludeTerms` | JSON array string | Long description filters |
| `emailPrimaryInclude` / `emailPrimaryExclude` | JSON array string | Primary email filters |
| `phonePrimaryInclude` / `phonePrimaryExclude` | JSON array string | Primary phone filters |
| `redirectFilter` | string | `yes` or `no` — filter by redirect status |

**Important:** At least one positive filter is required (positiveKeywords or any column-specific include terms).

**Response includes:** `leads` array, `totalCount`, `page`, `limit`, `databaseType`

**Lead fields:** `id`, `companyName`, `state`, `city`, `zip`, `phone`, `email`, `categories`, `lastUpdated` (phone/email masked for free users). The `lastUpdated` field indicates when contact information was last detected or updated — this is the best indicator of lead freshness and actionability.

### 2. Export Leads — `POST /leads/export`

Export filtered leads as CSV, JSON, or XLSX files.

**Request body:**
```json
{
  "database": "home_improvement" | "other",
  "filters": { /* same filter params as GET /leads */ },
  "selectedIds": [1, 2, 3],  // alternative to filters
  "formatId": 123  // optional export format template ID
}
```

**Response:** `files` array (with base64-encoded data), `leadCount`, `exportId`, `databaseType`

Rate limited: 1 export per 5 minutes, max 10,000 leads per export.

### 3. Filter Presets — `/filter-presets`

- `GET /filter-presets` — List all saved presets
- `POST /filter-presets` — Create a preset (requires `name` and `filters` object)
- `DELETE /filter-presets/{id}` — Delete a preset

### 4. Keyword Lists — `/keyword-lists`

- `GET /keyword-lists` — List all keyword lists
- `POST /keyword-lists` — Create (requires `name`, optional `keywords` and `negativeKeywords` arrays)
- `PUT /keyword-lists/{id}` — Update
- `DELETE /keyword-lists/{id}` — Delete

### 5. Email Schedules — `/email-schedules`

- `GET /email-schedules` — List schedules
- `POST /email-schedules` — Create (requires `name`, `filterPresetId`, `intervalValue`, `intervalUnit`)
- `PATCH /email-schedules/{id}` — Update (supports `isActive` toggle)
- `DELETE /email-schedules/{id}` — Delete
- `POST /email-schedules/{id}/trigger` — Manually trigger an active schedule to send immediately (rate limited: 1 per 5 minutes)

### 6. Export Formats — `/export-formats`

- `GET /export-formats` — List custom export formats
- `POST /export-formats` — Create (requires `name`, supports `fileType`, `fieldMappings`, split settings)
- `GET /export-formats/{id}` — Get specific format
- `PATCH /export-formats/{id}` — Update
- `DELETE /export-formats/{id}` — Delete
- `POST /export-formats/{id}/set-default` — Set as default

### 7. Export History — `/export-history`

- `GET /export-history` — List past exports (optional `limit` param, default 50)
- `GET /export-history/{id}/download` — Re-download (expires after 7 days)

### 8. AI Features

**`POST /ai/suggest-categories`** — Get AI category suggestions based on company profile.

Required: `companyName`, `companyDescription`, `productService`
Optional: `companyWebsite`, `smbType`, `excludeCategories`

**`POST /ai/generate-keywords`** — Trigger async keyword generation based on profile and target categories.

**`GET /ai/keyword-status`** — Check the status of keyword generation jobs. Use this to poll for completion after triggering keyword generation.

**AI Auto-Refine** — Automatically refine keyword lists using AI:

- `POST /ai/auto-refine/enable` — Enable auto-refine for a keyword list (requires `listId`)
- `POST /ai/auto-refine/disable` — Disable auto-refine for a keyword list (requires `listId`)
- `GET /ai/auto-refine/status` — Check auto-refine status (optional `listId` query param to filter by specific list)

### 9. Export Blacklist — `/export-blacklist`

- `GET /export-blacklist` — List blacklisted entries
- `POST /export-blacklist` — Add entry (single or batch via `entries` array)
- `DELETE /export-blacklist/{id}` — Remove entry

### 10. Account

- `GET /me` — Get user profile (subscription, settings, onboarding status)
- `PATCH /me` — Update profile (firstName, lastName, companyName, companyWebsite)
- `GET /settings/database` — Check current database type and switch availability
- `POST /settings/switch-database` — Switch between databases (has cooldown)

---

## Natural Language Translation Guide

When users make natural language requests, translate them into API calls. Use multiple wildcard keyword variations to cast a wider net — keywords are matched via OR logic so more variations means better coverage:

| User Says | API Call |
|-----------|---------|
| "Find new dental practices in Texas" | `GET /leads?positiveKeywords=["*dental*","*dentist*","*orthodont*"]&stateInclude=TX` |
| "Search for med spas and aesthetics businesses in Florida" | `GET /leads?positiveKeywords=["*med*spa*","*medical*spa*","*aesthet*","*botox*","*medspa*"]&stateInclude=FL` |
| "Show me auto repair shops in Chicago updated this week" | `GET /leads?positiveKeywords=["*auto*repair*","*body*shop*","*mechanic*","*oil*change*","*brake*"]&cityInclude=["Chicago"]&lastUpdatedFrom=2026-02-14` |
| "Find pet grooming businesses in California, exclude boarding" | `GET /leads?positiveKeywords=["*pet*groom*","*dog*groom*","*pet*salon*"]&negativeKeywords=["*boarding*","*kennel*"]&stateInclude=CA` |
| "Get bakeries and catering companies in New York" | `GET /leads?positiveKeywords=["*bakery*","*bake*shop*","*cater*","*pastry*","*cake*"]&stateInclude=NY` |
| "Find fitness studios in Georgia and North Carolina" | `GET /leads?positiveKeywords=["*fitness*","*gym*","*yoga*","*pilates*","*crossfit*"]&stateInclude=GA,NC` |
| "Get 50 leads with high ratings" | `GET /leads?limit=50&minStars=4` (home_improvement only) |
| "Export all my filtered results" | `POST /leads/export` with current filters |
| "What categories should I target?" | `POST /ai/suggest-categories` |
| "Save this search as 'FL Med Spas'" | `POST /filter-presets` |
| "Show my recent exports" | `GET /export-history` |
| "What plan am I on?" | `GET /me` |
| "Exclude these domains from exports" | `POST /export-blacklist` |
| "Enable auto-refine on my keyword list" | `POST /ai/auto-refine/enable` with `listId` |
| "Check on my keyword generation" | `GET /ai/keyword-status` |
| "Send my scheduled email now" | `POST /email-schedules/{id}/trigger` |

## Building API Requests

Use the included `smb_api.py` script for all API calls. It handles authentication, URL encoding, response parsing, and safe file export in a single reusable file. **Do not use shell commands like `curl`** — constructing shell commands from user-provided input risks shell injection vulnerabilities.

### Usage

```bash
python smb_api.py <API_KEY> <METHOD> <ENDPOINT> [--params '{"key":"value"}'] [--body '{"key":"value"}'] [--output-dir /path/to/dir]
```

### Examples

```bash
# Search for med spas in Florida using wildcard keywords (OR logic)
python smb_api.py smbk_xxx GET /leads --params '{"positiveKeywords":"[\"*med*spa*\",\"*medical*spa*\",\"*aesthet*\",\"*botox*\",\"*medspa*\"]","stateInclude":"FL","limit":"25"}'

# Find auto shops in multiple states, exclude franchises
python smb_api.py smbk_xxx GET /leads --params '{"positiveKeywords":"[\"*auto*repair*\",\"*body*shop*\",\"*mechanic*\",\"*tire*\",\"*oil*change*\"]","negativeKeywords":"[\"*franchise*\",\"*jiffy*\"]","stateInclude":"GA,FL,NC,SC,TN","limit":"50"}'

# Search for recently updated dental leads in Texas
python smb_api.py smbk_xxx GET /leads --params '{"positiveKeywords":"[\"*dental*\",\"*dentist*\",\"*orthodont*\",\"*oral*surg*\"]","stateInclude":"TX","lastUpdatedFrom":"2026-02-14"}'

# Get account info
python smb_api.py smbk_xxx GET /me

# Export pet industry leads (files saved automatically to --output-dir)
python smb_api.py smbk_xxx POST /leads/export --body '{"database":"other","filters":{"positiveKeywords":["*pet*groom*","*veterinar*","*dog*train*","*pet*board*"],"stateInclude":"CA,OR,WA"}}'

# AI category suggestions for a fitness equipment distributor
python smb_api.py smbk_xxx POST /ai/suggest-categories --body '{"companyName":"FitPro Supply","companyDescription":"Commercial fitness equipment distributor","productService":"Gym equipment, treadmills, weight systems"}'

# Create a filter preset for bakery/catering leads
python smb_api.py smbk_xxx POST /filter-presets --body '{"name":"NY Bakeries","filters":{"positiveKeywords":["*bakery*","*bake*shop*","*cater*","*pastry*"],"stateInclude":"NY"}}'

# Enable AI auto-refine on a keyword list
python smb_api.py smbk_xxx POST /ai/auto-refine/enable --body '{"listId":42}'

# Check auto-refine status for a specific list
python smb_api.py smbk_xxx GET /ai/auto-refine/status --params '{"listId":"42"}'

# Check keyword generation job status
python smb_api.py smbk_xxx GET /ai/keyword-status

# Manually trigger an email schedule
python smb_api.py smbk_xxx POST /email-schedules/15/trigger

# Delete a filter preset
python smb_api.py smbk_xxx DELETE /filter-presets/42
```

The script outputs JSON to stdout and rate limit headers to stderr. For export requests, files are automatically saved with sanitized filenames.

**Remember:**
- Use multiple wildcard keyword variations to cast a wider net (e.g., `["*dental*", "*dentist*", "*orthodont*"]` not just `["dental"]`) — keywords are matched via OR logic
- Use `*` for flexible pattern matching: `"*auto*repair*"` matches "auto body repair", "automotive repair shop", etc.
- JSON array parameters should be serialized as strings inside the `--params` JSON
- At least one positive filter is required for lead searches
- Check which database the user needs before applying database-specific filters
- Home Improvement database provides phone numbers; Other database provides phone numbers and email addresses
- Phone and email are masked for free-tier users
- Present results in a clean, readable table format

## Security

This skill addresses two specific agent execution risks: **shell injection** from constructing CLI commands with user input, and **arbitrary file writes** from unsanitized API-provided filenames.

**Shell injection prevention:** The `smb_api.py` script uses Python's `requests` library for all HTTP calls. User-provided search terms, locations, and other inputs are passed as structured function arguments — never interpolated into shell command strings. This eliminates the shell injection vector that exists when agents construct `curl` commands from user input.

**Path traversal prevention in exports:** The `/leads/export` endpoint returns base64-encoded files with an API-provided `fileName` field. A malicious or corrupted filename (e.g., `../../etc/passwd`) could write files to arbitrary locations. The script enforces three safeguards:
1. **Basename extraction:** `os.path.basename()` strips all directory components — `../../etc/passwd` becomes `passwd`
2. **Extension validation:** Only `.csv`, `.json`, and `.xlsx` extensions are allowed; anything else defaults to `.csv`
3. **Scoped output directory:** Files are written only to the designated output directory (`/mnt/user-data/outputs/` by default), never to user-specified or API-specified paths

**API key handling:** The key is passed as a CLI argument and sent only in the Authorization header. It is never logged, written to files, or included in error output.

## Error Handling

| Status | Meaning |
|--------|---------|
| 400 | Bad request — check parameters |
| 401 | Invalid or missing API key |
| 403 | Active subscription required |
| 404 | Resource not found |
| 429 | Rate limited — check `Retry-After` header |
| 500 | Server error |

All errors return: `{ "error": "error_code", "message": "Human-readable message" }`

## [Additional Markdown]

### README.md

# SMB Sales Boost — Claude Skill

A Claude skill that lets subscribers query the SMB Sales Boost lead database using natural language. Search, filter, and export newly registered small and medium businesses across the United States with comprehensive company data including contact information, location, and AI-enriched categories.

## Installation

Place the `smb-sales-boost/` folder in your Claude skills directory:

```
/mnt/skills/user/smb-sales-boost/
├── SKILL.md          # Skill instructions for Claude
├── smb_api.py        # Reusable API client (handles all endpoints + safe exports)
├── openapi.json      # Full OpenAPI 3.1 specification (reference)
└── README.md         # This file
```

## Requirements

- Active SMB Sales Boost subscription: **Pro**, **Platinum**, **Enterprise**, or **Agency**
- API key generated from Dashboard > API tab (keys start with `smbk_`)
- Base URL: `https://smbsalesboost.com/api/v1`

## Two Databases

SMB Sales Boost provides two separate lead databases with different contact information:

- **Home Improvement** (`home_improvement`) — Home improvement/contractor businesses with **phone numbers**, star ratings, review counts, review snippets, profile URLs, and categories
- **Other** (`other`) — General newly registered businesses with **phone numbers and email addresses**, registered URLs, crawled URLs, descriptions, and redirect status

The Home Improvement database provides phone numbers as the primary contact method. The Other database provides both phone numbers and email addresses, making it ideal for cold email and multi-channel outreach campaigns.

Each database has different filterable fields. Users can switch between databases (with a cooldown period).

## What Users Can Do

Once the skill is installed, users can interact with SMB Sales Boost in natural language:

- **Search with wildcards:** "Find new dental practices in Texas" → searches `["*dental*", "*dentist*", "*orthodont*"]`
- **Multi-keyword search:** "Search for med spas, wellness clinics, and aesthetics businesses in California"
- **Filter by location:** "Show me businesses in Miami and Orlando"
- **Filter by rating:** "Find contractors with at least 4 stars in Phoenix" (home_improvement only)
- **Find fresh leads:** "Show me leads updated in the last week" (uses the Last Updated date — the best indicator of lead freshness)
- **Exclude terms:** "Find new bakeries in NYC but exclude pizza and franchise"
- **Export data:** "Export these leads as a CSV"
- **Manage filter presets:** "Save this search as 'FL Med Spas'"
- **Manage keyword lists:** "Create a keyword list for pet industry leads"
- **AI auto-refine:** "Enable auto-refine on my keyword list" — let AI continuously improve keyword lists
- **Set up email schedules:** "Email me new auto shop leads in Georgia every day"
- **Trigger email manually:** "Send my scheduled email now"
- **AI suggestions:** "What categories should I target for my fitness equipment business?"
- **AI keywords:** "Generate keywords for my business"
- **Check AI job status:** "Check on my keyword generation"
- **Manage blacklist:** "Exclude example.com from future exports"
- **Account info:** "What subscription plan am I on?"

## Wildcard Keywords

The `positiveKeywords` and `negativeKeywords` parameters support `*` wildcard for flexible pattern matching:

- `"*dental*"` — matches "dental clinic", "pediatric dentistry", "dental lab", etc.
- `"*auto*repair*"` — matches "auto body repair", "automotive repair shop", etc.
- `"*med*spa*"` — matches "med spa", "medical spa", "medspa services", etc.

Use multiple variations for broader coverage — keywords are matched via OR logic:

```json
["*pet*groom*", "*dog*groom*", "*pet*salon*", "*mobile*groom*"]
```

Keywords without wildcards perform substring matching by default.

## Understanding "Last Updated"

The `lastUpdated` field is the primary way to identify the freshest, most actionable leads:

- **Home Improvement leads:** Last Updated means a new phone number was detected
- **Other leads:** Last Updated means the primary phone number and/or primary email address was updated
- Also includes newly added records
- Many businesses launch a website before adding contact info, so the Last Updated date captures when that information first becomes available

## Example Conversations

```
User: I sell commercial cleaning supplies. Find me newly registered 
      cleaning businesses in Florida and Georgia updated in the last 7 days.

Claude: [Calls GET /leads with 
         positiveKeywords=["*clean*service*","*janitorial*","*maid*service*","*pressure*wash*"],
         stateInclude=FL,GA, lastUpdatedFrom=2026-02-14]

I found 287 cleaning-related businesses in Florida and Georgia updated 
in the last week. Here are the first 10:

| Company Name               | City         | State | Phone        | Email                    | Last Updated |
|----------------------------|--------------|-------|--------------|--------------------------|--------------|
| Sparkle Clean Services LLC | Jacksonville | FL    | 904-555-0189 | info@sparkleclean.com    | 2026-02-19   |
| Fresh Start Janitorial     | Atlanta      | GA    | 678-555-0234 | contact@freshstartjn.com | 2026-02-18   |
| ...                        | ...          | ...   | ...          | ...                      | ...          |

Would you like me to export all 287 results, narrow the search,
or save this as a filter preset?
```

```
User: Now find me pet grooming and veterinary businesses in Texas,
      but exclude anything related to boarding or kennels.

Claude: [Calls GET /leads with 
         positiveKeywords=["*pet*groom*","*veterinar*","*vet*clinic*","*animal*hospital*"],
         negativeKeywords=["*boarding*","*kennel*","*pet*hotel*"],
         stateInclude=TX]

I found 156 pet grooming and veterinary businesses in Texas 
(excluding boarding/kennel businesses). Here are the first 10:
...
```

```
User: Enable auto-refine on my "TX Pet Services" keyword list.

Claude: [Calls GET /keyword-lists to find the list ID, then 
         POST /ai/auto-refine/enable with listId=42]

Auto-refine is now enabled on your "TX Pet Services" keyword list (ID 42). 
The AI will continuously refine your keywords to improve lead matching. 
You can check the status anytime or disable it later.
```

## Rate Limits

- Exports: 1 per 5 minutes, max 10,000 leads per export
- Email schedule trigger: 1 per 5 minutes
- AI category suggestions: 5 per minute
- AI keyword generation: 5 per minute
- AI auto-refine enable: 5 per minute
- AI auto-refine disable/status: 60 per minute
- AI keyword status: 60 per minute

## API Coverage

The skill covers all 35 SMB Sales Boost API endpoints:

| Feature | Endpoints | Operations |
|---------|-----------|------------|
| User Profile | `/me` | Get, Update |
| Lead Search | `/leads` | Search with filters |
| Lead Export | `/leads/export` | Export to CSV/JSON/XLSX |
| Filter Presets | `/filter-presets` | List, Create, Delete |
| Keyword Lists | `/keyword-lists` | List, Create, Update, Delete |
| Email Schedules | `/email-schedules` | List, Create, Update, Delete, Trigger |
| Export Formats | `/export-formats` | List, Create, Get, Update, Delete, Set Default |
| Export History | `/export-history` | List, Download |
| Database Settings | `/settings/database`, `/settings/switch-database` | Get, Switch |
| AI Categories | `/ai/suggest-categories` | Suggest categories |
| AI Keywords | `/ai/generate-keywords`, `/ai/keyword-status` | Generate, Check status |
| AI Auto-Refine | `/ai/auto-refine/enable`, `/ai/auto-refine/disable`, `/ai/auto-refine/status` | Enable, Disable, Check status |
| Export Blacklist | `/export-blacklist` | List, Add, Remove |

## Security

This skill addresses two specific agent execution risks identified by security scanning:

**1. Shell injection prevention:** All API requests go through the included `smb_api.py` client using Python's `requests` library. User-provided search terms, locations, and other inputs are passed as structured function arguments — never interpolated into shell command strings. This eliminates the shell injection vector that exists when agents construct `curl` commands from user input.

**2. Path traversal prevention in exports:** The `/leads/export` endpoint returns base64-encoded files with an API-provided `fileName` field. The script sanitizes all filenames before writing:
- Strips directory components via `os.path.basename()` (e.g., `../../etc/passwd` → `passwd`)
- Validates file extension against an allowlist (`.csv`, `.json`, `.xlsx` only)
- Writes only to a designated safe output directory — never to API-specified or user-specified paths

**3. API key protection:** Keys are passed as CLI arguments and sent only in the Authorization header — never logged, written to files, or included in error output.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tomsonx232",
  "slug": "smb-sales-boost-leads",
  "displayName": "SMB Sales Boost — B2B Lead Database of SMBs for Cold Outreach & GTM",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771704014983,
    "commit": "https://github.com/openclaw/skills/commit/ebac51c94dfd9f514a5cb964c6e212918394224c"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771673456406,
      "commit": "https://github.com/openclaw/skills/commit/8c67e727f85e9d1ca14c25192ab5e920172510b6"
    }
  ]
}
```

### openapi.json

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "SMB Sales Boost API",
    "version": "1.0.0",
    "description": "REST API for SMB Sales Boost — a B2B lead generation platform providing access to newly registered small and medium businesses across the United States. Search, filter, and export leads with comprehensive company data including contact information, location, and AI-enriched categories. API access requires a Pro, Platinum, Enterprise, or Agency subscription plan. A Model Context Protocol (MCP) server is also available at https://smbsalesboost.com/mcp for AI assistant integration — see https://smbsalesboost.com/docs/api/mcp-server for details.",
    "contact": {
      "name": "SMB Sales Boost Support",
      "email": "support@smbsalesboost.com",
      "url": "https://smbsalesboost.com/support"
    },
    "termsOfService": "https://smbsalesboost.com/terms-of-service",
    "license": {
      "name": "Proprietary"
    }
  },
  "servers": [
    {
      "url": "https://smbsalesboost.com/api/v1",
      "description": "Production"
    }
  ],
  "security": [
    {
      "BearerAuth": []
    }
  ],
  "tags": [
    { "name": "User Profile", "description": "View and update your account profile" },
    { "name": "Leads", "description": "Search, filter, and export leads from the database" },
    { "name": "Filter Presets", "description": "Save and manage reusable filter configurations" },
    { "name": "Keyword Lists", "description": "Manage keyword lists for targeted lead searching" },
    { "name": "Email Schedules", "description": "Automated email delivery of leads matching your filters" },
    { "name": "Export Formats", "description": "Customize export column layouts and file settings" },
    { "name": "Export History", "description": "View and re-download past exports" },
    { "name": "Account Settings", "description": "Database switching and account configuration" },
    { "name": "AI Features", "description": "AI-powered category suggestions and keyword generation" },
    { "name": "Export Blacklist", "description": "Manage leads excluded from future exports" }
  ],
  "paths": {
    "/me": {
      "get": {
        "tags": ["User Profile"],
        "operationId": "getUserProfile",
        "summary": "Get your profile",
        "description": "Retrieve your user profile including subscription details, account settings, and onboarding status.",
        "responses": {
          "200": {
            "description": "User profile retrieved successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": { "$ref": "#/components/schemas/UserProfile" }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "404": { "$ref": "#/components/responses/NotFound" }
        }
      },
      "patch": {
        "tags": ["User Profile"],
        "operationId": "updateUserProfile",
        "summary": "Update your profile",
        "description": "Update your profile fields. Only provided fields are updated. Allowed fields: firstName, lastName, companyName, companyWebsite.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "firstName": { "type": "string", "example": "John" },
                  "lastName": { "type": "string", "example": "Doe" },
                  "companyName": { "type": "string", "example": "Acme Corp" },
                  "companyWebsite": { "type": "string", "example": "https://acme.com" }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Profile updated successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": { "$ref": "#/components/schemas/UserProfileBasic" }
                  }
                }
              }
            }
          },
          "400": { "$ref": "#/components/responses/BadRequest" },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      }
    },
    "/leads": {
      "get": {
        "tags": ["Leads"],
        "operationId": "searchLeads",
        "summary": "Search and filter leads",
        "description": "Search the lead database with keyword filters, location filters, and other criteria. Requires at least one positive filter (positiveKeywords or column-specific include terms). Uses a two-phase filtering model: Phase 1 (Include) combines all positive keywords with OR logic, Phase 2 (Exclude) removes matches via AND logic.\n\nTwo Database Types: The 'home_improvement' database contains contractor and home service businesses with phone numbers as the available contact method. The 'other' database contains all other business types (e.g., accounting firms, marketing agencies, medical practices) with both phone numbers and email addresses as available contact methods.\n\nWildcard Pattern Matching: All keyword and term parameters support `*` as a wildcard character that matches any sequence of characters. For example, `*account*` matches 'accounting', 'accountant', 'accounting firm', etc. Multiple wildcards in a single term let you match compound phrases: `*book*keep*` matches 'bookkeeping', 'bookkeeper services', etc. Other examples: `*market*agency*`, `*tax*prep*`. Keywords without wildcards perform substring matching by default (equivalent to wrapping in `*...*`).",
        "parameters": [
          { "name": "page", "in": "query", "schema": { "type": "integer", "default": 1 }, "description": "Page number" },
          { "name": "limit", "in": "query", "schema": { "type": "integer", "default": 100, "maximum": 1000 }, "description": "Results per page (max 1000)" },
          { "name": "database", "in": "query", "schema": { "type": "string", "enum": ["home_improvement", "other"] }, "description": "Database type. 'home_improvement' contains contractors/home service businesses (phone numbers only). 'other' contains all other business types (phone numbers and email addresses). Defaults to your account setting." },
          { "name": "positiveKeywords", "in": "query", "schema": { "type": "string" }, "description": "JSON array of keywords to include. Matched via OR across default columns. Supports * wildcard for flexible pattern matching (e.g., [\"*account*\", \"*book*keep*\", \"*tax*prep*\"]). Keywords without wildcards perform substring matching by default." },
          { "name": "negativeKeywords", "in": "query", "schema": { "type": "string" }, "description": "JSON array of keywords to exclude. Checked against same columns as positive keywords. Supports * wildcard (e.g., [\"*franchise*\"])." },
          { "name": "orColumns", "in": "query", "schema": { "type": "string" }, "description": "JSON array of column names for keyword matching. Overrides defaults for both positive and negative keywords." },
          { "name": "stateInclude", "in": "query", "schema": { "type": "string" }, "description": "Comma-separated US state codes to include (e.g. CA,NY,TX)" },
          { "name": "stateExclude", "in": "query", "schema": { "type": "string" }, "description": "Comma-separated US state codes to exclude" },
          { "name": "cityInclude", "in": "query", "schema": { "type": "string" }, "description": "JSON array of cities to include" },
          { "name": "cityExclude", "in": "query", "schema": { "type": "string" }, "description": "JSON array of cities to exclude" },
          { "name": "zipInclude", "in": "query", "schema": { "type": "string" }, "description": "JSON array of ZIP codes to include" },
          { "name": "zipExclude", "in": "query", "schema": { "type": "string" }, "description": "JSON array of ZIP codes to exclude" },
          { "name": "nameIncludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of business name include terms" },
          { "name": "nameExcludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of business name exclude terms" },
          { "name": "sortBy", "in": "query", "schema": { "type": "string" }, "description": "Field to sort by" },
          { "name": "sortOrder", "in": "query", "schema": { "type": "string", "enum": ["asc", "desc"], "default": "desc" }, "description": "Sort direction" },
          { "name": "minStars", "in": "query", "schema": { "type": "number" }, "description": "Minimum star rating (home_improvement only)" },
          { "name": "maxStars", "in": "query", "schema": { "type": "number" }, "description": "Maximum star rating (home_improvement only)" },
          { "name": "minReviewCount", "in": "query", "schema": { "type": "integer" }, "description": "Minimum review count (home_improvement only)" },
          { "name": "maxReviewCount", "in": "query", "schema": { "type": "integer" }, "description": "Maximum review count (home_improvement only)" },
          { "name": "categoriesIncludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of category include terms (home_improvement only)" },
          { "name": "categoriesExcludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of category exclude terms (home_improvement only)" },
          { "name": "reviewSnippetIncludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of review snippet include terms (home_improvement only)" },
          { "name": "reviewSnippetExcludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of review snippet exclude terms (home_improvement only)" },
          { "name": "profileUrlIncludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of profile URL include terms (home_improvement only)" },
          { "name": "profileUrlExcludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of profile URL exclude terms (home_improvement only)" },
          { "name": "urlIncludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of registered URL include terms (other only)" },
          { "name": "urlExcludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of registered URL exclude terms (other only)" },
          { "name": "crawledUrlIncludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of crawled URL include terms (other only)" },
          { "name": "crawledUrlExcludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of crawled URL exclude terms (other only)" },
          { "name": "descriptionIncludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of short description include terms (other only)" },
          { "name": "descriptionExcludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of short description exclude terms (other only)" },
          { "name": "descriptionLongIncludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of long description include terms (other only)" },
          { "name": "descriptionLongExcludeTerms", "in": "query", "schema": { "type": "string" }, "description": "JSON array of long description exclude terms (other only)" },
          { "name": "emailPrimaryInclude", "in": "query", "schema": { "type": "string" }, "description": "JSON array of primary email include terms (other only)" },
          { "name": "emailPrimaryExclude", "in": "query", "schema": { "type": "string" }, "description": "JSON array of primary email exclude terms (other only)" },
          { "name": "phonePrimaryInclude", "in": "query", "schema": { "type": "string" }, "description": "JSON array of primary phone include terms (other only)" },
          { "name": "phonePrimaryExclude", "in": "query", "schema": { "type": "string" }, "description": "JSON array of primary phone exclude terms (other only)" },
          { "name": "redirectFilter", "in": "query", "schema": { "type": "string", "enum": ["yes", "no"] }, "description": "Filter by redirect status (other only)" },
          { "name": "lastUpdatedFrom", "in": "query", "schema": { "type": "string", "format": "date" }, "description": "Filter leads by Last Updated date (after this date). For Home Improvement leads, Last Updated means a new phone number was detected. For Other leads, it means the primary phone number and/or primary email address was updated. Also includes newly added records. This is the primary way to identify the freshest leads — many businesses launch a website before adding contact info, so Last Updated captures when that information first becomes available." },
          { "name": "lastUpdatedTo", "in": "query", "schema": { "type": "string", "format": "date" }, "description": "Filter leads by Last Updated date (before this date)." },
          { "name": "countryInclude", "in": "query", "schema": { "type": "string" }, "description": "JSON array of countries to include" },
          { "name": "countryExclude", "in": "query", "schema": { "type": "string" }, "description": "JSON array of countries to exclude" }
        ],
        "responses": {
          "200": {
            "description": "Leads matching the search criteria",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "object",
                      "properties": {
                        "leads": {
                          "type": "array",
                          "items": { "$ref": "#/components/schemas/Lead" }
                        },
                        "totalCount": { "type": "integer", "description": "Total matching leads before pagination" },
                        "page": { "type": "integer" },
                        "limit": { "type": "integer" },
                        "databaseType": { "type": "string", "enum": ["home_improvement", "other"] }
                      }
                    }
                  }
                }
              }
            }
          },
          "400": { "$ref": "#/components/responses/BadRequest" },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      }
    },
    "/leads/export": {
      "post": {
        "tags": ["Leads"],
        "operationId": "exportLeads",
        "summary": "Export leads to CSV/JSON/XLSX",
        "description": "Export leads matching your filters as downloadable files. Supports CSV, JSON, and XLSX formats. Free tier users have limited exports; Pro+ users get unlimited exports up to 10,000 leads per export. Rate limited to 1 export per 5 minutes.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "database": { "type": "string", "enum": ["home_improvement", "other"] },
                  "filters": {
                    "type": "object",
                    "description": "Same filter parameters as GET /leads (positiveKeywords, negativeKeywords, stateInclude, etc.)"
                  },
                  "selectedIds": {
                    "type": "array",
                    "items": { "type": "integer" },
                    "description": "Specific lead IDs to export (alternative to filters)"
                  },
                  "formatId": {
                    "type": "integer",
                    "description": "Export format template ID. Uses default format if not specified."
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Export generated successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "object",
                      "properties": {
                        "files": {
                          "type": "array",
                          "items": {
                            "type": "object",
                            "properties": {
                              "fileName": { "type": "string" },
                              "fileType": { "type": "string" },
                              "data": { "type": "string", "description": "Base64-encoded file content" },
                              "size": { "type": "integer" }
                            }
                          }
                        },
                        "leadCount": { "type": "integer" },
                        "exportId": { "type": "integer" },
                        "databaseType": { "type": "string" }
                      }
                    }
                  }
                }
              }
            }
          },
          "400": { "$ref": "#/components/responses/BadRequest" },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "429": { "$ref": "#/components/responses/RateLimited" }
        }
      }
    },
    "/filter-presets": {
      "get": {
        "tags": ["Filter Presets"],
        "operationId": "listFilterPresets",
        "summary": "List your filter presets",
        "description": "Retrieve all saved filter presets for your account.",
        "responses": {
          "200": {
            "description": "Filter presets retrieved",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "array",
                      "items": { "$ref": "#/components/schemas/FilterPreset" }
                    }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      },
      "post": {
        "tags": ["Filter Presets"],
        "operationId": "createFilterPreset",
        "summary": "Create a filter preset",
        "description": "Save a new reusable filter configuration.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": { "$ref": "#/components/schemas/FilterPresetInput" }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Filter preset created",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": { "$ref": "#/components/schemas/FilterPreset" }
                  }
                }
              }
            }
          },
          "400": { "$ref": "#/components/responses/BadRequest" },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      }
    },
    "/filter-presets/{id}": {
      "delete": {
        "tags": ["Filter Presets"],
        "operationId": "deleteFilterPreset",
        "summary": "Delete a filter preset",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "integer" } }
        ],
        "responses": {
          "200": { "$ref": "#/components/responses/DeleteSuccess" },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "404": { "$ref": "#/components/responses/NotFound" }
        }
      }
    },
    "/keyword-lists": {
      "get": {
        "tags": ["Keyword Lists"],
        "operationId": "listKeywordLists",
        "summary": "List your keyword lists",
        "description": "Retrieve all saved keyword lists.",
        "responses": {
          "200": {
            "description": "Keyword lists retrieved",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "array",
                      "items": { "$ref": "#/components/schemas/KeywordList" }
                    }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      },
      "post": {
        "tags": ["Keyword Lists"],
        "operationId": "createKeywordList",
        "summary": "Create a keyword list",
        "description": "Create a new keyword list with include and exclude keywords.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": { "$ref": "#/components/schemas/KeywordListInput" }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Keyword list created",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": { "$ref": "#/components/schemas/KeywordList" }
                  }
                }
              }
            }
          },
          "400": { "$ref": "#/components/responses/BadRequest" },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      }
    },
    "/keyword-lists/{id}": {
      "put": {
        "tags": ["Keyword Lists"],
        "operationId": "updateKeywordList",
        "summary": "Update a keyword list",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "integer" } }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": { "$ref": "#/components/schemas/KeywordListInput" }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Keyword list updated",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": { "$ref": "#/components/schemas/KeywordList" }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "404": { "$ref": "#/components/responses/NotFound" }
        }
      },
      "delete": {
        "tags": ["Keyword Lists"],
        "operationId": "deleteKeywordList",
        "summary": "Delete a keyword list",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "integer" } }
        ],
        "responses": {
          "200": { "$ref": "#/components/responses/DeleteSuccess" },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "404": { "$ref": "#/components/responses/NotFound" }
        }
      }
    },
    "/email-schedules": {
      "get": {
        "tags": ["Email Schedules"],
        "operationId": "listEmailSchedules",
        "summary": "List your email schedules",
        "description": "Retrieve all configured email delivery schedules.",
        "responses": {
          "200": {
            "description": "Email schedules retrieved",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "array",
                      "items": { "$ref": "#/components/schemas/EmailSchedule" }
                    }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      },
      "post": {
        "tags": ["Email Schedules"],
        "operationId": "createEmailSchedule",
        "summary": "Create an email schedule",
        "description": "Set up automated email delivery of leads matching a filter preset. Requires an active subscription.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": { "$ref": "#/components/schemas/EmailScheduleInput" }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Email schedule created",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": { "$ref": "#/components/schemas/EmailSchedule" }
                  }
                }
              }
            }
          },
          "400": { "$ref": "#/components/responses/BadRequest" },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "403": { "$ref": "#/components/responses/Forbidden" }
        }
      }
    },
    "/email-schedules/{id}": {
      "patch": {
        "tags": ["Email Schedules"],
        "operationId": "updateEmailSchedule",
        "summary": "Update an email schedule",
        "description": "Update schedule settings. Only provided fields are updated.",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "integer" } }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": { "$ref": "#/components/schemas/EmailScheduleUpdate" }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Email schedule updated",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": { "$ref": "#/components/schemas/EmailSchedule" }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "403": { "$ref": "#/components/responses/Forbidden" },
          "404": { "$ref": "#/components/responses/NotFound" }
        }
      },
      "delete": {
        "tags": ["Email Schedules"],
        "operationId": "deleteEmailSchedule",
        "summary": "Delete an email schedule",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "integer" } }
        ],
        "responses": {
          "200": { "$ref": "#/components/responses/DeleteSuccess" },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "404": { "$ref": "#/components/responses/NotFound" }
        }
      }
    },
    "/export-formats": {
      "get": {
        "tags": ["Export Formats"],
        "operationId": "listExportFormats",
        "summary": "List your export formats",
        "description": "Retrieve all custom export format templates.",
        "responses": {
          "200": {
            "description": "Export formats retrieved",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "array",
                      "items": { "$ref": "#/components/schemas/ExportFormat" }
                    }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      },
      "post": {
        "tags": ["Export Formats"],
        "operationId": "createExportFormat",
        "summary": "Create an export format",
        "description": "Create a custom export format template with column mapping and file settings.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": { "$ref": "#/components/schemas/ExportFormatInput" }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Export format created",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": { "$ref": "#/components/schemas/ExportFormat" }
                  }
                }
              }
            }
          },
          "400": { "$ref": "#/components/responses/BadRequest" },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      }
    },
    "/export-formats/{id}": {
      "get": {
        "tags": ["Export Formats"],
        "operationId": "getExportFormat",
        "summary": "Get an export format",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "integer" } }
        ],
        "responses": {
          "200": {
            "description": "Export format retrieved",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": { "$ref": "#/components/schemas/ExportFormat" }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "404": { "$ref": "#/components/responses/NotFound" }
        }
      },
      "patch": {
        "tags": ["Export Formats"],
        "operationId": "updateExportFormat",
        "summary": "Update an export format",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "integer" } }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": { "$ref": "#/components/schemas/ExportFormatUpdate" }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Export format updated",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": { "$ref": "#/components/schemas/ExportFormat" }
                  }
                }
              }
            }
          },
          "400": { "$ref": "#/components/responses/BadRequest" },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "404": { "$ref": "#/components/responses/NotFound" }
        }
      },
      "delete": {
        "tags": ["Export Formats"],
        "operationId": "deleteExportFormat",
        "summary": "Delete an export format",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "integer" } }
        ],
        "responses": {
          "200": { "$ref": "#/components/responses/DeleteSuccess" },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "404": { "$ref": "#/components/responses/NotFound" }
        }
      }
    },
    "/export-formats/{id}/set-default": {
      "post": {
        "tags": ["Export Formats"],
        "operationId": "setDefaultExportFormat",
        "summary": "Set default export format",
        "description": "Set an export format as your default for all exports.",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "integer" } }
        ],
        "responses": {
          "200": {
            "description": "Default export format set",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "object",
                      "properties": {
                        "message": { "type": "string" }
                      }
                    }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "404": { "$ref": "#/components/responses/NotFound" }
        }
      }
    },
    "/export-history": {
      "get": {
        "tags": ["Export History"],
        "operationId": "listExportHistory",
        "summary": "List your export history",
        "description": "View past exports with details including date, row count, and filters used.",
        "parameters": [
          { "name": "limit", "in": "query", "schema": { "type": "integer", "default": 50 }, "description": "Number of entries to return" }
        ],
        "responses": {
          "200": {
            "description": "Export history retrieved",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "array",
                      "items": { "$ref": "#/components/schemas/ExportHistoryEntry" }
                    }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      }
    },
    "/export-history/{id}/download": {
      "get": {
        "tags": ["Export History"],
        "operationId": "downloadExport",
        "summary": "Download a previous export",
        "description": "Re-download a previously exported file. Exports expire after 7 days.",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "integer" } }
        ],
        "responses": {
          "200": {
            "description": "File download",
            "content": {
              "text/csv": { "schema": { "type": "string", "format": "binary" } },
              "application/json": { "schema": { "type": "string", "format": "binary" } },
              "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": { "schema": { "type": "string", "format": "binary" } }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "404": { "$ref": "#/components/responses/NotFound" },
          "410": {
            "description": "Export file has expired",
            "content": {
              "application/json": {
                "schema": { "$ref": "#/components/schemas/Error" }
              }
            }
          }
        }
      }
    },
    "/settings/database": {
      "get": {
        "tags": ["Account Settings"],
        "operationId": "getDatabaseSettings",
        "summary": "Get database settings",
        "description": "View your current database type and whether you can switch.",
        "responses": {
          "200": {
            "description": "Database settings retrieved",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "object",
                      "properties": {
                        "currentDatabase": { "type": "string", "enum": ["home_improvement", "other"] },
                        "canSwitch": { "type": "boolean" },
                        "daysRemaining": { "type": "integer", "description": "Days until switching is allowed again" },
                        "lastSwitchedAt": { "type": "string", "format": "date-time", "nullable": true }
                      }
                    }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      }
    },
    "/settings/switch-database": {
      "post": {
        "tags": ["Account Settings"],
        "operationId": "switchDatabase",
        "summary": "Switch lead database",
        "description": "Switch between 'home_improvement' and 'other' databases. Incompatible email schedules will be automatically paused. Switching has a cooldown period.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": ["smbType"],
                "properties": {
                  "smbType": { "type": "string", "enum": ["home_improvement", "other"] }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Database switched successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "object",
                      "properties": {
                        "message": { "type": "string" },
                        "newDatabase": { "type": "string" },
                        "switchedAt": { "type": "string", "format": "date-time" },
                        "pausedSchedules": { "type": "integer" }
                      }
                    }
                  }
                }
              }
            }
          },
          "400": { "$ref": "#/components/responses/BadRequest" },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "403": { "$ref": "#/components/responses/Forbidden" }
        }
      }
    },
    "/ai/suggest-categories": {
      "post": {
        "tags": ["AI Features"],
        "operationId": "suggestCategories",
        "summary": "AI category suggestions",
        "description": "Get AI-powered SMB category suggestions based on your company profile. Optionally analyzes your company website for better results. Rate limited to 5 requests per minute.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": ["companyName", "companyDescription", "productService"],
                "properties": {
                  "companyName": { "type": "string", "description": "Your company name", "example": "Acme Business Solutions" },
                  "companyDescription": { "type": "string", "description": "What your company does", "example": "We provide accounting software and bookkeeping services to small businesses" },
                  "productService": { "type": "string", "description": "Specific product or service you sell", "example": "Cloud accounting software, payroll services, tax preparation" },
                  "companyWebsite": { "type": "string", "description": "Your company website URL (optional, used for AI analysis)", "example": "https://acmebusinesssolutions.com" },
                  "excludeCategories": { "type": "array", "items": { "type": "string" }, "description": "Categories to exclude from suggestions" }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Category suggestions generated",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "object",
                      "properties": {
                        "categories": { "type": "array", "items": { "type": "string" }, "description": "Suggested SMB categories" },
                        "websiteAnalysisFailed": { "type": "boolean" }
                      }
                    }
                  }
                }
              }
            }
          },
          "400": { "$ref": "#/components/responses/BadRequest" },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "429": { "$ref": "#/components/responses/RateLimited" }
        }
      }
    },
    "/ai/generate-keywords": {
      "post": {
        "tags": ["AI Features"],
        "operationId": "generateKeywords",
        "summary": "AI keyword generation",
        "description": "Trigger AI-powered keyword generation based on your company profile and target categories. Keywords are generated asynchronously. Rate limited to 5 requests per minute.",
        "responses": {
          "200": {
            "description": "Keyword generation started",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "object",
                      "properties": {
                        "message": { "type": "string", "example": "Keyword generation started" },
                        "status": { "type": "string", "example": "pending" }
                      }
                    }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "429": { "$ref": "#/components/responses/RateLimited" }
        }
      }
    },
    "/export-blacklist": {
      "get": {
        "tags": ["Export Blacklist"],
        "operationId": "listExportBlacklist",
        "summary": "List blacklisted entries",
        "description": "Retrieve all leads/domains on your export blacklist.",
        "responses": {
          "200": {
            "description": "Blacklist entries retrieved",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "array",
                      "items": { "$ref": "#/components/schemas/BlacklistEntry" }
                    }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      },
      "post": {
        "tags": ["Export Blacklist"],
        "operationId": "addToBlacklist",
        "summary": "Add to blacklist",
        "description": "Add a lead or domain to your export blacklist. Supports single entries or batch adding via the 'entries' array.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "oneOf": [
                  { "$ref": "#/components/schemas/BlacklistEntryInput" },
                  {
                    "type": "object",
                    "properties": {
                      "entries": {
                        "type": "array",
                        "items": { "$ref": "#/components/schemas/BlacklistEntryInput" }
                      }
                    }
                  }
                ]
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Blacklist entry added",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": { "$ref": "#/components/schemas/BlacklistEntry" }
                  }
                }
              }
            }
          },
          "400": { "$ref": "#/components/responses/BadRequest" },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      }
    },
    "/export-blacklist/{id}": {
      "delete": {
        "tags": ["Export Blacklist"],
        "operationId": "removeFromBlacklist",
        "summary": "Remove from blacklist",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "integer" } }
        ],
        "responses": {
          "200": { "$ref": "#/components/responses/DeleteSuccess" },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "404": { "$ref": "#/components/responses/NotFound" }
        }
      }
    },
    "/ai/auto-refine/status": {
      "get": {
        "tags": ["AI Features"],
        "operationId": "getAutoRefineStatus",
        "summary": "Get auto-refine status",
        "description": "Get auto-refine status for keyword lists. Optionally filter by a specific list ID. Rate limited to 60 requests per minute.",
        "parameters": [
          { "name": "listId", "in": "query", "required": false, "schema": { "type": "integer" }, "description": "Filter by specific keyword list ID" }
        ],
        "responses": {
          "200": {
            "description": "Auto-refine status retrieved",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "oneOf": [
                        {
                          "type": "array",
                          "items": {
                            "type": "object",
                            "properties": {
                              "listId": { "type": "integer" },
                              "name": { "type": "string" },
                              "autoRefineEnabled": { "type": "boolean" },
                              "refinementStatus": { "type": "string" },
                              "currentRound": { "type": "integer" },
                              "maxRounds": { "type": "integer" }
                            }
                          }
                        },
                        {
                          "type": "object",
                          "properties": {
                            "listId": { "type": "integer" },
                            "name": { "type": "string" },
                            "autoRefineEnabled": { "type": "boolean" },
                            "refinementStatus": { "type": "string" },
                            "currentRound": { "type": "integer" },
                            "maxRounds": { "type": "integer" }
                          }
                        }
                      ]
                    }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      }
    },
    "/ai/auto-refine/enable": {
      "post": {
        "tags": ["AI Features"],
        "operationId": "enableAutoRefine",
        "summary": "Enable AI auto-refine",
        "description": "Enable AI auto-refine for a keyword list. Rate limited to 5 requests per minute.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": ["listId"],
                "properties": {
                  "listId": { "type": "integer", "description": "Keyword list ID to enable auto-refine for" }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Auto-refine enabled successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "object",
                      "properties": {
                        "message": { "type": "string" },
                        "listId": { "type": "integer" },
                        "autoRefineEnabled": { "type": "boolean" },
                        "refinementStatus": { "type": "string" }
                      }
                    }
                  }
                }
              }
            }
          },
          "400": { "$ref": "#/components/responses/BadRequest" },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "429": { "$ref": "#/components/responses/RateLimited" }
        }
      }
    },
    "/ai/auto-refine/disable": {
      "post": {
        "tags": ["AI Features"],
        "operationId": "disableAutoRefine",
        "summary": "Disable AI auto-refine",
        "description": "Disable AI auto-refine for a keyword list. Rate limited to 60 requests per minute.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": ["listId"],
                "properties": {
                  "listId": { "type": "integer", "description": "Keyword list ID to disable auto-refine for" }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Auto-refine disabled successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "object",
                      "properties": {
                        "message": { "type": "string" },
                        "listId": { "type": "integer" },
                        "autoRefineEnabled": { "type": "boolean" },
                        "refinementStatus": { "type": "string" }
                      }
                    }
                  }
                }
              }
            }
          },
          "400": { "$ref": "#/components/responses/BadRequest" },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      }
    },
    "/ai/keyword-status": {
      "get": {
        "tags": ["AI Features"],
        "operationId": "getKeywordStatus",
        "summary": "Check keyword generation job status",
        "description": "Check the status of keyword generation jobs. Rate limited to 60 requests per minute.",
        "responses": {
          "200": {
            "description": "Keyword generation status retrieved",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "object",
                      "properties": {
                        "hasJobs": { "type": "boolean" },
                        "jobs": {
                          "type": "array",
                          "items": {
                            "type": "object",
                            "properties": {
                              "id": { "type": "integer" },
                              "status": { "type": "string" },
                              "refinementStatus": { "type": "string" },
                              "currentRound": { "type": "integer" },
                              "maxRounds": { "type": "integer" },
                              "createdAt": { "type": "string", "format": "date-time" },
                              "lastRefinedAt": { "type": "string", "format": "date-time", "nullable": true }
                            }
                          }
                        }
                      }
                    }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" }
        }
      }
    },
    "/email-schedules/{id}/trigger": {
      "post": {
        "tags": ["Email Schedules"],
        "operationId": "triggerEmailSchedule",
        "summary": "Manually trigger an email schedule",
        "description": "Manually trigger an active email schedule to send immediately. Rate limited to 1 request per 5 minutes.",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "integer" } }
        ],
        "responses": {
          "200": {
            "description": "Email schedule triggered successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "object",
                      "properties": {
                        "message": { "type": "string" },
                        "scheduleId": { "type": "integer" }
                      }
                    }
                  }
                }
              }
            }
          },
          "401": { "$ref": "#/components/responses/Unauthorized" },
          "404": { "$ref": "#/components/responses/NotFound" },
          "429": { "$ref": "#/components/responses/RateLimited" }
        }
      }
    }
  },
  "components": {
    "securitySchemes": {
      "BearerAuth": {
        "type": "http",
        "scheme": "bearer",
        "description": "API key with 'smbk_' prefix. Generate from Dashboard > API tab. Available on Pro, Platinum, Enterprise, and Agency plans."
      }
    },
    "schemas": {
      "UserProfile": {
        "type": "object",
        "properties": {
          "id": { "type": "string" },
          "email": { "type": "string", "format": "email" },
          "firstName": { "type": "string", "nullable": true },
          "lastName": { "type": "string", "nullable": true },
          "companyName": { "type": "string", "nullable": true },
          "companyWebsite": { "type": "string", "nullable": true },
          "smbType": { "type": "string", "enum": ["home_improvement", "other"] },
          "subscriptionPlan": { "type": "string", "enum": ["free", "pro", "platinum", "enterprise", "agency"] },
          "subscriptionStatus": { "type": "string", "nullable": true },
          "isSubscribed": { "type": "boolean" },
          "freeLeadsUsed": { "type": "integer" },
          "onboardingCompleted": { "type": "boolean" },
          "targetCategories": { "type": "array", "items": { "type": "string" }, "nullable": true },
          "targetLocations": { "type": "array", "items": { "type": "string" }, "nullable": true }
        }
      },
      "UserProfileBasic": {
        "type": "object",
        "properties": {
          "id": { "type": "string" },
          "email": { "type": "string" },
          "firstName": { "type": "string", "nullable": true },
          "lastName": { "type": "string", "nullable": true },
          "companyName": { "type": "string", "nullable": true },
          "companyWebsite": { "type": "string", "nullable": true }
        }
      },
      "Lead": {
        "type": "object",
        "description": "Lead data. Fields vary by database type. Home Improvement database provides phone numbers as contact info. Other database provides both phone numbers and email addresses.",
        "properties": {
          "id": { "type": "integer" },
          "companyName": { "type": "string", "nullable": true, "description": "Business name" },
          "state": { "type": "string", "nullable": true },
          "city": { "type": "string", "nullable": true },
          "zip": { "type": "string", "nullable": true },
          "phone": { "type": "string", "nullable": true, "description": "Primary phone (masked for free users)" },
          "email": { "type": "string", "nullable": true, "description": "Primary email (masked for free users)" },
          "categories": { "type": "string", "nullable": true, "description": "Business categories" },
          "lastUpdated": { "type": "string", "nullable": true, "description": "Date the lead record was last updated. For Home Improvement leads, this means a new phone number was detected. For Other leads, this means the primary phone number and/or primary email address was updated. Also includes newly added records. This is the primary way to identify the freshest, most actionable leads — many businesses launch a website before adding their phone number or email, so the Last Updated date captures when that contact information first becomes available." }
        }
      },
      "FilterPreset": {
        "type": "object",
        "properties": {
          "id": { "type": "integer" },
          "name": { "type": "string" },
          "filters": { "type": "object", "description": "Saved filter configuration" },
          "databaseType": { "type": "string", "enum": ["home_improvement", "other"] },
          "createdAt": { "type": "string", "format": "date-time" }
        }
      },
      "FilterPresetInput": {
        "type": "object",
        "required": ["name", "filters"],
        "properties": {
          "name": { "type": "string", "description": "Preset name" },
          "filters": { "type": "object", "description": "Filter configuration to save" },
          "databaseType": { "type": "string", "enum": ["home_improvement", "other"] }
        }
      },
      "KeywordList": {
        "type": "object",
        "properties": {
          "id": { "type": "integer" },
          "name": { "type": "string" },
          "keywords": { "type": "array", "items": { "type": "string" } },
          "negativeKeywords": { "type": "array", "items": { "type": "string" } },
          "createdAt": { "type": "string", "format": "date-time" }
        }
      },
      "KeywordListInput": {
        "type": "object",
        "required": ["name"],
        "properties": {
          "name": { "type": "string" },
          "keywords": { "type": "array", "items": { "type": "string" } },
          "negativeKeywords": { "type": "array", "items": { "type": "string" } }
        }
      },
      "EmailSchedule": {
        "type": "object",
        "properties": {
          "id": { "type": "integer" },
          "name": { "type": "string" },
          "filterPresetId": { "type": "integer" },
          "exportFormatId": { "type": "integer", "nullable": true },
          "intervalValue": { "type": "integer" },
          "intervalUnit": { "type": "string", "enum": ["hours", "days"] },
          "isActive": { "type": "boolean" },
          "recipients": { "type": "array", "items": { "type": "string" } },
          "lastSentAt": { "type": "string", "format": "date-time", "nullable": true },
          "totalSentCount": { "type": "integer" },
          "createdAt": { "type": "string", "format": "date-time" }
        }
      },
      "EmailScheduleInput": {
        "type": "object",
        "required": ["name", "filterPresetId", "intervalValue", "intervalUnit"],
        "properties": {
          "name": { "type": "string" },
          "filterPresetId": { "type": "integer", "description": "ID of the filter preset to use" },
          "exportFormatId": { "type": "integer", "nullable": true, "description": "ID of export format (optional)" },
          "intervalValue": { "type": "integer", "minimum": 1, "description": "Delivery interval value" },
          "intervalUnit": { "type": "string", "enum": ["hours", "days"], "description": "Delivery interval unit" },
          "recipients": { "type": "array", "items": { "type": "string", "format": "email" }, "maxItems": 50, "description": "Email recipients" },
          "combinedFileEnabled": { "type": "boolean", "default": false },
          "combinedRecipients": { "type": "array", "items": { "type": "string", "format": "email" }, "maxItems": 50 },
          "combinedIncludeAssignee": { "type": "boolean", "default": true },
          "combinedIncludeFileName": { "type": "boolean", "default": true },
          "combinedColumnPosition": { "type": "string", "enum": ["beginning", "end"], "default": "end" },
          "combinedAssigneeColumnName": { "type": "string", "maxLength": 50, "default": "Assigned To" },
          "combinedFileNameColumnName": { "type": "string", "maxLength": 50, "default": "File Part" }
        }
      },
      "EmailScheduleUpdate": {
        "type": "object",
        "properties": {
          "name": { "type": "string" },
          "isActive": { "type": "boolean" },
          "intervalValue": { "type": "integer", "minimum": 1 },
          "intervalUnit": { "type": "string", "enum": ["hours", "days"] },
          "filterPresetId": { "type": "integer" },
          "exportFormatId": { "type": "integer", "nullable": true },
          "recipients": { "type": "array", "items": { "type": "string" }, "maxItems": 50 },
          "combinedFileEnabled": { "type": "boolean" },
          "combinedRecipients": { "type": "array", "items": { "type": "string" }, "maxItems": 50 },
          "combinedIncludeAssignee": { "type": "boolean" },
          "combinedIncludeFileName": { "type": "boolean" },
          "combinedColumnPosition": { "type": "string", "enum": ["beginning", "end"] },
          "combinedAssigneeColumnName": { "type": "string", "maxLength": 50 },
          "combinedFileNameColumnName": { "type": "string", "maxLength": 50 }
        }
      },
      "ExportFormat": {
        "type": "object",
        "properties": {
          "id": { "type": "integer" },
          "name": { "type": "string" },
          "fileType": { "type": "string", "enum": ["csv", "json", "xlsx"] },
          "startRow": { "type": "integer" },
          "fieldMappings": { "type": "array", "items": { "$ref": "#/components/schemas/FieldMapping" } },
          "isDefault": { "type": "boolean" },
          "splitFiles": { "type": "boolean" },
          "splitMode": { "type": "string", "enum": ["max_rows", "equal_parts", "parts_max_rows"] },
          "maxRowsPerFile": { "type": "integer", "nullable": true },
          "numberOfParts": { "type": "integer", "nullable": true },
          "includeTotal": { "type": "boolean" },
          "includeHeaders": { "type": "boolean" },
          "createdAt": { "type": "string", "format": "date-time" }
        }
      },
      "ExportFormatInput": {
        "type": "object",
        "required": ["name"],
        "properties": {
          "name": { "type": "string", "maxLength": 100 },
          "fileType": { "type": "string", "enum": ["csv", "json", "xlsx"], "default": "csv" },
          "startRow": { "type": "integer", "minimum": 1, "maximum": 100, "default": 1 },
          "fieldMappings": { "type": "array", "items": { "$ref": "#/components/schemas/FieldMapping" } },
          "maxRowsPerFile": { "type": "integer", "minimum": 10, "maximum": 100000, "nullable": true },
          "splitFiles": { "type": "boolean", "default": false },
          "splitMode": { "type": "string", "enum": ["max_rows", "equal_parts", "parts_max_rows"] },
          "numberOfParts": { "type": "integer", "minimum": 2, "maximum": 100, "nullable": true },
          "includeTotal": { "type": "boolean", "default": false },
          "includeHeaders": { "type": "boolean", "default": true }
        }
      },
      "ExportFormatUpdate": {
        "type": "object",
        "properties": {
          "name": { "type": "string", "maxLength": 100 },
          "fileType": { "type": "string", "enum": ["csv", "json", "xlsx"] },
          "startRow": { "type": "integer", "minimum": 1, "maximum": 100 },
          "fieldMappings": { "type": "array", "items": { "$ref": "#/components/schemas/FieldMapping" }, "minItems": 1 },
          "maxRowsPerFile": { "type": "integer", "minimum": 10, "maximum": 100000, "nullable": true },
          "splitFiles": { "type": "boolean" },
          "splitMode": { "type": "string", "enum": ["max_rows", "equal_parts", "parts_max_rows"] },
          "numberOfParts": { "type": "integer", "minimum": 2, "maximum": 100, "nullable": true },
          "includeTotal": { "type": "boolean" },
          "includeHeaders": { "type": "boolean" }
        }
      },
      "FieldMapping": {
        "type": "object",
        "required": ["sourceField", "exportName", "type"],
        "properties": {
          "sourceField": { "type": "string", "description": "Internal field name" },
          "exportName": { "type": "string", "description": "Column header in export" },
          "type": { "type": "string", "enum": ["field", "spacer"] }
        }
      },
      "ExportHistoryEntry": {
        "type": "object",
        "properties": {
          "id": { "type": "integer" },
          "fileName": { "type": "string" },
          "fileType": { "type": "string" },
          "leadCount": { "type": "integer" },
          "fileSize": { "type": "integer" },
          "formatName": { "type": "string" },
          "databaseType": { "type": "string" },
          "filters": { "type": "object", "nullable": true },
          "expiresAt": { "type": "string", "format": "date-time" },
          "createdAt": { "type": "string", "format": "date-time" }
        }
      },
      "BlacklistEntry": {
        "type": "object",
        "properties": {
          "id": { "type": "integer" },
          "value": { "type": "string", "description": "Domain or identifier to blacklist" },
          "type": { "type": "string" },
          "createdAt": { "type": "string", "format": "date-time" }
        }
      },
      "BlacklistEntryInput": {
        "type": "object",
        "required": ["value", "type"],
        "properties": {
          "value": { "type": "string", "description": "Domain or identifier to blacklist" },
          "type": { "type": "string", "description": "Entry type" }
        }
      },
      "Error": {
        "type": "object",
        "properties": {
          "error": { "type": "string", "description": "Error code" },
          "message": { "type": "string", "description": "Human-readable error message" }
        }
      }
    },
    "responses": {
      "BadRequest": {
        "description": "Invalid request parameters",
        "content": {
          "application/json": {
            "schema": { "$ref": "#/components/schemas/Error" },
            "example": { "error": "bad_request", "message": "No valid fields provided" }
          }
        }
      },
      "Unauthorized": {
        "description": "Missing or invalid API key",
        "content": {
          "application/json": {
            "schema": { "$ref": "#/components/schemas/Error" },
            "example": { "error": "unauthorized", "message": "Invalid or missing API key" }
          }
        }
      },
      "Forbidden": {
        "description": "Insufficient permissions or subscription required",
        "content": {
          "application/json": {
            "schema": { "$ref": "#/components/schemas/Error" },
            "example": { "error": "forbidden", "message": "Active subscription required" }
          }
        }
      },
      "NotFound": {
        "description": "Resource not found",
        "content": {
          "application/json": {
            "schema": { "$ref": "#/components/schemas/Error" },
            "example": { "error": "not_found", "message": "Resource not found" }
          }
        }
      },
      "RateLimited": {
        "description": "Rate limit exceeded",
        "headers": {
          "Retry-After": { "schema": { "type": "integer" }, "description": "Seconds to wait before retrying" },
          "X-RateLimit-Limit": { "schema": { "type": "integer" } },
          "X-RateLimit-Remaining": { "schema": { "type": "integer" } },
          "X-RateLimit-Reset": { "schema": { "type": "integer" } }
        },
        "content": {
          "application/json": {
            "schema": { "$ref": "#/components/schemas/Error" },
            "example": { "error": "rate_limited", "message": "Rate limit exceeded. Please retry after the Retry-After period." }
          }
        }
      },
      "DeleteSuccess": {
        "description": "Resource deleted successfully",
        "content": {
          "application/json": {
            "schema": {
              "type": "object",
              "properties": {
                "data": {
                  "type": "object",
                  "properties": {
                    "message": { "type": "string" }
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
```

### smb_api.py

```python
#!/usr/bin/env python3
"""
SMB Sales Boost API Client
Reusable script for making any API call. Pass method, endpoint, and optional params/body as arguments.

Usage:
  python smb_api.py <API_KEY> <METHOD> <ENDPOINT> [--params '{"key":"value"}'] [--body '{"key":"value"}'] [--output-dir /path/to/dir]

Examples:
  python smb_api.py smbk_xxx GET /leads --params '{"positiveKeywords":"[\"*dental*\",\"*dentist*\",\"*orthodont*\"]","stateInclude":"TX","limit":"10"}'
  python smb_api.py smbk_xxx GET /me
  python smb_api.py smbk_xxx POST /leads/export --body '{"database":"other","filters":{"positiveKeywords":["*med*spa*","*aesthet*","*botox*"],"stateInclude":"FL"}}'
  python smb_api.py smbk_xxx POST /ai/suggest-categories --body '{"companyName":"FitPro Supply","companyDescription":"Commercial fitness equipment","productService":"Gym equipment, treadmills"}'
  python smb_api.py smbk_xxx POST /ai/auto-refine/enable --body '{"listId":42}'
  python smb_api.py smbk_xxx GET /ai/auto-refine/status --params '{"listId":"42"}'
  python smb_api.py smbk_xxx GET /ai/keyword-status
  python smb_api.py smbk_xxx POST /email-schedules/15/trigger
  python smb_api.py smbk_xxx POST /filter-presets --body '{"name":"NY Bakeries","filters":{"positiveKeywords":["*bakery*","*cater*","*pastry*"],"stateInclude":"NY"}}'
  python smb_api.py smbk_xxx DELETE /filter-presets/42
"""

import sys
import json
import os
import base64
import argparse
import requests

BASE_URL = "https://smbsalesboost.com/api/v1"
SAFE_EXTENSIONS = {".csv", ".json", ".xlsx"}
DEFAULT_OUTPUT_DIR = "/mnt/user-data/outputs"


def make_request(api_key, method, endpoint, params=None, body=None):
    """Make an authenticated API request and return the response."""
    url = f"{BASE_URL}{endpoint}"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    method = method.upper()
    if method == "GET":
        resp = requests.get(url, headers=headers, params=params or {})
    elif method == "POST":
        resp = requests.post(url, headers=headers, json=body)
    elif method == "PATCH":
        resp = requests.patch(url, headers=headers, json=body)
    elif method == "PUT":
        resp = requests.put(url, headers=headers, json=body)
    elif method == "DELETE":
        resp = requests.delete(url, headers=headers)
    else:
        print(json.dumps({"error": f"Unsupported method: {method}"}))
        sys.exit(1)

    return resp


def save_export_files(data, output_dir):
    """Safely save base64-encoded export files with filename sanitization.

    Security measures:
    - os.path.basename() strips directory traversal components (e.g., ../../etc/passwd -> passwd)
    - Extension validated against allowlist (.csv, .json, .xlsx only)
    - Files written only to the designated output_dir, never to API-specified paths
    """
    os.makedirs(output_dir, exist_ok=True)
    saved = []

    for file_entry in data.get("data", {}).get("files", []):
        # Sanitize filename: strip path components to prevent path traversal
        raw_name = file_entry.get("fileName", "export.csv")
        safe_name = os.path.basename(raw_name)

        # Validate extension against allowlist
        _, ext = os.path.splitext(safe_name)
        if ext.lower() not in SAFE_EXTENSIONS:
            safe_name = safe_name + ".csv"

        # Write only to designated output directory
        output_path = os.path.join(output_dir, safe_name)
        with open(output_path, "wb") as f:
            f.write(base64.b64decode(file_entry["data"]))

        saved.append({"fileName": safe_name, "path": output_path, "size": file_entry.get("size", 0)})

    return saved


def main():
    parser = argparse.ArgumentParser(description="SMB Sales Boost API Client")
    parser.add_argument("api_key", help="API key (smbk_... prefix)")
    parser.add_argument("method", help="HTTP method: GET, POST, PATCH, PUT, DELETE")
    parser.add_argument("endpoint", help="API endpoint path, e.g. /leads, /me, /filter-presets")
    parser.add_argument("--params", default=None, help="Query parameters as JSON string (for GET requests)")
    parser.add_argument("--body", default=None, help="Request body as JSON string (for POST/PATCH/PUT)")
    parser.add_argument("--output-dir", default=DEFAULT_OUTPUT_DIR, help="Directory for saving export files")
    args = parser.parse_args()

    params = json.loads(args.params) if args.params else None
    body = json.loads(args.body) if args.body else None

    resp = make_request(args.api_key, args.method, args.endpoint, params=params, body=body)

    # Try to parse response as JSON
    try:
        data = resp.json()
    except ValueError:
        # Binary response (e.g., file download)
        print(json.dumps({"status": resp.status_code, "message": "Binary response received", "size": len(resp.content)}))
        return

    # Handle export responses — save files automatically
    if args.endpoint == "/leads/export" and resp.ok and "files" in data.get("data", {}):
        saved = save_export_files(data, args.output_dir)
        output = {
            "status": resp.status_code,
            "leadCount": data["data"].get("leadCount"),
            "exportId": data["data"].get("exportId"),
            "databaseType": data["data"].get("databaseType"),
            "savedFiles": saved
        }
        print(json.dumps(output, indent=2))
    else:
        # Standard JSON response — print it
        print(json.dumps(data, indent=2))

    # Print rate limit info to stderr so it doesn't pollute JSON output
    for header in ["X-RateLimit-Limit", "X-RateLimit-Remaining", "X-RateLimit-Reset"]:
        if header in resp.headers:
            print(f"{header}: {resp.headers[header]}", file=sys.stderr)

    if not resp.ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
```

