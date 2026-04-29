Main skill definition with frontmatter, CLI reference, SOQL patterns

---

```yaml
---
name: salesforce
description: Manage Salesforce CRM - query records, create/update contacts, accounts, opportunities, leads, and cases. Use when the user asks about CRM data, sales pipeline, customer records, or Salesforce operations.
metadata: {"moltbot":{"emoji":"☁️","requires":{"bins":["sf"],"env":["SALESFORCE_ACCESS_TOKEN"]},"primaryEnv":"SALESFORCE_ACCESS_TOKEN","install":[{"id":"npm","kind":"node","package":"@salesforce/cli","bins":["sf"],"label":"Install Salesforce CLI (npm)"},{"id":"brew","kind":"brew","formula":"salesforce-cli","bins":["sf"],"label":"Install Salesforce CLI (brew)"}]}}
homepage: https://developer.salesforce.com/tools/salesforcecli
---
```

# Salesforce CRM Skill

Interact with Salesforce CRM using the official Salesforce CLI (`sf`) and REST API.

## Prerequisites

1. **Salesforce CLI** (`sf`) installed via npm or Homebrew
2. **Authentication** configured via one of:
    - `sf org login web` (OAuth browser flow - recommended for interactive)
    - `sf org login jwt` (JWT for headless/automated)
    - `SALESFORCE_ACCESS_TOKEN` environment variable (direct token)

## Quick Reference

### Authentication & Org Management

```bash
# Login to org (opens browser)
sf org login web --alias myorg

# Login with JWT (headless)
sf org login jwt --client-id <consumer-key> --jwt-key-file <path-to-key> --username <user> --alias myorg

# List connected orgs
sf org list

# Set default org
sf config set target-org myorg

# Display org info
sf org display --target-org myorg
```

### Query Records (SOQL)

```bash
# Query contacts
sf data query --query "SELECT Id, Name, Email, Phone FROM Contact LIMIT 10" --target-org myorg

# Query with WHERE clause
sf data query --query "SELECT Id, Name, Amount, StageName FROM Opportunity WHERE StageName = 'Prospecting'" --target-org myorg

# Query accounts by name
sf data query --query "SELECT Id, Name, Industry, Website FROM Account WHERE Name LIKE '%Acme%'" --target-org myorg

# Export to CSV
sf data query --query "SELECT Id, Name, Email FROM Contact" --result-format csv > contacts.csv

# Export to JSON
sf data query --query "SELECT Id, Name FROM Account" --result-format json
```

### Create Records

```bash
# Create a Contact
sf data create record --sobject Contact --values "FirstName='John' LastName='Doe' Email='john.doe@example.com'" --target-org myorg

# Create an Account
sf data create record --sobject Account --values "Name='Acme Corp' Industry='Technology' Website='https://acme.com'" --target-org myorg

# Create an Opportunity
sf data create record --sobject Opportunity --values "Name='Big Deal' AccountId='001XXXXXXXXXXXXXXX' StageName='Prospecting' CloseDate='2025-06-30' Amount=50000" --target-org myorg

# Create a Lead
sf data create record --sobject Lead --values "FirstName='Jane' LastName='Smith' Company='NewCo' Email='jane@newco.com' Status='Open - Not Contacted'" --target-org myorg

# Create a Case
sf data create record --sobject Case --values "Subject='Support Request' Description='Customer needs help' Status='New' Priority='Medium'" --target-org myorg
```

### Update Records

```bash
# Update a Contact
sf data update record --sobject Contact --record-id 003XXXXXXXXXXXXXXX --values "Phone='555-1234' Title='VP Sales'" --target-org myorg

# Update an Opportunity stage
sf data update record --sobject Opportunity --record-id 006XXXXXXXXXXXXXXX --values "StageName='Negotiation/Review' Amount=75000" --target-org myorg

# Update Account
sf data update record --sobject Account --record-id 001XXXXXXXXXXXXXXX --values "Description='Key strategic account'" --target-org myorg
```

### Delete Records

```bash
# Delete a record
sf data delete record --sobject Contact --record-id 003XXXXXXXXXXXXXXX --target-org myorg

# Bulk delete via query (careful!)
sf data delete bulk --sobject Lead --file leads-to-delete.csv --target-org myorg
```

### Bulk Operations

```bash
# Bulk insert from CSV
sf data import bulk --sobject Contact --file contacts.csv --target-org myorg

# Bulk update from CSV
sf data upsert bulk --sobject Account --file accounts.csv --external-id Id --target-org myorg

# Check bulk job status
sf data bulk status --job-id <job-id> --target-org myorg
```

### Schema & Metadata

```bash
# Describe an object (get fields)
sf sobject describe --sobject Account --target-org myorg

# List all objects
sf sobject list --target-org myorg

# Get field details
sf sobject describe --sobject Opportunity --target-org myorg | jq '.fields[] | {name, type, label}'
```

## Common SOQL Patterns

### Pipeline Report

```sql
SELECT StageName, COUNT(Id) NumDeals, SUM(Amount) TotalValue
FROM Opportunity
WHERE IsClosed = false
GROUP BY StageName
```

### Recent Activities

```sql
SELECT Id, Subject, WhoId, WhatId, ActivityDate
FROM Task
WHERE OwnerId = '<user-id>'
AND ActivityDate >= LAST_N_DAYS:7
ORDER BY ActivityDate DESC
```

### Contacts by Account

```sql
SELECT Account.Name, Id, Name, Email, Title
FROM Contact
WHERE Account.Name = 'Acme Corp'
```

### Open Cases

```sql
SELECT Id, CaseNumber, Subject, Status, Priority, CreatedDate
FROM Case
WHERE IsClosed = false
ORDER BY Priority, CreatedDate
```

### Leads by Status

```sql
SELECT Status, COUNT(Id) Total
FROM Lead
WHERE IsConverted = false
GROUP BY Status
```

## REST API (Alternative)

For operations not covered by CLI, use curl with the REST API:

```bash
# Set variables
INSTANCE_URL="https://yourorg.salesforce.com"
ACCESS_TOKEN="$SALESFORCE_ACCESS_TOKEN"

# Query via REST
curl -s "$INSTANCE_URL/services/data/v59.0/query?q=SELECT+Id,Name+FROM+Account+LIMIT+5" \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json"

# Create record via REST
curl -s "$INSTANCE_URL/services/data/v59.0/sobjects/Contact" \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"FirstName":"Test","LastName":"User","Email":"test@example.com"}'
```

## Error Handling

- **INVALID_SESSION_ID**: Token expired. Re-authenticate with `sf org login web`
- **MALFORMED_QUERY**: Check SOQL syntax. Use single quotes for strings.
- **ENTITY_IS_DELETED**: Record was deleted. Query to verify before updating.
- **REQUIRED_FIELD_MISSING**: Check object schema for required fields.

## Tips

1. **Use aliases**: Set `--alias` when logging in, then use `--target-org alias`
2. **JSON output**: Add `--json` flag for programmatic parsing
3. **Dry run**: Use `--dry-run` flag on bulk operations to preview
4. **Field names**: Use API names (e.g., `FirstName`), not labels (e.g., "First Name")
5. **Date format**: Use `YYYY-MM-DD` for dates, `YYYY-MM-DDThh:mm:ssZ` for datetimes

## Limitations

- Bulk operations have daily API limits (varies by Salesforce edition)
- Some objects (e.g., ContentDocument) have special handling requirements
- Complex queries may hit governor limits

## [Additional Markdown]

### README.md

Salesforce Skill for Moltbot
A comprehensive Salesforce CRM skill for Moltbot that enables chat-based management of contacts, accounts, opportunities, leads, cases, and more.
Features

Query records via SOQL with table or JSON output
Create/Update/Delete contacts, accounts, opportunities, leads, cases
Pipeline reporting - stage summaries, closing soon, stale leads
Task management - log calls, view open tasks
Bulk operations - import/export via CSV
Helper script with common workflows

Installation
Option 1: Install from ClawdHub (when published)
bashnpx clawdhub@latest install salesforce
Option 2: Manual Installation

Copy the skill folder to your Moltbot workspace:

bash# For workspace-specific
cp -r salesforce-skill ~/.clawdbot/workspace/skills/salesforce

# Or for all agents
cp -r salesforce-skill ~/.clawdbot/skills/salesforce

Make the helper script executable:

bashchmod +x ~/.clawdbot/skills/salesforce/salesforce-helper.sh
Prerequisites
1. Install Salesforce CLI
```bash# via npm (recommended)
npm install -g @salesforce/cli
```
# or via Homebrew
brew install salesforce-cli
2. Authenticate to Salesforce
```bash# Interactive (opens browser)
sf org login web --alias myorg
```
# Headless (for servers)\
```
sf org login jwt \
  --client-id <consumer_key> \
  --jwt-key-file <path_to_key.pem> \
  --username <your_username> \
  --alias myorg
```
3. Configure Moltbot (optional)
Add to ~/.clawdbot/moltbot.json:
```
json{
  "skills": {
    "entries": {
      "salesforce": {
        "enabled": true,
        "env": {
          "SALESFORCE_TARGET_ORG": "myorg"
        }
      }
    }
  }
}
```
Usage Examples
Via chat with Moltbot:

"Show me the pipeline summary"
"Find contacts at Acme Corp"
"Create a lead for John Smith at NewCo, email john@newco.com"
"What opportunities are closing this month?"
"Update opportunity 006xxx to Negotiation stage"
"Log a call with contact 003xxx - discussed Q2 roadmap"
"Show me stale leads older than 30 days"

File Structure
salesforce/
├── SKILL.md              # Main skill definition (required)
├── salesforce-helper.sh  # Helper script for common operations
└── README.md             # This file
Publishing to ClawdHub

Fork and clone the moltbot/skills repo
Add your skill to skills/<your-username>/salesforce/
Submit a PR

Or use the ClawdHub CLI:
bashcd salesforce-skill
clawdhub publish
Customization
Add Custom Objects
Edit SKILL.md to add instructions for custom Salesforce objects:
### Query Custom Object
```bash
sf data query --query "SELECT Id, Name, Custom_Field__c FROM Custom_Object__c" --target-org myorg
```
Add Workflow Automation
Create additional helper functions in salesforce-helper.sh for your specific workflows.
Troubleshooting
ErrorSolutionsf: command not foundInstall Salesforce CLIINVALID_SESSION_IDRe-authenticate with sf org login webNo target-orgSet default with sf config set target-org myorg
License
MIT
Contributing
PRs welcome! Please test with a Salesforce Developer Edition org before submitting.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lucas-riverbi",
  "slug": "salesforce-skill",
  "displayName": "Salesforce Skill",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769720259338,
    "commit": "https://github.com/clawdbot/skills/commit/40ba658edd3370466c09131a4386f296c3b069bd"
  },
  "history": []
}
```

### scripts/salesforce-helper.sh

```shell
#!/usr/bin/env bash
# salesforce-helper.sh - Common Salesforce operations for Moltbot
# Place in skill folder and reference via {baseDir}/salesforce-helper.sh

set -euo pipefail

COMMAND="${1:-help}"
shift || true

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Get target org from env or default
TARGET_ORG="${SALESFORCE_TARGET_ORG:-}"
if [[ -n "$TARGET_ORG" ]]; then
    ORG_FLAG="--target-org $TARGET_ORG"
else
    ORG_FLAG=""
fi

case "$COMMAND" in
    # PIPELINE & REPORTING
    pipeline)
        echo -e "${GREEN}📊 Pipeline Summary${NC}"
        sf data query --query "
            SELECT StageName, COUNT(Id) Deals, SUM(Amount) TotalValue
            FROM Opportunity
            WHERE IsClosed = false
            GROUP BY StageName
            ORDER BY StageName
        " $ORG_FLAG --result-format table
        ;;

    pipeline-this-month)
        echo -e "${GREEN}📊 This Month's Pipeline${NC}"
        sf data query --query "
            SELECT StageName, COUNT(Id) Deals, SUM(Amount) TotalValue
            FROM Opportunity
            WHERE IsClosed = false AND CloseDate = THIS_MONTH
            GROUP BY StageName
        " $ORG_FLAG --result-format table
        ;;

    closing-soon)
        DAYS="${1:-14}"
        echo -e "${GREEN}🎯 Opportunities Closing in Next $DAYS Days${NC}"
        sf data query --query "
            SELECT Name, Account.Name, Amount, StageName, CloseDate, Owner.Name
            FROM Opportunity
            WHERE IsClosed = false AND CloseDate = NEXT_N_DAYS:$DAYS
            ORDER BY CloseDate
        " $ORG_FLAG --result-format table
        ;;

    # CONTACTS
    contacts)
        LIMIT="${1:-20}"
        echo -e "${GREEN}👥 Recent Contacts (limit $LIMIT)${NC}"
        sf data query --query "
            SELECT Id, Name, Email, Phone, Account.Name, Title
            FROM Contact
            ORDER BY CreatedDate DESC
            LIMIT $LIMIT
        " $ORG_FLAG --result-format table
        ;;

    search-contacts)
        SEARCH="${1:-}"
        if [[ -z "$SEARCH" ]]; then
            echo -e "${RED}Usage: search-contacts <name or email>${NC}"
            exit 1
        fi
        echo -e "${GREEN}🔍 Searching Contacts: $SEARCH${NC}"
        sf data query --query "
            SELECT Id, Name, Email, Phone, Account.Name
            FROM Contact
            WHERE Name LIKE '%$SEARCH%' OR Email LIKE '%$SEARCH%'
            LIMIT 25
        " $ORG_FLAG --result-format table
        ;;

    create-contact)
        FIRST="${1:-}"
        LAST="${2:-}"
        EMAIL="${3:-}"
        ACCOUNT_ID="${4:-}"

        if [[ -z "$FIRST" || -z "$LAST" ]]; then
            echo -e "${RED}Usage: create-contact <first> <last> [email] [account_id]${NC}"
            exit 1
        fi

        VALUES="FirstName='$FIRST' LastName='$LAST'"
        [[ -n "$EMAIL" ]] && VALUES="$VALUES Email='$EMAIL'"
        [[ -n "$ACCOUNT_ID" ]] && VALUES="$VALUES AccountId='$ACCOUNT_ID'"

        echo -e "${GREEN}➕ Creating Contact: $FIRST $LAST${NC}"
        sf data create record --sobject Contact --values "$VALUES" $ORG_FLAG --json
        ;;

    # ACCOUNTS
    accounts)
        LIMIT="${1:-20}"
        echo -e "${GREEN}🏢 Recent Accounts (limit $LIMIT)${NC}"
        sf data query --query "
            SELECT Id, Name, Industry, Website, Phone, BillingCity
            FROM Account
            ORDER BY CreatedDate DESC
            LIMIT $LIMIT
        " $ORG_FLAG --result-format table
        ;;

    search-accounts)
        SEARCH="${1:-}"
        if [[ -z "$SEARCH" ]]; then
            echo -e "${RED}Usage: search-accounts <name>${NC}"
            exit 1
        fi
        echo -e "${GREEN}🔍 Searching Accounts: $SEARCH${NC}"
        sf data query --query "
            SELECT Id, Name, Industry, Website, (SELECT Name, Email FROM Contacts LIMIT 5)
            FROM Account
            WHERE Name LIKE '%$SEARCH%'
            LIMIT 25
        " $ORG_FLAG --result-format table
        ;;

    # OPPORTUNITIES
    opportunities)
        LIMIT="${1:-20}"
        echo -e "${GREEN}💰 Recent Opportunities (limit $LIMIT)${NC}"
        sf data query --query "
            SELECT Id, Name, Account.Name, Amount, StageName, CloseDate, Probability
            FROM Opportunity
            WHERE IsClosed = false
            ORDER BY CloseDate
            LIMIT $LIMIT
        " $ORG_FLAG --result-format table
        ;;

    update-opp-stage)
        OPP_ID="${1:-}"
        STAGE="${2:-}"

        if [[ -z "$OPP_ID" || -z "$STAGE" ]]; then
            echo -e "${RED}Usage: update-opp-stage <opportunity_id> <stage_name>${NC}"
            echo "Common stages: Prospecting, Qualification, 'Needs Analysis', 'Proposal/Price Quote', 'Negotiation/Review', 'Closed Won', 'Closed Lost'"
            exit 1
        fi

        echo -e "${GREEN}📝 Updating Opportunity $OPP_ID to stage: $STAGE${NC}"
        sf data update record --sobject Opportunity --record-id "$OPP_ID" --values "StageName='$STAGE'" $ORG_FLAG --json
        ;;

    # LEADS
    leads)
        LIMIT="${1:-20}"
        echo -e "${GREEN}🎯 Open Leads (limit $LIMIT)${NC}"
        sf data query --query "
            SELECT Id, Name, Company, Email, Status, LeadSource, CreatedDate
            FROM Lead
            WHERE IsConverted = false
            ORDER BY CreatedDate DESC
            LIMIT $LIMIT
        " $ORG_FLAG --result-format table
        ;;

    stale-leads)
        DAYS="${1:-30}"
        echo -e "${YELLOW}⚠️ Leads Not Touched in $DAYS Days${NC}"
        sf data query --query "
            SELECT Id, Name, Company, Email, Status, LastModifiedDate
            FROM Lead
            WHERE IsConverted = false AND LastModifiedDate < LAST_N_DAYS:$DAYS
            ORDER BY LastModifiedDate
        " $ORG_FLAG --result-format table
        ;;

    create-lead)
        FIRST="${1:-}"
        LAST="${2:-}"
        COMPANY="${3:-}"
        EMAIL="${4:-}"

        if [[ -z "$FIRST" || -z "$LAST" || -z "$COMPANY" ]]; then
            echo -e "${RED}Usage: create-lead <first> <last> <company> [email]${NC}"
            exit 1
        fi

        VALUES="FirstName='$FIRST' LastName='$LAST' Company='$COMPANY' Status='Open - Not Contacted'"
        [[ -n "$EMAIL" ]] && VALUES="$VALUES Email='$EMAIL'"

        echo -e "${GREEN}➕ Creating Lead: $FIRST $LAST at $COMPANY${NC}"
        sf data create record --sobject Lead --values "$VALUES" $ORG_FLAG --json
        ;;

    # CASES
    cases)
        LIMIT="${1:-20}"
        echo -e "${GREEN}📋 Open Cases (limit $LIMIT)${NC}"
        sf data query --query "
            SELECT Id, CaseNumber, Subject, Status, Priority, Account.Name, CreatedDate
            FROM Case
            WHERE IsClosed = false
            ORDER BY Priority, CreatedDate
            LIMIT $LIMIT
        " $ORG_FLAG --result-format table
        ;;

    create-case)
        SUBJECT="${1:-}"
        ACCOUNT_ID="${2:-}"
        PRIORITY="${3:-Medium}"

        if [[ -z "$SUBJECT" ]]; then
            echo -e "${RED}Usage: create-case <subject> [account_id] [priority]${NC}"
            exit 1
        fi

        VALUES="Subject='$SUBJECT' Status='New' Priority='$PRIORITY'"
        [[ -n "$ACCOUNT_ID" ]] && VALUES="$VALUES AccountId='$ACCOUNT_ID'"

        echo -e "${GREEN}➕ Creating Case: $SUBJECT${NC}"
        sf data create record --sobject Case --values "$VALUES" $ORG_FLAG --json
        ;;

    # TASKS & ACTIVITIES
    my-tasks)
        echo -e "${GREEN}✅ My Open Tasks${NC}"
        sf data query --query "
            SELECT Id, Subject, WhoId, WhatId, ActivityDate, Priority, Status
            FROM Task
            WHERE IsClosed = false
            ORDER BY ActivityDate
            LIMIT 25
        " $ORG_FLAG --result-format table
        ;;

    log-call)
        SUBJECT="${1:-}"
        CONTACT_ID="${2:-}"
        NOTES="${3:-}"

        if [[ -z "$SUBJECT" ]]; then
            echo -e "${RED}Usage: log-call <subject> [contact_id] [notes]${NC}"
            exit 1
        fi

        VALUES="Subject='$SUBJECT' Status='Completed' Priority='Normal' ActivityDate='$(date +%Y-%m-%d)' Type='Call'"
        [[ -n "$CONTACT_ID" ]] && VALUES="$VALUES WhoId='$CONTACT_ID'"
        [[ -n "$NOTES" ]] && VALUES="$VALUES Description='$NOTES'"

        echo -e "${GREEN}📞 Logging Call: $SUBJECT${NC}"
        sf data create record --sobject Task --values "$VALUES" $ORG_FLAG --json
        ;;

    # UTILITY
    query)
        SOQL="${1:-}"
        if [[ -z "$SOQL" ]]; then
            echo -e "${RED}Usage: query <SOQL query>${NC}"
            exit 1
        fi
        sf data query --query "$SOQL" $ORG_FLAG --result-format table
        ;;

    query-json)
        SOQL="${1:-}"
        if [[ -z "$SOQL" ]]; then
            echo -e "${RED}Usage: query-json <SOQL query>${NC}"
            exit 1
        fi
        sf data query --query "$SOQL" $ORG_FLAG --result-format json
        ;;

    describe)
        OBJECT="${1:-}"
        if [[ -z "$OBJECT" ]]; then
            echo -e "${RED}Usage: describe <object_name>${NC}"
            echo "Common objects: Account, Contact, Opportunity, Lead, Case, Task"
            exit 1
        fi
        sf sobject describe --sobject "$OBJECT" $ORG_FLAG
        ;;

    fields)
        OBJECT="${1:-}"
        if [[ -z "$OBJECT" ]]; then
            echo -e "${RED}Usage: fields <object_name>${NC}"
            exit 1
        fi
        echo -e "${GREEN}📋 Fields for $OBJECT${NC}"
        sf sobject describe --sobject "$OBJECT" $ORG_FLAG --json | jq -r '.result.fields[] | "\(.name)\t\(.type)\t\(.label)"' | column -t -s $'\t'
        ;;

    orgs)
        echo -e "${GREEN}🔗 Connected Orgs${NC}"
        sf org list
        ;;

    status)
        echo -e "${GREEN}ℹ️ Current Org Status${NC}"
        sf org display $ORG_FLAG
        ;;

    help|*)
        echo -e "${GREEN}Salesforce Helper Commands${NC}"
        echo ""
        echo "PIPELINE & REPORTING:"
        echo "  pipeline              - Show open pipeline by stage"
        echo "  pipeline-this-month   - Pipeline closing this month"
        echo "  closing-soon [days]   - Opportunities closing soon (default: 14 days)"
        echo ""
        echo "CONTACTS:"
        echo "  contacts [limit]      - List recent contacts"
        echo "  search-contacts <q>   - Search contacts by name/email"
        echo "  create-contact <first> <last> [email] [account_id]"
        echo ""
        echo "ACCOUNTS:"
        echo "  accounts [limit]      - List recent accounts"
        echo "  search-accounts <q>   - Search accounts by name"
        echo ""
        echo "OPPORTUNITIES:"
        echo "  opportunities [limit] - List open opportunities"
        echo "  update-opp-stage <id> <stage>"
        echo ""
        echo "LEADS:"
        echo "  leads [limit]         - List open leads"
        echo "  stale-leads [days]    - Leads not touched (default: 30 days)"
        echo "  create-lead <first> <last> <company> [email]"
        echo ""
        echo "CASES:"
        echo "  cases [limit]         - List open cases"
        echo "  create-case <subject> [account_id] [priority]"
        echo ""
        echo "TASKS:"
        echo "  my-tasks              - List my open tasks"
        echo "  log-call <subject> [contact_id] [notes]"
        echo ""
        echo "UTILITY:"
        echo "  query <SOQL>          - Run arbitrary SOQL (table format)"
        echo "  query-json <SOQL>     - Run SOQL (JSON format)"
        echo "  describe <object>     - Describe object schema"
        echo "  fields <object>       - List fields for object"
        echo "  orgs                  - List connected orgs"
        echo "  status                - Show current org status"
        echo ""
        echo "Set SALESFORCE_TARGET_ORG env var to specify default org"
        ;;
esac
```

