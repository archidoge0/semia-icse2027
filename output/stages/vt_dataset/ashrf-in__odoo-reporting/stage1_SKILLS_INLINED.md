---
name: odoo
description: "Query Odoo data including salesperson performance, customer analytics, orders, invoices, CRM, accounting, VAT, inventory, and AR/AP. Generates WhatsApp cards, PDFs, Excel. Use when user explicitly mentions Odoo or asks for Odoo data."
---

# Odoo Financial Intelligence

**Read-only, Evidence-First, Ledger-Based Reports**

## Quick Reference: Common Odoo Models

| Model | What It Contains | Use For |
|-------|------------------|---------|
| `res.users` | Users/Salespeople | Find salesperson by name, get user_id |
| `sale.order` | Sales Orders | Revenue by salesperson, order counts, status |
| `account.move` | Invoices/Journal Entries | Invoice tracking, payments, P&L data |
| `res.partner` | Contacts/Customers | Customer info, top customers by revenue |
| `product.product` | Products | Product sales, inventory |
| `account.account` | Chart of Accounts | Financial reporting, balance sheet |
| `account.move.line` | Journal Lines | Detailed ledger entries |

## Security & Credentials

### Security Model

This skill implements a **defense-in-depth security model**:

1. **User Invocation Required**: This skill CANNOT be invoked autonomously by AI models
2. **Read-Only Enforcement**: All data modifications are blocked at the code level
3. **Credential Isolation**: Credentials stored only in local `.env` file, never transmitted elsewhere
4. **Network Boundaries**: Only connects to user-specified Odoo URL, no external telemetry

### Required Environment Variables

This skill **REQUIRES** Odoo connection credentials stored in `assets/autonomous-cfo/.env`:

| Variable | Description | Secret | Required |
|----------|-------------|--------|----------|
| `ODOO_URL` | Odoo instance URL (e.g., `https://your-odoo.com`) | No | **Yes** |
| `ODOO_DB` | Odoo database name | No | **Yes** |
| `ODOO_USER` | Odoo username/email | No | **Yes** |
| `ODOO_PASSWORD` | Odoo API key (recommended) or password | **Yes** | **Yes** |

**⚠️ CRITICAL**: These credentials are REQUIRED. The skill will not function without them.

**Setup:**
```bash
cd skills/odoo/assets/autonomous-cfo
cp .env.example .env
# Edit .env with your actual credentials
nano .env
```

### API Key vs Password

**For production, use an Odoo API key:**
1. Log into Odoo → Settings → Account Security → API Keys
2. Generate a new key (e.g., "Financial Reports Skill")
3. Use this key as `ODOO_PASSWORD`

**Why API keys?**
- Scoped permissions (can be read-only)
- Can be revoked independently
- Don't expose your main password
- Better audit trail in Odoo

### Authentication Methods

**XML-RPC (Legacy, default):**
- Password/API key sent in XML-RPC request body
- Supported by all Odoo versions

**JSON-RPC (Odoo 19+):**
- API key sent as `Authorization: Bearer <api_key>` header
- More efficient for large datasets
- Use `ODOO_RPC_BACKEND=json2` to enable

### Model Invocation Policy

**🚫 Model invocation is STRICTLY DISABLED.**

Per `skill.json`:
```json
"modelInvocation": {
  "disabled": true,
  "requiresUserInvocation": true
}
```

This means:
- AI models CANNOT invoke this skill automatically
- User MUST explicitly request Odoo operations
- Every invocation requires user intent

### Read-Only Enforcement

**⚠️ IMPORTANT: Client-Side Enforcement Limitation**

The skill implements **client-side** read-only enforcement. This means:
- Mutating methods are blocked in the Python code
- Blocked methods raise `PermissionError` if called
- However, a modified or compromised client could bypass this

**For Production Security:**
1. **Use a read-only Odoo user** (recommended)
2. Don't give modify permissions to the API key's user
3. Review Odoo access logs regularly

**Blocked Methods:**
- `create`, `write`, `unlink` (CRUD operations)
- `copy` (duplicate records)
- `action_post`, `action_confirm`, `button_validate` (workflow actions)

**Allowed Methods (Read-Only):**
- `search`, `search_read`, `read` (data retrieval)
- `search_count`, `fields_get` (metadata)
- `name_search`, `context_get`, `default_get` (helpers)

Attempting to call blocked methods raises `PermissionError`.

### Data Handling & Privacy

- **No Data Exfiltration:** Reports generated locally in `assets/autonomous-cfo/output/`
- **No Telemetry:** No usage data sent to external servers
- **Network Isolation:** Only connects to `ODOO_URL` specified in `.env`
- **Credential Security:** Password/API key never logged or displayed
- **Local Processing:** All chart generation, PDF creation happens locally

### Output Security

All outputs are local files only:
- `output/pdf_reports/` - PDF reports
- `output/whatsapp_cards/` - PNG image cards  
- `output/charts/` - Chart images
- `output/excel/` - Excel spreadsheets

No cloud upload, no external sharing, no data leaves your machine except to your specified Odoo instance.

### Installation

The skill requires a Python virtual environment with specific packages:

```bash
cd skills/odoo/assets/autonomous-cfo
./install.sh
```

Or manually:
```bash
cd skills/odoo/assets/autonomous-cfo
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
```

**Dependencies:** `requests`, `matplotlib`, `pillow`, `fpdf2`, `openpyxl`

## Critical Rules

1. **NEVER assume** - Always ask clarifying questions before generating reports
2. **Multi-company check** - If multiple companies exist, ASK which one to use
3. **Ledger-based** - Use Chart of Accounts and journal entries (account.move.line), not just invoice summaries
4. **Verify periods** - Confirm date ranges with user before running
5. **No silent defaults** - Every assumption must be confirmed

## Before Any Report, Ask:

1. "Which company should I use?" (if multiple exist)
2. "What period? (from/to dates)"
3. "Which accounts or account types to include?"
4. "Any specific breakdown needed?" (by account, by partner, by journal, etc.)
5. "Output format preference?" (PDF, WhatsApp cards, or both)

## Entrypoint

Uses the venv with fpdf2, matplotlib, pillow for proper PDF/chart generation:

```bash
./skills/odoo/assets/autonomous-cfo/venv/bin/python ./skills/odoo/assets/autonomous-cfo/src/tools/cfo_cli.py <command>
```

Or from the skill directory:
```bash
cd skills/odoo/assets/autonomous-cfo && ./venv/bin/python src/tools/cfo_cli.py <command>
```

## Chart of Accounts Based Reporting

Reports should be built from:
- `account.account` - Chart of Accounts structure (code, name, type, internal_group)
- `account.move.line` - Journal entry lines (debit, credit, account_id, date)
- `account.journal` - Source journals (type: sale, purchase, cash, bank, general)

### Account Internal Groups
- **ASSET** - Assets (current, non-current, cash, receivables)
- **LIABILITY** - Liabilities (payables, taxes, accrued)
- **EQUITY** - Owner's equity
- **INCOME** - Revenue accounts
- **EXPENSE** - Cost and expense accounts
- **OFF_BALANCE** - Off-balance sheet accounts

### Common Account Types
- `asset_cash` - Bank and cash accounts
- `asset_receivable` - Accounts receivable
- `asset_current` - Current assets
- `liability_payable` - Accounts payable
- `income` - Revenue
- `expense` - Expenses

### Special Equity Types (Odoo-Specific)
- `equity` - Standard equity accounts (share capital, retained earnings)
- `equity_unaffected` - **Suspense account** for undistributed profits/losses (e.g., 999999)

**CRITICAL for Balance Sheet:**
Odoo's `equity_unaffected` is a SUSPENSE account. Do NOT use its ledger balance directly.

**Correct Equity Calculation:**
1. **Equity Proper** (type: `equity`) - Use ledger balance (credit - debit)
2. **Retained Earnings** (prior years) - Ledger balance from `equity_unaffected`
3. **Current Year Earnings** - Compute real-time: Income - Expenses

```
Total Equity = Equity Proper + Retained Earnings + Current Year Earnings
```

Where Current Year Earnings = Σ(income credit-debit) - Σ(expense debit-credit)

**Why this matters:** Odoo computes Current Year Earnings in real-time on the Balance Sheet. Using only the `equity_unaffected` ledger balance will cause the balance sheet to NOT balance.

## Automatic Reporting Standard Detection

The skill automatically detects the company's accounting standard based on country/jurisdiction and formats reports accordingly.

**Supported Standards:**
| Standard | Jurisdiction | Notes |
|----------|--------------|-------|
| IFRS | International | Default for most countries |
| US GAAP | United States | SEC registrants |
| Ind-AS | India | Indian GAAP converged with IFRS |
| UK GAAP | United Kingdom | FRS 102 |
| SOCPA | Saudi Arabia | IFRS adopted |
| EU IFRS | European Union | IAS Regulation |
| CAS | China | Chinese Accounting Standards |
| JGAAP | Japan | Japanese GAAP |
| ASPE | Canada | Private enterprises |
| AASB | Australia | Australian standards |

**Detection Logic:**
1. Query company's country from `res.company`
2. Map country code to reporting standard
3. Apply standard-specific formatting:
   - Number format (1,234.56 vs 1.234,56)
   - Negative display ((123) vs -123)
   - Date format (DD/MM/YYYY vs MM/DD/YYYY)
   - Statement titles (Balance Sheet vs Statement of Financial Position)
   - Cash flow method (indirect vs direct)

**Override:**
```python
# Force a specific standard
reporter.generate(..., standard="US_GAAP")
```

## Commands

### Sales & CRM Queries

```bash
# Salesperson performance - use direct RPC for flexibility
./venv/bin/python -c "
from src.visualizers.whatsapp_cards import WhatsAppCardGenerator
# Query sale.order by user_id, aggregate by month/status
# Generate cards with generate_kpi_card() and generate_comparison_card()
"

# Example RPC query for salesperson:
# - sale.order (user_id, amount_total, state, date_order)
# - account.move (invoice_user_id, amount_total, payment_state)
# - res.users (salesperson info)
# - res.partner (customer info)
```

### Pre-built Reports

```bash
# Financial Health - cash flow, liquidity, burn rate, runway
cfo_cli.py health --from YYYY-MM-DD --to YYYY-MM-DD --company-id ID

# Revenue Analytics - MoM trends, top customers
cfo_cli.py revenue --from YYYY-MM-DD --to YYYY-MM-DD --company-id ID

# AR/AP Aging - overdue buckets
cfo_cli.py aging --as-of YYYY-MM-DD --company-id ID

# Expense Breakdown - by vendor/category
cfo_cli.py expenses --from YYYY-MM-DD --to YYYY-MM-DD --company-id ID

# Executive Summary - one-page CFO snapshot
cfo_cli.py executive --from YYYY-MM-DD --to YYYY-MM-DD --company-id ID
```

### Direct RPC Queries (Advanced)

For sales/CRM data not covered by pre-built commands, use direct RPC:

```python
# Query sales orders by salesperson
orders = jsonrpc('sale.order', 'search_read',
    [[('user_id', '=', SALESPERSON_ID)]],
    {'fields': ['name', 'partner_id', 'amount_total', 'state', 'date_order']})

# Query invoices by salesperson
invoices = jsonrpc('account.move', 'search_read',
    [[('invoice_user_id', '=', SALESPERSON_ID), ('move_type', '=', 'out_invoice')]],
    {'fields': ['name', 'partner_id', 'amount_total', 'payment_state']})

# Find salesperson by name
users = jsonrpc('res.users', 'search_read',
    [[('name', 'ilike', 'name_here')]],
    {'fields': ['id', 'name', 'login']})
```

### Ad-hoc Reports

```bash
# Custom comparison
cfo_cli.py adhoc --from YYYY-MM-DD --to YYYY-MM-DD --metric-a "revenue" --metric-b "expenses"

# Examples:
cfo_cli.py adhoc --metric-a "cash in" --metric-b "cash out"
cfo_cli.py adhoc --metric-a "direct expenses" --metric-b "indirect expenses"
```

### Output Formats

```bash
--output whatsapp   # Dark theme 1080x1080 PNG cards
--output pdf        # Light theme A4 PDF
--output excel      # Excel workbook (.xlsx)
--output both       # PDF + WhatsApp cards
--output all        # PDF + Excel + WhatsApp cards
```

## Automatic Visualizations

**Reports always include appropriate visualizations by default:**

| Report | Auto-Included Charts |
|--------|---------------------|
| Financial Health | Cash position, burn rate trend, runway |
| Revenue | MoM trend, top customers, growth KPI |
| AR/AP Aging | Aging buckets pie, overdue highlights |
| Expenses | Category breakdown, trend, top vendors |
| Executive | All KPI cards, summary charts |
| Balance Sheet | Asset/liability composition |
| P&L | Revenue vs expense, margin trend |
| Cash Flow | Operating breakdown, cash trend |

**Rule:** If visualization makes the report clearer, include it automatically. Never ask "do you want charts?" — just add them.

## Interactive Param Collection

If required params are missing, the skill will ask:

1. **Company:** "Which company?" (list available options)
2. **Period:** "What period? (e.g., 'last month', 'Q4 2024', custom dates)"
3. **Accounts:** "Which accounts or groups?" (e.g., 'all income', 'bank accounts only')
4. **Breakdown:** "Group by? (Month, Customer, Category, Account)"
5. **Output:** "Output format? (WhatsApp cards, PDF, Both)"

## How to Use in Chat

Just ask naturally:

**Sales & CRM:**
- "How is [name] salesperson performance?"
- "Show me top customers for [salesperson]"
- "Compare sales team performance"
- "Which salesperson has the most orders?"

**Financial Reports:**
- "Give me a financial health report for last quarter"
- "Show revenue vs expenses for the past 6 months"
- "What's my AR aging?"
- "Generate an executive summary for this month"
- "Show me profit & loss statement based on chart of accounts"

**General Queries:**
- "How many orders did we get this month?"
- "Who are the top 10 customers?"
- "Show invoice status for [customer name]"

The skill will:
1. Check for multiple companies and ask which one
2. Parse your request
3. Ask for any missing info
4. Fetch data from Odoo using ledger entries or direct RPC
5. Generate charts + WhatsApp cards
6. Deliver via WhatsApp cards and/or PDF

## Hard Rules

1. Odoo RPC output is source of truth
2. Strict read-only (no create/write/unlink)
3. No proactive actions unless requested
4. Every number includes methodology note
5. Always verify with user before assuming
6. **Always include visualizations** - If a report benefits from charts/graphs, include them automatically without asking. Reports should be visually complete.

## Diagnostics

```bash
python3 ./skills/odoo/assets/autonomous-cfo/src/tools/cfo_cli.py doctor
```

## Report Themes

- **WhatsApp Cards:** "Midnight Ledger" — Navy-black (#0a0e1a), copper glow (#cd7f32)
- **PDF Reports:** Clean white, copper accents, professional layout

## [Additional Markdown]

### README.md

# Odoo Financial Intelligence Skill for OpenClaw

Production-grade Odoo accounting intelligence for OpenClaw with **native RPC reporting**, **IFRS-compliant financial statements**, **modern visualizations**, and **evidence-backed outputs**.

> **⚠️ SECURITY NOTICE**: This skill requires Odoo credentials and implements strict read-only access. See [SECURITY.md](SECURITY.md) for full details.

## Features

### v2.0 - Modern Reports
- **5 Pre-built Reports:** Financial Health, Revenue Analytics, AR/AP Aging, Expense Breakdown, Executive Summary
- **Compliant Financial Statements:** P&L, Balance Sheet, Cash Flow
- **Automatic Standard Detection:** Detects company's accounting standard (IFRS, US GAAP, Ind-AS, UK GAAP, SOCPA, CAS, JGAAP, etc.) and formats accordingly
- **Ad-hoc Builder:** Custom comparisons (revenue vs expenses, direct vs indirect, etc.)
- **Dual Output:** WhatsApp cards (dark theme) + PDF reports (light theme)
- **Interactive:** Prompts for missing params — no assumptions

### Core Features
- Financial summary (sales, expenses, receivables/payables)
- VAT reporting (input/output/net)
- Cash-flow snapshots
- Trend analysis + chart generation
- Rules-based anomaly detection
- AI-assisted anomaly narration and NL Q&A (via OpenClaw agent runtime)
- Hard read-only enforcement at connector layer (no create/write/unlink)

## Installation

**Prerequisites:**
- Python 3.10+
- Odoo 16+ (tested on Odoo 19)
- Odoo API key or credentials

**Step 1: Clone and Install**
```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/ashrf-in/odoo-openclaw-skill odoo
cd odoo/assets/autonomous-cfo
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Or use the install script:**
```bash
cd odoo/assets/autonomous-cfo
./install.sh
```

## Configuration

**REQUIRED**: Create `assets/autonomous-cfo/.env` with your Odoo credentials:

```env
ODOO_URL=https://your-instance.odoo.com
ODOO_DB=your_database_name
ODOO_USER=your_email@example.com
ODOO_PASSWORD=your_odoo_api_key
```

**Get an Odoo API Key (Recommended for Production):**
1. Log into Odoo → Settings → Account Security → API Keys
2. Generate a new API key
3. Use this key as `ODOO_PASSWORD`

**Why API keys?**
- Scoped permissions (can be read-only)
- Can be revoked independently
- Better audit trail in Odoo

**Copy the template:**
```bash
cp assets/autonomous-cfo/.env.example assets/autonomous-cfo/.env
# Edit with your credentials
nano assets/autonomous-cfo/.env
```

> **Security**: Credentials are stored locally in `.env` (excluded from git). Never commit this file.
>
> ⚠️ **Important**: For production, create a dedicated **read-only Odoo user** with minimal permissions. Don't use an admin account.

## Usage

### Modern Reports (v2.0)

```bash
# Financial Health - cash flow, liquidity, burn rate
python3 src/tools/cfo_cli.py health --from 2025-01-01 --to 2025-02-10

# Revenue Analytics - MoM trends, top customers
python3 src/tools/cfo_cli.py revenue --from 2025-01-01 --to 2025-02-10

# AR/AP Aging - overdue buckets
python3 src/tools/cfo_cli.py aging --as-of 2025-02-10

# Expense Breakdown - by vendor/category
python3 src/tools/cfo_cli.py expenses --from 2025-01-01 --to 2025-02-10

# Executive Summary - one-page CFO snapshot
python3 src/tools/cfo_cli.py executive --from 2025-01-01 --to 2025-02-10

# Ad-hoc custom comparison
python3 src/tools/cfo_cli.py adhoc --metric-a "revenue" --metric-b "expenses"
```

### Output Formats

```bash
--output whatsapp   # Dark theme 1080x1080 PNG cards
--output pdf        # Light theme A4 PDF
--output both       # Generate both
```

### Classic Reports

```bash
python3 src/tools/cfo_cli.py summary --days 30
python3 src/tools/cfo_cli.py cash_flow
python3 src/tools/cfo_cli.py vat --date-from 2025-01-01 --date-to 2025-03-31
python3 src/tools/cfo_cli.py trends --months 12 --visualize
python3 src/tools/cfo_cli.py anomalies
python3 src/tools/cfo_cli.py ask "What was my highest expense month?"
```

### Health Check

```bash
python3 src/tools/cfo_cli.py doctor
```

## Report Themes

- **WhatsApp Cards:** "Midnight Ledger" — Navy-black (#0a0e1a), copper glow (#cd7f32)
- **PDF Reports:** Clean white, copper accents, professional layout

## Output Locations

```
output/
├── charts/           # Line/bar charts (PNG)
├── whatsapp_cards/   # Square cards (1080x1080 PNG)
└── pdf_reports/      # A4 PDF reports
```

## RPC Backend Support

- `--rpc-backend auto` (default) — detects Odoo 19+ and uses JSON-2
- `--rpc-backend json2` — Odoo 19+ External API
- `--rpc-backend xmlrpc` — Legacy XML-RPC

## Safety & Security

### Read-Only Enforcement
- **Strict read-only** at connector level
- Mutating methods (`create`, `write`, `unlink`, `action_post`) are blocked
- Only safe methods allowed: `search`, `search_read`, `read`, `fields_get`
- Attempting blocked methods raises `PermissionError`

### User Invocation Only
- **Model invocation DISABLED** - Cannot be invoked autonomously by AI
- User MUST explicitly request every operation
- Every invocation requires direct user intent

### Data Privacy
- All reports generated locally (no cloud upload)
- Credentials never logged or transmitted elsewhere
- Only connects to your specified Odoo URL
- No telemetry or analytics

### Output Locations
All outputs are local files only:
```
assets/autonomous-cfo/output/
├── charts/           # PNG chart images
├── whatsapp_cards/   # PNG social media cards
├── pdf_reports/      # PDF reports
└── excel/            # Excel spreadsheets
```

See [SECURITY.md](SECURITY.md) for comprehensive security documentation.

## Requirements

- Python 3.10+
- Odoo 16+ (tested on Odoo 19)
- OpenClaw (for AI features)

## Dependencies

```
requests>=2.31.0
matplotlib>=3.8.0
pillow>=10.0.0
fpdf2>=2.8.0
```

## Repository Structure

```
├── SKILL.md                    # Agent execution protocol
├── README.md                   # This file
├── assets/autonomous-cfo/
│   ├── .env                    # Credentials (not in git)
│   ├── requirements.txt        # Python dependencies
│   └── src/
│       ├── connectors/         # Odoo RPC client
│       ├── logic/              # Finance & intelligence engines
│       ├── reporters/          # Report generators (v2.0)
│       ├── visualizers/        # Charts, cards, PDFs
│       ├── validators/         # Param checking
│       └── tools/              # CLI entrypoint
```

## License

MIT — ashrf

### SECURITY.md

# Security Policy

## Overview

This document outlines the security model, credentials handling, and safety mechanisms of the Odoo Financial Intelligence Skill.

## Security Model

### 1. User Invocation Only (No Autonomous Execution)

**CRITICAL**: This skill is configured with `modelInvocation.disabled: true` in `skill.json`.

- AI models **CANNOT** invoke this skill automatically
- User **MUST** explicitly request Odoo operations
- Every invocation requires explicit user intent
- Skill will not execute without direct user command

### 2. Read-Only Enforcement

The skill implements **client-side** read-only enforcement:

**Blocked Methods (Will Raise PermissionError):**
- `create` - Creating new records
- `write` - Modifying existing records  
- `unlink` - Deleting records
- `copy` - Duplicating records
- `action_post` - Posting journal entries
- `action_confirm` - Confirming orders/documents
- `button_validate` - Validating records

**Allowed Methods (Read-Only):**
- `search`, `search_read` - Querying data
- `read` - Reading record details
- `search_count` - Counting records
- `fields_get` - Getting field metadata
- `name_search` - Searching by name
- `context_get`, `default_get` - Getting context/defaults

### 3. Credential Security

#### Required Credentials

The skill **REQUIRES** these environment variables:

| Variable | Required | Secret | Purpose |
|----------|----------|--------|---------|
| `ODOO_URL` | Yes | No | Odoo instance URL |
| `ODOO_DB` | Yes | No | Database name |
| `ODOO_USER` | Yes | No | Username/email |
| `ODOO_PASSWORD` | Yes | **Yes** | API key or password |

#### Storage

- Credentials stored in: `assets/autonomous-cfo/.env`
- File is excluded from git via `.gitignore`
- Credentials loaded into environment variables only
- Never logged, displayed, or transmitted elsewhere

#### API Key vs Password

**Production: Use API Keys**

1. Log into Odoo → Settings → Account Security → API Keys
2. Generate a new API key
3. Use the key as `ODOO_PASSWORD`

**Benefits of API Keys:**
- Scoped permissions (can be read-only)
- Independent revocation
- Better audit trail
- Don't expose main password

### 4. Authentication Methods

#### XML-RPC (Legacy, Default)

- Compatible with all Odoo versions
- Password/API key sent in XML-RPC request body
- Enable: `ODOO_RPC_BACKEND=xmlrpc` (or omit)

#### JSON-RPC (Odoo 19+)

- More efficient for large datasets
- **API key sent as Bearer token**: `Authorization: Bearer <api_key>`
- This is standard Odoo 19+ JSON-2 API authentication
- Enable: `ODOO_RPC_BACKEND=json2`

**Note on Bearer Tokens:**
The use of `Authorization: Bearer <token>` with the API key is the official Odoo 19+ authentication method. This is not a security vulnerability but the intended authentication flow for the JSON-2 API.

### 5. Network Security

**Network Boundaries:**
- Only connects to the Odoo URL specified in `ODOO_URL`
- No external telemetry or analytics endpoints
- No data exfiltration to third parties

**SSL/TLS:**
- HTTPS connections verified by default
- Optional: `--insecure` flag to disable SSL verification (not recommended for production)

**Request Safety:**
- Timeout protection (default: 30s)
- Retry logic for transient failures (default: 2 retries)
- Connection error handling

### 6. Data Handling

**Local Processing:**
- All report generation happens locally
- Chart rendering with matplotlib (local)
- PDF generation with fpdf2 (local)
- Excel creation with openpyxl (local)

**Output Locations:**
```
assets/autonomous-cfo/output/
├── charts/           # PNG chart images
├── whatsapp_cards/   # PNG social media cards
├── pdf_reports/      # PDF reports
└── excel/            # Excel spreadsheets
```

**No Cloud Upload:**
- No automatic cloud storage
- No external sharing
- No SaaS integrations
- Data never leaves your machine except to your specified Odoo instance

### 7. Output Security

All outputs are local files:
- PDF reports: Local file system only
- WhatsApp cards: Local PNG images (share manually if needed)
- Excel files: Local spreadsheets
- Charts: Local PNG images

**No Automatic Sharing:**
- No email automation
- No webhook calls
- No Slack/Teams integration
- User manually controls all sharing

## Security Checklist

Before using this skill in production:

- [ ] Use an Odoo API key instead of password
- [ ] Create a dedicated Odoo user with read-only permissions
- [ ] Restrict Odoo user access to necessary data only
- [ ] Verify `.env` file is in `.gitignore`
- [ ] Use HTTPS for `ODOO_URL`
- [ ] Don't use `--insecure` flag in production
- [ ] Review generated reports before sharing
- [ ] Rotate API keys periodically

## Reporting Security Issues

If you discover a security vulnerability:

1. **DO NOT** open a public issue
2. Email: [your security contact]
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

## Security Updates

This skill will be updated to address:
- Dependency vulnerabilities
- Odoo API changes
- Python security patches
- New attack vectors

Subscribe to releases for security updates.

## Compliance

### Data Protection

- GDPR: No personal data stored or transmitted
- SOC 2: Read-only access, audit trails in Odoo
- ISO 27001: Credentials encrypted in transit (HTTPS)

### Audit Trail

All data access is logged in Odoo:
- User actions logged by Odoo
- API key usage tracked
- Read operations visible in Odoo logs

## Vulnerability Disclosure Policy

We follow responsible disclosure:

1. Report received and acknowledged within 48 hours
2. Investigation within 7 days
3. Fix developed and tested
4. Security update released
5. Public disclosure after 30 days or with reporter's consent

## Security-related Configuration

### Minimal Permissions (Odoo Side)

Create an Odoo user with these minimal permissions:

**Technical Settings:**
- Read access on all models you need to query
- No write/create/delete permissions

**Suggested Groups:**
- Accounting: Read-only (if querying financial data)
- Sales: Read-only (if querying sales data)
- Inventory: Read-only (if querying inventory)

### API Key Scope

When creating an Odoo API key:
- Name it descriptively (e.g., "Financial Reports Skill")
- Assign to read-only user
- Set expiration if desired
- Monitor usage in Odoo logs

## Contact

For security questions or concerns:
- Security issues: [security contact]
- General questions: Open a GitHub issue (not for vulnerabilities)

---

**Last Updated**: 2026-02-17  
**Version**: 2.0.0  
**Skill**: odoo-openclaw-skill

### assets/autonomous-cfo/README.md

# Autonomous CFO Engine (Odoo)

## Purpose

Reliable, evidence-backed financial intelligence on top of Odoo for OpenClaw skills.

## Reports (v2.0)

| Command | Description |
|---------|-------------|
| `health` | Financial health (cash, burn rate, runway) |
| `revenue` | Revenue analytics (trends, top customers) |
| `aging` | AR/AP aging report with overdue buckets |
| `expenses` | Expense breakdown by vendor/category |
| `executive` | One-page CFO snapshot (default) |
| `adhoc` | Custom metric comparisons |

## Output Formats

- `--output whatsapp` - Dark theme 1080x1080 PNG cards
- `--output pdf` - Light theme A4 PDF reports
- `--output both` - Generate both (default for executive)

## API Backends

- `json2` (preferred on Odoo 19+)
- `xmlrpc` (fallback for older Odoo)
- `auto` routing in `cfo_cli.py` chooses backend by server version

## Dependencies

```bash
# Install in venv
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
```

requirements.txt (pinned versions for reproducibility):
- `requests==2.32.3`
- `matplotlib==3.10.0`
- `pillow==11.1.0`
- `fpdf2==2.8.2`

## AI Runtime

AI analysis is routed through **OpenClaw native local agent runtime** (`openclaw agent --local`), not standalone Gemini API flows.

## Key Files

- `src/connectors/odoo_client.py` — JSON-2 + XML-RPC connector
- `src/tools/cfo_cli.py` — command interface
- `src/logic/finance_engine.py` — deterministic accounting logic
- `src/logic/intelligence_engine.py` — VAT/trend/anomaly orchestration
- `src/visualizers/` — PDF, charts, WhatsApp cards
- `src/reporters/` — Report generators
- `src/reporters/ifrs.py` — **IFRS-compliant financial statements** (IAS 1, IAS 7)

## IFRS Reports

The `FinancialStatementReporter` class generates compliant financial statements for any jurisdiction:

- **Statement of Financial Position** (Balance Sheet)
- **Statement of Profit or Loss** (P&L)
- **Statement of Cash Flows**

**Automatic Standard Detection:**
```python
# Auto-detect from company country
reporter.generate(company_id=1, ...)

# Force a specific standard
reporter.generate(company_id=1, standard="US_GAAP", ...)
```

**Supported Standards:**
- IFRS (International)
- US GAAP (United States)
- Ind-AS (India)
- UK GAAP (United Kingdom)
- SOCPA (Saudi Arabia)
- EU IFRS (European Union)
- CAS (China)
- JGAAP (Japan)
- ASPE (Canada)
- AASB (Australia)

## Environment Variables

Required in `.env`:
- `ODOO_URL` - Odoo instance URL
- `ODOO_DB` - Database name
- `ODOO_USER` - Username
- `ODOO_PASSWORD` - Password or API key

## Notes

- Read-only by default (create/write/unlink blocked)
- Use `rpc-call` for advanced read-only queries only
- See `AUDIT.md` for known issues and recommendations


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ashrf-in",
  "slug": "odoo-reporting",
  "displayName": "Odoo Reporting",
  "latest": {
    "version": "2.0.7",
    "publishedAt": 1771320209309,
    "commit": "https://github.com/openclaw/skills/commit/739cf65387dc786f32c8fd5829939ce0d8af13b3"
  },
  "history": []
}
```

### assets/autonomous-cfo/config/settings.json

```json
{
  "anomalies": {
    "enabled": true,
    "ai_mode": true,
    "check_duplicates": true,
    "check_tax": true,
    "petty_cash_limit": 500
  },
  "forecasting": {
    "enabled": true,
    "days_ahead": 30,
    "include_drafts": false
  },
  "notifications": {
    "whatsapp_alerts": true,
    "high_value_threshold": 10000
  },
  "reporting": {
    "currency": null,
    "fiscal_year_start": null
  }
}
```

### assets/autonomous-cfo/install.sh

```shell
#!/bin/bash
# Install script for autonomous-cfo Odoo skill
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "Setting up autonomous-cfo..."

# Create venv if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Install dependencies
echo "Installing dependencies..."
./venv/bin/pip install --upgrade pip
./venv/bin/pip install -r requirements.txt

# Verify installation
echo "Verifying installation..."
./venv/bin/python -c "import requests, matplotlib, PIL, fpdf; print('All dependencies installed')"

# Test connection (requires .env)
if [ -f ".env" ]; then
    echo "Testing Odoo connection..."
    ./venv/bin/python src/tools/cfo_cli.py doctor
else
    echo "Note: .env file not found. Create one with ODOO_URL, ODOO_DB, ODOO_USER, ODOO_PASSWORD"
fi

echo ""
echo "Setup complete!"
echo ""
echo "Usage:"
echo "  ./venv/bin/python src/tools/cfo_cli.py <command>"
echo ""
echo "Commands:"
echo "  doctor          - Test connection"
echo "  executive       - Executive summary"
echo "  health          - Financial health"
echo "  revenue         - Revenue analytics"
echo "  aging           - AR/AP aging"
echo "  expenses        - Expense breakdown"
echo "  adhoc           - Custom comparison"
```

### assets/autonomous-cfo/requirements.txt

```text
requests>=2.31.0,<3.0.0
matplotlib>=3.8.0,<4.0.0
pillow>=10.0.0,<12.0.0
fpdf2>=2.8.0,<3.0.0
openpyxl>=3.1.0,<4.0.0
pytest>=8.0.0,<9.0.0
```

### assets/autonomous-cfo/setup.py

```python
#!/usr/bin/env python3
"""
Setup script for autonomous-cfo Odoo skill
"""
from setuptools import setup, find_packages

setup(
    name="autonomous-cfo",
    version="2.0.0",
    description="Financial intelligence for Odoo via OpenClaw",
    author="ashrf-in",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.10",
    install_requires=[
        "requests>=2.31.0,<3.0.0",
        "matplotlib>=3.8.0,<4.0.0",
        "pillow>=10.0.0,<12.0.0",
        "fpdf2>=2.8.0,<3.0.0",
    ],
    entry_points={
        "console_scripts": [
            "cfo-cli=tools.cfo_cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Financial and Insurance Industry",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
)
```

### assets/autonomous-cfo/src/__init__.py

```python
```

### assets/autonomous-cfo/src/connectors/odoo_client.py

```python
"""
Odoo RPC Client - Secure Read-Only Connector

This module provides a secure, read-only connection to Odoo ERP systems.
It enforces strict read-only access and blocks all data modification operations.

Authentication Methods:
----------------------
1. XML-RPC (Legacy, default):
   - Uses standard Odoo XML-RPC endpoints
   - Password/API key sent in request body
   - Compatible with all Odoo versions

2. JSON-RPC (Odoo 19+, optional):
   - Uses Odoo 19+ JSON-2 API
   - API key sent as Authorization: Bearer <token> header
   - More efficient for large datasets
   - Enable with: ODOO_RPC_BACKEND=json2

Security Features:
-----------------
- Read-only enforcement: Blocks create, write, unlink, and workflow actions
- Safe method whitelist: Only allows search, read, and metadata operations
- No credential logging: Password/API key never logged or displayed
- SSL verification: HTTPS connections verified by default (disable with --insecure)
- Request timeouts: Prevents hanging connections
- Retry logic: Handles transient network failures

Usage:
------
    from connectors.odoo_client import OdooClient

    # Load from environment variables
    client = OdooClient.from_env()

    # Or instantiate directly
    client = OdooClient(
        url="https://mycompany.odoo.com",
        db="mycompany_prod",
        username="admin@mycompany.com",
        password="my_api_key",
        rpc_backend="json2"  # or "xmlrpc"
    )

    # Authenticate
    if client.authenticate():
        # Read-only operations only
        partners = client.search_read("res.partner", limit=10)
"""

import os
import socket
import ssl
import sys
import xmlrpc.client
from typing import Any, Dict, Iterable, List, Optional

import requests


class OdooConnectionError(ConnectionError):
    """Raised when Odoo connection or authentication fails."""

    pass


class _TimeoutTransport(xmlrpc.client.Transport):
    def __init__(self, timeout: int = 30, use_datetime: bool = False):
        super().__init__(use_datetime=use_datetime)
        self.timeout = timeout

    def make_connection(self, host):
        conn = super().make_connection(host)
        conn.timeout = self.timeout
        return conn


class _SafeTimeoutTransport(xmlrpc.client.SafeTransport):
    def __init__(
        self,
        timeout: int = 30,
        context: Optional[ssl.SSLContext] = None,
        use_datetime: bool = False,
    ):
        super().__init__(use_datetime=use_datetime, context=context)
        self.timeout = timeout

    def make_connection(self, host):
        conn = super().make_connection(host)
        conn.timeout = self.timeout
        return conn


class OdooClient:
    SAFE_METHODS = {
        "search",
        "search_read",
        "read",
        "search_count",
        "fields_get",
        "name_search",
        "context_get",
        "default_get",
    }

    BLOCKED_METHODS = {
        "create",
        "write",
        "unlink",
        "copy",
        "action_post",
        "action_confirm",
        "button_validate",
    }

    def __init__(
        self,
        url: str,
        db: str,
        username: str,
        password: str,
        *,
        timeout: int = 30,
        retries: int = 2,
        verify_ssl: bool = True,
        context: Optional[Dict[str, Any]] = None,
        rpc_backend: str = "xmlrpc",
    ):
        self.url = (url or "").rstrip("/")
        self.db = db
        self.username = username
        self.password = password
        self.timeout = timeout
        self.retries = retries
        self.verify_ssl = verify_ssl
        self.context = context or {}
        self.rpc_backend = (rpc_backend or "xmlrpc").lower()

        if self.rpc_backend not in {"xmlrpc", "json2"}:
            raise ValueError("rpc_backend must be one of: xmlrpc, json2")

        if not self.url:
            raise ValueError("ODOO_URL is required")

        self.uid: Optional[int] = None
        self.common = None
        self.models = None

        if self.rpc_backend == "xmlrpc":
            transport = self._build_transport(timeout=timeout, verify_ssl=verify_ssl)
            self.common = xmlrpc.client.ServerProxy(
                f"{self.url}/xmlrpc/2/common",
                allow_none=True,
                transport=transport,
            )
            self.models = xmlrpc.client.ServerProxy(
                f"{self.url}/xmlrpc/2/object",
                allow_none=True,
                transport=transport,
            )

    @classmethod
    def from_env(
        cls,
        *,
        timeout: int = 30,
        retries: int = 2,
        verify_ssl: bool = True,
        context: Optional[Dict[str, Any]] = None,
        rpc_backend: str = "xmlrpc",
    ) -> "OdooClient":
        url = os.getenv("ODOO_URL")
        db = os.getenv("ODOO_DB")
        user = os.getenv("ODOO_USER")
        pwd = os.getenv("ODOO_PASSWORD")

        if not all([url, db, user, pwd]):
            raise ValueError("Missing Odoo credentials in environment variables")

        return cls(
            url=url,
            db=db,
            username=user,
            password=pwd,
            timeout=timeout,
            retries=retries,
            verify_ssl=verify_ssl,
            context=context,
            rpc_backend=rpc_backend,
        )

    def _build_transport(self, timeout: int, verify_ssl: bool):
        is_https = self.url.startswith("https://")
        if is_https:
            ssl_context = None
            if not verify_ssl:
                ssl_context = ssl.create_default_context()
                ssl_context.check_hostname = False
                ssl_context.verify_mode = ssl.CERT_NONE
            return _SafeTimeoutTransport(timeout=timeout, context=ssl_context)
        return _TimeoutTransport(timeout=timeout)

    def _headers(self):
        """
        Build HTTP headers for JSON-RPC (Odoo 19+) requests.

        Security Note:
        --------------
        The API key is transmitted as a Bearer token in the Authorization header.
        This is the standard Odoo 19+ JSON-2 API authentication method.

        For XML-RPC (legacy), the password/API key is sent in the request body
        via XML-RPC protocol instead.

        Returns:
            dict: HTTP headers with Authorization bearer token
        """
        return {
            "Authorization": f"bearer {self.password}",
            "X-Odoo-Database": self.db,
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "autonomous-cfo/1.0",
        }

    def _json2_call(
        self, model: str, method: str, payload: Optional[Dict[str, Any]] = None
    ):
        payload = payload or {}
        if self.context:
            merged_context = dict(payload.get("context", {}))
            merged_context.update(self.context)
            payload["context"] = merged_context

        url = f"{self.url}/json/2/{model}/{method}"
        last_error = None
        attempts = max(0, int(self.retries)) + 1

        for _ in range(attempts):
            try:
                resp = requests.post(
                    url=url,
                    headers=self._headers(),
                    json=payload,
                    timeout=self.timeout,
                    verify=self.verify_ssl,
                )
                if resp.status_code >= 400:
                    raise OdooConnectionError(
                        f"JSON-2 call failed ({resp.status_code}): {resp.text[:800]}"
                    )
                return resp.json()
            except (
                requests.Timeout,
                requests.ConnectionError,
                OSError,
                socket.timeout,
            ) as e:
                last_error = e
                continue
            except Exception as e:
                last_error = e
                break

        raise OdooConnectionError(
            f"JSON-2 call failed ({model}.{method}): {last_error}"
        )

    def version(self) -> Dict[str, Any]:
        if self.rpc_backend == "xmlrpc":
            try:
                return self.common.version()
            except Exception as e:
                raise OdooConnectionError(f"Odoo version check failed: {e}")

        try:
            resp = requests.get(
                f"{self.url}/web/version", timeout=self.timeout, verify=self.verify_ssl
            )
            resp.raise_for_status()
            return resp.json()
        except Exception as e:
            raise OdooConnectionError(f"Odoo version check failed: {e}")

    def authenticate(self, force: bool = False) -> bool:
        if self.uid and not force:
            return True

        if self.rpc_backend == "xmlrpc":
            try:
                uid = self.common.authenticate(
                    self.db, self.username, self.password, {}
                )
                self.uid = uid or None
                return bool(self.uid)
            except Exception as e:
                raise OdooConnectionError(f"Odoo authentication failed: {e}")

        try:
            ctx = self._json2_call("res.users", "context_get", {})
            self.uid = int(ctx.get("uid", 1)) if isinstance(ctx, dict) else 1
            return True
        except Exception as e:
            raise OdooConnectionError(f"Odoo JSON-2 authentication failed: {e}")

    def _ensure_auth(self):
        if not self.uid and not self.authenticate():
            raise OdooConnectionError("Authentication failed")

    def _assert_read_only_method(self, method: str):
        """
        Enforce read-only access by validating method names.

        Security enforcement:
        - Blocks all CRUD operations (create, write, unlink)
        - Blocks workflow actions (action_post, action_confirm, button_validate)
        - Only allows safe read-only methods

        Raises:
            PermissionError: If method is blocked or not in safe list

        Note:
            This is a client-side enforcement. For additional security,
            use an Odoo user with restricted read-only permissions.
        """
        m = (method or "").strip().lower()
        if m in self.BLOCKED_METHODS:
            raise PermissionError(f"Blocked mutating method: {method}")
        if m not in self.SAFE_METHODS:
            raise PermissionError(
                f"Method not allowed in read-only mode: {method}. Allowed: {sorted(self.SAFE_METHODS)}"
            )

    def execute_kw(self, model: str, method: str, *args, **kwargs):
        self._ensure_auth()
        self._assert_read_only_method(method)

        if self.rpc_backend == "json2":
            payload: Dict[str, Any] = dict(kwargs) if kwargs else {}
            if method in {"search", "search_read"} and len(args) >= 1:
                payload.setdefault("domain", args[0])
            elif method == "read" and len(args) >= 1:
                payload.setdefault("ids", list(args[0]))
                if len(args) >= 2:
                    payload.setdefault("fields", args[1])
            elif method == "fields_get" and len(args) == 0:
                pass
            elif method == "create" and len(args) >= 1:
                payload.setdefault("values", args[0])
            elif method == "write" and len(args) >= 2:
                payload.setdefault("ids", list(args[0]))
                payload.setdefault("values", args[1])
            elif method == "unlink" and len(args) >= 1:
                payload.setdefault("ids", list(args[0]))
            elif method == "search_count" and len(args) >= 1:
                payload.setdefault("domain", args[0])
            else:
                raise ValueError(
                    f"JSON-2 execute_kw cannot safely map positional args for {model}.{method}; use dedicated helper"
                )

            return self._json2_call(model, method, payload)

        call_kwargs = dict(kwargs) if kwargs else {}
        if self.context:
            merged_ctx = dict(call_kwargs.get("context", {}))
            merged_ctx.update(self.context)
            call_kwargs["context"] = merged_ctx

        last_error = None
        attempts = max(0, int(self.retries)) + 1
        for _ in range(attempts):
            try:
                return self.models.execute_kw(
                    self.db,
                    self.uid,
                    self.password,
                    model,
                    method,
                    args,
                    call_kwargs,
                )
            except (
                socket.timeout,
                TimeoutError,
                OSError,
                xmlrpc.client.ProtocolError,
            ) as e:
                last_error = e
                continue
            except xmlrpc.client.Fault:
                raise
            except Exception as e:
                last_error = e
                break

        raise OdooConnectionError(f"execute_kw failed ({model}.{method}): {last_error}")

    def execute(self, model: str, method: str, *args, **kwargs):
        return self.execute_kw(model, method, *args, **kwargs)

    def search(
        self,
        model: str,
        domain: Optional[List] = None,
        *,
        limit: Optional[int] = None,
        offset: int = 0,
        order: Optional[str] = None,
    ):
        domain = domain or []
        kw = {"offset": offset}
        if limit is not None:
            kw["limit"] = limit
        if order:
            kw["order"] = order
        return self.execute_kw(model, "search", domain, **kw)

    def read(self, model: str, ids: Iterable[int], fields: Optional[List[str]] = None):
        if self.rpc_backend == "json2":
            payload: Dict[str, Any] = {"ids": list(ids)}
            if fields:
                payload["fields"] = fields
            return self._json2_call(model, "read", payload)

        kw = {}
        if fields:
            kw["fields"] = fields
        return self.execute_kw(model, "read", list(ids), **kw)

    def search_read(
        self,
        model: str,
        domain: Optional[List] = None,
        fields: Optional[List[str]] = None,
        limit: Optional[int] = None,
        offset: int = 0,
        order: Optional[str] = None,
    ):
        domain = domain or []
        kwargs: Dict[str, Any] = {"offset": offset}
        if fields:
            kwargs["fields"] = fields
        if limit is not None:
            kwargs["limit"] = limit
        if order:
            kwargs["order"] = order

        if self.rpc_backend == "json2":
            kwargs["domain"] = domain
            return self._json2_call(model, "search_read", kwargs)

        return self.execute_kw(model, "search_read", domain, **kwargs)

    def search_read_all(
        self,
        model: str,
        domain: Optional[List] = None,
        fields: Optional[List[str]] = None,
        *,
        order: Optional[str] = None,
        batch_size: int = 500,
    ) -> List[Dict[str, Any]]:
        domain = domain or []
        offset = 0
        rows: List[Dict[str, Any]] = []

        while True:
            chunk = self.search_read(
                model,
                domain=domain,
                fields=fields,
                limit=batch_size,
                offset=offset,
                order=order,
            )
            if not chunk:
                break
            rows.extend(chunk)
            if len(chunk) < batch_size:
                break
            offset += batch_size

        return rows

    def create(self, model: str, values: Dict[str, Any]):
        raise PermissionError("create is disabled: skill is enforced read-only")

    def write(self, model: str, ids: Iterable[int], values: Dict[str, Any]):
        raise PermissionError("write is disabled: skill is enforced read-only")

    def unlink(self, model: str, ids: Iterable[int]):
        raise PermissionError("unlink is disabled: skill is enforced read-only")

    def get_fields(self, model: str, attributes: Optional[List[str]] = None):
        attributes = attributes or ["string", "help", "type", "relation"]
        if self.rpc_backend == "json2":
            return self._json2_call(model, "fields_get", {"attributes": attributes})
        return self.execute_kw(model, "fields_get", [], attributes=attributes)

    def call_raw(
        self, model: str, method: str, payload: Optional[Dict[str, Any]] = None
    ):
        """Advanced read-only escape hatch for power users."""
        self._ensure_auth()
        self._assert_read_only_method(method)
        payload = payload or {}

        if self.rpc_backend == "json2":
            return self._json2_call(model, method, payload)

        # xmlrpc fallback: support args/kwargs style payload
        args = payload.get("args", [])
        kwargs = payload.get("kwargs", {})
        if not isinstance(args, list):
            raise ValueError("payload.args must be a list for xmlrpc backend")
        if not isinstance(kwargs, dict):
            raise ValueError("payload.kwargs must be an object/dict for xmlrpc backend")
        return self.execute_kw(model, method, *args, **kwargs)


if __name__ == "__main__":
    from src.runtime_env import load_env_file

    env_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.env"))
    load_env_file(env_path)

    backend = os.getenv("ODOO_RPC_BACKEND", "xmlrpc")

    try:
        client = OdooClient.from_env(rpc_backend=backend)
    except Exception as e:
        print(f"Missing/invalid environment variables: {e}")
        sys.exit(1)

    try:
        version = client.version()
        print(f"✅ Connected. Backend={client.rpc_backend}. Server version: {version}")
        if client.authenticate():
            print(f"✅ Authenticated successfully! UID: {client.uid}")
            partners = client.search_read(
                "res.partner", limit=5, fields=["name", "email"]
            )
            print(f"Fetched {len(partners)} partners.")
            for p in partners:
                print(f"- {p['name']} ({p.get('email') or 'No email'})")
        else:
            print("❌ Authentication failed.")
            sys.exit(2)
    except Exception as e:
        print(f"❌ Odoo connection failed: {e}")
        sys.exit(2)
```

### assets/autonomous-cfo/src/logic/error_handler.py

```python
"""
Centralized error handling for CFO skill.
Provides structured errors with codes, messages, and context.
"""
from typing import Optional, Dict, Any
from dataclasses import dataclass
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


@dataclass
class CFOError(Exception):
    """Base error for CFO skill."""
    message: str
    code: str
    field: Optional[str] = None
    value: Optional[Any] = None
    details: Optional[Dict[str, Any]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "error": self.code,
            "message": self.message,
            "field": self.field,
            "value": str(self.value) if self.value else None,
            "details": self.details,
            "timestamp": datetime.now().isoformat()
        }


class ValidationError(CFOError):
    """Input validation error."""
    def __init__(self, message: str, field: str = None, value: Any = None):
        super().__init__(
            message=message,
            code="VALIDATION_ERROR",
            field=field,
            value=value
        )


class ConnectionError(CFOError):
    """Odoo connection error."""
    def __init__(self, message: str, details: Dict = None):
        super().__init__(
            message=message,
            code="CONNECTION_ERROR",
            details=details
        )


class DataError(CFOError):
    """Data retrieval/processing error."""
    def __init__(self, message: str, model: str = None, details: Dict = None):
        super().__init__(
            message=message,
            code="DATA_ERROR",
            field=model,
            details=details
        )


class ReportError(CFOError):
    """Report generation error."""
    def __init__(self, message: str, report_type: str = None, details: Dict = None):
        super().__init__(
            message=message,
            code="REPORT_ERROR",
            field=report_type,
            details=details
        )


class CFOErrorHandler:
    """
    Centralized error handler with validation and safe execution.
    
    Usage:
        handler = CFOErrorHandler()
        
        # Validate inputs
        handler.validate_date(date_str, "date_from")
        handler.validate_company_id(company_id)
        
        # Safe execution
        result = handler.safe_execute(func, *args, fallback=None)
    """
    
    def validate_date(self, date_str: str, field_name: str) -> str:
        """Validate date format (YYYY-MM-DD)."""
        if not date_str:
            raise ValidationError(
                f"{field_name} is required",
                field=field_name,
                value=date_str
            )
        
        try:
            parsed = datetime.strptime(date_str, "%Y-%m-%d")
            # Check reasonable range
            if parsed.year < 2000 or parsed.year > 2100:
                raise ValidationError(
                    f"{field_name} must be between 2000 and 2100",
                    field=field_name,
                    value=date_str
                )
            return date_str
        except ValueError:
            raise ValidationError(
                f"{field_name} must be in YYYY-MM-DD format",
                field=field_name,
                value=date_str
            )
    
    def validate_date_range(self, date_from: str, date_to: str) -> bool:
        """Validate date range (from <= to)."""
        try:
            from_dt = datetime.strptime(date_from, "%Y-%m-%d")
            to_dt = datetime.strptime(date_to, "%Y-%m-%d")
            
            if from_dt > to_dt:
                raise ValidationError(
                    "Start date must be before or equal to end date",
                    field="date_range",
                    value=f"{date_from} to {date_to}"
                )
            
            # Check reasonable span (max 5 years)
            days = (to_dt - from_dt).days
            if days > 365 * 5:
                raise ValidationError(
                    "Date range cannot exceed 5 years",
                    field="date_range",
                    value=f"{days} days"
                )
            
            return True
        except ValueError as e:
            raise ValidationError(
                f"Invalid date format: {e}",
                field="date_range"
            )
    
    def validate_company_id(self, company_id: Any) -> int:
        """Validate company ID."""
        if company_id is None:
            raise ValidationError(
                "Company ID is required",
                field="company_id",
                value=company_id
            )
        
        try:
            cid = int(company_id)
            if cid < 1:
                raise ValidationError(
                    "Company ID must be a positive integer",
                    field="company_id",
                    value=company_id
                )
            return cid
        except (TypeError, ValueError):
            raise ValidationError(
                "Company ID must be a valid integer",
                field="company_id",
                value=company_id
            )
    
    def validate_positive_number(self, value: Any, field_name: str) -> float:
        """Validate positive number."""
        try:
            num = float(value)
            if num < 0:
                raise ValidationError(
                    f"{field_name} must be non-negative",
                    field=field_name,
                    value=value
                )
            return num
        except (TypeError, ValueError):
            raise ValidationError(
                f"{field_name} must be a valid number",
                field=field_name,
                value=value
            )
    
    def safe_execute(self, func, *args, fallback=None, **kwargs):
        """
        Execute a function with error handling.
        Returns fallback value on error.
        """
        try:
            return func(*args, **kwargs)
        except CFOError as e:
            logger.error(f"CFO Error: {e.to_dict()}")
            return fallback
        except Exception as e:
            logger.error(f"Unexpected error in {func.__name__}: {e}")
            return fallback
    
    def wrap_report(self, report_func, *args, **kwargs) -> Dict[str, Any]:
        """
        Wrap a report function with error handling.
        Returns a structured response with error info if fails.
        """
        try:
            result = report_func(*args, **kwargs)
            return {
                "success": True,
                "data": result,
                "error": None
            }
        except CFOError as e:
            logger.error(f"Report error: {e.to_dict()}")
            return {
                "success": False,
                "data": None,
                "error": e.to_dict()
            }
        except Exception as e:
            logger.error(f"Unexpected report error: {e}")
            return {
                "success": False,
                "data": None,
                "error": {
                    "code": "INTERNAL_ERROR",
                    "message": str(e),
                    "timestamp": datetime.now().isoformat()
                }
            }


def with_error_handler(func):
    """Decorator to add error handling to functions."""
    handler = CFOErrorHandler()
    
    def wrapper(*args, **kwargs):
        return handler.wrap_report(func, *args, **kwargs)
    
    return wrapper
```

### assets/autonomous-cfo/src/logic/finance_engine.py

```python
from src.connectors.odoo_client import OdooClient
from datetime import datetime, timedelta

class FinanceEngine:
    def __init__(self, client: OdooClient):
        self.client = client

    def get_invoice_expense_summary(self, days=30):
        """
        Summarize invoices and expenses from account.move.
        move_type: 'out_invoice' (Sales), 'in_invoice' (Vendor Bills)
        """
        date_limit = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
        
        # Fetch Sales (Invoices)
        sales_domain = [
            ('move_type', '=', 'out_invoice'),
            ('state', '=', 'posted'),
            ('invoice_date', '>=', date_limit)
        ]
        sales = self.client.search_read('account.move', domain=sales_domain, fields=['amount_total', 'amount_residual', 'payment_state'])
        
        total_sales = sum(s['amount_total'] for s in sales)
        total_unpaid_sales = sum(s['amount_residual'] for s in sales)
        
        # Fetch Expenses (Vendor Bills)
        expense_domain = [
            ('move_type', '=', 'in_invoice'),
            ('state', '=', 'posted'),
            ('invoice_date', '>=', date_limit)
        ]
        expenses = self.client.search_read('account.move', domain=expense_domain, fields=['amount_total', 'amount_residual'])
        
        total_expenses = sum(e['amount_total'] for e in expenses)
        total_unpaid_expenses = sum(e['amount_residual'] for e in expenses)

        # Overdue Invoices (Sales)
        overdue_domain = [
            ('move_type', '=', 'out_invoice'),
            ('state', '=', 'posted'),
            ('invoice_date_due', '<', datetime.now().strftime('%Y-%m-%d')),
            ('payment_state', 'in', ['not_paid', 'partial'])
        ]
        overdue_invoices = self.client.search_read('account.move', domain=overdue_domain, fields=['amount_residual'])
        total_overdue = sum(o['amount_residual'] for o in overdue_invoices)

        return {
            'period_days': days,
            'total_sales': total_sales,
            'total_unpaid_sales': total_unpaid_sales,
            'total_expenses': total_expenses,
            'total_unpaid_expenses': total_unpaid_expenses,
            'total_overdue': total_overdue,
            'currency': self._get_company_currency()
        }

    def get_cash_flow_status(self):
        """
        Fetch bank/cash balances and recent payments.
        """
        # Bank/Cash Journal Balances
        journals = self.client.search_read(
            'account.journal', 
            domain=[('type', 'in', ['bank', 'cash'])], 
            fields=['name', 'code', 'type', 'current_statement_balance']
        )
        
        # Recent Payments
        recent_payments = self.client.search_read(
            'account.payment',
            domain=[('state', '=', 'posted')],
            limit=10,
            order='date desc',
            fields=['date', 'amount', 'payment_type', 'partner_id']
        )

        return {
            'journals': journals,
            'recent_payments': recent_payments,
            'total_liquidity': sum(j.get('current_statement_balance', 0) for j in journals)
        }

    def get_coa_structure(self):
        """
        Extract Chart of Accounts structure.
        """
        accounts = self.client.search_read(
            'account.account',
            domain=[],
            fields=['code', 'name', 'account_type', 'current_balance'],
            order='code asc'
        )
        return accounts

    def _get_company_currency(self):
        # Helper to get company currency symbol/name
        company = self.client.search_read('res.company', limit=1, fields=['currency_id'])
        if company:
            return company[0]['currency_id'][1]
        return "Unknown"
```

### assets/autonomous-cfo/src/logic/forecasting.py

```python
"""
AI-powered financial forecasting.
Uses statistical methods and AI for cash flow and revenue predictions.
"""
from typing import Dict, Any, List, Optional, Tuple
from datetime import datetime, timedelta
from dataclasses import dataclass
import logging
import statistics

logger = logging.getLogger(__name__)


@dataclass
class ForecastResult:
    """Result of a forecast calculation."""
    predictions: List[Dict[str, Any]]
    confidence: float  # 0-1
    trend: str  # "up", "down", "stable"
    summary: str
    methodology: str


class CashFlowForecaster:
    """
    Forecast future cash flow based on historical data.
    
    Uses:
    - Moving averages for baseline
    - Trend analysis for direction
    - Seasonality detection (if enough data)
    - AI for narrative generation (optional)
    
    Usage:
        forecaster = CashFlowForecaster()
        forecast = forecaster.forecast(historical_data, days_ahead=30)
    """
    
    def __init__(self, use_ai: bool = True):
        self.use_ai = use_ai
    
    def forecast(
        self, 
        historical: List[Dict[str, Any]], 
        days_ahead: int = 30,
        current_balance: float = None
    ) -> Dict[str, Any]:
        """
        Generate cash flow forecast.
        
        Args:
            historical: List of daily cash flow data
                [{"date": "2026-01-01", "cash_in": 10000, "cash_out": 8000}, ...]
            days_ahead: Number of days to forecast
            current_balance: Current cash balance (optional)
        
        Returns:
            Forecast with predictions, confidence, and narrative
        """
        if len(historical) < 3:
            return {
                "error": "Insufficient data for forecasting",
                "min_required": 3,
                "provided": len(historical),
                "fallback": "Use at least 3 days of historical data"
            }
        
        # Extract time series
        cash_in_series = [d.get("cash_in", 0) for d in historical]
        cash_out_series = [d.get("cash_out", 0) for d in historical]
        net_series = [i - o for i, o in zip(cash_in_series, cash_out_series)]
        
        # Calculate statistics
        avg_in = statistics.mean(cash_in_series)
        avg_out = statistics.mean(cash_out_series)
        avg_net = statistics.mean(net_series)
        
        std_net = statistics.stdev(net_series) if len(net_series) > 1 else 0
        
        # Detect trend
        trend = self._detect_trend(net_series)
        
        # Calculate confidence based on volatility
        volatility = std_net / abs(avg_net) if avg_net != 0 else 1
        confidence = max(0.3, min(0.95, 1 - volatility * 0.5))
        
        # Generate predictions
        last_date = datetime.strptime(historical[-1]["date"], "%Y-%m-%d")
        predictions = []
        
        running_balance = current_balance or 0
        cumulative_net = 0
        
        for day in range(1, days_ahead + 1):
            pred_date = (last_date + timedelta(days=day)).strftime("%Y-%m-%d")
            
            # Apply trend adjustment
            trend_factor = 1 + (0.02 * day if trend == "up" else -0.02 * day if trend == "down" else 0)
            
            pred_in = avg_in * trend_factor
            pred_out = avg_out * trend_factor
            pred_net = pred_in - pred_out
            
            cumulative_net += pred_net
            pred_balance = running_balance + cumulative_net
            
            # Confidence decreases with time
            day_confidence = confidence * (1 - day * 0.01)
            
            predictions.append({
                "date": pred_date,
                "day": day,
                "cash_in": round(pred_in, 2),
                "cash_out": round(pred_out, 2),
                "net": round(pred_net, 2),
                "cumulative_net": round(cumulative_net, 2),
                "balance": round(pred_balance, 2) if current_balance else None,
                "confidence": round(day_confidence, 2)
            })
        
        # Generate summary
        total_pred_net = sum(p["net"] for p in predictions)
        end_balance = running_balance + cumulative_net
        
        summary = self._generate_summary(
            trend=trend,
            avg_net=avg_net,
            total_pred_net=total_pred_net,
            confidence=confidence,
            days=days_ahead,
            end_balance=end_balance
        )
        
        # Risk assessment
        risk = self._assess_risk(predictions, current_balance)
        
        return {
            "predictions": predictions,
            "confidence": round(confidence, 2),
            "trend": trend,
            "summary": summary,
            "statistics": {
                "avg_daily_in": round(avg_in, 2),
                "avg_daily_out": round(avg_out, 2),
                "avg_daily_net": round(avg_net, 2),
                "volatility": round(volatility, 3)
            },
            "projected": {
                "total_net": round(total_pred_net, 2),
                "end_balance": round(end_balance, 2) if current_balance else None
            },
            "risk": risk,
            "methodology": "Moving average with trend adjustment"
        }
    
    def _detect_trend(self, series: List[float]) -> str:
        """Detect trend direction using linear regression slope."""
        if len(series) < 3:
            return "stable"
        
        n = len(series)
        x = list(range(n))
        y = series
        
        # Simple linear regression
        x_mean = sum(x) / n
        y_mean = sum(y) / n
        
        numerator = sum((xi - x_mean) * (yi - y_mean) for xi, yi in zip(x, y))
        denominator = sum((xi - x_mean) ** 2 for xi in x)
        
        if denominator == 0:
            return "stable"
        
        slope = numerator / denominator
        
        # Normalize slope relative to mean
        slope_normalized = slope / abs(y_mean) if y_mean != 0 else 0
        
        if slope_normalized > 0.05:
            return "up"
        elif slope_normalized < -0.05:
            return "down"
        else:
            return "stable"
    
    def _generate_summary(
        self, 
        trend: str, 
        avg_net: float, 
        total_pred_net: float,
        confidence: float,
        days: int,
        end_balance: float
    ) -> str:
        """Generate narrative summary."""
        trend_desc = {
            "up": "improving",
            "down": "declining",
            "stable": "stable"
        }
        
        conf_level = "high" if confidence > 0.7 else "moderate" if confidence > 0.5 else "low"
        
        summary = f"Cash flow trend is {trend_desc[trend]}. "
        summary += f"Average daily net cash: {avg_net:,.2f}. "
        summary += f"Projected {days}-day net change: {total_pred_net:,.2f}. "
        
        if end_balance is not None:
            summary += f"Projected ending balance: {end_balance:,.2f}. "
        
        summary += f"Confidence: {conf_level} ({confidence:.0%})."
        
        return summary
    
    def _assess_risk(self, predictions: List[Dict], current_balance: float) -> Dict[str, Any]:
        """Assess cash flow risk."""
        risks = []
        
        if current_balance is not None:
            # Check for negative balance risk
            min_balance = min(p.get("balance", 0) for p in predictions)
            if min_balance < 0:
                risks.append({
                    "type": "negative_balance",
                    "severity": "high",
                    "description": f"Projected to go negative: {min_balance:,.2f}",
                    "mitigation": "Arrange additional funding or reduce outflows"
                })
            elif min_balance < current_balance * 0.1:
                risks.append({
                    "type": "low_balance",
                    "severity": "medium",
                    "description": f"Balance may drop to {min_balance:,.2f}",
                    "mitigation": "Monitor closely and prepare contingency"
                })
        
        # Check trend
        net_values = [p["net"] for p in predictions]
        if all(n < 0 for n in net_values[:7]):
            risks.append({
                "type": "negative_trend",
                "severity": "medium",
                "description": "Consistently negative cash flow projected",
                "mitigation": "Review expenses and accelerate collections"
            })
        
        return {
            "level": "high" if any(r["severity"] == "high" for r in risks) else
                     "medium" if risks else "low",
            "items": risks
        }


class RevenueForecaster:
    """Forecast future revenue based on historical data."""
    
    def forecast(
        self,
        historical: List[Dict[str, Any]],
        periods_ahead: int = 3,
        period_type: str = "month"
    ) -> Dict[str, Any]:
        """
        Forecast revenue.
        
        Args:
            historical: List of period revenue data
                [{"period": "2026-01", "revenue": 100000}, ...]
            periods_ahead: Number of periods to forecast
            period_type: "month" or "quarter"
        
        Returns:
            Revenue forecast with predictions
        """
        if len(historical) < 3:
            return {
                "error": "Insufficient data",
                "min_required": 3,
                "provided": len(historical)
            }
        
        revenues = [d.get("revenue", 0) for d in historical]
        avg_revenue = statistics.mean(revenues)
        
        # Detect trend
        trend = self._detect_trend(revenues)
        
        # Seasonality (simple month-over-month growth)
        if len(revenues) >= 12:
            # Year-over-year comparison
            yoy_growth = (revenues[-1] - revenues[-12]) / revenues[-12] if revenues[-12] else 0
        else:
            # Sequential growth
            yoy_growth = (revenues[-1] - revenues[-2]) / revenues[-2] if revenues[-2] else 0
        
        # Generate predictions
        predictions = []
        last_period = historical[-1]["period"]
        
        for i in range(1, periods_ahead + 1):
            if period_type == "month":
                # Parse YYYY-MM
                year, month = map(int, last_period.split("-"))
                month += i
                while month > 12:
                    month -= 12
                    year += 1
                pred_period = f"{year:04d}-{month:02d}"
            else:
                # Quarter
                pred_period = f"Q{i} (projected)"
            
            # Apply growth rate
            growth_factor = 1 + (yoy_growth * i * 0.1)  # Diminishing growth
            pred_revenue = avg_revenue * growth_factor if trend == "up" else avg_revenue
            
            predictions.append({
                "period": pred_period,
                "revenue": round(pred_revenue, 2),
                "growth_rate": round(yoy_growth * 100, 2)
            })
        
        return {
            "predictions": predictions,
            "trend": trend,
            "statistics": {
                "avg_revenue": round(avg_revenue, 2),
                "growth_rate": round(yoy_growth * 100, 2)
            },
            "methodology": "Moving average with growth trend"
        }
    
    def _detect_trend(self, series: List[float]) -> str:
        """Detect trend direction."""
        if len(series) < 3:
            return "stable"
        
        recent = series[-3:]
        older = series[:-3] if len(series) > 3 else series
        
        recent_avg = statistics.mean(recent)
        older_avg = statistics.mean(older)
        
        change = (recent_avg - older_avg) / older_avg if older_avg else 0
        
        if change > 0.05:
            return "up"
        elif change < -0.05:
            return "down"
        return "stable"


class BudgetForecaster:
    """Forecast budget variance."""
    
    def forecast_variance(
        self,
        actuals: Dict[str, float],
        budget: Dict[str, float],
        months_remaining: int
    ) -> Dict[str, Any]:
        """
        Forecast year-end budget variance.
        
        Args:
            actuals: Actual YTD figures by category
            budget: Annual budget by category
            months_remaining: Months left in fiscal year
        
        Returns:
            Projected variance analysis
        """
        projections = {}
        total_projected_variance = 0
        
        for category, budget_amount in budget.items():
            actual_ytd = actuals.get(category, 0)
            
            # Burn rate
            months_elapsed = 12 - months_remaining
            if months_elapsed > 0:
                monthly_rate = actual_ytd / months_elapsed
                projected_total = actual_ytd + (monthly_rate * months_remaining)
            else:
                projected_total = budget_amount
            
            variance = projected_total - budget_amount
            variance_pct = (variance / budget_amount * 100) if budget_amount else 0
            
            projections[category] = {
                "budget": budget_amount,
                "actual_ytd": actual_ytd,
                "projected_total": round(projected_total, 2),
                "variance": round(variance, 2),
                "variance_pct": round(variance_pct, 2),
                "status": "over" if variance > 0 else "under" if variance < 0 else "on_track"
            }
            
            total_projected_variance += variance
        
        return {
            "projections": projections,
            "total_projected_variance": round(total_projected_variance, 2),
            "months_remaining": months_remaining,
            "summary": f"Projected year-end variance: {total_projected_variance:,.2f}"
        }
```

### assets/autonomous-cfo/src/logic/intelligence_engine.py

```python
from src.connectors.odoo_client import OdooClient
from datetime import datetime, timedelta
import collections
from src.logic.openclaw_intelligence import OpenClawIntelligence
import logging

logger = logging.getLogger(__name__)

class IntelligenceEngine:
    def __init__(self, client: OdooClient):
        self.client = client
        self._ai_error = None
        try:
            from src.logic.openclaw_intelligence import OpenClawIntelligence
            self.ai = OpenClawIntelligence()
        except Exception as e:
            self.ai = None
            self._ai_error = str(e)
            logger.warning(f"OpenClawIntelligence not available: {e}")

    def get_ai_anomaly_report(self):
        """Use OpenClaw intelligence to perform advanced anomaly detection on recent moves."""
        if not self.ai:
            error_msg = f"OpenClaw intelligence not configured: {self._ai_error}" if self._ai_error else "OpenClaw intelligence not configured."
            return {"error": error_msg, "fallback": "Use detect_anomalies() for rules-based analysis"}
        
        moves = self.client.search_read(
            'account.move',
            domain=[('state', '=', 'posted')],
            fields=['name', 'partner_id', 'amount_total', 'invoice_date', 'move_type', 'ref'],
            limit=50
        )
        try:
            return self.ai.analyze_anomalies(moves)
        except Exception as e:
            return f"AI Analysis failed: {str(e)}"

    def ask(self, query: str):
        """Perform a natural language query using Odoo data as context."""
        if not self.ai:
            error_msg = f"OpenClaw intelligence not configured: {self._ai_error}" if self._ai_error else "OpenClaw intelligence not configured."
            return {"error": error_msg, "fallback": "Use structured reports for deterministic analysis"}

        # Strategy: Fetch a broad set of recent data as context
        context = {
            "recent_moves": self.client.search_read(
                'account.move', 
                domain=[('state', '=', 'posted')], 
                fields=['name', 'partner_id', 'amount_total', 'invoice_date', 'move_type', 'ref'],
                limit=20
            ),
            "cash_flow": self.client.search_read(
                'account.account', 
                domain=[('account_type', '=', 'asset_cash')], 
                fields=['name', 'code', 'current_balance']
            )
        }
        return self.ai.natural_language_query(query, context)

    def get_vat_report(self, date_from, date_to):
        """
        Calculate VAT liability (Output vs Input) for a given period.
        Based on account.move.line tax_tag_ids or accounts.
        """
        # Fetch journal items for the period that have tax tags or are in tax accounts
        # In Odoo, tax lines usually have a tax_line_id or tax_tag_ids.
        # We'll look for lines with tax_tag_ids.
        
        domain = [
            ('date', '>=', date_from),
            ('date', '<=', date_to),
            ('parent_state', '=', 'posted'),
            ('tax_line_id', '!=', False)
        ]
        
        tax_lines = self.client.search_read(
            'account.move.line',
            domain=domain,
            fields=['debit', 'credit', 'tax_line_id', 'tax_tag_ids', 'move_type']
        )
        
        output_vat = 0.0
        input_vat = 0.0
        
        for line in tax_lines:
            # move_type in account.move: 'out_invoice', 'out_refund' -> Output VAT
            # move_type in account.move: 'in_invoice', 'in_refund' -> Input VAT
            # Note: account.move.line has move_type as well.
            
            if line['move_type'] in ['out_invoice', 'out_refund']:
                # For sales, credit is usually positive VAT, debit is refund
                output_vat += (line['credit'] - line['debit'])
            elif line['move_type'] in ['in_invoice', 'in_refund']:
                # For purchases, debit is usually positive VAT, credit is refund
                input_vat += (line['debit'] - line['credit'])
        
        return {
            'period': f"{date_from} to {date_to}",
            'output_vat': output_vat,
            'input_vat': input_vat,
            'net_vat_liability': output_vat - input_vat,
            'currency': self._get_company_currency()
        }

    def get_trend_analysis(self, months=6):
        """
        Compare MoM revenue and spending.
        """
        today = datetime.now()
        trends = []
        
        for i in range(months):
            start_date = (today.replace(day=1) - timedelta(days=i*30)).replace(day=1)
            # Find the end of that month
            next_month = (start_date + timedelta(days=32)).replace(day=1)
            end_date = next_month - timedelta(days=1)
            
            start_str = start_date.strftime('%Y-%m-%d')
            end_str = end_date.strftime('%Y-%m-%d')
            
            # Fetch Revenue (out_invoice)
            rev_domain = [
                ('move_type', '=', 'out_invoice'),
                ('state', '=', 'posted'),
                ('invoice_date', '>=', start_str),
                ('invoice_date', '<=', end_str)
            ]
            revenues = self.client.search_read('account.move', domain=rev_domain, fields=['amount_total'])
            total_rev = sum(r['amount_total'] for r in revenues)
            
            # Fetch Spending (in_invoice)
            exp_domain = [
                ('move_type', '=', 'in_invoice'),
                ('state', '=', 'posted'),
                ('invoice_date', '>=', start_str),
                ('invoice_date', '<=', end_str)
            ]
            expenses = self.client.search_read('account.move', domain=exp_domain, fields=['amount_total'])
            total_exp = sum(e['amount_total'] for e in expenses)
            
            trends.append({
                'month': start_date.strftime('%Y-%m'),
                'revenue': total_rev,
                'spending': total_exp
            })
            
        trends.reverse() # Chronological order
        return trends

    def detect_anomalies(self):
        """
        Basic check for unusual transactions.
        """
        anomalies = []
        
        # 1. Duplicate Bills (same partner, same reference, different id)
        # We'll check recent vendor bills
        recent_bills = self.client.search_read(
            'account.move',
            domain=[('move_type', '=', 'in_invoice'), ('state', '!=', 'cancel')],
            fields=['ref', 'partner_id', 'amount_total', 'invoice_date'],
            limit=500
        )
        
        seen_refs = collections.defaultdict(list)
        for bill in recent_bills:
            if bill['ref'] and bill['partner_id']:
                key = (bill['partner_id'][0], bill['ref'])
                seen_refs[key].append(bill)
        
        for key, bills in seen_refs.items():
            if len(bills) > 1:
                anomalies.append({
                    'type': 'potential_duplicate',
                    'details': f"Multiple bills found for partner {bills[0]['partner_id'][1]} with reference {key[1]}",
                    'entities': [b['id'] for b in bills]
                })

        # 2. Missing Tax Codes on posted invoices
        missing_tax = self.client.search_read(
            'account.move',
            domain=[
                ('move_type', 'in', ['out_invoice', 'in_invoice']),
                ('state', '=', 'posted'),
                ('amount_tax', '=', 0),
                ('amount_total', '>', 0)
            ],
            fields=['name', 'partner_id', 'amount_total'],
            limit=100
        )
        for move in missing_tax:
            anomalies.append({
                'type': 'missing_tax',
                'details': f"Posted transaction {move['name']} has zero tax amount.",
                'entity_id': move['id']
            })

        # 3. Outliers in payment amounts (very simple: > 5x average of last 100 payments)
        payments = self.client.search_read(
            'account.payment',
            domain=[('state', '=', 'posted')],
            fields=['amount', 'name'],
            limit=100,
            order='id desc'
        )
        if payments:
            avg_payment = sum(p['amount'] for p in payments) / len(payments)
            for p in payments[:10]: # Check most recent 10 against the avg of 100
                if p['amount'] > avg_payment * 5:
                    anomalies.append({
                        'type': 'payment_outlier',
                        'details': f"Payment {p['name']} is significantly higher than average ({p['amount']} vs avg {avg_payment:.2f})",
                        'entity_id': p['id']
                    })

        return anomalies

    def _get_company_currency(self):
        company = self.client.search_read('res.company', limit=1, fields=['currency_id'])
        if company:
            return company[0]['currency_id'][1]
        return "Unknown"
```

### assets/autonomous-cfo/src/logic/reporting_standards.py

```python
"""
Automatic detection of company reporting standards based on jurisdiction.
Supports IFRS, US GAAP, Ind-AS, and other local standards.
"""
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass


@dataclass
class ReportingStandard:
    """Represents an accounting reporting standard."""
    code: str
    name: str
    jurisdiction: str
    balance_sheet_order: str  # "liquidity" or "persistence"
    currency_placement: str   # "before" or "after"
    negative_format: str      # "brackets" or "minus"
    date_format: str          # "DMY", "MDY", "YMD"
    thousand_separator: str
    decimal_separator: str
    equity_disclosure: str    # "full", "abbreviated"
    cash_flow_method: str     # "indirect", "direct", "both"
    

# Global reporting standards registry
STANDARDS: Dict[str, ReportingStandard] = {
    # IFRS (International)
    "IFRS": ReportingStandard(
        code="IFRS",
        name="International Financial Reporting Standards",
        jurisdiction="International",
        balance_sheet_order="liquidity",
        currency_placement="before",
        negative_format="brackets",
        date_format="DMY",
        thousand_separator=",",
        decimal_separator=".",
        equity_disclosure="full",
        cash_flow_method="indirect",
    ),
    
    # US GAAP
    "US_GAAP": ReportingStandard(
        code="US_GAAP",
        name="United States Generally Accepted Accounting Principles",
        jurisdiction="United States",
        balance_sheet_order="liquidity",
        currency_placement="before",
        negative_format="brackets",
        date_format="MDY",
        thousand_separator=",",
        decimal_separator=".",
        equity_disclosure="full",
        cash_flow_method="both",
    ),
    
    # Ind-AS (India)
    "IND_AS": ReportingStandard(
        code="IND_AS",
        name="Indian Accounting Standards",
        jurisdiction="India",
        balance_sheet_order="persistence",
        currency_placement="before",
        negative_format="brackets",
        date_format="DMY",
        thousand_separator=",",
        decimal_separator=".",
        equity_disclosure="full",
        cash_flow_method="indirect",
    ),
    
    # UK GAAP
    "UK_GAAP": ReportingStandard(
        code="UK_GAAP",
        name="United Kingdom Generally Accepted Accounting Practice",
        jurisdiction="United Kingdom",
        balance_sheet_order="persistence",
        currency_placement="before",
        negative_format="brackets",
        date_format="DMY",
        thousand_separator=",",
        decimal_separator=".",
        equity_disclosure="full",
        cash_flow_method="indirect",
    ),
    
    # UAE (IFRS adopted)
    "UAE_IFRS": ReportingStandard(
        code="UAE_IFRS",
        name="UAE Accounting Standards (IFRS Adopted)",
        jurisdiction="United Arab Emirates",
        balance_sheet_order="liquidity",
        currency_placement="before",
        negative_format="brackets",
        date_format="DMY",
        thousand_separator=",",
        decimal_separator=".",
        equity_disclosure="full",
        cash_flow_method="indirect",
    ),
    
    # Saudi Arabia
    "SOCPA": ReportingStandard(
        code="SOCPA",
        name="Saudi Organization for Certified Public Accountants",
        jurisdiction="Saudi Arabia",
        balance_sheet_order="liquidity",
        currency_placement="before",
        negative_format="brackets",
        date_format="DMY",
        thousand_separator=",",
        decimal_separator=".",
        equity_disclosure="full",
        cash_flow_method="indirect",
    ),
    
    # European Union (IFRS mandated for listed)
    "EU_IFRS": ReportingStandard(
        code="EU_IFRS",
        name="EU IFRS (IAS Regulation)",
        jurisdiction="European Union",
        balance_sheet_order="liquidity",
        currency_placement="after",  # Many EU countries
        negative_format="brackets",
        date_format="DMY",
        thousand_separator=".",      # Many EU countries use .
        decimal_separator=",",       # Many EU countries use ,
        equity_disclosure="full",
        cash_flow_method="indirect",
    ),
    
    # China
    "CAS": ReportingStandard(
        code="CAS",
        name="Chinese Accounting Standards",
        jurisdiction="China",
        balance_sheet_order="liquidity",
        currency_placement="before",
        negative_format="brackets",
        date_format="YMD",
        thousand_separator=",",
        decimal_separator=".",
        equity_disclosure="full",
        cash_flow_method="direct",
    ),
    
    # Japan
    "JGAAP": ReportingStandard(
        code="JGAAP",
        name="Japanese Generally Accepted Accounting Principles",
        jurisdiction="Japan",
        balance_sheet_order="liquidity",
        currency_placement="before",
        negative_format="brackets",
        date_format="YMD",
        thousand_separator=",",
        decimal_separator=".",
        equity_disclosure="full",
        cash_flow_method="indirect",
    ),
    
    # Canada (ASPE/IFRS)
    "ASPE": ReportingStandard(
        code="ASPE",
        name="Accounting Standards for Private Enterprises (Canada)",
        jurisdiction="Canada",
        balance_sheet_order="liquidity",
        currency_placement="before",
        negative_format="brackets",
        date_format="MDY",
        thousand_separator=",",
        decimal_separator=".",
        equity_disclosure="full",
        cash_flow_method="indirect",
    ),
    
    # Australia
    "AASB": ReportingStandard(
        code="AASB",
        name="Australian Accounting Standards Board",
        jurisdiction="Australia",
        balance_sheet_order="liquidity",
        currency_placement="before",
        negative_format="brackets",
        date_format="DMY",
        thousand_separator=",",
        decimal_separator=".",
        equity_disclosure="full",
        cash_flow_method="indirect",
    ),
}

# Country to standard mapping
COUNTRY_STANDARD_MAP: Dict[str, str] = {
    # IFRS jurisdictions
    "AE": "UAE_IFRS",     # UAE
    "SA": "SOCPA",        # Saudi Arabia
    "AU": "AASB",         # Australia
    "NZ": "AASB",         # New Zealand (similar to AASB)
    
    # IFRS default for many
    "GB": "UK_GAAP",      # UK
    "DE": "EU_IFRS",      # Germany
    "FR": "EU_IFRS",      # France
    "NL": "EU_IFRS",      # Netherlands
    "ES": "EU_IFRS",      # Spain
    "IT": "EU_IFRS",      # Italy
    "BE": "EU_IFRS",      # Belgium
    "SE": "EU_IFRS",      # Sweden
    "PL": "EU_IFRS",      # Poland
    
    # Specific standards
    "US": "US_GAAP",      # USA
    "IN": "IND_AS",       # India
    "CN": "CAS",          # China
    "JP": "JGAAP",        # Japan
    "CA": "ASPE",         # Canada
    
    # Default to IFRS
    "DEFAULT": "IFRS",
}


class ReportingStandardDetector:
    """Detects the appropriate reporting standard for a company."""
    
    def __init__(self, client):
        self.client = client
    
    def detect(self, company_id: int) -> ReportingStandard:
        """
        Detect the reporting standard for a company based on:
        1. Company country/jurisdiction
        2. Chart of accounts structure
        3. Fiscal year configuration
        """
        # Get company info
        companies = self.client.read("res.company", [company_id], ["country_id", "name", "currency_id"])
        if not companies:
            return STANDARDS["IFRS"]
        
        company = companies[0]
        country_id = company.get("country_id")
        
        # Detect from country
        if country_id:
            country_code = country_id[1] if isinstance(country_id, (list, tuple)) else country_id
            # Get country code from Odoo (might be name or code)
            countries = self.client.read("res.country", [country_id[0] if isinstance(country_id, (list, tuple)) else country_id], ["code"])
            if countries:
                country_code = countries[0].get("code", "DEFAULT")
                standard_code = COUNTRY_STANDARD_MAP.get(country_code, COUNTRY_STANDARD_MAP["DEFAULT"])
                return STANDARDS[standard_code]
        
        # Default to IFRS
        return STANDARDS["IFRS"]
    
    def get_standard(self, code: str) -> Optional[ReportingStandard]:
        """Get a reporting standard by code."""
        return STANDARDS.get(code)
    
    def list_standards(self) -> List[str]:
        """List all available reporting standards."""
        return list(STANDARDS.keys())


def format_amount(amount: float, standard: ReportingStandard, currency: str = "") -> str:
    """Format an amount according to the reporting standard."""
    # Format number
    abs_amount = abs(amount)
    
    # Thousand separator
    if abs_amount >= 1000:
        formatted = f"{abs_amount:,.2f}"
        if standard.thousand_separator != ",":
            formatted = formatted.replace(",", "TEMP").replace(".", standard.decimal_separator).replace("TEMP", standard.thousand_separator)
    else:
        formatted = f"{abs_amount:.2f}".replace(".", standard.decimal_separator)
    
    # Negative format
    if amount < 0:
        if standard.negative_format == "brackets":
            formatted = f"({formatted})"
        else:
            formatted = f"-{formatted}"
    
    # Currency placement
    if currency:
        if standard.currency_placement == "before":
            formatted = f"{currency} {formatted}"
        else:
            formatted = f"{formatted} {currency}"
    
    return formatted


def format_date(date_str: str, standard: ReportingStandard) -> str:
    """Format a date according to the reporting standard."""
    from datetime import datetime
    
    if not date_str:
        return ""
    
    # Parse ISO date
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        return date_str
    
    # Format according to standard
    if standard.date_format == "DMY":
        return dt.strftime("%d/%m/%Y")
    elif standard.date_format == "MDY":
        return dt.strftime("%m/%d/%Y")
    else:  # YMD
        return dt.strftime("%Y/%m/%d")


def get_statement_title(statement_type: str, standard: ReportingStandard) -> str:
    """Get the appropriate title for a financial statement."""
    titles = {
        "balance_sheet": {
            "IFRS": "Statement of Financial Position",
            "US_GAAP": "Balance Sheet",
            "IND_AS": "Balance Sheet",
            "DEFAULT": "Statement of Financial Position",
        },
        "profit_loss": {
            "IFRS": "Statement of Profit or Loss and Other Comprehensive Income",
            "US_GAAP": "Statement of Income",
            "IND_AS": "Statement of Profit and Loss",
            "DEFAULT": "Statement of Profit or Loss",
        },
        "cash_flow": {
            "IFRS": "Statement of Cash Flows",
            "US_GAAP": "Statement of Cash Flows",
            "IND_AS": "Cash Flow Statement",
            "DEFAULT": "Statement of Cash Flows",
        },
        "equity": {
            "IFRS": "Statement of Changes in Equity",
            "US_GAAP": "Statement of Stockholders' Equity",
            "IND_AS": "Statement of Changes in Equity",
            "DEFAULT": "Statement of Changes in Equity",
        },
    }
    
    statement_titles = titles.get(statement_type, {})
    return statement_titles.get(standard.code, statement_titles.get("DEFAULT", statement_type.replace("_", " ").title()))
```

### assets/autonomous-cfo/src/reporters/__init__.py

```python
# Reporters module
from .base import BaseReporter, ReportResult
from .health import FinancialHealthReporter
from .revenue import RevenueReporter
from .aging import AgingReporter
from .expenses import ExpenseReporter
from .executive import ExecutiveReporter
from .adhoc import AdHocReporter
from .financial_statements import FinancialStatementReporter

__all__ = [
    "BaseReporter", 
    "ReportResult", 
    "FinancialHealthReporter",
    "RevenueReporter",
    "AgingReporter", 
    "ExpenseReporter",
    "ExecutiveReporter",
    "AdHocReporter",
    "FinancialStatementReporter"
]
```

### assets/autonomous-cfo/src/reporters/adhoc.py

```python
"""
Ad-hoc Custom Report Generator
"""
from typing import Dict, Any, List
from datetime import datetime
from collections import defaultdict

from .base import BaseReporter, ReportResult


class AdHocReporter(BaseReporter):
    """Custom ad-hoc report builder"""
    
    def get_required_params(self) -> List[str]:
        return ["date_from", "date_to", "metric_a"]
    
    def generate(self, **params) -> ReportResult:
        from ..visualizers.chart_factory import ChartFactory
        from ..visualizers.whatsapp_cards import WhatsAppCardGenerator
        from ..visualizers.pdf_report import PDFReportGenerator
        
        date_from = params["date_from"]
        date_to = params["date_to"]
        metric_a = params["metric_a"]
        metric_b = params.get("metric_b")
        
        data_a = self._get_metric(metric_a, date_from, date_to)
        data_b = self._get_metric(metric_b, date_from, date_to) if metric_b else None
        
        chart_factory = ChartFactory()
        card_gen = WhatsAppCardGenerator()
        
        cards = []
        total_a = sum(d["value"] for d in data_a)
        cards.append(card_gen.generate_kpi_card(
            title=metric_a.title(),
            value=self.format_currency(total_a),
            subtitle=f"{date_from} to {date_to}",
            filename="adhoc_a.png"
        ))
        
        if data_b:
            total_b = sum(d["value"] for d in data_b)
            cards.append(card_gen.generate_kpi_card(
                title=metric_b.title(),
                value=self.format_currency(total_b),
                subtitle=f"vs {metric_a}",
                filename="adhoc_b.png"
            ))
        
        return ReportResult(
            report_type="adhoc",
            title=f"Ad-hoc: {metric_a}" + (f" vs {metric_b}" if metric_b else ""),
            period=f"{date_from} to {date_to}",
            generated_at=datetime.now(),
            data={"a": data_a, "b": data_b},
            charts=[],
            whatsapp_cards=cards,
            summary=f"{metric_a}: {self.format_currency(total_a)}",
            confidence="high",
            methodology="Custom query"
        )
    
    def _get_metric(self, metric: str, date_from: str, date_to: str) -> List[Dict]:
        metric = metric.lower()
        domain = [("invoice_date", ">=", date_from), ("invoice_date", "<=", date_to), ("state", "=", "posted")]
        
        if "revenue" in metric or "sales" in metric:
            domain.append(("move_type", "=", "out_invoice"))
        elif "expense" in metric:
            domain.append(("move_type", "=", "in_invoice"))
        else:
            domain.append(("move_type", "=", "out_invoice"))
        
        records = self.client.search_read("account.move", domain=domain, fields=["invoice_date", "amount_total"])
        
        grouped = defaultdict(float)
        for r in records:
            if r.get("invoice_date"):
                grouped[r["invoice_date"][:7]] += r.get("amount_total", 0)
        
        return [{"period": k, "value": v} for k, v in sorted(grouped.items())]
```

### assets/autonomous-cfo/src/reporters/aging.py

```python
"""
AR/AP Aging Reporter - Who owes you, who you owe, overdue buckets
"""
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from collections import defaultdict

from .base import BaseReporter, ReportResult


class AgingReporter(BaseReporter):
    """
    Generates AR/AP aging report including:
    - Accounts receivable aging (0-30, 31-60, 61-90, 90+)
    - Accounts payable aging
    - Overdue analysis
    - Collection priority
    """
    
    def get_required_params(self) -> List[str]:
        return ["as_of_date"]
    
    def generate(self, **params) -> ReportResult:
        as_of = params.get("as_of_date", datetime.now().strftime("%Y-%m-%d"))
        buckets = params.get("buckets", [30, 60, 90])
        
        # Gather data
        ar_aging = self._get_ar_aging(as_of, buckets)
        ap_aging = self._get_ap_aging(as_of, buckets)
        summary = self._get_aging_summary(ar_aging, ap_aging)
        
        data = {
            "as_of_date": as_of,
            "buckets": buckets,
            "ar_aging": ar_aging,
            "ap_aging": ap_aging,
            "summary": summary
        }
        
        # Generate visualizations
        from ..visualizers.chart_factory import ChartFactory
        from ..visualizers.whatsapp_cards import WhatsAppCardGenerator
        from ..visualizers.pdf_report import PDFReportGenerator
        
        chart_factory = ChartFactory()
        card_gen = WhatsAppCardGenerator()
        pdf_gen = PDFReportGenerator()
        
        charts = []
        
        # AR by bucket chart
        if summary.get("ar_by_bucket"):
            labels = list(summary["ar_by_bucket"].keys())
            values = list(summary["ar_by_bucket"].values())
            charts.append(chart_factory.generate_chart(
                {"x": labels, "y": values},
                "bar",
                "AR Aging Buckets",
                f"ar_aging_{datetime.now().strftime('%Y%m%d')}.png"
            ))
        
        # WhatsApp cards
        cards = []
        
        # Total AR card
        cards.append(card_gen.generate_kpi_card(
            title="Total Receivables",
            value=self.format_currency(summary.get("total_ar", 0)),
            subtitle=f"As of {as_of}",
            filename="aging_ar.png"
        ))
        
        # Overdue AR card
        cards.append(card_gen.generate_kpi_card(
            title="Overdue Receivables",
            value=self.format_currency(summary.get("ar_overdue", 0)),
            change={"percentage": (summary.get("ar_overdue", 0) / max(summary.get("total_ar", 1), 1)) * 100, "direction": "down"},
            subtitle=f"{summary.get('overdue_ar_count', 0)} invoices",
            filename="aging_overdue.png"
        ))
        
        # Total AP card
        cards.append(card_gen.generate_kpi_card(
            title="Total Payables",
            value=self.format_currency(summary.get("total_ap", 0)),
            subtitle=f"As of {as_of}",
            filename="aging_ap.png"
        ))
        
        # PDF report
        sections = [
            {
                "title": "Summary",
                "content": {
                    "Total Receivables": summary.get("total_ar", 0),
                    "Total Payables": summary.get("total_ap", 0),
                    "Net Position": summary.get("total_ar", 0) - summary.get("total_ap", 0),
                    "Overdue AR": summary.get("ar_overdue", 0),
                }
            },
            {
                "title": "AR Aging Buckets",
                "content": summary.get("ar_by_bucket", {})
            },
            {
                "title": "AP Aging Buckets", 
                "content": summary.get("ap_by_bucket", {})
            },
            {
                "title": "Top Overdue Customers",
                "content": self._format_top_overdue(ar_aging)
            }
        ]
        
        pdf_path = pdf_gen.generate_report(
            title="AR/AP Aging Report",
            subtitle=f"As of {as_of}",
            sections=sections,
            metadata={"methodology": "account.move: out_invoice/in_invoice, payment_state, invoice_date_due"},
            filename=f"aging_{datetime.now().strftime('%Y%m%d')}.pdf"
        )
        
        summary_text = f"AR: {self.format_currency(summary.get('total_ar', 0))} | "
        summary_text += f"AP: {self.format_currency(summary.get('total_ap', 0))} | "
        summary_text += f"Overdue: {self.format_currency(summary.get('ar_overdue', 0))}"
        
        return ReportResult(
            report_type="aging",
            title="AR/AP Aging Report",
            period=f"As of {as_of}",
            generated_at=datetime.now(),
            data=data,
            charts=charts,
            pdf_path=pdf_path,
            whatsapp_cards=cards,
            summary=summary_text,
            confidence="high",
            methodology="account.move: move_type, state=posted, payment_state, invoice_date_due"
        )
    
    def _get_ar_aging(self, as_of: str, buckets: List[int]) -> List[Dict]:
        """Get AR aging by customer"""
        domain = [
            ("move_type", "=", "out_invoice"),
            ("state", "=", "posted"),
            ("payment_state", "in", ["not_paid", "partial"]),
            ("amount_residual", ">", 0)
        ]
        
        invoices = self.client.search_read(
            "account.move",
            domain=domain,
            fields=["partner_id", "amount_residual", "invoice_date_due", "name"],
            limit=1000
        )
        
        as_of_date = datetime.strptime(as_of, "%Y-%m-%d")
        aged = []
        
        for inv in invoices:
            if not inv.get("invoice_date_due") or not inv.get("partner_id"):
                continue
            
            due_date = datetime.strptime(inv["invoice_date_due"], "%Y-%m-%d")
            days_overdue = (as_of_date - due_date).days
            
            # Determine bucket
            bucket = "Current"
            if days_overdue > buckets[-1]:
                bucket = f"{buckets[-1]}+ days"
            else:
                for i, b in enumerate(buckets):
                    if days_overdue <= 0:
                        bucket = "Current"
                        break
                    prev = buckets[i-1] if i > 0 else 0
                    if prev < days_overdue <= b:
                        bucket = f"{prev}-{b} days"
                        break
            
            aged.append({
                "customer": inv["partner_id"][1] if isinstance(inv["partner_id"], list) else str(inv["partner_id"]),
                "invoice": inv.get("name", ""),
                "amount": inv["amount_residual"],
                "due_date": inv["invoice_date_due"],
                "days_overdue": max(days_overdue, 0),
                "bucket": bucket
            })
        
        return aged
    
    def _get_ap_aging(self, as_of: str, buckets: List[int]) -> List[Dict]:
        """Get AP aging by vendor"""
        domain = [
            ("move_type", "=", "in_invoice"),
            ("state", "=", "posted"),
            ("payment_state", "in", ["not_paid", "partial"]),
            ("amount_residual", ">", 0)
        ]
        
        bills = self.client.search_read(
            "account.move",
            domain=domain,
            fields=["partner_id", "amount_residual", "invoice_date_due", "name"],
            limit=1000
        )
        
        as_of_date = datetime.strptime(as_of, "%Y-%m-%d")
        aged = []
        
        for bill in bills:
            if not bill.get("invoice_date_due") or not bill.get("partner_id"):
                continue
            
            due_date = datetime.strptime(bill["invoice_date_due"], "%Y-%m-%d")
            days_overdue = (as_of_date - due_date).days
            
            bucket = "Current"
            if days_overdue > 0:
                if days_overdue > buckets[-1]:
                    bucket = f"{buckets[-1]}+ days"
                else:
                    for i, b in enumerate(buckets):
                        prev = buckets[i-1] if i > 0 else 0
                        if prev < days_overdue <= b:
                            bucket = f"{prev}-{b} days"
                            break
            
            aged.append({
                "vendor": bill["partner_id"][1] if isinstance(bill["partner_id"], list) else str(bill["partner_id"]),
                "bill": bill.get("name", ""),
                "amount": bill["amount_residual"],
                "due_date": bill["invoice_date_due"],
                "days_overdue": max(days_overdue, 0),
                "bucket": bucket
            })
        
        return aged
    
    def _get_aging_summary(self, ar_aging: List, ap_aging: List) -> Dict:
        """Summarize aging data"""
        ar_by_bucket = defaultdict(float)
        ap_by_bucket = defaultdict(float)
        
        for item in ar_aging:
            ar_by_bucket[item["bucket"]] += item["amount"]
        
        for item in ap_aging:
            ap_by_bucket[item["bucket"]] += item["amount"]
        
        total_ar = sum(item["amount"] for item in ar_aging)
        total_ap = sum(item["amount"] for item in ap_aging)
        
        ar_overdue = sum(item["amount"] for item in ar_aging if item["days_overdue"] > 0)
        overdue_count = sum(1 for item in ar_aging if item["days_overdue"] > 0)
        
        return {
            "total_ar": total_ar,
            "total_ap": total_ap,
            "ar_overdue": ar_overdue,
            "overdue_ar_count": overdue_count,
            "ar_by_bucket": dict(ar_by_bucket),
            "ap_by_bucket": dict(ap_by_bucket)
        }
    
    def _format_top_overdue(self, ar_aging: List) -> Dict:
        """Get top overdue customers"""
        customer_totals = defaultdict(float)
        for item in ar_aging:
            if item["days_overdue"] > 0:
                customer_totals[item["customer"]] += item["amount"]
        
        sorted_customers = sorted(customer_totals.items(), key=lambda x: x[1], reverse=True)[:5]
        return {name: self.format_currency(amt) for name, amt in sorted_customers}
```

### assets/autonomous-cfo/src/reporters/base.py

```python
"""
Base Reporter - Abstract base class for all financial reports
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, Any, List, Optional
from datetime import datetime


@dataclass
class ReportResult:
    """Container for report output"""
    report_type: str
    title: str
    period: str
    generated_at: datetime
    data: Dict[str, Any]
    charts: List[str]  # Paths to generated chart images
    pdf_path: Optional[str] = None
    whatsapp_cards: List[str] = None  # List of card image paths
    summary: str = ""  # One-line executive summary
    confidence: str = "high"  # high, medium, low
    methodology: str = ""  # How numbers were calculated
    caveats: List[str] = None  # Any limitations or assumptions
    
    def __post_init__(self):
        if self.whatsapp_cards is None:
            self.whatsapp_cards = []
        if self.caveats is None:
            self.caveats = []


class BaseReporter(ABC):
    """Abstract base class for all report types"""
    
    def __init__(self, finance_engine, intelligence_engine=None):
        self.finance = finance_engine
        self.intelligence = intelligence_engine
        self.client = finance_engine.client
    
    @abstractmethod
    def generate(self, **params) -> ReportResult:
        """Generate the report. Must be implemented by subclasses."""
        pass
    
    @abstractmethod
    def get_required_params(self) -> List[str]:
        """Return list of required parameter names."""
        pass
    
    def format_currency(self, amount: float, currency: str = "AED") -> str:
        """Format number as currency string"""
        if amount >= 1_000_000:
            return f"{amount/1_000_000:.2f}M {currency}"
        elif amount >= 1_000:
            return f"{amount/1_000:.2f}K {currency}"
        else:
            return f"{amount:.2f} {currency}"
    
    def format_percentage(self, value: float, decimals: int = 1) -> str:
        """Format as percentage string"""
        return f"{value:.{decimals}f}%"
    
    def calculate_change(self, current: float, previous: float) -> Dict[str, Any]:
        """Calculate period-over-period change"""
        if previous == 0:
            return {
                "absolute": current,
                "percentage": 100.0 if current > 0 else 0.0,
                "direction": "up" if current > 0 else "neutral"
            }
        
        change = current - previous
        pct = (change / abs(previous)) * 100
        
        return {
            "absolute": change,
            "percentage": pct,
            "direction": "up" if change > 0 else ("down" if change < 0 else "neutral")
        }
    
    def get_methodology_note(self, model: str, domain: List, fields: List[str]) -> str:
        """Generate methodology note for transparency"""
        return f"Source: Odoo {model} | Filters: {domain} | Fields: {', '.join(fields)}"
    
    def validate_params(self, params: Dict[str, Any]) -> List[str]:
        """
        Validate parameters and return list of issues.
        Empty list means params are valid.
        """
        issues = []
        
        # Check required params
        for param in self.get_required_params():
            if param not in params or params[param] is None:
                issues.append(f"Missing required parameter: {param}")
        
        # Validate date ranges
        if "date_from" in params and "date_to" in params:
            try:
                from datetime import datetime
                start = datetime.strptime(params["date_from"], "%Y-%m-%d")
                end = datetime.strptime(params["date_to"], "%Y-%m-%d")
                if start > end:
                    issues.append("date_from cannot be after date_to")
            except ValueError:
                issues.append("Invalid date format. Use YYYY-MM-DD")
        
        return issues
```

### assets/autonomous-cfo/src/reporters/executive.py

```python
"""
Executive Summary Reporter - One-page CFO snapshot
"""
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta

from .base import BaseReporter, ReportResult
from .health import FinancialHealthReporter
from .revenue import RevenueReporter
from .aging import AgingReporter
from .expenses import ExpenseReporter


class ExecutiveReporter(BaseReporter):
    """
    Generates executive summary combining:
    - Key financial metrics
    - Health indicators
    - Top risks/opportunities
    - Action items
    """
    
    def get_required_params(self) -> List[str]:
        return ["date_from", "date_to"]
    
    def generate(self, **params) -> ReportResult:
        date_from = params["date_from"]
        date_to = params["date_to"]
        
        # Gather data from other reporters
        health_reporter = FinancialHealthReporter(self.finance, self.intelligence)
        revenue_reporter = RevenueReporter(self.finance, self.intelligence)
        aging_reporter = AgingReporter(self.finance, self.intelligence)
        expense_reporter = ExpenseReporter(self.finance, self.intelligence)
        
        # Get summaries
        health_data = health_reporter._get_cash_position(params.get("company_id"))
        burn_data = health_reporter._calculate_burn_rate(date_from, date_to, params.get("company_id"))
        revenue_totals = revenue_reporter._get_totals(date_from, date_to)
        expense_totals = expense_reporter._get_expense_totals(date_from, date_to, False)
        
        # AR/AP summary
        as_of = params.get("as_of_date", date_to)
        ar_aging = aging_reporter._get_ar_aging(as_of, [30, 60, 90])
        ap_aging = aging_reporter._get_ap_aging(as_of, [30, 60, 90])
        aging_summary = aging_reporter._get_aging_summary(ar_aging, ap_aging)
        
        # Calculate KPIs
        net_income = revenue_totals.get("total_revenue", 0) - expense_totals.get("total", 0)
        margin = (net_income / max(revenue_totals.get("total_revenue", 1), 1)) * 100
        
        # Build executive data
        data = {
            "period": f"{date_from} to {date_to}",
            "kpis": {
                "revenue": revenue_totals.get("total_revenue", 0),
                "expenses": expense_totals.get("total", 0),
                "net_income": net_income,
                "margin_pct": margin,
                "total_ar": aging_summary.get("total_ar", 0),
                "total_ap": aging_summary.get("total_ap", 0),
                "cash_position": health_data.get("total_liquidity", 0),
                "runway_months": burn_data.get("runway_months", 0)
            },
            "alerts": self._generate_alerts(data={
                "margin": margin,
                "runway": burn_data.get("runway_months", 0),
                "ar_overdue": aging_summary.get("ar_overdue", 0),
                "ar_overdue_pct": (aging_summary.get("ar_overdue", 0) / max(aging_summary.get("total_ar", 1), 1)) * 100
            }),
            "recommendations": self._generate_recommendations(data={
                "margin": margin,
                "runway": burn_data.get("runway_months", 0),
                "ar_overdue_pct": (aging_summary.get("ar_overdue", 0) / max(aging_summary.get("total_ar", 1), 1)) * 100,
                "growth_pct": revenue_totals.get("growth_pct", 0)
            })
        }
        
        # Generate visualizations
        from ..visualizers.chart_factory import ChartFactory
        from ..visualizers.whatsapp_cards import WhatsAppCardGenerator
        from ..visualizers.pdf_report import PDFReportGenerator
        
        chart_factory = ChartFactory()
        card_gen = WhatsAppCardGenerator()
        pdf_gen = PDFReportGenerator()
        
        charts = []
        
        # KPI comparison chart
        kpis = data["kpis"]
        charts.append(chart_factory.generate_chart(
            {
                "labels": ["Revenue", "Expenses", "Net Income", "AR", "AP"],
                "values": [
                    kpis["revenue"],
                    kpis["expenses"],
                    max(kpis["net_income"], 0),  # Don't show negative
                    kpis["total_ar"],
                    kpis["total_ap"]
                ]
            },
            "bar",
            "Financial Overview",
            f"executive_overview_{datetime.now().strftime('%Y%m%d')}.png"
        ))
        
        # WhatsApp cards
        cards = []
        
        # Net Income card
        cards.append(card_gen.generate_kpi_card(
            title="Net Income",
            value=self.format_currency(kpis["net_income"]),
            change={"percentage": margin, "direction": "up" if kpis["net_income"] > 0 else "down"},
            subtitle=f"Margin: {margin:.1f}%",
            filename="exec_net_income.png"
        ))
        
        # Revenue card
        cards.append(card_gen.generate_kpi_card(
            title="Revenue",
            value=self.format_currency(kpis["revenue"]),
            change={"percentage": revenue_totals.get("growth_pct", 0), "direction": "up" if revenue_totals.get("growth_pct", 0) > 0 else "down"},
            subtitle=f"{revenue_totals.get('invoice_count', 0)} invoices",
            filename="exec_revenue.png"
        ))
        
        # Cash position card
        cards.append(card_gen.generate_kpi_card(
            title="Cash Position",
            value=self.format_currency(kpis["cash_position"]),
            subtitle=f"Runway: {kpis['runway_months']:.1f} months",
            filename="exec_cash.png"
        ))
        
        # AR/AP comparison card
        cards.append(card_gen.generate_comparison_card(
            title="Receivables vs Payables",
            items=[
                {"label": "Total AR", "value": self.format_currency(kpis["total_ar"]), "color": "#cd7f32"},
                {"label": "Total AP", "value": self.format_currency(kpis["total_ap"]), "color": "#c45c5c"},
                {"label": "Overdue AR", "value": self.format_currency(aging_summary.get("ar_overdue", 0)), "color": "#c45c5c"},
                {"label": "Net Position", "value": self.format_currency(kpis["total_ar"] - kpis["total_ap"]), "color": "#2e7d32" if kpis["total_ar"] > kpis["total_ap"] else "#c45c5c"}
            ],
            filename="exec_ar_ap.png"
        ))
        
        # PDF report
        sections = [
            {
                "title": "Executive Summary",
                "content": {
                    "Period": f"{date_from} to {date_to}",
                    "Report Date": datetime.now().strftime("%Y-%m-%d %H:%M")
                }
            },
            {
                "title": "Key Performance Indicators",
                "content": {
                    "Revenue": self.format_currency(kpis["revenue"]),
                    "Expenses": self.format_currency(kpis["expenses"]),
                    "Net Income": self.format_currency(kpis["net_income"]),
                    "Profit Margin": f"{margin:.1f}%",
                    "Cash Position": self.format_currency(kpis["cash_position"]),
                    "Cash Runway": f"{kpis['runway_months']:.1f} months",
                    "Total Receivables": self.format_currency(kpis["total_ar"]),
                    "Total Payables": self.format_currency(kpis["total_ap"])
                }
            }
        ]
        
        if data["alerts"]:
            sections.append({
                "title": "Alerts",
                "content": data["alerts"]
            })
        
        if data["recommendations"]:
            sections.append({
                "title": "Recommendations",
                "content": data["recommendations"]
            })
        
        pdf_path = pdf_gen.generate_report(
            title="Executive Summary Report",
            subtitle=f"Period: {date_from} to {date_to}",
            sections=sections,
            metadata={"methodology": "Aggregated from Odoo financial modules"},
            filename=f"executive_{datetime.now().strftime('%Y%m%d')}.pdf"
        )
        
        summary = f"Revenue: {self.format_currency(kpis['revenue'])} | "
        summary += f"Net: {self.format_currency(kpis['net_income'])} ({margin:.1f}%) | "
        summary += f"Cash: {self.format_currency(kpis['cash_position'])}"
        
        return ReportResult(
            report_type="executive",
            title="Executive Summary Report",
            period=f"{date_from} to {date_to}",
            generated_at=datetime.now(),
            data=data,
            charts=charts,
            pdf_path=pdf_path,
            whatsapp_cards=cards,
            summary=summary,
            confidence="high",
            methodology="Aggregated from account.move, account.journal, account.account"
        )
    
    def _generate_alerts(self, data: Dict) -> List[str]:
        """Generate alerts based on KPIs"""
        alerts = []
        
        if data.get("margin", 0) < 10:
            alerts.append(f"Low profit margin ({data['margin']:.1f}%). Review cost structure.")
        
        if data.get("runway", 0) < 3:
            alerts.append(f"Critical: Cash runway under 3 months ({data['runway']:.1f} months).")
        elif data.get("runway", 0) < 6:
            alerts.append(f"Warning: Cash runway under 6 months ({data['runway']:.1f} months).")
        
        if data.get("ar_overdue_pct", 0) > 30:
            alerts.append(f"High overdue AR ({data['ar_overdue_pct']:.1f}%). Escalate collections.")
        
        return alerts
    
    def _generate_recommendations(self, data: Dict) -> List[str]:
        """Generate actionable recommendations"""
        recs = []
        
        if data.get("margin", 0) < 15:
            recs.append("Review top expense categories for cost optimization opportunities.")
        
        if data.get("ar_overdue_pct", 0) > 20:
            recs.append("Implement stricter payment terms and follow-up procedures.")
        
        if data.get("growth_pct", 0) < 0:
            recs.append("Revenue declining. Analyze customer churn and market conditions.")
        elif data.get("growth_pct", 0) > 20:
            recs.append("Strong growth. Ensure cash reserves support expansion.")
        
        if data.get("runway", 0) < 12:
            recs.append("Build cash reserves. Consider credit line for working capital.")
        
        return recs
```

### assets/autonomous-cfo/src/reporters/expenses.py

```python
"""
Expense Breakdown Reporter - By vendor, category, anomalies
"""
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from collections import defaultdict

from .base import BaseReporter, ReportResult


class ExpenseReporter(BaseReporter):
    """
    Generates expense breakdown including:
    - By vendor
    - By category/account
    - Monthly trends
    - Anomaly detection
    """
    
    def get_required_params(self) -> List[str]:
        return ["date_from", "date_to"]
    
    def generate(self, **params) -> ReportResult:
        date_from = params["date_from"]
        date_to = params["date_to"]
        group_by = params.get("group_by", "Category")
        include_draft = params.get("include_draft", False)
        
        # Gather data
        by_vendor = self._get_expenses_by_vendor(date_from, date_to, include_draft)
        by_category = self._get_expenses_by_category(date_from, date_to, include_draft)
        monthly = self._get_monthly_expenses(date_from, date_to, include_draft)
        totals = self._get_expense_totals(date_from, date_to, include_draft)
        anomalies = self._detect_expense_anomalies(date_from, date_to)
        
        data = {
            "period": f"{date_from} to {date_to}",
            "by_vendor": by_vendor,
            "by_category": by_category,
            "monthly": monthly,
            "totals": totals,
            "anomalies": anomalies,
            "group_by": group_by
        }
        
        # Generate visualizations
        from ..visualizers.chart_factory import ChartFactory
        from ..visualizers.whatsapp_cards import WhatsAppCardGenerator
        from ..visualizers.pdf_report import PDFReportGenerator
        
        chart_factory = ChartFactory()
        card_gen = WhatsAppCardGenerator()
        pdf_gen = PDFReportGenerator()
        
        charts = []
        
        # Expense trend
        if monthly:
            months = [m["month"] for m in monthly]
            expenses = [m["expenses"] for m in monthly]
            charts.append(chart_factory.generate_chart(
                {"x": months, "y": expenses, "y_label": "Expenses"},
                "line",
                "Monthly Expense Trend",
                f"expense_trend_{datetime.now().strftime('%Y%m%d')}.png"
            ))
        
        # Top vendors chart
        if by_vendor:
            labels = [v["vendor"][:20] for v in by_vendor[:8]]
            values = [v["amount"] for v in by_vendor[:8]]
            charts.append(chart_factory.generate_chart(
                {"labels": labels, "values": values},
                "horizontal_bar",
                "Top Vendors by Spend",
                f"top_vendors_{datetime.now().strftime('%Y%m%d')}.png"
            ))
        
        # WhatsApp cards
        cards = []
        
        # Total expenses card
        cards.append(card_gen.generate_kpi_card(
            title="Total Expenses",
            value=self.format_currency(totals.get("total", 0)),
            subtitle=f"{totals.get('bill_count', 0)} bills | Period: {date_from} to {date_to}",
            sparkline_data=[m["expenses"] for m in monthly[-6:]] if monthly else None,
            filename="expenses_total.png"
        ))
        
        # Avg monthly card
        avg_monthly = totals.get("total", 0) / max(len(monthly), 1)
        cards.append(card_gen.generate_kpi_card(
            title="Avg Monthly Spend",
            value=self.format_currency(avg_monthly),
            subtitle=f"Based on {len(monthly)} months",
            filename="expenses_avg.png"
        ))
        
        # Top vendor card
        if by_vendor:
            top = by_vendor[0]
            cards.append(card_gen.generate_kpi_card(
                title="Top Vendor",
                value=top["vendor"][:20],
                subtitle=self.format_currency(top["amount"]),
                filename="expenses_top_vendor.png"
            ))
        
        # Anomalies card
        if anomalies:
            cards.append(card_gen.generate_kpi_card(
                title="Anomalies Detected",
                value=str(len(anomalies)),
                subtitle="Unusual expense patterns",
                filename="expenses_anomalies.png"
            ))
        
        # PDF report
        sections = [
            {
                "title": "Expense Summary",
                "content": {
                    "Total Expenses": totals.get("total", 0),
                    "Bill Count": totals.get("bill_count", 0),
                    "Average Bill": totals.get("avg_bill", 0),
                    "Avg Monthly": avg_monthly
                }
            },
            {
                "title": "Top Vendors",
                "content": {v["vendor"]: self.format_currency(v["amount"]) for v in by_vendor[:10]}
            },
            {
                "title": "By Category",
                "content": {c["category"]: self.format_currency(c["amount"]) for c in by_category[:10]}
            }
        ]
        
        if anomalies:
            sections.append({
                "title": "Anomalies Detected",
                "content": [f"- {a['type']}: {a['details']}" for a in anomalies[:5]]
            })
        
        pdf_path = pdf_gen.generate_report(
            title="Expense Breakdown Report",
            subtitle=f"Period: {date_from} to {date_to}",
            sections=sections,
            metadata={"methodology": "account.move: move_type=in_invoice"},
            filename=f"expenses_{datetime.now().strftime('%Y%m%d')}.pdf"
        )
        
        summary = f"Expenses: {self.format_currency(totals.get('total', 0))} | "
        summary += f"Bills: {totals.get('bill_count', 0)} | "
        summary += f"Avg/Month: {self.format_currency(avg_monthly)}"
        
        return ReportResult(
            report_type="expenses",
            title="Expense Breakdown Report",
            period=f"{date_from} to {date_to}",
            generated_at=datetime.now(),
            data=data,
            charts=charts,
            pdf_path=pdf_path,
            whatsapp_cards=cards,
            summary=summary,
            confidence="high",
            methodology="account.move: move_type=in_invoice, state=posted"
        )
    
    def _get_expenses_by_vendor(self, date_from: str, date_to: str, include_draft: bool) -> List[Dict]:
        """Get expenses aggregated by vendor"""
        domain = [
            ("move_type", "=", "in_invoice"),
            ("invoice_date", ">=", date_from),
            ("invoice_date", "<=", date_to),
            ("partner_id", "!=", False)
        ]
        if not include_draft:
            domain.append(("state", "=", "posted"))
        
        bills = self.client.search_read(
            "account.move",
            domain=domain,
            fields=["partner_id", "amount_total"],
            limit=1000
        )
        
        vendor_totals = defaultdict(float)
        for bill in bills:
            if bill.get("partner_id"):
                vendor = bill["partner_id"][1] if isinstance(bill["partner_id"], list) else str(bill["partner_id"])
                vendor_totals[vendor] += bill["amount_total"]
        
        sorted_vendors = sorted(vendor_totals.items(), key=lambda x: x[1], reverse=True)
        return [{"vendor": v, "amount": a} for v, a in sorted_vendors]
    
    def _get_expenses_by_category(self, date_from: str, date_to: str, include_draft: bool) -> List[Dict]:
        """Get expenses by account category"""
        domain = [
            ("move_type", "=", "in_invoice"),
            ("invoice_date", ">=", date_from),
            ("invoice_date", "<=", date_to)
        ]
        if not include_draft:
            domain.append(("state", "=", "posted"))
        
        # Get journal items for expense invoices
        move_domain = domain.copy()
        moves = self.client.search_read(
            "account.move",
            domain=move_domain,
            fields=["id"],
            limit=1000
        )
        
        move_ids = [m["id"] for m in moves]
        
        if not move_ids:
            return []
        
        # Get lines grouped by account
        lines = self.client.search_read(
            "account.move.line",
            domain=[("move_id", "in", move_ids), ("account_id", "!=", False)],
            fields=["account_id", "debit"],
            limit=5000
        )
        
        category_totals = defaultdict(float)
        for line in lines:
            if line.get("account_id") and line.get("debit"):
                account = line["account_id"][1] if isinstance(line["account_id"], list) else str(line["account_id"])
                category_totals[account] += line["debit"]
        
        sorted_categories = sorted(category_totals.items(), key=lambda x: x[1], reverse=True)
        return [{"category": c, "amount": a} for c, a in sorted_categories]
    
    def _get_monthly_expenses(self, date_from: str, date_to: str, include_draft: bool) -> List[Dict]:
        """Get monthly expense breakdown"""
        start = datetime.strptime(date_from, "%Y-%m-%d")
        end = datetime.strptime(date_to, "%Y-%m-%d")
        
        monthly = []
        current = start.replace(day=1)
        
        while current <= end:
            next_month = (current + timedelta(days=32)).replace(day=1)
            month_end = (next_month - timedelta(days=1)).strftime("%Y-%m-%d")
            month_start = current.strftime("%Y-%m-%d")
            
            domain = [
                ("move_type", "=", "in_invoice"),
                ("invoice_date", ">=", month_start),
                ("invoice_date", "<=", month_end)
            ]
            if not include_draft:
                domain.append(("state", "=", "posted"))
            
            bills = self.client.search_read("account.move", domain=domain, fields=["amount_total"])
            expenses = sum(b["amount_total"] for b in bills)
            
            monthly.append({
                "month": current.strftime("%Y-%m"),
                "expenses": expenses,
                "bill_count": len(bills)
            })
            
            current = next_month
        
        return monthly
    
    def _get_expense_totals(self, date_from: str, date_to: str, include_draft: bool) -> Dict:
        """Get expense totals"""
        domain = [
            ("move_type", "=", "in_invoice"),
            ("invoice_date", ">=", date_from),
            ("invoice_date", "<=", date_to)
        ]
        if not include_draft:
            domain.append(("state", "=", "posted"))
        
        bills = self.client.search_read("account.move", domain=domain, fields=["amount_total"])
        total = sum(b["amount_total"] for b in bills)
        count = len(bills)
        
        return {
            "total": total,
            "bill_count": count,
            "avg_bill": total / count if count > 0 else 0
        }
    
    def _detect_expense_anomalies(self, date_from: str, date_to: str) -> List[Dict]:
        """Detect expense anomalies"""
        anomalies = []
        
        # Check for duplicate vendor bills
        domain = [
            ("move_type", "=", "in_invoice"),
            ("state", "!=", "cancel"),
            ("invoice_date", ">=", date_from),
            ("invoice_date", "<=", date_to)
        ]
        bills = self.client.search_read(
            "account.move",
            domain=domain,
            fields=["partner_id", "ref", "amount_total"],
            limit=500
        )
        
        seen = defaultdict(list)
        for bill in bills:
            if bill.get("partner_id") and bill.get("ref"):
                key = (bill["partner_id"][0], bill["ref"])
                seen[key].append(bill)
        
        for key, duplicates in seen.items():
            if len(duplicates) > 1:
                anomalies.append({
                    "type": "Duplicate Bill",
                    "details": f"{duplicates[0]['partner_id'][1]} - Ref: {duplicates[0]['ref']} ({len(duplicates)} occurrences)"
                })
        
        # Check for unusually large bills
        amounts = [b["amount_total"] for b in bills if b.get("amount_total")]
        if amounts:
            avg = sum(amounts) / len(amounts)
            for bill in bills:
                if bill.get("amount_total", 0) > avg * 5:
                    vendor = bill.get("partner_id", ["Unknown"])[1] if bill.get("partner_id") else "Unknown"
                    anomalies.append({
                        "type": "Large Expense",
                        "details": f"{vendor}: {self.format_currency(bill['amount_total'])} (avg: {self.format_currency(avg)})"
                    })
        
        return anomalies[:10]  # Limit to top 10
```

### assets/autonomous-cfo/src/reporters/financial_statements.py

```python
"""
IFRS Financial Statement Reporter
Generates compliant financial statements from Chart of Accounts + Journal Entries

Automatically detects company's reporting standard (IFRS, US GAAP, Ind-AS, etc.)
and formats statements accordingly.
"""
from typing import Dict, Any, List, Optional
from datetime import datetime
from collections import defaultdict

from .base import BaseReporter, ReportResult
from ..logic.reporting_standards import (
    ReportingStandardDetector, 
    ReportingStandard,
    format_amount, 
    format_date,
    get_statement_title
)


class FinancialStatementReporter(BaseReporter):
    """
    Generates compliant financial statements.
    Automatically detects reporting standard based on company jurisdiction.
    
    Supported Standards:
    - IFRS (International)
    - US GAAP (United States)
    - Ind-AS (India)
    - UK GAAP
    - SOCPA (Saudi Arabia)
    - EU IFRS
    - CAS (China)
    - JGAAP (Japan)
    - And more...
    """
    
    # Account Type Mapping (universal)
    ACCOUNT_MAPPING = {
        "income": "revenue",
        "income_other": "other_income",
        "expense": "administrative_expenses",
        "expense_direct_cost": "cost_of_sales",
        "expense_depreciation": "depreciation",
        "expense_other": "other_expenses",
    }
    
    def get_required_params(self) -> List[str]:
        return ["date_from", "date_to", "company_id"]
    
    def generate(
        self,
        date_from: str,
        date_to: str,
        company_id: int,
        statement_type: str = "profit_loss",
        standard: str = None,
        **params
    ) -> ReportResult:
        """
        Generate compliant financial statement.
        
        Args:
            date_from: Start date YYYY-MM-DD
            date_to: End date YYYY-MM-DD
            company_id: Odoo company ID
            statement_type: 'profit_loss', 'balance_sheet', or 'cash_flow'
            standard: Optional standard code ('IFRS', 'US_GAAP', etc.)
                      If not provided, auto-detects from company country
        """
        
        # Detect or use provided reporting standard
        detector = ReportingStandardDetector(self.client)
        if standard:
            self.standard = detector.get_standard(standard) or detector.detect(company_id)
        else:
            self.standard = detector.detect(company_id)
        
        if statement_type == "profit_loss":
            return self._generate_profit_loss(date_from, date_to, company_id, **params)
        elif statement_type == "balance_sheet":
            return self._generate_balance_sheet(date_to, company_id, **params)
        else:
            raise ValueError(f"Unsupported statement type: {statement_type}")
    
    def _generate_profit_loss(self, date_from: str, date_to: str, company_id: int, **params) -> ReportResult:
        """Generate IAS 1 compliant P&L statement."""
        
        from ..visualizers.pdf_report import PDFReportGenerator
        from ..visualizers.whatsapp_cards import WhatsAppCardGenerator
        
        # Get Chart of Accounts
        accounts = self.client.search_read(
            "account.account",
            domain=[],
            fields=["id", "code", "name", "account_type", "internal_group"]
        )
        
        # Map accounts by type
        acc_by_type = defaultdict(list)
        for a in accounts:
            acc_by_type[a.get("account_type", "unknown")].append(a["id"])
        
        # Fetch ledger balances
        revenue = self._get_income_balance(acc_by_type["income"], company_id, date_from, date_to)
        other_income = self._get_income_balance(acc_by_type["income_other"], company_id, date_from, date_to)
        cost_of_sales = self._get_expense_balance(acc_by_type["expense_direct_cost"], company_id, date_from, date_to)
        depreciation = self._get_expense_balance(acc_by_type["expense_depreciation"], company_id, date_from, date_to)
        admin_expenses = self._get_expense_balance(acc_by_type["expense"], company_id, date_from, date_to)
        other_expenses = self._get_expense_balance(acc_by_type["expense_other"], company_id, date_from, date_to)
        
        # IFRS calculations
        gross_profit = revenue["total"] - cost_of_sales["total"]
        total_expenses = admin_expenses["total"] + depreciation["total"] + other_expenses["total"]
        operating_profit = gross_profit + other_income["total"] - total_expenses
        profit_for_period = operating_profit  # Before tax; add tax calc if needed
        
        data = {
            "period": f"{date_from} to {date_to}",
            "company_id": company_id,
            "revenue": revenue,
            "other_income": other_income,
            "cost_of_sales": cost_of_sales,
            "depreciation": depreciation,
            "admin_expenses": admin_expenses,
            "other_expenses": other_expenses,
            "totals": {
                "revenue": revenue["total"],
                "cost_of_sales": cost_of_sales["total"],
                "gross_profit": gross_profit,
                "total_expenses": total_expenses,
                "operating_profit": operating_profit,
                "profit_for_period": profit_for_period,
                "gross_margin_pct": (gross_profit / revenue["total"] * 100) if revenue["total"] else 0,
                "net_margin_pct": (profit_for_period / revenue["total"] * 100) if revenue["total"] else 0,
            }
        }
        
        # Generate PDF
        pdf_gen = PDFReportGenerator()
        pdf_path = self._generate_ifrs_pdf(data, date_from, date_to, company_id)
        
        # Generate cards
        card_gen = WhatsAppCardGenerator()
        cards = []
        cards.append(card_gen.generate_kpi_card(
            title="Net Profit",
            value=self.format_currency(profit_for_period),
            change={"percentage": data["totals"]["net_margin_pct"], "direction": "up" if profit_for_period > 0 else "down"},
            subtitle=f"Margin: {data['totals']['net_margin_pct']:.1f}%",
            filename="ifrs_net_profit.png"
        ))
        cards.append(card_gen.generate_kpi_card(
            title="Gross Profit",
            value=self.format_currency(gross_profit),
            subtitle=f"Margin: {data['totals']['gross_margin_pct']:.1f}%",
            filename="ifrs_gross_profit.png"
        ))
        
        summary = f"Revenue: {self.format_currency(revenue['total'])} | Net Profit: {self.format_currency(profit_for_period)} ({data['totals']['net_margin_pct']:.1f}%)"
        
        return ReportResult(
            report_type="ifrs_profit_loss",
            title="Statement of Profit or Loss and Other Comprehensive Income",
            period=f"{date_from} to {date_to}",
            generated_at=datetime.now(),
            data=data,
            charts=[],
            pdf_path=pdf_path,
            whatsapp_cards=cards,
            summary=summary,
            confidence="high",
            methodology="Ledger-based: account.move.line aggregated by account.account internal_group"
        )
    
    def _get_income_balance(self, account_ids: List[int], company_id: int, date_from: str, date_to: str) -> Dict:
        """Get income balance (credit - debit) for accounts."""
        if not account_ids:
            return {"total": 0, "by_account": {}}
        
        lines = self.client.search_read(
            "account.move.line",
            domain=[
                ("account_id", "in", account_ids),
                ("date", ">=", date_from),
                ("date", "<=", date_to),
                ("parent_state", "=", "posted"),
                ("company_id", "=", company_id)
            ],
            fields=["account_id", "credit", "debit"]
        )
        
        by_account = defaultdict(lambda: {"credit": 0, "debit": 0})
        for line in lines:
            acc_id = line["account_id"][0]
            by_account[acc_id]["credit"] += line.get("credit", 0)
            by_account[acc_id]["debit"] += line.get("debit", 0)
        
        return {
            "total": sum(v["credit"] - v["debit"] for v in by_account.values()),
            "by_account": dict(by_account)
        }
    
    def _get_expense_balance(self, account_ids: List[int], company_id: int, date_from: str, date_to: str) -> Dict:
        """Get expense balance (debit - credit) for accounts."""
        if not account_ids:
            return {"total": 0, "by_account": {}}
        
        lines = self.client.search_read(
            "account.move.line",
            domain=[
                ("account_id", "in", account_ids),
                ("date", ">=", date_from),
                ("date", "<=", date_to),
                ("parent_state", "=", "posted"),
                ("company_id", "=", company_id)
            ],
            fields=["account_id", "credit", "debit"]
        )
        
        by_account = defaultdict(lambda: {"credit": 0, "debit": 0})
        for line in lines:
            acc_id = line["account_id"][0]
            by_account[acc_id]["credit"] += line.get("credit", 0)
            by_account[acc_id]["debit"] += line.get("debit", 0)
        
        return {
            "total": sum(v["debit"] - v["credit"] for v in by_account.values()),
            "by_account": dict(by_account)
        }
    
    def _generate_ifrs_pdf(self, data: Dict, date_from: str, date_to: str, company_id: int) -> str:
        """Generate IFRS-compliant PDF."""
        from fpdf import FPDF
        import os
        
        company = self.client.read("res.company", [company_id], ["name", "currency_id"])[0]
        currency = company.get("currency_id", [1, "AED"])[1]
        totals = data["totals"]
        
        class IFRSPDF(FPDF):
            def header(self):
                self.set_font("Helvetica", "B", 20)
                self.set_text_color(26, 42, 58)
                self.cell(0, 12, "Statement of Profit or Loss", new_x="LMARGIN", new_y="NEXT", align="C")
                self.set_font("Helvetica", "", 12)
                self.set_text_color(102, 102, 102)
                self.cell(0, 8, "and Other Comprehensive Income", new_x="LMARGIN", new_y="NEXT", align="C")
                self.set_font("Helvetica", "B", 10)
                self.set_text_color(51, 51, 51)
                self.cell(0, 6, company["name"][:50], new_x="LMARGIN", new_y="NEXT", align="C")
                self.set_font("Helvetica", "", 9)
                self.cell(0, 5, f"For the Month Ended {date_to}", new_x="LMARGIN", new_y="NEXT", align="C")
                self.ln(3)
                self.set_draw_color(205, 127, 50)
                self.line(15, self.get_y(), 195, self.get_y())
                self.ln(6)
        
        pdf = IFRSPDF()
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)
        
        def line_item(label, amount, indent=0, is_expense=False):
            pdf.set_font("Helvetica", "", 9)
            pdf.set_x(15 + indent)
            pdf.cell(115 - indent, 5, label[:55])
            if is_expense:
                pdf.cell(0, 5, f"({abs(amount):,.2f})" if amount else "-", new_x="LMARGIN", new_y="NEXT", align="R")
            else:
                pdf.cell(0, 5, f"{amount:,.2f}" if amount else "-", new_x="LMARGIN", new_y="NEXT", align="R")
        
        def subtotal(label, amount, is_expense=False):
            pdf.set_draw_color(180, 180, 180)
            pdf.line(115, pdf.get_y(), 195, pdf.get_y())
            pdf.ln(1)
            pdf.set_font("Helvetica", "B", 9)
            pdf.cell(115, 5, label)
            val = f"({abs(amount):,.2f})" if is_expense else f"{amount:,.2f}"
            pdf.cell(0, 5, val, new_x="LMARGIN", new_y="NEXT", align="R")
            pdf.ln(2)
        
        def total(label, amount):
            pdf.set_draw_color(205, 127, 50)
            pdf.line(95, pdf.get_y(), 195, pdf.get_y())
            pdf.ln(2)
            pdf.set_font("Helvetica", "B", 11)
            pdf.set_text_color(26, 42, 58)
            pdf.cell(115, 6, label)
            pdf.cell(0, 6, f"{amount:,.2f}", new_x="LMARGIN", new_y="NEXT", align="R")
            pdf.ln(3)
        
        # Revenue
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(0, 5, "Revenue", new_x="LMARGIN", new_y="NEXT")
        line_item("Sales Revenue", totals["revenue"], indent=3)
        subtotal("Total Revenue", totals["revenue"])
        
        # Cost of Sales
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(0, 5, "Cost of Sales", new_x="LMARGIN", new_y="NEXT")
        line_item("Direct Costs", totals["cost_of_sales"], indent=3, is_expense=True)
        subtotal("Total Cost of Sales", totals["cost_of_sales"], is_expense=True)
        
        total("Gross Profit", totals["gross_profit"])
        
        # Expenses
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(0, 5, "Operating Expenses", new_x="LMARGIN", new_y="NEXT")
        line_item("Administrative Expenses", data["admin_expenses"]["total"], indent=3, is_expense=True)
        line_item("Depreciation & Amortization", data["depreciation"]["total"], indent=3, is_expense=True)
        subtotal("Total Operating Expenses", totals["total_expenses"], is_expense=True)
        
        total("Profit for the Period", totals["profit_for_period"])
        
        # Footer
        pdf.ln(8)
        pdf.set_font("Helvetica", "I", 8)
        pdf.set_text_color(120, 120, 120)
        pdf.cell(0, 4, "Prepared in accordance with IFRS | Reference: IAS 1", new_x="LMARGIN", new_y="NEXT", align="C")
        pdf.cell(0, 4, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", new_x="LMARGIN", new_y="NEXT", align="C")
        
        os.makedirs("output/pdf_reports", exist_ok=True)
        path = f"output/pdf_reports/ifrs_pl_{date_to.replace('-', '')}.pdf"
        pdf.output(path)
        return path
    
    def _generate_balance_sheet(self, as_of_date: str, company_id: int, **params) -> ReportResult:
        """
        Generate IAS 1 compliant Balance Sheet (Statement of Financial Position).
        
        CRITICAL: Odoo equity calculation requires special handling:
        - equity_unaffected is a SUSPENSE account, not regular equity
        - Current Year Earnings must be computed from P&L (Income - Expenses)
        - Total Equity = Equity Proper + Retained Earnings + Current Year Earnings
        """
        
        from ..visualizers.pdf_report import PDFReportGenerator
        from ..visualizers.whatsapp_cards import WhatsAppCardGenerator
        from fpdf import FPDF
        import os
        
        # Get Chart of Accounts
        accounts = self.client.search_read(
            "account.account",
            domain=[],
            fields=["id", "code", "name", "account_type", "internal_group"]
        )
        
        # Map accounts by internal_group and account_type
        acc_by_group = defaultdict(list)
        for a in accounts:
            acc_by_group[a.get("internal_group", "other")].append(a)
        
        def get_balance_as_of(account_ids):
            """Get balance as of date (all entries up to date)."""
            if not account_ids:
                return {"by_account": {}, "total": 0}
            
            lines = self.client.search_read(
                "account.move.line",
                domain=[
                    ("account_id", "in", account_ids),
                    ("date", "<=", as_of_date),
                    ("parent_state", "=", "posted"),
                    ("company_id", "=", company_id)
                ],
                fields=["account_id", "credit", "debit"]
            )
            
            acc_map = {a["id"]: a for a in accounts if a["id"] in account_ids}
            by_account = {}
            
            for line in lines:
                acc_id = line["account_id"][0]
                if acc_id not in by_account:
                    by_account[acc_id] = {"credit": 0, "debit": 0, "name": acc_map[acc_id]["name"], "code": acc_map[acc_id]["code"]}
                by_account[acc_id]["credit"] += line.get("credit", 0)
                by_account[acc_id]["debit"] += line.get("debit", 0)
            
            return {"by_account": by_account, "total": 0}
        
        # === ASSETS ===
        asset_ids = [a["id"] for a in acc_by_group["asset"]]
        asset_data = get_balance_as_of(asset_ids)
        asset_total = sum(v["debit"] - v["credit"] for v in asset_data["by_account"].values())
        
        non_current_asset_ids = [a["id"] for a in acc_by_group["asset"] if a.get("account_type") in ["asset_non_current", "asset_fixed"]]
        current_asset_ids = [a["id"] for a in acc_by_group["asset"] if a.get("account_type") in ["asset_current", "asset_cash", "asset_receivable", "asset_prepayments"]]
        
        non_current_asset_data = get_balance_as_of(non_current_asset_ids)
        non_current_asset_total = sum(v["debit"] - v["credit"] for v in non_current_asset_data["by_account"].values())
        
        current_asset_data = get_balance_as_of(current_asset_ids)
        current_asset_total = sum(v["debit"] - v["credit"] for v in current_asset_data["by_account"].values())
        
        # === LIABILITIES ===
        liability_ids = [a["id"] for a in acc_by_group["liability"]]
        liability_data = get_balance_as_of(liability_ids)
        liability_total = sum(v["credit"] - v["debit"] for v in liability_data["by_account"].values())
        
        non_current_liab_ids = [a["id"] for a in acc_by_group["liability"] if a.get("account_type") == "liability_non_current"]
        current_liab_ids = [a["id"] for a in acc_by_group["liability"] if a.get("account_type") in ["liability_current", "liability_payable", "liability_credit_card"]]
        
        non_current_liab_data = get_balance_as_of(non_current_liab_ids)
        non_current_liab_total = sum(v["credit"] - v["debit"] for v in non_current_liab_data["by_account"].values())
        
        current_liab_data = get_balance_as_of(current_liab_ids)
        current_liab_total = sum(v["credit"] - v["debit"] for v in current_liab_data["by_account"].values())
        
        # === EQUITY (ODOO-CORRECT METHOD) ===
        # 1. Equity Proper (type: equity, excluding equity_unaffected)
        equity_proper_ids = [a["id"] for a in acc_by_group["equity"] if a.get("account_type") != "equity_unaffected"]
        equity_proper_data = get_balance_as_of(equity_proper_ids)
        equity_proper_total = sum(v["credit"] - v["debit"] for v in equity_proper_data["by_account"].values())
        
        # 2. Retained Earnings (prior years from equity_unaffected ledger)
        unaffected_ids = [a["id"] for a in acc_by_group["equity"] if a.get("account_type") == "equity_unaffected"]
        unaffected_data = get_balance_as_of(unaffected_ids)
        retained_earnings = sum(v["credit"] - v["debit"] for v in unaffected_data["by_account"].values())
        
        # 3. Current Year Earnings (computed from P&L)
        income_ids = [a["id"] for a in acc_by_group["income"]]
        expense_ids = [a["id"] for a in acc_by_group["expense"]]
        
        income_data = get_balance_as_of(income_ids)
        income_total = sum(v["credit"] - v["debit"] for v in income_data["by_account"].values())
        
        expense_data = get_balance_as_of(expense_ids)
        expense_total = sum(v["debit"] - v["credit"] for v in expense_data["by_account"].values())
        
        current_year_earnings = income_total - expense_total
        
        # Total Equity
        equity_total = equity_proper_total + retained_earnings + current_year_earnings
        
        # Balance check
        balance_check = asset_total - (liability_total + equity_total)
        
        company = self.client.read("res.company", [company_id], ["name", "currency_id"])[0]
        currency = company.get("currency_id", [1, "AED"])[1]
        
        # Generate PDF
        class SOFPPDF(FPDF):
            def header(self):
                self.set_font("Helvetica", "B", 20)
                self.set_text_color(26, 42, 58)
                self.cell(0, 14, "Statement of Financial Position", new_x="LMARGIN", new_y="NEXT", align="C")
                self.set_font("Helvetica", "B", 11)
                self.set_text_color(51, 51, 51)
                self.cell(0, 7, company["name"][:50], new_x="LMARGIN", new_y="NEXT", align="C")
                self.set_font("Helvetica", "", 10)
                self.cell(0, 6, f"As at {as_of_date}", new_x="LMARGIN", new_y="NEXT", align="C")
                self.ln(3)
                self.set_draw_color(205, 127, 50)
                self.set_line_width(0.6)
                self.line(15, self.get_y(), 195, self.get_y())
                self.ln(6)
        
        pdf = SOFPPDF()
        pdf.add_page()
        
        def section_header(title):
            pdf.set_font("Helvetica", "B", 10)
            pdf.set_text_color(26, 42, 58)
            pdf.cell(0, 6, title, new_x="LMARGIN", new_y="NEXT")
            pdf.set_text_color(51, 51, 51)
        
        def line_item(label, amount, indent=0):
            pdf.set_font("Helvetica", "", 9)
            pdf.set_x(15 + indent)
            pdf.cell(110 - indent, 5, label[:52])
            if abs(amount) >= 0.01:
                pdf.cell(0, 5, f"{amount:,.2f}", new_x="LMARGIN", new_y="NEXT", align="R")
            else:
                pdf.cell(0, 5, "-", new_x="LMARGIN", new_y="NEXT", align="R")
        
        def subtotal(label, amount):
            pdf.set_draw_color(180, 180, 180)
            pdf.line(110, pdf.get_y(), 195, pdf.get_y())
            pdf.ln(1)
            pdf.set_font("Helvetica", "B", 9)
            pdf.cell(110, 5, label)
            pdf.cell(0, 5, f"{amount:,.2f}", new_x="LMARGIN", new_y="NEXT", align="R")
            pdf.ln(2)
        
        def total_line(label, amount, final=False):
            if final:
                pdf.set_draw_color(205, 127, 50)
                pdf.set_line_width(0.8)
            else:
                pdf.set_draw_color(100, 100, 100)
            pdf.line(90, pdf.get_y(), 195, pdf.get_y())
            pdf.ln(2)
            pdf.set_font("Helvetica", "B", 10 if final else 9)
            pdf.set_text_color(26, 42, 58)
            pdf.cell(110, 6 if final else 5, label)
            pdf.cell(0, 6 if final else 5, f"{amount:,.2f}", new_x="LMARGIN", new_y="NEXT", align="R")
            pdf.ln(3)
            pdf.set_text_color(51, 51, 51)
        
        # ASSETS
        section_header("ASSETS")
        section_header("Non-Current Assets")
        for acc_id, data in sorted(non_current_asset_data["by_account"].items(), key=lambda x: x[1]["code"])[:10]:
            net = data["debit"] - data["credit"]
            if abs(net) >= 0.01:
                line_item(data["name"][:50], net, indent=3)
        subtotal("Total Non-Current Assets", non_current_asset_total)
        
        section_header("Current Assets")
        for acc_id, data in sorted(current_asset_data["by_account"].items(), key=lambda x: x[1]["code"])[:12]:
            net = data["debit"] - data["credit"]
            if abs(net) >= 0.01:
                line_item(data["name"][:50], net, indent=3)
        if len(current_asset_data["by_account"]) > 12:
            remaining = sum(d["debit"] - d["credit"] for d in list(current_asset_data["by_account"].values())[12:])
            line_item("Other current assets", remaining, indent=3)
        subtotal("Total Current Assets", current_asset_total)
        total_line("TOTAL ASSETS", asset_total, final=True)
        
        # EQUITY AND LIABILITIES
        pdf.ln(4)
        section_header("EQUITY AND LIABILITIES")
        section_header("Equity")
        for acc_id, data in sorted(equity_proper_data["by_account"].items(), key=lambda x: x[1]["code"]):
            net = data["credit"] - data["debit"]
            if abs(net) >= 0.01:
                line_item(data["name"][:50], net, indent=3)
        line_item("Retained Earnings", retained_earnings, indent=3)
        line_item("Current Year Earnings", current_year_earnings, indent=3)
        subtotal("Total Equity", equity_total)
        
        section_header("Non-Current Liabilities")
        for acc_id, data in sorted(non_current_liab_data["by_account"].items(), key=lambda x: x[1]["code"]):
            net = data["credit"] - data["debit"]
            if abs(net) >= 0.01:
                line_item(data["name"][:50], net, indent=3)
        subtotal("Total Non-Current Liabilities", non_current_liab_total)
        
        section_header("Current Liabilities")
        for acc_id, data in sorted(current_liab_data["by_account"].items(), key=lambda x: x[1]["code"])[:8]:
            net = data["credit"] - data["debit"]
            if abs(net) >= 0.01:
                line_item(data["name"][:50], net, indent=3)
        if len(current_liab_data["by_account"]) > 8:
            remaining = sum(d["credit"] - d["debit"] for d in list(current_liab_data["by_account"].values())[8:])
            line_item("Other current liabilities", remaining, indent=3)
        subtotal("Total Current Liabilities", current_liab_total)
        total_line("TOTAL EQUITY AND LIABILITIES", liability_total + equity_total, final=True)
        
        # Footer
        pdf.ln(6)
        pdf.set_font("Helvetica", "I", 8)
        pdf.set_text_color(120, 120, 120)
        pdf.cell(0, 4, "Prepared in accordance with IFRS | Reference: IAS 1", new_x="LMARGIN", new_y="NEXT", align="C")
        pdf.cell(0, 4, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", new_x="LMARGIN", new_y="NEXT", align="C")
        
        os.makedirs("output/pdf_reports", exist_ok=True)
        pdf_path = f"output/pdf_reports/sofp_{as_of_date.replace('-', '')}.pdf"
        pdf.output(pdf_path)
        
        # Generate cards
        card_gen = WhatsAppCardGenerator()
        cards = []
        cards.append(card_gen.generate_kpi_card(
            title="Total Assets",
            value=self.format_currency(asset_total),
            subtitle=company["name"][:30],
            filename="sofp_assets.png"
        ))
        cards.append(card_gen.generate_kpi_card(
            title="Total Equity",
            value=self.format_currency(equity_total),
            subtitle=f"Current Year Earnings: {self.format_currency(current_year_earnings)}",
            filename="sofp_equity.png"
        ))
        
        data = {
            "as_of_date": as_of_date,
            "company_id": company_id,
            "assets": {
                "non_current": non_current_asset_total,
                "current": current_asset_total,
                "total": asset_total
            },
            "liabilities": {
                "non_current": non_current_liab_total,
                "current": current_liab_total,
                "total": liability_total
            },
            "equity": {
                "equity_proper": equity_proper_total,
                "retained_earnings": retained_earnings,
                "current_year_earnings": current_year_earnings,
                "total": equity_total
            },
            "balance_check": balance_check
        }
        
        summary = f"Assets: {self.format_currency(asset_total)} = Equity: {self.format_currency(equity_total)} + Liabilities: {self.format_currency(liability_total)}"
        if abs(balance_check) < 0.01:
            summary += " ✓ BALANCED"
        else:
            summary += f" ⚠ IMBALANCE: {self.format_currency(balance_check)}"
        
        return ReportResult(
            report_type="ifrs_balance_sheet",
            title="Statement of Financial Position",
            period=f"As at {as_of_date}",
            generated_at=datetime.now(),
            data=data,
            charts=[],
            pdf_path=pdf_path,
            whatsapp_cards=cards,
            summary=summary,
            confidence="high" if abs(balance_check) < 0.01 else "medium",
            methodology="Ledger-based with Odoo equity calculation: Equity Proper + Retained Earnings + Current Year Earnings (computed)"
        )
```

### assets/autonomous-cfo/src/reporters/health.py

```python
"""
Financial Health Reporter - Cash flow, liquidity, burn rate analysis
"""
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta

from .base import BaseReporter, ReportResult


class FinancialHealthReporter(BaseReporter):
    """
    Generates comprehensive financial health report including:
    - Cash position and liquidity
    - Burn rate and runway
    - Working capital analysis
    - Financial ratios
    """
    
    def get_required_params(self) -> List[str]:
        return ["date_from", "date_to"]
    
    def generate(self, **params) -> ReportResult:
        """Generate financial health report"""
        
        # Validate params
        issues = self.validate_params(params)
        if issues:
            raise ValueError(f"Invalid params: {', '.join(issues)}")
        
        date_from = params["date_from"]
        date_to = params["date_to"]
        include_forecast = params.get("include_forecast", True)
        company_id = params.get("company_id")
        
        # Gather data
        cash_position = self._get_cash_position(company_id)
        burn_rate = self._calculate_burn_rate(date_from, date_to, company_id)
        working_capital = self._calculate_working_capital(company_id)
        ratios = self._calculate_ratios(cash_position, working_capital)
        
        # Build report data
        data = {
            "period": f"{date_from} to {date_to}",
            "cash_position": cash_position,
            "burn_rate": burn_rate,
            "working_capital": working_capital,
            "ratios": ratios,
        }
        
        # Generate outputs
        from ..visualizers.chart_factory import ChartFactory
        from ..visualizers.whatsapp_cards import WhatsAppCardGenerator
        from ..visualizers.pdf_report import PDFReportGenerator
        
        chart_factory = ChartFactory()
        card_gen = WhatsAppCardGenerator()
        pdf_gen = PDFReportGenerator()
        
        # Generate charts
        charts = []
        
        # Cash position chart
        if cash_position.get("journals"):
            chart_data = {
                "labels": [j["name"][:20] for j in cash_position["journals"][:8]],
                "values": [j.get("balance", 0) for j in cash_position["journals"][:8]]
            }
            charts.append(chart_factory.generate_chart(
                {"labels": chart_data["labels"], "values": chart_data["values"]},
                "horizontal_bar",
                "Cash by Account",
                f"cash_position_{datetime.now().strftime('%Y%m%d')}.png"
            ))
        
        # Burn rate trend
        if burn_rate.get("monthly_burn"):
            months = [b["month"] for b in burn_rate["monthly_burn"]]
            burns = [b["burn"] for b in burn_rate["monthly_burn"]]
            charts.append(chart_factory.generate_chart(
                {"x": months, "y": burns},
                "line",
                "Monthly Burn Rate",
                f"burn_rate_{datetime.now().strftime('%Y%m%d')}.png"
            ))
        
        # Generate WhatsApp cards
        cards = []
        
        # Total liquidity card
        cards.append(card_gen.generate_kpi_card(
            title="Total Liquidity",
            value=self.format_currency(cash_position.get("total_liquidity", 0)),
            change={"percentage": ratios.get("liquidity_change_pct", 0), "direction": "up" if ratios.get("liquidity_change_pct", 0) > 0 else "down"},
            subtitle="Cash + Bank Balances",
            filename="health_liquidity.png"
        ))
        
        # Burn rate card
        cards.append(card_gen.generate_kpi_card(
            title="Monthly Burn Rate",
            value=self.format_currency(burn_rate.get("avg_monthly_burn", 0)),
            subtitle=f"Based on last {burn_rate.get('months_analyzed', 0)} months",
            filename="health_burn.png"
        ))
        
        # Runway card
        runway = burn_rate.get("runway_months", 0)
        cards.append(card_gen.generate_kpi_card(
            title="Cash Runway",
            value=f"{runway:.1f} months",
            change={"percentage": 0, "direction": "neutral"},
            subtitle="At current burn rate",
            filename="health_runway.png"
        ))
        
        # Generate PDF
        sections = [
            {
                "title": "Cash Position",
                "content": {
                    "Total Liquidity": cash_position.get("total_liquidity", 0),
                    "Bank Accounts": cash_position.get("bank_count", 0),
                    "Cash Accounts": cash_position.get("cash_count", 0),
                }
            },
            {
                "title": "Burn Rate Analysis",
                "content": {
                    "Average Monthly Burn": burn_rate.get("avg_monthly_burn", 0),
                    "Months Analyzed": burn_rate.get("months_analyzed", 0),
                    "Cash Runway (months)": burn_rate.get("runway_months", 0),
                }
            },
            {
                "title": "Working Capital",
                "content": {
                    "Current Assets": working_capital.get("current_assets", 0),
                    "Current Liabilities": working_capital.get("current_liabilities", 0),
                    "Net Working Capital": working_capital.get("net_working_capital", 0),
                }
            },
            {
                "title": "Key Ratios",
                "content": {
                    "Current Ratio": f"{ratios.get('current_ratio', 0):.2f}",
                    "Quick Ratio": f"{ratios.get('quick_ratio', 0):.2f}",
                }
            }
        ]
        
        pdf_path = pdf_gen.generate_report(
            title="Financial Health Report",
            subtitle=f"Period: {date_from} to {date_to}",
            sections=sections,
            metadata={
                "methodology": "Data sourced from Odoo account.journal, account.move, and account.account models."
            },
            filename=f"financial_health_{datetime.now().strftime('%Y%m%d')}.pdf"
        )
        
        # Build summary
        summary = f"Liquidity: {self.format_currency(cash_position.get('total_liquidity', 0))} | "
        summary += f"Burn: {self.format_currency(burn_rate.get('avg_monthly_burn', 0))}/mo | "
        summary += f"Runway: {runway:.1f} months"
        
        return ReportResult(
            report_type="financial_health",
            title="Financial Health Report",
            period=f"{date_from} to {date_to}",
            generated_at=datetime.now(),
            data=data,
            charts=charts,
            pdf_path=pdf_path,
            whatsapp_cards=cards,
            summary=summary,
            confidence="high",
            methodology="Odoo RPC queries: account.journal (balances), account.move (cash flow), account.account (working capital)",
            caveats=[
                "Burn rate calculated from posted transactions only",
                "Runway assumes constant burn rate (may vary seasonally)"
            ]
        )
    
    def _get_cash_position(self, company_id: Optional[int] = None) -> Dict[str, Any]:
        """Get current cash and bank balances"""
        domain = [("type", "in", ["bank", "cash"])]
        if company_id:
            domain.append(("company_id", "=", company_id))
        
        journals = self.client.search_read(
            "account.journal",
            domain=domain,
            fields=["name", "code", "type", "current_statement_balance"]
        )
        
        total = 0
        bank_count = 0
        cash_count = 0
        
        for j in journals:
            balance = j.get("current_statement_balance", 0) or 0
            total += balance
            if j["type"] == "bank":
                bank_count += 1
            else:
                cash_count += 1
        
        return {
            "total_liquidity": total,
            "bank_count": bank_count,
            "cash_count": cash_count,
            "journals": journals
        }
    
    def _calculate_burn_rate(self, date_from: str, date_to: str, company_id: Optional[int] = None) -> Dict[str, Any]:
        """Calculate monthly burn rate from expenses minus revenue"""
        from datetime import datetime
        
        # Get monthly breakdown
        start = datetime.strptime(date_from, "%Y-%m-%d")
        end = datetime.strptime(date_to, "%Y-%m-%d")
        
        monthly_data = []
        total_expenses = 0
        total_revenue = 0
        
        # Iterate through months in period
        current = start.replace(day=1)
        while current <= end:
            next_month = (current + timedelta(days=32)).replace(day=1)
            month_end = next_month - timedelta(days=1)
            
            month_start_str = current.strftime("%Y-%m-%d")
            month_end_str = month_end.strftime("%Y-%m-%d")
            
            # Get revenue for month
            rev_domain = [
                ("move_type", "=", "out_invoice"),
                ("state", "=", "posted"),
                ("invoice_date", ">=", month_start_str),
                ("invoice_date", "<=", month_end_str)
            ]
            revenues = self.client.search_read("account.move", domain=rev_domain, fields=["amount_total"])
            month_revenue = sum(r["amount_total"] for r in revenues)
            
            # Get expenses for month
            exp_domain = [
                ("move_type", "=", "in_invoice"),
                ("state", "=", "posted"),
                ("invoice_date", ">=", month_start_str),
                ("invoice_date", "<=", month_end_str)
            ]
            expenses = self.client.search_read("account.move", domain=exp_domain, fields=["amount_total"])
            month_expense = sum(e["amount_total"] for e in expenses)
            
            burn = month_expense - month_revenue
            monthly_data.append({
                "month": current.strftime("%Y-%m"),
                "revenue": month_revenue,
                "expenses": month_expense,
                "burn": burn
            })
            
            total_revenue += month_revenue
            total_expenses += month_expense
            
            current = next_month
        
        # Calculate averages
        months_count = len(monthly_data)
        avg_burn = (total_expenses - total_revenue) / months_count if months_count > 0 else 0
        
        # Get current liquidity for runway
        cash_pos = self._get_cash_position(company_id)
        runway = cash_pos["total_liquidity"] / avg_burn if avg_burn > 0 else float('inf')
        
        return {
            "monthly_burn": monthly_data,
            "avg_monthly_burn": avg_burn,
            "months_analyzed": months_count,
            "total_revenue": total_revenue,
            "total_expenses": total_expenses,
            "runway_months": runway
        }
    
    def _calculate_working_capital(self, company_id: Optional[int] = None) -> Dict[str, Any]:
        """Calculate working capital components"""
        domain = []
        if company_id:
            domain.append(("company_id", "=", company_id))
        
        # Get current assets (receivable, cash, inventory)
        asset_domain = domain + [
            ("account_type", "in", ["asset_receivable", "asset_cash", "asset_current"])
        ]
        assets = self.client.search_read(
            "account.account",
            domain=asset_domain,
            fields=["code", "name", "account_type", "current_balance"]
        )
        
        current_assets = sum(a.get("current_balance", 0) or 0 for a in assets)
        
        # Get current liabilities (payable)
        liability_domain = domain + [
            ("account_type", "in", ["liability_payable", "liability_current"])
        ]
        liabilities = self.client.search_read(
            "account.account",
            domain=liability_domain,
            fields=["code", "name", "account_type", "current_balance"]
        )
        
        current_liabilities = sum(l.get("current_balance", 0) or 0 for l in liabilities)
        
        return {
            "current_assets": current_assets,
            "current_liabilities": current_liabilities,
            "net_working_capital": current_assets - current_liabilities
        }
    
    def _calculate_ratios(self, cash_position: Dict, working_capital: Dict) -> Dict[str, Any]:
        """Calculate key financial ratios"""
        current_assets = working_capital.get("current_assets", 0)
        current_liabilities = working_capital.get("current_liabilities", 1)  # Avoid div by 0
        
        current_ratio = current_assets / current_liabilities if current_liabilities > 0 else 0
        
        # Quick ratio excludes inventory (we'll approximate with cash + receivables)
        quick_assets = cash_position.get("total_liquidity", 0)
        # Add receivables approximation
        quick_ratio = quick_assets / current_liabilities if current_liabilities > 0 else 0
        
        return {
            "current_ratio": current_ratio,
            "quick_ratio": quick_ratio,
            "liquidity_change_pct": 0  # Would need historical comparison
        }
```

### assets/autonomous-cfo/src/reporters/revenue.py

```python
"""
Revenue Analytics Reporter - MoM trends, top customers, category breakdown
"""
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta

from .base import BaseReporter, ReportResult


class RevenueReporter(BaseReporter):
    """
    Generates revenue analytics including:
    - Month-over-month trends
    - Top customers by revenue
    - Revenue by product/category
    - Growth analysis
    """
    
    def get_required_params(self) -> List[str]:
        return ["date_from", "date_to"]
    
    def generate(self, **params) -> ReportResult:
        date_from = params["date_from"]
        date_to = params["date_to"]
        breakdown = params.get("breakdown", "Month")
        top_n = params.get("top_n", 10)
        
        # Gather data
        monthly_trends = self._get_monthly_revenue(date_from, date_to)
        top_customers = self._get_top_customers(date_from, date_to, top_n)
        totals = self._get_totals(date_from, date_to)
        
        data = {
            "period": f"{date_from} to {date_to}",
            "monthly_trends": monthly_trends,
            "top_customers": top_customers,
            "totals": totals,
            "breakdown": breakdown
        }
        
        # Generate visualizations
        from ..visualizers.chart_factory import ChartFactory
        from ..visualizers.whatsapp_cards import WhatsAppCardGenerator
        from ..visualizers.pdf_report import PDFReportGenerator
        
        chart_factory = ChartFactory()
        card_gen = WhatsAppCardGenerator()
        pdf_gen = PDFReportGenerator()
        
        charts = []
        
        # Revenue trend line
        if monthly_trends:
            months = [m["month"] for m in monthly_trends]
            revenues = [m["revenue"] for m in monthly_trends]
            charts.append(chart_factory.generate_chart(
                {"x": months, "y": revenues, "y_label": "Revenue"},
                "line",
                "Monthly Revenue Trend",
                f"revenue_trend_{datetime.now().strftime('%Y%m%d')}.png"
            ))
        
        # Top customers bar chart
        if top_customers:
            labels = [c["name"][:25] for c in top_customers[:8]]
            values = [c["revenue"] for c in top_customers[:8]]
            charts.append(chart_factory.generate_chart(
                {"labels": labels, "values": values},
                "horizontal_bar",
                "Top Customers by Revenue",
                f"top_customers_{datetime.now().strftime('%Y%m%d')}.png"
            ))
        
        # WhatsApp cards
        cards = []
        
        # Total revenue card
        cards.append(card_gen.generate_kpi_card(
            title="Total Revenue",
            value=self.format_currency(totals.get("total_revenue", 0)),
            subtitle=f"Period: {date_from} to {date_to}",
            sparkline_data=[m["revenue"] for m in monthly_trends[-6:]] if monthly_trends else None,
            filename="revenue_total.png"
        ))
        
        # Growth card
        growth_pct = totals.get("growth_pct", 0)
        cards.append(card_gen.generate_kpi_card(
            title="Period Growth",
            value=f"{growth_pct:+.1f}%",
            change={"percentage": abs(growth_pct), "direction": "up" if growth_pct > 0 else "down"},
            subtitle="vs previous period",
            filename="revenue_growth.png"
        ))
        
        # Top customer card
        if top_customers:
            top = top_customers[0]
            cards.append(card_gen.generate_kpi_card(
                title="Top Customer",
                value=top["name"][:20],
                subtitle=self.format_currency(top["revenue"]),
                filename="revenue_top_customer.png"
            ))
        
        # PDF report
        sections = [
            {
                "title": "Revenue Summary",
                "content": {
                    "Total Revenue": totals.get("total_revenue", 0),
                    "Invoice Count": totals.get("invoice_count", 0),
                    "Average Invoice": totals.get("avg_invoice", 0),
                    "Growth vs Prior Period": f"{growth_pct:+.1f}%"
                }
            },
            {
                "title": "Top Customers",
                "content": {c["name"]: self.format_currency(c["revenue"]) for c in top_customers[:10]}
            }
        ]
        
        pdf_path = pdf_gen.generate_report(
            title="Revenue Analytics Report",
            subtitle=f"Period: {date_from} to {date_to}",
            sections=sections,
            metadata={"methodology": "Odoo account.move (out_invoice, posted)"},
            filename=f"revenue_{datetime.now().strftime('%Y%m%d')}.pdf"
        )
        
        summary = f"Revenue: {self.format_currency(totals.get('total_revenue', 0))} | "
        summary += f"Growth: {growth_pct:+.1f}% | "
        summary += f"Invoices: {totals.get('invoice_count', 0)}"
        
        return ReportResult(
            report_type="revenue",
            title="Revenue Analytics Report",
            period=f"{date_from} to {date_to}",
            generated_at=datetime.now(),
            data=data,
            charts=charts,
            pdf_path=pdf_path,
            whatsapp_cards=cards,
            summary=summary,
            confidence="high",
            methodology="account.move: move_type=out_invoice, state=posted"
        )
    
    def _get_monthly_revenue(self, date_from: str, date_to: str) -> List[Dict]:
        """Get monthly revenue breakdown"""
        start = datetime.strptime(date_from, "%Y-%m-%d")
        end = datetime.strptime(date_to, "%Y-%m-%d")
        
        monthly = []
        current = start.replace(day=1)
        
        while current <= end:
            next_month = (current + timedelta(days=32)).replace(day=1)
            month_end = (next_month - timedelta(days=1)).strftime("%Y-%m-%d")
            month_start = current.strftime("%Y-%m-%d")
            
            domain = [
                ("move_type", "=", "out_invoice"),
                ("state", "=", "posted"),
                ("invoice_date", ">=", month_start),
                ("invoice_date", "<=", month_end)
            ]
            invoices = self.client.search_read("account.move", domain=domain, fields=["amount_total"])
            revenue = sum(i["amount_total"] for i in invoices)
            
            monthly.append({
                "month": current.strftime("%Y-%m"),
                "revenue": revenue,
                "invoice_count": len(invoices)
            })
            
            current = next_month
        
        return monthly
    
    def _get_top_customers(self, date_from: str, date_to: str, limit: int) -> List[Dict]:
        """Get top customers by revenue"""
        domain = [
            ("move_type", "=", "out_invoice"),
            ("state", "=", "posted"),
            ("invoice_date", ">=", date_from),
            ("invoice_date", "<=", date_to),
            ("partner_id", "!=", False)
        ]
        
        invoices = self.client.search_read(
            "account.move",
            domain=domain,
            fields=["partner_id", "amount_total"],
            limit=500
        )
        
        # Aggregate by customer
        from collections import defaultdict
        customer_totals = defaultdict(float)
        
        for inv in invoices:
            if inv.get("partner_id"):
                partner_name = inv["partner_id"][1] if isinstance(inv["partner_id"], list) else str(inv["partner_id"])
                customer_totals[partner_name] += inv["amount_total"]
        
        # Sort and limit
        sorted_customers = sorted(customer_totals.items(), key=lambda x: x[1], reverse=True)[:limit]
        
        return [{"name": name, "revenue": rev} for name, rev in sorted_customers]
    
    def _get_totals(self, date_from: str, date_to: str) -> Dict[str, Any]:
        """Get revenue totals and growth"""
        domain = [
            ("move_type", "=", "out_invoice"),
            ("state", "=", "posted"),
            ("invoice_date", ">=", date_from),
            ("invoice_date", "<=", date_to)
        ]
        
        invoices = self.client.search_read("account.move", domain=domain, fields=["amount_total"])
        total = sum(i["amount_total"] for i in invoices)
        count = len(invoices)
        avg = total / count if count > 0 else 0
        
        # Calculate growth vs prior period
        period_days = (datetime.strptime(date_to, "%Y-%m-%d") - datetime.strptime(date_from, "%Y-%m-%d")).days
        prior_start = (datetime.strptime(date_from, "%Y-%m-%d") - timedelta(days=period_days)).strftime("%Y-%m-%d")
        prior_end = (datetime.strptime(date_from, "%Y-%m-%d") - timedelta(days=1)).strftime("%Y-%m-%d")
        
        prior_domain = [
            ("move_type", "=", "out_invoice"),
            ("state", "=", "posted"),
            ("invoice_date", ">=", prior_start),
            ("invoice_date", "<=", prior_end)
        ]
        prior_invoices = self.client.search_read("account.move", domain=prior_domain, fields=["amount_total"])
        prior_total = sum(i["amount_total"] for i in prior_invoices)
        
        growth = ((total - prior_total) / prior_total * 100) if prior_total > 0 else 0
        
        return {
            "total_revenue": total,
            "invoice_count": count,
            "avg_invoice": avg,
            "prior_period_revenue": prior_total,
            "growth_pct": growth
        }
```

### assets/autonomous-cfo/src/runtime_env.py

```python
import os
from typing import Optional


def load_env_file(path: Optional[str]) -> None:
    """Lightweight .env loader (no external dependency)."""
    if not path:
        return
    if not os.path.isfile(path):
        return

    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value
```

### assets/autonomous-cfo/src/tools/cfo_cli.py

```python
import argparse
import json
import os
import sys
from datetime import datetime, timedelta

import requests

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from src.connectors.odoo_client import OdooClient
from src.runtime_env import load_env_file
from src.logic.finance_engine import FinanceEngine
from src.logic.intelligence_engine import IntelligenceEngine
from src.reporters.health import FinancialHealthReporter
from src.reporters.revenue import RevenueReporter
from src.reporters.aging import AgingReporter
from src.reporters.expenses import ExpenseReporter
from src.reporters.executive import ExecutiveReporter
from src.reporters.adhoc import AdHocReporter


def load_settings():
    path = os.path.join(os.path.dirname(__file__), "../../config/settings.json")
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return {}


def save_settings(settings):
    path = os.path.join(os.path.dirname(__file__), "../../config/settings.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(settings, f, indent=2)


def _print_json(data):
    print(json.dumps(data, indent=2, default=str))


def _resolve_rpc_backend(args) -> str:
    if args.rpc_backend != "auto":
        return args.rpc_backend

    url = os.getenv("ODOO_URL", "").rstrip("/")
    if not url:
        return "xmlrpc"

    try:
        resp = requests.get(f"{url}/web/version", timeout=min(args.timeout, 10), verify=not args.insecure)
        resp.raise_for_status()
        payload = resp.json() if resp.text else {}
        version = str(payload.get("version", ""))
        if version.startswith("19"):
            return "json2"
    except Exception:
        pass

    return "xmlrpc"


def _build_client(args):
    env_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.env"))
    load_env_file(env_path)

    context = {}
    if args.lang:
        context["lang"] = args.lang
    if args.tz:
        context["tz"] = args.tz
    if args.company_id:
        context["allowed_company_ids"] = [args.company_id]

    backend = _resolve_rpc_backend(args)

    return OdooClient.from_env(
        timeout=args.timeout,
        retries=args.retries,
        verify_ssl=not args.insecure,
        context=context or None,
        rpc_backend=backend,
    )


def main():
    parser = argparse.ArgumentParser(description="Autonomous CFO CLI (Odoo Native RPC)")

    parser.add_argument("--timeout", type=int, default=30, help="RPC timeout in seconds")
    parser.add_argument("--retries", type=int, default=2, help="Retries for transient RPC failures")
    parser.add_argument("--insecure", action="store_true", help="Disable SSL certificate verification (only for trusted internal environments)")
    parser.add_argument("--lang", type=str, help="Odoo context language (e.g., en_US)")
    parser.add_argument("--tz", type=str, help="Odoo context timezone (e.g., Asia/Dubai)")
    parser.add_argument("--company-id", type=int, help="Restrict RPC context to a specific company id")
    parser.add_argument("--rpc-backend", choices=["auto", "xmlrpc", "json2"], default=os.getenv("ODOO_RPC_BACKEND", "auto"), help="Odoo API backend to use")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Health / doctor command
    doctor_parser = subparsers.add_parser("doctor", help="Validate Odoo connection/auth and inspect capabilities")
    doctor_parser.add_argument("--model", type=str, default="account.move", help="Model to probe")

    # Config command
    config_parser = subparsers.add_parser("config", help="Manage settings")
    config_parser.add_argument("--get", action="store_true", help="View current settings")
    config_parser.add_argument("--set", nargs=2, metavar=("KEY", "VALUE"), help="Set a config value (e.g., anomalies.petty_cash_limit 1000)")

    # Summary command
    summary_parser = subparsers.add_parser("summary", help="Get financial summary")
    summary_parser.add_argument("--days", type=int, default=30, help="Days to look back")

    # Cash Flow command
    subparsers.add_parser("cash_flow", help="Get cash flow status")

    # VAT command
    vat_parser = subparsers.add_parser("vat", help="Get VAT report")
    vat_parser.add_argument("--date-from", type=str, help="Start date (YYYY-MM-DD)")
    vat_parser.add_argument("--date-to", type=str, help="End date (YYYY-MM-DD)")

    # Trends command
    trends_parser = subparsers.add_parser("trends", help="Analyze monthly trends")
    trends_parser.add_argument("--months", type=int, default=6, help="Months to analyze")
    trends_parser.add_argument("--visualize", action="store_true", help="Generate chart")

    # Anomalies command
    anomalies_parser = subparsers.add_parser("anomalies", help="Detect financial anomalies")
    anomalies_parser.add_argument("--ai", action="store_true", help="Use Gemini AI for advanced analysis")

    # Ask command
    ask_parser = subparsers.add_parser("ask", help="Ask a question in natural language")
    ask_parser.add_argument("query", type=str, help="Your question")

    # Power mode: raw rpc call
    rpc_parser = subparsers.add_parser("rpc-call", help="Advanced: execute raw model/method payload")
    rpc_parser.add_argument("--model", required=True, type=str, help="Odoo model (e.g., res.partner)")
    rpc_parser.add_argument("--method", required=True, type=str, help="Model method (e.g., search_read)")
    rpc_parser.add_argument("--payload", type=str, default="{}", help="JSON object payload (JSON-2: named args, XML-RPC: {args:[], kwargs:{}})")

    # === NEW REPORT COMMANDS (v2.0) ===
    
    # Financial Health Report
    health_parser = subparsers.add_parser("health", help="Financial health report (cash, burn rate, runway)")
    health_parser.add_argument("--from", dest="date_from", type=str, help="Start date (YYYY-MM-DD)")
    health_parser.add_argument("--to", dest="date_to", type=str, help="End date (YYYY-MM-DD)")
    health_parser.add_argument("--output", choices=["whatsapp", "pdf", "both"], default="whatsapp", help="Output format")
    
    # Revenue Analytics Report
    revenue_parser = subparsers.add_parser("revenue", help="Revenue analytics (trends, top customers)")
    revenue_parser.add_argument("--from", dest="date_from", type=str, help="Start date (YYYY-MM-DD)")
    revenue_parser.add_argument("--to", dest="date_to", type=str, help="End date (YYYY-MM-DD)")
    revenue_parser.add_argument("--breakdown", choices=["Month", "Week", "Customer", "Category"], default="Month")
    revenue_parser.add_argument("--output", choices=["whatsapp", "pdf", "both"], default="whatsapp")
    
    # AR/AP Aging Report
    aging_parser = subparsers.add_parser("aging", help="AR/AP aging report")
    aging_parser.add_argument("--as-of", dest="as_of_date", type=str, help="As of date (YYYY-MM-DD)")
    aging_parser.add_argument("--buckets", type=str, default="30,60,90", help="Aging buckets (comma-separated)")
    aging_parser.add_argument("--output", choices=["whatsapp", "pdf", "both"], default="whatsapp")
    
    # Expense Breakdown Report
    expenses_parser = subparsers.add_parser("expenses", help="Expense breakdown report")
    expenses_parser.add_argument("--from", dest="date_from", type=str, help="Start date (YYYY-MM-DD)")
    expenses_parser.add_argument("--to", dest="date_to", type=str, help="End date (YYYY-MM-DD)")
    expenses_parser.add_argument("--group-by", choices=["Vendor", "Category", "Month"], default="Category")
    expenses_parser.add_argument("--output", choices=["whatsapp", "pdf", "both"], default="whatsapp")
    
    # Executive Summary Report
    executive_parser = subparsers.add_parser("executive", help="Executive summary (one-page CFO snapshot)")
    executive_parser.add_argument("--from", dest="date_from", type=str, help="Start date (YYYY-MM-DD)")
    executive_parser.add_argument("--to", dest="date_to", type=str, help="End date (YYYY-MM-DD)")
    executive_parser.add_argument("--output", choices=["whatsapp", "pdf", "both"], default="both")
    
    # Ad-hoc Custom Report
    adhoc_parser = subparsers.add_parser("adhoc", help="Custom ad-hoc report builder")
    adhoc_parser.add_argument("--from", dest="date_from", type=str, help="Start date (YYYY-MM-DD)")
    adhoc_parser.add_argument("--to", dest="date_to", type=str, help="End date (YYYY-MM-DD)")
    adhoc_parser.add_argument("--metric-a", type=str, help="First metric (e.g., 'revenue', 'expenses')")
    adhoc_parser.add_argument("--metric-b", type=str, help="Second metric for comparison")
    adhoc_parser.add_argument("--granularity", choices=["Day", "Week", "Month", "Quarter"], default="Month")
    adhoc_parser.add_argument("--output", choices=["whatsapp", "pdf", "both"], default="whatsapp")

    args = parser.parse_args()

    if args.command == "config":
        settings = load_settings()
        if args.get:
            _print_json(settings)
            return
        if args.set:
            key_path, value = args.set
            keys = key_path.split(".")
            d = settings
            for k in keys[:-1]:
                d = d.setdefault(k, {})

            if value.lower() == "true":
                value = True
            elif value.lower() == "false":
                value = False
            else:
                try:
                    value = float(value) if "." in value else int(value)
                except ValueError:
                    pass

            d[keys[-1]] = value
            save_settings(settings)
            _print_json({"status": "updated", "key": key_path, "value": value})
            return

    try:
        client = _build_client(args)
        finance = FinanceEngine(client)
        intelligence = IntelligenceEngine(client)

        if args.command == "doctor":
            version = client.version()
            ok = client.authenticate()
            sample = client.search_read(args.model, domain=[], fields=["id"], limit=1)
            fields = client.get_fields(args.model, attributes=["string", "type"])
            _print_json(
                {
                    "connection": "ok" if ok else "failed",
                    "url": client.url,
                    "db": client.db,
                    "uid": client.uid,
                    "server_version": version,
                    "model_probe": {
                        "model": args.model,
                        "sample_count": len(sample),
                        "fields_count": len(fields),
                    },
                    "context": client.context,
                    "rpc": {
                        "backend": client.rpc_backend,
                        "timeout_seconds": client.timeout,
                        "retries": client.retries,
                        "ssl_verify": client.verify_ssl,
                    },
                    "notes": [
                        "Use Odoo API keys as ODOO_PASSWORD for production integrations.",
                        "Odoo 19 docs mark XML-RPC/JSON-RPC for removal in Odoo 20; plan migration to External JSON-2 API."
                    ],
                }
            )

        elif args.command == "summary":
            result = finance.get_invoice_expense_summary(days=args.days)
            _print_json(result)

        elif args.command == "cash_flow":
            result = finance.get_cash_flow_status()
            _print_json(result)

        elif args.command == "vat":
            date_to = args.date_to or datetime.now().strftime("%Y-%m-%d")
            date_from = args.date_from or (datetime.now() - timedelta(days=90)).strftime("%Y-%m-%d")
            result = intelligence.get_vat_report(date_from, date_to)
            _print_json(result)

        elif args.command == "trends":
            result = intelligence.get_trend_analysis(months=args.months)
            chart_path = None
            if args.visualize:
                from src.tools.visualizer import generate_revenue_vs_expense_chart

                os.makedirs("output", exist_ok=True)
                output_file = f"output/revenue_vs_expense_{datetime.now().strftime('%Y%m%d')}.png"
                chart_path = generate_revenue_vs_expense_chart(result, output_file)

            _print_json({"trends": result, "chart_path": chart_path})

        elif args.command == "anomalies":
            if args.ai:
                result = intelligence.get_ai_anomaly_report()
                _print_json({"ai_report": result})
            else:
                result = intelligence.detect_anomalies()
                _print_json(result)

        elif args.command == "ask":
            result = intelligence.ask(args.query)
            _print_json({"answer": result})

        elif args.command == "rpc-call":
            method = args.method.strip()

            try:
                payload = json.loads(args.payload or "{}")
                if not isinstance(payload, dict):
                    raise ValueError("payload must be a JSON object")
            except json.JSONDecodeError as e:
                raise ValueError(f"Invalid payload JSON: {e}") from e

            result = client.call_raw(args.model, method, payload)
            _print_json({
                "model": args.model,
                "method": method,
                "backend": client.rpc_backend,
                "result": result,
            })

        # === NEW REPORT HANDLERS (v2.0) ===
        
        elif args.command == "health":
            reporter = FinancialHealthReporter(finance, intelligence)
            date_from = args.date_from or (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
            date_to = args.date_to or datetime.now().strftime("%Y-%m-%d")
            result = reporter.generate(date_from=date_from, date_to=date_to, company_id=args.company_id)
            _print_json({
                "summary": result.summary,
                "charts": result.charts,
                "pdf": result.pdf_path,
                "cards": result.whatsapp_cards,
                "confidence": result.confidence
            })

        elif args.command == "revenue":
            reporter = RevenueReporter(finance, intelligence)
            date_from = args.date_from or (datetime.now() - timedelta(days=90)).strftime("%Y-%m-%d")
            date_to = args.date_to or datetime.now().strftime("%Y-%m-%d")
            result = reporter.generate(
                date_from=date_from, 
                date_to=date_to, 
                breakdown=args.breakdown,
                company_id=args.company_id
            )
            _print_json({
                "summary": result.summary,
                "charts": result.charts,
                "pdf": result.pdf_path,
                "cards": result.whatsapp_cards
            })

        elif args.command == "aging":
            reporter = AgingReporter(finance, intelligence)
            as_of = args.as_of_date or datetime.now().strftime("%Y-%m-%d")
            buckets = [int(b.strip()) for b in args.buckets.split(",")]
            result = reporter.generate(as_of_date=as_of, buckets=buckets, company_id=args.company_id)
            _print_json({
                "summary": result.summary,
                "charts": result.charts,
                "pdf": result.pdf_path,
                "cards": result.whatsapp_cards
            })

        elif args.command == "expenses":
            reporter = ExpenseReporter(finance, intelligence)
            date_from = args.date_from or (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
            date_to = args.date_to or datetime.now().strftime("%Y-%m-%d")
            result = reporter.generate(
                date_from=date_from,
                date_to=date_to,
                group_by=args.group_by,
                company_id=args.company_id
            )
            _print_json({
                "summary": result.summary,
                "charts": result.charts,
                "pdf": result.pdf_path,
                "cards": result.whatsapp_cards
            })

        elif args.command == "executive":
            reporter = ExecutiveReporter(finance, intelligence)
            date_from = args.date_from or (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
            date_to = args.date_to or datetime.now().strftime("%Y-%m-%d")
            result = reporter.generate(date_from=date_from, date_to=date_to, company_id=args.company_id)
            _print_json({
                "summary": result.summary,
                "kpis": result.data.get("kpis", {}),
                "alerts": result.data.get("alerts", []),
                "recommendations": result.data.get("recommendations", []),
                "charts": result.charts,
                "pdf": result.pdf_path,
                "cards": result.whatsapp_cards
            })

        elif args.command == "adhoc":
            reporter = AdHocReporter(finance, intelligence)
            date_from = args.date_from or (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
            date_to = args.date_to or datetime.now().strftime("%Y-%m-%d")
            result = reporter.generate(
                date_from=date_from,
                date_to=date_to,
                metric_a=args.metric_a,
                metric_b=args.metric_b,
                granularity=args.granularity,
                company_id=args.company_id
            )
            _print_json({
                "summary": result.summary,
                "charts": result.charts,
                "cards": result.whatsapp_cards
            })

        else:
            parser.print_help()

    except Exception as e:
        _print_json({"error": str(e), "command": args.command})
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### assets/autonomous-cfo/src/tools/visualizer.py

```python
import matplotlib.pyplot as plt
import os

def generate_revenue_vs_expense_chart(trends, output_path):
    """
    Generates a bar chart for Monthly Revenue vs Expense.
    
    :param trends: List of dictionaries containing 'month', 'revenue', and 'spending'.
    :param output_path: Path to save the image.
    """
    months = [t['month'] for t in trends]
    revenues = [t['revenue'] for t in trends]
    expenses = [t['spending'] for t in trends]

    x = range(len(months))
    width = 0.35

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(months, revenues, marker='o', label='Revenue', color='green', linewidth=2)
    ax.plot(months, expenses, marker='s', label='Expenses', color='red', linewidth=2)

    ax.set_xlabel('Month')
    ax.set_ylabel('Amount (AED)')
    ax.set_title('Monthly Revenue vs Expenses (Line Chart)')
    ax.set_xticks(x)
    ax.set_xticklabels(months, rotation=45)
    ax.legend()

    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    return os.path.abspath(output_path)
```

### assets/autonomous-cfo/src/validators/__init__.py

```python
# Validators module
from .param_checker import ParamChecker, MissingParam

__all__ = ["ParamChecker", "MissingParam"]
```

### assets/autonomous-cfo/src/validators/param_checker.py

```python
"""
Parameter Checker - Detects missing params and generates questions
"""
from dataclasses import dataclass
from typing import Optional, List, Dict, Any
from datetime import datetime, timedelta


@dataclass
class MissingParam:
    """Represents a missing parameter that needs user input"""
    name: str
    question: str
    options: Optional[List[str]] = None  # For multiple choice
    default: Optional[str] = None
    required: bool = True


class ParamChecker:
    """Validates report parameters and identifies missing info"""
    
    def __init__(self):
        self.date_patterns = {
            "today": datetime.now().strftime("%Y-%m-%d"),
            "yesterday": (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d"),
            "this week": self._get_week_range(),
            "last week": self._get_last_week_range(),
            "this month": self._get_month_range(),
            "last month": self._get_last_month_range(),
            "this quarter": self._get_quarter_range(),
            "last quarter": self._get_last_quarter_range(),
            "this year": self._get_year_range(),
            "last year": self._get_last_year_range(),
        }
    
    def check_report_params(self, report_type: str, params: Dict[str, Any]) -> List[MissingParam]:
        """
        Check if required params are present for a report type.
        Returns list of missing params with questions.
        """
        missing = []
        
        # Common required params
        if "date_from" not in params or "date_to" not in params:
            missing.append(MissingParam(
                name="date_range",
                question="What period should the report cover?",
                options=[
                    "Today",
                    "This week",
                    "This month",
                    "Last month",
                    "This quarter",
                    "This year",
                    "Custom range"
                ]
            ))
        
        # Report-specific checks
        if report_type == "aging":
            if "as_of_date" not in params:
                missing.append(MissingParam(
                    name="as_of_date",
                    question="As of what date? (e.g., 'today', '2024-01-31')",
                    default="today"
                ))
            if "buckets" not in params:
                missing.append(MissingParam(
                    name="buckets",
                    question="What aging buckets to use?",
                    options=["30/60/90", "7/15/30/60/90", "Custom"],
                    default="30/60/90"
                ))
        
        elif report_type == "revenue":
            if "breakdown" not in params:
                missing.append(MissingParam(
                    name="breakdown",
                    question="Breakdown by?",
                    options=["Month", "Week", "Customer", "Product category", "None (totals only)"],
                    default="Month"
                ))
            if "top_n" not in params:
                missing.append(MissingParam(
                    name="top_n",
                    question="Show top N customers/products?",
                    default="10",
                    required=False
                ))
        
        elif report_type == "expenses":
            if "group_by" not in params:
                missing.append(MissingParam(
                    name="group_by",
                    question="Group expenses by?",
                    options=["Vendor", "Category", "Month", "Account"],
                    default="Category"
                ))
            if "include_draft" not in params:
                missing.append(MissingParam(
                    name="include_draft",
                    question="Include draft bills?",
                    options=["No (posted only)", "Yes (include drafts)"],
                    default="No (posted only)"
                ))
        
        elif report_type == "health":
            if "include_forecast" not in params:
                missing.append(MissingParam(
                    name="include_forecast",
                    question="Include cash flow forecast?",
                    options=["Yes", "No"],
                    default="Yes"
                ))
        
        elif report_type == "adhoc":
            # Ad-hoc needs metric specification
            if "metric_a" not in params:
                missing.append(MissingParam(
                    name="metric_a",
                    question="What's the first metric? (e.g., 'revenue', 'expenses', 'cash in')"
                ))
            if "metric_b" not in params:
                missing.append(MissingParam(
                    name="metric_b",
                    question="What's the second metric to compare?",
                    required=False
                ))
            if "granularity" not in params:
                missing.append(MissingParam(
                    name="granularity",
                    question="Group by?",
                    options=["Day", "Week", "Month", "Quarter"],
                    default="Month"
                ))
        
        # Output format check
        if "output_format" not in params:
            missing.append(MissingParam(
                name="output_format",
                question="Output format?",
                options=["WhatsApp cards", "PDF report", "Both"],
                default="WhatsApp cards"
            ))
        
        return missing
    
    def parse_date_range(self, user_input: str) -> tuple:
        """Parse user's date range input into from/to dates"""
        user_input = user_input.lower().strip()
        
        if user_input in self.date_patterns:
            result = self.date_patterns[user_input]
            if isinstance(result, tuple):
                return result
            # Single date (today, yesterday)
            return (result, result)
        
        # Try to parse as custom range "Jan 1-31" or "2024-01-01 to 2024-01-31"
        # ... additional parsing logic
        
        return None, None
    
    def _get_week_range(self):
        today = datetime.now()
        start = today - timedelta(days=today.weekday())
        end = start + timedelta(days=6)
        return (start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d"))
    
    def _get_last_week_range(self):
        today = datetime.now()
        start = today - timedelta(days=today.weekday() + 7)
        end = start + timedelta(days=6)
        return (start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d"))
    
    def _get_month_range(self):
        today = datetime.now()
        start = today.replace(day=1)
        next_month = (start + timedelta(days=32)).replace(day=1)
        end = next_month - timedelta(days=1)
        return (start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d"))
    
    def _get_last_month_range(self):
        today = datetime.now()
        first_of_this_month = today.replace(day=1)
        end = first_of_this_month - timedelta(days=1)
        start = end.replace(day=1)
        return (start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d"))
    
    def _get_quarter_range(self):
        today = datetime.now()
        quarter = (today.month - 1) // 3
        start_month = quarter * 3 + 1
        start = today.replace(month=start_month, day=1)
        end_month = start_month + 2
        end = start.replace(month=end_month, day=1) + timedelta(days=31)
        end = end.replace(day=1) - timedelta(days=1)
        return (start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d"))
    
    def _get_last_quarter_range(self):
        today = datetime.now()
        quarter = (today.month - 1) // 3
        start_month = quarter * 3 + 1 - 3
        if start_month <= 0:
            start_month += 12
            year = today.year - 1
        else:
            year = today.year
        start = today.replace(year=year, month=start_month, day=1)
        end_month = start_month + 2
        end = start.replace(month=end_month, day=1) + timedelta(days=31)
        end = end.replace(day=1) - timedelta(days=1)
        return (start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d"))
    
    def _get_year_range(self):
        today = datetime.now()
        start = today.replace(month=1, day=1)
        end = today.replace(month=12, day=31)
        return (start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d"))
    
    def _get_last_year_range(self):
        today = datetime.now()
        start = today.replace(year=today.year - 1, month=1, day=1)
        end = today.replace(year=today.year - 1, month=12, day=31)
        return (start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d"))
```

### assets/autonomous-cfo/src/visualizers/__init__.py

```python
# Visualizers module
from .chart_factory import ChartFactory
from .whatsapp_cards import WhatsAppCardGenerator
from .pdf_report import PDFReportGenerator

__all__ = ["ChartFactory", "WhatsAppCardGenerator", "PDFReportGenerator"]
```

### assets/autonomous-cfo/src/visualizers/chart_factory.py

```python
"""
Chart Factory - Selects and generates appropriate visualizations
"""
import os
from typing import Dict, Any, List, Optional
from datetime import datetime

# Script-relative output directory
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_SKILL_ROOT = os.path.normpath(os.path.join(_SCRIPT_DIR, "..", ".."))
DEFAULT_OUTPUT_DIR = os.path.join(_SKILL_ROOT, "output", "charts")


class ChartFactory:
    """Generates charts with "Midnight Ledger" dark theme for WhatsApp"""
    
    # Midnight Ledger theme colors
    COLORS = {
        "background": "#0a0e1a",
        "positive": "#cd7f32",  # Copper glow
        "negative": "#c45c5c",  # Muted crimson
        "neutral": "#e8e8e8",   # Silver
        "accent": "#d4af37",    # Gold
        "grid": "#1a2035",
        "text": "#e8e8e8",
        "text_dim": "#8892a8",
    }
    
    def __init__(self, output_dir: str = None):
        self.output_dir = output_dir or DEFAULT_OUTPUT_DIR
        os.makedirs(self.output_dir, exist_ok=True)
        self._matplotlib_available = self._check_matplotlib()
    
    def _check_matplotlib(self) -> bool:
        try:
            import matplotlib
            matplotlib.use('Agg')
            import matplotlib.pyplot as plt
            return True
        except ImportError:
            return False
    
    def select_chart_type(self, data: Dict[str, Any], report_type: str) -> str:
        """
        Automatically select best chart type based on data.
        Returns: 'line', 'bar', 'horizontal_bar', 'pie', 'sparkline', 'dual_line'
        """
        # Two metrics over time -> dual line
        if "metric_a" in data and "metric_b" in data:
            return "dual_line"
        
        # Breakdown by category -> horizontal bar
        if "breakdown" in data and isinstance(data["breakdown"], dict):
            if len(data["breakdown"]) > 5:
                return "horizontal_bar"
            return "bar"
        
        # Time series -> line
        if "trend" in data or "monthly" in data:
            return "line"
        
        # Top N items -> horizontal bar
        if "top_items" in data:
            return "horizontal_bar"
        
        # Single KPI -> sparkline or single value card
        if "kpi" in data:
            return "sparkline"
        
        # Comparison between two values
        if "comparison" in data:
            return "bar"
        
        # Default
        return "bar"
    
    def generate_chart(
        self,
        data: Dict[str, Any],
        chart_type: str,
        title: str,
        filename: Optional[str] = None
    ) -> str:
        """Generate chart and return path to image"""
        if not self._matplotlib_available:
            return self._generate_fallback_chart(data, title, filename)
        
        import matplotlib.pyplot as plt
        import matplotlib.patheffects as pe
        import numpy as np
        
        # Set dark theme
        plt.style.use('dark_background')
        fig, ax = plt.subplots(figsize=(12, 6), facecolor=self.COLORS["background"])
        ax.set_facecolor(self.COLORS["background"])
        
        # Set spine and grid colors
        for spine in ax.spines.values():
            spine.set_color(self.COLORS["grid"])
        ax.tick_params(colors=self.COLORS["text_dim"])
        ax.xaxis.label.set_color(self.COLORS["text"])
        ax.yaxis.label.set_color(self.COLORS["text"])
        
        if chart_type == "line":
            self._draw_line_chart(ax, data, title)
        elif chart_type == "dual_line":
            self._draw_dual_line_chart(ax, data, title)
        elif chart_type == "bar":
            self._draw_bar_chart(ax, data, title)
        elif chart_type == "horizontal_bar":
            self._draw_horizontal_bar_chart(ax, data, title)
        elif chart_type == "sparkline":
            self._draw_sparkline(ax, data, title)
        
        # Title styling
        ax.set_title(title, color=self.COLORS["text"], fontsize=16, fontweight='bold', pad=20)
        
        # Save
        if not filename:
            filename = f"chart_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        filepath = os.path.join(self.output_dir, filename)
        
        plt.tight_layout()
        plt.savefig(filepath, facecolor=self.COLORS["background"], dpi=150, bbox_inches='tight')
        plt.close()
        
        return filepath
    
    def _draw_line_chart(self, ax, data: Dict, title: str):
        """Draw single line chart with gradient fill"""
        import matplotlib.pyplot as plt
        import numpy as np
        
        x = data.get("x", list(range(len(data.get("y", [])))))
        y = data.get("y", [])
        
        ax.plot(x, y, color=self.COLORS["positive"], linewidth=2.5, marker='o', markersize=6)
        ax.fill_between(x, y, alpha=0.3, color=self.COLORS["positive"])
        
        # Rotate x labels if many points
        if len(x) > 6:
            plt.xticks(rotation=45, ha='right')
        
        ax.set_xlabel(data.get("x_label", "Period"), fontsize=12)
        ax.set_ylabel(data.get("y_label", "Amount"), fontsize=12)
        ax.grid(True, alpha=0.2, color=self.COLORS["grid"])
    
    def _draw_dual_line_chart(self, ax, data: Dict, title: str):
        """Draw two metrics on same chart"""
        x = data.get("x", list(range(len(data.get("y1", [])))))
        y1 = data.get("y1", [])
        y2 = data.get("y2", [])
        
        ax.plot(x, y1, color=self.COLORS["positive"], linewidth=2.5, marker='o', 
                label=data.get("label1", "Metric 1"))
        ax.plot(x, y2, color=self.COLORS["negative"], linewidth=2.5, marker='s', 
                label=data.get("label2", "Metric 2"))
        
        ax.legend(facecolor=self.COLORS["background"], edgecolor=self.COLORS["grid"])
        ax.grid(True, alpha=0.2, color=self.COLORS["grid"])
    
    def _draw_bar_chart(self, ax, data: Dict, title: str):
        """Draw vertical bar chart"""
        import numpy as np
        
        x = data.get("x", [])
        y = data.get("y", [])
        
        bars = ax.bar(x, y, color=self.COLORS["positive"], edgecolor=self.COLORS["accent"], linewidth=1)
        
        # Highlight max/min
        if y:
            max_idx = y.index(max(y))
            min_idx = y.index(min(y))
            bars[max_idx].set_color(self.COLORS["accent"])
            bars[min_idx].set_color(self.COLORS["negative"])
        
        ax.grid(True, alpha=0.2, color=self.COLORS["grid"], axis='y')
    
    def _draw_horizontal_bar_chart(self, ax, data: Dict, title: str):
        """Draw horizontal bar chart for rankings"""
        labels = data.get("labels", [])
        values = data.get("values", [])
        
        y_pos = range(len(labels))
        bars = ax.barh(y_pos, values, color=self.COLORS["positive"], 
                       edgecolor=self.COLORS["accent"], linewidth=1)
        
        ax.set_yticks(y_pos)
        ax.set_yticklabels(labels)
        ax.invert_yaxis()  # Largest at top
        
        ax.grid(True, alpha=0.2, color=self.COLORS["grid"], axis='x')
        
        # Add value labels
        for i, (bar, val) in enumerate(zip(bars, values)):
            ax.text(val + max(values)*0.02, bar.get_y() + bar.get_height()/2,
                   f'{val:,.0f}', va='center', color=self.COLORS["text_dim"], fontsize=10)
    
    def _draw_sparkline(self, ax, data: Dict, title: str):
        """Draw minimal sparkline for KPI card"""
        y = data.get("y", [])
        if not y:
            return
        
        ax.plot(y, color=self.COLORS["positive"], linewidth=2)
        ax.fill_between(range(len(y)), y, alpha=0.3, color=self.COLORS["positive"])
        
        # Remove axes for clean sparkline look
        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_visible(False)
    
    def _generate_fallback_chart(self, data: Dict, title: str, filename: str) -> str:
        """Generate a simple text-based chart if matplotlib unavailable"""
        if not filename:
            filename = f"chart_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w') as f:
            f.write(f"=== {title} ===\n\n")
            for key, value in data.items():
                f.write(f"{key}: {value}\n")
        
        return filepath
```

### assets/autonomous-cfo/src/visualizers/excel_export.py

```python
"""
Excel export for financial reports.
Generates professional Excel workbooks with formatting.
"""
from typing import Dict, Any, List, Optional
from io import BytesIO
from datetime import datetime
import logging

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
    from openpyxl.utils import get_column_letter
except ImportError:
    Workbook = None

logger = logging.getLogger(__name__)


class ExcelExporter:
    """
    Export financial reports to Excel.
    
    Usage:
        exporter = ExcelExporter()
        excel_bytes = exporter.export_balance_sheet(data)
        
        # Save to file
        with open("balance_sheet.xlsx", "wb") as f:
            f.write(excel_bytes)
    """
    
    # Styles
    HEADER_FONT = Font(bold=True, size=14, color="1A2E3A")
    SUBHEADER_FONT = Font(bold=True, size=11, color="333333")
    AMOUNT_FONT = Font(size=10)
    TOTAL_FONT = Font(bold=True, size=11)
    
    THIN_BORDER = Border(
        left=Side(style='thin', color='CCCCCC'),
        right=Side(style='thin', color='CCCCCC'),
        top=Side(style='thin', color='CCCCCC'),
        bottom=Side(style='thin', color='CCCCCC')
    )
    
    TOTAL_BORDER = Border(
        top=Side(style='double', color='CD7F32'),
        bottom=Side(style='thin', color='CD7F32')
    )
    
    HEADER_FILL = PatternFill(start_color="F5F5F5", end_color="F5F5F5", fill_type="solid")
    TOTAL_FILL = PatternFill(start_color="FFFAF0", end_color="FFFAF0", fill_type="solid")
    
    def __init__(self):
        if Workbook is None:
            raise ImportError("openpyxl not installed. Run: pip install openpyxl")
    
    def export_balance_sheet(self, data: Dict[str, Any]) -> bytes:
        """
        Export balance sheet to Excel.
        
        Args:
            data: Balance sheet data dict
        
        Returns:
            Excel file bytes
        """
        wb = Workbook()
        ws = wb.active
        ws.title = "Balance Sheet"
        
        row = 1
        
        # Title
        ws.cell(row=row, column=1, value="Statement of Financial Position")
        ws.cell(row=row, column=1).font = self.HEADER_FONT
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=3)
        row += 1
        
        # Company and date
        ws.cell(row=row, column=1, value=data.get("company_name", ""))
        ws.cell(row=row, column=1).font = self.SUBHEADER_FONT
        row += 1
        
        ws.cell(row=row, column=1, value=f"As at {data.get('as_of_date', '')}")
        row += 2
        
        # Assets section
        ws.cell(row=row, column=1, value="ASSETS")
        ws.cell(row=row, column=1).font = self.SUBHEADER_FONT
        row += 1
        
        # Non-current assets
        if data.get("assets", {}).get("non_current"):
            ws.cell(row=row, column=1, value="Non-Current Assets")
            ws.cell(row=row, column=1).font = Font(bold=True, size=10)
            row += 1
            
            for name, amount in data["assets"]["non_current"].items():
                ws.cell(row=row, column=1, value=f"  {name}")
                ws.cell(row=row, column=3, value=amount)
                ws.cell(row=row, column=3).number_format = '#,##0.00'
                row += 1
            
            nc_total = sum(data["assets"]["non_current"].values())
            ws.cell(row=row, column=1, value="Total Non-Current Assets")
            ws.cell(row=row, column=1).font = Font(bold=True)
            ws.cell(row=row, column=3, value=nc_total)
            ws.cell(row=row, column=3).number_format = '#,##0.00'
            ws.cell(row=row, column=3).font = Font(bold=True)
            row += 2
        
        # Current assets
        if data.get("assets", {}).get("current"):
            ws.cell(row=row, column=1, value="Current Assets")
            ws.cell(row=row, column=1).font = Font(bold=True, size=10)
            row += 1
            
            for name, amount in data["assets"]["current"].items():
                ws.cell(row=row, column=1, value=f"  {name}")
                ws.cell(row=row, column=3, value=amount)
                ws.cell(row=row, column=3).number_format = '#,##0.00'
                row += 1
            
            c_total = sum(data["assets"]["current"].values())
            ws.cell(row=row, column=1, value="Total Current Assets")
            ws.cell(row=row, column=1).font = Font(bold=True)
            ws.cell(row=row, column=3, value=c_total)
            ws.cell(row=row, column=3).number_format = '#,##0.00'
            ws.cell(row=row, column=3).font = Font(bold=True)
            row += 2
        
        # Total assets
        total_assets = data.get("assets", {}).get("total", 0)
        ws.cell(row=row, column=1, value="TOTAL ASSETS")
        ws.cell(row=row, column=1).font = self.TOTAL_FONT
        ws.cell(row=row, column=3, value=total_assets)
        ws.cell(row=row, column=3).number_format = '#,##0.00'
        ws.cell(row=row, column=3).font = self.TOTAL_FONT
        ws.cell(row=row, column=3).fill = self.TOTAL_FILL
        row += 3
        
        # Liabilities section
        ws.cell(row=row, column=1, value="LIABILITIES AND EQUITY")
        ws.cell(row=row, column=1).font = self.SUBHEADER_FONT
        row += 1
        
        # Equity
        if data.get("equity"):
            ws.cell(row=row, column=1, value="Equity")
            ws.cell(row=row, column=1).font = Font(bold=True, size=10)
            row += 1
            
            for name, amount in data["equity"].items():
                if isinstance(amount, (int, float)):
                    ws.cell(row=row, column=1, value=f"  {name}")
                    ws.cell(row=row, column=3, value=amount)
                    ws.cell(row=row, column=3).number_format = '#,##0.00'
                    row += 1
            row += 1
        
        # Liabilities
        if data.get("liabilities"):
            ws.cell(row=row, column=1, value="Liabilities")
            ws.cell(row=row, column=1).font = Font(bold=True, size=10)
            row += 1
            
            if data["liabilities"].get("non_current"):
                for name, amount in data["liabilities"]["non_current"].items():
                    ws.cell(row=row, column=1, value=f"  {name}")
                    ws.cell(row=row, column=3, value=amount)
                    ws.cell(row=row, column=3).number_format = '#,##0.00'
                    row += 1
            
            if data["liabilities"].get("current"):
                for name, amount in data["liabilities"]["current"].items():
                    ws.cell(row=row, column=1, value=f"  {name}")
                    ws.cell(row=row, column=3, value=amount)
                    ws.cell(row=row, column=3).number_format = '#,##0.00'
                    row += 1
            row += 1
        
        # Total liabilities + equity
        total_le = data.get("liabilities", {}).get("total", 0) + data.get("equity", {}).get("total", 0)
        ws.cell(row=row, column=1, value="TOTAL LIABILITIES AND EQUITY")
        ws.cell(row=row, column=1).font = self.TOTAL_FONT
        ws.cell(row=row, column=3, value=total_le)
        ws.cell(row=row, column=3).number_format = '#,##0.00'
        ws.cell(row=row, column=3).font = self.TOTAL_FONT
        ws.cell(row=row, column=3).fill = self.TOTAL_FILL
        
        # Column widths
        ws.column_dimensions['A'].width = 40
        ws.column_dimensions['B'].width = 5
        ws.column_dimensions['C'].width = 15
        
        # Footer
        row += 3
        ws.cell(row=row, column=1, value=f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        ws.cell(row=row, column=1).font = Font(italic=True, size=8, color="888888")
        
        # Export
        buffer = BytesIO()
        wb.save(buffer)
        buffer.seek(0)
        return buffer.getvalue()
    
    def export_profit_loss(self, data: Dict[str, Any]) -> bytes:
        """
        Export P&L statement to Excel.
        
        Args:
            data: P&L data dict
        
        Returns:
            Excel file bytes
        """
        wb = Workbook()
        ws = wb.active
        ws.title = "Profit & Loss"
        
        row = 1
        
        # Title
        ws.cell(row=row, column=1, value="Statement of Profit or Loss")
        ws.cell(row=row, column=1).font = self.HEADER_FONT
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=3)
        row += 1
        
        # Company and period
        ws.cell(row=row, column=1, value=data.get("company_name", ""))
        ws.cell(row=row, column=1).font = self.SUBHEADER_FONT
        row += 1
        
        ws.cell(row=row, column=1, value=f"For the period {data.get('period', '')}")
        row += 2
        
        # Revenue
        ws.cell(row=row, column=1, value="REVENUE")
        ws.cell(row=row, column=1).font = self.SUBHEADER_FONT
        row += 1
        
        if data.get("revenue"):
            for name, amount in data["revenue"].items():
                ws.cell(row=row, column=1, value=f"  {name}")
                ws.cell(row=row, column=3, value=amount)
                ws.cell(row=row, column=3).number_format = '#,##0.00'
                row += 1
        
        total_revenue = data.get("totals", {}).get("revenue", 0)
        ws.cell(row=row, column=1, value="Total Revenue")
        ws.cell(row=row, column=1).font = Font(bold=True)
        ws.cell(row=row, column=3, value=total_revenue)
        ws.cell(row=row, column=3).number_format = '#,##0.00'
        ws.cell(row=row, column=3).font = Font(bold=True)
        row += 2
        
        # Expenses
        ws.cell(row=row, column=1, value="EXPENSES")
        ws.cell(row=row, column=1).font = self.SUBHEADER_FONT
        row += 1
        
        if data.get("expenses"):
            for name, amount in data["expenses"].items():
                ws.cell(row=row, column=1, value=f"  {name}")
                ws.cell(row=row, column=3, value=-abs(amount))  # Show as negative
                ws.cell(row=row, column=3).number_format = '(#,##0.00)'
                row += 1
        
        total_expenses = data.get("totals", {}).get("total_expenses", 0)
        ws.cell(row=row, column=1, value="Total Expenses")
        ws.cell(row=row, column=1).font = Font(bold=True)
        ws.cell(row=row, column=3, value=-abs(total_expenses))
        ws.cell(row=row, column=3).number_format = '(#,##0.00)'
        ws.cell(row=row, column=3).font = Font(bold=True)
        row += 2
        
        # Net profit
        net_profit = data.get("totals", {}).get("net_profit", 0) or data.get("totals", {}).get("profit_for_period", 0)
        ws.cell(row=row, column=1, value="NET PROFIT")
        ws.cell(row=row, column=1).font = self.TOTAL_FONT
        ws.cell(row=row, column=3, value=net_profit)
        ws.cell(row=row, column=3).number_format = '#,##0.00'
        ws.cell(row=row, column=3).font = self.TOTAL_FONT
        ws.cell(row=row, column=3).fill = self.TOTAL_FILL
        
        # Column widths
        ws.column_dimensions['A'].width = 40
        ws.column_dimensions['B'].width = 5
        ws.column_dimensions['C'].width = 15
        
        # Footer
        row += 3
        ws.cell(row=row, column=1, value=f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        ws.cell(row=row, column=1).font = Font(italic=True, size=8, color="888888")
        
        # Export
        buffer = BytesIO()
        wb.save(buffer)
        buffer.seek(0)
        return buffer.getvalue()
    
    def export_cash_flow(self, data: Dict[str, Any]) -> bytes:
        """Export cash flow statement to Excel."""
        wb = Workbook()
        ws = wb.active
        ws.title = "Cash Flow"
        
        row = 1
        
        # Title
        ws.cell(row=row, column=1, value="Statement of Cash Flows")
        ws.cell(row=row, column=1).font = self.HEADER_FONT
        row += 1
        
        ws.cell(row=row, column=1, value=data.get("company_name", ""))
        ws.cell(row=row, column=1).font = self.SUBHEADER_FONT
        row += 1
        
        ws.cell(row=row, column=1, value=f"For the period {data.get('period', '')}")
        row += 2
        
        # Operating activities
        ws.cell(row=row, column=1, value="Cash Flows from Operating Activities")
        ws.cell(row=row, column=1).font = self.SUBHEADER_FONT
        row += 1
        
        if data.get("operating"):
            for name, amount in data["operating"].items():
                ws.cell(row=row, column=1, value=f"  {name}")
                ws.cell(row=row, column=3, value=amount)
                ws.cell(row=row, column=3).number_format = '#,##0.00;(#,##0.00)'
                row += 1
            
            ws.cell(row=row, column=1, value="Net Cash from Operating Activities")
            ws.cell(row=row, column=3, value=data["operating"].get("net", 0))
            ws.cell(row=row, column=3).number_format = '#,##0.00;(#,##0.00)'
            ws.cell(row=row, column=3).font = Font(bold=True)
            row += 2
        
        # Summary
        if data.get("summary"):
            ws.cell(row=row, column=1, value=f"Net Change in Cash: {data['summary'].get('net_change', 0):,.2f}")
            row += 1
            ws.cell(row=row, column=1, value=f"Opening Cash: {data['summary'].get('opening', 0):,.2f}")
            row += 1
            ws.cell(row=row, column=1, value=f"Closing Cash: {data['summary'].get('closing', 0):,.2f}")
        
        # Column widths
        ws.column_dimensions['A'].width = 45
        ws.column_dimensions['B'].width = 5
        ws.column_dimensions['C'].width = 15
        
        # Export
        buffer = BytesIO()
        wb.save(buffer)
        buffer.seek(0)
        return buffer.getvalue()
    
    def export_aging(self, data: Dict[str, Any]) -> bytes:
        """Export AR/AP aging report to Excel."""
        wb = Workbook()
        ws = wb.active
        ws.title = "Aging Report"
        
        row = 1
        
        # Title
        ws.cell(row=row, column=1, value="AR/AP Aging Report")
        ws.cell(row=row, column=1).font = self.HEADER_FONT
        row += 1
        
        ws.cell(row=row, column=1, value=f"As at {data.get('as_of_date', '')}")
        row += 2
        
        # Headers
        headers = ["Partner", "Current", "1-30 Days", "31-60 Days", "61-90 Days", "90+ Days", "Total"]
        for col, header in enumerate(headers, 1):
            ws.cell(row=row, column=col, value=header)
            ws.cell(row=row, column=col).font = Font(bold=True)
            ws.cell(row=row, column=col).fill = self.HEADER_FILL
        row += 1
        
        # Data
        if data.get("partners"):
            for partner in data["partners"]:
                ws.cell(row=row, column=1, value=partner.get("name", ""))
                ws.cell(row=row, column=2, value=partner.get("current", 0))
                ws.cell(row=row, column=3, value=partner.get("days_30", 0))
                ws.cell(row=row, column=4, value=partner.get("days_60", 0))
                ws.cell(row=row, column=5, value=partner.get("days_90", 0))
                ws.cell(row=row, column=6, value=partner.get("over_90", 0))
                ws.cell(row=row, column=7, value=partner.get("total", 0))
                
                for col in range(2, 8):
                    ws.cell(row=row, column=col).number_format = '#,##0.00'
                row += 1
        
        # Column widths
        ws.column_dimensions['A'].width = 30
        for col in range(2, 8):
            ws.column_dimensions[get_column_letter(col)].width = 12
        
        # Export
        buffer = BytesIO()
        wb.save(buffer)
        buffer.seek(0)
        return buffer.getvalue()
```

### assets/autonomous-cfo/src/visualizers/pdf_report.py

```python
"""
PDF Report Generator - Light theme A4 reports
"""
import os
from typing import Dict, Any, List, Optional
from datetime import datetime

# Script-relative output directory
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_SKILL_ROOT = os.path.normpath(os.path.join(_SCRIPT_DIR, "..", ".."))
DEFAULT_OUTPUT_DIR = os.path.join(_SKILL_ROOT, "output", "pdf_reports")


class PDFReportGenerator:
    """Generates professional PDF reports with light theme"""
    
    COLORS = {
        "primary": "#cd7f32",     # Copper accent
        "secondary": "#1a2a3a",   # Dark text
        "text": "#333333",
        "text_light": "#666666",
        "border": "#e0e0e0",
        "background": "#ffffff",
        "positive": "#2e7d32",
        "negative": "#c62828",
    }
    
    def __init__(self, output_dir: str = None):
        self.output_dir = output_dir or DEFAULT_OUTPUT_DIR
        os.makedirs(self.output_dir, exist_ok=True)
        self._check_dependencies()
    
    def _check_dependencies(self):
        """Check available PDF libraries"""
        self.has_weasyprint = self._try_import("weasyprint")
        self.has_reportlab = self._try_import("reportlab")
        self.has_fpdf = self._try_import("fpdf")
    
    def _try_import(self, module: str) -> bool:
        try:
            __import__(module)
            return True
        except ImportError:
            return False
    
    def generate_report(
        self,
        title: str,
        subtitle: str,
        sections: List[Dict[str, Any]],
        metadata: Dict[str, Any],
        filename: Optional[str] = None
    ) -> str:
        """Generate multi-section PDF report"""
        
        if self.has_weasyprint:
            return self._generate_with_weasyprint(title, subtitle, sections, metadata, filename)
        elif self.has_fpdf:
            return self._generate_with_fpdf(title, subtitle, sections, metadata, filename)
        elif self.has_reportlab:
            return self._generate_with_reportlab(title, subtitle, sections, metadata, filename)
        else:
            return self._generate_html_fallback(title, subtitle, sections, metadata, filename)
    
    def _generate_with_weasyprint(self, title: str, subtitle: str, sections: List, metadata: Dict, filename: str) -> str:
        """Generate PDF using WeasyPrint (best quality)"""
        from weasyprint import HTML, CSS
        
        html_content = self._build_html(title, subtitle, sections, metadata)
        
        if not filename:
            filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = os.path.join(self.output_dir, filename)
        
        css = CSS(string=self._get_css())
        HTML(string=html_content).write_pdf(filepath, stylesheets=[css])
        
        return filepath
    
    def _generate_with_fpdf(self, title: str, subtitle: str, sections: List, metadata: Dict, filename: str) -> str:
        """Generate PDF using FPDF"""
        from fpdf import FPDF
        
        if not filename:
            filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = os.path.join(self.output_dir, filename)
        
        pdf = FPDF()
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.set_left_margin(15)
        pdf.set_right_margin(15)
        
        # Title
        pdf.set_font("Helvetica", "B", 24)
        pdf.set_text_color(26, 42, 58)  # Dark
        pdf.cell(0, 15, title, ln=True, align="C")
        
        # Subtitle
        pdf.set_font("Helvetica", "", 14)
        pdf.set_text_color(102, 102, 102)
        pdf.cell(0, 10, subtitle, ln=True, align="C")
        
        # Divider
        pdf.set_draw_color(205, 127, 50)  # Copper
        pdf.set_line_width(0.5)
        pdf.line(20, pdf.get_y() + 5, 190, pdf.get_y() + 5)
        pdf.ln(15)
        
        # Sections
        for section in sections:
            self._add_section_fpdf(pdf, section)
        
        # Footer
        pdf.set_y(-15)
        pdf.set_font("Helvetica", "I", 8)
        pdf.set_text_color(150, 150, 150)
        pdf.cell(0, 10, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')} | Confidential", align="C")
        
        pdf.output(filepath)
        return filepath
    
    def _add_section_fpdf(self, pdf, section: Dict):
        """Add a section to FPDF document"""
        # Section title
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_text_color(205, 127, 50)  # Copper
        pdf.cell(0, 10, section.get("title", ""), ln=True)
        
        # Section content
        pdf.set_font("Helvetica", "", 11)
        pdf.set_text_color(51, 51, 51)
        
        content = section.get("content", {})
        
        # Handle different content types
        if isinstance(content, dict):
            for key, value in content.items():
                pdf.set_font("Helvetica", "B", 10)
                pdf.cell(80, 8, key + ":", ln=False)
                pdf.set_font("Helvetica", "", 10)
                
                # Format value
                if isinstance(value, (int, float)):
                    formatted = f"{value:,.2f}"
                else:
                    formatted = str(value)
                
                pdf.cell(0, 8, formatted, ln=True)
        elif isinstance(content, list):
            for item in content:
                try:
                    # Sanitize text: remove unicode bullets, limit length
                    text = str(item).replace("•", "-").replace("\u2022", "-")
                    # Encode to ASCII to remove any problematic characters
                    text = text.encode("ascii", errors="ignore").decode("ascii")
                    # Truncate long text
                    if len(text) > 100:
                        text = text[:97] + "..."
                    # Reset x position to left margin before multi_cell
                    pdf.set_x(pdf.l_margin)
                    pdf.multi_cell(0, 6, f"- {text}")
                except Exception as e:
                    # Skip problematic items
                    pdf.set_x(pdf.l_margin)
                    pdf.multi_cell(0, 6, "- [Content skipped]")
        else:
            pdf.multi_cell(0, 6, str(content))
        
        pdf.ln(5)
    
    def _generate_with_reportlab(self, title: str, subtitle: str, sections: List, metadata: Dict, filename: str) -> str:
        """Generate PDF using ReportLab"""
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib import colors
        
        if not filename:
            filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = os.path.join(self.output_dir, filename)
        
        doc = SimpleDocTemplate(filepath, pagesize=A4)
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a2a3a'),
            alignment=1,  # Center
            spaceAfter=10
        )
        
        story = []
        
        # Title
        story.append(Paragraph(title, title_style))
        story.append(Paragraph(subtitle, styles['Normal']))
        story.append(Spacer(1, 20))
        
        # Sections
        for section in sections:
            story.append(Paragraph(section.get("title", ""), styles['Heading2']))
            content = section.get("content", {})
            
            if isinstance(content, dict):
                data = [[k, str(v)] for k, v in content.items()]
                t = Table(data, colWidths=[200, 200])
                t.setStyle(TableStyle([
                    ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, -1), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                ]))
                story.append(t)
            
            story.append(Spacer(1, 15))
        
        doc.build(story)
        return filepath
    
    def _generate_html_fallback(self, title: str, subtitle: str, sections: List, metadata: Dict, filename: str) -> str:
        """Generate HTML file if no PDF library available - NOTE: returns .html, not .pdf"""
        # Use .html extension for the fallback, not .pdf
        if not filename:
            filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        elif filename.endswith('.pdf'):
            # Convert .pdf to .html extension for the fallback
            filename = filename[:-4] + '.html'
        
        filepath = os.path.join(self.output_dir, filename)
        
        html = self._build_html(title, subtitle, sections, metadata)
        
        with open(filepath, 'w') as f:
            f.write(f"<!DOCTYPE html><html><head><style>{self._get_css()}</style></head><body>{html}</body></html>")
        
        # Return the actual HTML path (caller should convert to PDF externally)
        return filepath
    
    def _build_html(self, title: str, subtitle: str, sections: List, metadata: Dict) -> str:
        """Build HTML content for report"""
        html = f"""
        <div class="header">
            <h1>{title}</h1>
            <p class="subtitle">{subtitle}</p>
            <div class="divider"></div>
        </div>
        """
        
        for section in sections:
            html += f'<div class="section"><h2>{section.get("title", "")}</h2>'
            content = section.get("content", {})
            
            if isinstance(content, dict):
                html += '<table class="data-table">'
                for key, value in content.items():
                    formatted = f"{value:,.2f}" if isinstance(value, (int, float)) else str(value)
                    html += f'<tr><td class="label">{key}</td><td class="value">{formatted}</td></tr>'
                html += '</table>'
            elif isinstance(content, list):
                html += '<ul>'
                for item in content:
                    html += f'<li>{item}</li>'
                html += '</ul>'
            else:
                html += f'<p>{content}</p>'
            
            html += '</div>'
        
        # Methodology footer
        if metadata.get("methodology"):
            html += f'<div class="methodology"><h3>Methodology</h3><p>{metadata["methodology"]}</p></div>'
        
        # Timestamp footer
        html += f'<div class="footer">Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")} | Confidential</div>'
        
        return html
    
    def _get_css(self) -> str:
        """Get CSS styles for PDF/HTML"""
        return """
        @page { margin: 2cm; }
        body { font-family: 'Helvetica', sans-serif; color: #333; }
        .header { text-align: center; margin-bottom: 30px; }
        h1 { color: #1a2a3a; font-size: 24pt; margin-bottom: 5px; }
        .subtitle { color: #666; font-size: 12pt; }
        .divider { height: 2px; background: #cd7f32; margin: 20px 0; }
        .section { margin-bottom: 25px; }
        h2 { color: #cd7f32; font-size: 14pt; border-bottom: 1px solid #e0e0e0; padding-bottom: 5px; }
        .data-table { width: 100%; border-collapse: collapse; }
        .data-table td { padding: 8px; border-bottom: 1px solid #f0f0f0; }
        .label { font-weight: bold; width: 50%; }
        .value { text-align: right; }
        .methodology { background: #f5f5f5; padding: 15px; margin-top: 30px; font-size: 9pt; }
        .methodology h3 { margin-top: 0; color: #666; }
        .footer { text-align: center; color: #999; font-size: 8pt; margin-top: 40px; }
        """
```

### assets/autonomous-cfo/src/visualizers/whatsapp_cards.py

```python
"""
WhatsApp Card Generator - Dark theme 1080x1080 PNG cards
Theme: "Midnight Ledger"
"""
import os
from typing import Dict, Any, List, Optional
from datetime import datetime

# Script-relative output directory
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_SKILL_ROOT = os.path.normpath(os.path.join(_SCRIPT_DIR, "..", ".."))
DEFAULT_OUTPUT_DIR = os.path.join(_SKILL_ROOT, "output", "whatsapp_cards")


class WhatsAppCardGenerator:
    """Generates square cards optimized for WhatsApp display"""
    
    COLORS = {
        "background": "#0a0e1a",
        "card_bg": "#121828",
        "positive": "#cd7f32",
        "negative": "#c45c5c",
        "neutral": "#e8e8e8",
        "accent": "#d4af37",
        "text": "#e8e8e8",
        "text_dim": "#8892a8",
        "border": "#1e2844",
    }
    
    def __init__(self, output_dir: str = None):
        self.output_dir = output_dir or DEFAULT_OUTPUT_DIR
        os.makedirs(self.output_dir, exist_ok=True)
        self._pil_available = self._check_pil()
    
    def _check_pil(self) -> bool:
        try:
            from PIL import Image, ImageDraw, ImageFont
            return True
        except ImportError:
            return False
    
    def generate_kpi_card(
        self,
        title: str,
        value: str,
        change: Optional[Dict[str, Any]] = None,
        subtitle: Optional[str] = None,
        sparkline_data: Optional[List[float]] = None,
        filename: Optional[str] = None
    ) -> str:
        """Generate a single KPI card (1080x1080)"""
        
        if not self._pil_available:
            return self._generate_text_card(title, value, filename)
        
        from PIL import Image, ImageDraw, ImageFont
        
        # Create canvas
        size = 1080
        img = Image.new('RGB', (size, size), self.COLORS["background"])
        draw = ImageDraw.Draw(img)
        
        # Card background with rounded corners effect
        card_margin = 40
        card_box = (card_margin, card_margin, size - card_margin, size - card_margin)
        draw.rounded_rectangle(card_box, radius=30, fill=self.COLORS["card_bg"], 
                               outline=self.COLORS["border"], width=2)
        
        # Load fonts (fallback to default if custom not available)
        try:
            font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
            font_value = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 96)
            font_change = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 42)
            font_subtitle = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
        except:
            font_title = ImageFont.load_default()
            font_value = ImageFont.load_default()
            font_change = ImageFont.load_default()
            font_subtitle = ImageFont.load_default()
        
        # Title
        title_y = 80
        draw.text((size // 2, title_y), title, fill=self.COLORS["text_dim"], 
                  font=font_title, anchor="mt")
        
        # Main value
        value_y = size // 2 - 40
        draw.text((size // 2, value_y), value, fill=self.COLORS["positive"], 
                  font=font_value, anchor="mm")
        
        # Change indicator
        if change:
            change_y = value_y + 100
            direction = change.get("direction", "neutral")
            pct = change.get("percentage", 0)
            
            color = self.COLORS["positive"] if direction == "up" else (
                self.COLORS["negative"] if direction == "down" else self.COLORS["text_dim"]
            )
            arrow = "↑" if direction == "up" else ("↓" if direction == "down" else "→")
            change_text = f"{arrow} {abs(pct):.1f}%"
            
            draw.text((size // 2, change_y), change_text, fill=color, 
                      font=font_change, anchor="mt")
        
        # Subtitle
        if subtitle:
            sub_y = size - 120
            draw.text((size // 2, sub_y), subtitle, fill=self.COLORS["text_dim"], 
                      font=font_subtitle, anchor="mt")
        
        # Sparkline
        if sparkline_data and len(sparkline_data) > 1:
            self._draw_sparkline(draw, sparkline_data, size)
        
        # Footer with timestamp
        footer_y = size - 50
        timestamp = datetime.now().strftime("%d %b %Y")
        draw.text((size // 2, footer_y), f"Generated: {timestamp}", 
                  fill=self.COLORS["text_dim"], font=font_subtitle, anchor="mt")
        
        # Save
        if not filename:
            filename = f"kpi_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        filepath = os.path.join(self.output_dir, filename)
        img.save(filepath, "PNG", quality=95)
        
        return filepath
    
    def generate_comparison_card(
        self,
        title: str,
        items: List[Dict[str, Any]],
        filename: Optional[str] = None
    ) -> str:
        """Generate a comparison card with multiple items"""
        
        if not self._pil_available:
            return self._generate_text_card(title, str(items), filename)
        
        from PIL import Image, ImageDraw, ImageFont
        
        size = 1080
        img = Image.new('RGB', (size, size), self.COLORS["background"])
        draw = ImageDraw.Draw(img)
        
        # Card background
        card_margin = 40
        draw.rounded_rectangle(
            (card_margin, card_margin, size - card_margin, size - card_margin),
            radius=30, fill=self.COLORS["card_bg"], outline=self.COLORS["border"], width=2
        )
        
        # Fonts
        try:
            font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 42)
            font_label = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
            font_value = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
        except:
            font_title = font_label = font_value = ImageFont.load_default()
        
        # Title
        draw.text((size // 2, 100), title, fill=self.COLORS["text"], 
                  font=font_title, anchor="mt")
        
        # Items
        y_start = 200
        y_spacing = 180
        
        for i, item in enumerate(items[:4]):  # Max 4 items
            y = y_start + (i * y_spacing)
            
            # Label
            draw.text((100, y), item.get("label", ""), fill=self.COLORS["text_dim"], 
                      font=font_label, anchor="lt")
            
            # Value
            value = item.get("value", "N/A")
            color = item.get("color", self.COLORS["positive"])
            draw.text((size - 100, y + 40), value, fill=color, 
                      font=font_value, anchor="rt")
            
            # Separator line
            if i < len(items) - 1:
                draw.line([(100, y + 100), (size - 100, y + 100)], 
                         fill=self.COLORS["border"], width=1)
        
        # Footer
        footer_y = size - 50
        timestamp = datetime.now().strftime("%d %b %Y")
        draw.text((size // 2, footer_y), f"Generated: {timestamp}", 
                  fill=self.COLORS["text_dim"], font=font_label, anchor="mt")
        
        # Save
        if not filename:
            filename = f"comparison_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        filepath = os.path.join(self.output_dir, filename)
        img.save(filepath, "PNG", quality=95)
        
        return filepath
    
    def _draw_sparkline(self, draw, data: List[float], canvas_size: int):
        """Draw a mini sparkline at the bottom of card"""
        if len(data) < 2:
            return
        
        # Sparkline area
        margin = 100
        width = canvas_size - (2 * margin)
        height = 80
        y_base = canvas_size - 180
        
        # Normalize data
        min_val = min(data)
        max_val = max(data)
        range_val = max_val - min_val if max_val != min_val else 1
        
        # Draw line
        points = []
        for i, val in enumerate(data):
            x = margin + (i / (len(data) - 1)) * width
            y = y_base + height - ((val - min_val) / range_val) * height
            points.append((x, y))
        
        # Draw sparkline
        for i in range(len(points) - 1):
            draw.line([points[i], points[i + 1]], fill=self.COLORS["positive"], width=3)
    
    def _generate_text_card(self, title: str, content: str, filename: str) -> str:
        """Fallback text card if PIL unavailable"""
        if not filename:
            filename = f"card_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w') as f:
            f.write(f"=== {title} ===\n\n{content}\n\nGenerated: {datetime.now()}")
        
        return filepath
```

### assets/autonomous-cfo/tests/__init__.py

```python
# Tests for Odoo CFO skill
```

### assets/autonomous-cfo/tests/test_skill.py

```python
"""
Tests for Odoo CFO Skill
Run: ./venv/bin/python -m pytest tests/ -v
"""
import os
import sys
import json
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.logic.reporting_standards import (
    ReportingStandardDetector, 
    STANDARDS, 
    format_amount,
    format_date,
    get_statement_title
)
from src.logic.error_handler import CFOErrorHandler, CFOError, ValidationError
from src.visualizers.excel_export import ExcelExporter
from src.logic.forecasting import CashFlowForecaster


class TestReportingStandards:
    """Test automatic standard detection."""
    
    def test_standards_registry(self):
        """All expected standards exist."""
        expected = ["IFRS", "US_GAAP", "IND_AS", "UK_GAAP", "SOCPA", "EU_IFRS", "CAS", "JGAAP", "ASPE", "AASB"]
        for code in expected:
            assert code in STANDARDS, f"Missing standard: {code}"
    
    def test_format_amount_positive(self):
        """Format positive amounts."""
        standard = STANDARDS["IFRS"]
        result = format_amount(1234.56, standard, "AED")
        assert "AED" in result
        assert "1,234.56" in result or "1234.56" in result
    
    def test_format_amount_negative(self):
        """Format negative amounts with brackets (IFRS)."""
        standard = STANDARDS["IFRS"]
        result = format_amount(-1234.56, standard, "AED")
        assert "(" in result or "-" in result
    
    def test_format_date_dmy(self):
        """Format date in DMY format."""
        standard = STANDARDS["IFRS"]  # DMY
        result = format_date("2026-01-31", standard)
        assert "31" in result and "01" in result and "2026" in result
    
    def test_format_date_mdy(self):
        """Format date in MDY format (US)."""
        standard = STANDARDS["US_GAAP"]  # MDY
        result = format_date("2026-01-31", standard)
        assert "01" in result and "31" in result and "2026" in result
    
    def test_statement_titles(self):
        """Get correct statement titles per standard."""
        ifrs_title = get_statement_title("balance_sheet", STANDARDS["IFRS"])
        us_title = get_statement_title("balance_sheet", STANDARDS["US_GAAP"])
        
        assert "Financial Position" in ifrs_title
        assert "Balance Sheet" in us_title


class TestErrorHandler:
    """Test error handling."""
    
    def test_validation_error(self):
        """Validation errors have proper structure."""
        error = ValidationError("Invalid date", field="date_from", value="invalid")
        assert error.message == "Invalid date"
        assert error.field == "date_from"
        assert error.code == "VALIDATION_ERROR"
    
    def test_error_handler_date_validation(self):
        """Date validation works."""
        handler = CFOErrorHandler()
        
        # Valid date
        handler.validate_date("2026-01-31", "date_from")  # Should not raise
        
        # Invalid date
        with pytest.raises(ValidationError):
            handler.validate_date("invalid", "date_from")
    
    def test_error_handler_company_id(self):
        """Company ID validation works."""
        handler = CFOErrorHandler()
        
        # Valid
        handler.validate_company_id(1)  # Should not raise
        
        # Invalid
        with pytest.raises(ValidationError):
            handler.validate_company_id(-1)
        
        with pytest.raises(ValidationError):
            handler.validate_company_id("invalid")
    
    def test_error_handler_date_range(self):
        """Date range validation works."""
        handler = CFOErrorHandler()
        
        # Valid range
        handler.validate_date_range("2026-01-01", "2026-01-31")  # Should not raise
        
        # Invalid range (from > to)
        with pytest.raises(ValidationError):
            handler.validate_date_range("2026-01-31", "2026-01-01")


class TestExcelExporter:
    """Test Excel export functionality."""
    
    def test_export_balance_sheet(self):
        """Export balance sheet to Excel."""
        exporter = ExcelExporter()
        
        data = {
            "as_of_date": "2026-01-31",
            "company_name": "Test Company",
            "assets": {
                "non_current": {"Property": 100000, "Equipment": 50000},
                "current": {"Cash": 25000, "Receivables": 15000}
            },
            "liabilities": {
                "non_current": {"Loans": 80000},
                "current": {"Payables": 10000}
            },
            "equity": {
                "total": 100000
            }
        }
        
        output = exporter.export_balance_sheet(data)
        assert output is not None
        assert len(output) > 1000  # Should have content
    
    def test_export_profit_loss(self):
        """Export P&L to Excel."""
        exporter = ExcelExporter()
        
        data = {
            "period": "2026-01-01 to 2026-01-31",
            "company_name": "Test Company",
            "revenue": {"Sales": 100000},
            "expenses": {"Costs": 60000, "Admin": 10000},
            "totals": {
                "gross_profit": 40000,
                "net_profit": 30000
            }
        }
        
        output = exporter.export_profit_loss(data)
        assert output is not None
        assert len(output) > 1000


class TestForecasting:
    """Test AI forecasting."""
    
    def test_cash_flow_forecast(self):
        """Generate cash flow forecast."""
        forecaster = CashFlowForecaster()
        
        historical = [
            {"date": "2026-01-01", "cash_in": 10000, "cash_out": 8000},
            {"date": "2026-01-02", "cash_in": 12000, "cash_out": 9000},
            {"date": "2026-01-03", "cash_in": 11000, "cash_out": 8500},
            {"date": "2026-01-04", "cash_in": 13000, "cash_out": 9500},
            {"date": "2026-01-05", "cash_in": 10500, "cash_out": 8200},
        ]
        
        forecast = forecaster.forecast(historical, days_ahead=7)
        
        assert "predictions" in forecast
        assert len(forecast["predictions"]) == 7
        assert "confidence" in forecast
        assert "trend" in forecast
    
    def test_forecast_with_insufficient_data(self):
        """Handle insufficient data gracefully."""
        forecaster = CashFlowForecaster()
        
        # Only 1 data point
        historical = [{"date": "2026-01-01", "cash_in": 10000, "cash_out": 8000}]
        
        forecast = forecaster.forecast(historical, days_ahead=7)
        
        assert "error" in forecast or "predictions" in forecast


class TestIntegration:
    """Integration tests (require Odoo connection)."""
    
    @pytest.fixture
    def client(self):
        """Get Odoo client (skip if no connection)."""
        try:
            from src.connectors.odoo_client import OdooClient
            from src.runtime_env import load_env_file
            load_env_file(".env")
            client = OdooClient.from_env(rpc_backend="json2")
            client.authenticate()
            return client
        except Exception as e:
            pytest.skip(f"No Odoo connection: {e}")
    
    def test_connection(self, client):
        """Test Odoo connection."""
        version = client.get_server_version()
        assert version is not None
        assert len(version) > 0
    
    def test_standard_detection(self, client):
        """Test standard detection from company."""
        from src.reporters.financial_statements import FinancialStatementReporter
        
        reporter = FinancialStatementReporter(client)
        standard = reporter._detect_standard(1)  # Assuming company ID 1
        
        assert standard is not None
        assert standard.code in STANDARDS


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

### skill.json

```json
{
  "name": "odoo",
  "version": "2.0.0",
  "description": "Odoo RPC-based financial intelligence for accounting audits, VAT/cashflow analysis, inventory valuation, and compliant financial reporting. Read-only access to Odoo ERP.",
  "author": "ashrf",
  "license": "MIT",
  "primaryCredential": {
    "type": "environment",
    "description": "Odoo connection credentials (URL, database, username, password/API key)",
    "required": true,
    "fields": [
      "ODOO_URL",
      "ODOO_DB", 
      "ODOO_USER",
      "ODOO_PASSWORD"
    ]
  },
  "requiredEnvVars": [
    {
      "name": "ODOO_URL",
      "description": "Odoo instance URL (e.g., https://your-odoo.com)",
      "required": true,
      "secret": false,
      "example": "https://mycompany.odoo.com"
    },
    {
      "name": "ODOO_DB",
      "description": "Odoo database name",
      "required": true,
      "secret": false,
      "example": "mycompany_prod"
    },
    {
      "name": "ODOO_USER",
      "description": "Odoo username/email",
      "required": true,
      "secret": false,
      "example": "admin@mycompany.com"
    },
    {
      "name": "ODOO_PASSWORD",
      "description": "Odoo API key or password. For production, use an API key from Odoo Settings > Account Security.",
      "required": true,
      "secret": true,
      "sensitive": true,
      "example": "api_key_from_odoo_settings"
    }
  ],
  "optionalEnvVars": [
    {
      "name": "ODOO_RPC_BACKEND",
      "description": "RPC backend: xmlrpc (legacy, default) or json2 (Odoo 19+)",
      "default": "xmlrpc",
      "required": false
    }
  ],
  "install": {
    "type": "script",
    "description": "Local Python installation with venv and pip packages",
    "path": "assets/autonomous-cfo/install.sh",
    "requires": ["python3", "pip", "venv"],
    "packages": [
      "requests>=2.31.0",
      "matplotlib>=3.8.0",
      "pillow>=10.0.0",
      "fpdf2>=2.8.0",
      "openpyxl>=3.1.0"
    ],
    "manualInstall": "cd assets/autonomous-cfo && python3 -m venv venv && ./venv/bin/pip install -r requirements.txt"
  },
  "configFiles": [
    {
      "path": "assets/autonomous-cfo/.env",
      "description": "Odoo connection credentials (create from .env.example)",
      "required": true,
      "template": "assets/autonomous-cfo/.env.example",
      "sensitive": true
    },
    {
      "path": "assets/autonomous-cfo/config/settings.json",
      "description": "Report generation settings (anomalies, forecasting, notifications)",
      "required": false
    }
  ],
  "capabilities": {
    "networkAccess": true,
    "networkEndpoints": [
      "User-specified Odoo instance only (ODOO_URL)"
    ],
    "filesystemAccess": true,
    "filesystemPaths": [
      "assets/autonomous-cfo/output/",
      "assets/autonomous-cfo/config/",
      "assets/autonomous-cfo/.env"
    ],
    "externalApiCalls": true,
    "endpoints": [
      "Odoo XML-RPC: /xmlrpc/2/common, /xmlrpc/2/object",
      "Odoo JSON-RPC: /json/2/{model}/{method}"
    ]
  },
  "security": {
    "readOnly": true,
    "readOnlyEnforcement": "client-side",
    "serverSideEnforcementRecommended": true,
    "recommendedPractice": "Create a read-only Odoo user with minimal permissions for production use",
    "blockedMethods": ["create", "write", "unlink", "copy", "action_post", "action_confirm", "button_validate"],
    "allowedMethods": ["search", "search_read", "read", "search_count", "fields_get", "name_search", "context_get", "default_get"],
    "dataHandling": "Reads financial data from Odoo. Generates reports locally. No data exfiltration. No external endpoints beyond user-specified Odoo URL.",
    "credentialStorage": "Environment variables loaded from .env file (assets/autonomous-cfo/.env). Password/API key never logged or displayed.",
    "credentialTransmission": "API key transmitted as Bearer token for JSON-RPC (Odoo 19+ standard) or in request body for XML-RPC"
  },
  "modelInvocation": {
    "disabled": true,
    "reason": "This skill handles sensitive financial data and connects to external Odoo ERP systems. It MUST be explicitly invoked by the user and CANNOT be invoked autonomously by AI models.",
    "requiresUserInvocation": true
  },
  "always": false,
  "userInvocationRequired": true,
  "tags": ["odoo", "accounting", "finance", "erp", "reporting", "ifrs", "audit", "read-only"],
  "documentation": {
    "readme": "README.md",
    "skill": "SKILL.md",
    "security": "SECURITY.md"
  }
}
```

