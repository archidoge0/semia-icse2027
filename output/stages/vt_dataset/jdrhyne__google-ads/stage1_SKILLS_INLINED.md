---
name: google-ads
description: "Query, audit, and optimize Google Ads campaigns. Supports two modes: (1) API mode for bulk operations with google-ads Python SDK, (2) Browser automation mode for users without API access - just attach a browser tab to ads.google.com. Use when asked to check ad performance, pause campaigns/keywords, find wasted spend, audit conversion tracking, or optimize Google Ads accounts."
metadata:
  {
    "openclaw":
      {
        "emoji": "📊",
        "requires":
          {
            "anyBins": ["python3"],
            "config": ["~/.google-ads.yaml"],
          },
      },
  }
---

# Google Ads Skill

Manage Google Ads accounts via API or browser automation.

## Mode Selection

**Check which mode to use:**

1. **API Mode** - If user has `google-ads.yaml` configured or `GOOGLE_ADS_*` env vars
2. **Browser Mode** - If user says "I don't have API access" or just wants quick checks

```bash
# Check for API config
ls ~/.google-ads.yaml 2>/dev/null || ls google-ads.yaml 2>/dev/null
```

If no config found, ask: "Do you have Google Ads API credentials, or should I use browser automation?"

---

## Browser Automation Mode (Universal)

**Requirements:** User logged into ads.google.com in browser

### Setup
1. User opens ads.google.com and logs in
2. User clicks Clawdbot Browser Relay toolbar icon (badge ON)
3. Use `browser` tool with `profile="chrome"`

### Common Workflows

#### Get Campaign Performance
```
1. Navigate to: ads.google.com/aw/campaigns
2. Set date range (top right date picker)
3. Snapshot the campaigns table
4. Parse: Campaign, Status, Budget, Cost, Conversions, Cost/Conv
```

#### Find Zero-Conversion Keywords (Wasted Spend)
```
1. Navigate to: ads.google.com/aw/keywords
2. Click "Add filter" → Conversions → Less than → 1
3. Click "Add filter" → Cost → Greater than → [threshold, e.g., $500]
4. Sort by Cost descending
5. Snapshot table for analysis
```

#### Pause Keywords/Campaigns
```
1. Navigate to keywords or campaigns view
2. Check boxes for items to pause
3. Click "Edit" dropdown → "Pause"
4. Confirm action
```

#### Download Reports
```
1. Navigate to desired view (campaigns, keywords, etc.)
2. Click "Download" icon (top right of table)
3. Select format (CSV recommended)
4. File downloads to user's Downloads folder
```

**For detailed browser selectors:** See `references/browser-workflows.md`

---

## API Mode (Power Users)

**Requirements:** Google Ads API developer token + OAuth credentials

### Setup Check
```bash
# Verify google-ads SDK
python -c "from google.ads.googleads.client import GoogleAdsClient; print('OK')"

# Check config
cat ~/.google-ads.yaml
```

### Common Operations

#### Query Campaign Performance
```python
from google.ads.googleads.client import GoogleAdsClient

client = GoogleAdsClient.load_from_storage()
ga_service = client.get_service("GoogleAdsService")

query = """
    SELECT campaign.name, campaign.status,
           metrics.cost_micros, metrics.conversions,
           metrics.cost_per_conversion
    FROM campaign
    WHERE segments.date DURING LAST_30_DAYS
    ORDER BY metrics.cost_micros DESC
"""

response = ga_service.search(customer_id=CUSTOMER_ID, query=query)
```

#### Find Zero-Conversion Keywords
```python
query = """
    SELECT ad_group_criterion.keyword.text,
           campaign.name, metrics.cost_micros
    FROM keyword_view
    WHERE metrics.conversions = 0
      AND metrics.cost_micros > 500000000
      AND segments.date DURING LAST_90_DAYS
    ORDER BY metrics.cost_micros DESC
"""
```

#### Pause Keywords
```python
operations = []
for keyword_id in keywords_to_pause:
    operation = client.get_type("AdGroupCriterionOperation")
    operation.update.resource_name = f"customers/{customer_id}/adGroupCriteria/{ad_group_id}~{keyword_id}"
    operation.update.status = client.enums.AdGroupCriterionStatusEnum.PAUSED
    operations.append(operation)

service.mutate_ad_group_criteria(customer_id=customer_id, operations=operations)
```

**For full API reference:** See `references/api-setup.md`

---

## Audit Checklist

Quick health check for any Google Ads account:

| Check | Browser Path | What to Look For |
|-------|--------------|------------------|
| Zero-conv keywords | Keywords → Filter: Conv<1, Cost>$500 | Wasted spend |
| Empty ad groups | Ad Groups → Filter: Ads=0 | No creative running |
| Policy violations | Campaigns → Status column | Yellow warning icons |
| Optimization Score | Overview page (top right) | Below 70% = action needed |
| Conversion tracking | Tools → Conversions | Inactive/no recent data |

---

## Output Formats

When reporting findings, use tables:

```markdown
## Campaign Performance (Last 30 Days)
| Campaign | Cost | Conv | CPA | Status |
|----------|------|------|-----|--------|
| Branded  | $5K  | 50   | $100| ✅ Good |
| SDK Web  | $10K | 2    | $5K | ❌ Pause |

## Recommended Actions
1. **PAUSE**: SDK Web campaign ($5K CPA)
2. **INCREASE**: Branded budget (strong performer)
```

---

## Troubleshooting

### Browser Mode Issues
- **Can't see data**: Check user is on correct account (top right account selector)
- **Slow loading**: Google Ads UI is heavy; wait for tables to fully load
- **Session expired**: User needs to re-login to ads.google.com

### API Mode Issues
- **Authentication failed**: Refresh OAuth token, check `google-ads.yaml`
- **Developer token rejected**: Ensure token is approved (not test mode)
- **Customer ID error**: Use 10-digit ID without dashes

## [Additional Markdown]

### references/api-setup.md

# Google Ads API Setup

Complete guide for setting up Google Ads API access.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [OAuth Setup](#oauth-setup)
3. [Configuration File](#configuration-file)
4. [Common Queries](#common-queries)
5. [Mutation Operations](#mutation-operations)

---

## Prerequisites

### What You Need
1. **Google Ads account** (or MCC access)
2. **Developer token** - Apply at developers.google.com/google-ads/api/docs/first-call/dev-token
3. **OAuth 2.0 credentials** - Create in Google Cloud Console
4. **Python 3.8+** with `google-ads` package

### Install SDK
```bash
pip install google-ads
# Or with venv
python -m venv google-ads-venv
source google-ads-venv/bin/activate
pip install google-ads
```

---

## OAuth Setup

### 1. Create OAuth Credentials
```
1. Go to console.cloud.google.com
2. Create project (or select existing)
3. Enable "Google Ads API"
4. APIs & Services → Credentials
5. Create Credentials → OAuth Client ID
6. Application type: Desktop app
7. Download JSON (client_secret_*.json)
```

### 2. Generate Refresh Token
```python
# oauth_setup.py
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ['https://www.googleapis.com/auth/adwords']

flow = InstalledAppFlow.from_client_secrets_file(
    'client_secret.json', scopes=SCOPES)

# Opens browser for consent
credentials = flow.run_local_server(port=8080)

print(f"Refresh token: {credentials.refresh_token}")
```

### 3. Get Login Customer ID
```
- For single account: Your 10-digit account ID
- For MCC: The MCC account ID (for API auth)
- Customer ID: The account you're querying (can differ from login)
```

---

## Configuration File

### google-ads.yaml
```yaml
developer_token: YOUR_DEVELOPER_TOKEN
client_id: YOUR_CLIENT_ID.apps.googleusercontent.com
client_secret: YOUR_CLIENT_SECRET
refresh_token: YOUR_REFRESH_TOKEN
login_customer_id: YOUR_MCC_ID  # Optional, for MCC accounts

# Optional settings
# use_proto_plus: True
# logging:
#   version: 1
#   handlers:
#     default:
#       class: logging.StreamHandler
#   loggers:
#     "":
#       level: WARNING
```

### Location Options
```
1. ~/.google-ads.yaml (default)
2. ./google-ads.yaml (project directory)
3. Environment variables:
   - GOOGLE_ADS_DEVELOPER_TOKEN
   - GOOGLE_ADS_CLIENT_ID
   - GOOGLE_ADS_CLIENT_SECRET
   - GOOGLE_ADS_REFRESH_TOKEN
   - GOOGLE_ADS_LOGIN_CUSTOMER_ID
```

---

## Common Queries

### Initialize Client
```python
from google.ads.googleads.client import GoogleAdsClient

# From file
client = GoogleAdsClient.load_from_storage("./google-ads.yaml")

# Or from env
client = GoogleAdsClient.load_from_env()

ga_service = client.get_service("GoogleAdsService")
```

### Campaign Performance
```python
CUSTOMER_ID = "1234567890"  # No dashes

query = """
    SELECT 
        campaign.id,
        campaign.name,
        campaign.status,
        campaign_budget.amount_micros,
        metrics.cost_micros,
        metrics.conversions,
        metrics.cost_per_conversion
    FROM campaign
    WHERE segments.date DURING LAST_30_DAYS
      AND campaign.status != 'REMOVED'
    ORDER BY metrics.cost_micros DESC
    LIMIT 50
"""

response = ga_service.search(customer_id=CUSTOMER_ID, query=query)

for row in response:
    cost = row.metrics.cost_micros / 1_000_000
    conv = row.metrics.conversions
    cpa = row.metrics.cost_per_conversion / 1_000_000 if conv > 0 else 0
    print(f"{row.campaign.name}: ${cost:.2f} | {conv:.1f} conv | ${cpa:.2f} CPA")
```

### Zero-Conversion Keywords
```python
query = """
    SELECT 
        ad_group_criterion.criterion_id,
        ad_group_criterion.keyword.text,
        ad_group_criterion.keyword.match_type,
        campaign.name,
        ad_group.name,
        metrics.cost_micros,
        metrics.clicks,
        metrics.impressions
    FROM keyword_view
    WHERE metrics.conversions = 0
      AND metrics.cost_micros > 500000000
      AND segments.date DURING LAST_90_DAYS
      AND ad_group_criterion.status = 'ENABLED'
    ORDER BY metrics.cost_micros DESC
    LIMIT 100
"""
```

### Ad Group Status Check
```python
query = """
    SELECT 
        ad_group.id,
        ad_group.name,
        ad_group.status,
        campaign.name,
        metrics.cost_micros
    FROM ad_group
    WHERE ad_group.status = 'ENABLED'
      AND segments.date DURING LAST_30_DAYS
"""

# Check for ad groups with no ads
query_ads = """
    SELECT 
        ad_group.id,
        ad_group.name,
        ad_group_ad.ad.id
    FROM ad_group_ad
    WHERE ad_group.status = 'ENABLED'
      AND ad_group_ad.status = 'ENABLED'
"""
```

### Conversion Actions
```python
query = """
    SELECT 
        conversion_action.id,
        conversion_action.name,
        conversion_action.status,
        conversion_action.category,
        conversion_action.counting_type,
        metrics.conversions,
        metrics.all_conversions
    FROM conversion_action
"""
```

---

## Mutation Operations

### Pause Campaigns
```python
from google.ads.googleads.client import GoogleAdsClient

client = GoogleAdsClient.load_from_storage()
campaign_service = client.get_service("CampaignService")

def pause_campaigns(customer_id, campaign_ids):
    operations = []
    for campaign_id in campaign_ids:
        operation = client.get_type("CampaignOperation")
        campaign = operation.update
        campaign.resource_name = campaign_service.campaign_path(
            customer_id, campaign_id
        )
        campaign.status = client.enums.CampaignStatusEnum.PAUSED
        client.copy_from(
            operation.update_mask,
            protobuf_helpers.field_mask(None, campaign._pb)
        )
        operations.append(operation)
    
    response = campaign_service.mutate_campaigns(
        customer_id=customer_id,
        operations=operations
    )
    return response
```

### Pause Keywords
```python
ad_group_criterion_service = client.get_service("AdGroupCriterionService")

def pause_keywords(customer_id, keyword_resource_names):
    operations = []
    for resource_name in keyword_resource_names:
        operation = client.get_type("AdGroupCriterionOperation")
        criterion = operation.update
        criterion.resource_name = resource_name
        criterion.status = client.enums.AdGroupCriterionStatusEnum.PAUSED
        # Set field mask
        client.copy_from(
            operation.update_mask,
            protobuf_helpers.field_mask(None, criterion._pb)
        )
        operations.append(operation)
    
    response = ad_group_criterion_service.mutate_ad_group_criteria(
        customer_id=customer_id,
        operations=operations
    )
    return response
```

### Update Budget
```python
campaign_budget_service = client.get_service("CampaignBudgetService")

def update_budget(customer_id, budget_id, new_amount_micros):
    operation = client.get_type("CampaignBudgetOperation")
    budget = operation.update
    budget.resource_name = campaign_budget_service.campaign_budget_path(
        customer_id, budget_id
    )
    budget.amount_micros = new_amount_micros
    
    client.copy_from(
        operation.update_mask,
        protobuf_helpers.field_mask(None, budget._pb)
    )
    
    response = campaign_budget_service.mutate_campaign_budgets(
        customer_id=customer_id,
        operations=[operation]
    )
    return response
```

---

## Error Handling

### Common Errors
```python
from google.ads.googleads.errors import GoogleAdsException

try:
    response = ga_service.search(customer_id=CUSTOMER_ID, query=query)
except GoogleAdsException as ex:
    for error in ex.failure.errors:
        print(f"Error: {error.message}")
        print(f"Code: {error.error_code}")
        if error.location:
            for field_path_element in error.location.field_path_elements:
                print(f"  Field: {field_path_element.field_name}")
```

### Rate Limits
- Standard: 15,000 operations/day (mutate)
- Query: Generally unlimited but be reasonable
- Retry with exponential backoff on RESOURCE_EXHAUSTED

### references/browser-workflows.md

# Google Ads Browser Automation Workflows

Detailed step-by-step browser automation for Google Ads UI.

## Table of Contents
1. [Navigation Basics](#navigation-basics)
2. [Campaign Performance](#campaign-performance)
3. [Keyword Analysis](#keyword-analysis)
4. [Bulk Actions](#bulk-actions)
5. [Report Downloads](#report-downloads)
6. [Conversion Tracking](#conversion-tracking)

---

## Navigation Basics

### URL Patterns
```
Base: https://ads.google.com/aw/
├── overview          # Account overview
├── campaigns         # All campaigns
├── adgroups          # All ad groups
├── keywords          # All keywords (search)
├── ads               # All ads
├── conversions       # Conversion actions
└── tools/conversions # Conversion settings
```

### Account Switcher
- Location: Top-right corner, account name dropdown
- Click to switch between accounts/MCCs

### Date Range Picker
- Location: Top-right, shows current date range
- Click → Select preset or custom range
- Always set before pulling data

---

## Campaign Performance

### View All Campaigns
```
1. browser:navigate → ads.google.com/aw/campaigns
2. browser:snapshot → Look for table with columns:
   - Campaign (name)
   - Status (Enabled/Paused/Removed)
   - Budget (daily)
   - Cost
   - Conversions
   - Cost/conv.
```

### Filter by Status
```
1. Click "Add filter" button (filter icon)
2. Select "Campaign status"
3. Choose: Enabled, Paused, or All
4. Click "Apply"
```

### Sort by Performance
```
1. Click column header (e.g., "Cost")
2. Click again to reverse sort
3. Descending = highest first
```

### Common Table Selectors
```
Table: [role="grid"] or table.ess-table
Rows: [role="row"] or tbody tr
Cells: [role="gridcell"] or td
Headers: [role="columnheader"] or th
```

---

## Keyword Analysis

### Find Zero-Conversion Keywords

**Manual Filter Method:**
```
1. Navigate: ads.google.com/aw/keywords
2. Click "Add filter"
3. Select "Conversions" → "Less than" → "1"
4. Click "Add filter" again
5. Select "Cost" → "Greater than" → "500" (or threshold)
6. Apply filters
7. Sort by Cost descending
8. Snapshot results
```

**Filter URL (faster):**
```
ads.google.com/aw/keywords?filter=metrics.conversions<1,metrics.cost_micros>500000000
```

### Keyword Match Type Analysis
```
Filter by match type:
- Broad: [match_type] = BROAD
- Phrase: [match_type] = PHRASE  
- Exact: [match_type] = EXACT
```

### Quality Score Check
```
1. Keywords view
2. Columns → Modify columns
3. Add: Quality Score, Expected CTR, Landing page exp., Ad relevance
4. Apply
5. Sort by Quality Score ascending (find low scores)
```

---

## Bulk Actions

### Pause Multiple Items
```
1. Check boxes next to items (checkbox in first column)
2. Click "Edit" button (appears in toolbar when items selected)
3. Select "Pause" from dropdown
4. Confirm if prompted
```

### Enable Paused Items
```
1. Filter: Status = Paused
2. Check boxes for items to enable
3. Edit → "Enable"
```

### Change Budgets
```
For campaigns:
1. Click on budget amount (it's editable)
2. Enter new value
3. Press Enter or click away to save

For bulk budget changes:
1. Select multiple campaigns
2. Edit → "Change budgets"
3. Choose: Set to, Increase by %, Decrease by %
4. Enter value, Apply
```

### Add Labels
```
1. Select items
2. Click "Labels" button
3. Choose existing label or create new
4. Apply
```

---

## Report Downloads

### Quick Export
```
1. Go to any view (campaigns, keywords, etc.)
2. Click download icon (↓) in toolbar above table
3. Select format:
   - .csv (recommended for data analysis)
   - .xlsx (Excel)
   - Google Sheets
4. File saves to Downloads
```

### Custom Reports
```
1. Navigate: Reports (left menu) → Reports
2. Click "+ Custom"
3. Drag dimensions/metrics to canvas
4. Set filters and date range
5. Run → Download
```

### Scheduled Reports
```
1. Create custom report
2. Click "Schedule" icon
3. Set frequency (daily/weekly/monthly)
4. Add email recipients
5. Save
```

---

## Conversion Tracking

### View Conversion Actions
```
1. Navigate: Goals → Conversions → Summary
   OR: ads.google.com/aw/conversions
2. Check status column:
   - "Recording conversions" = ✅ Working
   - "No recent conversions" = ⚠️ Check setup
   - "Inactive" = ❌ Needs fixing
```

### Check Conversion Settings
```
For each conversion action:
1. Click conversion name
2. Review:
   - Status (active/inactive)
   - Count (one/every)
   - Attribution model
   - Conversion window
   - Value settings
```

### Diagnose Tracking Issues
```
1. Tools & Settings → Conversions
2. Click specific conversion action
3. Look at "Recording status" timeline
4. Check "Last conversion" date
5. If stale: verify tag installation
```

---

## UI Element Patterns

### Buttons
```
Primary action: button[data-color="primary"]
Secondary: button[data-color="secondary"]  
Dropdown triggers: [aria-haspopup="listbox"]
```

### Tables
```
Data table: [role="grid"], table.ess-table
Checkbox column: First td/th in each row
Sortable header: th[aria-sort], th[role="columnheader"]
```

### Filters
```
Filter bar: [role="toolbar"]
Add filter button: Contains "Add filter" text
Filter chips: [role="listitem"] in filter bar
Clear filters: "Clear all" button
```

### Dialogs/Modals
```
Modal: [role="dialog"]
Close button: [aria-label="Close"]
Confirm: Primary button in modal
Cancel: Secondary button or close
```

---

## Tips for Reliable Automation

1. **Wait for table load**: Tables load async; wait for row count > 0
2. **Handle pagination**: Check for "Show more" or page controls
3. **Verify filters applied**: Check filter chips appear
4. **Date range matters**: Always confirm date range before reading data
5. **Account context**: Verify correct account selected (top-right)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jdrhyne",
  "slug": "google-ads",
  "displayName": "Google Ads",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770969683223,
    "commit": "https://github.com/openclaw/skills/commit/5ee802dfd16d90ba0ecc8fe0f417c594e5fd6959"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1768840602714,
      "commit": "https://github.com/clawdbot/skills/commit/e1dcb3f2efe0b09dd8f5eafc2329c4e54cde25b7"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1768840295506,
      "commit": "https://github.com/clawdbot/skills/commit/a86c7288ab249ab026192a3e205e147c0b5155d5"
    }
  ]
}
```

