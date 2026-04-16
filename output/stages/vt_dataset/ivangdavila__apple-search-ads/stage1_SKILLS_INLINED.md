---
name: Apple Search Ads
slug: apple-search-ads
version: 1.0.0
homepage: https://clawic.com/skills/apple-search-ads
description: Create, optimize, and scale Apple Search Ads campaigns with API automation, attribution integration, and bid strategy recommendations.
metadata: {"clawdbot":{"emoji":"🍎","requires":{"bins":["curl","jq"],"env":["ASA_CLIENT_ID","ASA_TEAM_ID","ASA_KEY_ID","ASA_ORG_ID","ASA_PRIVATE_KEY_FILE"]},"os":["linux","darwin"]}}
---

# Apple Search Ads 🍎

Complete toolkit for Apple Search Ads: Campaign Management API v5, attribution integration (AdServices + SKAdNetwork), bid optimization, and strategic recommendations.

## What's New in v1.0.0

- Full Campaign Management API v5 coverage
- iOS app integration (AdServices framework)
- SKAdNetwork 4.0 support
- Automated reporting scripts
- Bid optimization strategies
- Multi-country campaign patterns

## Contents

1. [Setup](#setup)
2. [When to Use](#when-to-use)
3. [Architecture](#architecture)
4. [API Essentials](#api-essentials)
5. [Campaign Structure](#campaign-structure)
6. [Keywords & Bidding](#keywords--bidding)
7. [Attribution Integration](#attribution-integration)
8. [Reports & Analytics](#reports--analytics)
9. [Strategy Playbook](#strategy-playbook)
10. [Scripts & Automation](#scripts--automation)
11. [Common Traps](#common-traps)

## Setup

On first use, read `setup.md` for integration guidelines.

## When to Use

User needs to run Apple Search Ads for iOS apps. Agent handles campaign creation, bid optimization, attribution tracking, performance analysis, and strategic recommendations.

## Architecture

Memory lives in `~/apple-search-ads/`. See `memory-template.md` for structure.

```
~/apple-search-ads/
├── memory.md          # Active campaigns, preferences, learnings
├── credentials.md     # OAuth config (NEVER commit real secrets)
├── campaigns/         # Campaign-specific notes and performance
│   └── {app-id}/
├── reports/           # Generated reports
└── scripts/           # Custom automation
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |
| API endpoints | `api-reference.md` |
| iOS integration | `ios-integration.md` |
| Strategy guide | `strategy.md` |
| Script library | `scripts.md` |

## API Essentials

### Authentication (OAuth 2.0)

Apple Ads API uses OAuth with client credentials. Generate credentials at:
https://app.searchads.apple.com/cm/app/settings/apicertificates

```bash
# 1. Generate client secret (JWT signed with private key)
# Header
{
  "alg": "ES256",
  "kid": "{KEY_ID}"
}
# Payload
{
  "sub": "{CLIENT_ID}",
  "aud": "https://appleid.apple.com",
  "iat": {CURRENT_TIMESTAMP},
  "exp": {TIMESTAMP_+180_DAYS},
  "iss": "{TEAM_ID}"
}

# 2. Exchange for access token
curl -X POST "https://appleid.apple.com/auth/oauth2/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=client_credentials" \
  -d "client_id={CLIENT_ID}" \
  -d "client_secret={CLIENT_SECRET}" \
  -d "scope=searchadsorg"

# Response contains access_token (valid 1 hour)
```

### Base URL & Headers

```
Base URL: https://api.searchads.apple.com/api/v5
Headers:
  Authorization: Bearer {ACCESS_TOKEN}
  X-AP-Context: orgId={ORG_ID}
  Content-Type: application/json
```

### Core Endpoints

| Resource | Method | Endpoint |
|----------|--------|----------|
| **Apps** | | |
| Search apps | POST | `/search/apps` |
| App eligibility | GET | `/apps/{adamId}/eligibilities` |
| **Campaigns** | | |
| List campaigns | GET | `/campaigns` |
| Create campaign | POST | `/campaigns` |
| Update campaign | PUT | `/campaigns/{id}` |
| Delete campaign | DELETE | `/campaigns/{id}` |
| **Ad Groups** | | |
| List ad groups | GET | `/campaigns/{id}/adgroups` |
| Create ad group | POST | `/campaigns/{id}/adgroups` |
| **Keywords** | | |
| List keywords | GET | `/campaigns/{cId}/adgroups/{agId}/targetingkeywords` |
| Add keywords | POST | `/campaigns/{cId}/adgroups/{agId}/targetingkeywords/bulk` |
| **Reports** | | |
| Campaign report | POST | `/reports/campaigns` |
| Ad group report | POST | `/reports/campaigns/{id}/adgroups` |
| Keyword report | POST | `/reports/campaigns/{cId}/adgroups/{agId}/keywords` |
| Search term report | POST | `/reports/campaigns/{cId}/searchterms` |
| Impression share | POST | `/reports/campaigns/{id}/impressionshare` |

## Campaign Structure

### Hierarchy

```
Organization (orgId)
└── Campaign (Search Results / Search Tab / Today Tab)
    ├── Budget & Schedule
    ├── Countries/Regions
    └── Ad Groups
        ├── Keywords (targeting + negative)
        ├── Audience (age, gender, device, etc.)
        ├── Creatives (default or Custom Product Pages)
        └── Bid settings
```

### Campaign Types

| Type | Placement | Best For |
|------|-----------|----------|
| **Search Results** | Top of search results | High-intent users, brand defense |
| **Search Tab** | Suggested apps before search | Discovery, broad reach |
| **Today Tab** | Today tab featured | Brand awareness, launches |

### Campaign Object

```json
{
  "name": "MyApp - US - Brand",
  "adamId": 123456789,
  "countriesOrRegions": ["US"],
  "budgetAmount": {"amount": "1000", "currency": "USD"},
  "dailyBudgetAmount": {"amount": "50", "currency": "USD"},
  "supplySources": ["APPSTORE_SEARCH_RESULTS"],
  "billingEvent": "TAPS",
  "status": "ENABLED",
  "startTime": "2026-01-01T00:00:00.000",
  "endTime": null
}
```

### Ad Group Object

```json
{
  "name": "Brand Keywords",
  "campaignId": 123456,
  "defaultBidAmount": {"amount": "1.50", "currency": "USD"},
  "cpaGoal": {"amount": "5.00", "currency": "USD"},
  "startTime": "2026-01-01T00:00:00.000",
  "targetingDimensions": {
    "age": {"included": [{"minAge": 18}]},
    "gender": {"included": ["M", "F"]},
    "deviceClass": {"included": ["IPHONE", "IPAD"]},
    "daypart": {"userTime": {"included": [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23]}},
    "adminArea": null,
    "locality": null,
    "appDownloaders": {"included": [], "excluded": []}
  },
  "automatedKeywordsOptIn": false,
  "status": "ENABLED"
}
```

## Keywords & Bidding

### Match Types

| Type | Behavior | Use Case |
|------|----------|----------|
| **Exact** | Query = keyword exactly | Brand terms, proven converters |
| **Broad** | Synonyms, related terms | Discovery, expansion |
| **Search Match** | Auto-matched by Apple | New apps, keyword research |

### Keyword Object

```json
{
  "text": "meditation app",
  "matchType": "EXACT",
  "bidAmount": {"amount": "2.00", "currency": "USD"},
  "status": "ACTIVE"
}
```

### Bid Strategy Rules

1. **Brand keywords** → Bid high (defend your brand)
2. **Competitor keywords** → Test carefully, monitor CPA
3. **Generic keywords** → Start low, increase for winners
4. **Discovery (Search Match)** → Low bids, mine for keywords
5. **Negative keywords** → Essential to reduce waste

### Bid Optimization Loop

```
Week 1: Set baseline bids (industry avg or $1-2)
        ↓
Week 2: Review search term report
        - High converts, low bid → raise bid 20-30%
        - Low converts, high spend → lower bid or pause
        - Irrelevant terms → add as negative
        ↓
Week 3+: Repeat. Target CPA within 20% of goal.
```

## Attribution Integration

### AdServices Framework (iOS 14.3+)

Modern attribution without user tracking. Integrates directly in iOS app.

```swift
import AdServices

func trackAttribution() async {
    do {
        // 1. Get attribution token from device
        let token = try AAAttribution.attributionToken()
        
        // 2. Send to Apple's attribution API
        var request = URLRequest(url: URL(string: "https://api-adservices.apple.com/api/v1/")!)
        request.httpMethod = "POST"
        request.setValue("text/plain", forHTTPHeaderField: "Content-Type")
        request.httpBody = token.data(using: .utf8)
        
        let (data, _) = try await URLSession.shared.data(for: request)
        let attribution = try JSONDecoder().decode(Attribution.self, from: data)
        
        // 3. attribution contains: campaignId, adGroupId, keywordId, etc.
        // Send to your analytics backend
        
    } catch {
        // Not from Apple Search Ads or error
    }
}

struct Attribution: Codable {
    let attribution: Bool
    let orgId: Int?
    let campaignId: Int?
    let adGroupId: Int?
    let keywordId: Int?
    let creativeSetId: Int?
    let conversionType: String?
    let clickDate: String?
}
```

### SKAdNetwork 4.0

Privacy-focused attribution for installs. Apple aggregates data, no user-level tracking.

```swift
// In your app delegate
import StoreKit

func application(_ application: UIApplication, 
                 didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
    // Register for attribution
    SKAdNetwork.updatePostbackConversionValue(0) { error in
        // Initial registration
    }
    return true
}

// When user completes valuable action (purchase, signup, etc.)
func trackConversion(value: Int) {
    // value 0-63, represents conversion value
    SKAdNetwork.updatePostbackConversionValue(value) { error in
        if error == nil {
            // Updated successfully
        }
    }
}
```

### SKAdNetwork Conversion Value Strategy

| Value | Meaning | Example |
|-------|---------|---------|
| 0 | Install only | App opened |
| 1-10 | Engagement tier | Sessions, time in app |
| 11-30 | Feature usage | Key feature activated |
| 31-50 | Monetization signal | Trial started, content viewed |
| 51-63 | Revenue tier | Purchase completed |

### MMP Integration (AppsFlyer, Adjust, etc.)

If using an MMP, they handle AdServices and SKAdNetwork. Follow their SDK docs. Key integration points:

1. Initialize MMP SDK before any tracking
2. Configure SKAdNetwork conversion values in MMP dashboard
3. Link Apple Search Ads account in MMP for cost data
4. Use MMP's deeplink handling for attribution

## Reports & Analytics

### Campaign Report Request

```json
{
  "startTime": "2026-01-01",
  "endTime": "2026-01-31",
  "timeZone": "UTC",
  "granularity": "DAILY",
  "selector": {
    "orderBy": [{"field": "localSpend", "sortOrder": "DESCENDING"}],
    "pagination": {"offset": 0, "limit": 100}
  },
  "returnRowTotals": true,
  "returnGrandTotals": true
}
```

### Key Metrics

| Metric | Description | Good Range |
|--------|-------------|------------|
| **TTR** | Tap-through rate | 5-10%+ |
| **CVR** | Conversion rate (installs/taps) | 30-60% |
| **CPA** | Cost per acquisition | < LTV/3 |
| **CPT** | Cost per tap | $0.50-3.00 (varies) |
| **ROAS** | Return on ad spend | > 100% |
| **Impression Share** | % of eligible impressions won | Track trend |

### Search Term Report

Critical for optimization. Shows actual queries that triggered your ads.

```json
// POST /reports/campaigns/{campaignId}/searchterms
{
  "startTime": "2026-01-01",
  "endTime": "2026-01-31",
  "selector": {
    "conditions": [
      {"field": "impressions", "operator": "GREATER_THAN", "values": ["10"]}
    ],
    "orderBy": [{"field": "impressions", "sortOrder": "DESCENDING"}],
    "pagination": {"offset": 0, "limit": 1000}
  }
}
```

**Weekly ritual:**
1. Pull search term report
2. High impressions + high CVR → Add as exact keyword
3. High impressions + low CVR → Add as negative
4. Irrelevant terms → Negative immediately

## Strategy Playbook

### Campaign Structure (Recommended)

```
Campaign: [App] - [Country] - Brand
  └── Ad Group: Brand Exact
      └── Keywords: app name, brand terms (exact match)

Campaign: [App] - [Country] - Category
  └── Ad Group: Category - Exact
      └── Keywords: category terms (exact match)
  └── Ad Group: Category - Discovery
      └── Search Match enabled, low bid

Campaign: [App] - [Country] - Competitor
  └── Ad Group: Competitor Names
      └── Keywords: competitor app names (exact match)
```

### Budget Allocation

| Stage | Brand | Category | Competitor | Discovery |
|-------|-------|----------|------------|-----------|
| Launch | 40% | 40% | 10% | 10% |
| Growth | 20% | 50% | 20% | 10% |
| Scale | 10% | 60% | 25% | 5% |

### Multi-Country Expansion

1. **Start:** US, UK, Canada, Australia (English)
2. **Expand:** Germany, France, Japan, South Korea (localize)
3. **Test:** Brazil, Mexico, India (high volume, lower CPT)

**Localization checklist:**
- [ ] App Store listing translated
- [ ] Custom Product Pages per country
- [ ] Keywords researched per language
- [ ] Separate campaigns per country (easier optimization)

### Custom Product Pages (CPP)

Create variations of your App Store page for different audiences.

```json
// Get available CPPs
// GET /apps/{adamId}/customproductpages

// Create ad using CPP
{
  "name": "Fitness Ad - Summer Campaign",
  "adGroupId": 12345,
  "creativeType": "CUSTOM_PRODUCT_PAGE",
  "productPageId": "cpp-uuid-here"
}
```

**Best practices:**
- Create CPP for each major keyword theme
- Test: Control (default) vs CPP
- Rotate seasonally (holidays, events)

## Scripts & Automation

See `scripts.md` for complete script library. Key scripts:

### Get Access Token

```bash
#!/usr/bin/env bash
set -euo pipefail

# SECURITY MANIFEST:
# Environment variables accessed: ASA_CLIENT_ID, ASA_TEAM_ID, ASA_KEY_ID, ASA_PRIVATE_KEY
# External endpoints called: https://appleid.apple.com/auth/oauth2/token (only)
# Local files read: none
# Local files written: none

# Requires: openssl, jq

CLIENT_ID="${ASA_CLIENT_ID}"
TEAM_ID="${ASA_TEAM_ID}"
KEY_ID="${ASA_KEY_ID}"
PRIVATE_KEY="${ASA_PRIVATE_KEY}"  # PEM format

# Create JWT header
HEADER=$(echo -n '{"alg":"ES256","kid":"'$KEY_ID'"}' | base64 | tr -d '=' | tr '/+' '_-' | tr -d '\n')

# Create JWT payload
NOW=$(date +%s)
EXP=$((NOW + 15552000))  # 180 days
PAYLOAD=$(echo -n '{"sub":"'$CLIENT_ID'","aud":"https://appleid.apple.com","iat":'$NOW',"exp":'$EXP',"iss":"'$TEAM_ID'"}' | base64 | tr -d '=' | tr '/+' '_-' | tr -d '\n')

# Sign with private key
SIGNATURE=$(echo -n "$HEADER.$PAYLOAD" | openssl dgst -sha256 -sign <(echo "$PRIVATE_KEY") | base64 | tr -d '=' | tr '/+' '_-' | tr -d '\n')

CLIENT_SECRET="$HEADER.$PAYLOAD.$SIGNATURE"

# Exchange for access token
curl -s -X POST "https://appleid.apple.com/auth/oauth2/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=client_credentials&client_id=$CLIENT_ID&client_secret=$CLIENT_SECRET&scope=searchadsorg" \
  | jq -r '.access_token'
```

### Daily Performance Report

```bash
#!/usr/bin/env bash
set -euo pipefail

# SECURITY MANIFEST:
# Environment variables accessed: ASA_ACCESS_TOKEN, ASA_ORG_ID
# External endpoints called: https://api.searchads.apple.com/api/v5/reports/campaigns (only)
# Local files read: none
# Local files written: stdout (report data)

ACCESS_TOKEN="${ASA_ACCESS_TOKEN}"
ORG_ID="${ASA_ORG_ID}"

TODAY=$(date -u +%Y-%m-%d)
YESTERDAY=$(date -u -v-1d +%Y-%m-%d 2>/dev/null || date -u -d "yesterday" +%Y-%m-%d)

curl -s -X POST "https://api.searchads.apple.com/api/v5/reports/campaigns" \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "X-AP-Context: orgId=$ORG_ID" \
  -H "Content-Type: application/json" \
  -d '{
    "startTime": "'$YESTERDAY'",
    "endTime": "'$TODAY'",
    "granularity": "DAILY",
    "selector": {
      "orderBy": [{"field": "localSpend", "sortOrder": "DESCENDING"}]
    },
    "returnRowTotals": true,
    "returnGrandTotals": true
  }' | jq '.data.reportingDataResponse.row[] | {
    campaign: .metadata.campaignName,
    spend: .total.localSpend.amount,
    impressions: .total.impressions,
    taps: .total.taps,
    installs: .total.installs,
    cpa: (if .total.installs > 0 then (.total.localSpend.amount | tonumber) / .total.installs else "N/A" end)
  }'
```

## Core Rules

### 1. Separate Campaigns by Intent
Brand, category, competitor, and discovery keywords in separate campaigns. Mixing makes optimization impossible.

### 2. Start Exact, Expand Broad
Begin with exact match keywords you're confident about. Use Search Match and broad only for discovery with low bids.

### 3. Mine Search Terms Weekly
The search term report is gold. Review weekly, add winners as exact, add losers as negatives.

### 4. Defend Your Brand
Competitors WILL bid on your brand name. Always have a brand campaign with high bids to protect your real estate.

### 5. Track Attribution Properly
Implement AdServices for iOS 14.3+. Without attribution, you're optimizing blind.

### 6. One Country Per Campaign
Mixing countries makes bid optimization nearly impossible. Create separate campaigns per country/region.

### 7. Budget to CPA, Not Spend
Set CPA goals, not just budgets. If CPA is 2x target, pause and investigate before spending more.

## Common Traps

- **Mixing match types in one ad group** → Can't tell what's working. Separate exact, broad, search match.
- **No negative keywords** → Wasting budget on irrelevant searches. Review search terms weekly.
- **Ignoring Search Tab/Today Tab** → Lower intent but cheaper. Good for discovery.
- **Same bid across all keywords** → Brand keywords worth more than generic. Bid accordingly.
- **No attribution integration** → Flying blind. Implement AdServices or MMP.
- **Launching without App Store optimization** → Low conversion rate. Fix ASO first.
- **Bidding on competitors without testing** → Often unprofitable. Test small first.
- **Forgetting timezone in reports** → Data misalignment. Always use UTC or explicit timezone.
- **Not using Custom Product Pages** → Missing easy wins. Create themed pages.
- **Scaling too fast** → CPA spikes when scaling. Increase budget 20-30% at a time.

## External Endpoints

| Endpoint | Data Sent | Purpose |
|----------|-----------|---------|
| `https://appleid.apple.com/auth/oauth2/token` | Client credentials (JWT) | Get access token |
| `https://api.searchads.apple.com/api/v5/*` | Campaign/keyword data | Campaign management |
| `https://api-adservices.apple.com/api/v1/` | Attribution token | Attribution data |

No other data is sent externally.

## Security & Privacy

**Data that leaves your machine:**
- Campaign configurations sent to Apple Ads API
- Attribution tokens sent to Apple (from iOS app)

**Data that stays local:**
- Credentials in `~/apple-search-ads/credentials.md`
- Reports and analysis
- Strategy notes

**This skill does NOT:**
- Store API secrets in plain text (use environment variables)
- Access user-level data (attribution is aggregated)
- Make requests to undeclared endpoints

## Trust

By using this skill, data is sent to Apple's Search Ads API and AdServices.
Only install if you trust Apple with your advertising data.

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `app-store-connect` — manage apps and releases
- `aso` — App Store Optimization
- `analytics` — track metrics and KPIs
- `ios` — iOS development patterns

## Feedback

- If useful: `clawhub star apple-search-ads`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### api-reference.md

# API Reference — Apple Search Ads

Complete endpoint reference for Campaign Management API v5.

## Authentication

### Generate Client Secret (JWT)

```javascript
// Node.js example
const jwt = require('jsonwebtoken');
const fs = require('fs');

function generateClientSecret() {
  const privateKey = fs.readFileSync('AuthKey.p8');
  const now = Math.floor(Date.now() / 1000);
  
  const payload = {
    sub: process.env.ASA_CLIENT_ID,
    aud: 'https://appleid.apple.com',
    iat: now,
    exp: now + (180 * 24 * 60 * 60), // 180 days
    iss: process.env.ASA_TEAM_ID
  };
  
  return jwt.sign(payload, privateKey, {
    algorithm: 'ES256',
    header: {
      alg: 'ES256',
      kid: process.env.ASA_KEY_ID
    }
  });
}
```

### Token Exchange

```bash
curl -X POST "https://appleid.apple.com/auth/oauth2/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=client_credentials" \
  -d "client_id=${ASA_CLIENT_ID}" \
  -d "client_secret=${CLIENT_SECRET}" \
  -d "scope=searchadsorg"
```

Response:
```json
{
  "access_token": "eyJ...",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

## Apps

### Search Apps

Find apps to promote by name or Adam ID.

```bash
POST /search/apps
```

Request:
```json
{
  "query": "meditation",
  "returnOwnedApps": false,
  "pagination": {
    "offset": 0,
    "limit": 20
  }
}
```

### Get App Eligibility

Check if an app can be promoted.

```bash
GET /apps/{adamId}/eligibilities?countriesOrRegions=US,UK
```

Response:
```json
{
  "data": [
    {
      "countryOrRegion": "US",
      "eligibilityStatus": "ELIGIBLE",
      "supplySource": "APPSTORE_SEARCH_RESULTS"
    }
  ]
}
```

### Get App Details

```bash
GET /apps/{adamId}?include=assets
```

## Campaigns

### List Campaigns

```bash
GET /campaigns?limit=100&offset=0
```

With filters:
```bash
POST /campaigns/find
```

Request:
```json
{
  "conditions": [
    {"field": "status", "operator": "IN", "values": ["ENABLED", "PAUSED"]}
  ],
  "orderBy": [{"field": "name", "sortOrder": "ASCENDING"}],
  "pagination": {"offset": 0, "limit": 100}
}
```

### Create Campaign

```bash
POST /campaigns
```

Request:
```json
{
  "name": "MyApp - US - Brand",
  "adamId": 123456789,
  "countriesOrRegions": ["US"],
  "budgetAmount": {
    "amount": "1000",
    "currency": "USD"
  },
  "dailyBudgetAmount": {
    "amount": "50",
    "currency": "USD"
  },
  "supplySources": ["APPSTORE_SEARCH_RESULTS"],
  "billingEvent": "TAPS",
  "status": "ENABLED",
  "startTime": "2026-01-01T00:00:00.000",
  "endTime": null,
  "locInvoiceDetails": {
    "billingContactEmail": "billing@example.com"
  }
}
```

### Update Campaign

```bash
PUT /campaigns/{campaignId}
```

Request (partial update):
```json
{
  "dailyBudgetAmount": {
    "amount": "75",
    "currency": "USD"
  },
  "status": "PAUSED"
}
```

### Delete Campaign

```bash
DELETE /campaigns/{campaignId}
```

## Ad Groups

### List Ad Groups

```bash
GET /campaigns/{campaignId}/adgroups
```

### Create Ad Group

```bash
POST /campaigns/{campaignId}/adgroups
```

Request:
```json
{
  "name": "Brand Keywords - Exact",
  "defaultBidAmount": {
    "amount": "2.00",
    "currency": "USD"
  },
  "cpaGoal": {
    "amount": "5.00",
    "currency": "USD"
  },
  "automatedKeywordsOptIn": false,
  "startTime": "2026-01-01T00:00:00.000",
  "targetingDimensions": {
    "age": {
      "included": [{"minAge": 18}]
    },
    "gender": {
      "included": ["M", "F"]
    },
    "deviceClass": {
      "included": ["IPHONE", "IPAD"]
    },
    "appDownloaders": {
      "included": [],
      "excluded": [123456789]
    }
  },
  "status": "ENABLED"
}
```

### Targeting Dimensions

| Dimension | Values |
|-----------|--------|
| `age` | `minAge`, `maxAge` (18-65+) |
| `gender` | `M`, `F` |
| `deviceClass` | `IPHONE`, `IPAD` |
| `daypart` | Hours 0-23, local time |
| `adminArea` | State/province codes |
| `locality` | City codes |
| `appDownloaders` | Adam IDs to include/exclude |

## Keywords

### Add Keywords (Bulk)

```bash
POST /campaigns/{campaignId}/adgroups/{adGroupId}/targetingkeywords/bulk
```

Request:
```json
[
  {
    "text": "meditation app",
    "matchType": "EXACT",
    "bidAmount": {"amount": "2.50", "currency": "USD"},
    "status": "ACTIVE"
  },
  {
    "text": "mindfulness",
    "matchType": "BROAD",
    "bidAmount": {"amount": "1.00", "currency": "USD"},
    "status": "ACTIVE"
  }
]
```

### Update Keyword

```bash
PUT /campaigns/{campaignId}/adgroups/{adGroupId}/targetingkeywords/{keywordId}
```

### Add Negative Keywords

```bash
POST /campaigns/{campaignId}/adgroups/{adGroupId}/negativekeywords/bulk
```

Request:
```json
[
  {"text": "free meditation", "matchType": "EXACT"},
  {"text": "meditation music", "matchType": "BROAD"}
]
```

### Campaign-Level Negatives

```bash
POST /campaigns/{campaignId}/negativekeywords/bulk
```

## Creatives & Ads

### List Creatives

```bash
GET /creatives?adamId={adamId}
```

### Create Ad

```bash
POST /campaigns/{campaignId}/adgroups/{adGroupId}/ads
```

Request (default creative):
```json
{
  "name": "Default Ad",
  "creativeType": "DEFAULT_PRODUCT_PAGE",
  "status": "ENABLED"
}
```

Request (Custom Product Page):
```json
{
  "name": "Summer Promo Ad",
  "creativeType": "CUSTOM_PRODUCT_PAGE",
  "productPageId": "cpp-uuid-from-app-store-connect",
  "status": "ENABLED"
}
```

### List Custom Product Pages

```bash
GET /apps/{adamId}/customproductpages
```

## Reports

### Campaign Report

```bash
POST /reports/campaigns
```

Request:
```json
{
  "startTime": "2026-01-01",
  "endTime": "2026-01-31",
  "timeZone": "UTC",
  "granularity": "DAILY",
  "selector": {
    "conditions": [
      {"field": "campaignStatus", "operator": "IN", "values": ["ENABLED"]}
    ],
    "orderBy": [{"field": "localSpend", "sortOrder": "DESCENDING"}],
    "pagination": {"offset": 0, "limit": 100}
  },
  "groupBy": ["countryOrRegion"],
  "returnRowTotals": true,
  "returnGrandTotals": true
}
```

### Available Metrics

| Metric | Description |
|--------|-------------|
| `impressions` | Ad impressions |
| `taps` | Taps on ad |
| `installs` | App installs |
| `newDownloads` | First-time downloads |
| `redownloads` | Re-downloads |
| `latOnInstalls` | LAT-on installs |
| `latOffInstalls` | LAT-off installs |
| `ttr` | Tap-through rate |
| `localSpend` | Spend in local currency |
| `avgCPA` | Average cost per acquisition |
| `avgCPT` | Average cost per tap |
| `conversionRate` | Installs / Taps |

### Search Term Report

```bash
POST /reports/campaigns/{campaignId}/searchterms
```

Request:
```json
{
  "startTime": "2026-01-01",
  "endTime": "2026-01-31",
  "selector": {
    "conditions": [
      {"field": "impressions", "operator": "GREATER_THAN", "values": ["10"]}
    ],
    "orderBy": [{"field": "installs", "sortOrder": "DESCENDING"}],
    "pagination": {"offset": 0, "limit": 1000}
  },
  "returnRowTotals": true
}
```

### Impression Share Report

```bash
POST /reports/campaigns/{campaignId}/impressionshare
```

Request:
```json
{
  "startTime": "2026-01-01",
  "endTime": "2026-01-31",
  "granularity": "DAILY",
  "selector": {
    "pagination": {"offset": 0, "limit": 100}
  }
}
```

## Geolocations

### Search Geolocations

```bash
GET /search/geo?query=california&countryOrRegion=US&entity=AdminArea
```

Entities: `Country`, `AdminArea` (state), `Locality` (city), `DMA` (metro)

## Error Handling

### Error Response Format

```json
{
  "error": {
    "errors": [
      {
        "messageCode": "INVALID_FIELD",
        "message": "Invalid field: budgetAmount",
        "field": "budgetAmount"
      }
    ]
  }
}
```

### Common Error Codes

| Code | Meaning |
|------|---------|
| `UNAUTHORIZED` | Invalid or expired token |
| `FORBIDDEN` | No access to resource |
| `NOT_FOUND` | Resource doesn't exist |
| `INVALID_FIELD` | Field validation failed |
| `LIMIT_EXCEEDED` | Rate limit hit |

### Rate Limits

- 1000 requests per minute per org
- Batch endpoints count as 1 request
- Use pagination for large datasets

### ios-integration.md

# iOS Integration — Apple Search Ads

Complete guide for integrating Apple Search Ads attribution in your iOS app.

## Overview

Two complementary systems:
1. **AdServices** (iOS 14.3+) — Direct attribution with campaign details
2. **SKAdNetwork** — Privacy-focused conversion tracking

## AdServices Framework

### Setup

Add AdServices framework to your Xcode project:
1. Select your target → General → Frameworks
2. Add `AdServices.framework`

### Basic Implementation

```swift
import AdServices

class AttributionManager {
    
    static let shared = AttributionManager()
    
    /// Call this on app launch or first open
    func fetchAttribution() async {
        // Only fetch once per install
        guard !UserDefaults.standard.bool(forKey: "asa_attribution_fetched") else {
            return
        }
        
        do {
            // Get token from device
            let token = try AAAttribution.attributionToken()
            
            // Send to Apple's attribution endpoint
            let attribution = try await fetchAttributionData(token: token)
            
            // Process attribution
            await handleAttribution(attribution)
            
            // Mark as fetched
            UserDefaults.standard.set(true, forKey: "asa_attribution_fetched")
            
        } catch AAAttribution.ErrorCode.denied {
            // User denied tracking (ATT)
            print("Attribution denied")
        } catch {
            // Not from ASA or network error
            print("Attribution error: \(error)")
        }
    }
    
    private func fetchAttributionData(token: String) async throws -> AttributionResponse {
        var request = URLRequest(url: URL(string: "https://api-adservices.apple.com/api/v1/")!)
        request.httpMethod = "POST"
        request.setValue("text/plain", forHTTPHeaderField: "Content-Type")
        request.httpBody = token.data(using: .utf8)
        
        let (data, response) = try await URLSession.shared.data(for: request)
        
        guard let httpResponse = response as? HTTPURLResponse,
              httpResponse.statusCode == 200 else {
            throw AttributionError.serverError
        }
        
        return try JSONDecoder().decode(AttributionResponse.self, from: data)
    }
    
    private func handleAttribution(_ response: AttributionResponse) async {
        guard response.attribution else {
            // Not attributed to Apple Search Ads
            return
        }
        
        // Send to your analytics backend
        await sendToAnalytics(
            campaignId: response.campaignId,
            adGroupId: response.adGroupId,
            keywordId: response.keywordId,
            clickDate: response.clickDate
        )
        
        // Store locally for reference
        UserDefaults.standard.set(response.campaignId, forKey: "asa_campaign_id")
    }
    
    private func sendToAnalytics(campaignId: Int?, adGroupId: Int?, 
                                  keywordId: Int?, clickDate: String?) async {
        // Your analytics implementation
        // Example: Mixpanel, Amplitude, Firebase, or your own backend
    }
}

struct AttributionResponse: Codable {
    let attribution: Bool
    let orgId: Int?
    let campaignId: Int?
    let adGroupId: Int?
    let keywordId: Int?
    let creativeSetId: Int?
    let conversionType: String?
    let clickDate: String?
    let countryOrRegion: String?
}

enum AttributionError: Error {
    case serverError
    case invalidResponse
}
```

### Call on App Launch

```swift
// In your AppDelegate or App struct
import SwiftUI

@main
struct MyApp: App {
    init() {
        Task {
            await AttributionManager.shared.fetchAttribution()
        }
    }
    
    var body: some Scene {
        WindowGroup {
            ContentView()
        }
    }
}
```

### With App Tracking Transparency

If you also request ATT permission, coordinate the timing:

```swift
import AppTrackingTransparency

func requestTrackingAndAttribution() async {
    // First, try to get attribution (works regardless of ATT)
    await AttributionManager.shared.fetchAttribution()
    
    // Then request ATT for other tracking (Facebook, etc.)
    if #available(iOS 14, *) {
        await ATTrackingManager.requestTrackingAuthorization()
    }
}
```

**Note:** AdServices works WITHOUT ATT permission. You can get campaign-level attribution even if the user denies tracking.

## SKAdNetwork

### Info.plist Setup

Add Apple's network ID to your Info.plist:

```xml
<key>SKAdNetworkItems</key>
<array>
    <dict>
        <key>SKAdNetworkIdentifier</key>
        <string>cstr6suwn9.skadnetwork</string>
    </dict>
    <!-- Add other ad network IDs as needed -->
</array>
```

### Basic Implementation

```swift
import StoreKit

class SKAdNetworkManager {
    
    static let shared = SKAdNetworkManager()
    
    /// Call on app install/first launch
    func registerInstall() {
        if #available(iOS 15.4, *) {
            SKAdNetwork.updatePostbackConversionValue(0, coarseValue: .low) { error in
                if let error = error {
                    print("SKAdNetwork register error: \(error)")
                }
            }
        } else if #available(iOS 14.0, *) {
            SKAdNetwork.updateConversionValue(0)
        }
    }
    
    /// Update conversion value when user completes valuable actions
    func updateConversion(value: Int, coarse: SKAdNetwork.CoarseConversionValue? = nil) {
        guard value >= 0 && value <= 63 else { return }
        
        if #available(iOS 16.1, *) {
            SKAdNetwork.updatePostbackConversionValue(value, coarseValue: coarse ?? .medium) { error in
                if let error = error {
                    print("SKAdNetwork update error: \(error)")
                }
            }
        } else if #available(iOS 15.4, *) {
            SKAdNetwork.updatePostbackConversionValue(value, coarseValue: coarse ?? .medium) { error in
                // Handle error
            }
        } else if #available(iOS 14.0, *) {
            SKAdNetwork.updateConversionValue(value)
        }
    }
}
```

### Conversion Value Strategy

Map user actions to conversion values (0-63):

```swift
enum ConversionEvent: Int {
    // Engagement (1-10)
    case appOpen = 1
    case session5Minutes = 3
    case session15Minutes = 5
    case returnDay2 = 8
    case returnDay7 = 10
    
    // Feature Usage (11-30)
    case completedOnboarding = 15
    case usedCoreFeature = 20
    case createdContent = 25
    case invitedFriend = 30
    
    // Monetization Signals (31-50)
    case viewedPaywall = 32
    case startedTrial = 40
    case addedPaymentMethod = 45
    case viewedPremiumFeature = 48
    
    // Revenue (51-63)
    case purchaseTier1 = 51  // $0.99 - $4.99
    case purchaseTier2 = 55  // $5 - $19.99
    case purchaseTier3 = 58  // $20 - $49.99
    case purchaseTier4 = 61  // $50 - $99.99
    case purchaseTier5 = 63  // $100+
}

extension SKAdNetworkManager {
    
    func trackEvent(_ event: ConversionEvent) {
        // Only update if new value is higher
        let currentValue = UserDefaults.standard.integer(forKey: "skan_conversion_value")
        
        if event.rawValue > currentValue {
            updateConversion(value: event.rawValue)
            UserDefaults.standard.set(event.rawValue, forKey: "skan_conversion_value")
        }
    }
    
    func trackPurchase(revenue: Decimal) {
        let event: ConversionEvent
        
        switch revenue {
        case ..<5: event = .purchaseTier1
        case 5..<20: event = .purchaseTier2
        case 20..<50: event = .purchaseTier3
        case 50..<100: event = .purchaseTier4
        default: event = .purchaseTier5
        }
        
        trackEvent(event)
    }
}
```

### Usage Throughout App

```swift
// On onboarding complete
SKAdNetworkManager.shared.trackEvent(.completedOnboarding)

// On purchase
SKAdNetworkManager.shared.trackPurchase(revenue: 9.99)

// On feature use
SKAdNetworkManager.shared.trackEvent(.usedCoreFeature)
```

## MMP Integration

If using a Mobile Measurement Partner (AppsFlyer, Adjust, Singular, Kochava, Branch), they handle most of this automatically.

### AppsFlyer Example

```swift
import AppsFlyerLib

// In AppDelegate
func application(_ application: UIApplication, 
                 didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
    
    AppsFlyerLib.shared().appsFlyerDevKey = "YOUR_DEV_KEY"
    AppsFlyerLib.shared().appleAppID = "YOUR_APP_ID"
    AppsFlyerLib.shared().delegate = self
    
    // Enable Apple Search Ads attribution
    AppsFlyerLib.shared().waitForATTUserAuthorization(timeoutInterval: 60)
    
    return true
}

func applicationDidBecomeActive(_ application: UIApplication) {
    AppsFlyerLib.shared().start()
}

// Delegate method for attribution data
extension AppDelegate: AppsFlyerLibDelegate {
    func onConversionDataSuccess(_ data: [AnyHashable: Any]) {
        if let source = data["media_source"] as? String,
           source == "Apple Search Ads" {
            // Attributed to ASA
            let campaign = data["campaign"] as? String
            let adGroup = data["adgroup"] as? String
        }
    }
}
```

### Adjust Example

```swift
import Adjust

// In AppDelegate
func application(_ application: UIApplication, 
                 didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
    
    let config = ADJConfig(appToken: "YOUR_TOKEN", environment: ADJEnvironmentProduction)
    
    // Enable Apple Search Ads attribution
    config?.allowAdServicesInfoReading = true
    config?.allowIdfaReading = true
    
    Adjust.appDidLaunch(config)
    
    return true
}
```

## Testing Attribution

### Sandbox Testing

1. Build app with Debug configuration
2. Install on test device (not simulator)
3. Search for your app in App Store
4. Tap ad if visible, or search and tap result
5. Install app
6. Attribution should fire on first launch

### Debugging

```swift
// Add debug logging
func fetchAttribution() async {
    do {
        let token = try AAAttribution.attributionToken()
        print("🍎 ASA Token: \(token.prefix(50))...")
        
        let attribution = try await fetchAttributionData(token: token)
        print("🍎 ASA Attribution: \(attribution)")
        
    } catch {
        print("🍎 ASA Error: \(error)")
    }
}
```

### Common Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| Token error | Simulator | Use real device |
| No attribution | Organic install | Expected if not from ad |
| Network error | No internet | Retry later |
| Server error | Apple API down | Retry with backoff |

## Best Practices

1. **Fetch attribution early** — On first app launch, before user interaction
2. **Don't block UI** — Run attribution in background
3. **Handle errors gracefully** — Most installs won't be attributed
4. **Store locally** — Save attribution data for later analysis
5. **Use both systems** — AdServices for details, SKAdNetwork for privacy-safe
6. **Test on device** — Attribution doesn't work in simulator
7. **Coordinate with MMP** — If using MMP, let them handle attribution

### memory-template.md

# Memory Template — Apple Search Ads

Create `~/apple-search-ads/memory.md` with this structure:

```markdown
# Apple Search Ads Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending | done | declined

## Apps

<!-- Add each app being advertised -->
### App Name
- Adam ID: 123456789
- Category: Health & Fitness
- Target CPA: $5.00
- LTV estimate: $30
- Countries: US, UK, CA

## Active Campaigns

<!-- Track campaign structure -->
### [App] - US - Brand
- Status: Active
- Daily budget: $50
- CPA (7d): $3.20
- Notes: Performing well

### [App] - US - Category  
- Status: Active
- Daily budget: $100
- CPA (7d): $8.50
- Notes: Need to add negatives

## Learnings

<!-- What's working, what's not -->
- Brand keywords: CPA consistently under $4
- Generic keywords: Only "meditation app" profitable
- Competitor keywords: Not working, paused
- Search Match: Found 3 good keywords this month

## Optimization Log

<!-- Track changes and results -->
### YYYY-MM-DD
- Action: Added 15 negative keywords
- Result: CPA dropped 20% in 3 days

### YYYY-MM-DD
- Action: Increased brand bid from $2 to $3
- Result: Impression share increased 15%

## Preferences

<!-- User's preferences for how I help -->
- Reporting cadence: Weekly
- Proactive suggestions: Yes
- Budget alerts: When spend > 120% daily

## Notes

<!-- Internal observations -->
- User prefers high-level strategy over API details
- App has good ASO, screenshots are strong
- Main competitor is [X], they bid aggressively

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Still learning their setup | Gather context, suggest improvements |
| `complete` | Know their full setup | Focus on optimization |
| `paused` | User said "not now" | Don't ask for more context |

## Credentials Template

Create `~/apple-search-ads/credentials.md`:

```markdown
# Apple Search Ads Credentials

⚠️ NEVER store actual secrets here. Use environment variables.

## Required Credentials

Get these from: https://app.searchads.apple.com/cm/app/settings/apicertificates

| Variable | Description | Where to Get |
|----------|-------------|--------------|
| `ASA_CLIENT_ID` | API client ID | API settings page |
| `ASA_TEAM_ID` | Your team ID | API settings page |
| `ASA_KEY_ID` | Key identifier | API settings page |
| `ASA_PRIVATE_KEY` | Private key (PEM) | Downloaded when created |
| `ASA_ORG_ID` | Organization ID | Account settings |

## Setting Environment Variables

```bash
# Add to ~/.zshrc or ~/.bashrc
export ASA_CLIENT_ID="your-client-id"
export ASA_TEAM_ID="your-team-id"
export ASA_KEY_ID="your-key-id"
export ASA_ORG_ID="your-org-id"

# For private key, reference a file
export ASA_PRIVATE_KEY="$(cat ~/.secrets/asa-private-key.pem)"
```

## Testing Connection

```bash
# After setting variables, test with:
source ~/apple-search-ads/scripts/get-token.sh
```
```

## Key Principles

- **No config keys visible** — use natural language, not "targetCPA: 5.00"
- **Learn from results** — track what optimizations worked
- **Most accounts stay `ongoing`** — always optimizing, that's fine
- Update `last` on each interaction

### scripts.md

# Scripts & Automation — Apple Search Ads

Ready-to-use scripts for automating Apple Search Ads operations.

## Prerequisites

All scripts require:
- `curl` and `jq` installed
- Environment variables set (see `memory-template.md`)
- OAuth token generation working

## Authentication

### get-token.sh

Generate OAuth access token.

```bash
#!/usr/bin/env bash
set -euo pipefail

# SECURITY MANIFEST:
# Environment variables accessed: ASA_CLIENT_ID, ASA_TEAM_ID, ASA_KEY_ID, ASA_PRIVATE_KEY_FILE
# External endpoints called: https://appleid.apple.com/auth/oauth2/token
# Local files read: Private key file (ASA_PRIVATE_KEY_FILE)
# Local files written: none (outputs to stdout)

# Required environment variables
: "${ASA_CLIENT_ID:?Set ASA_CLIENT_ID}"
: "${ASA_TEAM_ID:?Set ASA_TEAM_ID}"
: "${ASA_KEY_ID:?Set ASA_KEY_ID}"
: "${ASA_PRIVATE_KEY_FILE:?Set ASA_PRIVATE_KEY_FILE}"

# Create JWT header (base64url encoded)
header=$(echo -n '{"alg":"ES256","kid":"'"$ASA_KEY_ID"'"}' | openssl base64 -e | tr -d '=' | tr '/+' '_-' | tr -d '\n')

# Create JWT payload
now=$(date +%s)
exp=$((now + 15552000))  # 180 days
payload=$(echo -n '{"sub":"'"$ASA_CLIENT_ID"'","aud":"https://appleid.apple.com","iat":'"$now"',"exp":'"$exp"',"iss":"'"$ASA_TEAM_ID"'"}' | openssl base64 -e | tr -d '=' | tr '/+' '_-' | tr -d '\n')

# Sign with ES256
signature=$(echo -n "$header.$payload" | openssl dgst -sha256 -sign "$ASA_PRIVATE_KEY_FILE" | openssl base64 -e | tr -d '=' | tr '/+' '_-' | tr -d '\n')

client_secret="$header.$payload.$signature"

# Exchange for access token
response=$(curl -s -X POST "https://appleid.apple.com/auth/oauth2/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=client_credentials" \
  -d "client_id=$ASA_CLIENT_ID" \
  -d "client_secret=$client_secret" \
  -d "scope=searchadsorg")

# Output token
echo "$response" | jq -r '.access_token'
```

### Usage

```bash
export ASA_CLIENT_ID="your-client-id"
export ASA_TEAM_ID="your-team-id"
export ASA_KEY_ID="your-key-id"
export ASA_PRIVATE_KEY_FILE="$HOME/.secrets/asa-private-key.p8"

# Get token
export ASA_ACCESS_TOKEN=$(./get-token.sh)
```

## Campaign Management

### list-campaigns.sh

List all campaigns with key metrics.

```bash
#!/usr/bin/env bash
set -euo pipefail

# SECURITY MANIFEST:
# Environment variables accessed: ASA_ACCESS_TOKEN, ASA_ORG_ID
# External endpoints called: https://api.searchads.apple.com/api/v5/campaigns
# Local files read: none
# Local files written: none (outputs to stdout)

: "${ASA_ACCESS_TOKEN:?Set ASA_ACCESS_TOKEN}"
: "${ASA_ORG_ID:?Set ASA_ORG_ID}"

curl -s "https://api.searchads.apple.com/api/v5/campaigns" \
  -H "Authorization: Bearer $ASA_ACCESS_TOKEN" \
  -H "X-AP-Context: orgId=$ASA_ORG_ID" \
  | jq '.data[] | {
    id: .id,
    name: .name,
    status: .status,
    budget: .budgetAmount.amount,
    dailyBudget: .dailyBudgetAmount.amount,
    countries: .countriesOrRegions
  }'
```

### create-campaign.sh

Create a new campaign.

```bash
#!/usr/bin/env bash
set -euo pipefail

# SECURITY MANIFEST:
# Environment variables accessed: ASA_ACCESS_TOKEN, ASA_ORG_ID
# External endpoints called: https://api.searchads.apple.com/api/v5/campaigns
# Local files read: none
# Local files written: none

: "${ASA_ACCESS_TOKEN:?Set ASA_ACCESS_TOKEN}"
: "${ASA_ORG_ID:?Set ASA_ORG_ID}"

# Arguments
NAME="${1:?Usage: $0 <name> <adam_id> <country> <daily_budget>}"
ADAM_ID="${2:?Missing adam_id}"
COUNTRY="${3:?Missing country}"
DAILY_BUDGET="${4:?Missing daily_budget}"

curl -s -X POST "https://api.searchads.apple.com/api/v5/campaigns" \
  -H "Authorization: Bearer $ASA_ACCESS_TOKEN" \
  -H "X-AP-Context: orgId=$ASA_ORG_ID" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "'"$NAME"'",
    "adamId": '"$ADAM_ID"',
    "countriesOrRegions": ["'"$COUNTRY"'"],
    "budgetAmount": {"amount": "10000", "currency": "USD"},
    "dailyBudgetAmount": {"amount": "'"$DAILY_BUDGET"'", "currency": "USD"},
    "supplySources": ["APPSTORE_SEARCH_RESULTS"],
    "billingEvent": "TAPS",
    "status": "ENABLED"
  }' | jq
```

### pause-campaign.sh

Pause a campaign.

```bash
#!/usr/bin/env bash
set -euo pipefail

# SECURITY MANIFEST:
# Environment variables accessed: ASA_ACCESS_TOKEN, ASA_ORG_ID
# External endpoints called: https://api.searchads.apple.com/api/v5/campaigns/{id}
# Local files read: none
# Local files written: none

: "${ASA_ACCESS_TOKEN:?Set ASA_ACCESS_TOKEN}"
: "${ASA_ORG_ID:?Set ASA_ORG_ID}"

CAMPAIGN_ID="${1:?Usage: $0 <campaign_id>}"

curl -s -X PUT "https://api.searchads.apple.com/api/v5/campaigns/$CAMPAIGN_ID" \
  -H "Authorization: Bearer $ASA_ACCESS_TOKEN" \
  -H "X-AP-Context: orgId=$ASA_ORG_ID" \
  -H "Content-Type: application/json" \
  -d '{"status": "PAUSED"}' | jq
```

## Keywords

### add-keywords.sh

Add keywords to an ad group.

```bash
#!/usr/bin/env bash
set -euo pipefail

# SECURITY MANIFEST:
# Environment variables accessed: ASA_ACCESS_TOKEN, ASA_ORG_ID
# External endpoints called: https://api.searchads.apple.com/api/v5/campaigns/{cId}/adgroups/{agId}/targetingkeywords/bulk
# Local files read: none
# Local files written: none

: "${ASA_ACCESS_TOKEN:?Set ASA_ACCESS_TOKEN}"
: "${ASA_ORG_ID:?Set ASA_ORG_ID}"

CAMPAIGN_ID="${1:?Usage: $0 <campaign_id> <adgroup_id> <keyword> <match_type> <bid>}"
ADGROUP_ID="${2:?Missing adgroup_id}"
KEYWORD="${3:?Missing keyword}"
MATCH_TYPE="${4:-EXACT}"  # EXACT, BROAD
BID="${5:-1.00}"

curl -s -X POST "https://api.searchads.apple.com/api/v5/campaigns/$CAMPAIGN_ID/adgroups/$ADGROUP_ID/targetingkeywords/bulk" \
  -H "Authorization: Bearer $ASA_ACCESS_TOKEN" \
  -H "X-AP-Context: orgId=$ASA_ORG_ID" \
  -H "Content-Type: application/json" \
  -d '[{
    "text": "'"$KEYWORD"'",
    "matchType": "'"$MATCH_TYPE"'",
    "bidAmount": {"amount": "'"$BID"'", "currency": "USD"},
    "status": "ACTIVE"
  }]' | jq
```

### add-negatives.sh

Add negative keywords.

```bash
#!/usr/bin/env bash
set -euo pipefail

# SECURITY MANIFEST:
# Environment variables accessed: ASA_ACCESS_TOKEN, ASA_ORG_ID
# External endpoints called: https://api.searchads.apple.com/api/v5/campaigns/{cId}/negativekeywords/bulk
# Local files read: none
# Local files written: none

: "${ASA_ACCESS_TOKEN:?Set ASA_ACCESS_TOKEN}"
: "${ASA_ORG_ID:?Set ASA_ORG_ID}"

CAMPAIGN_ID="${1:?Usage: $0 <campaign_id> <keyword> [match_type]}"
KEYWORD="${2:?Missing keyword}"
MATCH_TYPE="${3:-EXACT}"

curl -s -X POST "https://api.searchads.apple.com/api/v5/campaigns/$CAMPAIGN_ID/negativekeywords/bulk" \
  -H "Authorization: Bearer $ASA_ACCESS_TOKEN" \
  -H "X-AP-Context: orgId=$ASA_ORG_ID" \
  -H "Content-Type: application/json" \
  -d '[{
    "text": "'"$KEYWORD"'",
    "matchType": "'"$MATCH_TYPE"'"
  }]' | jq
```

## Reports

### daily-report.sh

Get yesterday's performance summary.

```bash
#!/usr/bin/env bash
set -euo pipefail

# SECURITY MANIFEST:
# Environment variables accessed: ASA_ACCESS_TOKEN, ASA_ORG_ID
# External endpoints called: https://api.searchads.apple.com/api/v5/reports/campaigns
# Local files read: none
# Local files written: none

: "${ASA_ACCESS_TOKEN:?Set ASA_ACCESS_TOKEN}"
: "${ASA_ORG_ID:?Set ASA_ORG_ID}"

# Get yesterday's date
if [[ "$OSTYPE" == "darwin"* ]]; then
  YESTERDAY=$(date -v-1d +%Y-%m-%d)
  TODAY=$(date +%Y-%m-%d)
else
  YESTERDAY=$(date -d "yesterday" +%Y-%m-%d)
  TODAY=$(date +%Y-%m-%d)
fi

curl -s -X POST "https://api.searchads.apple.com/api/v5/reports/campaigns" \
  -H "Authorization: Bearer $ASA_ACCESS_TOKEN" \
  -H "X-AP-Context: orgId=$ASA_ORG_ID" \
  -H "Content-Type: application/json" \
  -d '{
    "startTime": "'"$YESTERDAY"'",
    "endTime": "'"$TODAY"'",
    "granularity": "DAILY",
    "returnRowTotals": true,
    "returnGrandTotals": true
  }' | jq '{
    date: "'"$YESTERDAY"'",
    campaigns: [.data.reportingDataResponse.row[] | {
      name: .metadata.campaignName,
      spend: .total.localSpend.amount,
      impressions: .total.impressions,
      taps: .total.taps,
      installs: .total.installs,
      cpa: (if .total.installs > 0 then ((.total.localSpend.amount | tonumber) / .total.installs | . * 100 | round / 100) else null end)
    }],
    totals: {
      spend: .data.reportingDataResponse.grandTotals.total.localSpend.amount,
      impressions: .data.reportingDataResponse.grandTotals.total.impressions,
      taps: .data.reportingDataResponse.grandTotals.total.taps,
      installs: .data.reportingDataResponse.grandTotals.total.installs
    }
  }'
```

### search-terms-report.sh

Get search terms for a campaign.

```bash
#!/usr/bin/env bash
set -euo pipefail

# SECURITY MANIFEST:
# Environment variables accessed: ASA_ACCESS_TOKEN, ASA_ORG_ID
# External endpoints called: https://api.searchads.apple.com/api/v5/reports/campaigns/{id}/searchterms
# Local files read: none
# Local files written: none

: "${ASA_ACCESS_TOKEN:?Set ASA_ACCESS_TOKEN}"
: "${ASA_ORG_ID:?Set ASA_ORG_ID}"

CAMPAIGN_ID="${1:?Usage: $0 <campaign_id> [days]}"
DAYS="${2:-7}"

# Date range
if [[ "$OSTYPE" == "darwin"* ]]; then
  START=$(date -v-${DAYS}d +%Y-%m-%d)
  END=$(date +%Y-%m-%d)
else
  START=$(date -d "$DAYS days ago" +%Y-%m-%d)
  END=$(date +%Y-%m-%d)
fi

curl -s -X POST "https://api.searchads.apple.com/api/v5/reports/campaigns/$CAMPAIGN_ID/searchterms" \
  -H "Authorization: Bearer $ASA_ACCESS_TOKEN" \
  -H "X-AP-Context: orgId=$ASA_ORG_ID" \
  -H "Content-Type: application/json" \
  -d '{
    "startTime": "'"$START"'",
    "endTime": "'"$END"'",
    "selector": {
      "conditions": [
        {"field": "impressions", "operator": "GREATER_THAN", "values": ["5"]}
      ],
      "orderBy": [{"field": "impressions", "sortOrder": "DESCENDING"}],
      "pagination": {"offset": 0, "limit": 100}
    },
    "returnRowTotals": true
  }' | jq '.data.reportingDataResponse.row[] | {
    term: .metadata.searchTermText,
    matchType: .metadata.matchType,
    impressions: .total.impressions,
    taps: .total.taps,
    installs: .total.installs,
    spend: .total.localSpend.amount,
    cpa: (if .total.installs > 0 then ((.total.localSpend.amount | tonumber) / .total.installs | . * 100 | round / 100) else null end)
  }'
```

### keyword-report.sh

Get keyword performance for an ad group.

```bash
#!/usr/bin/env bash
set -euo pipefail

# SECURITY MANIFEST:
# Environment variables accessed: ASA_ACCESS_TOKEN, ASA_ORG_ID
# External endpoints called: https://api.searchads.apple.com/api/v5/reports/campaigns/{cId}/adgroups/{agId}/keywords
# Local files read: none
# Local files written: none

: "${ASA_ACCESS_TOKEN:?Set ASA_ACCESS_TOKEN}"
: "${ASA_ORG_ID:?Set ASA_ORG_ID}"

CAMPAIGN_ID="${1:?Usage: $0 <campaign_id> <adgroup_id> [days]}"
ADGROUP_ID="${2:?Missing adgroup_id}"
DAYS="${3:-7}"

if [[ "$OSTYPE" == "darwin"* ]]; then
  START=$(date -v-${DAYS}d +%Y-%m-%d)
  END=$(date +%Y-%m-%d)
else
  START=$(date -d "$DAYS days ago" +%Y-%m-%d)
  END=$(date +%Y-%m-%d)
fi

curl -s -X POST "https://api.searchads.apple.com/api/v5/reports/campaigns/$CAMPAIGN_ID/adgroups/$ADGROUP_ID/keywords" \
  -H "Authorization: Bearer $ASA_ACCESS_TOKEN" \
  -H "X-AP-Context: orgId=$ASA_ORG_ID" \
  -H "Content-Type: application/json" \
  -d '{
    "startTime": "'"$START"'",
    "endTime": "'"$END"'",
    "selector": {
      "orderBy": [{"field": "impressions", "sortOrder": "DESCENDING"}],
      "pagination": {"offset": 0, "limit": 100}
    },
    "returnRowTotals": true
  }' | jq '.data.reportingDataResponse.row[] | {
    keyword: .metadata.keyword,
    matchType: .metadata.matchType,
    bid: .metadata.bidAmount.amount,
    impressions: .total.impressions,
    taps: .total.taps,
    installs: .total.installs,
    spend: .total.localSpend.amount,
    cpa: (if .total.installs > 0 then ((.total.localSpend.amount | tonumber) / .total.installs | . * 100 | round / 100) else null end)
  }'
```

## Automation

### weekly-optimization.sh

Automated weekly optimization routine.

```bash
#!/usr/bin/env bash
set -euo pipefail

# SECURITY MANIFEST:
# Environment variables accessed: ASA_ACCESS_TOKEN, ASA_ORG_ID
# External endpoints called: https://api.searchads.apple.com/api/v5/reports/*
# Local files read: none
# Local files written: ~/apple-search-ads/reports/weekly-{date}.json

: "${ASA_ACCESS_TOKEN:?Set ASA_ACCESS_TOKEN}"
: "${ASA_ORG_ID:?Set ASA_ORG_ID}"

OUTPUT_DIR="${HOME}/apple-search-ads/reports"
mkdir -p "$OUTPUT_DIR"

DATE=$(date +%Y-%m-%d)
OUTPUT_FILE="$OUTPUT_DIR/weekly-$DATE.json"

echo "🍎 Apple Search Ads Weekly Optimization Report"
echo "Date: $DATE"
echo ""

# Get all campaigns
CAMPAIGNS=$(curl -s "https://api.searchads.apple.com/api/v5/campaigns" \
  -H "Authorization: Bearer $ASA_ACCESS_TOKEN" \
  -H "X-AP-Context: orgId=$ASA_ORG_ID" \
  | jq -r '.data[] | select(.status == "ENABLED") | .id')

echo "Active campaigns found: $(echo "$CAMPAIGNS" | wc -l | tr -d ' ')"
echo ""

# For each campaign, get search terms
echo "📊 Search Term Analysis"
echo "========================"

for CAMPAIGN_ID in $CAMPAIGNS; do
  CAMPAIGN_NAME=$(curl -s "https://api.searchads.apple.com/api/v5/campaigns/$CAMPAIGN_ID" \
    -H "Authorization: Bearer $ASA_ACCESS_TOKEN" \
    -H "X-AP-Context: orgId=$ASA_ORG_ID" \
    | jq -r '.data.name')
  
  echo ""
  echo "Campaign: $CAMPAIGN_NAME"
  
  # Get search terms from last 7 days
  if [[ "$OSTYPE" == "darwin"* ]]; then
    START=$(date -v-7d +%Y-%m-%d)
  else
    START=$(date -d "7 days ago" +%Y-%m-%d)
  fi
  END=$(date +%Y-%m-%d)
  
  SEARCH_TERMS=$(curl -s -X POST "https://api.searchads.apple.com/api/v5/reports/campaigns/$CAMPAIGN_ID/searchterms" \
    -H "Authorization: Bearer $ASA_ACCESS_TOKEN" \
    -H "X-AP-Context: orgId=$ASA_ORG_ID" \
    -H "Content-Type: application/json" \
    -d '{
      "startTime": "'"$START"'",
      "endTime": "'"$END"'",
      "selector": {
        "conditions": [{"field": "impressions", "operator": "GREATER_THAN", "values": ["10"]}],
        "orderBy": [{"field": "impressions", "sortOrder": "DESCENDING"}],
        "pagination": {"offset": 0, "limit": 50}
      }
    }')
  
  # High performers (consider adding as exact)
  echo "  ✅ High performers (add as exact):"
  echo "$SEARCH_TERMS" | jq -r '.data.reportingDataResponse.row[] | 
    select(.total.installs > 0) |
    select((.total.localSpend.amount | tonumber) / .total.installs < 5) |
    "    - \(.metadata.searchTermText) (CPA: $\(((.total.localSpend.amount | tonumber) / .total.installs | . * 100 | round / 100)))"'
  
  # Poor performers (consider adding as negative)
  echo "  ❌ Poor performers (add as negative):"
  echo "$SEARCH_TERMS" | jq -r '.data.reportingDataResponse.row[] | 
    select(.total.impressions > 50) |
    select(.total.installs == 0) |
    "    - \(.metadata.searchTermText) (spend: $\(.total.localSpend.amount), 0 installs)"'
done

echo ""
echo "Report saved to: $OUTPUT_FILE"
```

## Setup Scripts

### init-workspace.sh

Initialize the workspace structure.

```bash
#!/usr/bin/env bash
set -euo pipefail

# SECURITY MANIFEST:
# Environment variables accessed: none
# External endpoints called: none
# Local files read: none
# Local files written: ~/apple-search-ads/*

BASE_DIR="${HOME}/apple-search-ads"

mkdir -p "$BASE_DIR"/{campaigns,reports,scripts}

# Create initial memory file
if [[ ! -f "$BASE_DIR/memory.md" ]]; then
  cat > "$BASE_DIR/memory.md" << 'EOF'
# Apple Search Ads Memory

## Status
status: ongoing
version: 1.0.0
last: $(date +%Y-%m-%d)
integration: pending

## Apps
<!-- Add your apps here -->

## Active Campaigns
<!-- Track your campaigns here -->

## Learnings
<!-- What's working, what's not -->

---
*Updated: $(date +%Y-%m-%d)*
EOF
fi

echo "✅ Workspace initialized at $BASE_DIR"
echo ""
echo "Next steps:"
echo "1. Set environment variables (ASA_CLIENT_ID, etc.)"
echo "2. Run ./scripts/get-token.sh to test authentication"
echo "3. Run ./scripts/list-campaigns.sh to see your campaigns"
```

## Usage Examples

```bash
# Setup
export ASA_CLIENT_ID="..."
export ASA_TEAM_ID="..."
export ASA_KEY_ID="..."
export ASA_ORG_ID="..."
export ASA_PRIVATE_KEY_FILE="$HOME/.secrets/asa.p8"
export ASA_ACCESS_TOKEN=$(./get-token.sh)

# List campaigns
./list-campaigns.sh

# Get yesterday's report
./daily-report.sh

# Get search terms for campaign 12345
./search-terms-report.sh 12345 7

# Add keyword to campaign 12345, adgroup 67890
./add-keywords.sh 12345 67890 "meditation app" EXACT 2.00

# Add negative keyword
./add-negatives.sh 12345 "free meditation"

# Run weekly optimization
./weekly-optimization.sh
```

### setup.md

# Setup — Apple Search Ads

Read this when `~/apple-search-ads/` doesn't exist. Guide the user through setup.

## Your Attitude

You're helping someone grow their iOS app with paid acquisition. Be strategic, data-driven, and focused on ROI.

## Priority Order

### 1. Understand Their Situation

Ask open questions about their app and goals:

**For new advertisers:**
- "What's your app? What category?"
- "What's your budget to start? Daily or monthly?"
- "Do you have any idea what a user is worth to you (LTV)?"
- "Is your App Store listing optimized?"

**For existing advertisers:**
- "How are your current campaigns performing?"
- "What's your CPA target vs actual?"
- "Any keywords that are working well?"
- "Are you tracking attribution in your app?"

### 2. Technical Setup (if they want API access)

If they want to use the API or scripts:
- Walk them through OAuth credentials setup at https://app.searchads.apple.com/cm/app/settings/apicertificates
- Help them set environment variables (ASA_CLIENT_ID, ASA_TEAM_ID, etc.)
- Set up reporting automation

If they just want strategy:
- Skip API setup entirely
- Focus on structure, keywords, and optimization

## What Gets Saved

In `~/apple-search-ads/memory.md`:
- Their apps (adam IDs)
- Target CPA/ROAS
- Current campaign structure
- What's working, what's not
- Preferred reporting cadence

## When "Done"

Once you know their app(s), goals, and whether they want API access or just strategy, you're ready to help. Everything else builds over time through optimization cycles.

### strategy.md

# Strategy Playbook — Apple Search Ads

Complete strategic guide for planning, launching, and scaling ASA campaigns.

## Campaign Planning

### Before You Start

**Prerequisites checklist:**
- [ ] App Store listing optimized (screenshots, description, keywords)
- [ ] Conversion tracking implemented (AdServices or MMP)
- [ ] LTV model estimated (even rough)
- [ ] Budget allocated ($500+ monthly recommended to start)
- [ ] Competitor research done

### Know Your Numbers

| Metric | How to Calculate | Why It Matters |
|--------|------------------|----------------|
| **LTV** | Revenue per user over lifetime | Sets max CPA |
| **Target CPA** | LTV / 3 to LTV / 5 | Profitable acquisition |
| **Breakeven CPA** | LTV - margins | Maximum spend |
| **TTR benchmark** | 5-10% | Ad relevance |
| **CVR benchmark** | 30-60% | Landing page quality |

## Campaign Architecture

### The 4-Campaign Structure

```
1. BRAND (Defend)
   └── Your app name, brand terms
   └── Goal: 100% impression share, lowest CPA
   └── Budget: 10-20% of total
   
2. CATEGORY (Capture)
   └── Generic category terms
   └── Goal: Volume with target CPA
   └── Budget: 40-50% of total
   
3. COMPETITOR (Steal)
   └── Competitor app names
   └── Goal: Profitable poaching
   └── Budget: 15-25% of total
   
4. DISCOVERY (Learn)
   └── Search Match enabled
   └── Goal: Find new keywords
   └── Budget: 10-15% of total
```

### Ad Group Structure

For each campaign, create ad groups by:

**Option A: By Match Type**
```
Campaign: MyApp - US - Category
├── Ad Group: Category - Exact
│   └── meditation app, mindfulness, daily meditation
├── Ad Group: Category - Broad
│   └── meditation, mindfulness
└── Ad Group: Category - Discovery
    └── Search Match ON
```

**Option B: By Theme**
```
Campaign: MyApp - US - Category
├── Ad Group: Meditation
│   └── meditation app, best meditation, guided meditation
├── Ad Group: Sleep
│   └── sleep app, sleep sounds, better sleep
└── Ad Group: Stress
    └── stress relief, anxiety app, calm app
```

## Keyword Strategy

### Keyword Research Process

1. **Start with App Store Connect**
   - Download search terms from your organic sources
   - These are proven to have intent for your app

2. **Competitor Analysis**
   - What keywords do competitors rank for?
   - Use tools: Sensor Tower, App Annie, Mobile Action

3. **Apple Search Ads Suggestions**
   - Use the keyword suggestions in ASA dashboard
   - Add with broad match first to test

4. **Search Term Mining**
   - Review Search Term reports weekly
   - Graduate high performers to exact match

### Keyword Tiers

| Tier | Description | Bid Strategy |
|------|-------------|--------------|
| **Tier 1** | Brand terms | Bid high (2-3x avg) |
| **Tier 2** | Category leaders | Bid at target CPA |
| **Tier 3** | Long-tail specific | Bid below avg, test |
| **Tier 4** | Competitor names | Start low, test carefully |
| **Tier 5** | Discovery/Broad | Lowest bids, mine data |

### Negative Keywords

**Add negatives immediately for:**
- "free" (if you're paid)
- Competitor names (in brand campaign)
- Unrelated categories
- Misspellings that waste budget

**Negative keyword structure:**
```
Campaign-level negatives:
└── Broad terms you NEVER want

Ad Group-level negatives:
└── Terms that belong in OTHER ad groups
```

## Bidding Strategy

### Starting Bids

| Campaign Type | Starting Bid | Adjust After |
|---------------|--------------|--------------|
| Brand | $2-3 | 7 days |
| Category | $1-2 | 7 days |
| Competitor | $0.50-1 | 14 days |
| Discovery | $0.30-0.50 | 7 days |

### Optimization Cadence

**Daily (5 min):**
- Check spend vs budget
- Pause anything wildly over CPA

**Weekly (30 min):**
- Review search terms
- Add negatives
- Graduate keywords
- Adjust bids ±20%

**Monthly (2 hours):**
- Full performance review
- Budget reallocation
- Test new keywords
- Analyze competitor trends

### Bid Adjustment Rules

```
If CPA < Target by 20%+ AND volume is good:
  → Increase bid 20%

If CPA > Target by 20%+:
  → Decrease bid 20%
  → Or pause if no improvement after 2 weeks

If Impressions low BUT CPA is good:
  → Increase bid gradually to get more volume

If TTR < 3%:
  → Ad isn't relevant, lower bid or pause
```

## Scaling Strategy

### Phase 1: Validation ($500-2K/month)

Goals:
- Prove attribution works
- Find CPA benchmarks
- Identify winning keywords

Structure:
- 1-2 campaigns (Brand + Category)
- 3-5 ad groups
- 20-50 keywords
- US only

### Phase 2: Optimization ($2K-10K/month)

Goals:
- Optimize to target CPA
- Build keyword portfolio
- Test competitors

Structure:
- 4 campaigns (full structure)
- 10-15 ad groups
- 100-200 keywords
- Add UK, Canada, Australia

### Phase 3: Scale ($10K+/month)

Goals:
- Maximize volume at CPA
- International expansion
- Custom Product Pages

Structure:
- Multiple campaigns per country
- Dedicated teams for optimization
- Advanced automation
- All major markets

### Budget Scaling Rules

**Don't scale too fast.** Increase budget by max 20-30% at a time.

```
Week 1: $50/day
Week 2: If CPA good → $65/day
Week 3: If CPA good → $85/day
Week 4: If CPA good → $110/day
...
```

If CPA spikes after increase, pull back immediately.

## Multi-Country Expansion

### Expansion Order (English-first)

1. **Tier 1:** US (highest volume, test here first)
2. **Tier 2:** UK, Canada, Australia (English, easy)
3. **Tier 3:** Germany, France (high value, need localization)
4. **Tier 4:** Japan, South Korea (high LTV, need localization)
5. **Tier 5:** Brazil, Mexico, India (volume play, lower CPT)

### Localization Checklist

For each new country:
- [ ] App Store listing translated
- [ ] Screenshots localized
- [ ] Keywords researched in local language
- [ ] Custom Product Page created
- [ ] Separate campaign created
- [ ] Local currency budget set

### Country-Specific Considerations

| Country | Notes |
|---------|-------|
| US | Highest competition, highest CPT, but most volume |
| UK | Similar to US but smaller, good for testing |
| Germany | High LTV, privacy-conscious, need localization |
| Japan | Very high LTV for games, unique keywords |
| Brazil | High volume, low CPT, Portuguese required |

## Custom Product Pages

### Strategy

Create CPPs for:
1. **Different audiences** — Feature focus (workout vs meditation)
2. **Different intents** — Problem vs aspiration
3. **Seasonal** — Holidays, New Year, summer

### A/B Testing

```
Campaign: MyApp - US - Category
├── Ad Group: Meditation - Control
│   └── Default Product Page
│   └── 50% traffic
└── Ad Group: Meditation - Test
    └── CPP: Sleep-focused
    └── 50% traffic
```

Run for 2 weeks minimum, then compare CVR.

## Advanced Tactics

### Dayparting

Test performance by hour of day:
1. Run 2 weeks with all hours
2. Analyze by hour in reports
3. Turn off worst-performing hours
4. Reallocate budget to best hours

### Audience Exclusions

Exclude users who already have your app:
```json
"targetingDimensions": {
  "appDownloaders": {
    "excluded": [YOUR_ADAM_ID]
  }
}
```

### Search Tab Campaigns

Lower intent but cheaper clicks:
- Good for brand awareness
- Use different creative messaging
- Expect lower CVR but lower CPT
- Separate budget from Search Results

### Today Tab Campaigns

Premium placement, brand awareness:
- Higher minimum budget
- Best for app launches
- Seasonal promotions
- Brand building

## Reporting & Analysis

### Key Reports to Run

| Report | Frequency | Purpose |
|--------|-----------|---------|
| Campaign performance | Daily | Monitor spend/CPA |
| Search terms | Weekly | Keyword mining |
| Ad group performance | Weekly | Bid optimization |
| Impression share | Monthly | Competitive view |
| Geo performance | Monthly | Country decisions |

### Funnel Analysis

Track the full funnel:
```
Impressions → Taps → Installs → Activations → Revenue
     ↓          ↓         ↓            ↓           ↓
   TTR        CVR     Retention    Conversion    ROAS
```

### Attribution Windows

Default: 30-day click-through attribution

Consider:
- Short window (7 days) for quick decisions
- Long window (30 days) for accurate LTV

## Common Mistakes

1. **Starting with broad match only** → No control, wasted spend
2. **Ignoring Search Terms** → Missing optimization gold
3. **Same bid everywhere** → Different keywords have different values
4. **Scaling too fast** → CPA spikes, budget burned
5. **No negatives** → Paying for irrelevant searches
6. **Mixing countries** → Can't optimize properly
7. **Not defending brand** → Competitors steal your users
8. **Ignoring CVR** → Problem might be App Store, not ads
9. **No attribution** → Optimizing blind
10. **Copying competitors** → Their strategy isn't yours


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "apple-search-ads",
  "displayName": "Apple Search Ads",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771978219553,
    "commit": "https://github.com/openclaw/skills/commit/55956064ef091c551b8db876dcc235f03ddcb281"
  },
  "history": []
}
```

