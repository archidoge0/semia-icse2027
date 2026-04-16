---
name: attio
description: Manage Attio CRM records (companies, people, deals, tasks, notes). Search, create, update records and manage deal pipelines.
metadata: {"moltbot":{"emoji":"📇","requires":{"bins":["attio"],"env":["ATTIO_ACCESS_TOKEN"]}}}
---

# Attio CRM

## Quick Commands

```bash
# Search for records
attio search companies "Acme"
attio search deals "Enterprise"
attio search people "John"

# Get record details by ID
attio get companies "record-uuid"
attio get deals "record-uuid"

# Add a note to a record
attio note companies "record-uuid" "Title" "Note content here"

# List notes on a record
attio notes companies "record-uuid"

# See available fields for a record type
attio fields companies
attio fields deals

# Get select field options (e.g., deal stages)
attio options deals stage
```

## Golden Rules

1. **Discover fields first** - Run `attio fields <type>` before updating records
2. **Check select options** - Run `attio options <type> <field>` for dropdown values
3. **Use internal values** - Select fields use internal names, not display labels
4. **When uncertain, use notes** - Put unstructured data in notes, not record fields
5. **Format data correctly** - Numbers as `85`, arrays as `["Value"]`, booleans as `true/false`

## Workflow Index

Load these references as needed:

- **Company workflows** - `references/company_workflows.md`
- **Deal workflows** - `references/deal_workflows.md`
- **Field guide** - `references/field_guide.md`

## Command Reference

| Command | Description |
|---------|-------------|
| `attio search <type> "<query>"` | Search records |
| `attio get <type> <id>` | Get record details |
| `attio update <type> <id> record_data='{...}'` | Update record |
| `attio create <type> record_data='{...}'` | Create record |
| `attio delete <type> <id>` | Delete record |
| `attio note <type> <id> "<title>" "<content>"` | Add note |
| `attio notes <type> <id>` | List notes |
| `attio fields <type>` | List available fields |
| `attio options <type> <field>` | Get select options |

**Record types:** `companies`, `people`, `deals`, `tasks`

## Common Workflows

### Look up a company
```bash
attio search companies "Acme Corp"
```

### Get deal details
```bash
attio get deals "deal-uuid-here"
```

### Add meeting notes to company
```bash
attio note companies "company-uuid" "Meeting Notes" "Discussed pricing. Follow up next week."
```

### Check deal stages before updating
```bash
attio options deals stage
```

### Update deal stage
```bash
attio update deals "deal-uuid" record_data='{"stage":"negotiation"}'
```

## Pipeline Stages

**Never hard-code stage names.** Always check first:
```bash
attio options deals stage
```

Use the internal value (e.g., `negotiation`), not the display label (e.g., "Negotiation").

## [Additional Markdown]

### README.md

# Attio Moltbot Skill

A [Moltbot](https://docs.molt.bot) skill for managing [Attio CRM](https://attio.com) records. Search, create, and update companies, people, deals, and tasks through natural language.

## Features

- **Record Management**: Search, create, update, and delete CRM records
- **Deal Pipelines**: Progress deals through stages, track activities, close deals
- **Notes**: Add structured notes to any record
- **Field Discovery**: Dynamically discover available fields and options
- **Workflow Guidance**: Built-in best practices to avoid common API errors

## Prerequisites

- [Node.js](https://nodejs.org/) v20+
- [Moltbot](https://docs.molt.bot) installed and configured
- [mcporter](https://docs.molt.bot/tools/mcporter) for MCP server management
- [Attio](https://attio.com) account with API access

## Quick Install

```bash
git clone https://github.com/kesslerio/attio-moltbot-skill.git
cd attio-moltbot-skill
./setup.sh
```

The setup script will:
1. Install `attio-mcp` globally if not present
2. Prompt for your Attio API credentials
3. Configure mcporter to connect to Attio
4. Install the skill to `~/.clawdbot/skills/attio/`

## Manual Setup

### 1. Install attio-mcp

```bash
npm install -g attio-mcp
```

### 2. Get Attio Credentials

1. Go to [Attio API Settings](https://app.attio.com/settings/api-tokens)
2. Create a new API token with appropriate permissions
3. Note your Workspace ID from workspace settings

### 3. Configure mcporter

Create `~/.config/mcporter/servers/attio/config.json`:

```json
{
  "name": "attio",
  "type": "stdio",
  "command": "attio-mcp",
  "args": ["start:stdio"],
  "env": {
    "ATTIO_ACCESS_TOKEN": "your_token_here",
    "ATTIO_WORKSPACE_ID": "your_workspace_id"
  }
}
```

### 4. Install the Skill

```bash
# Clone the repository
git clone https://github.com/kesslerio/attio-moltbot-skill.git

# Symlink to skills directory
ln -sf $(pwd)/attio-moltbot-skill ~/.clawdbot/skills/attio
```

### 5. Restart Moltbot

Restart Moltbot to load the new skill.

## Usage

### Via Moltbot (Natural Language)

```
"Search for companies in Attio"
"Create a deal for Acme Corp worth $50k"
"Add a note to the company about our meeting"
"Move the deal to negotiation stage"
```

### Via mcporter (CLI)

```bash
# Search for companies
mcporter call attio.search_records resource_type=companies query="Acme"

# Get deal details
mcporter call attio.get_record_details resource_type=deals record_id="uuid"

# Create a note
mcporter call attio.create_note resource_type=companies record_id="uuid" title="Meeting" content="..."
```

### Via attio CLI

```bash
# Search
attio search companies "Acme"

# Get record
attio get deals "uuid"

# Add note
attio note companies "uuid" "Title" "Content"

# Check fields
attio fields companies
attio options deals stage
```

## Workflow References

The skill includes detailed workflow guides:

- `references/company_workflows.md` - Find, create, update companies
- `references/deal_workflows.md` - Pipeline management, forecasting, closing
- `references/field_guide.md` - Data types, validation, common errors

## Extending for Your Workspace

This skill provides generic Attio workflows. To add workspace-specific configurations:

1. Create a new skill directory (e.g., `my-crm/`)
2. Add a `SKILL.md` that references this skill
3. Add your specific field lists and custom workflows

Example overlay structure:
```
my-crm/
├── SKILL.md              # References attio skill + your specifics
└── references/
    └── my_fields.md      # Your workspace-specific allowed fields
```

## Troubleshooting

### "attio-mcp not found"

```bash
npm install -g attio-mcp
```

### "Invalid API token"

1. Check your token at https://app.attio.com/settings/api-tokens
2. Verify the token has required permissions
3. Update `~/.config/mcporter/servers/attio/config.json`

### "Field not found"

Run `attio fields <type>` to see available fields for your workspace.

### "Invalid option"

For select fields, run `attio options <type> <field>` to get valid values.

## Links

- [attio-mcp](https://github.com/kesslerio/attio-mcp-server) - The MCP server this skill uses
- [Attio API Docs](https://developers.attio.com/)
- [Moltbot Docs](https://docs.molt.bot)

## License

Apache-2.0

### references/company_workflows.md

# Company Management Workflows

## Contents
- Workflow 1: Find or Create Company
- Workflow 2: Update Company
- Workflow 3: Add Notes to Company
- Quick Tips

---

## Workflow 1: Find or Create Company

**When to use**: Before creating or updating a company to avoid duplicates

**Steps**:

### Step 1: Search by domain (most reliable)
```bash
attio search companies "exact-domain.com"
```

### Step 2: Alternate search by name
```bash
attio search companies "Exact Company Name"
```

### Step 3: Create if not found
```bash
attio create companies record_data='{"name":"Company Name","domains":["company.com"]}'
```

---

## Workflow 2: Update Company

**When to use**: Adding or changing data on an existing company record

**Steps**:

### Step 1: Find the Company
```bash
attio search companies "domain.com"
```

### Step 2: Review Existing Data
```bash
attio get companies "company-uuid"
```

### Step 3: Check Available Fields
```bash
attio fields companies
```

### Step 4: Update Record
```bash
attio update companies "company-uuid" record_data='{"field_name":"value"}'
```

**Important**: Only use fields that exist in your workspace. Run `attio fields companies` first to see what's available.

---

## Workflow 3: Add Notes to Company

**When to use**: Recording unstructured information, meeting notes, research, or data that doesn't fit existing fields

**Steps**:

### Step 1: Find the Company
```bash
attio search companies "Company Name"
```

### Step 2: Add Note
```bash
attio note companies "company-uuid" "Note Title" "Note content here"
```

**Example - Meeting Notes**:
```bash
attio note companies "uuid" "Sales Call - Jan 2025" "Discussed pricing options. Decision maker: CEO. Follow up next week with proposal."
```

**Example - Research**:
```bash
attio note companies "uuid" "Company Research" "Industry: Healthcare\nEmployee Count: ~50\nKey Contact: Jane Doe (VP Sales)"
```

---

## Quick Tips

1. **Always search before creating** - Avoid duplicates by searching first
2. **Use notes for uncertainty** - When unsure if a field exists, use notes
3. **Discover fields first** - Run `attio fields companies` before updating
4. **Format data correctly** - Numbers as `85`, arrays as `["Value"]`, booleans as `true`
5. **Check select options** - For dropdown fields, run `attio options companies <field>`

### references/deal_workflows.md

# Deal Management Workflows

## Contents
- Workflow 1: Create Opportunity
- Workflow 2: Progress Stage
- Workflow 3: Track Activities
- Workflow 4: Update Forecast
- Workflow 5: Close Deal
- Quick Reference

---

**Important**: Always run `attio options deals stage` to get valid pipeline stages for your workspace. Stage names vary by workspace configuration.

---

## Workflow 1: Create Opportunity

**When**: Converting a lead to an active deal

**Steps**:

### Step 1: Find the associated company
```bash
attio search companies "domain.com"
```

### Step 2: Check available deal fields
```bash
attio fields deals
```

### Step 3: Check pipeline stages
```bash
attio options deals stage
```

### Step 4: Create the deal
```bash
attio create deals record_data='{"name":"Company Name - Q1 Deal","stage":"qualified","value":50000}'
```

### Step 5: Add context note
```bash
attio note deals "deal-uuid" "Opportunity Context" "Qualified from demo. Primary interest: X. Timeline: 2-4 weeks."
```

**Common Fields** (verify with `attio fields deals`):
- `name` - Deal name (required)
- `stage` - Pipeline stage (required)
- `value` - Deal value
- `owner` - Assigned owner
- `associated_company` - Linked company ID

---

## Workflow 2: Progress Stage

**When**: Moving deal through pipeline stages

**Steps**:

### Step 1: Get current deal details
```bash
attio get deals "deal-uuid"
```

### Step 2: Check valid stages
```bash
attio options deals stage
```

### Step 3: Update stage
```bash
attio update deals "deal-uuid" record_data='{"stage":"demo_completed"}'
```

### Step 4: Document the change
```bash
attio note deals "deal-uuid" "Stage Update: Demo Completed" "Demo went well. Decision maker engaged. Next: send proposal."
```

**Best Practices**:
- Use exact stage values from `attio options deals stage`
- Update probability alongside stage changes
- Document reason for progression

---

## Workflow 3: Track Activities

**When**: Recording meetings, calls, or interactions

**Steps**:

### Step 1: Add activity note
```bash
attio note deals "deal-uuid" "Discovery Call - 2025-01-15" "Attendees: Jane (CEO), John (VP Sales)\n\nDiscussion: Current challenges, timeline, budget\n\nNext Steps: Send proposal by Friday"
```

### Step 2: Update deal fields if needed
```bash
attio update deals "deal-uuid" record_data='{"close_probability":40}'
```

**Note Format Suggestions**:
- Include date in title
- List attendees
- Summarize key discussion points
- Document next steps

---

## Workflow 4: Update Forecast

**When**: Adjusting probability or expected close date

**Steps**:

### Step 1: Review current state
```bash
attio get deals "deal-uuid"
```

### Step 2: Update forecast fields
```bash
attio update deals "deal-uuid" record_data='{"close_probability":65,"value":55000}'
```

### Step 3: Document changes
```bash
attio note deals "deal-uuid" "Forecast Update" "Previous: 40%, $50K\nUpdated: 65%, $55K\nReason: Strong demo, CEO approval"
```

---

## Workflow 5: Close Deal

**When**: Marking deal as won or lost

### For Won Deals:

```bash
# Check won stage name
attio options deals stage

# Update to won
attio update deals "deal-uuid" record_data='{"stage":"won","close_probability":100}'

# Create win summary
attio note deals "deal-uuid" "Deal Won" "Close Date: 2025-01-15\nFinal Value: $55,000\nKey Factors: Strong ROI, quick timeline"
```

### For Lost Deals:

```bash
# Check lost stage and lost_reason options
attio options deals stage
attio options deals lost_reason

# Update to lost (lost_reason is often multi-select - use array)
attio update deals "deal-uuid" record_data='{"stage":"lost","lost_reason":["pricing"]}'

# Create loss analysis
attio note deals "deal-uuid" "Deal Lost - Analysis" "Reason: Budget constraints\nDetails: Approved for next quarter\nFuture: Re-engage in March"
```

**Important**: `lost_reason` is typically multi-select. Wrap values in array: `["pricing", "timing"]`

---

## Quick Reference

**Before any deal operation, run:**
```bash
attio fields deals          # See all available fields
attio options deals stage   # See pipeline stages
```

**Critical Rules**:
- Use API slugs (e.g., `demo_completed`), not display names (e.g., "Demo Completed")
- Multi-select fields need arrays: `["value1", "value2"]`
- Required fields typically: `name`, `stage`

### references/field_guide.md

# Field Validation & Formatting Guide

## Golden Rule

**When uncertain about a field, use notes instead of record updates.**

```bash
# Safe: Always works
attio note companies "uuid" "Additional Info" "Industry: Healthcare\nEmployee Count: 50"

# Risky: May fail if field doesn't exist
attio update companies "uuid" record_data='{"industry":"Healthcare"}'
```

---

## Discover Fields First

Before updating any record, check what fields exist:

```bash
# List all fields for a record type
attio fields companies
attio fields deals
attio fields people

# Get options for select/dropdown fields
attio options companies lead_status
attio options deals stage
```

---

## Data Type Formatting

| Type | Correct | Wrong |
|------|---------|-------|
| **Number** | `85` | `"85"`, `"8.5/10"` |
| **Array** | `["Health Care"]` | `"Health Care"` |
| **Boolean** | `true`, `false` | `"true"`, `"false"` |
| **Select** | `"potential_customer"` | `"Potential Customer"` |

### Array Fields

Many fields require arrays even for single values:

| Field Type | Correct | Wrong |
|------------|---------|-------|
| Multi-select | `["Option A"]` | `"Option A"` |
| Domains | `["example.com"]` | `"example.com"` |
| Email addresses | `["email@co.com"]` | `"email@co.com"` |
| Tags/Categories | `["Tag1", "Tag2"]` | `"Tag1, Tag2"` |
| Linked records | `["record-uuid"]` | `"record-uuid"` |

---

## Select Field Validation

Select/dropdown fields use internal values, not display labels.

**Step 1**: Get field options
```bash
attio options deals stage
```

**Step 2**: Use the internal value
```
Output shows:
  Display Name: "Demo Completed"
  Internal Value: "demo_completed"
```

**Step 3**: Use internal value in updates
```bash
# Correct
attio update deals "uuid" record_data='{"stage":"demo_completed"}'

# Wrong - will fail
attio update deals "uuid" record_data='{"stage":"Demo Completed"}'
```

---

## Common API Errors

| Error | Cause | Solution |
|-------|-------|----------|
| `"expects array"` | Single value for array field | Wrap in array: `["value"]` |
| `"Invalid option 'X'"` | Wrong select value | Use internal value, not display label |
| `"attribute 'X' not found"` | Field doesn't exist | Run `attio fields <type>` to verify |
| `"invalid type"` | Wrong data type | Check formatting table above |

---

## Relationship Fields

Linking records to other records requires UUIDs:

| Field Type | Format | How to Get IDs |
|------------|--------|----------------|
| Single link | UUID string | `attio search <type> "query"` |
| Multi link | Array of UUIDs | `["uuid1", "uuid2"]` |

**Example**: Link a deal to a company
```bash
# First, find the company
attio search companies "Acme Corp"
# Note the UUID from results

# Then link it
attio update deals "deal-uuid" record_data='{"associated_company":"company-uuid"}'
```

---

## Best Practices

1. **Always discover first** - Run `attio fields <type>` before any update
2. **Check select options** - Run `attio options <type> <field>` for dropdowns
3. **Use internal values** - Select fields use slugs like `demo_completed`, not `"Demo Completed"`
4. **Wrap arrays** - When in doubt, wrap in `["value"]`
5. **Use notes for unknowns** - Put uncertain data in notes, not record fields


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "attio-crm",
  "displayName": "Attio CRM",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769838379845,
    "commit": "https://github.com/clawdbot/skills/commit/7c27ba8cf45e66437305f912997edf14b4f9b256"
  },
  "history": []
}
```

### mcporter/config.json

```json
{
  "name": "attio",
  "type": "stdio",
  "command": "attio-mcp",
  "args": ["start:stdio"],
  "env": {
    "ATTIO_ACCESS_TOKEN": "${ATTIO_ACCESS_TOKEN}",
    "ATTIO_WORKSPACE_ID": "${ATTIO_WORKSPACE_ID}"
  },
  "healthCheck": {
    "type": "stdio",
    "command": "attio-mcp",
    "args": ["--help"]
  }
}
```

### setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MCPORTER_DIR="${HOME}/.config/mcporter/servers/attio"
SKILLS_DIR="${HOME}/.clawdbot/skills"

echo "================================"
echo "Attio Moltbot Skill Setup"
echo "================================"
echo

# Step 1: Check for attio-mcp
echo -e "${YELLOW}Step 1: Checking for attio-mcp...${NC}"
if command -v attio-mcp &> /dev/null; then
    VERSION=$(attio-mcp --version 2>/dev/null || echo "unknown")
    echo -e "${GREEN}Found attio-mcp: ${VERSION}${NC}"
else
    echo -e "${YELLOW}attio-mcp not found. Installing...${NC}"
    npm install -g attio-mcp
    echo -e "${GREEN}Installed attio-mcp${NC}"
fi
echo

# Step 2: Get credentials
echo -e "${YELLOW}Step 2: Configuring credentials...${NC}"

# Try to load from .env file first
if [[ -f "${SCRIPT_DIR}/.env" ]]; then
    echo "Loading credentials from .env file..."
    set -a
    source "${SCRIPT_DIR}/.env"
    set +a
fi

# Prompt for missing credentials
if [[ -z "${ATTIO_ACCESS_TOKEN:-}" ]]; then
    echo "Get your API token from: https://app.attio.com/settings/api-tokens"
    read -rp "Enter ATTIO_ACCESS_TOKEN: " ATTIO_ACCESS_TOKEN
fi

if [[ -z "${ATTIO_WORKSPACE_ID:-}" ]]; then
    echo "Find your workspace ID in Attio workspace settings"
    read -rp "Enter ATTIO_WORKSPACE_ID: " ATTIO_WORKSPACE_ID
fi

if [[ -z "${ATTIO_ACCESS_TOKEN}" || -z "${ATTIO_WORKSPACE_ID}" ]]; then
    echo -e "${RED}Error: Both ATTIO_ACCESS_TOKEN and ATTIO_WORKSPACE_ID are required${NC}"
    exit 1
fi

echo -e "${GREEN}Credentials configured${NC}"
echo

# Step 3: Configure mcporter
echo -e "${YELLOW}Step 3: Configuring mcporter...${NC}"
mkdir -p "${MCPORTER_DIR}"

# Create config with substituted values
cat > "${MCPORTER_DIR}/config.json" << EOF
{
  "name": "attio",
  "type": "stdio",
  "command": "attio-mcp",
  "args": ["start:stdio"],
  "env": {
    "ATTIO_ACCESS_TOKEN": "${ATTIO_ACCESS_TOKEN}",
    "ATTIO_WORKSPACE_ID": "${ATTIO_WORKSPACE_ID}"
  },
  "healthCheck": {
    "type": "stdio",
    "command": "attio-mcp",
    "args": ["--help"]
  }
}
EOF

echo -e "${GREEN}Created ${MCPORTER_DIR}/config.json${NC}"
echo

# Step 4: Install skill
echo -e "${YELLOW}Step 4: Installing Moltbot skill...${NC}"
mkdir -p "${SKILLS_DIR}"

# Remove existing symlink/directory if present
if [[ -L "${SKILLS_DIR}/attio" || -d "${SKILLS_DIR}/attio" ]]; then
    rm -rf "${SKILLS_DIR}/attio"
fi

# Create symlink
ln -sf "${SCRIPT_DIR}" "${SKILLS_DIR}/attio"
echo -e "${GREEN}Linked skill to ${SKILLS_DIR}/attio${NC}"
echo

# Step 5: Validate
echo -e "${YELLOW}Step 5: Validating setup...${NC}"

# Check mcporter
if command -v mcporter &> /dev/null; then
    if mcporter list attio &> /dev/null; then
        echo -e "${GREEN}mcporter: attio server configured${NC}"
    else
        echo -e "${YELLOW}mcporter: server not responding (may need daemon restart)${NC}"
    fi
else
    echo -e "${YELLOW}mcporter not found - install it to use MCP tools${NC}"
fi

# Check skill
if [[ -f "${SKILLS_DIR}/attio/SKILL.md" ]]; then
    echo -e "${GREEN}Skill installed at ${SKILLS_DIR}/attio${NC}"
else
    echo -e "${RED}Error: Skill not properly installed${NC}"
    exit 1
fi

echo
echo "================================"
echo -e "${GREEN}Setup complete!${NC}"
echo "================================"
echo
echo "Next steps:"
echo "  1. Restart Moltbot to load the skill"
echo "  2. Test with: mcporter call attio.search_records resource_type=companies"
echo "  3. In Moltbot: 'Search for companies in Attio'"
echo
echo "Documentation: ${SCRIPT_DIR}/README.md"
```

