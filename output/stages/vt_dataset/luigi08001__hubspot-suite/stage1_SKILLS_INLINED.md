---
name: hubspot-suite
description: "Comprehensive HubSpot CRM, Marketing, Sales, Service, and CMS management suite. Covers all HubSpot APIs: CRM objects (contacts, companies, deals, tickets, custom objects), associations, properties, engagements (calls, emails, meetings, notes, tasks), workflows & automation, lists, forms, email marketing, reporting & analytics, data quality & dedup, import/export, webhooks, pipelines, owners, CMS content, conversations, and commerce. Supports both Private App (API key) authentication and the new HubSpot Developer Platform (CLI-based apps). Use for ANY HubSpot-related task including CRM management, marketing automation, sales pipeline management, data migration, reporting, data quality audits, or HubSpot administration."
metadata:
  openclaw:
    requires:
      env:
        - HUBSPOT_ACCESS_TOKEN
    primaryCredential: HUBSPOT_ACCESS_TOKEN
---

# HubSpot Suite - Complete CRM & Marketing Platform

The ultimate HubSpot skill covering ALL aspects of the platform: CRM, Marketing, Sales, Service, CMS, and Developer tools.

## Quick Start

### 1. Authentication Setup
```bash
# Private App (Recommended)
export HUBSPOT_ACCESS_TOKEN="pat-na1-xxx"  # or pat-eu1-xxx

# Legacy API Key
export HUBSPOT_API_KEY="your-api-key"
```

See `references/auth-setup.md` for complete authentication guide including new Developer Platform.

### 2. Basic API Test
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/contacts?limit=1"
```

## What Do You Want To Do?

**CRM Management:**
- `references/crm-contacts.md` → Create, update, search contacts
- `references/crm-companies.md` → Company records, hierarchies
- `references/crm-deals.md` → Sales pipeline, deal stages
- `references/crm-tickets.md` → Support tickets, SLA management
- `references/crm-custom-objects.md` → Custom object schemas

**Data & Associations:**
- `references/associations.md` → Link records (contact→company, deal→contact)
- `references/properties.md` → Custom properties, field groups
- `references/data-quality.md` → Deduplication, data cleanup
- `references/import-export.md` → Bulk data migration

**Activities & Automation:**
- `references/engagements.md` → Log calls, emails, meetings, tasks
- `references/workflows.md` → Automation, triggers, enrollment
- `references/pipelines.md` → Configure pipelines, stages

**Marketing & Sales:**
- `references/lists.md` → Contact lists, segmentation
- `references/forms.md` → Landing page forms
- `references/email-marketing.md` → Email campaigns
- `references/conversations.md` → Live chat, chatbots

**Analytics & Reporting:**
- `references/reporting.md` → Custom dashboards, KPIs
- `references/webhooks.md` → Real-time event notifications

**Content & Commerce:**
- `references/cms.md` → Website pages, blog posts, HubDB
- `references/commerce.md` → Products, quotes, invoices

**Platform & Development:**
- `references/developer-platform.md` → HubSpot CLI, custom apps
- `references/owners.md` → User management, permissions
- `references/knowledge-base-tips.md` → UI navigation, admin tasks

## Most Common Workflows

### 1. Import Contacts from CSV
```bash
./scripts/bulk-import.sh contacts contacts.csv
```

### 2. Find & Merge Duplicate Contacts
```bash
./scripts/find-duplicates.sh contacts email
./scripts/merge-records.sh contacts ID1 ID2
```

### 3. Create Deal with Associations
```bash
# Create deal
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "dealname": "Big Deal",
      "amount": "50000",
      "dealstage": "qualifiedtobuy"
    }
  }'

# Associate to contact (type 3 = deal→contact)
curl -X PUT "https://api.hubapi.com/crm/v3/objects/deals/DEAL_ID/associations/contacts/CONTACT_ID/3" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

### 4. Data Quality Audit
```bash
./scripts/data-audit.sh
```

### 5. Export Pipeline Report
```bash
./scripts/pipeline-report.sh > pipeline_report.csv
```

### 6. Log Activity (Call/Email/Meeting)
```bash
# Log a sales call
curl -X POST "https://api.hubapi.com/crm/v3/objects/calls" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_call_title": "Discovery Call",
      "hs_call_duration": "1800000",
      "hs_call_disposition": "Connected"
    },
    "associations": [{
      "to": { "id": "CONTACT_ID" },
      "types": [{ "associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 194 }]
    }]
  }'
```

## Script Usage

All scripts are in `scripts/` directory. Make executable first:
```bash
chmod +x scripts/*.sh
```

**Universal API Helper:**
```bash
./scripts/hs-api.sh GET /crm/v3/objects/contacts
./scripts/hs-api.sh POST /crm/v3/objects/companies '{"properties":{"name":"ACME"}}'
```

**Data Management:**
```bash
./scripts/bulk-import.sh [object-type] [csv-file]
./scripts/bulk-export.sh [object-type] [output-file]
./scripts/find-duplicates.sh [object-type] [property]
./scripts/merge-records.sh [object-type] [primary-id] [duplicate-id]
```

**Reports & Analytics:**
```bash
./scripts/data-audit.sh > audit-report.txt
./scripts/pipeline-report.sh > pipeline-analysis.csv
```

## API Fundamentals

### Rate Limits
- **Private Apps:** 100 requests/10 seconds
- **OAuth Apps:** 100 requests/10 seconds  
- **Search API:** 4 requests/second
- **Batch Operations:** 100 records max per request

### Pagination
All list endpoints use `after` parameter:
```bash
curl "https://api.hubapi.com/crm/v3/objects/contacts?after=12345&limit=100"
```

### Error Handling
- **429:** Rate limit exceeded → Wait and retry
- **400:** Bad request → Check property names/values
- **401:** Authentication failed → Check token/scopes
- **404:** Object not found → Verify ID exists

### Common Headers
```bash
-H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
-H "Content-Type: application/json"
```

### Batch Operations Pattern
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/batch/create" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {"properties": {"firstname": "John", "lastname": "Doe"}},
      {"properties": {"firstname": "Jane", "lastname": "Smith"}}
    ]
  }'
```

## Search Filters & Operators

### Filter Syntax
```json
{
  "filters": [{
    "propertyName": "email",
    "operator": "EQ",
    "value": "john@example.com"
  }]
}
```

### Operators
- **EQ, NEQ:** Equals, not equals
- **LT, LTE, GT, GTE:** Less/greater than
- **CONTAINS_TOKEN:** Contains word
- **HAS_PROPERTY, NOT_HAS_PROPERTY:** Property exists
- **IN, NOT_IN:** Value in list
- **BETWEEN:** Numeric/date range

### Advanced Search Example
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "createdate",
      "operator": "GTE", 
      "value": "2024-01-01"
    }],
    "sorts": [{"propertyName": "createdate", "direction": "DESCENDING"}],
    "limit": 100
  }'
```

## Environment Variables

Set these in your shell/environment:

```bash
# Required
export HUBSPOT_ACCESS_TOKEN="pat-na1-xxx"  # Private app token

# Optional  
export HUBSPOT_API_KEY="xxx"               # Legacy API key
export HUBSPOT_PORTAL_ID="12345"           # For some API calls
export HUBSPOT_BASE_URL="https://api.hubapi.com"  # Override for testing
```

## Need Help?

1. **API Issues:** Check `references/rate-limits.md` and `references/search-filters.md`
2. **Authentication:** See `references/auth-setup.md`
3. **UI Tasks:** Check `references/knowledge-base-tips.md`
4. **Data Problems:** Use `references/data-quality.md`
5. **Specific Objects:** Find the relevant `references/crm-*.md` file

This skill covers the entire HubSpot platform. Start with the reference file that matches your task, then use the scripts to automate repetitive operations.

## [Additional Markdown]

### references/associations.md

# HubSpot Associations API

Complete guide for linking CRM objects together.

## Core Concepts

### Association Types (v4 API)
- **1**: Contact → Company (Primary Company)
- **3**: Deal → Contact  
- **5**: Deal → Company
- **16**: Ticket → Contact
- **26**: Ticket → Company
- **279**: Deal → Ticket
- **Custom**: User-defined association types

### Association Labels
- Primary Company (contact's main company)
- Decision Maker (contact's role in deal)
- Account Manager (company owner)
- Support Contact (ticket assignee)

## Create Associations

### Associate Contact with Company
```bash
curl -X PUT "https://api.hubapi.com/crm/v3/objects/contacts/CONTACT_ID/associations/companies/COMPANY_ID/1" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

### Associate Deal with Contact
```bash
curl -X PUT "https://api.hubapi.com/crm/v3/objects/deals/DEAL_ID/associations/contacts/CONTACT_ID/3" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

### Associate Deal with Company
```bash
curl -X PUT "https://api.hubapi.com/crm/v3/objects/deals/DEAL_ID/associations/companies/COMPANY_ID/5" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

### Associate Ticket with Contact
```bash
curl -X PUT "https://api.hubapi.com/crm/v3/objects/tickets/TICKET_ID/associations/contacts/CONTACT_ID/16" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

### Create Association with Label (v4)
```bash
curl -X PUT "https://api.hubapi.com/crm/v4/objects/deals/DEAL_ID/associations/contacts/CONTACT_ID" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '[
    {
      "associationCategory": "HUBSPOT_DEFINED",
      "associationTypeId": 3,
      "label": "Decision Maker"
    }
  ]'
```

## Read Associations

### Get Contact's Associated Companies
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/contacts/CONTACT_ID/associations/companies"
```

### Get Deal's Associated Contacts
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/deals/DEAL_ID/associations/contacts"
```

### Get Company's Associated Deals
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/companies/COMPANY_ID/associations/deals"
```

### Get All Association Types for Object
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/contacts/CONTACT_ID/associations"
```

## Batch Associations

### Create Multiple Associations
```bash
curl -X POST "https://api.hubapi.com/crm/v4/associations/contacts/companies/batch/create" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "from": {"id": "CONTACT_1"},
        "to": {"id": "COMPANY_1"},
        "types": [
          {
            "associationCategory": "HUBSPOT_DEFINED",
            "associationTypeId": 1
          }
        ]
      },
      {
        "from": {"id": "CONTACT_2"},
        "to": {"id": "COMPANY_1"},
        "types": [
          {
            "associationCategory": "HUBSPOT_DEFINED", 
            "associationTypeId": 1
          }
        ]
      }
    ]
  }'
```

### Delete Associations
```bash
curl -X DELETE "https://api.hubapi.com/crm/v3/objects/contacts/CONTACT_ID/associations/companies/COMPANY_ID/1" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

### Batch Delete Associations
```bash
curl -X POST "https://api.hubapi.com/crm/v4/associations/contacts/companies/batch/archive" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "from": {"id": "CONTACT_1"},
        "to": {"id": "COMPANY_1"},
        "types": [
          {
            "associationCategory": "HUBSPOT_DEFINED",
            "associationTypeId": 1
          }
        ]
      }
    ]
  }'
```

## Custom Association Types

### Create Custom Association Type
```bash
curl -X POST "https://api.hubapi.com/crm/v4/associations/contacts/deals/labels" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "label": "Technical Contact",
    "name": "technical_contact",
    "inverseLabel": "Technical Deal"
  }'
```

### List Custom Association Types
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/associations/contacts/deals/labels"
```

### Use Custom Association
```bash
curl -X PUT "https://api.hubapi.com/crm/v4/objects/deals/DEAL_ID/associations/contacts/CONTACT_ID" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '[
    {
      "associationCategory": "USER_DEFINED",
      "associationTypeId": CUSTOM_TYPE_ID,
      "label": "Technical Contact"
    }
  ]'
```

## Advanced Association Patterns

### Full Deal Setup with Associations
```bash
# 1. Create deal
DEAL_RESPONSE=$(curl -X POST "https://api.hubapi.com/crm/v3/objects/deals" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "dealname": "Enterprise Deal",
      "amount": "100000"
    }
  }')

DEAL_ID=$(echo $DEAL_RESPONSE | jq -r '.id')

# 2. Associate with company
curl -X PUT "https://api.hubapi.com/crm/v3/objects/deals/$DEAL_ID/associations/companies/COMPANY_ID/5" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"

# 3. Associate with decision maker
curl -X PUT "https://api.hubapi.com/crm/v4/objects/deals/$DEAL_ID/associations/contacts/CONTACT_ID" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '[
    {
      "associationCategory": "HUBSPOT_DEFINED",
      "associationTypeId": 3,
      "label": "Decision Maker"
    }
  ]'
```

### Company Hierarchy Associations
```bash
# Set parent company relationship
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/companies/CHILD_COMPANY_ID" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_parent_company_id": "PARENT_COMPANY_ID"
    }
  }'

# Get child companies
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "hs_parent_company_id",
      "operator": "EQ",
      "value": "PARENT_COMPANY_ID"
    }]
  }'
```

## Multi-Object Queries with Associations

### Get Deal with All Associations
```bash
curl -X GET "https://api.hubapi.com/crm/v3/objects/deals/DEAL_ID?associations=contacts,companies,tickets" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

### Search Deals with Contact Info
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "dealstage",
      "operator": "EQ",
      "value": "qualifiedtobuy"
    }],
    "properties": ["dealname", "amount", "dealstage"],
    "associations": ["contacts", "companies"],
    "limit": 100
  }'
```

## Common Association Scenarios

### 1. Contact-Company Relationships
```bash
# Primary company (employee)
TYPE_ID=1

# Secondary company (consultant/contractor)  
TYPE_ID=279

# Past company (former employee)
TYPE_ID=280
```

### 2. Deal-Contact Roles
```bash
# Decision maker
TYPE_ID=3

# Influencer  
TYPE_ID=4

# Technical contact
TYPE_ID=CUSTOM_ID
```

### 3. Support Ticket Associations
```bash
# Primary contact (reporter)
TYPE_ID=16

# Company account
TYPE_ID=26

# Related deal
TYPE_ID=279
```

## Association Analytics

### Count Associations per Object
```bash
# Contacts per company
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": ["name", "num_associated_contacts"],
    "sorts": [{"propertyName": "num_associated_contacts", "direction": "DESCENDING"}]
  }'
```

### Find Orphaned Records
```bash
# Contacts without companies
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "num_associated_companies",
      "operator": "EQ",
      "value": "0"
    }],
    "properties": ["firstname", "lastname", "email"]
  }'
```

### Deals without Contacts
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "num_associated_contacts",
      "operator": "EQ", 
      "value": "0"
    }],
    "properties": ["dealname", "amount", "dealstage"]
  }'
```

## Error Handling

### Common Errors
- **400**: Invalid association type ID
- **404**: Object ID not found
- **409**: Association already exists (for unique types)

### Validation Before Association
```bash
# Check if objects exist before associating
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/contacts/CONTACT_ID" || echo "Contact not found"

curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/companies/COMPANY_ID" || echo "Company not found"
```

## Best Practices

### 1. Association Strategy
- Use primary company for main employer
- Use custom types for specific roles
- Document association meanings in your system

### 2. Data Integrity
- Validate object existence before associating
- Use batch operations for bulk associations
- Handle association errors gracefully

### 3. Performance
- Use v4 API for new implementations
- Batch association creates/deletes when possible
- Include associations in object queries when needed

### 4. Cleanup
- Remove associations when objects are archived
- Audit orphaned records regularly
- Update associations when relationships change

## HubSpot UI Tips

### Creating Associations in UI
1. Open any CRM record
2. Use "Associate" buttons in sidebar
3. Search and select related records
4. Custom association labels appear in dropdown

### Association Cards
1. View associated objects in record sidebar
2. Click to navigate to associated record
3. Edit association labels inline
4. Remove associations with X button

### Bulk Association
1. Select multiple records in list view
2. Use "More" → "Associate" actions
3. Choose association type and target objects
4. Confirm bulk association operation

### references/auth-setup.md

# HubSpot Authentication Setup

## Private Apps (Recommended)

### 1. Create Private App
1. Go to Settings → Integrations → Private Apps
2. Click "Create a private app"
3. Select required scopes (see below)
4. Generate token: `pat-na1-xxx` or `pat-eu1-xxx`

### 2. Set Environment Variable
```bash
export HUBSPOT_ACCESS_TOKEN="pat-na1-xxxxxxxxxxxx"
```

### 3. Test Authentication
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/contacts?limit=1"
```

## Required Scopes

### CRM Scopes
- `crm.objects.contacts.read` / `crm.objects.contacts.write`
- `crm.objects.companies.read` / `crm.objects.companies.write`
- `crm.objects.deals.read` / `crm.objects.deals.write`
- `crm.objects.tickets.read` / `crm.objects.tickets.write`
- `crm.objects.custom.read` / `crm.objects.custom.write`

### Association Scopes
- `crm.associations.read` / `crm.associations.write`

### Properties & Schema
- `crm.schemas.contacts.read` / `crm.schemas.contacts.write`
- `crm.schemas.companies.read` / `crm.schemas.companies.write`
- `crm.schemas.deals.read` / `crm.schemas.deals.write`
- `crm.schemas.custom.read` / `crm.schemas.custom.write`

### Activities & Engagements
- `crm.objects.activities.read` / `crm.objects.activities.write`

### Marketing & Automation
- `automation` (for workflows)
- `forms` (for forms API)
- `marketing-email` (for email campaigns)

### Reporting & Analytics
- `reports` (for custom reports)

## Legacy API Key (Deprecated)

Still works but Private Apps are preferred:

```bash
export HUBSPOT_API_KEY="your-api-key"

# Usage
curl "https://api.hubapi.com/crm/v3/objects/contacts?hapikey=$HUBSPOT_API_KEY"
```

## New HubSpot Developer Platform

### 1. Install HubSpot CLI
```bash
npm install -g @hubspot/cli
```

### 2. Authenticate
```bash
hs auth
```

### 3. Create New Project
```bash
hs project create my-hubspot-app
cd my-hubspot-app
```

### 4. Available Project Templates
- `empty` - Blank project
- `react-ui-extensions` - Custom cards/panels
- `serverless-functions` - HubSpot Functions
- `webpack-serverless` - Advanced serverless setup

### 5. Deploy Functions
```bash
hs project upload
```

### 6. Create Custom Object Schema
```bash
hs custom-object schema create contacts-extended
```

## OAuth Apps (Advanced)

### 1. Create OAuth App
1. Go to Settings → Integrations → Connected Apps
2. Create public or private app
3. Set redirect URI
4. Note Client ID and Client Secret

### 2. Authorization URL
```
https://app.hubspot.com/oauth/authorize?client_id=CLIENT_ID&scope=SCOPES&redirect_uri=REDIRECT_URI
```

### 3. Exchange Code for Token
```bash
curl -X POST "https://api.hubapi.com/oauth/v1/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=authorization_code&client_id=CLIENT_ID&client_secret=CLIENT_SECRET&redirect_uri=REDIRECT_URI&code=AUTH_CODE"
```

## Multi-Portal Setup

For agencies managing multiple HubSpot accounts:

```bash
# Portal 1
export HUBSPOT_ACCESS_TOKEN_PORTAL1="pat-na1-xxx"

# Portal 2  
export HUBSPOT_ACCESS_TOKEN_PORTAL2="pat-eu1-xxx"

# Switch contexts
alias hs-portal1='export HUBSPOT_ACCESS_TOKEN=$HUBSPOT_ACCESS_TOKEN_PORTAL1'
alias hs-portal2='export HUBSPOT_ACCESS_TOKEN=$HUBSPOT_ACCESS_TOKEN_PORTAL2'
```

## Testing Your Setup

### Get Account Info
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/integrations/v1/me"
```

### Check Rate Limits
```bash
curl -I -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/contacts?limit=1" | grep -i rate
```

### Test Scopes
```bash
# Test contact read
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/contacts?limit=1"

# Test contact write  
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"properties": {"email": "test@example.com"}}'
```

## Common Authentication Issues

### 401 Unauthorized
- Token expired or invalid
- Missing required scopes
- Wrong API endpoint region (na1 vs eu1)

### 403 Forbidden  
- Insufficient permissions
- Object type not accessible
- Portal limits exceeded

### 429 Rate Limited
- Too many requests
- See rate-limits.md for handling

## Environment Configuration

Create `.env` file:
```bash
HUBSPOT_ACCESS_TOKEN=pat-na1-xxxxxxxxxxxx
HUBSPOT_PORTAL_ID=12345678
HUBSPOT_BASE_URL=https://api.hubapi.com
```

Load with:
```bash
set -a && source .env && set +a
```

## Security Best Practices

1. **Never commit tokens** to version control
2. **Use environment variables** not hardcoded values
3. **Rotate tokens regularly** (Private Apps)
4. **Minimum required scopes** only
5. **Monitor API usage** for anomalies
6. **Use HTTPS** always for OAuth redirects

### references/crm-companies.md

# HubSpot Companies API

Complete guide for company record management.

## Core Operations

### Create Company
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "name": "ACME Corporation",
      "domain": "acme.com",
      "industry": "Technology",
      "phone": "+1-555-123-4567", 
      "city": "San Francisco",
      "state": "California",
      "country": "United States",
      "website": "https://acme.com",
      "numberofemployees": "500",
      "annualrevenue": "10000000",
      "type": "PROSPECT"
    }
  }'
```

### Get Company by ID
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/companies/12345?properties=name,domain,industry,phone,numberofemployees"
```

### Update Company
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/companies/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "numberofemployees": "750",
      "annualrevenue": "15000000",
      "type": "CUSTOMER"
    }
  }'
```

### Delete Company
```bash
curl -X DELETE "https://api.hubapi.com/crm/v3/objects/companies/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

## Batch Operations

### Create Multiple Companies
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/batch/create" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "properties": {
          "name": "TechCorp Inc",
          "domain": "techcorp.com",
          "industry": "Software"
        }
      },
      {
        "properties": {
          "name": "DataSystems LLC",
          "domain": "datasystems.com", 
          "industry": "Data Processing"
        }
      }
    ]
  }'
```

### Batch Update Companies
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/batch/update" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "id": "12345",
        "properties": {"type": "CUSTOMER"}
      },
      {
        "id": "67890",
        "properties": {"type": "PARTNER"}
      }
    ]
  }'
```

## Search & Filtering

### Search by Domain
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "domain",
      "operator": "EQ",
      "value": "acme.com"
    }],
    "properties": ["name", "domain", "industry"],
    "limit": 10
  }'
```

### Search by Industry
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "industry",
      "operator": "CONTAINS_TOKEN",
      "value": "Technology"
    }],
    "properties": ["name", "domain", "industry", "numberofemployees"]
  }'
```

### Large Companies (500+ Employees)
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "numberofemployees",
      "operator": "GTE",
      "value": "500"
    }],
    "sorts": [{"propertyName": "numberofemployees", "direction": "DESCENDING"}],
    "properties": ["name", "domain", "numberofemployees", "annualrevenue"],
    "limit": 50
  }'
```

### Companies by Revenue Range
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "annualrevenue",
      "operator": "BETWEEN",
      "value": "1000000",
      "highValue": "10000000"
    }],
    "properties": ["name", "domain", "annualrevenue", "industry"]
  }'
```

## Company Hierarchies & Relationships

### Set Parent Company
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/companies/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_parent_company_id": "67890"
    }
  }'
```

### Get Child Companies
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "hs_parent_company_id",
      "operator": "EQ",
      "value": "67890"
    }],
    "properties": ["name", "domain", "hs_parent_company_id"]
  }'
```

## Company Associations

### Get Associated Contacts
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/companies/12345/associations/contacts"
```

### Get Associated Deals
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/companies/12345/associations/deals"
```

### Associate Company with Contact
```bash
# Association type 1 = contact→company
curl -X PUT "https://api.hubapi.com/crm/v3/objects/contacts/CONTACT_ID/associations/companies/COMPANY_ID/1" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

## Company Enrichment

### Auto-populate from Domain
HubSpot can auto-enrich company data from domain. Create with domain only:
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "domain": "salesforce.com"
    }
  }'
```

### Company Insights (Read-only)
These properties are auto-populated:
- `hs_total_deal_value` - Sum of associated deals
- `num_associated_contacts` - Contact count
- `num_associated_deals` - Deal count
- `recent_deal_close_date` - Most recent deal close
- `web_technologies` - Detected website technologies

## Standard Properties

### Required/Key Properties
- `name` (company name)
- `domain` (website domain, unique identifier)

### Company Details
- `industry`, `type` (prospect/customer/partner/etc)
- `phone`, `fax`
- `address`, `city`, `state`, `zip`, `country`
- `website`, `domain`
- `description`, `about_us`

### Company Size & Revenue
- `numberofemployees` (numeric string)
- `annualrevenue` (numeric string in cents)
- `founded_year`

### Sales & Marketing
- `lifecyclestage` (subscriber, lead, mql, sql, opportunity, customer, evangelist, other)
- `hs_lead_status`
- `hubspot_owner_id` (assigned user)

### Get All Company Properties
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/properties/companies"
```

## List All Companies

### Basic List
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/companies?properties=name,domain,industry&limit=100"
```

### With Pagination
```bash
# Get next page using 'after' from previous response
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/companies?properties=name,domain,industry&limit=100&after=12345"
```

## Company Analytics

### Recently Created Companies
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "createdate",
      "operator": "GTE",
      "value": "'$(date -u -d '30 days ago' '+%Y-%m-%d')'"
    }],
    "sorts": [{"propertyName": "createdate", "direction": "DESCENDING"}],
    "properties": ["name", "domain", "createdate", "industry"]
  }'
```

### Companies by Owner
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "hubspot_owner_id",
      "operator": "EQ",
      "value": "12345"
    }],
    "properties": ["name", "domain", "hubspot_owner_id"]
  }'
```

## Data Quality

### Find Companies Missing Key Data
```bash
# Missing industry
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "industry",
      "operator": "NOT_HAS_PROPERTY"
    }],
    "properties": ["name", "domain"]
  }'
```

### Find Duplicate Domains
Use search to find companies with same domain (requires custom dedup logic).

## Company Import Best Practices

### CSV Headers for Import
```csv
name,domain,industry,phone,city,state,country,numberofemployees,annualrevenue,type
```

### Domain Normalization
- Remove `http://`, `https://`, `www.`  
- Use root domain: `company.com` not `blog.company.com`
- Lowercase formatting

## HubSpot UI Tips

### Creating Companies
1. Companies → Create company
2. Enter company name and domain
3. HubSpot may auto-suggest existing companies
4. Domain triggers data enrichment

### Company Hierarchy Setup
1. Go to parent company record
2. In "Child companies" section, click "Add"
3. Search and select child companies
4. Alternatively, edit child company and set parent

### Company Scoring
Set up company scoring based on:
- Industry fit
- Company size (employees)
- Revenue range
- Technology stack
- Website traffic

### Bulk Operations in UI
1. Companies → Select multiple records
2. Use "More" dropdown for bulk actions:
   - Assign owner
   - Add to list
   - Update properties
   - Delete/archive

### Company Insights
HubSpot automatically tracks:
- Website visits from company domain
- Email engagement from company contacts  
- Form submissions
- Recent activity timeline

### references/crm-contacts.md

# HubSpot Contacts API

Complete guide for contact management via API.

## Core Operations

### Create Contact
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "email": "john.doe@example.com",
      "firstname": "John",
      "lastname": "Doe",
      "phone": "+1-555-123-4567",
      "company": "ACME Corp",
      "website": "https://example.com",
      "jobtitle": "VP Sales",
      "lifecyclestage": "lead"
    }
  }'
```

### Get Contact by ID
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/contacts/12345?properties=email,firstname,lastname,phone,company"
```

### Update Contact
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/contacts/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "phone": "+1-555-999-8888",
      "lifecyclestage": "customer"
    }
  }'
```

### Delete (Archive) Contact
```bash
curl -X DELETE "https://api.hubapi.com/crm/v3/objects/contacts/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

## Batch Operations

### Create Multiple Contacts (Max 100)
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/batch/create" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "properties": {
          "email": "alice@company.com",
          "firstname": "Alice",
          "lastname": "Smith"
        }
      },
      {
        "properties": {
          "email": "bob@company.com", 
          "firstname": "Bob",
          "lastname": "Johnson"
        }
      }
    ]
  }'
```

### Batch Update
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/batch/update" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "id": "12345",
        "properties": {"lifecyclestage": "customer"}
      },
      {
        "id": "67890", 
        "properties": {"lifecyclestage": "opportunity"}
      }
    ]
  }'
```

### Batch Read by IDs
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/batch/read" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {"id": "12345"},
      {"id": "67890"}
    ],
    "properties": ["email", "firstname", "lastname", "phone"]
  }'
```

## Search & Filtering

### Search by Email
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "email",
      "operator": "EQ",
      "value": "john@example.com"
    }],
    "properties": ["email", "firstname", "lastname"],
    "limit": 10
  }'
```

### Advanced Search - Recent Leads
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {
        "propertyName": "lifecyclestage",
        "operator": "EQ", 
        "value": "lead"
      },
      {
        "propertyName": "createdate",
        "operator": "GTE",
        "value": "'$(date -u -d '30 days ago' '+%Y-%m-%d')'"
      }
    ],
    "sorts": [{"propertyName": "createdate", "direction": "DESCENDING"}],
    "properties": ["email", "firstname", "lastname", "createdate", "lifecyclestage"],
    "limit": 100
  }'
```

### Search by Company
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "company",
      "operator": "CONTAINS_TOKEN",
      "value": "ACME"
    }]
  }'
```

## List All Contacts (Paginated)

### First Page
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/contacts?properties=email,firstname,lastname&limit=100"
```

### Next Page (use `after` from previous response)
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/contacts?properties=email,firstname,lastname&limit=100&after=12345"
```

## Contact Merge

### Merge Two Contacts
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/merge" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "primaryObjectId": "12345",
    "objectIdToMerge": "67890"
  }'
```

## Common Properties

### Standard Properties
- `email` (unique identifier)
- `firstname`, `lastname`
- `phone`, `mobilephone`
- `company`, `jobtitle`
- `website`, `city`, `state`, `country`
- `lifecyclestage` (subscriber, lead, mql, sql, opportunity, customer, evangelist, other)
- `hs_lead_status` (new, open, in_progress, open_deal, unqualified, attempted_to_contact, connected, bad_timing)

### Calculated Properties (Read-only)
- `createdate`, `lastmodifieddate`
- `hs_object_id` (HubSpot ID)
- `num_associated_deals`
- `total_revenue`

### Get All Available Properties
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/properties/contacts"
```

## Contact by Email (Alternative Method)

### Get Contact by Email
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/contacts/v1/contact/email/john@example.com/profile"
```

### Update Contact by Email
```bash
curl -X POST "https://api.hubapi.com/contacts/v1/contact/email/john@example.com/profile" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": [
      {"property": "firstname", "value": "John"},
      {"property": "lastname", "value": "Doe"}
    ]
  }'
```

## Associations

### Get Contact's Companies
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/contacts/12345/associations/companies"
```

### Get Contact's Deals
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/contacts/12345/associations/deals"
```

## Lifecycle Stage Automation

### Move Through Lifecycle Stages
```bash
# Lead → MQL
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/contacts/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"properties": {"lifecyclestage": "marketingqualifiedlead"}}'

# MQL → SQL  
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/contacts/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"properties": {"lifecyclestage": "salesqualifiedlead"}}'
```

## Data Quality Helpers

### Find Contacts with Missing Email
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "email",
      "operator": "NOT_HAS_PROPERTY"
    }],
    "limit": 100
  }'
```

### Find Recent Unqualified Leads
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {
        "propertyName": "hs_lead_status",
        "operator": "EQ",
        "value": "unqualified"
      },
      {
        "propertyName": "lastmodifieddate", 
        "operator": "GTE",
        "value": "'$(date -u -d '7 days ago' '+%Y-%m-%d')'"
      }
    ]
  }'
```

## Error Handling

### Common Errors
- **400**: Invalid property name/value
- **409**: Contact with email already exists (use PATCH to update)
- **404**: Contact ID not found

### Handling Duplicates
HubSpot prevents duplicate emails. To handle:
1. Try POST (create)
2. If 409 error, search by email to get ID
3. Use PATCH to update existing contact

## HubSpot UI Tips

### Creating Contacts in UI
1. Contacts → Create contact
2. Fill required fields (email is unique)
3. Use "Company" field to auto-associate

### Import from CSV
1. Contacts → Import
2. Upload CSV with email column
3. Map columns to HubSpot properties
4. Review and import

### Contact Views
1. Create saved views with filters
2. Use "All contacts" for broad searches
3. "My contacts" for owner-specific views

### Contact Quality Score
- Email formatting validation
- Phone number validation  
- Company domain matching
- Duplicate detection alerts

### references/crm-deals.md

# HubSpot Deals API

Complete guide for sales pipeline and deal management.

## Core Operations

### Create Deal
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "dealname": "Enterprise Software Deal",
      "amount": "50000",
      "dealstage": "qualifiedtobuy",
      "pipeline": "default",
      "closedate": "2024-12-31",
      "deal_currency_code": "USD",
      "dealtype": "newbusiness",
      "hs_priority": "high"
    },
    "associations": [
      {
        "to": {"id": "CONTACT_ID"},
        "types": [{"associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 3}]
      },
      {
        "to": {"id": "COMPANY_ID"},  
        "types": [{"associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 5}]
      }
    ]
  }'
```

### Get Deal by ID
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/deals/12345?properties=dealname,amount,dealstage,closedate,pipeline"
```

### Update Deal
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/deals/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "amount": "75000",
      "dealstage": "contractsent",
      "closedate": "2024-11-30"
    }
  }'
```

### Move Deal Through Pipeline
```bash
# Move to next stage
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/deals/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "dealstage": "decisionmakerboughtin"
    }
  }'
```

### Close Deal (Won)
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/deals/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "dealstage": "closedwon",
      "closedate": "'$(date -u '+%Y-%m-%d')'"
    }
  }'
```

### Close Deal (Lost)
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/deals/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "dealstage": "closedlost",
      "closed_lost_reason": "Budget constraints",
      "closedate": "'$(date -u '+%Y-%m-%d')'"
    }
  }'
```

## Batch Operations

### Create Multiple Deals
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/batch/create" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "properties": {
          "dealname": "Q4 Software License",
          "amount": "25000",
          "dealstage": "appointmentscheduled"
        }
      },
      {
        "properties": {
          "dealname": "Annual Support Contract",
          "amount": "15000",
          "dealstage": "qualifiedtobuy"
        }
      }
    ]
  }'
```

### Batch Update Deal Stages
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/batch/update" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "id": "12345",
        "properties": {"dealstage": "presentationscheduled"}
      },
      {
        "id": "67890",
        "properties": {"dealstage": "contractsent"}
      }
    ]
  }'
```

## Deal Stages & Pipelines

### Get All Pipelines
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/pipelines/deals"
```

### Get Pipeline Stages
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/pipelines/deals/default"
```

### Common Default Deal Stages
- `appointmentscheduled` - Appointment Scheduled
- `qualifiedtobuy` - Qualified to Buy  
- `presentationscheduled` - Presentation Scheduled
- `decisionmakerboughtin` - Decision Maker Bought-In
- `contractsent` - Contract Sent
- `closedwon` - Closed Won
- `closedlost` - Closed Lost

## Search & Filtering

### Deals by Stage
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "dealstage",
      "operator": "EQ",
      "value": "qualifiedtobuy"
    }],
    "properties": ["dealname", "amount", "dealstage", "closedate"],
    "limit": 100
  }'
```

### Deals Closing This Quarter
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {
        "propertyName": "closedate",
        "operator": "BETWEEN",
        "value": "2024-10-01",
        "highValue": "2024-12-31"
      },
      {
        "propertyName": "dealstage",
        "operator": "NEQ",
        "value": "closedlost"
      }
    ],
    "sorts": [{"propertyName": "closedate", "direction": "ASCENDING"}],
    "properties": ["dealname", "amount", "dealstage", "closedate", "hubspot_owner_id"]
  }'
```

### High-Value Deals ($50K+)
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "amount",
      "operator": "GTE",
      "value": "50000"
    }],
    "sorts": [{"propertyName": "amount", "direction": "DESCENDING"}],
    "properties": ["dealname", "amount", "dealstage", "closedate"]
  }'
```

### Recently Created Deals
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "createdate",
      "operator": "GTE",
      "value": "'$(date -u -d '7 days ago' '+%Y-%m-%d')'"
    }],
    "sorts": [{"propertyName": "createdate", "direction": "DESCENDING"}],
    "properties": ["dealname", "amount", "dealstage", "createdate"]
  }'
```

## Deal Associations

### Get Associated Contacts
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/deals/12345/associations/contacts"
```

### Get Associated Company
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/deals/12345/associations/companies"
```

### Associate Deal with Contact
```bash
# Association type 3 = deal→contact
curl -X PUT "https://api.hubapi.com/crm/v3/objects/deals/12345/associations/contacts/CONTACT_ID/3" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

### Associate Deal with Company
```bash
# Association type 5 = deal→company
curl -X PUT "https://api.hubapi.com/crm/v3/objects/deals/12345/associations/companies/COMPANY_ID/5" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

## Standard Properties

### Deal Basics
- `dealname` (deal title)
- `amount` (deal value in cents or dollars)
- `dealstage` (current pipeline stage)
- `pipeline` (pipeline ID, default: "default")
- `closedate` (expected close date, YYYY-MM-DD)

### Deal Classification
- `dealtype` (newbusiness, existingbusiness, renewal)
- `deal_currency_code` (USD, EUR, etc.)
- `hs_priority` (high, medium, low)
- `deal_probability` (0-100 percentage)

### Sales Process
- `hubspot_owner_id` (assigned salesperson)
- `hs_deal_stage_probability` (auto-calculated based on stage)
- `num_contacted_notes` (activity count)
- `days_to_close` (calculated field)

### Loss Tracking
- `closed_lost_reason` (why deal was lost)
- `hs_deal_stage_probability` (probability based on stage)

### Custom Fields
Create custom properties for:
- Lead source
- Competitor information
- Technical requirements
- Decision maker details

## Deal Forecasting

### Revenue by Close Date
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {
        "propertyName": "closedate",
        "operator": "BETWEEN",
        "value": "2024-11-01",
        "highValue": "2024-11-30"
      },
      {
        "propertyName": "dealstage",
        "operator": "NOT_IN",
        "values": ["closedlost"]
      }
    ],
    "properties": ["dealname", "amount", "dealstage", "closedate", "hs_deal_stage_probability"]
  }'
```

### Weighted Pipeline Value
Calculate probability × amount for each deal:
```bash
# Get deals with probability and amount
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "dealstage",
      "operator": "NOT_IN",
      "values": ["closedwon", "closedlost"]
    }],
    "properties": ["dealname", "amount", "dealstage", "hs_deal_stage_probability"]
  }'
```

## Deal Analytics

### Won Deals Analysis
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {
        "propertyName": "dealstage",
        "operator": "EQ",
        "value": "closedwon"
      },
      {
        "propertyName": "closedate",
        "operator": "GTE",
        "value": "2024-01-01"
      }
    ],
    "properties": ["dealname", "amount", "closedate", "hubspot_owner_id", "days_to_close"]
  }'
```

### Lost Deal Analysis
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "dealstage",
      "operator": "EQ",
      "value": "closedlost"
    }],
    "properties": ["dealname", "amount", "closedate", "closed_lost_reason", "hubspot_owner_id"]
  }'
```

## Deal Velocity Metrics

### Average Deal Size
Sum of closed-won deals ÷ number of deals

### Win Rate
Closed-won deals ÷ (closed-won + closed-lost)

### Sales Cycle Length
Average `days_to_close` for closed-won deals

### Pipeline Velocity
(Number of qualified opportunities × Average deal value × Win rate) ÷ Sales cycle length

## Common Deal Workflows

### 1. Lead to Deal Conversion
```bash
# Create deal from qualified lead
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "dealname": "Lead Conversion - Company Name",
      "amount": "0",
      "dealstage": "appointmentscheduled"
    }
  }'
```

### 2. Deal Stage Automation
Set up workflows in HubSpot UI to:
- Auto-advance stages based on activities
- Send notifications on stage changes
- Create tasks for next steps
- Update deal probabilities

### 3. Deal Assignment Rules
- Round-robin by territory
- Lead score-based assignment
- Company size-based routing
- Industry specialization matching

## HubSpot UI Tips

### Deal Board View
1. Sales → Deals → Board view
2. Drag deals between stages
3. Click deal to edit inline
4. Filter by owner, pipeline, date range

### Deal Forecasting
1. Reports → Deal Forecast Report
2. Filter by time period and pipeline
3. View by probability-weighted amounts
4. Export forecast data

### Deal Templates
1. Create deal templates for common types
2. Include standard properties and values
3. Associate with relevant assets (quotes, presentations)

### Pipeline Management
1. Settings → Objects → Deals → Pipelines
2. Customize stages and probabilities
3. Set up stage requirements
4. Configure automation rules

### Deal Rotation
1. Set up deal assignment rules
2. Configure territory-based routing
3. Use workflows for automatic assignment
4. Monitor distribution across team

### references/crm-tickets.md

# HubSpot Tickets API

Complete guide for support ticket and service management.

## Core Operations

### Create Ticket
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/tickets" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "subject": "Email integration not working",
      "content": "Customer reports emails not syncing properly with CRM",
      "hs_pipeline": "0",
      "hs_pipeline_stage": "1",
      "hs_ticket_priority": "HIGH",
      "source_type": "EMAIL",
      "hs_ticket_category": "TECHNICAL_ISSUE"
    },
    "associations": [
      {
        "to": {"id": "CONTACT_ID"},
        "types": [{"associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 16}]
      }
    ]
  }'
```

### Get Ticket by ID
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/tickets/12345?properties=subject,content,hs_pipeline_stage,hs_ticket_priority,createdate"
```

### Update Ticket
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/tickets/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_pipeline_stage": "3",
      "hs_ticket_priority": "MEDIUM",
      "hs_resolution": "Updated email settings and tested sync"
    }
  }'
```

### Close Ticket
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/tickets/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_pipeline_stage": "4",
      "hs_resolution": "Issue resolved. Email sync working correctly.",
      "closed_date": "'$(date -u '+%Y-%m-%d')'"
    }
  }'
```

## Ticket Priorities & Categories

### Priority Levels
- `LOW` - Low priority
- `MEDIUM` - Medium priority  
- `HIGH` - High priority
- `URGENT` - Urgent/critical

### Common Categories
- `TECHNICAL_ISSUE` - Technical support
- `BILLING` - Billing questions
- `FEATURE_REQUEST` - Product enhancement
- `BUG_REPORT` - Software bugs
- `TRAINING` - User training/help
- `OTHER` - General inquiries

### Source Types
- `EMAIL` - Email support
- `CHAT` - Live chat
- `PHONE` - Phone support
- `WEB` - Web form
- `FACEBOOK` - Facebook Messenger
- `TWITTER` - Twitter support

## Ticket Pipelines & Stages

### Get All Ticket Pipelines
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/pipelines/tickets"
```

### Default Ticket Stages
- `1` - New
- `2` - Waiting on contact
- `3` - Waiting on us
- `4` - Closed

### Move Ticket Through Pipeline
```bash
# Move to "Waiting on us" stage
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/tickets/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_pipeline_stage": "3"
    }
  }'
```

## Search & Filtering

### Open High Priority Tickets
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/tickets/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {
        "propertyName": "hs_ticket_priority",
        "operator": "EQ",
        "value": "HIGH"
      },
      {
        "propertyName": "hs_pipeline_stage",
        "operator": "NEQ",
        "value": "4"
      }
    ],
    "sorts": [{"propertyName": "createdate", "direction": "ASCENDING"}],
    "properties": ["subject", "hs_ticket_priority", "hs_pipeline_stage", "createdate"]
  }'
```

### Tickets by Category
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/tickets/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "hs_ticket_category",
      "operator": "EQ",
      "value": "TECHNICAL_ISSUE"
    }],
    "properties": ["subject", "hs_ticket_category", "hs_ticket_priority", "createdate"]
  }'
```

### Overdue Tickets (SLA Breach)
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/tickets/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {
        "propertyName": "hs_pipeline_stage",
        "operator": "NEQ",
        "value": "4"
      },
      {
        "propertyName": "createdate",
        "operator": "LTE",
        "value": "'$(date -u -d '2 days ago' '+%Y-%m-%d')'"
      }
    ],
    "sorts": [{"propertyName": "createdate", "direction": "ASCENDING"}],
    "properties": ["subject", "hs_ticket_priority", "createdate", "hubspot_owner_id"]
  }'
```

### Tickets by Agent
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/tickets/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "hubspot_owner_id",
      "operator": "EQ",
      "value": "12345"
    }],
    "properties": ["subject", "hs_pipeline_stage", "hs_ticket_priority", "createdate"]
  }'
```

## Batch Operations

### Create Multiple Tickets
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/tickets/batch/create" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "properties": {
          "subject": "Password reset request",
          "hs_ticket_priority": "MEDIUM",
          "hs_ticket_category": "TECHNICAL_ISSUE"
        }
      },
      {
        "properties": {
          "subject": "Billing inquiry",
          "hs_ticket_priority": "LOW",
          "hs_ticket_category": "BILLING"
        }
      }
    ]
  }'
```

### Batch Close Tickets
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/tickets/batch/update" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "id": "12345",
        "properties": {
          "hs_pipeline_stage": "4",
          "hs_resolution": "Resolved via phone call"
        }
      },
      {
        "id": "67890",
        "properties": {
          "hs_pipeline_stage": "4",
          "hs_resolution": "Duplicate ticket, merged"
        }
      }
    ]
  }'
```

## Standard Properties

### Required Properties
- `subject` (ticket title/summary)
- `content` (detailed description)

### Stage & Status
- `hs_pipeline` (pipeline ID, default: "0")
- `hs_pipeline_stage` (stage ID within pipeline)
- `closed_date` (when ticket was closed)

### Classification
- `hs_ticket_priority` (LOW, MEDIUM, HIGH, URGENT)
- `hs_ticket_category` (predefined or custom categories)
- `source_type` (how ticket was created)

### Assignment
- `hubspot_owner_id` (assigned support agent)
- `hs_createdate` (when ticket was created)
- `hs_lastmodifieddate` (last update time)

### Resolution
- `hs_resolution` (description of how ticket was resolved)
- `time_to_close` (calculated field)
- `first_agent_reply_date` (SLA tracking)

## Ticket Associations

### Get Associated Contact
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/tickets/12345/associations/contacts"
```

### Get Associated Company  
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/tickets/12345/associations/companies"
```

### Associate Ticket with Contact
```bash
# Association type 16 = ticket→contact
curl -X PUT "https://api.hubapi.com/crm/v3/objects/tickets/12345/associations/contacts/CONTACT_ID/16" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

## SLA Management

### Track Response Times
```bash
# Get tickets without first agent reply
curl -X POST "https://api.hubapi.com/crm/v3/objects/tickets/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {
        "propertyName": "first_agent_reply_date", 
        "operator": "NOT_HAS_PROPERTY"
      },
      {
        "propertyName": "hs_pipeline_stage",
        "operator": "NEQ",
        "value": "4"
      }
    ],
    "properties": ["subject", "createdate", "hs_ticket_priority"]
  }'
```

### SLA Breach Analysis
```bash
# High priority tickets open > 4 hours
curl -X POST "https://api.hubapi.com/crm/v3/objects/tickets/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {
        "propertyName": "hs_ticket_priority",
        "operator": "EQ",
        "value": "HIGH"
      },
      {
        "propertyName": "createdate",
        "operator": "LTE", 
        "value": "'$(date -u -d '4 hours ago' --iso-8601=minutes)'"
      },
      {
        "propertyName": "hs_pipeline_stage",
        "operator": "NEQ",
        "value": "4"
      }
    ]
  }'
```

## Ticket Analytics

### Tickets Created Today
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/tickets/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "createdate",
      "operator": "GTE",
      "value": "'$(date -u '+%Y-%m-%d')'"
    }],
    "properties": ["subject", "hs_ticket_priority", "hs_ticket_category", "createdate"]
  }'
```

### Resolution Time Analysis
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/tickets/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "hs_pipeline_stage",
      "operator": "EQ", 
      "value": "4"
    }],
    "properties": ["subject", "createdate", "closed_date", "time_to_close", "hs_ticket_priority"]
  }'
```

## Common Workflows

### 1. Auto-assign by Category
```bash
# Technical issues → Technical team
# Billing → Finance team  
# Feature requests → Product team
```

### 2. Escalation Rules
- High priority: 2 hours response time
- Medium priority: 4 hours response time
- Low priority: 24 hours response time

### 3. Customer Satisfaction Survey
Auto-send CSAT survey after ticket closure

## HubSpot UI Tips

### Ticket Board View
1. Service → Tickets → Board view
2. Drag tickets between stages
3. Filter by priority, category, agent
4. Bulk actions on multiple tickets

### SLA Configuration
1. Service → SLAs
2. Set response time targets by priority
3. Configure escalation rules
4. Track SLA performance

### Ticket Templates
1. Create templates for common issues
2. Include standard resolution steps
3. Pre-populate categories and priorities

### Knowledge Base Integration
1. Link tickets to KB articles
2. Track which articles resolve tickets
3. Identify gaps in documentation

### Customer Portal
1. Enable customer ticket creation
2. Allow status tracking
3. Provide knowledge base access
4. Enable ticket updates/replies

### references/data-quality.md

# HubSpot Data Quality & Deduplication

Tools and strategies for maintaining clean, high-quality CRM data.

## Duplicate Detection

### Find Duplicate Contacts by Email
```bash
#!/bin/bash
find_duplicate_emails() {
    curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
        -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        -H "Content-Type: application/json" \
        -d '{
            "properties": ["email", "firstname", "lastname", "createdate"],
            "limit": 1000
        }' | \
    jq -r '.results[] | [.properties.email, .id, .properties.firstname, .properties.lastname, .properties.createdate] | @csv' | \
    sort | uniq -d -w 20  # Find duplicates by first 20 chars (email)
}
```

### Find Duplicate Companies by Domain
```bash
find_duplicate_domains() {
    curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
        -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        -H "Content-Type: application/json" \
        -d '{
            "properties": ["name", "domain", "createdate"],
            "filters": [{"propertyName": "domain", "operator": "HAS_PROPERTY"}],
            "limit": 1000
        }' | \
    jq -r '.results[] | [.properties.domain, .id, .properties.name, .properties.createdate] | @csv' | \
    sort | uniq -d -w 30
}
```

### Advanced Duplicate Detection
```bash
#!/bin/bash
find_fuzzy_duplicates() {
    local object_type="$1"  # contacts, companies
    local match_field="$2"  # email, domain, name
    
    # Get all records
    local records_file="/tmp/hubspot_${object_type}_${match_field}.txt"
    
    curl -X POST "https://api.hubapi.com/crm/v3/objects/$object_type/search" \
        -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        -H "Content-Type: application/json" \
        -d "{
            \"properties\": [\"$match_field\", \"firstname\", \"lastname\", \"name\"],
            \"filters\": [{\"propertyName\": \"$match_field\", \"operator\": \"HAS_PROPERTY\"}],
            \"limit\": 1000
        }" | \
    jq -r --arg field "$match_field" '.results[] | 
        [.id, .properties[$field], (.properties.firstname // .properties.name), .properties.lastname] | 
        @csv' > "$records_file"
    
    # Find potential matches
    echo "Potential duplicate groups:"
    
    case "$match_field" in
        "email")
            # Email variations (gmail.com vs googlemail.com, etc.)
            cat "$records_file" | while IFS=',' read -r id email first last; do
                normalized=$(echo "$email" | sed 's/googlemail.com/gmail.com/g' | tr '[:upper:]' '[:lower:]')
                echo "$id,$normalized,$first,$last"
            done | sort -k2 | uniq -D -f1
            ;;
        "name"|"company")
            # Name variations (Inc vs Inc. vs Incorporated)
            cat "$records_file" | while IFS=',' read -r id name first last; do
                normalized=$(echo "$name" | sed -e 's/\bInc\.\?/Inc/g' -e 's/\bCorp\.\?/Corp/g' -e 's/\bLLC\b/LLC/g' | tr '[:upper:]' '[:lower:]')
                echo "$id,$normalized,$first,$last"
            done | sort -k2 | uniq -D -f1
            ;;
    esac
    
    rm "$records_file"
}
```

## Record Merging

### Merge Two Contacts
```bash
merge_contacts() {
    local primary_id="$1"
    local duplicate_id="$2"
    
    echo "Merging contact $duplicate_id into $primary_id"
    
    # Get data from both contacts
    primary=$(curl -s -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        "https://api.hubapi.com/crm/v3/objects/contacts/$primary_id")
    
    duplicate=$(curl -s -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        "https://api.hubapi.com/crm/v3/objects/contacts/$duplicate_id")
    
    # Log before merge
    echo "Primary: $(echo "$primary" | jq -r '.properties.email')"
    echo "Duplicate: $(echo "$duplicate" | jq -r '.properties.email')"
    
    # Perform merge
    curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/merge" \
        -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        -H "Content-Type: application/json" \
        -d "{
            \"primaryObjectId\": \"$primary_id\",
            \"objectIdToMerge\": \"$duplicate_id\"
        }"
    
    echo "Merge completed"
}
```

### Safe Merge with Validation
```bash
safe_merge_contacts() {
    local primary_id="$1"
    local duplicate_id="$2"
    
    # Validate both contacts exist
    if ! curl -s -f -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        "https://api.hubapi.com/crm/v3/objects/contacts/$primary_id" >/dev/null; then
        echo "ERROR: Primary contact $primary_id not found"
        return 1
    fi
    
    if ! curl -s -f -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        "https://api.hubapi.com/crm/v3/objects/contacts/$duplicate_id" >/dev/null; then
        echo "ERROR: Duplicate contact $duplicate_id not found" 
        return 1
    fi
    
    # Check if they have the same email
    primary_email=$(curl -s -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        "https://api.hubapi.com/crm/v3/objects/contacts/$primary_id?properties=email" | \
        jq -r '.properties.email')
    
    duplicate_email=$(curl -s -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        "https://api.hubapi.com/crm/v3/objects/contacts/$duplicate_id?properties=email" | \
        jq -r '.properties.email')
    
    if [ "$primary_email" != "$duplicate_email" ]; then
        echo "WARNING: Email mismatch - Primary: $primary_email, Duplicate: $duplicate_email"
        read -p "Continue with merge? (y/N): " confirm
        [[ $confirm != [yY] ]] && { echo "Merge cancelled"; return 1; }
    fi
    
    # Backup associations before merge
    backup_associations "$duplicate_id"
    
    # Perform merge
    merge_contacts "$primary_id" "$duplicate_id"
}
```

## Data Completeness Audits

### Find Missing Critical Data
```bash
audit_missing_data() {
    local object_type="$1"
    
    echo "=== Data Completeness Audit: $object_type ==="
    
    case "$object_type" in
        "contacts")
            # Missing phone numbers
            echo "Contacts missing phone numbers:"
            curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
                -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
                -H "Content-Type: application/json" \
                -d '{
                    "filters": [{"propertyName": "phone", "operator": "NOT_HAS_PROPERTY"}],
                    "properties": ["firstname", "lastname", "email"],
                    "limit": 100
                }' | jq -r '.results | length'
            
            # Missing company associations
            echo "Contacts not associated with companies:"
            curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
                -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
                -H "Content-Type: application/json" \
                -d '{
                    "filters": [{"propertyName": "associatedcompanyid", "operator": "NOT_HAS_PROPERTY"}],
                    "properties": ["firstname", "lastname", "email"],
                    "limit": 100
                }' | jq -r '.results | length'
            ;;
            
        "companies")
            # Missing industry
            echo "Companies missing industry:"
            curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
                -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
                -H "Content-Type: application/json" \
                -d '{
                    "filters": [{"propertyName": "industry", "operator": "NOT_HAS_PROPERTY"}],
                    "properties": ["name", "domain"],
                    "limit": 100
                }' | jq -r '.results | length'
            
            # Missing employee count
            echo "Companies missing employee count:"
            curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
                -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
                -H "Content-Type: application/json" \
                -d '{
                    "filters": [{"propertyName": "numberofemployees", "operator": "NOT_HAS_PROPERTY"}],
                    "properties": ["name", "domain"],
                    "limit": 100
                }' | jq -r '.results | length'
            ;;
            
        "deals")
            # Missing close dates
            echo "Open deals missing close dates:"
            curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
                -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
                -H "Content-Type: application/json" \
                -d '{
                    "filters": [
                        {"propertyName": "closedate", "operator": "NOT_HAS_PROPERTY"},
                        {"propertyName": "dealstage", "operator": "NOT_IN", "values": ["closedwon", "closedlost"]}
                    ],
                    "properties": ["dealname", "amount", "dealstage"],
                    "limit": 100
                }' | jq -r '.results | length'
            ;;
    esac
}
```

### Data Quality Score
```bash
calculate_data_quality_score() {
    local object_type="$1"
    local object_id="$2"
    
    # Get object data
    local data=$(curl -s -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        "https://api.hubapi.com/crm/v3/objects/$object_type/$object_id")
    
    local score=0
    local max_score=0
    
    case "$object_type" in
        "contacts")
            # Required fields (20 points each)
            [[ $(echo "$data" | jq -r '.properties.email') != "null" ]] && score=$((score + 20))
            [[ $(echo "$data" | jq -r '.properties.firstname') != "null" ]] && score=$((score + 20))
            [[ $(echo "$data" | jq -r '.properties.lastname') != "null" ]] && score=$((score + 20))
            max_score=$((max_score + 60))
            
            # Important fields (10 points each)
            [[ $(echo "$data" | jq -r '.properties.phone') != "null" ]] && score=$((score + 10))
            [[ $(echo "$data" | jq -r '.properties.company') != "null" ]] && score=$((score + 10))
            [[ $(echo "$data" | jq -r '.properties.jobtitle') != "null" ]] && score=$((score + 10))
            max_score=$((max_score + 30))
            
            # Nice to have (5 points each)
            [[ $(echo "$data" | jq -r '.properties.city') != "null" ]] && score=$((score + 5))
            [[ $(echo "$data" | jq -r '.properties.industry') != "null" ]] && score=$((score + 5))
            max_score=$((max_score + 10))
            ;;
    esac
    
    local percentage=$((score * 100 / max_score))
    echo "Data Quality Score: $score/$max_score ($percentage%)"
    
    if [ $percentage -ge 80 ]; then
        echo "Status: ✅ High Quality"
    elif [ $percentage -ge 60 ]; then
        echo "Status: ⚠️  Medium Quality" 
    else
        echo "Status: ❌ Low Quality"
    fi
}
```

## Data Standardization

### Phone Number Normalization
```bash
normalize_phone_number() {
    local phone="$1"
    
    # Remove all non-digits
    local digits_only=$(echo "$phone" | sed 's/[^0-9]//g')
    
    # Add country code if missing
    if [[ ${#digits_only} -eq 10 ]]; then
        digits_only="1$digits_only"
    fi
    
    # Format as +1-555-123-4567
    if [[ ${#digits_only} -eq 11 && ${digits_only:0:1} == "1" ]]; then
        echo "+1-${digits_only:1:3}-${digits_only:4:3}-${digits_only:7:4}"
    else
        echo "$phone"  # Return original if can't normalize
    fi
}

# Batch normalize phone numbers
normalize_all_phones() {
    curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
        -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        -H "Content-Type: application/json" \
        -d '{
            "filters": [{"propertyName": "phone", "operator": "HAS_PROPERTY"}],
            "properties": ["phone"],
            "limit": 100
        }' | \
    jq -r '.results[] | [.id, .properties.phone] | @csv' | \
    while IFS=',' read -r id phone; do
        normalized=$(normalize_phone_number "$phone")
        
        if [ "$phone" != "$normalized" ]; then
            echo "Updating $id: $phone -> $normalized"
            
            curl -X PATCH "https://api.hubapi.com/crm/v3/objects/contacts/$id" \
                -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
                -H "Content-Type: application/json" \
                -d "{\"properties\": {\"phone\": \"$normalized\"}}"
        fi
        
        sleep 0.1
    done
}
```

### Email Validation
```bash
validate_email_format() {
    local email="$1"
    
    # Basic regex for email validation
    if [[ "$email" =~ ^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$ ]]; then
        echo "valid"
    else
        echo "invalid"
    fi
}

find_invalid_emails() {
    curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
        -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        -H "Content-Type: application/json" \
        -d '{
            "properties": ["email", "firstname", "lastname"],
            "limit": 1000
        }' | \
    jq -r '.results[] | [.id, .properties.email, .properties.firstname, .properties.lastname] | @csv' | \
    while IFS=',' read -r id email first last; do
        if [ "$(validate_email_format "$email")" = "invalid" ]; then
            echo "Invalid email: $id,$email,$first,$last"
        fi
    done
}
```

## Automated Data Cleanup

### Remove Test Data
```bash
cleanup_test_data() {
    echo "Finding test contacts..."
    
    # Find contacts with test emails
    test_contacts=$(curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
        -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        -H "Content-Type: application/json" \
        -d '{
            "filters": [{
                "propertyName": "email",
                "operator": "CONTAINS_TOKEN",
                "value": "test"
            }],
            "properties": ["email", "firstname", "lastname"],
            "limit": 100
        }')
    
    echo "$test_contacts" | jq -r '.results[] | [.id, .properties.email] | @csv' | \
    while IFS=',' read -r id email; do
        echo "Archiving test contact: $email ($id)"
        
        curl -X DELETE "https://api.hubapi.com/crm/v3/objects/contacts/$id" \
            -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
    done
}
```

### Fix Common Data Issues
```bash
fix_common_issues() {
    echo "Fixing common data quality issues..."
    
    # 1. Standardize job titles
    standardize_job_titles() {
        local patterns=(
            "s/\bCEO\b/Chief Executive Officer/g"
            "s/\bCTO\b/Chief Technology Officer/g" 
            "s/\bCMO\b/Chief Marketing Officer/g"
            "s/\bVP\b/Vice President/g"
            "s/\bSr\.\?/Senior/g"
            "s/\bJr\.\?/Junior/g"
        )
        
        # Apply patterns to job titles
        # Implementation would fetch contacts and update job titles
    }
    
    # 2. Capitalize names properly
    fix_name_capitalization() {
        curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
            -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
            -H "Content-Type: application/json" \
            -d '{
                "properties": ["firstname", "lastname"],
                "limit": 100
            }' | \
        jq -r '.results[] | [.id, .properties.firstname, .properties.lastname] | @csv' | \
        while IFS=',' read -r id first last; do
            # Proper case conversion
            proper_first=$(echo "$first" | sed 's/\b\w/\u&/g')
            proper_last=$(echo "$last" | sed 's/\b\w/\u&/g')
            
            if [ "$first" != "$proper_first" ] || [ "$last" != "$proper_last" ]; then
                echo "Updating name: $id"
                
                curl -X PATCH "https://api.hubapi.com/crm/v3/objects/contacts/$id" \
                    -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
                    -H "Content-Type: application/json" \
                    -d "{
                        \"properties\": {
                            \"firstname\": \"$proper_first\",
                            \"lastname\": \"$proper_last\"
                        }
                    }"
            fi
        done
    }
    
    standardize_job_titles
    fix_name_capitalization
}
```

## Data Quality Monitoring

### Daily Data Quality Report
```bash
daily_data_quality_report() {
    local report_date=$(date +%Y-%m-%d)
    local report_file="data_quality_report_$report_date.txt"
    
    {
        echo "=== HubSpot Data Quality Report - $report_date ==="
        echo ""
        
        echo "CONTACTS:"
        echo "- Total contacts: $(get_object_count contacts)"
        echo "- Missing phone: $(get_missing_property_count contacts phone)"
        echo "- Missing company: $(get_missing_property_count contacts company)"
        echo "- Invalid emails: $(count_invalid_emails)"
        echo ""
        
        echo "COMPANIES:"
        echo "- Total companies: $(get_object_count companies)"
        echo "- Missing industry: $(get_missing_property_count companies industry)"
        echo "- Missing employee count: $(get_missing_property_count companies numberofemployees)"
        echo ""
        
        echo "DEALS:"
        echo "- Total deals: $(get_object_count deals)"
        echo "- Missing close date: $(get_missing_close_dates)"
        echo "- Missing associations: $(get_deals_without_contacts)"
        
    } > "$report_file"
    
    echo "Data quality report saved: $report_file"
}

get_object_count() {
    curl -s -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        "https://api.hubapi.com/crm/v3/objects/$1?limit=1" | \
    jq -r '.total'
}
```

## HubSpot UI Data Quality Tools

### Using HubSpot's Built-in Tools
1. **Data Quality Command Center**
   - Navigate to Data Management → Data Quality
   - View data quality score
   - See recommendations for improvement

2. **Duplicate Management**
   - Contacts → Manage duplicates
   - Auto-merge suggestions
   - Manual merge tools

3. **Property History**
   - View change history on records
   - Track data modifications
   - Identify data quality issues

4. **Import Health**
   - Monitor import success rates
   - Review validation errors
   - Track data source quality

### references/engagements.md

# HubSpot Engagements API

Track all sales and support activities: calls, emails, meetings, notes, and tasks.

## Core Engagement Types

### Calls
Log phone calls and track call outcomes.

### Emails  
Record sent/received emails and track opens/clicks.

### Meetings
Schedule and log meetings, demos, and presentations.

### Notes
Capture important information and conversation details.

### Tasks
Create follow-up actions and reminders.

## Create Engagements

### Log a Phone Call
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/calls" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_call_title": "Discovery Call - ACME Corp",
      "hs_call_body": "Discussed current pain points and requirements. Strong interest in enterprise package.",
      "hs_call_duration": "1800000",
      "hs_call_from_number": "+15551234567",
      "hs_call_to_number": "+15559876543",
      "hs_call_status": "COMPLETED",
      "hs_call_direction": "OUTBOUND",
      "hs_call_disposition": "f240bbac-87c9-4f6e-bf70-924b57d47db7",
      "hs_activity_type": "Sales call"
    },
    "associations": [
      {
        "to": {"id": "CONTACT_ID"},
        "types": [{"associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 194}]
      },
      {
        "to": {"id": "DEAL_ID"},
        "types": [{"associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 214}]
      }
    ]
  }'
```

### Log an Email
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/emails" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_email_subject": "Follow up on Enterprise Demo",
      "hs_email_text": "Hi John, Thanks for taking the time to see our demo yesterday. I wanted to follow up...",
      "hs_email_direction": "EMAIL",
      "hs_email_status": "SENT",
      "hs_email_tracker_key": "unique-tracking-key-123"
    },
    "associations": [
      {
        "to": {"id": "CONTACT_ID"},
        "types": [{"associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 198}]
      }
    ]
  }'
```

### Schedule a Meeting
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/meetings" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_meeting_title": "Product Demo - Enterprise Package",
      "hs_meeting_body": "30-minute product demonstration focusing on enterprise features and integration capabilities.",
      "hs_meeting_start_time": "2024-03-15T14:00:00.000Z",
      "hs_meeting_end_time": "2024-03-15T14:30:00.000Z",
      "hs_meeting_location": "Zoom: https://zoom.us/j/123456789",
      "hs_meeting_outcome": "Scheduled"
    },
    "associations": [
      {
        "to": {"id": "CONTACT_ID"},
        "types": [{"associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 200}]
      },
      {
        "to": {"id": "DEAL_ID"},
        "types": [{"associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 216}]
      }
    ]
  }'
```

### Create a Note
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/notes" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_note_body": "Contact expressed strong interest in Q4 implementation. Budget approved. Next step: technical evaluation with IT team.",
      "hs_attachment_ids": "123456789"
    },
    "associations": [
      {
        "to": {"id": "CONTACT_ID"},
        "types": [{"associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 202}]
      },
      {
        "to": {"id": "DEAL_ID"},
        "types": [{"associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 218}]
      }
    ]
  }'
```

### Create a Task
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/tasks" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_task_subject": "Send pricing proposal",
      "hs_task_body": "Create and send customized pricing proposal based on discovery call requirements.",
      "hs_task_status": "NOT_STARTED",
      "hs_task_priority": "HIGH",
      "hs_task_type": "TODO",
      "hs_task_completion_date": "2024-03-20T17:00:00.000Z"
    },
    "associations": [
      {
        "to": {"id": "CONTACT_ID"},
        "types": [{"associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 204}]
      }
    ]
  }'
```

## Get Engagements

### Get Call Details
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/calls/12345?properties=hs_call_title,hs_call_duration,hs_call_disposition"
```

### Get Contact's Recent Activities
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/calls/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "associations.contact",
      "operator": "EQ",
      "value": "CONTACT_ID"
    }],
    "sorts": [{"propertyName": "hs_createdate", "direction": "DESCENDING"}],
    "properties": ["hs_call_title", "hs_call_duration", "hs_call_disposition", "hs_createdate"],
    "limit": 10
  }'
```

### Get All Activities for Deal
```bash
# Get calls
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/deals/DEAL_ID/associations/calls"

# Get emails  
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/deals/DEAL_ID/associations/emails"

# Get meetings
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v4/objects/deals/DEAL_ID/associations/meetings"
```

## Update Engagements

### Update Call Outcome
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/calls/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_call_disposition": "Connected",
      "hs_call_body": "Updated call notes: Customer agreed to demo next week."
    }
  }'
```

### Mark Task Complete
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/tasks/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_task_status": "COMPLETED",
      "hs_task_completion_date": "'$(date -u --iso-8601=seconds)'"
    }
  }'
```

### Update Meeting Outcome
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/objects/meetings/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "hs_meeting_outcome": "Completed",
      "hs_meeting_body": "Demo went well. Customer interested in advanced features. Scheduling technical deep-dive."
    }
  }'
```

## Batch Engagement Operations

### Log Multiple Calls
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/calls/batch/create" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "properties": {
          "hs_call_title": "Cold outreach - Lead 1",
          "hs_call_duration": "300000",
          "hs_call_disposition": "No answer"
        }
      },
      {
        "properties": {
          "hs_call_title": "Follow-up call - Lead 2", 
          "hs_call_duration": "900000",
          "hs_call_disposition": "Connected"
        }
      }
    ]
  }'
```

### Create Multiple Tasks
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/tasks/batch/create" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "properties": {
          "hs_task_subject": "Send welcome email",
          "hs_task_priority": "MEDIUM",
          "hs_task_status": "NOT_STARTED"
        }
      },
      {
        "properties": {
          "hs_task_subject": "Schedule onboarding call",
          "hs_task_priority": "HIGH", 
          "hs_task_status": "NOT_STARTED"
        }
      }
    ]
  }'
```

## Search & Filter Engagements

### Recent High-Value Call Activity
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/calls/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {
        "propertyName": "hs_call_disposition",
        "operator": "EQ",
        "value": "Connected"
      },
      {
        "propertyName": "hs_createdate",
        "operator": "GTE",
        "value": "'$(date -u -d '7 days ago' '+%Y-%m-%d')'"
      }
    ],
    "sorts": [{"propertyName": "hs_createdate", "direction": "DESCENDING"}],
    "properties": ["hs_call_title", "hs_call_duration", "hs_call_disposition", "hs_createdate"]
  }'
```

### Overdue Tasks
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/tasks/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {
        "propertyName": "hs_task_status",
        "operator": "NEQ",
        "value": "COMPLETED"
      },
      {
        "propertyName": "hs_task_completion_date",
        "operator": "LTE",
        "value": "'$(date -u '+%Y-%m-%d')'"
      }
    ],
    "properties": ["hs_task_subject", "hs_task_priority", "hs_task_completion_date", "hubspot_owner_id"]
  }'
```

### Meetings This Week
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/meetings/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "hs_meeting_start_time",
      "operator": "BETWEEN",
      "value": "'$(date -u -d 'monday this week' '+%Y-%m-%d')'",
      "highValue": "'$(date -u -d 'sunday this week' '+%Y-%m-%d')'"
    }],
    "properties": ["hs_meeting_title", "hs_meeting_start_time", "hs_meeting_outcome"]
  }'
```

## Engagement Properties

### Call Properties
- `hs_call_title` - Call subject/title
- `hs_call_body` - Call notes/description
- `hs_call_duration` - Duration in milliseconds
- `hs_call_from_number` - Caller phone number
- `hs_call_to_number` - Recipient phone number
- `hs_call_status` - BUSY, CALLING_CRM_USER, CANCELED, COMPLETED, etc.
- `hs_call_direction` - INBOUND, OUTBOUND
- `hs_call_disposition` - Connected, No answer, Left voicemail, etc.

### Email Properties
- `hs_email_subject` - Email subject line
- `hs_email_text` - Email body content
- `hs_email_direction` - EMAIL, INCOMING_EMAIL
- `hs_email_status` - SENT, DELIVERED, OPENED, CLICKED
- `hs_email_html` - HTML email content
- `hs_email_tracker_key` - Unique tracking identifier

### Meeting Properties
- `hs_meeting_title` - Meeting title/subject
- `hs_meeting_body` - Meeting description/notes
- `hs_meeting_start_time` - Start time (ISO 8601)
- `hs_meeting_end_time` - End time (ISO 8601)
- `hs_meeting_location` - Meeting location/URL
- `hs_meeting_outcome` - Scheduled, Completed, Rescheduled, No Show

### Task Properties
- `hs_task_subject` - Task title
- `hs_task_body` - Task description
- `hs_task_status` - NOT_STARTED, IN_PROGRESS, COMPLETED, WAITING, DEFERRED
- `hs_task_priority` - LOW, MEDIUM, HIGH
- `hs_task_type` - TODO, CALL, EMAIL
- `hs_task_completion_date` - Due date (ISO 8601)

### Note Properties
- `hs_note_body` - Note content
- `hs_attachment_ids` - Attached file IDs

## Activity Analytics

### Call Volume by Rep
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/calls/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "hs_createdate",
      "operator": "GTE",
      "value": "'$(date -u -d '30 days ago' '+%Y-%m-%d')'"
    }],
    "properties": ["hubspot_owner_id", "hs_call_disposition", "hs_createdate"]
  }'
```

### Email Response Rates
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/emails/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "hs_email_status",
      "operator": "IN",
      "values": ["OPENED", "CLICKED", "REPLIED"]
    }],
    "properties": ["hs_email_subject", "hs_email_status", "hs_createdate"]
  }'
```

### Task Completion Rates
```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/tasks/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": ["hs_task_subject", "hs_task_status", "hs_task_completion_date", "hubspot_owner_id"]
  }'
```

## Automation with Engagements

### Auto-create Follow-up Task After Call
Create workflow in HubSpot UI:
1. Trigger: Call created with disposition "Connected"
2. Action: Create task "Send follow-up email"
3. Delay: 1 hour
4. Assign to call owner

### Meeting No-Show Handling
1. Trigger: Meeting outcome = "No Show"
2. Action: Create task "Reschedule meeting"
3. Action: Send automated email

### Email Tracking Workflows
1. Trigger: Email status = "Opened"
2. Action: Add contact to "Engaged prospects" list
3. Action: Create task for salesperson "Follow up on email"

## HubSpot UI Tips

### Activity Timeline
- View all activities on contact/company/deal records
- Filter by activity type (calls, emails, meetings, etc.)
- Click activities to view/edit details

### Logging Activities
- Use "Log call" button in contact records
- Email tracking automatically logs sent emails
- Meeting links auto-sync with calendar

### Task Management
- Use Tasks view for personal task list
- Set up task queues for team workflows
- Configure task templates for common activities

### Activity Templates
- Create call script templates
- Set up email templates for common scenarios
- Use meeting templates for consistent agendas

### Reporting on Activities
- Use Activity dashboard in Reports
- Track call volume, email opens, meeting rates
- Monitor team activity performance

### references/import-export.md

# HubSpot Import & Export Operations

Bulk data migration, CSV imports, and large-scale data operations.

## CSV Import via UI

### Basic Import Process
1. **Contacts → Import**
2. Upload CSV file
3. Map columns to HubSpot properties
4. Review and start import
5. Monitor import status

### Import Best Practices
- **Email column required** for contacts
- **Domain column recommended** for companies  
- Use internal property names in headers
- Format dates as `YYYY-MM-DD` or `MM/DD/YYYY`
- Keep files under 100MB
- Limit to 1,000,000 records per import

## API-Based Bulk Import

### Batch Create (Recommended)
```bash
# Import up to 100 contacts at once
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/batch/create" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "properties": {
          "email": "john@company.com",
          "firstname": "John",
          "lastname": "Doe",
          "company": "Example Corp",
          "jobtitle": "VP Sales"
        }
      },
      {
        "properties": {
          "email": "jane@company.com",
          "firstname": "Jane", 
          "lastname": "Smith",
          "company": "Example Corp",
          "jobtitle": "Marketing Director"
        }
      }
    ]
  }'
```

### Batch Create with Error Handling
```bash
#!/bin/bash
batch_create_contacts() {
    local input_file="$1"
    local batch_size=100
    local batch_num=0
    local success_count=0
    local error_count=0
    
    # Read CSV and process in batches
    tail -n +2 "$input_file" | while IFS=',' read -r email firstname lastname company jobtitle; do
        batch_data+=("{
            \"properties\": {
                \"email\": \"$email\",
                \"firstname\": \"$firstname\", 
                \"lastname\": \"$lastname\",
                \"company\": \"$company\",
                \"jobtitle\": \"$jobtitle\"
            }
        }")
        
        # Process batch when full
        if [ ${#batch_data[@]} -eq $batch_size ]; then
            process_batch
            batch_data=()
            batch_num=$((batch_num + 1))
            
            # Rate limiting pause
            sleep 1
        fi
    done
    
    # Process remaining records
    [ ${#batch_data[@]} -gt 0 ] && process_batch
    
    echo "Import complete: $success_count successful, $error_count errors"
}

process_batch() {
    local json_array=$(printf "%s," "${batch_data[@]}")
    json_array="[${json_array%,}]"
    
    response=$(curl -s -X POST "https://api.hubapi.com/crm/v3/objects/contacts/batch/create" \
        -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        -H "Content-Type: application/json" \
        -d "{\"inputs\": $json_array}")
    
    # Check for errors
    if echo "$response" | jq -e '.status == "error"' >/dev/null; then
        echo "Batch $batch_num failed: $(echo "$response" | jq -r '.message')"
        error_count=$((error_count + batch_size))
    else
        local created=$(echo "$response" | jq -r '.results | length')
        success_count=$((success_count + created))
        echo "Batch $batch_num: Created $created records"
    fi
}
```

## Advanced Import Patterns

### CSV to JSON Converter
```bash
#!/bin/bash
csv_to_hubspot_json() {
    local csv_file="$1"
    local object_type="$2"  # contacts, companies, deals
    
    # Read header
    local header=$(head -n 1 "$csv_file")
    IFS=',' read -ra HEADERS <<< "$header"
    
    echo "["
    
    local first=true
    tail -n +2 "$csv_file" | while IFS=',' read -ra VALUES; do
        [ "$first" = true ] && first=false || echo ","
        
        echo "  {"
        echo "    \"properties\": {"
        
        local prop_first=true
        for i in "${!HEADERS[@]}"; do
            [ "$prop_first" = true ] && prop_first=false || echo ","
            echo -n "      \"${HEADERS[i]}\": \"${VALUES[i]}\""
        done
        
        echo ""
        echo "    }"
        echo -n "  }"
    done
    
    echo ""
    echo "]"
}

# Usage
csv_to_hubspot_json contacts.csv contacts > contacts.json
```

### Import with Associations
```bash
# Import deals with company associations
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/batch/create" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      {
        "properties": {
          "dealname": "Q4 Enterprise Deal",
          "amount": "100000",
          "dealstage": "qualifiedtobuy"
        },
        "associations": [
          {
            "to": {"id": "COMPANY_ID"},
            "types": [{"associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 5}]
          }
        ]
      }
    ]
  }'
```

### Upsert Logic (Update or Create)
```bash
#!/bin/bash
upsert_contact() {
    local email="$1"
    local firstname="$2"
    local lastname="$3"
    
    # Try to find existing contact
    existing=$(curl -s -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
        -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        -H "Content-Type: application/json" \
        -d "{
            \"filters\": [{
                \"propertyName\": \"email\",
                \"operator\": \"EQ\", 
                \"value\": \"$email\"
            }],
            \"limit\": 1
        }")
    
    local contact_id=$(echo "$existing" | jq -r '.results[0].id // empty')
    
    if [ -n "$contact_id" ]; then
        # Update existing
        echo "Updating existing contact: $contact_id"
        curl -X PATCH "https://api.hubapi.com/crm/v3/objects/contacts/$contact_id" \
            -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
            -H "Content-Type: application/json" \
            -d "{
                \"properties\": {
                    \"firstname\": \"$firstname\",
                    \"lastname\": \"$lastname\"
                }
            }"
    else
        # Create new
        echo "Creating new contact"
        curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts" \
            -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
            -H "Content-Type: application/json" \
            -d "{
                \"properties\": {
                    \"email\": \"$email\",
                    \"firstname\": \"$firstname\",
                    \"lastname\": \"$lastname\"
                }
            }"
    fi
}
```

## Data Export

### Export All Contacts
```bash
#!/bin/bash
export_all_contacts() {
    local output_file="contacts_export.csv"
    local after=""
    local limit=100
    
    # CSV header
    echo "id,email,firstname,lastname,phone,company,createdate" > "$output_file"
    
    while true; do
        local url="https://api.hubapi.com/crm/v3/objects/contacts"
        url="$url?properties=email,firstname,lastname,phone,company,createdate&limit=$limit"
        [ -n "$after" ] && url="$url&after=$after"
        
        echo "Fetching batch (after: $after)" >&2
        
        response=$(curl -s -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" "$url")
        
        # Convert to CSV
        echo "$response" | jq -r '.results[] | 
            [.id, .properties.email, .properties.firstname, .properties.lastname, 
             .properties.phone, .properties.company, .properties.createdate] | 
            @csv' >> "$output_file"
        
        # Get next page
        after=$(echo "$response" | jq -r '.paging.next.after // empty')
        [ -z "$after" ] && break
        
        sleep 0.1  # Rate limiting
    done
    
    echo "Export complete: $(wc -l < "$output_file") records in $output_file"
}
```

### Export with Search Filters
```bash
#!/bin/bash
export_filtered_contacts() {
    local filter_json="$1"
    local output_file="$2"
    local after=""
    local limit=100
    
    echo "id,email,firstname,lastname,createdate" > "$output_file"
    
    while true; do
        local search_query="{
            \"filters\": $filter_json,
            \"properties\": [\"email\", \"firstname\", \"lastname\", \"createdate\"],
            \"limit\": $limit"
        
        [ -n "$after" ] && search_query="$search_query, \"after\": \"$after\""
        search_query="$search_query }"
        
        response=$(curl -s -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
            -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
            -H "Content-Type: application/json" \
            -d "$search_query")
        
        echo "$response" | jq -r '.results[] | 
            [.id, .properties.email, .properties.firstname, .properties.lastname, .properties.createdate] | 
            @csv' >> "$output_file"
        
        after=$(echo "$response" | jq -r '.paging.next.after // empty')
        [ -z "$after" ] && break
        
        sleep 0.25  # Search API rate limit
    done
}

# Usage: Export recent leads
export_filtered_contacts '[{
    "propertyName": "lifecyclestage",
    "operator": "EQ",
    "value": "lead"
}, {
    "propertyName": "createdate",
    "operator": "GTE", 
    "value": "2024-01-01"
}]' "recent_leads.csv"
```

## Data Validation

### Pre-Import Validation
```bash
#!/bin/bash
validate_csv() {
    local csv_file="$1"
    local required_columns=("email" "firstname" "lastname")
    local errors=0
    
    echo "Validating CSV file: $csv_file"
    
    # Check file exists
    [ ! -f "$csv_file" ] && { echo "File not found"; return 1; }
    
    # Check headers
    local header=$(head -n 1 "$csv_file")
    for col in "${required_columns[@]}"; do
        if ! echo "$header" | grep -q "$col"; then
            echo "ERROR: Missing required column: $col"
            errors=$((errors + 1))
        fi
    done
    
    # Check for empty emails
    local empty_emails=$(tail -n +2 "$csv_file" | cut -d',' -f1 | grep -c "^$")
    [ "$empty_emails" -gt 0 ] && {
        echo "ERROR: $empty_emails rows have empty email addresses"
        errors=$((errors + 1))
    }
    
    # Check email format
    local invalid_emails=$(tail -n +2 "$csv_file" | cut -d',' -f1 | grep -v "@" | wc -l)
    [ "$invalid_emails" -gt 0 ] && {
        echo "ERROR: $invalid_emails rows have invalid email format"
        errors=$((errors + 1))
    }
    
    if [ $errors -eq 0 ]; then
        echo "✅ CSV validation passed"
        return 0
    else
        echo "❌ CSV validation failed with $errors errors"
        return 1
    fi
}
```

### Duplicate Detection Before Import
```bash
#!/bin/bash
check_duplicates_before_import() {
    local csv_file="$1"
    
    echo "Checking for existing records..."
    
    tail -n +2 "$csv_file" | while IFS=',' read -r email firstname lastname; do
        existing=$(curl -s -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
            -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
            -H "Content-Type: application/json" \
            -d "{
                \"filters\": [{
                    \"propertyName\": \"email\",
                    \"operator\": \"EQ\",
                    \"value\": \"$email\"
                }],
                \"limit\": 1
            }")
        
        local contact_id=$(echo "$existing" | jq -r '.results[0].id // empty')
        
        if [ -n "$contact_id" ]; then
            echo "DUPLICATE: $email already exists (ID: $contact_id)"
        fi
        
        sleep 0.25  # Search API rate limit
    done
}
```

## Migration Workflows

### Full CRM Migration
```bash
#!/bin/bash
migrate_crm_data() {
    local source_dir="$1"
    
    echo "Starting CRM migration from $source_dir"
    
    # 1. Import companies first (for associations)
    if [ -f "$source_dir/companies.csv" ]; then
        echo "Importing companies..."
        ./scripts/bulk-import.sh companies "$source_dir/companies.csv"
    fi
    
    # 2. Import contacts (with company associations)
    if [ -f "$source_dir/contacts.csv" ]; then
        echo "Importing contacts..."
        ./scripts/bulk-import.sh contacts "$source_dir/contacts.csv"
    fi
    
    # 3. Import deals (with contact/company associations)
    if [ -f "$source_dir/deals.csv" ]; then
        echo "Importing deals..."
        ./scripts/bulk-import.sh deals "$source_dir/deals.csv"
    fi
    
    # 4. Import tickets
    if [ -f "$source_dir/tickets.csv" ]; then
        echo "Importing tickets..."
        ./scripts/bulk-import.sh tickets "$source_dir/tickets.csv"
    fi
    
    echo "Migration complete"
}
```

### Data Backup Export
```bash
#!/bin/bash
backup_hubspot_data() {
    local backup_dir="hubspot_backup_$(date +%Y%m%d)"
    mkdir -p "$backup_dir"
    
    echo "Creating HubSpot data backup in $backup_dir"
    
    # Export all object types
    for object_type in contacts companies deals tickets; do
        echo "Exporting $object_type..."
        ./scripts/bulk-export.sh "$object_type" "$backup_dir/${object_type}.csv"
    done
    
    # Export custom objects
    # TODO: Add custom object export logic
    
    echo "Backup complete in $backup_dir"
}
```

## Common Import Issues

### Email Duplicate Handling
HubSpot prevents duplicate emails. Handle with:
```bash
# Option 1: Skip duplicates
if curl returns 409; then continue; fi

# Option 2: Update existing  
if duplicate_found; then 
    update_existing_contact
else
    create_new_contact
fi
```

### Date Format Issues
```bash
# Convert various date formats to ISO 8601
normalize_date() {
    local input_date="$1"
    
    # Try different formats
    if date -d "$input_date" "+%Y-%m-%d" 2>/dev/null; then
        return 0
    elif date -d "$(echo "$input_date" | sed 's|/|-|g')" "+%Y-%m-%d" 2>/dev/null; then
        return 0
    else
        echo "Invalid date: $input_date" >&2
        return 1
    fi
}
```

### Property Mapping
```bash
# Map external field names to HubSpot properties
map_property() {
    local external_field="$1"
    
    case "$external_field" in
        "First Name") echo "firstname" ;;
        "Last Name") echo "lastname" ;;
        "Email Address") echo "email" ;;
        "Phone Number") echo "phone" ;;
        "Company Name") echo "company" ;;
        *) echo "$external_field" | tr '[:upper:]' '[:lower:]' | sed 's/ /_/g' ;;
    esac
}
```

## HubSpot UI Tips

### Import Monitor
1. **Data Management → Import**
2. View import history and status
3. Download error reports
4. Re-import failed records

### Export Options
1. **Contacts/Companies/Deals → Actions → Export**
2. Choose All records or Current view
3. Select properties to include
4. Monitor export progress in notifications

### Import Templates
1. Use HubSpot's CSV templates
2. Download sample files from import wizard
3. Keep property names consistent
4. Test with small batches first

### references/knowledge-base-tips.md

# HubSpot Knowledge Base Tips

Common admin tasks, UI navigation, and troubleshooting guidance.

## Account & Portal Setup

### Initial Portal Configuration
1. **Settings → Account Defaults**
   - Set company currency and timezone
   - Configure date formats
   - Set default user permissions

2. **User Management**
   - Settings → Users & Teams
   - Create teams for sales, marketing, service
   - Set up user roles and permissions
   - Configure two-factor authentication

3. **Domain Setup**
   - Settings → Domains & URLs
   - Connect your website domain
   - Set up tracking domain for emails
   - Configure meeting links domain

## CRM Setup & Configuration

### Contact & Company Properties
1. **Creating Custom Properties**
   - Settings → Properties → Contacts
   - Choose appropriate field type (text, dropdown, number, etc.)
   - Group related properties together
   - Set display order and permissions

2. **Property Dependencies**
   - Use dependent fields for conditional logic
   - Example: Show "Budget Range" only if "Qualified" = Yes
   - Settings → Properties → [Object] → Create dependent property

3. **Required Fields**
   - Make critical fields required during record creation
   - Configure validation rules for data quality
   - Set up default values where applicable

### Deal Pipelines & Stages
1. **Pipeline Configuration**
   - Settings → Objects → Deals → Pipelines
   - Customize stages to match your sales process
   - Set probability percentages for each stage
   - Configure automation between stages

2. **Deal Stage Requirements**
   - Set required properties for stage advancement
   - Example: Require "Budget" before moving to "Proposal"
   - Use workflows to enforce business rules

3. **Multiple Pipelines**
   - Create separate pipelines for different product lines
   - Example: Enterprise Sales vs SMB Sales
   - Different stages and requirements per pipeline

## Lead Management & Scoring

### Lead Scoring Setup
1. **Positive Scoring Rules**
   - Settings → Lead Scoring
   - +10 points for email open
   - +20 points for form submission
   - +50 points for demo request
   - Company size and industry scoring

2. **Negative Scoring Rules**
   - -10 points for unsubscribe
   - -5 points for email bounce
   - Job title exclusions (student, personal email)

3. **Lead Qualification Process**
   - Set MQL threshold (e.g., 50 points)
   - Create workflows to assign qualified leads
   - Notify sales team of hot leads

### Lead Source Tracking
1. **UTM Parameter Setup**
   - Use consistent UTM naming conventions
   - Track campaigns across all channels
   - Set up HubSpot tracking URLs

2. **Form Source Attribution**
   - Enable automatic lead source capture
   - Set up hidden fields for campaign tracking
   - Use smart content for source-specific messaging

## Email Marketing & Automation

### Email Template Best Practices
1. **Template Design**
   - Use mobile-responsive templates
   - Include your logo and branding
   - Keep subject lines under 50 characters
   - Add clear call-to-action buttons

2. **Personalization**
   - Use contact property tokens: `Hi {{ contact.firstname }}`
   - Segment lists for targeted messaging
   - A/B test subject lines and content

3. **Compliance Setup**
   - Add unsubscribe links to all emails
   - Include company address in footer
   - Set up subscription preferences page
   - Configure GDPR compliance settings

### Workflow Automation
1. **Welcome Series**
   - Trigger: Contact subscribes to newsletter
   - Action: Send welcome email immediately
   - Delay: 3 days, send educational content
   - Delay: 1 week, send product overview

2. **Lead Nurturing**
   - Trigger: Contact downloads whitepaper
   - Action: Add to nurture list
   - Action: Assign lead score +20
   - Delay: 2 days, send follow-up email

3. **Sales Notifications**
   - Trigger: Deal moves to "Decision Maker Bought In"
   - Action: Create task for sales rep
   - Action: Send internal notification
   - Action: Update deal properties

## Sales Process Optimization

### Activity Logging
1. **Call Logging**
   - Use HubSpot mobile app for call logging
   - Set up call dispositions (Connected, No Answer, etc.)
   - Track call duration and outcomes
   - Associate calls with deals and contacts

2. **Email Integration**
   - Connect Gmail/Outlook for email tracking
   - Use HubSpot Sales Chrome extension
   - Track email opens and clicks
   - Set up email templates for common responses

3. **Meeting Scheduling**
   - Set up meeting links for easy scheduling
   - Configure buffer times between meetings
   - Add meeting types (demo, discovery, close)
   - Enable automatic meeting reminders

### Sales Reporting
1. **Activity Dashboard**
   - Track calls, emails, meetings per rep
   - Monitor response times
   - Measure activity-to-opportunity conversion
   - Set up weekly activity goals

2. **Pipeline Reports**
   - Deal velocity by stage
   - Conversion rates between stages
   - Average deal size trends
   - Win/loss analysis by rep

## Customer Service Setup

### Ticket Management
1. **Ticket Pipelines**
   - Settings → Objects → Tickets → Pipelines
   - Stages: New → In Progress → Waiting on Customer → Closed
   - Set up SLA requirements per priority level
   - Configure auto-assignment rules

2. **Knowledge Base**
   - Service → Knowledge Base
   - Create article categories by topic
   - Use SEO-friendly URLs
   - Set up internal vs external articles
   - Enable customer portal access

3. **Customer Feedback**
   - Set up CSAT surveys after ticket closure
   - Create NPS campaigns for customers
   - Use feedback to improve service processes
   - Track customer satisfaction trends

### Live Chat & Chatbots
1. **Chat Widget Setup**
   - Conversations → Chatflows
   - Customize appearance and behavior
   - Set availability hours and routing
   - Create canned responses for common questions

2. **Chatbot Configuration**
   - Build qualification chatbots
   - Route visitors to appropriate teams
   - Capture lead information
   - Integrate with meeting scheduler

## Data Management & Hygiene

### Import Best Practices
1. **Data Preparation**
   - Clean data before importing
   - Use HubSpot's CSV template
   - Map external fields to HubSpot properties
   - Test with small batch first

2. **Duplicate Prevention**
   - Use email as unique identifier for contacts
   - Use domain for company deduplication
   - Review duplicate suggestions before import
   - Set up automated duplicate alerts

3. **Data Validation**
   - Set up property validation rules
   - Use dropdown fields where possible
   - Require key fields for data completeness
   - Regular data audits and cleanup

### List Management
1. **Smart Lists vs Static Lists**
   - Use smart lists for dynamic segmentation
   - Static lists for one-time campaigns
   - Combine lists with AND/OR logic
   - Regular list hygiene and updates

2. **Segmentation Strategy**
   - Segment by lifecycle stage
   - Industry and company size segments
   - Behavioral segments (engagement level)
   - Geographic segmentation

## Integration & API Management

### Common Integrations
1. **Salesforce Sync**
   - App Marketplace → Salesforce Integration
   - Choose sync direction and objects
   - Map fields between systems
   - Set up conflict resolution rules

2. **Gmail/Outlook Integration**
   - Connect email for tracking and logging
   - Use HubSpot Sales browser extension
   - Sync calendar for meeting scheduling
   - Enable automatic contact creation

3. **Social Media Integration**
   - Connect LinkedIn for social selling
   - Facebook/Instagram for lead ads
   - Twitter for social monitoring
   - Set up social media reporting

### API & Developer Tools
1. **Private App Setup**
   - Settings → Integrations → Private Apps
   - Select required scopes
   - Generate access token
   - Test API connection

2. **Webhook Configuration**
   - Settings → Integrations → Webhooks
   - Choose events to track
   - Set up endpoint URL
   - Test webhook delivery

## Mobile App Usage

### HubSpot Mobile Features
1. **Contact Management**
   - View and edit contact records
   - Log calls and meetings on the go
   - Take photos and add to records
   - Use voice-to-text for notes

2. **Deal Management**
   - Update deal stages from mobile
   - View pipeline on the go
   - Get notifications for deal changes
   - Quick deal creation

3. **Task Management**
   - View daily task list
   - Create and complete tasks
   - Set reminders and due dates
   - Voice memos for follow-ups

## Troubleshooting Common Issues

### Email Deliverability
1. **Low Open Rates**
   - Check sender reputation
   - Review subject line length
   - Verify email authentication (SPF, DKIM)
   - Clean list of inactive contacts

2. **High Bounce Rates**
   - Remove hard bounces immediately
   - Validate email addresses before sending
   - Use double opt-in for subscriptions
   - Monitor bounce rate trends

3. **Spam Complaints**
   - Review email content for spam triggers
   - Ensure clear unsubscribe process
   - Segment lists for relevant content
   - Check complaint rates by source

### Data Sync Issues
1. **Integration Sync Failures**
   - Check API rate limits
   - Verify authentication tokens
   - Review field mapping conflicts
   - Check for required field errors

2. **Duplicate Records**
   - Use HubSpot's duplicate detection
   - Set up automatic merge rules
   - Regular data audits
   - Train team on data entry standards

3. **Missing Data**
   - Check import logs for errors
   - Verify field mapping
   - Review user permissions
   - Check for hidden/deleted records

### Performance Issues
1. **Slow Loading**
   - Clear browser cache
   - Check internet connection
   - Review browser extensions
   - Try incognito mode

2. **Feature Not Working**
   - Check user permissions
   - Verify feature is enabled
   - Review browser compatibility
   - Contact HubSpot support

## Getting Help & Support

### HubSpot Resources
1. **Knowledge Base**
   - knowledge.hubspot.com
   - Video tutorials and guides
   - Step-by-step instructions
   - Best practice articles

2. **Community**
   - community.hubspot.com
   - Ask questions to other users
   - Share experiences and tips
   - Get advice from experts

3. **Academy**
   - academy.hubspot.com
   - Free certification courses
   - Product training videos
   - Sales and marketing education

4. **Support Channels**
   - In-app chat support
   - Email support tickets
   - Phone support (paid plans)
   - Premium support options

### Training & Onboarding
1. **New User Training**
   - Complete HubSpot Academy courses
   - Set up practice portal
   - Join user onboarding sessions
   - Review documentation

2. **Team Training**
   - Schedule group training sessions
   - Create internal documentation
   - Set up test environments
   - Regular skill updates

3. **Advanced Features**
   - Custom object training
   - Workflow automation
   - API integration basics
   - Reporting and analytics

### references/properties.md

# HubSpot Properties API

Create and manage custom properties, field groups, and calculated fields.

## Core Operations

### Get All Properties for Object
```bash
# Contacts
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/properties/contacts"

# Companies
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/properties/companies"

# Deals
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/properties/deals"
```

### Get Specific Property
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/properties/contacts/favorite_color"
```

## Create Properties

### Single Line Text Property
```bash
curl -X POST "https://api.hubapi.com/crm/v3/properties/contacts" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "favorite_color",
    "label": "Favorite Color",
    "type": "string",
    "fieldType": "text",
    "description": "Contact'\''s favorite color for personalization",
    "groupName": "contactinformation",
    "options": [],
    "displayOrder": 6,
    "hasUniqueValue": false,
    "hidden": false,
    "formField": true
  }'
```

### Number Property
```bash
curl -X POST "https://api.hubapi.com/crm/v3/properties/deals" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "expected_roi",
    "label": "Expected ROI (%)",
    "type": "number",
    "fieldType": "number",
    "description": "Expected return on investment percentage",
    "groupName": "dealinformation",
    "options": [],
    "displayOrder": 10
  }'
```

### Dropdown/Select Property
```bash
curl -X POST "https://api.hubapi.com/crm/v3/properties/contacts" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "lead_source_detail",
    "label": "Lead Source Detail",
    "type": "enumeration",
    "fieldType": "select",
    "description": "Detailed source of how this lead was generated",
    "groupName": "contactinformation",
    "options": [
      {"label": "Google Ads", "value": "google_ads", "displayOrder": 1},
      {"label": "LinkedIn", "value": "linkedin", "displayOrder": 2},
      {"label": "Content Download", "value": "content_download", "displayOrder": 3},
      {"label": "Webinar", "value": "webinar", "displayOrder": 4},
      {"label": "Referral", "value": "referral", "displayOrder": 5}
    ]
  }'
```

### Multi-Checkbox Property
```bash
curl -X POST "https://api.hubapi.com/crm/v3/properties/companies" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "interested_products",
    "label": "Interested Products",
    "type": "enumeration",
    "fieldType": "checkbox",
    "description": "Products the company has expressed interest in",
    "groupName": "companyinformation",
    "options": [
      {"label": "CRM Platform", "value": "crm", "displayOrder": 1},
      {"label": "Marketing Hub", "value": "marketing", "displayOrder": 2},
      {"label": "Sales Hub", "value": "sales", "displayOrder": 3},
      {"label": "Service Hub", "value": "service", "displayOrder": 4}
    ]
  }'
```

### Date Property
```bash
curl -X POST "https://api.hubapi.com/crm/v3/properties/deals" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "contract_start_date",
    "label": "Contract Start Date", 
    "type": "date",
    "fieldType": "date",
    "description": "When the contract becomes effective",
    "groupName": "dealinformation"
  }'
```

### Multi-line Text Property
```bash
curl -X POST "https://api.hubapi.com/crm/v3/properties/tickets" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "technical_details",
    "label": "Technical Details",
    "type": "string",
    "fieldType": "textarea",
    "description": "Detailed technical information about the issue",
    "groupName": "ticket_information"
  }'
```

## Update Properties

### Update Property Details
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/properties/contacts/favorite_color" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "label": "Preferred Color",
    "description": "Contact'\''s preferred color for marketing personalization"
  }'
```

### Update Dropdown Options
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/properties/contacts/lead_source_detail" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "options": [
      {"label": "Google Ads", "value": "google_ads", "displayOrder": 1},
      {"label": "LinkedIn", "value": "linkedin", "displayOrder": 2},
      {"label": "Content Download", "value": "content_download", "displayOrder": 3},
      {"label": "Webinar", "value": "webinar", "displayOrder": 4},
      {"label": "Referral", "value": "referral", "displayOrder": 5},
      {"label": "Trade Show", "value": "trade_show", "displayOrder": 6}
    ]
  }'
```

## Property Groups

### Create Property Group
```bash
curl -X POST "https://api.hubapi.com/crm/v3/properties/contacts/groups" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "marketing_qualified",
    "label": "Marketing Qualified Info",
    "displayOrder": 5
  }'
```

### Get All Property Groups
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/properties/contacts/groups"
```

### Update Property Group
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/properties/contacts/groups/marketing_qualified" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "label": "MQL Information",
    "displayOrder": 3
  }'
```

## Property Types Reference

### Field Types
- `text` - Single line text
- `textarea` - Multi-line text
- `number` - Numeric values
- `date` - Date picker
- `datetime` - Date and time
- `select` - Dropdown (single selection)
- `radio` - Radio buttons
- `checkbox` - Multi-select checkboxes
- `booleancheckbox` - Single checkbox (true/false)
- `file` - File upload
- `html` - Rich text editor

### Data Types
- `string` - Text values
- `number` - Numeric values
- `bool` - Boolean (true/false)
- `datetime` - Date/time values
- `enumeration` - Predefined options
- `json` - JSON objects

## Calculated Properties

### Create Score Property
```bash
curl -X POST "https://api.hubapi.com/crm/v3/properties/contacts" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "engagement_score",
    "label": "Engagement Score",
    "type": "number",
    "fieldType": "calculation_score",
    "description": "Calculated engagement score based on activities",
    "groupName": "contactinformation",
    "calculationFormula": "((email_opens * 2) + (page_views * 1) + (form_submissions * 5))"
  }'
```

### Rollup Property (Company → Contacts)
```bash
curl -X POST "https://api.hubapi.com/crm/v3/properties/companies" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "total_contact_revenue",
    "label": "Total Contact Revenue",
    "type": "number",
    "fieldType": "calculation_rollup",
    "description": "Sum of all associated contacts'\'' lifetime value",
    "groupName": "companyinformation",
    "calculationFormula": "SUM(associated_contact.total_revenue)"
  }'
```

## Common Property Patterns

### Lead Scoring Properties
```bash
# Demographic score
{
  "name": "demographic_score",
  "label": "Demographic Score",
  "type": "number",
  "description": "Score based on company size, industry, role"
}

# Behavioral score  
{
  "name": "behavioral_score", 
  "label": "Behavioral Score",
  "type": "number",
  "description": "Score based on website visits, email engagement, content downloads"
}

# Combined lead score
{
  "name": "total_lead_score",
  "label": "Total Lead Score", 
  "type": "number",
  "calculationFormula": "demographic_score + behavioral_score"
}
```

### Sales Process Properties
```bash
# Budget information
{
  "name": "budget_range",
  "label": "Budget Range",
  "type": "enumeration",
  "options": [
    {"label": "< $10K", "value": "under_10k"},
    {"label": "$10K - $50K", "value": "10k_50k"},
    {"label": "$50K - $100K", "value": "50k_100k"},
    {"label": "$100K+", "value": "over_100k"}
  ]
}

# Decision timeframe
{
  "name": "decision_timeframe",
  "label": "Decision Timeframe",
  "type": "enumeration", 
  "options": [
    {"label": "Immediate (< 30 days)", "value": "immediate"},
    {"label": "This quarter", "value": "this_quarter"},
    {"label": "Next quarter", "value": "next_quarter"},
    {"label": "No timeframe", "value": "no_timeframe"}
  ]
}
```

### Technical Properties
```bash
# Integration requirements
{
  "name": "required_integrations",
  "label": "Required Integrations",
  "type": "enumeration",
  "fieldType": "checkbox",
  "options": [
    {"label": "Salesforce", "value": "salesforce"},
    {"label": "Slack", "value": "slack"},
    {"label": "Zapier", "value": "zapier"},
    {"label": "API Access", "value": "api"}
  ]
}
```

## Property Validation

### Set Property as Required
```bash
curl -X PATCH "https://api.hubapi.com/crm/v3/properties/contacts/industry" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "hidden": false,
    "formField": true
  }'
```

### Unique Value Property
```bash
curl -X POST "https://api.hubapi.com/crm/v3/properties/contacts" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "customer_id",
    "label": "Customer ID",
    "type": "string",
    "fieldType": "text",
    "hasUniqueValue": true,
    "description": "Unique customer identifier from external system"
  }'
```

## Delete Properties

### Archive Property
```bash
curl -X DELETE "https://api.hubapi.com/crm/v3/properties/contacts/old_property" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

Note: Deleting properties removes all data. Use carefully!

## Property Usage Analytics

### Find Properties with No Data
```bash
# Search for contacts missing key properties
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "industry",
      "operator": "NOT_HAS_PROPERTY"
    }],
    "properties": ["firstname", "lastname", "email"],
    "limit": 100
  }'
```

### Property Value Distribution
```bash
# Get distribution of lead sources
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": ["hs_lead_status", "createdate"],
    "limit": 1000
  }'
```

## Best Practices

### Naming Conventions
- Use lowercase with underscores: `lead_source_detail`
- Be descriptive but concise
- Prefix custom properties: `custom_priority_level`
- Avoid spaces and special characters

### Property Organization
- Group related properties together
- Use meaningful group names
- Set logical display orders
- Keep groups under 15 properties

### Data Quality
- Set up validation rules
- Use predefined options when possible
- Document property meanings
- Regular data cleanup

### Performance
- Index frequently filtered properties
- Limit calculated properties
- Use appropriate field types
- Avoid too many checkbox options (>20)

## HubSpot UI Tips

### Creating Properties in UI
1. Settings → Properties
2. Select object type (Contacts, Companies, etc.)
3. Click "Create property"
4. Choose field type and configure options

### Property Management
- Use property groups for organization
- Set display order for logical flow
- Configure permissions by user role
- Use dependency rules for conditional fields

### Import with Custom Properties
1. Include custom property names as CSV headers
2. Use internal property names (not labels)
3. Format dates as YYYY-MM-DD
4. Use exact option values for dropdowns

### Property History
- View property change history on records
- Track who made changes and when
- Use for data quality auditing
- Set up change notifications

### references/rate-limits.md

# HubSpot Rate Limits & Best Practices

Understanding and handling HubSpot API rate limits effectively.

## Rate Limit Overview

### Private Apps
- **100 requests per 10 seconds** per app
- **Burst limit**: 150 requests (brief spikes allowed)
- **Daily limit**: 1,000,000 requests per day
- Limits reset on a sliding window

### OAuth Apps
- **100 requests per 10 seconds** per app
- **Burst limit**: 150 requests
- **Daily limit**: 1,000,000 requests per day
- Enterprise accounts may have higher limits

### Legacy API Keys
- **10 requests per second** per portal
- **Burst limit**: 100 requests per 10 seconds
- Lower limits than Private Apps

### Search API Limits
- **4 requests per second** (separate from main limits)
- **6 requests per second** for Enterprise accounts
- Applies to all `/search` endpoints

### Batch Operations
- **100 records maximum** per batch request
- Batch requests count as single API call
- More efficient than individual requests

## Rate Limit Headers

Every API response includes rate limit information:

```bash
curl -I -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/crm/v3/objects/contacts?limit=1"

# Response headers:
X-HubSpot-RateLimit-Daily: 1000000
X-HubSpot-RateLimit-Daily-Remaining: 999950
X-HubSpot-RateLimit-Interval-Milliseconds: 10000
X-HubSpot-RateLimit-Max: 100
X-HubSpot-RateLimit-Remaining: 99
X-HubSpot-RateLimit-Secondly: 10
X-HubSpot-RateLimit-Secondly-Remaining: 9
```

### Header Meanings
- `X-HubSpot-RateLimit-Max`: Requests per interval (usually 100)
- `X-HubSpot-RateLimit-Remaining`: Requests left in current interval
- `X-HubSpot-RateLimit-Interval-Milliseconds`: Interval duration (usually 10000ms)
- `X-HubSpot-RateLimit-Daily`: Daily request limit
- `X-HubSpot-RateLimit-Daily-Remaining`: Daily requests remaining

## Handle Rate Limit Errors

### 429 Response
When rate limited, API returns HTTP 429:

```json
{
  "status": "error",
  "message": "Rate limit exceeded",
  "correlationId": "abc-123-def"
}
```

### Retry Strategy
```bash
#!/bin/bash
make_api_request() {
    local url="$1"
    local max_retries=5
    local retry_count=0
    local backoff=1
    
    while [ $retry_count -lt $max_retries ]; do
        response=$(curl -s -w "%{http_code}" -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" "$url")
        http_code="${response: -3}"
        body="${response%???}"
        
        if [ "$http_code" = "200" ]; then
            echo "$body"
            return 0
        elif [ "$http_code" = "429" ]; then
            echo "Rate limited. Waiting ${backoff}s before retry $((retry_count + 1))/$max_retries" >&2
            sleep $backoff
            backoff=$((backoff * 2))  # Exponential backoff
            retry_count=$((retry_count + 1))
        else
            echo "HTTP $http_code: $body" >&2
            return 1
        fi
    done
    
    echo "Max retries exceeded" >&2
    return 1
}

# Usage
make_api_request "https://api.hubapi.com/crm/v3/objects/contacts"
```

## Rate Limit Monitoring

### Check Current Usage
```bash
check_rate_limits() {
    curl -I -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
      "https://api.hubapi.com/crm/v3/objects/contacts?limit=1" 2>/dev/null | \
    grep -E "X-HubSpot-RateLimit" | \
    while read -r line; do
        echo "$line"
    done
}

check_rate_limits
```

### Monitor Script
```bash
#!/bin/bash
monitor_rate_limits() {
    while true; do
        echo "=== Rate Limit Check $(date) ==="
        
        response_headers=$(curl -I -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
            "https://api.hubapi.com/crm/v3/objects/contacts?limit=1" 2>/dev/null)
        
        remaining=$(echo "$response_headers" | grep "X-HubSpot-RateLimit-Remaining" | cut -d' ' -f2 | tr -d '\r')
        max_requests=$(echo "$response_headers" | grep "X-HubSpot-RateLimit-Max" | cut -d' ' -f2 | tr -d '\r')
        daily_remaining=$(echo "$response_headers" | grep "X-HubSpot-RateLimit-Daily-Remaining" | cut -d' ' -f2 | tr -d '\r')
        
        echo "Interval: $remaining/$max_requests remaining"
        echo "Daily: $daily_remaining remaining"
        
        if [ "$remaining" -lt 10 ]; then
            echo "WARNING: Only $remaining requests remaining in current interval!"
        fi
        
        sleep 60  # Check every minute
    done
}
```

## Optimization Strategies

### 1. Batch Operations
Instead of individual requests:
```bash
# Bad: 100 individual requests
for id in {1..100}; do
    curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        "https://api.hubapi.com/crm/v3/objects/contacts/$id"
done

# Good: 1 batch request
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/batch/read" \
    -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
    -H "Content-Type: application/json" \
    -d '{
        "inputs": [{"id": "1"}, {"id": "2"}, {"id": "3"}],
        "properties": ["firstname", "lastname", "email"]
    }'
```

### 2. Efficient Pagination
```bash
paginate_all_contacts() {
    local after=""
    local limit=100
    local total_fetched=0
    
    while true; do
        local url="https://api.hubapi.com/crm/v3/objects/contacts?limit=$limit"
        [ -n "$after" ] && url="${url}&after=${after}"
        
        echo "Fetching batch starting after: $after" >&2
        
        response=$(make_api_request "$url")
        
        # Extract data
        echo "$response" | jq -r '.results[]'
        
        # Check for next page
        after=$(echo "$response" | jq -r '.paging.next.after // empty')
        batch_size=$(echo "$response" | jq -r '.results | length')
        total_fetched=$((total_fetched + batch_size))
        
        echo "Fetched $batch_size records (total: $total_fetched)" >&2
        
        [ -z "$after" ] && break
        
        # Small delay to prevent rapid requests
        sleep 0.1
    done
}
```

### 3. Property Selection
Request only needed properties:
```bash
# Bad: Fetches all properties
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
    "https://api.hubapi.com/crm/v3/objects/contacts"

# Good: Specific properties only  
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
    "https://api.hubapi.com/crm/v3/objects/contacts?properties=firstname,lastname,email"
```

### 4. Use Search API Carefully
Search API has lower limits (4 req/sec):
```bash
# Throttle search requests
search_with_throttle() {
    local query="$1"
    
    # Check if we made a search recently
    local last_search_file="/tmp/hubspot_last_search"
    local current_time=$(date +%s)
    
    if [ -f "$last_search_file" ]; then
        local last_search=$(cat "$last_search_file")
        local time_diff=$((current_time - last_search))
        
        # Ensure at least 0.25 seconds between search requests (4 req/sec = 1 req/0.25s)
        if [ $time_diff -lt 1 ]; then
            sleep $((1 - time_diff))
        fi
    fi
    
    echo "$current_time" > "$last_search_file"
    
    curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
        -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        -H "Content-Type: application/json" \
        -d "$query"
}
```

## Parallel Processing

### Safe Concurrent Requests
```bash
#!/bin/bash
process_contacts_parallel() {
    local contact_ids=("$@")
    local max_parallel=10  # Stay well under rate limits
    local pids=()
    
    for id in "${contact_ids[@]}"; do
        # Wait if we have too many background jobs
        while [ ${#pids[@]} -ge $max_parallel ]; do
            for i in "${!pids[@]}"; do
                if ! kill -0 "${pids[i]}" 2>/dev/null; then
                    unset "pids[i]"
                fi
            done
            pids=("${pids[@]}")  # Reindex array
            sleep 0.1
        done
        
        # Start background job
        {
            echo "Processing contact $id"
            make_api_request "https://api.hubapi.com/crm/v3/objects/contacts/$id"
        } &
        
        pids+=($!)
        
        # Small delay between starting jobs
        sleep 0.05
    done
    
    # Wait for all jobs to complete
    for pid in "${pids[@]}"; do
        wait "$pid"
    done
}
```

## Error Recovery Patterns

### Exponential Backoff Implementation
```bash
exponential_backoff() {
    local max_attempts=5
    local base_delay=1
    local max_delay=60
    local attempt=1
    
    while [ $attempt -le $max_attempts ]; do
        if "$@"; then
            return 0
        fi
        
        if [ $attempt -eq $max_attempts ]; then
            echo "Max attempts reached. Giving up." >&2
            return 1
        fi
        
        local delay=$((base_delay * (2 ** (attempt - 1))))
        [ $delay -gt $max_delay ] && delay=$max_delay
        
        echo "Attempt $attempt failed. Retrying in ${delay}s..." >&2
        sleep $delay
        
        attempt=$((attempt + 1))
    done
}

# Usage
exponential_backoff curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
    "https://api.hubapi.com/crm/v3/objects/contacts/12345"
```

## Performance Monitoring

### Request Timing
```bash
time_api_request() {
    local start_time=$(date +%s.%N)
    local response
    
    response=$(curl -s -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" "$1")
    local exit_code=$?
    
    local end_time=$(date +%s.%N)
    local duration=$(echo "$end_time - $start_time" | bc -l)
    
    echo "Request took: ${duration}s" >&2
    echo "$response"
    
    return $exit_code
}
```

### Daily Usage Tracking
```bash
track_daily_usage() {
    local usage_file="/tmp/hubspot_daily_usage_$(date +%Y-%m-%d)"
    local current_requests
    
    current_requests=$(curl -I -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        "https://api.hubapi.com/crm/v3/objects/contacts?limit=1" 2>/dev/null | \
        grep "X-HubSpot-RateLimit-Daily-Remaining" | \
        cut -d' ' -f2 | tr -d '\r')
    
    echo "$(date '+%H:%M:%S'): $current_requests requests remaining" >> "$usage_file"
}
```

## Best Practices Summary

### Do's
✅ Use batch operations when possible (max 100 records)  
✅ Implement exponential backoff for retries  
✅ Monitor rate limit headers  
✅ Request only needed properties  
✅ Use pagination efficiently  
✅ Cache responses when appropriate  
✅ Spread requests over time  

### Don'ts
❌ Make burst requests without checking limits  
❌ Ignore 429 errors  
❌ Request all properties when you only need a few  
❌ Use search API for simple gets  
❌ Exceed batch limits (>100 records)  
❌ Make parallel requests without throttling  
❌ Retry immediately after 429 errors  

### Emergency Throttling
If you hit rate limits repeatedly:
```bash
# Emergency brake - wait for full reset
emergency_throttle() {
    echo "Emergency throttling activated. Waiting 10 seconds for rate limit reset..."
    sleep 10
}
```

### Rate Limit-Aware Wrapper
```bash
hubspot_api() {
    local remaining
    
    # Check remaining requests
    remaining=$(curl -I -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        "https://api.hubapi.com/crm/v3/objects/contacts?limit=1" 2>/dev/null | \
        grep "X-HubSpot-RateLimit-Remaining" | \
        cut -d' ' -f2 | tr -d '\r')
    
    # If low on requests, wait
    if [ "${remaining:-0}" -lt 5 ]; then
        echo "Rate limit low ($remaining remaining). Waiting 10s..." >&2
        sleep 10
    fi
    
    # Make actual request with retry logic
    make_api_request "$@"
}
```

### references/search-filters.md

# HubSpot Search Operators & Filter Syntax

Complete guide to advanced searching and filtering across all CRM objects.

## Basic Search Structure

```bash
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {
        "propertyName": "email",
        "operator": "CONTAINS_TOKEN", 
        "value": "gmail"
      }
    ],
    "sorts": [{"propertyName": "createdate", "direction": "DESCENDING"}],
    "properties": ["firstname", "lastname", "email"],
    "limit": 100,
    "after": "12345"
  }'
```

## Search Operators

### Equality Operators

#### EQ (Equals)
```bash
# Exact match
{
  "propertyName": "lifecyclestage",
  "operator": "EQ",
  "value": "customer"
}

# Example: Find all customers
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "lifecyclestage",
      "operator": "EQ",
      "value": "customer"
    }]
  }'
```

#### NEQ (Not Equals)
```bash
# Exclude specific values
{
  "propertyName": "hs_lead_status", 
  "operator": "NEQ",
  "value": "unqualified"
}

# Example: All qualified leads
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "hs_lead_status",
      "operator": "NEQ", 
      "value": "unqualified"
    }]
  }'
```

### Comparison Operators

#### LT, LTE, GT, GTE (Numeric/Date Comparisons)
```bash
# Companies with > 100 employees
{
  "propertyName": "numberofemployees",
  "operator": "GT",
  "value": "100"
}

# Deals created in last 30 days
{
  "propertyName": "createdate",
  "operator": "GTE", 
  "value": "2024-01-15T00:00:00.000Z"
}

# High value deals (>$50K)
{
  "propertyName": "amount",
  "operator": "GTE",
  "value": "50000"
}
```

#### BETWEEN (Range)
```bash
# Revenue range
{
  "propertyName": "annualrevenue",
  "operator": "BETWEEN",
  "value": "1000000",
  "highValue": "10000000"  
}

# Date range
{
  "propertyName": "closedate",
  "operator": "BETWEEN",
  "value": "2024-01-01",
  "highValue": "2024-03-31"
}

# Example: Q1 closed deals
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "closedate",
      "operator": "BETWEEN", 
      "value": "2024-01-01",
      "highValue": "2024-03-31"
    }]
  }'
```

### Text Operators

#### CONTAINS_TOKEN (Word Search)
```bash
# Contains specific word (whole word match)
{
  "propertyName": "jobtitle",
  "operator": "CONTAINS_TOKEN",
  "value": "manager"
}

# Example: All managers
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "jobtitle",
      "operator": "CONTAINS_TOKEN",
      "value": "manager"  
    }]
  }'
```

#### NOT_CONTAINS_TOKEN
```bash
# Exclude specific words
{
  "propertyName": "company",
  "operator": "NOT_CONTAINS_TOKEN", 
  "value": "competitor"
}
```

### Existence Operators

#### HAS_PROPERTY (Field Has Value)
```bash
# Contacts with phone numbers
{
  "propertyName": "phone",
  "operator": "HAS_PROPERTY"
}

# Companies with revenue data
{
  "propertyName": "annualrevenue", 
  "operator": "HAS_PROPERTY"
}

# Example: Contacts with complete profiles
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {"propertyName": "phone", "operator": "HAS_PROPERTY"},
      {"propertyName": "jobtitle", "operator": "HAS_PROPERTY"},
      {"propertyName": "company", "operator": "HAS_PROPERTY"}
    ]
  }'
```

#### NOT_HAS_PROPERTY (Missing Data)
```bash
# Contacts missing email (rare, since email is usually required)
{
  "propertyName": "phone", 
  "operator": "NOT_HAS_PROPERTY"
}

# Example: Companies missing key data
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "industry",
      "operator": "NOT_HAS_PROPERTY"
    }],
    "properties": ["name", "domain"]
  }'
```

### List Operators

#### IN (Match Any Value)
```bash
# Multiple lifecycle stages
{
  "propertyName": "lifecyclestage",
  "operator": "IN",
  "values": ["lead", "marketingqualifiedlead", "salesqualifiedlead"]
}

# Multiple industries
{
  "propertyName": "industry",
  "operator": "IN",
  "values": ["Technology", "Software", "SaaS"]
}

# Example: Tech companies
curl -X POST "https://api.hubapi.com/crm/v3/objects/companies/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "industry",
      "operator": "IN",
      "values": ["Technology", "Software", "Computer Software", "Information Technology"]
    }]
  }'
```

#### NOT_IN (Exclude Values)
```bash
# Exclude lost/closed deals
{
  "propertyName": "dealstage",
  "operator": "NOT_IN",
  "values": ["closedwon", "closedlost"]
}

# Example: Open pipeline deals
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [{
      "propertyName": "dealstage", 
      "operator": "NOT_IN",
      "values": ["closedwon", "closedlost"]
    }],
    "properties": ["dealname", "amount", "dealstage", "closedate"]
  }'
```

## Advanced Filter Combinations

### AND Logic (Default)
Multiple filters are automatically AND'd together:
```bash
# Hot leads with phone numbers
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filters": [
      {
        "propertyName": "hs_lead_status",
        "operator": "EQ",
        "value": "open"
      },
      {
        "propertyName": "phone", 
        "operator": "HAS_PROPERTY"
      },
      {
        "propertyName": "createdate",
        "operator": "GTE",
        "value": "'$(date -u -d '7 days ago' '+%Y-%m-%d')'"
      }
    ]
  }'
```

### OR Logic with Filter Groups
```bash
# Contacts that are either customers OR have high lead score
{
  "filterGroups": [
    {
      "filters": [
        {
          "propertyName": "lifecyclestage",
          "operator": "EQ", 
          "value": "customer"
        }
      ]
    },
    {
      "filters": [
        {
          "propertyName": "hubspotscore",
          "operator": "GTE",
          "value": "80"
        }
      ]
    }
  ]
}
```

### Complex Mixed Logic
```bash
# (High value deals OR enterprise accounts) AND (created this month)
curl -X POST "https://api.hubapi.com/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "filterGroups": [
      {
        "filters": [
          {
            "propertyName": "amount",
            "operator": "GTE",
            "value": "100000"
          },
          {
            "propertyName": "createdate",
            "operator": "GTE", 
            "value": "'$(date -u -d '30 days ago' '+%Y-%m-%d')'"
          }
        ]
      },
      {
        "filters": [
          {
            "propertyName": "dealtype",
            "operator": "EQ",
            "value": "enterprise"  
          },
          {
            "propertyName": "createdate",
            "operator": "GTE",
            "value": "'$(date -u -d '30 days ago' '+%Y-%m-%d')'"
          }
        ]
      }
    ]
  }'
```

## Sorting Options

### Single Sort
```bash
{
  "sorts": [
    {
      "propertyName": "createdate",
      "direction": "DESCENDING"
    }
  ]
}
```

### Multiple Sorts (Priority Order)
```bash
{
  "sorts": [
    {
      "propertyName": "hs_lead_status", 
      "direction": "ASCENDING"
    },
    {
      "propertyName": "hubspotscore",
      "direction": "DESCENDING" 
    },
    {
      "propertyName": "createdate",
      "direction": "DESCENDING"
    }
  ]
}
```

## Pagination Best Practices

### Efficient Pagination
```bash
#!/bin/bash
search_all_contacts() {
    local after=""
    local limit=100
    local filters="$1"
    
    while true; do
        local query="{
            \"filters\": $filters,
            \"properties\": [\"firstname\", \"lastname\", \"email\"],
            \"limit\": $limit"
        
        [ -n "$after" ] && query="$query, \"after\": \"$after\""
        query="$query }"
        
        response=$(curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts/search" \
            -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
            -H "Content-Type: application/json" \
            -d "$query")
        
        # Process results
        echo "$response" | jq -r '.results[]'
        
        # Get next page token
        after=$(echo "$response" | jq -r '.paging.next.after // empty')
        
        [ -z "$after" ] && break
        
        # Rate limit pause
        sleep 0.1
    done
}

# Usage
search_all_contacts '[{"propertyName": "lifecyclestage", "operator": "EQ", "value": "lead"}]'
```

## Common Search Patterns

### Sales Qualified Leads
```bash
{
  "filters": [
    {
      "propertyName": "lifecyclestage",
      "operator": "EQ",
      "value": "salesqualifiedlead"
    },
    {
      "propertyName": "createdate", 
      "operator": "GTE",
      "value": "2024-01-01"
    }
  ],
  "sorts": [
    {
      "propertyName": "hubspotscore",
      "direction": "DESCENDING"
    }
  ]
}
```

### Stale Opportunities
```bash
{
  "filters": [
    {
      "propertyName": "dealstage",
      "operator": "NOT_IN",
      "values": ["closedwon", "closedlost"]
    },
    {
      "propertyName": "hs_lastmodifieddate",
      "operator": "LTE", 
      "value": "2024-01-01T00:00:00.000Z"
    }
  ]
}
```

### High-Value Prospects
```bash
{
  "filters": [
    {
      "propertyName": "lifecyclestage",
      "operator": "IN",
      "values": ["lead", "marketingqualifiedlead"]
    },
    {
      "propertyName": "annualrevenue",
      "operator": "GTE", 
      "value": "10000000"
    },
    {
      "propertyName": "numberofemployees",
      "operator": "GTE",
      "value": "1000"
    }
  ]
}
```

### Recently Engaged Contacts
```bash
{
  "filters": [
    {
      "propertyName": "notes_last_contacted",
      "operator": "GTE",
      "value": "2024-02-01T00:00:00.000Z"
    },
    {
      "propertyName": "hs_email_last_open_date", 
      "operator": "GTE",
      "value": "2024-02-01T00:00:00.000Z"
    }
  ]
}
```

## Property-Specific Tips

### Date Properties
- Use ISO 8601 format: `2024-01-15T00:00:00.000Z`
- For date-only: `2024-01-15` 
- HubSpot times are in UTC
- Use `GTE` for "on or after" date ranges

### Numeric Properties
- Values must be strings: `"50000"` not `50000`
- Use comparison operators for ranges
- Be aware of currency formatting

### Dropdown/Enum Properties
- Use exact internal values, not display labels
- Case-sensitive matching
- Use IN operator for multiple options

### Boolean Properties
- Values: `"true"` or `"false"` (strings)
- Use `HAS_PROPERTY` to check if set

## Performance Optimization

### Indexed Properties
These properties are optimized for searching:
- `createdate`, `lastmodifieddate`
- `email`, `domain`
- Standard HubSpot properties
- Custom properties with high cardinality

### Search Efficiency Tips
✅ Use specific filters rather than broad text searches  
✅ Filter by indexed properties when possible  
✅ Use BETWEEN for date ranges instead of multiple GT/LT  
✅ Limit results to what you need  
✅ Use batch operations after search  

❌ Avoid complex text searches on large datasets  
❌ Don't search without any filters  
❌ Avoid OR logic with many filter groups  

## Error Handling

### Common Search Errors
- **400**: Invalid property name or operator
- **429**: Rate limit exceeded (search API: 4 req/sec)
- **413**: Query too complex

### Validation
```bash
validate_search() {
    local property="$1"
    local operator="$2"
    local value="$3"
    
    # Check if property exists
    curl -s -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        "https://api.hubapi.com/crm/v3/properties/contacts/$property" | \
    jq -e '.name' >/dev/null || {
        echo "Property '$property' does not exist"
        return 1
    }
    
    echo "Property '$property' is valid"
}
```

### references/workflows.md

# HubSpot Workflows & Automation

Create powerful automated workflows for lead nurturing, sales processes, and customer success.

## Core Workflow Concepts

### Workflow Types
- **Contact-based**: Trigger on contact properties/actions
- **Company-based**: Trigger on company changes
- **Deal-based**: Trigger on deal progression
- **Ticket-based**: Trigger on support activities
- **Quote-based**: Trigger on quote status changes

### Enrollment Triggers
- **Property changes**: When field value changes
- **Form submissions**: When contact fills out form
- **List membership**: When added/removed from list
- **Page views**: When visits specific page
- **Email engagement**: Opens, clicks, bounces
- **Manual enrollment**: Sales rep manually adds

## Basic Workflow Operations

### Get All Workflows
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/automation/v3/workflows"
```

### Get Specific Workflow
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/automation/v3/workflows/12345"
```

### Create Simple Workflow
```bash
curl -X POST "https://api.hubapi.com/automation/v3/workflows" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Welcome New Subscribers",
    "type": "DRIP_DELAY",
    "enabled": true,
    "insertedAt": 0,
    "onlyExecOnBizDays": false,
    "enrollmentCriteria": [
      {
        "filterFamily": "PropertyValue",
        "withinTimeMode": "PAST",
        "property": "lifecyclestage",
        "type": "string",
        "operation": {
          "operator": "EQ",
          "operationType": "MULTISTRING",
          "values": ["subscriber"]
        }
      }
    ]
  }'
```

## Common Workflow Patterns

### Lead Nurturing Workflow
```bash
# Create lead nurturing workflow
curl -X POST "https://api.hubapi.com/automation/v3/workflows" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Lead Nurture - Content Download",
    "type": "DRIP_DELAY", 
    "enabled": true,
    "description": "Nurture leads who downloaded whitepaper",
    "enrollmentCriteria": [
      {
        "filterFamily": "FormSubmission",
        "operator": "EQ",
        "property": "form_submission",
        "value": "whitepaper-form-guid"
      }
    ],
    "actions": [
      {
        "type": "DELAY",
        "delayMillis": 86400000,
        "description": "Wait 1 day"
      },
      {
        "type": "SEND_EMAIL",
        "emailId": "email-template-id",
        "description": "Send follow-up email"
      },
      {
        "type": "SET_CONTACT_PROPERTY", 
        "property": "lead_status",
        "newValue": "nurtured",
        "description": "Mark as nurtured lead"
      }
    ]
  }'
```

### Deal Stage Automation
```bash
# Workflow for deal progression
curl -X POST "https://api.hubapi.com/automation/v3/workflows" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Deal Stage - Qualified to Buy",
    "type": "PROPERTY_CHANGE",
    "enabled": true,
    "objectType": "DEAL",
    "enrollmentCriteria": [
      {
        "filterFamily": "PropertyValue",
        "property": "dealstage", 
        "operator": "EQ",
        "value": "qualifiedtobuy"
      }
    ],
    "actions": [
      {
        "type": "CREATE_TASK",
        "taskType": "CALL",
        "subject": "Schedule product demo",
        "description": "Contact is qualified - schedule demo call",
        "dueDate": "1_DAY",
        "assignToOwner": true
      },
      {
        "type": "SEND_INTERNAL_EMAIL",
        "toEmailAddress": "sales-team@company.com",
        "subject": "New Qualified Deal: {{ deal.dealname }}",
        "emailBody": "Deal {{ deal.dealname }} worth ${{ deal.amount }} moved to qualified stage."
      }
    ]
  }'
```

### Customer Onboarding
```bash
# Customer success workflow
curl -X POST "https://api.hubapi.com/automation/v3/workflows" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Customer Onboarding Sequence",
    "type": "DRIP_DELAY",
    "enabled": true,
    "enrollmentCriteria": [
      {
        "filterFamily": "PropertyValue",
        "property": "lifecyclestage",
        "operator": "EQ", 
        "value": "customer"
      }
    ],
    "actions": [
      {
        "type": "SEND_EMAIL",
        "emailId": "welcome-email-template",
        "description": "Send welcome email immediately"
      },
      {
        "type": "DELAY",
        "delayMillis": 259200000,
        "description": "Wait 3 days"
      },
      {
        "type": "SEND_EMAIL", 
        "emailId": "getting-started-email",
        "description": "Send getting started guide"
      },
      {
        "type": "DELAY",
        "delayMillis": 604800000,
        "description": "Wait 1 week"
      },
      {
        "type": "CREATE_TASK",
        "taskType": "EMAIL",
        "subject": "Check in with new customer",
        "assignToOwner": true
      }
    ]
  }'
```

## Advanced Workflow Features

### Conditional Logic (If/Then Branches)
```bash
# Workflow with branching logic
curl -X POST "https://api.hubapi.com/automation/v3/workflows" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Lead Scoring with Branches",
    "type": "PROPERTY_CHANGE",
    "enabled": true,
    "enrollmentCriteria": [
      {
        "property": "hubspotscore",
        "operator": "GTE",
        "value": "50"
      }
    ],
    "actions": [
      {
        "type": "IF_THEN_BRANCH",
        "criteria": [
          {
            "property": "hubspotscore",
            "operator": "GTE", 
            "value": "80"
          }
        ],
        "yesActions": [
          {
            "type": "SET_CONTACT_PROPERTY",
            "property": "lifecyclestage",
            "newValue": "marketingqualifiedlead"
          },
          {
            "type": "ADD_TO_LIST",
            "listId": "hot-leads-list-id"
          }
        ],
        "noActions": [
          {
            "type": "SET_CONTACT_PROPERTY", 
            "property": "lead_status",
            "newValue": "warm"
          }
        ]
      }
    ]
  }'
```

### A/B Testing in Workflows
```bash
# A/B test email templates
curl -X POST "https://api.hubapi.com/automation/v3/workflows" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "A/B Test Welcome Email",
    "type": "DRIP_DELAY",
    "enabled": true,
    "enrollmentCriteria": [
      {
        "property": "lifecyclestage",
        "operator": "EQ",
        "value": "subscriber"
      }
    ],
    "actions": [
      {
        "type": "AB_TEST",
        "testName": "Welcome Email Test",
        "sampleSizeType": "PERCENTAGE",
        "sampleSize": 50,
        "winnerCriteria": "OPEN_RATE",
        "testDuration": 168,
        "variantA": {
          "type": "SEND_EMAIL",
          "emailId": "welcome-email-a"
        },
        "variantB": {
          "type": "SEND_EMAIL", 
          "emailId": "welcome-email-b"
        }
      }
    ]
  }'
```

## Workflow Management

### Enable/Disable Workflow
```bash
# Enable workflow
curl -X PUT "https://api.hubapi.com/automation/v3/workflows/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"enabled": true}'

# Disable workflow
curl -X PUT "https://api.hubapi.com/automation/v3/workflows/12345" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"enabled": false}'
```

### Manual Enrollment
```bash
# Manually enroll contact in workflow
curl -X POST "https://api.hubapi.com/automation/v3/workflows/12345/enrollments" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "enrollments": [
      {
        "objectId": "CONTACT_ID",
        "objectType": "CONTACT"
      }
    ]
  }'
```

### Unenroll Contact
```bash
# Remove contact from workflow
curl -X DELETE "https://api.hubapi.com/automation/v3/workflows/12345/enrollments/CONTACT_ID" \
  -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
```

## Workflow Actions Reference

### Email Actions
```bash
{
  "type": "SEND_EMAIL",
  "emailId": "template-id",
  "description": "Send marketing email"
}

{
  "type": "SEND_INTERNAL_EMAIL",
  "toEmailAddress": "team@company.com", 
  "subject": "Notification",
  "emailBody": "Custom email content"
}
```

### Property Updates
```bash
{
  "type": "SET_CONTACT_PROPERTY",
  "property": "lifecyclestage",
  "newValue": "customer"
}

{
  "type": "COPY_PROPERTY",
  "fromProperty": "company",
  "toProperty": "company_backup"
}

{
  "type": "CALCULATE_PROPERTY",
  "property": "total_score", 
  "operation": "SUM",
  "operands": ["demographic_score", "behavioral_score"]
}
```

### List Management
```bash
{
  "type": "ADD_TO_LIST",
  "listId": "static-list-id"
}

{
  "type": "REMOVE_FROM_LIST",
  "listId": "static-list-id" 
}
```

### Task Creation
```bash
{
  "type": "CREATE_TASK",
  "taskType": "CALL",
  "subject": "Follow up call needed",
  "description": "Contact showed high engagement",
  "dueDate": "2_DAYS",
  "assignToOwner": true,
  "priority": "HIGH"
}
```

### Integration Actions
```bash
{
  "type": "WEBHOOK",
  "url": "https://your-app.com/webhook",
  "method": "POST",
  "headers": {"Authorization": "Bearer token"},
  "body": "{\"contact_id\": \"{{ contact.id }}\"}"
}

{
  "type": "SALESFORCE_SYNC",
  "operation": "CREATE_LEAD",
  "mappings": {
    "FirstName": "{{ contact.firstname }}",
    "LastName": "{{ contact.lastname }}",
    "Email": "{{ contact.email }}"
  }
}
```

## Workflow Performance & Analytics

### Get Workflow Performance
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/automation/v3/workflows/12345/performance"
```

### Workflow Enrollment History
```bash
curl -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
  "https://api.hubapi.com/automation/v3/workflows/12345/enrollments?limit=100"
```

## Common Use Cases

### 1. Lead Qualification
**Trigger**: Form submission
**Actions**:
- Assign lead score +20
- Add to "New Leads" list  
- Create task for sales rep
- Send internal notification

### 2. Deal Pipeline Automation
**Trigger**: Deal stage change
**Actions**:
- Create follow-up tasks
- Send email templates
- Update deal properties
- Notify team members

### 3. Customer Success
**Trigger**: Deal closed-won
**Actions**:
- Change lifecycle stage to "customer"
- Send welcome email sequence
- Create onboarding tasks
- Add to customer list

### 4. Re-engagement Campaign
**Trigger**: No email engagement in 90 days
**Actions**:
- Send re-engagement email
- If no response in 30 days, remove from active lists
- Tag as "inactive"

### 5. Upsell Opportunities
**Trigger**: Customer property changes
**Actions**:
- Identify expansion opportunities
- Create tasks for account managers
- Send targeted content
- Track engagement

## Best Practices

### Workflow Design
✅ Start simple, add complexity gradually  
✅ Test workflows with small groups first  
✅ Use clear, descriptive names  
✅ Document workflow logic  
✅ Set up proper enrollment criteria  

### Performance Optimization
✅ Use specific enrollment triggers  
✅ Limit workflow complexity  
✅ Regular performance reviews  
✅ Clean up unused workflows  
✅ Monitor enrollment numbers  

### Data Quality
✅ Validate data before workflow actions  
✅ Handle edge cases (empty properties)  
✅ Test with different contact types  
✅ Monitor error rates  
✅ Set up fallback actions  

## Troubleshooting

### Common Issues
- **Contacts not enrolling**: Check enrollment criteria
- **Actions not triggering**: Verify property values
- **Emails not sending**: Check email template status
- **Performance issues**: Review workflow complexity

### Debugging Steps
1. Check workflow enrollment criteria
2. Verify contact meets all conditions  
3. Test with sample contacts
4. Review workflow action logs
5. Check for conflicting workflows

## HubSpot UI Tips

### Workflow Builder
- Visual drag-and-drop interface
- Preview enrollment criteria
- Test workflow logic
- Clone existing workflows
- Set up A/B tests

### Workflow Analytics
- Monitor enrollment rates
- Track action completion
- Measure goal achievement
- Compare workflow performance
- Export performance data


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "luigi08001",
  "slug": "hubspot-suite",
  "displayName": "Hubspot Suite",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771501819433,
    "commit": "https://github.com/openclaw/skills/commit/7018a96a0c003a64cdcc9a225801e315fe7c86dc"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771349171236,
      "commit": "https://github.com/openclaw/skills/commit/3b78c735e36350db29eeecb00f78ea8fea3166bc"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771348965605,
      "commit": "https://github.com/openclaw/skills/commit/946997819dd098cea86bdd96332a3195b2b46f05"
    }
  ]
}
```

### scripts/bulk-export.sh

```shell
#!/bin/bash

# HubSpot Bulk Export Script
# Usage: ./bulk-export.sh OBJECT_TYPE OUTPUT_FILE [OPTIONS]

set -euo pipefail

# Configuration
BATCH_SIZE=100
RATE_LIMIT_DELAY=0.1
DEFAULT_PROPERTIES=""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Counters
TOTAL_EXPORTED=0
PAGE_COUNT=0

# Logging functions
log_info() {
    echo -e "${BLUE}INFO: $1${NC}" >&2
}

log_success() {
    echo -e "${GREEN}SUCCESS: $1${NC}" >&2
}

log_warning() {
    echo -e "${YELLOW}WARNING: $1${NC}" >&2
}

log_error() {
    echo -e "${RED}ERROR: $1${NC}" >&2
}

# Help function
show_help() {
    cat << EOF
HubSpot Bulk Export Script

Export HubSpot objects to CSV format with filtering and property selection.

Usage: $0 OBJECT_TYPE OUTPUT_FILE [OPTIONS]

Arguments:
  OBJECT_TYPE    HubSpot object type (contacts, companies, deals, tickets)
  OUTPUT_FILE    Path for output CSV file

Options:
  --properties PROPS     Comma-separated list of properties to export
  --filter JSON          JSON filter criteria for search API
  --batch-size N         Records per page (default: $BATCH_SIZE, max: 100)
  --delay N              Delay between requests in seconds (default: $RATE_LIMIT_DELAY)
  --format FORMAT        Output format: csv, json (default: csv)
  --all-properties       Export all available properties
  --with-associations    Include association data
  --help, -h             Show this help message

Environment Variables:
  HUBSPOT_ACCESS_TOKEN   Your HubSpot access token (required)

Examples:
  # Export all contacts with basic properties
  $0 contacts contacts.csv
  
  # Export specific properties
  $0 contacts contacts.csv --properties email,firstname,lastname,phone
  
  # Export with filters (recent leads)
  $0 contacts recent_leads.csv --filter '[{"propertyName":"createdate","operator":"GTE","value":"2024-01-01"}]'
  
  # Export companies with all properties
  $0 companies companies.csv --all-properties
  
  # Export to JSON format
  $0 deals deals.json --format json

Property Shortcuts:
  contacts:  email,firstname,lastname,phone,company,jobtitle,lifecyclestage
  companies: name,domain,industry,city,state,country,numberofemployees
  deals:     dealname,amount,dealstage,closedate,hubspot_owner_id
  tickets:   subject,content,hs_pipeline_stage,hs_ticket_priority

EOF
}

# Parse command line arguments
parse_args() {
    OBJECT_TYPE=""
    OUTPUT_FILE=""
    PROPERTIES=""
    FILTER_JSON=""
    FORMAT="csv"
    ALL_PROPERTIES=false
    WITH_ASSOCIATIONS=false
    
    while [[ $# -gt 0 ]]; do
        case $1 in
            -h|--help)
                show_help
                exit 0
                ;;
            --properties)
                PROPERTIES="$2"
                shift 2
                ;;
            --filter)
                FILTER_JSON="$2"
                shift 2
                ;;
            --batch-size)
                BATCH_SIZE="$2"
                if [[ ! "$BATCH_SIZE" =~ ^[0-9]+$ ]] || [ "$BATCH_SIZE" -gt 100 ] || [ "$BATCH_SIZE" -lt 1 ]; then
                    log_error "Batch size must be between 1 and 100"
                    exit 1
                fi
                shift 2
                ;;
            --delay)
                RATE_LIMIT_DELAY="$2"
                shift 2
                ;;
            --format)
                FORMAT="$2"
                if [[ ! "$FORMAT" =~ ^(csv|json)$ ]]; then
                    log_error "Format must be csv or json"
                    exit 1
                fi
                shift 2
                ;;
            --all-properties)
                ALL_PROPERTIES=true
                shift
                ;;
            --with-associations)
                WITH_ASSOCIATIONS=true
                shift
                ;;
            -*)
                log_error "Unknown option: $1"
                exit 1
                ;;
            *)
                if [ -z "$OBJECT_TYPE" ]; then
                    OBJECT_TYPE="$1"
                elif [ -z "$OUTPUT_FILE" ]; then
                    OUTPUT_FILE="$1"
                else
                    log_error "Too many arguments"
                    exit 1
                fi
                shift
                ;;
        esac
    done
    
    # Validate required arguments
    if [ -z "$OBJECT_TYPE" ] || [ -z "$OUTPUT_FILE" ]; then
        log_error "Object type and output file are required"
        show_help
        exit 1
    fi
    
    # Validate object type
    if [[ ! "$OBJECT_TYPE" =~ ^(contacts|companies|deals|tickets)$ ]]; then
        log_error "Unsupported object type: $OBJECT_TYPE"
        exit 1
    fi
}

# Validate environment
validate_environment() {
    if [ -z "${HUBSPOT_ACCESS_TOKEN:-}" ]; then
        log_error "HUBSPOT_ACCESS_TOKEN environment variable is required"
        exit 1
    fi
    
    # Check for required tools
    local required_tools=("curl" "jq")
    for tool in "${required_tools[@]}"; do
        if ! command -v "$tool" &> /dev/null; then
            log_error "Required tool not found: $tool"
            exit 1
        fi
    done
    
    # Validate filter JSON if provided
    if [ -n "$FILTER_JSON" ]; then
        if ! echo "$FILTER_JSON" | jq . >/dev/null 2>&1; then
            log_error "Invalid JSON in filter"
            exit 1
        fi
    fi
}

# Get default properties for object type
get_default_properties() {
    local object_type="$1"
    
    case "$object_type" in
        contacts)
            echo "email,firstname,lastname,phone,company,jobtitle,lifecyclestage,createdate,lastmodifieddate"
            ;;
        companies)
            echo "name,domain,industry,city,state,country,numberofemployees,annualrevenue,createdate,lastmodifieddate"
            ;;
        deals)
            echo "dealname,amount,dealstage,closedate,pipeline,hubspot_owner_id,createdate,lastmodifieddate"
            ;;
        tickets)
            echo "subject,content,hs_pipeline_stage,hs_ticket_priority,createdate,lastmodifieddate"
            ;;
        *)
            echo "createdate,lastmodifieddate"
            ;;
    esac
}

# Get all available properties for object type
get_all_properties() {
    local object_type="$1"
    
    log_info "Fetching all available properties for $object_type..."
    
    local response
    response=$(curl -s -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        "https://api.hubapi.com/crm/v3/properties/$object_type")
    
    if ! echo "$response" | jq . >/dev/null 2>&1; then
        log_error "Failed to fetch properties"
        exit 1
    fi
    
    # Extract property names
    echo "$response" | jq -r '.results[].name' | tr '\n' ',' | sed 's/,$//'
}

# Build API endpoint URL
build_api_url() {
    local object_type="$1"
    local properties="$2"
    local after="$3"
    
    local base_url="https://api.hubapi.com/crm/v3/objects/$object_type"
    local params="limit=$BATCH_SIZE"
    
    if [ -n "$properties" ]; then
        params="$params&properties=$properties"
    fi
    
    if [ -n "$after" ]; then
        params="$params&after=$after"
    fi
    
    if [ "$WITH_ASSOCIATIONS" = true ]; then
        case "$object_type" in
            contacts) params="$params&associations=companies,deals" ;;
            companies) params="$params&associations=contacts,deals" ;;
            deals) params="$params&associations=contacts,companies" ;;
            tickets) params="$params&associations=contacts,companies" ;;
        esac
    fi
    
    echo "$base_url?$params"
}

# Build search API payload
build_search_payload() {
    local object_type="$1"
    local properties="$2"
    local filters="$3"
    local after="$4"
    
    local payload="{"
    payload="$payload\"limit\":$BATCH_SIZE"
    
    if [ -n "$properties" ]; then
        # Convert comma-separated to JSON array
        local props_array
        props_array=$(echo "$properties" | sed 's/,/","/g' | sed 's/^/["/' | sed 's/$/"]/')
        payload="$payload,\"properties\":$props_array"
    fi
    
    if [ -n "$filters" ]; then
        payload="$payload,\"filters\":$filters"
    fi
    
    if [ -n "$after" ]; then
        payload="$payload,\"after\":\"$after\""
    fi
    
    if [ "$WITH_ASSOCIATIONS" = true ]; then
        case "$object_type" in
            contacts) payload="$payload,\"associations\":[\"companies\",\"deals\"]" ;;
            companies) payload="$payload,\"associations\":[\"contacts\",\"deals\"]" ;;
            deals) payload="$payload,\"associations\":[\"contacts\",\"companies\"]" ;;
            tickets) payload="$payload,\"associations\":[\"contacts\",\"companies\"]" ;;
        esac
    fi
    
    payload="$payload}"
    echo "$payload"
}

# Initialize output file
init_output_file() {
    local output_file="$1"
    local format="$2"
    local properties="$3"
    
    # Create directory if it doesn't exist
    local dir
    dir=$(dirname "$output_file")
    mkdir -p "$dir"
    
    case "$format" in
        csv)
            # Create CSV header
            local header
            if [ -n "$properties" ]; then
                header=$(echo "$properties" | sed 's/,/,/g')
            else
                header="id,properties"
            fi
            echo "$header" > "$output_file"
            ;;
        json)
            # Start JSON array
            echo "[" > "$output_file"
            ;;
    esac
}

# Convert JSON record to CSV row
json_to_csv() {
    local json_record="$1"
    local properties="$2"
    
    if [ -n "$properties" ]; then
        # Extract specific properties in order
        local values=""
        IFS=',' read -ra PROPS <<< "$properties"
        for prop in "${PROPS[@]}"; do
            local value
            value=$(echo "$json_record" | jq -r ".properties.${prop} // \"\"")
            # Escape commas and quotes for CSV
            value=$(echo "$value" | sed 's/"/""/g')
            if [[ "$value" == *","* ]] || [[ "$value" == *'"'* ]]; then
                value="\"$value\""
            fi
            
            if [ -z "$values" ]; then
                values="$value"
            else
                values="$values,$value"
            fi
        done
        echo "$values"
    else
        # Fallback: just export ID and all properties as JSON
        local id
        local props
        id=$(echo "$json_record" | jq -r '.id')
        props=$(echo "$json_record" | jq -c '.properties')
        echo "$id,\"$props\""
    fi
}

# Process a page of results
process_page() {
    local object_type="$1"
    local response="$2"
    local output_file="$3"
    local format="$4"
    local properties="$5"
    
    local results
    results=$(echo "$response" | jq -r '.results')
    
    local count
    count=$(echo "$results" | jq '. | length')
    
    if [ "$count" -eq 0 ]; then
        return 0
    fi
    
    case "$format" in
        csv)
            echo "$results" | jq -c '.[]' | while IFS= read -r record; do
                local csv_row
                csv_row=$(json_to_csv "$record" "$properties")
                echo "$csv_row" >> "$output_file"
            done
            ;;
        json)
            # Add records to JSON array (with comma separation)
            if [ "$PAGE_COUNT" -gt 1 ]; then
                echo "," >> "$output_file"
            fi
            echo "$results" | jq -c '.[]' | while IFS= read -r record; do
                if [ "$TOTAL_EXPORTED" -gt 0 ]; then
                    echo "," >> "$output_file"
                fi
                echo "$record" >> "$output_file"
            done
            ;;
    esac
    
    TOTAL_EXPORTED=$((TOTAL_EXPORTED + count))
    log_info "Exported $count records (Total: $TOTAL_EXPORTED)"
}

# Main export function
export_data() {
    local object_type="$1"
    local output_file="$2"
    local format="$3"
    
    # Determine properties to export
    local properties="$PROPERTIES"
    if [ "$ALL_PROPERTIES" = true ]; then
        properties=$(get_all_properties "$object_type")
        log_info "Using all available properties"
    elif [ -z "$properties" ]; then
        properties=$(get_default_properties "$object_type")
        log_info "Using default properties for $object_type"
    fi
    
    log_info "Properties: $properties"
    log_info "Starting export to $output_file"
    
    # Initialize output file
    init_output_file "$output_file" "$format" "$properties"
    
    local after=""
    PAGE_COUNT=0
    
    while true; do
        PAGE_COUNT=$((PAGE_COUNT + 1))
        log_info "Fetching page $PAGE_COUNT..."
        
        local response
        if [ -n "$FILTER_JSON" ]; then
            # Use search API with filters
            local search_payload
            search_payload=$(build_search_payload "$object_type" "$properties" "$FILTER_JSON" "$after")
            
            response=$(curl -s -X POST \
                "https://api.hubapi.com/crm/v3/objects/$object_type/search" \
                -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
                -H "Content-Type: application/json" \
                -d "$search_payload")
                
            # Rate limit for search API (4 req/sec)
            sleep 0.25
        else
            # Use regular list API
            local api_url
            api_url=$(build_api_url "$object_type" "$properties" "$after")
            
            response=$(curl -s -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" "$api_url")
            
            # Standard rate limiting
            sleep "$RATE_LIMIT_DELAY"
        fi
        
        # Check for API errors
        if ! echo "$response" | jq . >/dev/null 2>&1; then
            log_error "Invalid API response"
            exit 1
        fi
        
        local status
        status=$(echo "$response" | jq -r '.status // "success"')
        if [ "$status" = "error" ]; then
            local message
            message=$(echo "$response" | jq -r '.message')
            log_error "API error: $message"
            exit 1
        fi
        
        # Process the page
        process_page "$object_type" "$response" "$output_file" "$format" "$properties"
        
        # Check for next page
        after=$(echo "$response" | jq -r '.paging.next.after // empty')
        if [ -z "$after" ]; then
            break
        fi
    done
    
    # Finalize output file
    case "$format" in
        json)
            echo "]" >> "$output_file"
            ;;
    esac
    
    log_success "Export completed: $TOTAL_EXPORTED records exported to $output_file"
}

# Main function
main() {
    parse_args "$@"
    validate_environment
    
    log_info "Exporting $OBJECT_TYPE to $OUTPUT_FILE (format: $FORMAT)"
    
    export_data "$OBJECT_TYPE" "$OUTPUT_FILE" "$FORMAT"
}

# Run main function
main "$@"
```

### scripts/bulk-import.sh

```shell
#!/bin/bash

# HubSpot Bulk Import Script
# Usage: ./bulk-import.sh OBJECT_TYPE CSV_FILE [OPTIONS]

set -euo pipefail

# Configuration
BATCH_SIZE=100
RATE_LIMIT_DELAY=0.1
MAX_RETRIES=3

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Counters
TOTAL_RECORDS=0
SUCCESS_COUNT=0
ERROR_COUNT=0
SKIP_COUNT=0

# Logging functions
log_info() {
    echo -e "${BLUE}INFO: $1${NC}"
}

log_success() {
    echo -e "${GREEN}SUCCESS: $1${NC}"
}

log_warning() {
    echo -e "${YELLOW}WARNING: $1${NC}"
}

log_error() {
    echo -e "${RED}ERROR: $1${NC}" >&2
}

# Help function
show_help() {
    cat << EOF
HubSpot Bulk Import Script

Import CSV data into HubSpot objects using batch API operations.

Usage: $0 OBJECT_TYPE CSV_FILE [OPTIONS]

Arguments:
  OBJECT_TYPE    HubSpot object type (contacts, companies, deals, tickets)
  CSV_FILE       Path to CSV file to import

Options:
  --batch-size N     Records per batch (default: $BATCH_SIZE, max: 100)
  --delay N          Delay between batches in seconds (default: $RATE_LIMIT_DELAY)
  --dry-run          Validate data without importing
  --skip-duplicates  Skip records that already exist
  --upsert           Update existing records instead of creating duplicates
  --help, -h         Show this help message

Environment Variables:
  HUBSPOT_ACCESS_TOKEN   Your HubSpot access token (required)

Examples:
  $0 contacts contacts.csv
  $0 companies companies.csv --batch-size 50 --delay 0.5
  $0 deals deals.csv --dry-run
  $0 contacts leads.csv --upsert

CSV Format:
  - First row must contain property names (internal HubSpot names)
  - Email required for contacts
  - Domain recommended for companies
  
EOF
}

# Parse command line arguments
parse_args() {
    OBJECT_TYPE=""
    CSV_FILE=""
    DRY_RUN=false
    SKIP_DUPLICATES=false
    UPSERT=false
    
    while [[ $# -gt 0 ]]; do
        case $1 in
            -h|--help)
                show_help
                exit 0
                ;;
            --batch-size)
                BATCH_SIZE="$2"
                if [[ ! "$BATCH_SIZE" =~ ^[0-9]+$ ]] || [ "$BATCH_SIZE" -gt 100 ] || [ "$BATCH_SIZE" -lt 1 ]; then
                    log_error "Batch size must be between 1 and 100"
                    exit 1
                fi
                shift 2
                ;;
            --delay)
                RATE_LIMIT_DELAY="$2"
                shift 2
                ;;
            --dry-run)
                DRY_RUN=true
                shift
                ;;
            --skip-duplicates)
                SKIP_DUPLICATES=true
                shift
                ;;
            --upsert)
                UPSERT=true
                shift
                ;;
            -*)
                log_error "Unknown option: $1"
                exit 1
                ;;
            *)
                if [ -z "$OBJECT_TYPE" ]; then
                    OBJECT_TYPE="$1"
                elif [ -z "$CSV_FILE" ]; then
                    CSV_FILE="$1"
                else
                    log_error "Too many arguments"
                    exit 1
                fi
                shift
                ;;
        esac
    done
    
    # Validate required arguments
    if [ -z "$OBJECT_TYPE" ] || [ -z "$CSV_FILE" ]; then
        log_error "Object type and CSV file are required"
        show_help
        exit 1
    fi
    
    # Validate object type
    if [[ ! "$OBJECT_TYPE" =~ ^(contacts|companies|deals|tickets|custom)$ ]]; then
        log_error "Unsupported object type: $OBJECT_TYPE"
        log_error "Supported types: contacts, companies, deals, tickets, custom"
        exit 1
    fi
}

# Validate environment
validate_environment() {
    if [ -z "${HUBSPOT_ACCESS_TOKEN:-}" ]; then
        log_error "HUBSPOT_ACCESS_TOKEN environment variable is required"
        exit 1
    fi
    
    # Check for required tools
    local required_tools=("curl" "jq")
    for tool in "${required_tools[@]}"; do
        if ! command -v "$tool" &> /dev/null; then
            log_error "Required tool not found: $tool"
            exit 1
        fi
    done
}

# Validate CSV file
validate_csv() {
    local csv_file="$1"
    
    if [ ! -f "$csv_file" ]; then
        log_error "CSV file not found: $csv_file"
        exit 1
    fi
    
    if [ ! -r "$csv_file" ]; then
        log_error "Cannot read CSV file: $csv_file"
        exit 1
    fi
    
    # Check if file is empty
    if [ ! -s "$csv_file" ]; then
        log_error "CSV file is empty: $csv_file"
        exit 1
    fi
    
    # Count total records (excluding header)
    TOTAL_RECORDS=$(tail -n +2 "$csv_file" | wc -l)
    
    if [ "$TOTAL_RECORDS" -eq 0 ]; then
        log_error "No data rows found in CSV file"
        exit 1
    fi
    
    log_info "Found $TOTAL_RECORDS records to import"
    
    # Validate headers for specific object types
    local header
    header=$(head -n 1 "$csv_file")
    
    case "$OBJECT_TYPE" in
        contacts)
            if [[ "$header" != *"email"* ]]; then
                log_error "Email column is required for contacts"
                exit 1
            fi
            ;;
        companies)
            if [[ "$header" != *"name"* ]]; then
                log_warning "Name column is recommended for companies"
            fi
            ;;
        deals)
            if [[ "$header" != *"dealname"* ]]; then
                log_warning "dealname column is recommended for deals"
            fi
            ;;
    esac
}

# Convert CSV row to JSON
csv_to_json() {
    local headers="$1"
    local values="$2"
    
    # Split headers and values into arrays
    IFS=',' read -ra HEADERS <<< "$headers"
    IFS=',' read -ra VALUES <<< "$values"
    
    # Build JSON properties object
    local json_properties="{"
    local first=true
    
    for i in "${!HEADERS[@]}"; do
        local header="${HEADERS[i]}"
        local value="${VALUES[i]:-}"
        
        # Skip empty values
        if [ -z "$value" ]; then
            continue
        fi
        
        # Add comma separator
        if [ "$first" = true ]; then
            first=false
        else
            json_properties+=","
        fi
        
        # Clean up header and value
        header=$(echo "$header" | sed 's/^"//; s/"$//')
        value=$(echo "$value" | sed 's/^"//; s/"$//')
        
        # Escape JSON special characters
        value=$(echo "$value" | sed 's/\\/\\\\/g; s/"/\\"/g')
        
        json_properties+="\"$header\":\"$value\""
    done
    
    json_properties+="}"
    
    echo "{\"properties\":$json_properties}"
}

# Check if record exists (for upsert/skip duplicates)
record_exists() {
    local object_type="$1"
    local identifier_property="$2"
    local identifier_value="$3"
    
    local search_payload="{
        \"filters\": [{
            \"propertyName\": \"$identifier_property\",
            \"operator\": \"EQ\",
            \"value\": \"$identifier_value\"
        }],
        \"limit\": 1
    }"
    
    local response
    response=$(curl -s -X POST \
        "https://api.hubapi.com/crm/v3/objects/$object_type/search" \
        -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        -H "Content-Type: application/json" \
        -d "$search_payload")
    
    local total
    total=$(echo "$response" | jq -r '.total // 0')
    
    if [ "$total" -gt 0 ]; then
        echo "$response" | jq -r '.results[0].id'
        return 0
    else
        return 1
    fi
}

# Process a single batch
process_batch() {
    local object_type="$1"
    local batch_data="$2"
    local batch_num="$3"
    
    if [ "$DRY_RUN" = true ]; then
        log_info "DRY RUN: Batch $batch_num - would process $(echo "$batch_data" | jq '. | length') records"
        return 0
    fi
    
    log_info "Processing batch $batch_num ($(echo "$batch_data" | jq '. | length') records)..."
    
    # Create batch payload
    local batch_payload="{\"inputs\":$batch_data}"
    
    # Make API request
    local response
    local http_code
    
    response=$(curl -s -w "%{http_code}" -X POST \
        "https://api.hubapi.com/crm/v3/objects/$object_type/batch/create" \
        -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
        -H "Content-Type: application/json" \
        -d "$batch_payload")
    
    http_code="${response: -3}"
    local body="${response%???}"
    
    case $http_code in
        201|200)
            local created_count
            created_count=$(echo "$body" | jq -r '.results | length')
            log_success "Batch $batch_num: Created $created_count records"
            SUCCESS_COUNT=$((SUCCESS_COUNT + created_count))
            ;;
        400)
            log_error "Batch $batch_num failed: Bad request"
            echo "$body" | jq -r '.message // .error' >&2
            ERROR_COUNT=$((ERROR_COUNT + BATCH_SIZE))
            ;;
        429)
            log_warning "Rate limited - waiting and retrying..."
            sleep 10
            process_batch "$object_type" "$batch_data" "$batch_num"
            return
            ;;
        *)
            log_error "Batch $batch_num failed with HTTP $http_code"
            echo "$body" >&2
            ERROR_COUNT=$((ERROR_COUNT + BATCH_SIZE))
            ;;
    esac
}

# Main import function
import_data() {
    local csv_file="$1"
    local object_type="$2"
    
    log_info "Starting import of $csv_file into $object_type"
    
    # Read CSV header
    local header
    header=$(head -n 1 "$csv_file")
    
    # Process records in batches
    local batch_data="[]"
    local batch_count=0
    local batch_num=1
    local line_num=1
    
    # Determine identifier property for duplicates
    local identifier_property="email"
    case "$object_type" in
        companies) identifier_property="domain" ;;
        deals) identifier_property="dealname" ;;
        tickets) identifier_property="subject" ;;
    esac
    
    # Process each data row
    tail -n +2 "$csv_file" | while IFS= read -r line; do
        line_num=$((line_num + 1))
        
        # Skip empty lines
        if [ -z "$line" ]; then
            continue
        fi
        
        # Convert to JSON
        local json_record
        if ! json_record=$(csv_to_json "$header" "$line"); then
            log_warning "Skipping invalid record on line $line_num"
            SKIP_COUNT=$((SKIP_COUNT + 1))
            continue
        fi
        
        # Check for duplicates if requested
        if [ "$SKIP_DUPLICATES" = true ] || [ "$UPSERT" = true ]; then
            local identifier_value
            identifier_value=$(echo "$json_record" | jq -r ".properties.$identifier_property")
            
            if [ "$identifier_value" != "null" ] && [ -n "$identifier_value" ]; then
                if existing_id=$(record_exists "$object_type" "$identifier_property" "$identifier_value"); then
                    if [ "$SKIP_DUPLICATES" = true ]; then
                        log_info "Skipping duplicate: $identifier_value"
                        SKIP_COUNT=$((SKIP_COUNT + 1))
                        continue
                    elif [ "$UPSERT" = true ]; then
                        # Update existing record
                        log_info "Updating existing record: $existing_id"
                        curl -s -X PATCH \
                            "https://api.hubapi.com/crm/v3/objects/$object_type/$existing_id" \
                            -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" \
                            -H "Content-Type: application/json" \
                            -d "$json_record" >/dev/null
                        SUCCESS_COUNT=$((SUCCESS_COUNT + 1))
                        continue
                    fi
                fi
            fi
        fi
        
        # Add to batch
        if [ "$batch_count" -eq 0 ]; then
            batch_data="[$json_record"
        else
            batch_data="$batch_data,$json_record"
        fi
        
        batch_count=$((batch_count + 1))
        
        # Process batch when full
        if [ "$batch_count" -eq "$BATCH_SIZE" ]; then
            batch_data="$batch_data]"
            process_batch "$object_type" "$batch_data" "$batch_num"
            
            # Reset for next batch
            batch_data="[]"
            batch_count=0
            batch_num=$((batch_num + 1))
            
            # Rate limiting delay
            sleep "$RATE_LIMIT_DELAY"
        fi
    done
    
    # Process remaining records
    if [ "$batch_count" -gt 0 ]; then
        batch_data="$batch_data]"
        process_batch "$object_type" "$batch_data" "$batch_num"
    fi
}

# Print final summary
print_summary() {
    echo
    log_info "=== Import Summary ==="
    log_info "Total records: $TOTAL_RECORDS"
    log_success "Successfully imported: $SUCCESS_COUNT"
    log_error "Errors: $ERROR_COUNT"
    log_warning "Skipped: $SKIP_COUNT"
    
    if [ "$ERROR_COUNT" -eq 0 ]; then
        log_success "Import completed successfully!"
    else
        log_warning "Import completed with errors"
        exit 1
    fi
}

# Main function
main() {
    parse_args "$@"
    validate_environment
    validate_csv "$CSV_FILE"
    
    if [ "$DRY_RUN" = true ]; then
        log_info "DRY RUN MODE - No data will be imported"
    fi
    
    import_data "$CSV_FILE" "$OBJECT_TYPE"
    print_summary
}

# Run main function
main "$@"
```

### scripts/data-audit.sh

```shell
#!/bin/bash
# HubSpot Data Quality Audit — checks for common data issues
# Usage: ./data-audit.sh
# Requires: HUBSPOT_ACCESS_TOKEN

set -euo pipefail

TOKEN="${HUBSPOT_ACCESS_TOKEN:?Set HUBSPOT_ACCESS_TOKEN}"
BASE="https://api.hubapi.com"

echo "📊 HubSpot Data Quality Audit"
echo "=============================="
echo ""

# Count objects
for OBJ in contacts companies deals tickets; do
  COUNT=$(curl -s -H "Authorization: Bearer ${TOKEN}" \
    "${BASE}/crm/v3/objects/${OBJ}?limit=1" | \
    python3 -c "import sys,json; print(json.load(sys.stdin).get('total',0))" 2>/dev/null)
  echo "📦 ${OBJ}: ${COUNT} records"
done

echo ""
echo "🔍 Checking contacts without email..."
NO_EMAIL=$(curl -s -X POST "${BASE}/crm/v3/objects/contacts/search" \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"filters":[{"propertyName":"email","operator":"NOT_HAS_PROPERTY"}],"limit":1}' | \
  python3 -c "import sys,json; print(json.load(sys.stdin).get('total',0))" 2>/dev/null)
echo "   Contacts without email: ${NO_EMAIL}"

echo ""
echo "🔍 Checking companies without domain..."
NO_DOMAIN=$(curl -s -X POST "${BASE}/crm/v3/objects/companies/search" \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"filters":[{"propertyName":"domain","operator":"NOT_HAS_PROPERTY"}],"limit":1}' | \
  python3 -c "import sys,json; print(json.load(sys.stdin).get('total',0))" 2>/dev/null)
echo "   Companies without domain: ${NO_DOMAIN}"

echo ""
echo "🔍 Checking deals without amount..."
NO_AMOUNT=$(curl -s -X POST "${BASE}/crm/v3/objects/deals/search" \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"filters":[{"propertyName":"amount","operator":"NOT_HAS_PROPERTY"}],"limit":1}' | \
  python3 -c "import sys,json; print(json.load(sys.stdin).get('total',0))" 2>/dev/null)
echo "   Deals without amount: ${NO_AMOUNT}"

echo ""
echo "✅ Audit complete"
```

### scripts/find-duplicates.sh

```shell
#!/bin/bash
# Find duplicate records in HubSpot by a specific property
# Usage: ./find-duplicates.sh <object-type> <property>
# Example: ./find-duplicates.sh contacts email

set -euo pipefail

OBJECT_TYPE="${1:?Usage: find-duplicates.sh <object-type> <property>}"
PROPERTY="${2:?Usage: find-duplicates.sh <object-type> <property>}"
TOKEN="${HUBSPOT_ACCESS_TOKEN:?Set HUBSPOT_ACCESS_TOKEN}"
BASE="https://api.hubapi.com"

echo "🔍 Finding duplicates in ${OBJECT_TYPE} by ${PROPERTY}..."

# Fetch all records with the specified property
AFTER=""
declare -A SEEN
DUPES=()

while true; do
  URL="${BASE}/crm/v3/objects/${OBJECT_TYPE}?limit=100&properties=${PROPERTY}"
  [ -n "$AFTER" ] && URL="${URL}&after=${AFTER}"
  
  RESP=$(curl -s -H "Authorization: Bearer ${TOKEN}" "$URL")
  
  RESULTS=$(echo "$RESP" | python3 -c "
import sys, json
data = json.load(sys.stdin)
for r in data.get('results', []):
    val = r.get('properties', {}).get('$PROPERTY', '')
    if val:
        print(f\"{r['id']}|{val}\")
" 2>/dev/null)

  while IFS='|' read -r id val; do
    [ -z "$val" ] && continue
    if [ -n "${SEEN[$val]:-}" ]; then
      echo "⚠️  Duplicate: ${PROPERTY}=${val} → IDs: ${SEEN[$val]}, ${id}"
      DUPES+=("$val")
    fi
    SEEN["$val"]="${SEEN[$val]:-}${SEEN[$val]:+, }${id}"
  done <<< "$RESULTS"

  AFTER=$(echo "$RESP" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('paging',{}).get('next',{}).get('after',''))" 2>/dev/null)
  [ -z "$AFTER" ] && break
done

echo ""
echo "Found ${#DUPES[@]} duplicate(s) by ${PROPERTY}"
```

### scripts/hs-api.sh

```shell
#!/bin/bash

# HubSpot Universal API Helper
# Usage: ./hs-api.sh METHOD /endpoint [json_data]

set -euo pipefail

# Configuration
HUBSPOT_BASE_URL="${HUBSPOT_BASE_URL:-https://api.hubapi.com}"
MAX_RETRIES=5
RETRY_DELAY=2

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Help function
show_help() {
    cat << EOF
HubSpot Universal API Helper

Usage: $0 METHOD ENDPOINT [DATA]

Arguments:
  METHOD    HTTP method (GET, POST, PUT, PATCH, DELETE)
  ENDPOINT  API endpoint (e.g., /crm/v3/objects/contacts)
  DATA      JSON data for POST/PUT/PATCH requests (optional)

Examples:
  $0 GET /crm/v3/objects/contacts
  $0 POST /crm/v3/objects/contacts '{"properties": {"email": "test@example.com"}}'
  $0 PATCH /crm/v3/objects/contacts/12345 '{"properties": {"firstname": "John"}}'

Environment Variables:
  HUBSPOT_ACCESS_TOKEN  Your HubSpot access token (required)
  HUBSPOT_BASE_URL      Base API URL (default: https://api.hubapi.com)
  DEBUG                 Set to 1 for verbose output

EOF
}

# Logging functions
log_error() {
    echo -e "${RED}ERROR: $1${NC}" >&2
}

log_warning() {
    echo -e "${YELLOW}WARNING: $1${NC}" >&2
}

log_success() {
    echo -e "${GREEN}SUCCESS: $1${NC}" >&2
}

log_debug() {
    [ "${DEBUG:-0}" = "1" ] && echo -e "DEBUG: $1" >&2
}

# Validate inputs
validate_inputs() {
    if [ -z "${HUBSPOT_ACCESS_TOKEN:-}" ]; then
        log_error "HUBSPOT_ACCESS_TOKEN environment variable is required"
        exit 1
    fi
    
    if [ $# -lt 2 ]; then
        log_error "Missing required arguments"
        show_help
        exit 1
    fi
    
    local method="$1"
    if [[ ! "$method" =~ ^(GET|POST|PUT|PATCH|DELETE)$ ]]; then
        log_error "Invalid HTTP method: $method"
        exit 1
    fi
}

# Check rate limits from headers
check_rate_limits() {
    local headers_file="$1"
    
    local remaining=$(grep -i "x-hubspot-ratelimit-remaining" "$headers_file" 2>/dev/null | cut -d':' -f2 | tr -d ' \r\n' || echo "")
    local daily_remaining=$(grep -i "x-hubspot-ratelimit-daily-remaining" "$headers_file" 2>/dev/null | cut -d':' -f2 | tr -d ' \r\n' || echo "")
    
    if [ -n "$remaining" ] && [ "$remaining" -lt 10 ]; then
        log_warning "Low rate limit: $remaining requests remaining"
    fi
    
    if [ -n "$daily_remaining" ] && [ "$daily_remaining" -lt 1000 ]; then
        log_warning "Low daily limit: $daily_remaining requests remaining"
    fi
    
    log_debug "Rate limits - Remaining: ${remaining:-unknown}, Daily: ${daily_remaining:-unknown}"
}

# Exponential backoff retry function
make_request_with_retry() {
    local method="$1"
    local url="$2"
    local data="$3"
    local headers_file="$4"
    local retry_count=0
    local delay=$RETRY_DELAY
    
    while [ $retry_count -lt $MAX_RETRIES ]; do
        log_debug "Attempt $((retry_count + 1))/$MAX_RETRIES: $method $url"
        
        # Build curl command
        local curl_cmd=(
            "curl"
            "-s"
            "-w" "%{http_code}"
            "-H" "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN"
            "-H" "Content-Type: application/json"
            "-D" "$headers_file"
            "-X" "$method"
        )
        
        # Add data for POST/PUT/PATCH
        if [ -n "$data" ] && [[ "$method" =~ ^(POST|PUT|PATCH)$ ]]; then
            curl_cmd+=("-d" "$data")
        fi
        
        curl_cmd+=("$url")
        
        # Make request
        local response
        response=$("${curl_cmd[@]}" 2>/dev/null)
        local curl_exit_code=$?
        
        if [ $curl_exit_code -ne 0 ]; then
            log_error "Curl failed with exit code $curl_exit_code"
            retry_count=$((retry_count + 1))
            sleep $delay
            delay=$((delay * 2))
            continue
        fi
        
        # Extract HTTP status and body
        local http_code="${response: -3}"
        local body="${response%???}"
        
        log_debug "HTTP Status: $http_code"
        
        case $http_code in
            200|201|202|204)
                log_success "Request successful (HTTP $http_code)"
                check_rate_limits "$headers_file"
                echo "$body"
                return 0
                ;;
            400)
                log_error "Bad Request (HTTP 400)"
                echo "$body" >&2
                return 1
                ;;
            401)
                log_error "Unauthorized (HTTP 401) - Check your access token"
                echo "$body" >&2
                return 1
                ;;
            403)
                log_error "Forbidden (HTTP 403) - Insufficient permissions"
                echo "$body" >&2
                return 1
                ;;
            404)
                log_error "Not Found (HTTP 404)"
                echo "$body" >&2
                return 1
                ;;
            409)
                log_error "Conflict (HTTP 409) - Resource already exists or conflict"
                echo "$body" >&2
                return 1
                ;;
            429)
                log_warning "Rate limited (HTTP 429) - Retrying in ${delay}s"
                retry_count=$((retry_count + 1))
                sleep $delay
                delay=$((delay * 2))
                continue
                ;;
            5*)
                log_warning "Server error (HTTP $http_code) - Retrying in ${delay}s"
                retry_count=$((retry_count + 1))
                sleep $delay
                delay=$((delay * 2))
                continue
                ;;
            *)
                log_error "Unexpected HTTP status: $http_code"
                echo "$body" >&2
                return 1
                ;;
        esac
    done
    
    log_error "Max retries exceeded"
    return 1
}

# Validate JSON data
validate_json() {
    local json_data="$1"
    
    if [ -n "$json_data" ]; then
        if ! echo "$json_data" | jq . >/dev/null 2>&1; then
            log_error "Invalid JSON data provided"
            return 1
        fi
    fi
    
    return 0
}

# Format JSON output
format_output() {
    local raw_output="$1"
    
    if [ -n "$raw_output" ] && echo "$raw_output" | jq . >/dev/null 2>&1; then
        echo "$raw_output" | jq .
    else
        echo "$raw_output"
    fi
}

# Main function
main() {
    # Show help if requested
    if [[ "${1:-}" == "-h" ]] || [[ "${1:-}" == "--help" ]]; then
        show_help
        exit 0
    fi
    
    # Validate inputs
    validate_inputs "$@"
    
    local method="$1"
    local endpoint="$2"
    local data="${3:-}"
    
    # Validate JSON if provided
    if ! validate_json "$data"; then
        exit 1
    fi
    
    # Build full URL
    local url="$HUBSPOT_BASE_URL$endpoint"
    
    # Create temporary file for headers
    local headers_file
    headers_file=$(mktemp)
    
    # Cleanup function
    cleanup() {
        rm -f "$headers_file"
    }
    trap cleanup EXIT
    
    # Make the request
    log_debug "Making request: $method $url"
    if [ -n "$data" ]; then
        log_debug "Data: $data"
    fi
    
    local response
    if response=$(make_request_with_retry "$method" "$url" "$data" "$headers_file"); then
        # Format and output response
        format_output "$response"
        exit 0
    else
        exit 1
    fi
}

# Run main function with all arguments
main "$@"
```

### scripts/merge-records.sh

```shell
#!/bin/bash
# Merge two HubSpot records (keep primary, merge data from duplicate)
# Usage: ./merge-records.sh <object-type> <primary-id> <duplicate-id>
# Example: ./merge-records.sh contacts 123 456

set -euo pipefail

OBJECT_TYPE="${1:?Usage: merge-records.sh <object-type> <primary-id> <duplicate-id>}"
PRIMARY_ID="${2:?Usage: merge-records.sh <object-type> <primary-id> <duplicate-id>}"
DUPLICATE_ID="${3:?Usage: merge-records.sh <object-type> <primary-id> <duplicate-id>}"
TOKEN="${HUBSPOT_ACCESS_TOKEN:?Set HUBSPOT_ACCESS_TOKEN}"
BASE="https://api.hubapi.com"

echo "🔗 Merging ${OBJECT_TYPE}: ${DUPLICATE_ID} → ${PRIMARY_ID}..."

RESP=$(curl -s -w "\n%{http_code}" -X POST \
  "${BASE}/crm/v3/objects/${OBJECT_TYPE}/merge" \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d "{\"primaryObjectId\": \"${PRIMARY_ID}\", \"objectIdToMerge\": \"${DUPLICATE_ID}\"}")

HTTP_CODE=$(echo "$RESP" | tail -1)
BODY=$(echo "$RESP" | sed '$d')

if [ "$HTTP_CODE" = "200" ]; then
  echo "✅ Merged successfully. Primary record: ${PRIMARY_ID}"
else
  echo "❌ Merge failed (HTTP ${HTTP_CODE}): ${BODY}"
  exit 1
fi
```

### scripts/pipeline-report.sh

```shell
#!/bin/bash
# Export deal pipeline report as CSV
# Usage: ./pipeline-report.sh [pipeline-id]
# Requires: HUBSPOT_ACCESS_TOKEN

set -euo pipefail

TOKEN="${HUBSPOT_ACCESS_TOKEN:?Set HUBSPOT_ACCESS_TOKEN}"
BASE="https://api.hubapi.com"
PIPELINE_ID="${1:-default}"

echo "dealname,dealstage,amount,closedate,owner,createdate"

AFTER=""
while true; do
  URL="${BASE}/crm/v3/objects/deals?limit=100&properties=dealname,dealstage,amount,closedate,hubspot_owner_id,createdate"
  [ -n "$AFTER" ] && URL="${URL}&after=${AFTER}"
  
  RESP=$(curl -s -H "Authorization: Bearer ${TOKEN}" "$URL")
  
  python3 -c "
import sys, json
data = json.load(sys.stdin)
for r in data.get('results', []):
    p = r.get('properties', {})
    name = (p.get('dealname') or '').replace(',', ';')
    stage = p.get('dealstage', '')
    amount = p.get('amount', '0')
    close = p.get('closedate', '')[:10] if p.get('closedate') else ''
    owner = p.get('hubspot_owner_id', '')
    created = p.get('createdate', '')[:10] if p.get('createdate') else ''
    print(f'{name},{stage},{amount},{close},{owner},{created}')
" <<< "$RESP" 2>/dev/null

  AFTER=$(python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('paging',{}).get('next',{}).get('after',''))" <<< "$RESP" 2>/dev/null)
  [ -z "$AFTER" ] && break
done
```

