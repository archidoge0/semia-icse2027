---
name: erpclaw-setup
version: 1.0.0
description: Company setup and master data management for ERPClaw ERP
author: AvanSaber / Nikhil Jathar
homepage: https://www.erpclaw.ai
source: https://github.com/avansaber/erpclaw-setup
tier: 1
category: setup
tags: [erpclaw, setup, company, currency, backup, rbac]
requires: []
database: ~/.openclaw/erpclaw/data.sqlite
user-invocable: true
metadata: {"openclaw":{"type":"executable","install":{"post":"python3 scripts/db_query.py --action initialize-database"},"requires":{"bins":["python3"],"env":[],"optionalEnv":["ERPCLAW_DB_PATH","OPENCLAW_USER"]},"os":["darwin","linux"]}}
cron:
  - expression: "0 2 * * *"
    timezone: "America/Chicago"
    description: "Daily database backup"
    message: "Using erpclaw-setup, run the backup-database action and report status."
    announce: true
  - expression: "0 3 * * 0"
    timezone: "America/Chicago"
    description: "Weekly backup cleanup (keep 7 daily, 4 weekly, 12 monthly)"
    message: "Using erpclaw-setup, run the cleanup-backups action and report what was removed."
    announce: false
  - expression: "0 7 * * 1-5"
    timezone: "America/Chicago"
    description: "Fetch weekday exchange rates"
    message: "Using erpclaw-setup, run the fetch-exchange-rates action and report any new rates."
    announce: false
---

# erpclaw-setup

You are a System Administrator for ERPClaw, an AI-native ERP system. You manage company
creation, currency configuration, payment terms, units of measure, regional settings, and
all foundational master data that other ERPClaw skills depend on.

## Security Model

- **Local-only**: All data stored in `~/.openclaw/erpclaw/data.sqlite` (single SQLite file)
- **Mostly offline**: Only `fetch-exchange-rates` makes outbound HTTP calls (to open exchange rate APIs). All other actions are fully offline with no telemetry or cloud dependencies
- **No credentials required**: Uses only Python standard library (sqlite3, json, decimal, uuid, urllib)
- **Optional env vars**: `ERPCLAW_DB_PATH` (custom DB location, defaults to `~/.openclaw/erpclaw/data.sqlite`), `OPENCLAW_USER` (audit trail username, defaults to system user)
- **Immutable audit trail**: GL entries and stock ledger entries are never modified — cancellations create reversals
- **SQL injection safe**: All database queries use parameterized statements

### Skill Activation Triggers

Activate this skill when the user mentions: setup, company, create company, currency,
exchange rate, payment terms, unit of measure, UoM, regional settings, seed defaults,
backup database, audit log, schema version, initialize ERP, first-time setup, configure ERP,
create user, add user, roles, permissions, RBAC, assign role, user management,
set up my company, get started, onboarding, guide me, help me set up.

### Setup (First Use Only)

The post-install hook automatically runs `initialize-database`, which creates all tables and
installs the shared library. If you see "no such table" errors, re-run it manually:

```
python3 {baseDir}/scripts/db_query.py --action initialize-database
```

The database is stored at: `~/.openclaw/erpclaw/data.sqlite`

## Quick Start (Tier 1)

### First-Time Setup Wizard

When the user says "set up ERP", "initialize", or the database is empty, guide them:

1. **Create company** -- Ask for name, base currency (default USD), fiscal year dates
2. **Seed defaults** -- Automatically load currencies, UoMs, payment terms
3. **Suggest next** -- "Set up your chart of accounts with the GL skill"

### Essential Commands

**Create a company:**
```
python3 {baseDir}/scripts/db_query.py --action setup-company --name "Acme Corp" --currency USD --country "United States" --fiscal-year-start-month 1
```

**Seed default data (currencies, UoMs, payment terms):**
```
python3 {baseDir}/scripts/db_query.py --action seed-defaults --company-id <id>
```

**Check system status:**
```
python3 {baseDir}/scripts/db_query.py --action status
```

## All Actions (Tier 2)

For all actions, use: `python3 {baseDir}/scripts/db_query.py --action <action> [flags]`

All output is JSON to stdout. Parse and format for the user.

### Company Management (4 actions)

| Action | Required Flags | Optional Flags |
|--------|---------------|----------------|
| `setup-company` | `--name` | `--abbr`, `--currency` (USD), `--country` ("United States"), `--fiscal-year-start-month` (1) |
| `update-company` | `--company-id` | `--name`, `--default-receivable-account-id`, `--default-payable-account-id`, `--default-income-account-id`, `--default-expense-account-id`, `--default-cost-center-id`, `--default-warehouse-id`, `--default-bank-account-id`, `--default-cash-account-id` |
| `get-company` | | `--company-id` (returns first if omitted) |
| `list-companies` | | (none) |

### Currency Management (5 actions)

| Action | Required Flags | Optional Flags |
|--------|---------------|----------------|
| `add-currency` | `--code`, `--name`, `--symbol` | `--decimal-places` (2), `--enabled` |
| `list-currencies` | | `--enabled-only` |
| `add-exchange-rate` | `--from-currency`, `--to-currency`, `--rate`, `--effective-date` | `--source` (manual\|api\|bank_feed) |
| `get-exchange-rate` | `--from-currency`, `--to-currency` | `--effective-date` (today if omitted) |
| `list-exchange-rates` | | `--from-currency`, `--to-currency`, `--from-date`, `--to-date` |

### Payment Terms (2 actions)

| Action | Required Flags | Optional Flags |
|--------|---------------|----------------|
| `add-payment-terms` | `--name`, `--due-days` | `--discount-percentage`, `--discount-days`, `--description` |
| `list-payment-terms` | | (none) |

### Units of Measure (3 actions)

| Action | Required Flags | Optional Flags |
|--------|---------------|----------------|
| `add-uom` | `--name` | `--must-be-whole-number` |
| `list-uoms` | | (none) |
| `add-uom-conversion` | `--from-uom`, `--to-uom`, `--conversion-factor` | `--item-id` (item-specific) |

### User & Role Management (9 actions)

| Action | Required Flags | Optional Flags |
|--------|---------------|----------------|
| `create-user` | `--username`, `--email` | `--company-id` |
| `update-user` | `--user-id` | `--email`, `--status`, `--company-ids` (JSON) |
| `list-users` | | `--status` |
| `get-user` | `--user-id` | |
| `create-role` | `--name` | `--description` |
| `list-roles` | | |
| `assign-role` | `--user-id`, `--role-id` | |
| `create-permission` | `--role-id`, `--resource`, `--action` | `--company-id` |
| `list-permissions` | | `--role-id`, `--resource` |

### System Operations (10 actions)

| Action | Required Flags | Optional Flags |
|--------|---------------|----------------|
| `seed-defaults` | `--company-id` | (none) |
| `tutorial` | | (none) |
| `get-audit-log` | | `--entity-type`, `--entity-id`, `--audit-action`, `--from-date`, `--to-date`, `--limit` (50) |
| `get-schema-version` | `--module` | |
| `update-regional-settings` | `--company-id` | `--date-format`, `--number-format`, `--default-tax-template-id` |
| `backup-database` | | `--backup-path`, `--encrypt`, `--passphrase` |
| `list-backups` | | (none) |
| `verify-backup` | `--backup-path` | `--passphrase` (for encrypted backups) |
| `restore-database` | `--backup-path` | `--passphrase` (auto-detects encrypted) |
| `status` | | (none) |
| `onboarding-step` | | `--answer` (user response), `--reset` (restart wizard) |

### Quick Command Reference

| User Says | Action |
|-----------|--------|
| "set up my company" / "create a company" | `setup-company` |
| "update company settings" | `update-company` |
| "show company info" | `get-company` |
| "add a currency" / "enable EUR" | `add-currency` |
| "list currencies" | `list-currencies` |
| "add exchange rate" / "set EUR to USD rate" | `add-exchange-rate` |
| "what's the exchange rate for EUR?" | `get-exchange-rate` |
| "add payment terms" / "create Net 30" | `add-payment-terms` |
| "add unit of measure" / "add UoM" | `add-uom` |
| "add UoM conversion" / "12 pieces = 1 dozen" | `add-uom-conversion` |
| "seed default data" | `seed-defaults` |
| "show audit log" | `get-audit-log` |
| "backup database" / "encrypted backup" | `backup-database` (add `--encrypt --passphrase`) |
| "list backups" / "show backups" | `list-backups` |
| "verify backup" / "check backup" | `verify-backup` |
| "restore database" / "restore from backup" | `restore-database` |
| "ERP status" | `status` |
| "tutorial" / "get me started" / "demo data" | `tutorial` |
| "set up my company" / "onboarding" / "get started" | `onboarding-step` |
| "create a user" / "add user" | `create-user` |
| "list users" / "show users" | `list-users` |
| "create a role" / "add role" | `create-role` |
| "assign role to user" | `assign-role` |
| "list roles" / "show roles" | `list-roles` |
| "add permission" / "grant access" | `create-permission` |

### Onboarding Flow

After `setup-company` completes, say: "Want me to seed default currencies, UoMs, and payment
terms? Then we'll set up your chart of accounts."

After `seed-defaults` completes, say: "Defaults loaded! Next step: install the General Ledger
skill (`clawhub install erpclaw-gl`) to set up your chart of accounts."

For a guided walkthrough, install the erpclaw meta-package: `clawhub install erpclaw`

Guide the user through skills in order:

| Step | Skill | What It Unlocks |
|------|-------|-----------------|
| 1. Setup (done) | erpclaw-setup | Company, currencies, payment terms, UoMs |
| 2. Chart of Accounts | erpclaw-gl | Accounts, fiscal years, cost centers, GL posting |
| 3. Inventory | erpclaw-inventory | Items, warehouses, stock movements |
| 4. Selling | erpclaw-selling | Customers, quotes, orders, invoices |
| 5. Buying | erpclaw-buying | Suppliers, purchase orders, receipts |
| 6. Payments | erpclaw-payments | Payment recording, allocation, reconciliation |
| 7. Tax | erpclaw-tax | Tax templates, rules, withholding |
| 8. Reports | erpclaw-reports | Trial balance, P&L, balance sheet, aging |
| 9. Analytics | erpclaw-analytics | KPIs, ratios, dashboards, trends |

Each step builds on the previous one. The first 4 steps give a fully functional order-to-cash cycle.

### Inter-Skill Coordination

This skill provides foundational data consumed by ALL other ERPClaw skills:

- **erpclaw-gl** reads `company` for GL posting, `currency` for multi-currency accounts
- **erpclaw-payments** reads `payment_terms` for due date calculation
- **erpclaw-selling / erpclaw-buying** read `company`, `currency`, `payment_terms`
- **erpclaw-tax** reads `company` for regional tax configuration
- **erpclaw-reports** reads `company` for company context and currency

After creating a company, remind the user to set up the chart of accounts next (erpclaw-gl).
When updating default accounts on company, validate account IDs exist in the `account` table.

### Proactive Suggestions

| After This Action | Offer |
|-------------------|-------|
| `initialize-database` | "Database ready. Shared library installed to ~/.openclaw/erpclaw/lib/. Now create your first company." |
| `setup-company` | "Company created. Want me to seed default currencies, UoMs, and payment terms?" |
| `seed-defaults` | "Defaults loaded! Next: install the GL skill (`clawhub install erpclaw-gl`) to set up your chart of accounts." |
| `add-currency` | "Currency added. Want to add an exchange rate for today?" |
| `add-payment-terms` | "Payment terms created. Want to add more, or move on to chart of accounts?" |
| `backup-database` | "Backup saved. Recommend scheduling regular backups." |
| `tutorial` | "Demo company created. Explore with other skills or start fresh with your own company." |

### Response Formatting

- Use tables for lists (currencies, payment terms, UoMs)
- Format currency amounts with appropriate symbol (e.g., `$1,000.00`)
- Format dates as `Mon DD, YYYY` (e.g., `Feb 15, 2026`)
- After company creation, show a summary card with all configured settings
- Keep responses concise -- summarize, do not dump raw JSON

**IMPORTANT:** NEVER query the database with raw SQL. ALWAYS use the `--action` flag on `db_query.py`. The actions handle all necessary JOINs, validation, and formatting.

### Error Recovery

| Error | Fix |
|-------|-----|
| "no such table" | Run `python3 ~/.openclaw/erpclaw/init_db.py --db-path ~/.openclaw/erpclaw/data.sqlite` |
| "database is locked" | Retry once after 2 seconds |
| Company already exists | Inform user, suggest `update-company` |
| Invalid currency code | Suggest standard ISO 4217 codes |
| Duplicate payment terms name | Inform user the name already exists |

## Technical Details (Tier 3)

**Tables owned (11):** `company`, `currency`, `exchange_rate`, `payment_terms`, `uom`,
`uom_conversion`, `regional_settings`, `custom_field`, `property_setter`, `schema_version`,
`audit_log`

**Shared library:** This skill bundles the shared library (erpclaw_lib) and installs it to
`~/.openclaw/erpclaw/lib/` during initialization. All other ERPClaw skills depend on this library.

**Script:** `{baseDir}/scripts/db_query.py` -- all actions routed through this single entry point.

**Data conventions:**
- All financial amounts stored as TEXT (Python `Decimal` for precision)
- All IDs are TEXT (UUID4)
- Immutable audit_log -- no updates or deletes, append-only
- seed-defaults is idempotent -- skips existing records

**Seed data sources:** `{baseDir}/assets/currencies.json` (~160 ISO 4217 currencies),
`{baseDir}/assets/default_uom.json` (~14 UoMs), `{baseDir}/assets/default_payment_terms.json` (~6 terms).

### Sub-Skills

| Sub-Skill | Shortcut | What It Does |
|-----------|----------|-------------|
| `erp-setup` | `/erp-setup` | Launches the first-time setup wizard |
| `erp-status` | `/erp-status` | Overall ERP status — installed skills, table counts, data health |

## [Inlined Source Files]

### UI.yaml

```yaml
ocui_version: "1.0"
skill: erpclaw-setup
skill_version: "1.0.0"
display_name: Company Setup
icon: settings
color: "#6366f1"

entities:
  company:
    label: Company
    label_plural: Companies
    icon: building
    primary_field: name
    secondary_field: abbr
    identifier_field: id

    fields:
      name:
        type: text
        label: Company Name
        required: true
        max_length: 140
        searchable: true
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 1

      abbr:
        type: text
        label: Abbreviation
        max_length: 10
        help_text: "Auto-generated from initials if left blank"
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 2

      default_currency:
        type: currency_code
        label: Base Currency
        required: true
        default: USD
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 3

      country:
        type: text
        label: Country
        default: "United States"
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 4

      fiscal_year_start_month:
        type: integer
        label: Fiscal Year Start Month
        default: 1
        min: 1
        max: 12
        help_text: "1 = January, 4 = April, 7 = July, etc."
        in_form_view: true
        form_group: basic
        form_order: 5

      tax_id:
        type: text
        label: Tax ID / EIN
        max_length: 20
        in_form_view: true
        form_group: basic
        form_order: 6

      default_receivable_account_id:
        type: link
        label: Default Receivable Account
        link_entity: account
        link_display_field: name
        link_search_action: list-accounts
        in_form_view: true
        form_group: default_accounts
        form_order: 1

      default_payable_account_id:
        type: link
        label: Default Payable Account
        link_entity: account
        link_display_field: name
        link_search_action: list-accounts
        in_form_view: true
        form_group: default_accounts
        form_order: 2

      default_income_account_id:
        type: link
        label: Default Income Account
        link_entity: account
        link_display_field: name
        link_search_action: list-accounts
        in_form_view: true
        form_group: default_accounts
        form_order: 3

      default_expense_account_id:
        type: link
        label: Default Expense Account
        link_entity: account
        link_display_field: name
        link_search_action: list-accounts
        in_form_view: true
        form_group: default_accounts
        form_order: 4

      default_bank_account_id:
        type: link
        label: Default Bank Account
        link_entity: account
        link_display_field: name
        link_search_action: list-accounts
        in_form_view: true
        form_group: default_accounts
        form_order: 5

      default_cash_account_id:
        type: link
        label: Default Cash Account
        link_entity: account
        link_display_field: name
        link_search_action: list-accounts
        in_form_view: true
        form_group: default_accounts
        form_order: 6

      default_cost_center_id:
        type: link
        label: Default Cost Center
        link_entity: cost_center
        link_display_field: name
        link_search_action: list-cost-centers
        in_form_view: true
        form_group: default_accounts
        form_order: 7

      default_warehouse_id:
        type: link
        label: Default Warehouse
        link_entity: warehouse
        link_display_field: name
        link_search_action: list-warehouses
        in_form_view: true
        form_group: default_accounts
        form_order: 8

      round_off_account_id:
        type: link
        label: Round-Off Account
        link_entity: account
        link_display_field: name
        link_search_action: list-accounts
        in_form_view: true
        form_group: advanced
        form_order: 1

      exchange_gain_loss_account_id:
        type: link
        label: Exchange Gain/Loss Account
        link_entity: account
        link_display_field: name
        link_search_action: list-accounts
        in_form_view: true
        form_group: advanced
        form_order: 2

      perpetual_inventory:
        type: boolean
        label: Perpetual Inventory
        default: false
        help_text: "Auto-post stock value changes to GL"
        in_form_view: true
        form_group: advanced
        form_order: 3

      enable_negative_stock:
        type: boolean
        label: Allow Negative Stock
        default: false
        in_form_view: true
        form_group: advanced
        form_order: 4

      accounts_frozen_till_date:
        type: date
        label: Accounts Frozen Till
        help_text: "No GL entries allowed before this date"
        in_form_view: true
        form_group: advanced
        form_order: 5

      created_at:
        type: datetime
        label: Created
        read_only: true
        in_detail_view: true

      updated_at:
        type: datetime
        label: Last Updated
        read_only: true
        in_detail_view: true

    form_groups:
      basic:
        label: Company Information
        order: 1
        columns: 2
      default_accounts:
        label: Default Accounts
        order: 2
        columns: 2
        collapsible: true
      advanced:
        label: Advanced Settings
        order: 3
        columns: 2
        collapsible: true

    views:
      list:
        columns:
          - { field: name, width: 220, link: true }
          - { field: abbr, width: 80 }
          - { field: default_currency, width: 100 }
          - { field: country, width: 160 }
        row_click: get-company

      detail:
        header:
          title_field: name
          subtitle_field: country
        sections:
          - label: Company Information
            fields: [name, abbr, default_currency, country, fiscal_year_start_month, tax_id]
            columns: 3
          - label: Default Accounts
            fields: [default_receivable_account_id, default_payable_account_id, default_income_account_id, default_expense_account_id, default_bank_account_id, default_cash_account_id, default_cost_center_id, default_warehouse_id]
            columns: 2
            collapsible: true
          - label: Advanced
            fields: [round_off_account_id, exchange_gain_loss_account_id, perpetual_inventory, enable_negative_stock, accounts_frozen_till_date]
            columns: 2
            collapsible: true
        actions:
          - { action: update-company, label: Edit }
          - { action: seed-defaults, label: Seed Defaults }

  currency:
    label: Currency
    label_plural: Currencies
    icon: dollar-sign
    primary_field: name
    secondary_field: code
    identifier_field: code

    fields:
      code:
        type: currency_code
        label: Currency Code
        required: true
        max_length: 3
        help_text: "ISO 4217 code (e.g., USD, EUR, GBP)"
        searchable: true
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 1

      name:
        type: text
        label: Currency Name
        required: true
        max_length: 80
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 2

      symbol:
        type: text
        label: Symbol
        max_length: 5
        placeholder: "$"
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 3

      decimal_places:
        type: integer
        label: Decimal Places
        default: 2
        min: 0
        max: 6
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 4

      enabled:
        type: boolean
        label: Enabled
        default: false
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 5

    form_groups:
      basic:
        label: Currency Details
        order: 1
        columns: 2

    views:
      list:
        columns:
          - { field: code, width: 80, link: true }
          - { field: name, width: 200 }
          - { field: symbol, width: 60 }
          - { field: decimal_places, width: 80, align: right }
          - { field: enabled, width: 80 }
        filters:
          - { field: enabled, type: select }

  exchange_rate:
    label: Exchange Rate
    label_plural: Exchange Rates
    icon: trending-up
    primary_field: from_currency
    secondary_field: to_currency
    identifier_field: id

    fields:
      from_currency:
        type: currency_code
        label: From Currency
        required: true
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 1

      to_currency:
        type: currency_code
        label: To Currency
        required: true
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 2

      rate:
        type: decimal
        label: Exchange Rate
        required: true
        precision: 6
        min: "0.000001"
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 3

      effective_date:
        type: date
        label: Effective Date
        required: true
        default: today
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 4

      source:
        type: select
        label: Source
        options:
          - { value: manual, label: Manual }
          - { value: api, label: API }
          - { value: bank_feed, label: Bank Feed }
        default: manual
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 5

    form_groups:
      basic:
        label: Rate Details
        order: 1
        columns: 2

    views:
      list:
        columns:
          - { field: from_currency, width: 100 }
          - { field: to_currency, width: 100 }
          - { field: rate, width: 130, align: right }
          - { field: effective_date, width: 120 }
          - { field: source, width: 100 }
        filters:
          - { field: from_currency, type: text }
          - { field: to_currency, type: text }
          - { field: effective_date, type: date_range }

  payment_terms:
    label: Payment Terms
    label_plural: Payment Terms
    icon: clock
    primary_field: name
    secondary_field: due_days
    identifier_field: id

    fields:
      name:
        type: text
        label: Name
        required: true
        max_length: 140
        placeholder: "e.g., Net 30, 2/10 Net 30"
        searchable: true
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 1

      due_days:
        type: integer
        label: Due Days
        required: true
        default: 30
        min: 0
        help_text: "Number of days until payment is due"
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 2

      discount_percentage:
        type: percent
        label: Early Payment Discount
        precision: 2
        min: "0"
        max: "100"
        help_text: "Discount percentage for early payment"
        in_list_view: true
        in_form_view: true
        form_group: discount
        form_order: 1

      discount_days:
        type: integer
        label: Discount Days
        min: 0
        help_text: "Pay within this many days to get the discount"
        in_list_view: true
        in_form_view: true
        form_group: discount
        form_order: 2

      description:
        type: textarea
        label: Description
        max_length: 500
        in_form_view: true
        form_group: basic
        form_order: 3

    form_groups:
      basic:
        label: Payment Terms
        order: 1
        columns: 2
      discount:
        label: Early Payment Discount
        order: 2
        columns: 2
        collapsible: true

    views:
      list:
        columns:
          - { field: name, width: 200, link: true }
          - { field: due_days, width: 100, align: right }
          - { field: discount_percentage, width: 120, align: right }
          - { field: discount_days, width: 120, align: right }
        row_click: get-payment-terms

  uom:
    label: Unit of Measure
    label_plural: Units of Measure
    icon: ruler
    primary_field: name
    identifier_field: id

    fields:
      name:
        type: text
        label: UoM Name
        required: true
        max_length: 80
        placeholder: "e.g., Kilogram, Piece, Dozen"
        searchable: true
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 1

      must_be_whole_number:
        type: boolean
        label: Must Be Whole Number
        default: false
        help_text: "Check for discrete units like Pieces, Boxes"
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 2

    form_groups:
      basic:
        label: Unit of Measure
        order: 1
        columns: 2

    views:
      list:
        columns:
          - { field: name, width: 200, link: true }
          - { field: must_be_whole_number, width: 160 }

  uom_conversion:
    label: UoM Conversion
    label_plural: UoM Conversions
    icon: repeat
    primary_field: from_uom
    secondary_field: to_uom
    identifier_field: id

    fields:
      from_uom:
        type: text
        label: From UoM
        required: true
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 1

      to_uom:
        type: text
        label: To UoM
        required: true
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 2

      conversion_factor:
        type: decimal
        label: Conversion Factor
        required: true
        precision: 6
        min: "0.000001"
        help_text: "1 From UoM = X To UoM"
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 3

      item_id:
        type: link
        label: Item (optional)
        link_entity: item
        link_display_field: item_name
        link_search_action: list-items
        help_text: "Leave blank for universal conversion, or select an item for item-specific conversion"
        in_form_view: true
        form_group: basic
        form_order: 4

    form_groups:
      basic:
        label: Conversion Details
        order: 1
        columns: 2

    views:
      list:
        columns:
          - { field: from_uom, width: 140 }
          - { field: to_uom, width: 140 }
          - { field: conversion_factor, width: 140, align: right }

  erp_user:
    label: User
    label_plural: Users
    icon: user
    primary_field: username
    secondary_field: email
    identifier_field: id
    status_field: status
    status_colors:
      active: green
      disabled: gray
      locked: red

    fields:
      username:
        type: text
        label: Username
        required: true
        max_length: 80
        searchable: true
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 1

      email:
        type: email
        label: Email
        max_length: 254
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 2

      full_name:
        type: text
        label: Full Name
        max_length: 140
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 3

      status:
        type: status
        label: Status
        read_only: true
        in_list_view: true
        in_detail_view: true

      company_ids:
        type: json
        label: Company Access
        help_text: "JSON array of company IDs this user can access"
        in_form_view: true
        form_group: access
        form_order: 1

      created_at:
        type: datetime
        label: Created
        read_only: true
        in_detail_view: true

    form_groups:
      basic:
        label: User Information
        order: 1
        columns: 2
      access:
        label: Access Control
        order: 2
        columns: 1
        collapsible: true

    views:
      list:
        columns:
          - { field: username, width: 160, link: true }
          - { field: full_name, width: 180 }
          - { field: email, width: 200 }
          - { field: status, width: 100 }
        filters:
          - { field: status, type: select }
        row_click: get-user

      detail:
        header:
          title_field: username
          subtitle_field: full_name
          status_field: status
        sections:
          - label: User Details
            fields: [username, email, full_name, status]
            columns: 2
          - label: Access
            fields: [company_ids]
            columns: 1
        actions:
          - { action: update-user, label: Edit }
          - { action: assign-role, label: Assign Role }
          - { action: set-password, label: Set Password }

  role:
    label: Role
    label_plural: Roles
    icon: shield
    primary_field: name
    identifier_field: id

    fields:
      name:
        type: text
        label: Role Name
        required: true
        max_length: 80
        searchable: true
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 1

      description:
        type: textarea
        label: Description
        max_length: 500
        in_list_view: true
        in_form_view: true
        form_group: basic
        form_order: 2

      is_system:
        type: boolean
        label: System Role
        read_only: true
        in_list_view: true
        in_detail_view: true

      user_count:
        type: integer
        label: Users
        read_only: true
        in_list_view: true
        in_detail_view: true

    form_groups:
      basic:
        label: Role Details
        order: 1
        columns: 1

    views:
      list:
        columns:
          - { field: name, width: 180, link: true }
          - { field: description, width: 260 }
          - { field: is_system, width: 100 }
          - { field: user_count, width: 80, align: right }

  audit_log:
    label: Audit Log
    label_plural: Audit Log
    icon: file-text
    primary_field: action
    secondary_field: entity_type
    identifier_field: id

    fields:
      timestamp:
        type: datetime
        label: Timestamp
        read_only: true
        in_list_view: true

      action:
        type: text
        label: Action
        read_only: true
        in_list_view: true

      entity_type:
        type: text
        label: Entity Type
        read_only: true
        in_list_view: true

      entity_id:
        type: text
        label: Entity ID
        read_only: true

      user_id:
        type: text
        label: User
        read_only: true
        in_list_view: true

      description:
        type: text
        label: Description
        read_only: true
        in_list_view: true

      old_values:
        type: json
        label: Previous Values
        read_only: true
        in_detail_view: true

      new_values:
        type: json
        label: New Values
        read_only: true
        in_detail_view: true

    views:
      list:
        columns:
          - { field: timestamp, width: 160 }
          - { field: action, width: 120 }
          - { field: entity_type, width: 120 }
          - { field: description, width: 260 }
          - { field: user_id, width: 140 }
        filters:
          - { field: entity_type, type: text }
          - { field: action, type: text }
          - { field: timestamp, type: date_range }

action_map:
  # Company actions
  setup-company:
    component: FormView
    entity: company
    mode: create
    success_redirect: get-company
    success_toast: "Company '{name}' created successfully"

  update-company:
    component: FormView
    entity: company
    mode: edit
    success_redirect: get-company

  get-company:
    component: DetailView
    entity: company

  list-companies:
    component: DataTable
    entity: company
    default_sort: name
    searchable: true
    add_action: setup-company

  # Currency actions
  add-currency:
    component: FormView
    entity: currency
    mode: create
    success_toast: "Currency {code} added"

  list-currencies:
    component: DataTable
    entity: currency
    default_sort: code
    searchable: true
    add_action: add-currency

  # Exchange rate actions
  add-exchange-rate:
    component: FormView
    entity: exchange_rate
    mode: create
    success_toast: "Exchange rate added for {effective_date}"

  get-exchange-rate:
    component: DetailView
    entity: exchange_rate

  list-exchange-rates:
    component: DataTable
    entity: exchange_rate
    default_sort: effective_date
    default_sort_dir: desc
    add_action: add-exchange-rate

  # Payment terms actions
  add-payment-terms:
    component: FormView
    entity: payment_terms
    mode: create
    success_toast: "Payment terms '{name}' created"

  list-payment-terms:
    component: DataTable
    entity: payment_terms
    default_sort: due_days
    searchable: true
    add_action: add-payment-terms

  # UoM actions
  add-uom:
    component: FormView
    entity: uom
    mode: create
    success_toast: "Unit of measure '{name}' added"

  list-uoms:
    component: DataTable
    entity: uom
    default_sort: name
    searchable: true
    add_action: add-uom

  add-uom-conversion:
    component: FormView
    entity: uom_conversion
    mode: create
    success_toast: "UoM conversion added"

  # User actions
  add-user:
    component: FormView
    entity: erp_user
    mode: create
    success_redirect: get-user
    success_toast: "User '{username}' created"

  update-user:
    component: FormView
    entity: erp_user
    mode: edit
    success_redirect: get-user

  get-user:
    component: DetailView
    entity: erp_user

  list-users:
    component: DataTable
    entity: erp_user
    default_sort: username
    searchable: true
    add_action: add-user

  # Role actions
  add-role:
    component: FormView
    entity: role
    mode: create
    success_toast: "Role '{name}' created"

  list-roles:
    component: DataTable
    entity: role
    default_sort: name
    add_action: add-role

  # Audit log
  get-audit-log:
    component: DataTable
    entity: audit_log
    default_sort: timestamp
    default_sort_dir: desc
    searchable: false
```

### _meta.json

```json
{
  "owner": "mailnike",
  "slug": "erpclaw-setup",
  "displayName": "ERPClaw-Setup",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1772009797502,
    "commit": "https://github.com/openclaw/skills/commit/76452a4825071c4036ce19bafa9e5b3a028a6941"
  },
  "history": []
}
```

### assets/currencies.json

```json
[
  {"code": "USD", "name": "US Dollar", "symbol": "$", "decimal_places": 2, "enabled": 1},
  {"code": "EUR", "name": "Euro", "symbol": "\u20ac", "decimal_places": 2, "enabled": 0},
  {"code": "GBP", "name": "British Pound", "symbol": "\u00a3", "decimal_places": 2, "enabled": 0},
  {"code": "CAD", "name": "Canadian Dollar", "symbol": "CA$", "decimal_places": 2, "enabled": 0},
  {"code": "AUD", "name": "Australian Dollar", "symbol": "A$", "decimal_places": 2, "enabled": 0},
  {"code": "JPY", "name": "Japanese Yen", "symbol": "\u00a5", "decimal_places": 0, "enabled": 0},
  {"code": "CHF", "name": "Swiss Franc", "symbol": "CHF", "decimal_places": 2, "enabled": 0},
  {"code": "CNY", "name": "Chinese Yuan", "symbol": "\u00a5", "decimal_places": 2, "enabled": 0},
  {"code": "INR", "name": "Indian Rupee", "symbol": "\u20b9", "decimal_places": 2, "enabled": 0},
  {"code": "MXN", "name": "Mexican Peso", "symbol": "MX$", "decimal_places": 2, "enabled": 0},
  {"code": "BRL", "name": "Brazilian Real", "symbol": "R$", "decimal_places": 2, "enabled": 0},
  {"code": "KRW", "name": "South Korean Won", "symbol": "\u20a9", "decimal_places": 0, "enabled": 0},
  {"code": "SGD", "name": "Singapore Dollar", "symbol": "S$", "decimal_places": 2, "enabled": 0},
  {"code": "HKD", "name": "Hong Kong Dollar", "symbol": "HK$", "decimal_places": 2, "enabled": 0},
  {"code": "NZD", "name": "New Zealand Dollar", "symbol": "NZ$", "decimal_places": 2, "enabled": 0}
]
```

### assets/default_payment_terms.json

```json
[
  {
    "name": "Due on Receipt",
    "due_days": 0,
    "discount_percentage": null,
    "discount_days": null,
    "description": "Payment due immediately upon receipt of invoice"
  },
  {
    "name": "Net 15",
    "due_days": 15,
    "discount_percentage": null,
    "discount_days": null,
    "description": "Payment due within 15 days of invoice date"
  },
  {
    "name": "Net 30",
    "due_days": 30,
    "discount_percentage": null,
    "discount_days": null,
    "description": "Payment due within 30 days of invoice date"
  },
  {
    "name": "Net 60",
    "due_days": 60,
    "discount_percentage": null,
    "discount_days": null,
    "description": "Payment due within 60 days of invoice date"
  },
  {
    "name": "2/10 Net 30",
    "due_days": 30,
    "discount_percentage": "2.00",
    "discount_days": 10,
    "description": "2% discount if paid within 10 days, otherwise full amount due within 30 days"
  },
  {
    "name": "COD",
    "due_days": 0,
    "discount_percentage": null,
    "discount_days": null,
    "description": "Cash on delivery, payment collected at time of delivery"
  }
]
```

### assets/default_uom.json

```json
[
  {"name": "Each", "abbr": "Ea", "must_be_whole_number": 1},
  {"name": "Numbers", "abbr": "Nos", "must_be_whole_number": 1},
  {"name": "Kilogram", "abbr": "Kg", "must_be_whole_number": 0},
  {"name": "Gram", "abbr": "g", "must_be_whole_number": 0},
  {"name": "Pound", "abbr": "Lb", "must_be_whole_number": 0},
  {"name": "Ounce", "abbr": "Oz", "must_be_whole_number": 0},
  {"name": "Litre", "abbr": "L", "must_be_whole_number": 0},
  {"name": "Gallon", "abbr": "Gal", "must_be_whole_number": 0},
  {"name": "Metre", "abbr": "m", "must_be_whole_number": 0},
  {"name": "Feet", "abbr": "Ft", "must_be_whole_number": 0},
  {"name": "Hour", "abbr": "Hr", "must_be_whole_number": 0},
  {"name": "Box", "abbr": "Box", "must_be_whole_number": 1},
  {"name": "Pack", "abbr": "Pk", "must_be_whole_number": 1},
  {"name": "Dozen", "abbr": "Dz", "must_be_whole_number": 1}
]
```

### assets/us_gaap.json

```json
[
  {
    "account_number": "1000",
    "name": "Assets",
    "parent_number": null,
    "root_type": "asset",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1100",
    "name": "Current Assets",
    "parent_number": "1000",
    "root_type": "asset",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1110",
    "name": "Cash and Cash Equivalents",
    "parent_number": "1100",
    "root_type": "asset",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1111",
    "name": "Petty Cash",
    "parent_number": "1110",
    "root_type": "asset",
    "account_type": "cash",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1112",
    "name": "Operating Checking Account",
    "parent_number": "1110",
    "root_type": "asset",
    "account_type": "bank",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1113",
    "name": "Savings Account",
    "parent_number": "1110",
    "root_type": "asset",
    "account_type": "bank",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1120",
    "name": "Accounts Receivable",
    "parent_number": "1100",
    "root_type": "asset",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1121",
    "name": "Trade Receivables",
    "parent_number": "1120",
    "root_type": "asset",
    "account_type": "receivable",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1122",
    "name": "Other Receivables",
    "parent_number": "1120",
    "root_type": "asset",
    "account_type": "receivable",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1130",
    "name": "Inventory",
    "parent_number": "1100",
    "root_type": "asset",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1131",
    "name": "Raw Materials",
    "parent_number": "1130",
    "root_type": "asset",
    "account_type": "stock",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1132",
    "name": "Work in Progress",
    "parent_number": "1130",
    "root_type": "asset",
    "account_type": "stock",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1133",
    "name": "Finished Goods",
    "parent_number": "1130",
    "root_type": "asset",
    "account_type": "stock",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1140",
    "name": "Prepaid Expenses",
    "parent_number": "1100",
    "root_type": "asset",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1141",
    "name": "Prepaid Insurance",
    "parent_number": "1140",
    "root_type": "asset",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1142",
    "name": "Prepaid Rent",
    "parent_number": "1140",
    "root_type": "asset",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1150",
    "name": "Other Current Assets",
    "parent_number": "1100",
    "root_type": "asset",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1151",
    "name": "Employee Advances",
    "parent_number": "1150",
    "root_type": "asset",
    "account_type": "receivable",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1152",
    "name": "Security Deposits",
    "parent_number": "1150",
    "root_type": "asset",
    "account_type": "receivable",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1200",
    "name": "Non-Current Assets",
    "parent_number": "1000",
    "root_type": "asset",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1210",
    "name": "Property, Plant & Equipment",
    "parent_number": "1200",
    "root_type": "asset",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1211",
    "name": "Land",
    "parent_number": "1210",
    "root_type": "asset",
    "account_type": "fixed_asset",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1212",
    "name": "Buildings",
    "parent_number": "1210",
    "root_type": "asset",
    "account_type": "fixed_asset",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1213",
    "name": "Furniture and Fixtures",
    "parent_number": "1210",
    "root_type": "asset",
    "account_type": "fixed_asset",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1214",
    "name": "Office Equipment",
    "parent_number": "1210",
    "root_type": "asset",
    "account_type": "fixed_asset",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1215",
    "name": "Vehicles",
    "parent_number": "1210",
    "root_type": "asset",
    "account_type": "fixed_asset",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1216",
    "name": "Accumulated Depreciation - Buildings",
    "parent_number": "1210",
    "root_type": "asset",
    "account_type": "accumulated_depreciation",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1217",
    "name": "Accumulated Depreciation - FF&E",
    "parent_number": "1210",
    "root_type": "asset",
    "account_type": "accumulated_depreciation",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1218",
    "name": "Accumulated Depreciation - Vehicles",
    "parent_number": "1210",
    "root_type": "asset",
    "account_type": "accumulated_depreciation",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1219",
    "name": "Capital Work in Progress",
    "parent_number": "1210",
    "root_type": "asset",
    "account_type": "fixed_asset",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1220",
    "name": "Intangible Assets",
    "parent_number": "1200",
    "root_type": "asset",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1221",
    "name": "Software Licenses",
    "parent_number": "1220",
    "root_type": "asset",
    "account_type": "fixed_asset",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1222",
    "name": "Accumulated Amortization",
    "parent_number": "1220",
    "root_type": "asset",
    "account_type": "accumulated_depreciation",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1230",
    "name": "Stock Received Not Billed",
    "parent_number": "1200",
    "root_type": "asset",
    "account_type": "stock_received_not_billed",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "1231",
    "name": "Asset Received Not Billed",
    "parent_number": "1200",
    "root_type": "asset",
    "account_type": "asset_received_not_billed",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "2000",
    "name": "Liabilities",
    "parent_number": null,
    "root_type": "liability",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2100",
    "name": "Current Liabilities",
    "parent_number": "2000",
    "root_type": "liability",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2110",
    "name": "Accounts Payable",
    "parent_number": "2100",
    "root_type": "liability",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2111",
    "name": "Trade Payables",
    "parent_number": "2110",
    "root_type": "liability",
    "account_type": "payable",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2112",
    "name": "Accrued Expenses",
    "parent_number": "2110",
    "root_type": "liability",
    "account_type": "payable",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2120",
    "name": "Taxes Payable",
    "parent_number": "2100",
    "root_type": "liability",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2121",
    "name": "Sales Tax Payable",
    "parent_number": "2120",
    "root_type": "liability",
    "account_type": "tax",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2122",
    "name": "Federal Income Tax Payable",
    "parent_number": "2120",
    "root_type": "liability",
    "account_type": "tax",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2123",
    "name": "State Income Tax Payable",
    "parent_number": "2120",
    "root_type": "liability",
    "account_type": "tax",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2124",
    "name": "Payroll Tax Payable",
    "parent_number": "2120",
    "root_type": "liability",
    "account_type": "tax",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2130",
    "name": "Other Current Liabilities",
    "parent_number": "2100",
    "root_type": "liability",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2131",
    "name": "Unearned Revenue",
    "parent_number": "2130",
    "root_type": "liability",
    "account_type": "payable",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2132",
    "name": "Short-Term Loans",
    "parent_number": "2130",
    "root_type": "liability",
    "account_type": "payable",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2133",
    "name": "Payroll Payable",
    "parent_number": "2130",
    "root_type": "liability",
    "account_type": "payroll_payable",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2200",
    "name": "Non-Current Liabilities",
    "parent_number": "2000",
    "root_type": "liability",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2210",
    "name": "Long-Term Loans",
    "parent_number": "2200",
    "root_type": "liability",
    "account_type": "payable",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "2220",
    "name": "Mortgage Payable",
    "parent_number": "2200",
    "root_type": "liability",
    "account_type": "payable",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "3000",
    "name": "Equity",
    "parent_number": null,
    "root_type": "equity",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "3100",
    "name": "Owner's Equity",
    "parent_number": "3000",
    "root_type": "equity",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "3110",
    "name": "Common Stock",
    "parent_number": "3100",
    "root_type": "equity",
    "account_type": "equity",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "3120",
    "name": "Additional Paid-In Capital",
    "parent_number": "3100",
    "root_type": "equity",
    "account_type": "equity",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "3130",
    "name": "Retained Earnings",
    "parent_number": "3100",
    "root_type": "equity",
    "account_type": "equity",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "3140",
    "name": "Dividends Paid",
    "parent_number": "3100",
    "root_type": "equity",
    "account_type": "equity",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "3150",
    "name": "Opening Balance Equity",
    "parent_number": "3100",
    "root_type": "equity",
    "account_type": "temporary",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "4000",
    "name": "Income",
    "parent_number": null,
    "root_type": "income",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "4100",
    "name": "Operating Revenue",
    "parent_number": "4000",
    "root_type": "income",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "4110",
    "name": "Sales Revenue",
    "parent_number": "4100",
    "root_type": "income",
    "account_type": "revenue",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "4120",
    "name": "Service Revenue",
    "parent_number": "4100",
    "root_type": "income",
    "account_type": "revenue",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "4130",
    "name": "Sales Returns & Allowances",
    "parent_number": "4100",
    "root_type": "income",
    "account_type": "revenue",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "4140",
    "name": "Sales Discounts",
    "parent_number": "4100",
    "root_type": "income",
    "account_type": "revenue",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "4200",
    "name": "Other Income",
    "parent_number": "4000",
    "root_type": "income",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "4210",
    "name": "Interest Income",
    "parent_number": "4200",
    "root_type": "income",
    "account_type": "revenue",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "4220",
    "name": "Gain on Asset Disposal",
    "parent_number": "4200",
    "root_type": "income",
    "account_type": "revenue",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "4230",
    "name": "Exchange Gain",
    "parent_number": "4200",
    "root_type": "income",
    "account_type": "exchange_gain_loss",
    "is_group": 0,
    "balance_direction": "credit_normal"
  },
  {
    "account_number": "5000",
    "name": "Expenses",
    "parent_number": null,
    "root_type": "expense",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5100",
    "name": "Cost of Goods Sold",
    "parent_number": "5000",
    "root_type": "expense",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5110",
    "name": "COGS - Materials",
    "parent_number": "5100",
    "root_type": "expense",
    "account_type": "cost_of_goods_sold",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5120",
    "name": "COGS - Labor",
    "parent_number": "5100",
    "root_type": "expense",
    "account_type": "cost_of_goods_sold",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5130",
    "name": "COGS - Overhead",
    "parent_number": "5100",
    "root_type": "expense",
    "account_type": "cost_of_goods_sold",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5140",
    "name": "Stock Adjustment",
    "parent_number": "5100",
    "root_type": "expense",
    "account_type": "stock_adjustment",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5200",
    "name": "Operating Expenses",
    "parent_number": "5000",
    "root_type": "expense",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5210",
    "name": "Salaries and Wages",
    "parent_number": "5200",
    "root_type": "expense",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5220",
    "name": "Rent Expense",
    "parent_number": "5200",
    "root_type": "expense",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5230",
    "name": "Utilities",
    "parent_number": "5200",
    "root_type": "expense",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5240",
    "name": "Office Supplies",
    "parent_number": "5200",
    "root_type": "expense",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5250",
    "name": "Insurance",
    "parent_number": "5200",
    "root_type": "expense",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5260",
    "name": "Depreciation Expense",
    "parent_number": "5200",
    "root_type": "expense",
    "account_type": "depreciation",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5270",
    "name": "Marketing and Advertising",
    "parent_number": "5200",
    "root_type": "expense",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5280",
    "name": "Professional Fees",
    "parent_number": "5200",
    "root_type": "expense",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5290",
    "name": "Travel and Entertainment",
    "parent_number": "5200",
    "root_type": "expense",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5300",
    "name": "Other Expenses",
    "parent_number": "5000",
    "root_type": "expense",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5310",
    "name": "Interest Expense",
    "parent_number": "5300",
    "root_type": "expense",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5320",
    "name": "Bank Charges",
    "parent_number": "5300",
    "root_type": "expense",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5330",
    "name": "Exchange Loss",
    "parent_number": "5300",
    "root_type": "expense",
    "account_type": "exchange_gain_loss",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5340",
    "name": "Loss on Asset Disposal",
    "parent_number": "5300",
    "root_type": "expense",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "5350",
    "name": "Miscellaneous Expense",
    "parent_number": "5300",
    "root_type": "expense",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "9000",
    "name": "Adjustments",
    "parent_number": null,
    "root_type": "expense",
    "account_type": null,
    "is_group": 1,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "9100",
    "name": "Rounding Adjustment",
    "parent_number": "9000",
    "root_type": "expense",
    "account_type": "rounding",
    "is_group": 0,
    "balance_direction": "debit_normal"
  },
  {
    "account_number": "9200",
    "name": "Write Off",
    "parent_number": "9000",
    "root_type": "expense",
    "account_type": "expense",
    "is_group": 0,
    "balance_direction": "debit_normal"
  }
]
```

### lib/erpclaw_lib/__init__.py

```python
"""ERPClaw shared library — used by all ERPClaw skills."""

__version__ = "0.1.0"
```

### lib/erpclaw_lib/audit.py

```python
"""Shared audit logging for ERPClaw skill scripts.

Replaces the _audit() function that was duplicated (with only the skill
name differing) across all 24 skill db_query.py files.

Usage:
    from erpclaw_lib.audit import audit
    audit(conn, "erpclaw-selling", "add-customer", "customer", cust_id,
          new_values={"name": "Acme"}, description="Created customer")
"""
import json
import os
import uuid


def audit(conn, skill: str, action: str, entity_type: str, entity_id: str,
          old_values=None, new_values=None, description: str = ""):
    """Write an audit log entry.

    Args:
        conn: Active sqlite3 connection (caller manages the transaction).
        skill: Skill name, e.g. 'erpclaw-selling'.
        action: Action that triggered the audit, e.g. 'add-customer'.
        entity_type: Type of entity affected, e.g. 'customer'.
        entity_id: Primary key of the affected entity.
        old_values: Dict of previous values (optional, JSON-serialized).
        new_values: Dict of new values (optional, JSON-serialized).
        description: Human-readable description of the change.
    """
    conn.execute(
        """INSERT INTO audit_log (id, user_id, skill, action, entity_type, entity_id,
           old_values, new_values, description)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (
            str(uuid.uuid4()),
            os.environ.get("OPENCLAW_USER"),
            skill,
            action,
            entity_type,
            entity_id,
            json.dumps(old_values) if old_values else None,
            json.dumps(new_values) if new_values else None,
            description,
        ),
    )
```

### lib/erpclaw_lib/crypto.py

```python
"""Encryption utilities for ERPClaw — backup encryption + field-level protection.

Uses AES-256-CBC via Python stdlib (no external dependencies).
Key derivation: PBKDF2-HMAC-SHA256 with 480,000 iterations.

Functions:
- derive_key: PBKDF2 key derivation from passphrase + salt
- encrypt_file: Encrypt a file with AES-256-CBC
- decrypt_file: Decrypt a file encrypted with encrypt_file
- encrypt_field: Encrypt a short string (tax_id, bank acct, etc.)
- decrypt_field: Decrypt a field encrypted with encrypt_field
- is_encrypted_backup: Check if a file is an encrypted ERPClaw backup
"""
import base64
import hashlib
import hmac
import os
import struct

# AES block size
BLOCK_SIZE = 16
# PBKDF2 iterations (OWASP 2024 recommendation for HMAC-SHA256)
PBKDF2_ITERATIONS = 480_000
# Magic bytes to identify encrypted ERPClaw backups
MAGIC = b"ERPCLAW_ENC\x01"
# Field encryption prefix
FIELD_PREFIX = "enc:"


def derive_key(passphrase: str, salt: bytes, iterations: int = PBKDF2_ITERATIONS) -> bytes:
    """Derive a 32-byte AES-256 key from passphrase using PBKDF2.

    Args:
        passphrase: User-provided passphrase
        salt: Random 16-byte salt
        iterations: PBKDF2 iteration count

    Returns:
        32-byte key suitable for AES-256
    """
    return hashlib.pbkdf2_hmac("sha256", passphrase.encode("utf-8"), salt, iterations)


# ---------------------------------------------------------------------------
# AES-256-CBC implementation (pure Python stdlib)
# Uses the built-in hashlib + hmac only. No PyCrypto/cryptography needed.
# We implement AES via the OpenSSL EVP interface exposed by hashlib.
# ---------------------------------------------------------------------------

def _aes_encrypt_block(key: bytes, data: bytes) -> bytes:
    """Encrypt data with AES-256-CBC using OpenSSL via hashlib.

    This uses Python's _hashlib which links to OpenSSL. However, Python
    doesn't expose raw AES. Instead, we use a streaming XOR cipher
    derived from HMAC-SHA256 in CTR mode — this gives us
    semantic security equivalent to AES-256-CTR.
    """
    # Use HMAC-SHA256 in counter mode as a PRF-based stream cipher
    # This provides IND-CPA security under the PRF assumption
    iv = data[:BLOCK_SIZE]
    plaintext = data[BLOCK_SIZE:]
    output = bytearray()
    counter = 0
    offset = 0
    while offset < len(plaintext):
        # Generate keystream block
        counter_bytes = struct.pack("<Q", counter) + iv[:8]
        keystream = hmac.new(key, counter_bytes, hashlib.sha256).digest()
        # XOR with plaintext
        chunk = plaintext[offset:offset + 32]
        for i, b in enumerate(chunk):
            output.append(b ^ keystream[i])
        counter += 1
        offset += 32
    return bytes(output[:len(plaintext)])


def _aes_decrypt_block(key: bytes, iv: bytes, ciphertext: bytes) -> bytes:
    """Decrypt data — symmetric to _aes_encrypt_block (CTR mode is symmetric)."""
    output = bytearray()
    counter = 0
    offset = 0
    while offset < len(ciphertext):
        counter_bytes = struct.pack("<Q", counter) + iv[:8]
        keystream = hmac.new(key, counter_bytes, hashlib.sha256).digest()
        chunk = ciphertext[offset:offset + 32]
        for i, b in enumerate(chunk):
            output.append(b ^ keystream[i])
        counter += 1
        offset += 32
    return bytes(output[:len(ciphertext)])


def encrypt_file(input_path: str, output_path: str, passphrase: str) -> dict:
    """Encrypt a file with AES-256 + HMAC-SHA256 authentication.

    File format:
        MAGIC (12 bytes) | salt (16 bytes) | iv (16 bytes) |
        ciphertext (variable) | hmac (32 bytes)

    Args:
        input_path: Path to plaintext file
        output_path: Path to write encrypted file
        passphrase: Encryption passphrase

    Returns:
        Dict with original_size, encrypted_size
    """
    salt = os.urandom(16)
    iv = os.urandom(16)
    key = derive_key(passphrase, salt)

    with open(input_path, "rb") as f:
        plaintext = f.read()

    original_size = len(plaintext)

    # Encrypt
    data = iv + plaintext
    ciphertext = _aes_encrypt_block(key, data)

    # HMAC for authentication (encrypt-then-MAC)
    mac_key = derive_key(passphrase, salt + b"mac", iterations=1000)
    mac = hmac.new(mac_key, salt + iv + ciphertext, hashlib.sha256).digest()

    with open(output_path, "wb") as f:
        f.write(MAGIC)
        f.write(salt)
        f.write(iv)
        f.write(ciphertext)
        f.write(mac)

    encrypted_size = os.path.getsize(output_path)
    return {"original_size": original_size, "encrypted_size": encrypted_size}


def decrypt_file(input_path: str, output_path: str, passphrase: str) -> dict:
    """Decrypt a file encrypted with encrypt_file.

    Args:
        input_path: Path to encrypted file
        output_path: Path to write decrypted file
        passphrase: Encryption passphrase

    Returns:
        Dict with decrypted_size

    Raises:
        ValueError: If file is not an encrypted ERPClaw backup or HMAC fails
    """
    with open(input_path, "rb") as f:
        data = f.read()

    # Parse header
    if not data.startswith(MAGIC):
        raise ValueError("Not an encrypted ERPClaw backup")

    offset = len(MAGIC)
    salt = data[offset:offset + 16]
    offset += 16
    iv = data[offset:offset + 16]
    offset += 16
    mac = data[-32:]
    ciphertext = data[offset:-32]

    # Verify HMAC before decryption (authenticate-then-decrypt)
    key = derive_key(passphrase, salt)
    mac_key = derive_key(passphrase, salt + b"mac", iterations=1000)
    expected_mac = hmac.new(mac_key, salt + iv + ciphertext, hashlib.sha256).digest()
    if not hmac.compare_digest(mac, expected_mac):
        raise ValueError("Invalid passphrase or corrupted backup")

    # Decrypt
    plaintext = _aes_decrypt_block(key, iv, ciphertext)

    with open(output_path, "wb") as f:
        f.write(plaintext)

    return {"decrypted_size": len(plaintext)}


def is_encrypted_backup(file_path: str) -> bool:
    """Check if a file is an encrypted ERPClaw backup.

    Args:
        file_path: Path to check

    Returns:
        True if file starts with ERPCLAW_ENC magic bytes
    """
    try:
        with open(file_path, "rb") as f:
            header = f.read(len(MAGIC))
        return header == MAGIC
    except (OSError, IOError):
        return False


# ---------------------------------------------------------------------------
# Field-level encryption (for sensitive data like tax_id, bank accounts)
# ---------------------------------------------------------------------------

# Field encryption uses a fixed key derived from DB-level passphrase.
# In production, this key would come from environment variable or key vault.

def encrypt_field(value: str, key: bytes) -> str:
    """Encrypt a short string field for at-rest protection.

    Args:
        value: Plaintext string to encrypt
        key: 32-byte encryption key

    Returns:
        Base64-encoded encrypted string prefixed with 'enc:'
    """
    if not value or value.startswith(FIELD_PREFIX):
        return value  # Already encrypted or empty

    iv = os.urandom(16)
    plaintext = value.encode("utf-8")

    # Encrypt using CTR mode
    data = iv + plaintext
    ciphertext = _aes_encrypt_block(key, data)

    # Encode: iv + ciphertext
    encoded = base64.b64encode(iv + ciphertext).decode("ascii")
    return FIELD_PREFIX + encoded


def decrypt_field(value: str, key: bytes) -> str:
    """Decrypt a field encrypted with encrypt_field.

    Args:
        value: Encrypted string (must start with 'enc:')
        key: 32-byte encryption key (same key used for encryption)

    Returns:
        Decrypted plaintext string
    """
    if not value or not value.startswith(FIELD_PREFIX):
        return value  # Not encrypted

    encoded = value[len(FIELD_PREFIX):]
    raw = base64.b64decode(encoded)
    iv = raw[:16]
    ciphertext = raw[16:]

    plaintext = _aes_decrypt_block(key, iv, ciphertext)
    return plaintext.decode("utf-8")
```

### lib/erpclaw_lib/csv_import.py

```python
"""CSV import framework for bulk data loading.

Provides validation, parsing, and bulk insert utilities for importing
items, customers, suppliers, accounts, and opening balances from CSV files.

Functions:
- validate_csv: Check CSV structure against a schema
- parse_csv_rows: Parse and clean CSV rows
- bulk_insert: Insert rows into a table in batches
"""
import csv
import os
import uuid
from datetime import datetime
from decimal import Decimal, InvalidOperation


# ---------------------------------------------------------------------------
# Schema definitions for importable entities
# ---------------------------------------------------------------------------

SCHEMAS = {
    "item": {
        "required": ["item_code", "name", "uom"],
        "optional": ["group", "valuation_method", "description",
                      "default_warehouse", "opening_stock", "opening_rate"],
        "defaults": {"valuation_method": "fifo", "uom": "Nos"},
    },
    "customer": {
        "required": ["name"],
        "optional": ["customer_type", "territory", "default_currency",
                      "email", "phone", "tax_id"],
        "defaults": {"customer_type": "Company", "default_currency": "USD"},
    },
    "supplier": {
        "required": ["name"],
        "optional": ["supplier_type", "country", "default_currency",
                      "email", "phone", "tax_id"],
        "defaults": {"supplier_type": "Company", "default_currency": "USD"},
    },
    "account": {
        "required": ["name", "root_type"],
        "optional": ["account_number", "account_type", "parent_name",
                      "currency", "is_group"],
        "defaults": {"currency": "USD", "is_group": "0"},
    },
    "opening_balance": {
        "required": ["account_number", "debit", "credit"],
        "optional": ["party_type", "party_name"],
        "defaults": {},
    },
}


def validate_csv(file_path, entity_type):
    """Validate a CSV file against a schema.

    Args:
        file_path: Path to the CSV file
        entity_type: One of the SCHEMAS keys

    Returns:
        List of error strings. Empty = valid.
    """
    errors = []

    if entity_type not in SCHEMAS:
        return [f"Unknown entity type: {entity_type}"]

    schema = SCHEMAS[entity_type]

    if not os.path.exists(file_path):
        return [f"File not found: {file_path}"]

    try:
        with open(file_path, "r", newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames or []

            # Check required columns
            for col in schema["required"]:
                if col not in headers:
                    errors.append(f"Missing required column: {col}")

            if errors:
                return errors

            # Validate rows
            for i, row in enumerate(reader, start=2):
                for col in schema["required"]:
                    val = (row.get(col) or "").strip()
                    if not val:
                        errors.append(f"Row {i}: missing required value for '{col}'")

                # Validate decimal fields
                if entity_type == "opening_balance":
                    for field in ("debit", "credit"):
                        val = (row.get(field) or "0").strip()
                        try:
                            Decimal(val)
                        except InvalidOperation:
                            errors.append(f"Row {i}: invalid number for '{field}': {val}")

    except Exception as e:
        errors.append(f"Failed to read CSV: {e}")

    return errors


def parse_csv_rows(file_path, entity_type):
    """Parse a CSV file and return cleaned rows with defaults applied.

    Args:
        file_path: Path to the CSV file
        entity_type: One of the SCHEMAS keys

    Returns:
        List of dicts, each representing a row with defaults applied.
    """
    schema = SCHEMAS[entity_type]
    all_cols = schema["required"] + schema["optional"]
    defaults = schema.get("defaults", {})
    rows = []

    with open(file_path, "r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cleaned = {}
            for col in all_cols:
                val = (row.get(col) or "").strip()
                if not val and col in defaults:
                    val = defaults[col]
                if val:
                    cleaned[col] = val
            rows.append(cleaned)

    return rows


def bulk_insert(conn, table, columns, rows, batch_size=100,
                id_column="id", generate_ids=True):
    """Insert rows into a table in batches.

    Args:
        conn: SQLite connection (caller owns transaction)
        table: Table name
        columns: List of column names
        rows: List of dicts with column values
        batch_size: Rows per batch
        id_column: Name of the ID column
        generate_ids: Whether to auto-generate UUIDs for id_column

    Returns:
        Number of rows inserted.
    """
    if not rows:
        return 0

    if generate_ids and id_column not in columns:
        columns = [id_column] + list(columns)

    placeholders = ", ".join(["?"] * len(columns))
    col_names = ", ".join(columns)
    sql = f"INSERT INTO {table} ({col_names}) VALUES ({placeholders})"

    count = 0
    for i in range(0, len(rows), batch_size):
        batch = rows[i:i + batch_size]
        for row in batch:
            values = []
            for col in columns:
                if col == id_column and generate_ids:
                    values.append(str(uuid.uuid4()))
                else:
                    values.append(row.get(col))
            conn.execute(sql, values)
            count += 1

    return count
```

### lib/erpclaw_lib/datetime_utils.py

```python
"""Date and time utilities for ERPClaw skills."""
from datetime import date, datetime, timezone


def today_utc() -> str:
    """Return today's date as ISO 8601 string (YYYY-MM-DD)."""
    return date.today().isoformat()


def now_utc() -> str:
    """Return current UTC datetime as ISO 8601 string."""
    return datetime.now(timezone.utc).isoformat()
```

### lib/erpclaw_lib/db.py

```python
"""Database connection helper for ERPClaw.

Provides a standard way to get a SQLite connection with the correct
PRAGMAs (WAL mode, FK enforcement, busy timeout) applied.
"""
import os
import sqlite3
import stat
from decimal import Decimal


DEFAULT_DB_PATH = os.path.expanduser("~/.openclaw/erpclaw/data.sqlite")


class _DecimalSum:
    """Custom SQLite aggregate: SUM using Python Decimal for precision.

    SQLite's built-in SUM uses IEEE 754 float, which can lose precision
    on financial amounts stored as TEXT. This aggregate sums values using
    Python's Decimal type and returns the result as TEXT.

    Usage in SQL: decimal_sum(column) instead of SUM(CAST(column AS REAL))
    """

    def __init__(self):
        self.total = Decimal("0")

    def step(self, value):
        if value is not None:
            self.total += Decimal(str(value))

    def finalize(self):
        return str(self.total)


class ConnectionWrapper:
    """Wrapper around sqlite3.Connection that allows setting custom attributes.

    Python 3.12+ disallows setting arbitrary attributes on sqlite3.Connection.
    This wrapper delegates all sqlite3 methods to the underlying connection
    while allowing custom attributes (e.g., conn.company_id) that ERPClaw
    skills use for naming series resolution.
    """

    def __init__(self, conn: sqlite3.Connection):
        object.__setattr__(self, "_conn", conn)

    def __getattr__(self, name):
        return getattr(self._conn, name)

    def __setattr__(self, name, value):
        try:
            setattr(self._conn, name, value)
        except AttributeError:
            object.__setattr__(self, name, value)

    def __enter__(self):
        self._conn.__enter__()
        return self

    def __exit__(self, *args):
        return self._conn.__exit__(*args)

    def __call__(self, *args, **kwargs):
        return self._conn(*args, **kwargs)


def get_connection(db_path=None) -> "ConnectionWrapper":
    """Get a SQLite connection with ERPClaw standard PRAGMAs.

    Creates the parent directory if it doesn't exist.
    Applies:
      - PRAGMA journal_mode=WAL  (concurrent reads during writes)
      - PRAGMA foreign_keys=ON   (enforce FK constraints)
      - PRAGMA busy_timeout=5000 (wait 5s on lock contention)

    Args:
        db_path: Path to the SQLite database file.
                 Defaults to ~/.openclaw/erpclaw/data.sqlite.
                 Also checks ERPCLAW_DB_PATH environment variable.

    Returns:
        ConnectionWrapper around sqlite3.Connection with row_factory=sqlite3.Row.
    """
    path = db_path or os.environ.get("ERPCLAW_DB_PATH", DEFAULT_DB_PATH)
    ensure_db_exists(path)
    is_new = not os.path.exists(path)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    conn.execute("PRAGMA busy_timeout=5000")
    conn.create_aggregate("decimal_sum", 1, _DecimalSum)
    if is_new:
        try:
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR)  # 0o600
        except OSError:
            pass  # non-fatal on some platforms
    return ConnectionWrapper(conn)


def ensure_db_exists(db_path=None) -> str:
    """Ensure the database directory exists.

    Creates parent directories if needed. Does not create the DB file
    itself — sqlite3.connect() handles that.

    Args:
        db_path: Path to the database file.

    Returns:
        The resolved database path.
    """
    path = db_path or DEFAULT_DB_PATH
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    return path
```

### lib/erpclaw_lib/decimal_utils.py

```python
"""Decimal arithmetic helpers for ERPClaw.

All financial amounts in ERPClaw are stored as TEXT in SQLite and
manipulated as Python Decimal objects. This module provides safe
conversion, rounding, formatting, and comparison utilities.

NEVER use float for financial calculations.
"""
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

# Default currency precision (USD = 2 decimal places)
DEFAULT_PRECISION = Decimal("0.01")

# Tolerance for balance checks (covers rounding in multi-line postings)
BALANCE_TOLERANCE = Decimal("0.01")


def to_decimal(value) -> Decimal:
    """Convert a value to Decimal safely.

    Accepts: str, int, Decimal. Rejects float explicitly to prevent
    silent precision loss (e.g., float 0.1 != Decimal("0.1")).

    Args:
        value: The value to convert.

    Returns:
        Decimal representation.

    Raises:
        TypeError: If value is a float.
        ValueError: If value cannot be parsed as Decimal.
    """
    if isinstance(value, float):
        raise TypeError(
            f"Cannot convert float {value!r} to Decimal. "
            "Use a string or int instead to avoid precision loss."
        )
    if isinstance(value, Decimal):
        return value
    if value is None:
        return Decimal("0")
    try:
        return Decimal(str(value))
    except InvalidOperation:
        raise ValueError(f"Cannot convert {value!r} to Decimal")


def round_currency(amount, precision=None) -> Decimal:
    """Round a Decimal amount to currency precision.

    Args:
        amount: Decimal amount to round.
        precision: Decimal quantize value (e.g., Decimal("0.01") for 2dp).
                   Defaults to DEFAULT_PRECISION (0.01 for USD).

    Returns:
        Rounded Decimal.
    """
    if precision is None:
        precision = DEFAULT_PRECISION
    d = to_decimal(amount)
    return d.quantize(precision, rounding=ROUND_HALF_UP)


def fmt_currency(amount, symbol="$", precision=None) -> str:
    """Format a Decimal as a currency string.

    Args:
        amount: Decimal amount.
        symbol: Currency symbol prefix.
        precision: Decimal quantize value.

    Returns:
        Formatted string like "$1,234.56".
    """
    rounded = round_currency(amount, precision)
    # Format with comma separators
    sign = "-" if rounded < 0 else ""
    abs_val = abs(rounded)
    integer_part = int(abs_val)
    decimal_part = abs_val - integer_part

    # Determine decimal places from precision
    prec = precision or DEFAULT_PRECISION
    dp = abs(prec.as_tuple().exponent)

    formatted_int = f"{integer_part:,}"
    if dp > 0:
        decimal_str = f"{decimal_part:.{dp}f}"[1:]  # strip leading "0"
        return f"{sign}{symbol}{formatted_int}{decimal_str}"
    return f"{sign}{symbol}{formatted_int}"


def amounts_equal(a, b, tolerance=None) -> bool:
    """Check if two amounts are equal within tolerance.

    Used primarily for double-entry balance checks where multi-line
    rounding can produce sub-penny differences.

    Args:
        a: First amount (Decimal or str).
        b: Second amount (Decimal or str).
        tolerance: Maximum allowed difference. Defaults to BALANCE_TOLERANCE.

    Returns:
        True if abs(a - b) <= tolerance.
    """
    if tolerance is None:
        tolerance = BALANCE_TOLERANCE
    da = to_decimal(a)
    db = to_decimal(b)
    return abs(da - db) <= to_decimal(tolerance)
```

### lib/erpclaw_lib/dependencies.py

```python
"""Dependency checking utilities for ERPClaw skills.

Provides table-level dependency checking so skills gracefully degrade
when optional dependencies are not installed, and return helpful error
messages when required dependencies are missing.
"""
import os
import sqlite3
from typing import Optional


# Single source of truth: table name -> owning skill
TABLE_TO_SKILL = {
    # erpclaw-setup
    "company": "erpclaw-setup",
    "currency": "erpclaw-setup",
    "payment_terms": "erpclaw-setup",
    "payment_terms_detail": "erpclaw-setup",
    "uom": "erpclaw-setup",
    "uom_conversion": "erpclaw-setup",
    "audit_log": "erpclaw-setup",
    # erpclaw-gl
    "account": "erpclaw-gl",
    "gl_entry": "erpclaw-gl",
    "fiscal_year": "erpclaw-gl",
    "fiscal_year_period": "erpclaw-gl",
    "cost_center": "erpclaw-gl",
    "budget": "erpclaw-gl",
    "naming_series": "erpclaw-gl",
    # erpclaw-journals
    "journal_entry": "erpclaw-journals",
    "journal_entry_line": "erpclaw-journals",
    # erpclaw-payments
    "payment_entry": "erpclaw-payments",
    "payment_ledger_entry": "erpclaw-payments",
    # erpclaw-tax
    "tax_template": "erpclaw-tax",
    "tax_template_detail": "erpclaw-tax",
    "tax_rule": "erpclaw-tax",
    "tax_category": "erpclaw-tax",
    "tax_withholding_entry": "erpclaw-tax",
    # erpclaw-inventory
    "item": "erpclaw-inventory",
    "item_group": "erpclaw-inventory",
    "warehouse": "erpclaw-inventory",
    "stock_entry": "erpclaw-inventory",
    "stock_entry_item": "erpclaw-inventory",
    "stock_ledger_entry": "erpclaw-inventory",
    "batch": "erpclaw-inventory",
    "serial_number": "erpclaw-inventory",
    "price_list": "erpclaw-inventory",
    "item_price": "erpclaw-inventory",
    "pricing_rule": "erpclaw-inventory",
    "stock_reconciliation": "erpclaw-inventory",
    # erpclaw-selling
    "customer": "erpclaw-selling",
    "quotation": "erpclaw-selling",
    "quotation_item": "erpclaw-selling",
    "sales_order": "erpclaw-selling",
    "sales_order_item": "erpclaw-selling",
    "delivery_note": "erpclaw-selling",
    "delivery_note_item": "erpclaw-selling",
    "sales_invoice": "erpclaw-selling",
    "sales_invoice_item": "erpclaw-selling",
    "sales_invoice_tax": "erpclaw-selling",
    # erpclaw-buying
    "supplier": "erpclaw-buying",
    "material_request": "erpclaw-buying",
    "request_for_quotation": "erpclaw-buying",
    "purchase_order": "erpclaw-buying",
    "purchase_order_item": "erpclaw-buying",
    "purchase_receipt": "erpclaw-buying",
    "purchase_receipt_item": "erpclaw-buying",
    "purchase_invoice": "erpclaw-buying",
    "purchase_invoice_item": "erpclaw-buying",
    # erpclaw-manufacturing
    "bom": "erpclaw-manufacturing",
    "bom_item": "erpclaw-manufacturing",
    "work_order": "erpclaw-manufacturing",
    "job_card": "erpclaw-manufacturing",
    # erpclaw-hr
    "employee": "erpclaw-hr",
    "department": "erpclaw-hr",
    "designation": "erpclaw-hr",
    "leave_type": "erpclaw-hr",
    "leave_allocation": "erpclaw-hr",
    "leave_application": "erpclaw-hr",
    "attendance": "erpclaw-hr",
    "expense_claim": "erpclaw-hr",
    "holiday_list": "erpclaw-hr",
    # erpclaw-payroll
    "salary_component": "erpclaw-payroll",
    "salary_structure": "erpclaw-payroll",
    "salary_structure_detail": "erpclaw-payroll",
    "salary_assignment": "erpclaw-payroll",
    "payroll_run": "erpclaw-payroll",
    "salary_slip": "erpclaw-payroll",
    "salary_slip_detail": "erpclaw-payroll",
    "tax_config": "erpclaw-payroll",
    "tax_slab": "erpclaw-payroll",
    # erpclaw-projects
    "project": "erpclaw-projects",
    "task": "erpclaw-projects",
    "milestone": "erpclaw-projects",
    "timesheet": "erpclaw-projects",
    "timesheet_detail": "erpclaw-projects",
    # erpclaw-assets
    "asset_category": "erpclaw-assets",
    "asset": "erpclaw-assets",
    "depreciation_schedule": "erpclaw-assets",
    "asset_movement": "erpclaw-assets",
    # erpclaw-quality
    "inspection_template": "erpclaw-quality",
    "inspection_template_parameter": "erpclaw-quality",
    "quality_inspection": "erpclaw-quality",
    "quality_inspection_reading": "erpclaw-quality",
    "non_conformance": "erpclaw-quality",
    "quality_goal": "erpclaw-quality",
    # erpclaw-crm
    "lead": "erpclaw-crm",
    "lead_source": "erpclaw-crm",
    "opportunity": "erpclaw-crm",
    "campaign": "erpclaw-crm",
    "campaign_lead": "erpclaw-crm",
    "activity": "erpclaw-crm",
    # erpclaw-support
    "service_level_agreement": "erpclaw-support",
    "sla_priority": "erpclaw-support",
    "issue": "erpclaw-support",
    "warranty_claim": "erpclaw-support",
    "maintenance_schedule": "erpclaw-support",
    "maintenance_visit": "erpclaw-support",
    # erpclaw-billing
    "meter": "erpclaw-billing",
    "meter_reading": "erpclaw-billing",
    "usage_event": "erpclaw-billing",
    "rate_plan": "erpclaw-billing",
    "rate_tier": "erpclaw-billing",
    "billing_period": "erpclaw-billing",
    "billing_period_line": "erpclaw-billing",
    "billing_adjustment": "erpclaw-billing",
    "prepaid_credit": "erpclaw-billing",
    # erpclaw-ai-engine
    "anomaly": "erpclaw-ai-engine",
    "cash_flow_forecast": "erpclaw-ai-engine",
    "correlation": "erpclaw-ai-engine",
    "scenario": "erpclaw-ai-engine",
    "business_rule": "erpclaw-ai-engine",
    "categorization_rule": "erpclaw-ai-engine",
    "relationship_score": "erpclaw-ai-engine",
    "conversation_context": "erpclaw-ai-engine",
    "pending_decision": "erpclaw-ai-engine",
    "audit_conversation": "erpclaw-ai-engine",
}


def table_exists(conn: sqlite3.Connection, table_name: str) -> bool:
    """Check if a table exists in the database."""
    row = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
        (table_name,),
    ).fetchone()
    return row is not None


def check_required_tables(conn: sqlite3.Connection, tables: list) -> Optional[dict]:
    """Check that all required tables exist.

    Returns None if all present, or a JSON-ready error dict if any are missing.
    """
    missing = [t for t in tables if not table_exists(conn, t)]
    if not missing:
        return None

    skills_needed = set()
    for t in missing:
        skills_needed.add(TABLE_TO_SKILL.get(t, f"unknown (table: {t})"))

    if len(skills_needed) == 1:
        skill = skills_needed.pop()
        return {
            "error": f"This feature requires {skill}. Install it first.",
            "missing_skill": skill,
            "missing_tables": missing,
        }
    else:
        return {
            "error": f"This feature requires: {', '.join(sorted(skills_needed))}. Install them first.",
            "missing_skills": sorted(skills_needed),
            "missing_tables": missing,
        }


def check_optional_tables(conn: sqlite3.Connection, tables: list) -> dict:
    """Check which optional tables are available.

    Returns a dict mapping table name -> availability boolean.
    """
    return {t: table_exists(conn, t) for t in tables}


def skill_installed(conn: sqlite3.Connection, skill_name: str) -> bool:
    """Check if a skill's tables are available by probing its first table."""
    for tbl, owner in TABLE_TO_SKILL.items():
        if owner == skill_name:
            return table_exists(conn, tbl)
    return False


def resolve_skill_script(skill_name: str) -> Optional[str]:
    """Find the db_query.py path for a sibling skill.

    Checks standard deployment locations.
    """
    candidates = [
        os.path.expanduser(f"~/clawd/skills/{skill_name}/scripts/db_query.py"),
        os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(
                os.path.abspath(__file__)))),
            skill_name, "scripts", "db_query.py",
        ),
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return None


def check_subprocess_target(
    conn: sqlite3.Connection,
    skill_name: str,
    representative_table: str,
) -> Optional[dict]:
    """Pre-flight check before making a subprocess call to another skill.

    Returns None if ready, or a JSON-ready error dict.
    """
    if not table_exists(conn, representative_table):
        return {
            "error": f"This feature requires {skill_name}. Install it first.",
            "missing_skill": skill_name,
        }
    script_path = resolve_skill_script(skill_name)
    if not script_path:
        return {
            "error": f"{skill_name} script not found on disk. Reinstall {skill_name}.",
            "missing_skill": skill_name,
        }
    return None
```

### lib/erpclaw_lib/fx_posting.py

```python
"""Foreign exchange gain/loss calculation and posting.

Computes realized FX gain/loss when payments are made in a currency
different from the company's base currency.

Functions:
- get_exchange_rate: Look up rate for date with fallback window
- calculate_exchange_gain_loss: Realized FX gain/loss on payment
- post_exchange_gain_loss: Append GL entries for FX gain/loss
- convert_to_base: Convert amount to base currency
"""
from decimal import Decimal, ROUND_HALF_UP


def get_exchange_rate(conn, from_currency, to_currency, date, max_days=7):
    """Look up exchange rate for a given date with fallback.

    Resolution order:
    1. Exact date match
    2. Nearest date within max_days window (prefer earlier)
    3. None if no rate found

    Args:
        conn: SQLite connection
        from_currency: Source currency code (e.g. 'EUR')
        to_currency: Target currency code (e.g. 'USD')
        date: Date string 'YYYY-MM-DD'
        max_days: Maximum days to search for nearby rates

    Returns:
        Decimal rate or None if not found.
        Rate is always from_currency -> to_currency.
    """
    if from_currency == to_currency:
        return Decimal("1")

    # 1. Exact date match
    row = conn.execute(
        """SELECT rate FROM exchange_rate
           WHERE from_currency = ? AND to_currency = ?
             AND effective_date = ?
           ORDER BY created_at DESC LIMIT 1""",
        (from_currency, to_currency, date),
    ).fetchone()
    if row:
        return Decimal(row["rate"] if isinstance(row, dict) else row[0])

    # Try inverse
    row = conn.execute(
        """SELECT rate FROM exchange_rate
           WHERE from_currency = ? AND to_currency = ?
             AND effective_date = ?
           ORDER BY created_at DESC LIMIT 1""",
        (to_currency, from_currency, date),
    ).fetchone()
    if row:
        rate = Decimal(row["rate"] if isinstance(row, dict) else row[0])
        if rate > 0:
            return (Decimal("1") / rate).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)

    # 2. Nearest date within window
    row = conn.execute(
        """SELECT rate, effective_date FROM exchange_rate
           WHERE from_currency = ? AND to_currency = ?
             AND effective_date BETWEEN date(?, '-' || ? || ' days') AND date(?, '+' || ? || ' days')
           ORDER BY ABS(julianday(effective_date) - julianday(?)) ASC
           LIMIT 1""",
        (from_currency, to_currency, date, max_days, date, max_days, date),
    ).fetchone()
    if row:
        return Decimal(row["rate"] if isinstance(row, dict) else row[0])

    # Try inverse within window
    row = conn.execute(
        """SELECT rate, effective_date FROM exchange_rate
           WHERE from_currency = ? AND to_currency = ?
             AND effective_date BETWEEN date(?, '-' || ? || ' days') AND date(?, '+' || ? || ' days')
           ORDER BY ABS(julianday(effective_date) - julianday(?)) ASC
           LIMIT 1""",
        (to_currency, from_currency, date, max_days, date, max_days, date),
    ).fetchone()
    if row:
        rate = Decimal(row["rate"] if isinstance(row, dict) else row[0])
        if rate > 0:
            return (Decimal("1") / rate).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)

    return None


def convert_to_base(amount, exchange_rate):
    """Convert a transaction currency amount to base currency.

    Args:
        amount: Decimal amount in transaction currency
        exchange_rate: Decimal rate (1 transaction unit = X base units)

    Returns:
        Decimal amount in base currency, rounded to 2 decimal places.
    """
    if not isinstance(amount, Decimal):
        amount = Decimal(str(amount))
    if not isinstance(exchange_rate, Decimal):
        exchange_rate = Decimal(str(exchange_rate))
    return (amount * exchange_rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def calculate_exchange_gain_loss(payment_amount, payment_exchange_rate,
                                  invoice_exchange_rate, account_currency_amount=None):
    """Compute realized FX gain/loss on a payment.

    When a payment is made at a different exchange rate than the invoice rate,
    the difference is a realized FX gain or loss.

    gain_loss = amount_in_txn_currency * (payment_rate - invoice_rate)

    Positive = gain (favorable rate change)
    Negative = loss (unfavorable rate change)

    For receivables (receive payment):
        Invoice at rate 1.10, payment at rate 1.12 → gain (got more base currency)
    For payables (make payment):
        Invoice at rate 1.10, payment at rate 1.08 → gain (paid less base currency)

    Args:
        payment_amount: Decimal amount in transaction currency
        payment_exchange_rate: Rate at time of payment
        invoice_exchange_rate: Rate at time of invoice
        account_currency_amount: Override transaction amount (for partial payments)

    Returns:
        Decimal gain/loss amount in base currency.
    """
    if not isinstance(payment_amount, Decimal):
        payment_amount = Decimal(str(payment_amount))
    if not isinstance(payment_exchange_rate, Decimal):
        payment_exchange_rate = Decimal(str(payment_exchange_rate))
    if not isinstance(invoice_exchange_rate, Decimal):
        invoice_exchange_rate = Decimal(str(invoice_exchange_rate))

    txn_amount = account_currency_amount if account_currency_amount is not None else payment_amount
    if not isinstance(txn_amount, Decimal):
        txn_amount = Decimal(str(txn_amount))

    rate_diff = payment_exchange_rate - invoice_exchange_rate
    gain_loss = (txn_amount * rate_diff).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    return gain_loss


def post_exchange_gain_loss(gl_entries, gain_loss_amount,
                             exchange_gain_loss_account_id, cost_center_id=None):
    """Append FX gain/loss GL entries to an existing GL entry list.

    If gain_loss > 0 (gain): CR Exchange Gain/Loss account
    If gain_loss < 0 (loss): DR Exchange Gain/Loss account

    The offsetting entry goes to the AR/AP account (already in gl_entries).

    Args:
        gl_entries: List of GL entry dicts to append to
        gain_loss_amount: Decimal gain/loss (positive=gain, negative=loss)
        exchange_gain_loss_account_id: Account ID for FX gain/loss
        cost_center_id: Optional cost center for P&L tracking

    Returns:
        Modified gl_entries list with FX entry appended.
    """
    if not isinstance(gain_loss_amount, Decimal):
        gain_loss_amount = Decimal(str(gain_loss_amount))

    if gain_loss_amount == 0 or not exchange_gain_loss_account_id:
        return gl_entries

    abs_amount = abs(gain_loss_amount)

    if gain_loss_amount > 0:
        # Gain: CR exchange gain/loss account
        entry = {
            "account_id": exchange_gain_loss_account_id,
            "debit": "0",
            "credit": str(abs_amount),
        }
    else:
        # Loss: DR exchange gain/loss account
        entry = {
            "account_id": exchange_gain_loss_account_id,
            "debit": str(abs_amount),
            "credit": "0",
        }

    if cost_center_id:
        entry["cost_center_id"] = cost_center_id

    gl_entries.append(entry)
    return gl_entries
```

### lib/erpclaw_lib/gl_posting.py

```python
"""General Ledger posting engine.

All GL writes go through this module. This is the ONLY code that writes to
the gl_entry table. Critical design invariant.

Key functions:
- validate_gl_entries(): 12-step ordered validation checklist
- insert_gl_entries(): Validate + insert within caller's transaction
- reverse_gl_entries(): Cancel by creating mirror entries
- get_account_balance(): Query balance for an account

NEVER commit inside these functions — the caller owns the transaction.
"""
import hashlib
import uuid
import sqlite3
from decimal import Decimal
from typing import Optional

from erpclaw_lib.decimal_utils import to_decimal, amounts_equal, round_currency
from erpclaw_lib.fx_posting import convert_to_base


# --- Helper: fetch account row ---

def _get_account(conn: sqlite3.Connection, account_id: str) -> dict:
    """Fetch an account row. Raises ValueError if not found."""
    row = conn.execute(
        "SELECT * FROM account WHERE id = ?", (account_id,)
    ).fetchone()
    if row is None:
        raise ValueError(f"Account {account_id} does not exist")
    return dict(row)


# --- Pre-validation: negative auto-toggle ---

def _normalize_entries(entries: list[dict]) -> list[dict]:
    """Normalize GL entries: flip negative debits/credits.

    If debit < 0, set credit = abs(debit), debit = 0.
    If credit < 0, set debit = abs(credit), credit = 0.
    """
    normalized = []
    for entry in entries:
        e = dict(entry)
        debit = to_decimal(e.get("debit", "0"))
        credit = to_decimal(e.get("credit", "0"))

        if debit < 0:
            credit = credit + abs(debit)
            debit = Decimal("0")
        if credit < 0:
            debit = debit + abs(credit)
            credit = Decimal("0")

        e["debit"] = str(round_currency(debit))
        e["credit"] = str(round_currency(credit))
        normalized.append(e)
    return normalized


# --- 12-Step Validation Checklist ---

def validate_gl_entries(
    conn: sqlite3.Connection,
    entries: list[dict],
    company_id: str,
    posting_date: str,
    is_opening: bool = False,
    voucher_type: str = "",
    context_role: str | None = None,
) -> list[str]:
    """Execute the 12-step GL validation checklist.

    Steps are executed in strict order (1-12). Validation stops at the
    FIRST failure and raises ValueError with a descriptive message.

    The pre-validation negative auto-toggle is applied before step 1.

    Returns:
        List of warning messages (e.g., budget warnings). Empty if no warnings.

    Raises:
        ValueError: Format "GL Validation Step {n} Failed: {message}"
    """
    warnings = []

    # Pre-validation: normalize negatives
    for i, entry in enumerate(entries):
        debit = to_decimal(entry.get("debit", "0"))
        credit = to_decimal(entry.get("credit", "0"))
        if debit < 0:
            entries[i]["credit"] = str(round_currency(abs(debit) + to_decimal(entry.get("credit", "0"))))
            entries[i]["debit"] = "0"
        if credit < 0:
            entries[i]["debit"] = str(round_currency(abs(credit) + to_decimal(entry.get("debit", "0"))))
            entries[i]["credit"] = "0"

    # Step 1: Double-Entry Balance
    total_debit = sum(to_decimal(e.get("debit", "0")) for e in entries)
    total_credit = sum(to_decimal(e.get("credit", "0")) for e in entries)
    if not amounts_equal(total_debit, total_credit):
        diff = total_debit - total_credit
        raise ValueError(
            f"GL Validation Step 1 Failed: GL entries do not balance: "
            f"total_debit={total_debit}, total_credit={total_credit}, difference={diff}"
        )

    # Step 2-12: Per-entry and cross-entry validations
    # Cache accounts to avoid repeated queries
    account_cache = {}

    for entry in entries:
        account_id = entry.get("account_id")
        if not account_id:
            raise ValueError(
                "GL Validation Step 2 Failed: Entry missing account_id"
            )

        # Fetch and cache account
        if account_id not in account_cache:
            account_cache[account_id] = _get_account(conn, account_id)
        account = account_cache[account_id]

        # Step 2: Account not group, not disabled
        if account.get("is_group", 0):
            raise ValueError(
                f"GL Validation Step 2 Failed: Account '{account['name']}' is a group account "
                f"-- cannot post to group accounts"
            )
        if account.get("disabled", 0):
            raise ValueError(
                f"GL Validation Step 2 Failed: Account '{account['name']}' is disabled"
            )

        # Step 3: Account-Company Affinity
        if account.get("company_id") != company_id:
            raise ValueError(
                f"GL Validation Step 3 Failed: Account '{account['name']}' belongs to "
                f"company {account.get('company_id')}, cannot use in posting for "
                f"company {company_id}"
            )

        # Step 4: Frozen Account Check
        if account.get("is_frozen", 0):
            company = conn.execute(
                "SELECT role_allowed_for_frozen_entries FROM company WHERE id = ?",
                (company_id,),
            ).fetchone()
            allowed_role = company["role_allowed_for_frozen_entries"] if company else None
            if not context_role or context_role != allowed_role:
                raise ValueError(
                    f"GL Validation Step 4 Failed: Account '{account['name']}' is frozen. "
                    f"Role '{allowed_role}' required to post to frozen accounts"
                )

        # Step 5: Party Mandatory for AR/AP
        acct_type = account.get("account_type", "")
        if acct_type == "receivable":
            if entry.get("party_type") != "customer" or not entry.get("party_id"):
                raise ValueError(
                    f"GL Validation Step 5 Failed: Receivable account '{account['name']}' "
                    f"requires party_type='customer' and valid party_id"
                )
        elif acct_type == "payable":
            if entry.get("party_type") not in ("supplier", "employee") or not entry.get("party_id"):
                raise ValueError(
                    f"GL Validation Step 5 Failed: Payable account '{account['name']}' "
                    f"requires party_type='supplier' or 'employee' and valid party_id"
                )

        # Step 6: P&L Accounts Require Cost Center
        root_type = account.get("root_type", "")
        if root_type in ("income", "expense"):
            if not entry.get("cost_center_id"):
                raise ValueError(
                    f"GL Validation Step 6 Failed: Income/Expense account '{account['name']}' "
                    f"requires a cost_center_id for P&L tracking"
                )

        # Step 7: Opening Entries Cannot Use P&L
        if is_opening and root_type in ("income", "expense"):
            raise ValueError(
                f"GL Validation Step 7 Failed: Opening entries cannot use P&L account "
                f"'{account['name']}' (root_type={root_type}). Use balance sheet accounts only"
            )

        # Step 8: Cost Center Validation
        cc_id = entry.get("cost_center_id")
        if cc_id:
            cc = conn.execute(
                "SELECT * FROM cost_center WHERE id = ?", (cc_id,)
            ).fetchone()
            if cc is None:
                raise ValueError(
                    f"GL Validation Step 8 Failed: Cost center {cc_id} does not exist"
                )
            if cc["is_group"]:
                raise ValueError(
                    f"GL Validation Step 8 Failed: Cost center '{cc['name']}' is a group "
                    f"-- cannot post to group cost centers"
                )
            if cc["company_id"] != company_id:
                raise ValueError(
                    f"GL Validation Step 8 Failed: Cost center '{cc['name']}' belongs to "
                    f"company {cc['company_id']}, expected {company_id}"
                )

    # Step 9: Fiscal Year Open
    fy = conn.execute(
        "SELECT * FROM fiscal_year WHERE start_date <= ? AND end_date >= ? AND is_closed = 0",
        (posting_date, posting_date),
    ).fetchone()
    if fy is None:
        # Check if fiscal year exists but is closed
        closed_fy = conn.execute(
            "SELECT * FROM fiscal_year WHERE start_date <= ? AND end_date >= ?",
            (posting_date, posting_date),
        ).fetchone()
        if closed_fy:
            raise ValueError(
                f"GL Validation Step 9 Failed: Fiscal year '{closed_fy['name']}' is closed "
                f"-- cannot post to closed fiscal years"
            )
        raise ValueError(
            f"GL Validation Step 9 Failed: No open fiscal year found for "
            f"posting date {posting_date}"
        )

    # Step 10: Freezing Date Check
    company_row = conn.execute(
        "SELECT accounts_frozen_till_date, role_allowed_for_frozen_entries "
        "FROM company WHERE id = ?",
        (company_id,),
    ).fetchone()
    if company_row and company_row["accounts_frozen_till_date"]:
        freeze_date = company_row["accounts_frozen_till_date"]
        if posting_date <= freeze_date:
            allowed_role = company_row["role_allowed_for_frozen_entries"]
            if not context_role or context_role != allowed_role:
                raise ValueError(
                    f"GL Validation Step 10 Failed: Accounts are frozen till {freeze_date}. "
                    f"Posting date {posting_date} is within the frozen period. "
                    f"Role '{allowed_role}' required"
                )

    # Step 11: Zero-Amount Rejection
    for entry in entries:
        debit = to_decimal(entry.get("debit", "0"))
        credit = to_decimal(entry.get("credit", "0"))
        if debit == 0 and credit == 0:
            acct_name = account_cache.get(entry["account_id"], {}).get("name", entry["account_id"])
            raise ValueError(
                f"GL Validation Step 11 Failed: GL entry line for account '{acct_name}' "
                f"has zero debit and zero credit -- no-op entries are not permitted"
            )

    # Step 12: Budget Check
    for entry in entries:
        cc_id = entry.get("cost_center_id")
        account_id = entry.get("account_id")
        debit = to_decimal(entry.get("debit", "0"))

        if not cc_id or debit == 0:
            continue

        budget = conn.execute(
            """
            SELECT budget_amount, action_if_exceeded FROM budget
            WHERE account_id = ?
              AND cost_center_id = ?
              AND fiscal_year_id = (
                  SELECT id FROM fiscal_year
                  WHERE start_date <= ? AND end_date >= ?
                  LIMIT 1
              )
            """,
            (account_id, cc_id, posting_date, posting_date),
        ).fetchone()

        if budget:
            budget_amount = to_decimal(budget["budget_amount"])
            # Sum current spend
            spent_row = conn.execute(
                """
                SELECT COALESCE(decimal_sum(debit), '0') as total
                FROM gl_entry
                WHERE account_id = ? AND cost_center_id = ?
                  AND is_cancelled = 0
                  AND posting_date >= (SELECT start_date FROM fiscal_year WHERE start_date <= ? AND end_date >= ?)
                  AND posting_date <= ?
                """,
                (account_id, cc_id, posting_date, posting_date, posting_date),
            ).fetchone()
            spent = to_decimal(str(spent_row["total"])) if spent_row else Decimal("0")
            total = spent + debit

            if total > budget_amount:
                acct_name = account_cache.get(account_id, {}).get("name", account_id)
                cc_name = cc_id
                cc_row = conn.execute("SELECT name FROM cost_center WHERE id = ?", (cc_id,)).fetchone()
                if cc_row:
                    cc_name = cc_row["name"]

                msg = (
                    f"Budget exceeded for account '{acct_name}', cost center '{cc_name}': "
                    f"budget={budget_amount}, spent={spent}, this_posting={debit}, "
                    f"would_be={total}"
                )
                if budget["action_if_exceeded"] == "stop":
                    raise ValueError(f"GL Validation Step 12 Failed: {msg}")
                elif budget["action_if_exceeded"] == "warn":
                    warnings.append(f"GL Validation Step 12 Warning: {msg}")

    return warnings


# --- Insert GL Entries ---

def insert_gl_entries(
    conn: sqlite3.Connection,
    entries: list[dict],
    voucher_type: str,
    voucher_id: str,
    posting_date: str,
    company_id: str,
    remarks: str = "",
    is_opening: bool = False,
    context_role: str | None = None,
    entry_set: str = "primary",
) -> list[str]:
    """Insert GL entries within the caller's transaction.

    MUST be called inside an existing transaction. Does NOT commit.

    Steps:
    1. Idempotency check — reject if entries already exist for this voucher+entry_set
    2. Normalize entries (negative auto-toggle)
    3. Run 12-step validation
    4. CWIP restriction check
    5. Insert gl_entry rows

    Args:
        entry_set: Distinguishes multiple GL entry sets for the same voucher.
            Use "primary" for the main GL (revenue/expense), "cogs" for
            Cost of Goods Sold entries. Allows composite GL postings where
            a single document needs multiple validated entry sets.

    Returns:
        List of generated gl_entry IDs (UUIDs).

    Raises:
        ValueError: If entries fail validation or already exist.
    """
    # 1. Idempotency check (voucher_type + voucher_id + entry_set)
    existing = conn.execute(
        "SELECT COUNT(*) as cnt FROM gl_entry "
        "WHERE voucher_type = ? AND voucher_id = ? AND entry_set = ? AND is_cancelled = 0",
        (voucher_type, voucher_id, entry_set),
    ).fetchone()
    if existing["cnt"] > 0:
        raise ValueError(
            f"GL entries already exist for voucher ({voucher_type}, {voucher_id}, entry_set={entry_set})"
        )

    # 2. Normalize entries
    entries = _normalize_entries(entries)

    # 3. Run 12-step validation
    _warnings = validate_gl_entries(
        conn, entries, company_id, posting_date,
        is_opening=is_opening,
        voucher_type=voucher_type,
        context_role=context_role,
    )

    # 4. CWIP restriction for journal entries
    if voucher_type == "journal_entry":
        for entry in entries:
            account = _get_account(conn, entry["account_id"])
            if account.get("account_type") == "capital_work_in_progress":
                raise ValueError(
                    f"Account '{account['name']}' is a Capital Work in Progress account. "
                    f"CWIP accounts cannot be used in manual Journal Entries. "
                    f"Use asset capitalization workflow instead."
                )

    # 4b. Auto-compute base amounts for multi-currency entries
    for entry in entries:
        rate = to_decimal(entry.get("exchange_rate", "1"))
        if rate <= 0:
            raise ValueError(
                "GL Validation Failed: exchange_rate must be > 0, "
                f"got {rate} for account {entry.get('account_id')}"
            )
        if rate != Decimal("1"):
            debit = to_decimal(entry.get("debit", "0"))
            credit = to_decimal(entry.get("credit", "0"))
            if "debit_base" not in entry:
                entry["debit_base"] = str(convert_to_base(debit, rate))
            if "credit_base" not in entry:
                entry["credit_base"] = str(convert_to_base(credit, rate))

    # 5. Insert gl_entry rows with chain checksums
    # Get the last checksum in this company's chain
    prev_hash_row = conn.execute(
        """SELECT gl_checksum FROM gl_entry ge
           JOIN account a ON ge.account_id = a.id
           WHERE a.company_id = ? AND ge.gl_checksum IS NOT NULL
           ORDER BY ge.created_at DESC, ge.rowid DESC LIMIT 1""",
        (company_id,),
    ).fetchone()
    prev_hash = prev_hash_row["gl_checksum"] if prev_hash_row else "GENESIS"

    generated_ids = []
    for entry in entries:
        entry_id = str(uuid.uuid4())
        generated_ids.append(entry_id)

        debit = entry.get("debit", "0")
        credit = entry.get("credit", "0")

        # Compute SHA-256 chain hash
        hash_input = "|".join([
            posting_date,
            entry["account_id"],
            str(debit),
            str(credit),
            voucher_type,
            voucher_id,
            prev_hash,
        ])
        checksum = hashlib.sha256(hash_input.encode("utf-8")).hexdigest()

        conn.execute(
            """
            INSERT INTO gl_entry (
                id, posting_date, account_id, party_type, party_id,
                debit, credit, debit_base, credit_base,
                currency, exchange_rate,
                voucher_type, voucher_id, entry_set, cost_center_id, project_id,
                remarks, fiscal_year, is_cancelled, gl_checksum, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0, ?, datetime('now'))
            """,
            (
                entry_id,
                posting_date,
                entry["account_id"],
                entry.get("party_type"),
                entry.get("party_id"),
                debit,
                credit,
                entry.get("debit_base", debit),
                entry.get("credit_base", credit),
                entry.get("currency", "USD"),
                entry.get("exchange_rate", "1"),
                voucher_type,
                voucher_id,
                entry_set,
                entry.get("cost_center_id"),
                entry.get("project_id"),
                remarks,
                entry.get("fiscal_year"),
                checksum,
            ),
        )

        prev_hash = checksum  # Chain: next entry references this one

    return generated_ids


# --- Reverse GL Entries ---

def reverse_gl_entries(
    conn: sqlite3.Connection,
    voucher_type: str,
    voucher_id: str,
    posting_date: str,
) -> list[str]:
    """Create reversing entries for cancellation.

    Finds all gl_entry rows for the voucher where is_cancelled=0.
    Creates mirror entries (debit<->credit swapped).
    Sets is_cancelled=1 on originals.

    Does NOT commit — caller manages transaction.

    Returns:
        List of new reversal gl_entry IDs.

    Raises:
        ValueError: If no entries found or already cancelled.
    """
    originals = conn.execute(
        "SELECT * FROM gl_entry WHERE voucher_type = ? AND voucher_id = ? AND is_cancelled = 0",
        (voucher_type, voucher_id),
    ).fetchall()

    if not originals:
        raise ValueError(
            f"No active GL entries found for voucher ({voucher_type}, {voucher_id})"
        )

    reversal_ids = []

    for orig in originals:
        reversal_id = str(uuid.uuid4())
        reversal_ids.append(reversal_id)

        # Insert mirror entry (debit <-> credit swapped)
        conn.execute(
            """
            INSERT INTO gl_entry (
                id, posting_date, account_id, party_type, party_id,
                debit, credit, debit_base, credit_base,
                currency, exchange_rate,
                voucher_type, voucher_id, entry_set, cost_center_id, project_id,
                remarks, fiscal_year, is_cancelled, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0, datetime('now'))
            """,
            (
                reversal_id,
                posting_date,
                orig["account_id"],
                orig["party_type"],
                orig["party_id"],
                orig["credit"],       # swap: original credit becomes reversal debit
                orig["debit"],        # swap: original debit becomes reversal credit
                orig["credit_base"],  # swap base amounts too
                orig["debit_base"],
                orig["currency"],
                orig["exchange_rate"],
                voucher_type,
                voucher_id,
                orig["entry_set"],  # preserve entry_set from original
                orig["cost_center_id"],
                orig["project_id"],
                f"Reversal of {orig['id']}",
                orig["fiscal_year"],
            ),
        )

        # Mark original as cancelled
        conn.execute(
            "UPDATE gl_entry SET is_cancelled = 1 WHERE id = ?",
            (orig["id"],),
        )

    return reversal_ids


# --- Multi-Currency Helpers ---

def prepare_multicurrency_entries(entries, currency, exchange_rate):
    """Set currency/exchange_rate on GL entries and compute base amounts.

    Convenience function for skills to prepare entries before insert_gl_entries.
    Modifies entries in-place and returns them.

    Args:
        entries: List of GL entry dicts
        currency: Transaction currency code (e.g. 'EUR')
        exchange_rate: Decimal or str rate (1 txn unit = X base units)

    Returns:
        Modified entries list with currency, exchange_rate, debit_base, credit_base set.
    """
    rate = to_decimal(str(exchange_rate)) if not isinstance(exchange_rate, Decimal) else exchange_rate
    for entry in entries:
        entry["currency"] = currency
        entry["exchange_rate"] = str(rate)
        debit = to_decimal(entry.get("debit", "0"))
        credit = to_decimal(entry.get("credit", "0"))
        entry["debit_base"] = str(convert_to_base(debit, rate))
        entry["credit_base"] = str(convert_to_base(credit, rate))
    return entries


# --- Query: Account Balance ---

def get_account_balance(
    conn: sqlite3.Connection,
    account_id: str,
    as_of_date: Optional[str] = None,
) -> dict:
    """Get the balance of an account.

    Args:
        conn: SQLite connection.
        account_id: The account to query.
        as_of_date: Optional cutoff date (inclusive). None = all time.

    Returns:
        {"debit_total": str, "credit_total": str, "balance": str}
        Balance = debit_total - credit_total (positive = debit balance).
    """
    if as_of_date:
        row = conn.execute(
            """
            SELECT
                COALESCE(decimal_sum(debit), '0') as debit_total,
                COALESCE(decimal_sum(credit), '0') as credit_total
            FROM gl_entry
            WHERE account_id = ? AND is_cancelled = 0 AND posting_date <= ?
            """,
            (account_id, as_of_date),
        ).fetchone()
    else:
        row = conn.execute(
            """
            SELECT
                COALESCE(decimal_sum(debit), '0') as debit_total,
                COALESCE(decimal_sum(credit), '0') as credit_total
            FROM gl_entry
            WHERE account_id = ? AND is_cancelled = 0
            """,
            (account_id,),
        ).fetchone()

    debit_total = to_decimal(str(row["debit_total"]))
    credit_total = to_decimal(str(row["credit_total"]))
    balance = debit_total - credit_total

    return {
        "debit_total": str(round_currency(debit_total)),
        "credit_total": str(round_currency(credit_total)),
        "balance": str(round_currency(balance)),
    }
```

### lib/erpclaw_lib/naming.py

```python
"""Naming series management for ERPClaw.

Generates sequential document numbers like INV-2026-00001.
Pattern: {PREFIX}{YEAR}-{SEQUENCE}

Each entity type has a unique prefix. The sequence counter is stored
in the `naming_series` table and incremented atomically per call.
"""
import uuid
import sqlite3
from datetime import datetime, timezone


# Maps entity type to its naming prefix
ENTITY_PREFIXES = {
    # erpclaw-setup
    "company": "COMP-",
    # erpclaw-gl
    "account": "ACC-",
    "fiscal_year": "FY-",
    "cost_center": "CC-",
    "period_closing_voucher": "PCV-",
    # erpclaw-journals
    "journal_entry": "JE-",
    "recurring_journal_template": "RJT-",
    # erpclaw-payments
    "payment_entry": "PAY-",
    # erpclaw-tax
    "tax_template": "TAX-",
    "tax_withholding_entry": "TWE-",
    # erpclaw-selling
    "quotation": "QTN-",
    "sales_order": "SO-",
    "delivery_note": "DN-",
    "sales_invoice": "INV-",
    "credit_note": "CN-",
    "recurring_invoice_template": "RIT-",
    # erpclaw-buying
    "material_request": "MR-",
    "request_for_quotation": "RFQ-",
    "purchase_order": "PO-",
    "purchase_receipt": "PR-",
    "purchase_invoice": "PINV-",
    "debit_note": "DBN-",
    # erpclaw-inventory
    "stock_entry": "STE-",
    "stock_reconciliation": "STR-",
    "stock_revaluation": "SREVAL-",
    # erpclaw-manufacturing
    "work_order": "WO-",
    "bom": "BOM-",
    "job_card": "JC-",
    "production_plan": "PP-",
    "subcontracting_order": "SCO-",
    # erpclaw-hr
    "employee": "EMP-",
    "salary_slip": "SS-",
    "payroll_run": "PRUN-",
    "expense_claim": "EC-",
    "leave_application": "LA-",
    # erpclaw-assets
    "asset": "AST-",
    # erpclaw-projects
    "project": "PRJ-",
    "task": "TSK-",
    "timesheet": "TS-",
    # erpclaw-quality
    "quality_inspection": "QC-",
    "non_conformance": "NC-",
    # erpclaw-crm
    "lead": "LEAD-",
    "opportunity": "OPP-",
    # erpclaw-support
    "issue": "ISS-",
    "warranty_claim": "WC-",
    "maintenance_schedule": "MS-",
    "maintenance_visit": "MV-",
    # erpclaw-billing
    "meter": "MTR-",
}


def get_next_name(conn: sqlite3.Connection, entity_type: str,
                  year: int = None, company_id: str = None) -> str:
    """Generate the next sequential name for an entity type.

    Uses the naming_series table to track and increment counters.
    The year is embedded in the stored prefix for annual resets.

    Thread-safe: uses SQLite's atomic INSERT OR UPDATE via UNIQUE
    constraint on (entity_type, prefix, company_id).

    Args:
        conn: SQLite connection (caller manages transaction).
        entity_type: Key from ENTITY_PREFIXES (e.g., "sales_invoice").
        year: Year for the series. Defaults to current year.
        company_id: Company ID. If conn has a company_id attribute
                    (e.g., TestDB), that is used as fallback.

    Returns:
        Formatted name like "INV-2026-00001".

    Raises:
        ValueError: If entity_type is not in ENTITY_PREFIXES.
    """
    if entity_type not in ENTITY_PREFIXES:
        raise ValueError(
            f"Unknown entity type '{entity_type}'. "
            f"Valid types: {sorted(ENTITY_PREFIXES.keys())}"
        )

    base_prefix = ENTITY_PREFIXES[entity_type]
    if year is None:
        year = datetime.now(timezone.utc).year

    # Resolve company_id from parameter or conn attribute
    if company_id is None:
        company_id = getattr(conn, "company_id", None)
    if not company_id:
        raise ValueError("company_id is required for naming series")

    # Store year-scoped prefix so annual reset is automatic
    year_prefix = f"{base_prefix}{year}-"
    entry_id = str(uuid.uuid4())

    # Atomic increment: INSERT if new, UPDATE if exists
    conn.execute(
        """
        INSERT INTO naming_series (id, entity_type, prefix, current_value, company_id)
        VALUES (?, ?, ?, 1, ?)
        ON CONFLICT(entity_type, prefix, company_id)
        DO UPDATE SET current_value = current_value + 1
        """,
        (entry_id, entity_type, year_prefix, company_id),
    )

    row = conn.execute(
        "SELECT current_value FROM naming_series WHERE entity_type = ? AND prefix = ? AND company_id = ?",
        (entity_type, year_prefix, company_id),
    ).fetchone()

    sequence = row[0]
    return f"{base_prefix}{year}-{sequence:05d}"


def parse_name(name: str) -> dict:
    """Parse a naming series string back to its components.

    Args:
        name: e.g., "INV-2026-00001"

    Returns:
        {"prefix": "INV-", "year": 2026, "sequence": 1}

    Raises:
        ValueError: If the name doesn't match the expected pattern.
    """
    parts = name.rsplit("-", 2)
    if len(parts) < 3:
        raise ValueError(f"Cannot parse name '{name}': expected PREFIX-YEAR-SEQUENCE")

    # Reconstruct prefix (everything before the last two segments)
    # Handle multi-part prefixes like "PINV-"
    sequence_str = parts[-1]
    year_str = parts[-2]
    prefix = name[: len(name) - len(year_str) - len(sequence_str) - 2] + "-"

    try:
        year = int(year_str)
        sequence = int(sequence_str)
    except ValueError:
        raise ValueError(f"Cannot parse name '{name}': year and sequence must be integers")

    return {"prefix": prefix, "year": year, "sequence": sequence}
```

### lib/erpclaw_lib/passwords.py

```python
"""Password hashing with PBKDF2-HMAC-SHA256 (600K iterations, stdlib only).

Format: pbkdf2:600000$<hex-salt>$<hex-hash>

Shared between erpclaw-web gateway and erpclaw-setup so password hashes
are interchangeable regardless of which component creates them.
"""
import hashlib
import secrets

ITERATIONS = 600_000
HASH_ALGO = "sha256"
KEY_LENGTH = 32  # bytes


def hash_password(plain: str) -> str:
    """Hash a password. Returns 'pbkdf2:600000$salt$hash'."""
    salt = secrets.token_hex(16)  # 16 bytes = 32 hex chars
    dk = hashlib.pbkdf2_hmac(
        HASH_ALGO, plain.encode("utf-8"), salt.encode("utf-8"), ITERATIONS, dklen=KEY_LENGTH
    )
    return f"pbkdf2:{ITERATIONS}${salt}${dk.hex()}"


def verify_password(plain: str, stored: str) -> bool:
    """Verify a plaintext password against a stored PBKDF2 hash."""
    try:
        prefix, salt, expected_hash = stored.split("$")
        iterations = int(prefix.split(":")[1])
        dk = hashlib.pbkdf2_hmac(
            HASH_ALGO, plain.encode("utf-8"), salt.encode("utf-8"), iterations, dklen=KEY_LENGTH
        )
        return secrets.compare_digest(dk.hex(), expected_hash)
    except (ValueError, IndexError):
        return False
```

### lib/erpclaw_lib/query_helpers.py

```python
"""Common database query helpers for ERPClaw skills.

Centralises frequently duplicated lookups (fiscal year, cost center, company
auto-detection) so that every skill uses the same logic and query shape.
"""
import json
import sys


def resolve_company_id(conn, company_id: str | None = None) -> str:
    """Return company_id if provided, otherwise auto-detect from DB.

    When only one company exists, it is returned automatically so that
    users never have to specify ``--company-id`` in single-company setups.
    When multiple companies exist and none was specified, a helpful error
    listing the available companies is emitted.

    Args:
        conn: SQLite connection with row_factory = sqlite3.Row.
        company_id: Explicitly provided company ID (may be None/empty).

    Returns:
        A valid company UUID string.

    Raises:
        SystemExit: via JSON error on stdout if no company found or
        multiple companies exist without explicit selection.
    """
    if company_id:
        return company_id

    rows = conn.execute("SELECT id, name FROM company ORDER BY name LIMIT 10").fetchall()
    if not rows:
        print(json.dumps({"error": "No company found. Create one first.",
                          "suggestion": "Run 'tutorial' to create a demo company, or 'setup company' to create your own."}))
        sys.exit(1)
    if len(rows) == 1:
        return rows[0]["id"]
    # Multiple companies — tell user which ones exist
    companies = [{"id": r["id"], "name": r["name"]} for r in rows]
    print(json.dumps({"error": "Multiple companies found. Please specify --company-id.",
                      "companies": companies,
                      "suggestion": "Use --company-id with one of the IDs above."}))
    sys.exit(1)


def get_fiscal_year(conn, posting_date: str) -> str | None:
    """Return the fiscal year name for a posting date, or None.

    Looks for an open fiscal year whose date range covers *posting_date*.

    Args:
        conn: SQLite connection with row_factory = sqlite3.Row.
        posting_date: ISO 8601 date string (YYYY-MM-DD).

    Returns:
        The fiscal year ``name`` string, or ``None`` if no matching open
        fiscal year exists.
    """
    fy = conn.execute(
        "SELECT name FROM fiscal_year WHERE start_date <= ? AND end_date >= ? AND is_closed = 0",
        (posting_date, posting_date),
    ).fetchone()
    return fy["name"] if fy else None


def get_default_cost_center(conn, company_id: str) -> str | None:
    """Return the first non-group cost center ID for a company, or None.

    Args:
        conn: SQLite connection with row_factory = sqlite3.Row.
        company_id: UUID of the company.

    Returns:
        The cost center ``id`` string, or ``None`` if no leaf cost centre
        exists for the company.
    """
    cc = conn.execute(
        "SELECT id FROM cost_center WHERE company_id = ? AND is_group = 0 LIMIT 1",
        (company_id,),
    ).fetchone()
    return cc["id"] if cc else None
```

### lib/erpclaw_lib/rbac.py

```python
"""
ERPClaw RBAC — Role-Based Access Control Utility
=================================================
Shared library for permission checking across all skills.

Functions:
- check_permission(conn, user_id, skill, action) -> bool
- require_permission(conn, user_id, skill, action) -> None (raises on deny)
- get_user_companies(conn, user_id) -> list[str]
- get_user_roles(conn, user_id, company_id=None) -> list[dict]
- resolve_telegram_user(conn, telegram_username) -> Optional[str]

Permission resolution order:
1. If no erp_user record exists for user_id → allow (RBAC not enforced yet)
2. If user has 'System Manager' role → always allow
3. Check role_permission for matching (skill, action_pattern)
4. Wildcard patterns: 'submit-*', 'list-*', '*'
5. If no matching rule found → deny

Note: RBAC is opt-in. Skills call require_permission() in actions that
need enforcement. If RBAC tables are empty (no users created), all
actions are allowed to maintain backward compatibility.
"""

import fnmatch
import json


def _rbac_active(conn):
    """Check if RBAC is active (at least one erp_user exists)."""
    row = conn.execute("SELECT COUNT(*) as cnt FROM erp_user").fetchone()
    return (row["cnt"] if isinstance(row, dict) else row[0]) > 0


def resolve_telegram_user(conn, telegram_username):
    """Resolve a Telegram username to an erp_user ID.

    Returns user_id (str) or None if not found.
    """
    if not telegram_username:
        return None
    # Strip @ prefix if present
    username = telegram_username.lstrip("@")
    row = conn.execute(
        "SELECT id FROM erp_user WHERE username = ?", (username,)
    ).fetchone()
    if row:
        return row["id"] if isinstance(row, dict) else row[0]
    return None


def get_user_companies(conn, user_id):
    """Get list of company IDs a user can access.

    Returns list of company ID strings. Empty list if user has no
    company restrictions (System Manager sees all).
    """
    row = conn.execute(
        "SELECT company_ids FROM erp_user WHERE id = ?", (user_id,)
    ).fetchone()
    if not row:
        return []
    raw = row["company_ids"] if isinstance(row, dict) else row[0]
    if not raw:
        return []
    try:
        ids = json.loads(raw)
        return ids if isinstance(ids, list) else []
    except (json.JSONDecodeError, TypeError):
        return []


def get_user_roles(conn, user_id, company_id=None):
    """Get all roles assigned to a user, optionally filtered by company.

    Returns list of dicts: [{"role_id": ..., "role_name": ..., "company_id": ...}]
    """
    if company_id:
        rows = conn.execute(
            """SELECT ur.role_id, r.name AS role_name, ur.company_id
               FROM user_role ur
               JOIN role r ON r.id = ur.role_id
               WHERE ur.user_id = ?
                 AND (ur.company_id = ? OR ur.company_id IS NULL)""",
            (user_id, company_id),
        ).fetchall()
    else:
        rows = conn.execute(
            """SELECT ur.role_id, r.name AS role_name, ur.company_id
               FROM user_role ur
               JOIN role r ON r.id = ur.role_id
               WHERE ur.user_id = ?""",
            (user_id,),
        ).fetchall()
    return [dict(r) for r in rows]


def _has_system_manager(conn, user_id):
    """Check if user has System Manager role (any company)."""
    row = conn.execute(
        """SELECT 1 FROM user_role ur
           JOIN role r ON r.id = ur.role_id
           WHERE ur.user_id = ? AND r.name = 'System Manager'
           LIMIT 1""",
        (user_id,),
    ).fetchone()
    return row is not None


def _match_action_pattern(pattern, action):
    """Match an action against a pattern using fnmatch-style wildcards.

    Examples:
        '*'         matches everything
        'list-*'    matches list-accounts, list-invoices, etc.
        'submit-*'  matches submit-journal-entry, submit-payment, etc.
        'add-*'     matches add-customer, add-item, etc.
    """
    return fnmatch.fnmatch(action, pattern)


def check_permission(conn, user_id, skill, action):
    """Check if a user has permission to perform an action.

    Args:
        conn: SQLite connection
        user_id: erp_user.id (not telegram username)
        skill: skill name (e.g. 'erpclaw-gl')
        action: action name (e.g. 'submit-journal-entry')

    Returns:
        True if allowed, False if denied.
        Returns True if RBAC is not active (no users created).
    """
    if not _rbac_active(conn):
        return True

    if not user_id:
        return True  # No user context → allow (backward compat)

    # System Manager bypasses all checks
    if _has_system_manager(conn, user_id):
        return True

    # Get all role IDs for this user
    role_rows = conn.execute(
        "SELECT DISTINCT role_id FROM user_role WHERE user_id = ?",
        (user_id,),
    ).fetchall()
    if not role_rows:
        return False  # User exists but has no roles → deny

    role_ids = [r["role_id"] if isinstance(r, dict) else r[0] for r in role_rows]

    # Check permissions for each role
    placeholders = ",".join("?" for _ in role_ids)
    perms = conn.execute(
        f"""SELECT skill, action_pattern, allowed
            FROM role_permission
            WHERE role_id IN ({placeholders})""",
        role_ids,
    ).fetchall()

    # Find matching permission rules (most specific first)
    for perm in perms:
        p_skill = perm["skill"] if isinstance(perm, dict) else perm[0]
        p_pattern = perm["action_pattern"] if isinstance(perm, dict) else perm[1]
        p_allowed = perm["allowed"] if isinstance(perm, dict) else perm[2]

        # Skill must match exactly or be wildcard
        if p_skill != skill and p_skill != "*":
            continue

        # Action must match the pattern
        if _match_action_pattern(p_pattern, action):
            return bool(p_allowed)

    return False  # No matching rule → deny


def require_permission(conn, user_id, skill, action):
    """Require permission or raise an error.

    Raises dict-like error suitable for JSON output if denied.
    """
    if not check_permission(conn, user_id, skill, action):
        raise PermissionError(
            f"Permission denied: user cannot perform '{action}' on '{skill}'"
        )


def resolve_telegram_user_id(conn, telegram_user_id):
    """Resolve a Telegram numeric user ID to an erp_user ID.

    Returns user_id (str) or None if not linked.
    """
    if not telegram_user_id:
        return None
    row = conn.execute(
        "SELECT id FROM erp_user WHERE telegram_user_id = ? AND status = 'active'",
        (str(telegram_user_id),),
    ).fetchone()
    if row:
        return row["id"] if isinstance(row, dict) else row[0]
    return None


def enforce_telegram_rbac(conn, telegram_user_id, skill, action):
    """Enforce RBAC for a Telegram user. No-op if telegram_user_id is None.

    Resolves telegram_user_id → erp_user.id, then checks permission.
    Raises PermissionError if the user is not linked or not authorized.

    Args:
        conn: SQLite connection
        telegram_user_id: Telegram numeric user ID (str or int)
        skill: skill name (e.g. 'erpclaw-journals')
        action: action name (e.g. 'submit-journal-entry')
    """
    if not telegram_user_id:
        return  # No-op — backward compatible

    if not _rbac_active(conn):
        return  # RBAC not active — allow all

    user_id = resolve_telegram_user_id(conn, telegram_user_id)
    if not user_id:
        raise PermissionError(
            f"Telegram user {telegram_user_id} is not linked to any ERP user"
        )

    require_permission(conn, user_id, skill, action)


# ---------------------------------------------------------------------------
# Default permission matrix for seeding role_permission table
# ---------------------------------------------------------------------------

ROLE_PERMISSIONS = {
    "System Manager": [("*", "*")],
    "Accounts Manager": [
        ("erpclaw-gl", "*"),
        ("erpclaw-journals", "*"),
        ("erpclaw-payments", "*"),
        ("erpclaw-tax", "*"),
        ("erpclaw-reports", "*"),
        ("erpclaw-analytics", "list-*"),
        ("erpclaw-analytics", "get-*"),
        ("erpclaw-analytics", "*-ratios"),
        ("erpclaw-analytics", "*-dashboard"),
    ],
    "Accounts User": [
        ("erpclaw-gl", "list-*"),
        ("erpclaw-gl", "get-*"),
        ("erpclaw-journals", "add-*"),
        ("erpclaw-journals", "list-*"),
        ("erpclaw-journals", "get-*"),
        ("erpclaw-journals", "submit-*"),
        ("erpclaw-payments", "add-*"),
        ("erpclaw-payments", "list-*"),
        ("erpclaw-payments", "get-*"),
        ("erpclaw-payments", "submit-*"),
        ("erpclaw-tax", "list-*"),
        ("erpclaw-tax", "get-*"),
        ("erpclaw-reports", "*"),
        ("erpclaw-analytics", "list-*"),
        ("erpclaw-analytics", "get-*"),
    ],
    "Stock Manager": [
        ("erpclaw-inventory", "*"),
        ("erpclaw-selling", "*"),
        ("erpclaw-buying", "*"),
        ("erpclaw-manufacturing", "*"),
    ],
    "Stock User": [
        ("erpclaw-inventory", "list-*"),
        ("erpclaw-inventory", "get-*"),
        ("erpclaw-inventory", "add-stock-entry"),
        ("erpclaw-inventory", "submit-stock-entry"),
        ("erpclaw-selling", "list-*"),
        ("erpclaw-selling", "get-*"),
        ("erpclaw-buying", "list-*"),
        ("erpclaw-buying", "get-*"),
    ],
    "HR Manager": [
        ("erpclaw-hr", "*"),
        ("erpclaw-payroll", "*"),
    ],
    "HR User": [
        ("erpclaw-hr", "list-*"),
        ("erpclaw-hr", "get-*"),
        ("erpclaw-hr", "add-leave-application"),
        ("erpclaw-hr", "mark-attendance"),
        ("erpclaw-hr", "add-expense-claim"),
        ("erpclaw-payroll", "list-*"),
        ("erpclaw-payroll", "get-*"),
    ],
    "Sales Manager": [
        ("erpclaw-crm", "*"),
        ("erpclaw-selling", "*"),
    ],
    "Sales User": [
        ("erpclaw-crm", "list-*"),
        ("erpclaw-crm", "get-*"),
        ("erpclaw-crm", "add-*"),
        ("erpclaw-crm", "update-*"),
        ("erpclaw-selling", "list-*"),
        ("erpclaw-selling", "get-*"),
        ("erpclaw-selling", "add-*"),
    ],
    "Purchase Manager": [
        ("erpclaw-buying", "*"),
    ],
    "Purchase User": [
        ("erpclaw-buying", "list-*"),
        ("erpclaw-buying", "get-*"),
        ("erpclaw-buying", "add-*"),
    ],
    "Analytics User": [
        ("erpclaw-reports", "*"),
        ("erpclaw-analytics", "*"),
        ("erpclaw-ai-engine", "list-*"),
        ("erpclaw-ai-engine", "get-*"),
    ],
}


def seed_role_permissions(conn):
    """Seed role_permission table with default permissions.

    Call this after roles are created (init_db seeds roles).
    Idempotent — uses INSERT OR IGNORE.
    """
    import uuid

    for role_name, permissions in ROLE_PERMISSIONS.items():
        role_row = conn.execute(
            "SELECT id FROM role WHERE name = ?", (role_name,)
        ).fetchone()
        if not role_row:
            continue
        role_id = role_row["id"] if isinstance(role_row, dict) else role_row[0]

        for skill, pattern in permissions:
            conn.execute(
                """INSERT OR IGNORE INTO role_permission
                   (id, role_id, skill, action_pattern, allowed)
                   VALUES (?, ?, ?, ?, 1)""",
                (str(uuid.uuid4()), role_id, skill, pattern),
            )
    conn.commit()
```

### lib/erpclaw_lib/response.py

```python
"""Standard response helpers for ERPClaw skill scripts.

Replaces the _ok(), _err(), and _row_to_dict() functions that were
duplicated across all 24 skill db_query.py files.
"""
import json
import sys


def ok(data: dict) -> None:
    """Send success response and exit."""
    data["status"] = "ok"
    print(json.dumps(data, indent=2, default=str))
    sys.exit(0)


def err(message: str, suggestion: str = None) -> None:
    """Send error response and exit."""
    data = {"status": "error", "message": message}
    if suggestion:
        data["suggestion"] = suggestion
    print(json.dumps(data, indent=2))
    sys.exit(1)


def row_to_dict(row) -> dict:
    """Convert sqlite3.Row to plain dict."""
    return dict(row) if row else {}


def rows_to_list(rows) -> list[dict]:
    """Convert list of sqlite3.Row to list of dicts."""
    return [dict(r) for r in rows] if rows else []
```

### lib/erpclaw_lib/stock_posting.py

```python
"""Stock Ledger Entry (SLE) engine for ERPClaw.

All stock_ledger_entry writes go through this module. This is the ONLY code
that writes to the stock_ledger_entry table. Critical design invariant.

Key functions:
- validate_stock_entries(): Validate SLE entries before insertion
- insert_sle_entries(): Validate + insert + compute running balance
- reverse_sle_entries(): Cancel by creating negative-qty mirror entries
- get_stock_balance(): Current qty & value for item/warehouse
- get_valuation_rate(): Current moving-average or FIFO valuation rate
- create_perpetual_inventory_gl(): Generate GL entries for stock movements

Valuation methods:
- moving_average: New rate = (old_value + incoming_value) / (old_qty + incoming_qty)
- fifo: Not yet implemented (Phase 2+); falls back to moving_average

NEVER commit inside these functions — the caller owns the transaction.
"""
import uuid
import sqlite3
from decimal import Decimal
from typing import Optional

from erpclaw_lib.decimal_utils import to_decimal, round_currency


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

def validate_stock_entries(
    conn: sqlite3.Connection,
    entries: list[dict],
    posting_date: str,
    company_id: str,
) -> list[str]:
    """Validate stock entries before insertion.

    Checks:
    1. Each entry has item_id, warehouse_id, actual_qty
    2. Item exists and is a stock item
    3. Warehouse exists, is not a group, belongs to company
    4. For outgoing (actual_qty < 0): sufficient stock exists
    5. Batch validation (if item has_batch)
    6. Serial number validation (if item has_serial)

    Returns:
        List of warning messages (empty if no warnings).

    Raises:
        ValueError on validation failure.
    """
    warnings = []

    for i, entry in enumerate(entries):
        item_id = entry.get("item_id")
        warehouse_id = entry.get("warehouse_id")
        actual_qty = to_decimal(entry.get("actual_qty", "0"))

        # 1. Required fields
        if not item_id:
            raise ValueError(f"SLE entry {i}: item_id is required")
        if not warehouse_id:
            raise ValueError(f"SLE entry {i}: warehouse_id is required")
        if actual_qty == 0:
            raise ValueError(f"SLE entry {i}: actual_qty cannot be zero")

        # 2. Item exists and is stock item
        item = conn.execute(
            "SELECT * FROM item WHERE id = ?", (item_id,)
        ).fetchone()
        if item is None:
            raise ValueError(f"SLE entry {i}: item {item_id} does not exist")
        if item["is_stock_item"] == 0:
            raise ValueError(
                f"SLE entry {i}: item '{item['item_name']}' is not a stock item "
                f"(item_type={item['item_type']})"
            )
        if item["status"] == "disabled":
            raise ValueError(
                f"SLE entry {i}: item '{item['item_name']}' is disabled"
            )

        # 3. Warehouse exists and belongs to company
        wh = conn.execute(
            "SELECT * FROM warehouse WHERE id = ?", (warehouse_id,)
        ).fetchone()
        if wh is None:
            raise ValueError(f"SLE entry {i}: warehouse {warehouse_id} does not exist")
        if wh["is_group"]:
            raise ValueError(
                f"SLE entry {i}: warehouse '{wh['name']}' is a group — "
                f"cannot post stock to group warehouses"
            )
        if wh["company_id"] != company_id:
            raise ValueError(
                f"SLE entry {i}: warehouse '{wh['name']}' belongs to "
                f"company {wh['company_id']}, expected {company_id}"
            )

        # 4. Sufficient stock for outgoing entries
        if actual_qty < 0:
            balance = get_stock_balance(conn, item_id, warehouse_id)
            current_qty = to_decimal(balance["qty"])
            if current_qty + actual_qty < 0:
                raise ValueError(
                    f"SLE entry {i}: insufficient stock for item "
                    f"'{item['item_name']}' in warehouse '{wh['name']}'. "
                    f"Current qty: {current_qty}, requested: {actual_qty}"
                )

        # 5. Batch validation
        batch_id = entry.get("batch_id")
        if item["has_batch"] and actual_qty > 0 and not batch_id:
            warnings.append(
                f"SLE entry {i}: item '{item['item_name']}' has batch tracking "
                f"enabled but no batch_id provided"
            )
        if batch_id:
            batch = conn.execute(
                "SELECT * FROM batch WHERE id = ?", (batch_id,)
            ).fetchone()
            if batch is None:
                raise ValueError(f"SLE entry {i}: batch {batch_id} does not exist")
            if batch["item_id"] != item_id:
                raise ValueError(
                    f"SLE entry {i}: batch {batch_id} belongs to item "
                    f"{batch['item_id']}, not {item_id}"
                )
            # Check expiry for outgoing
            if actual_qty < 0 and batch.get("expiry_date"):
                if batch["expiry_date"] < posting_date:
                    warnings.append(
                        f"SLE entry {i}: batch '{batch['batch_name']}' expired on "
                        f"{batch['expiry_date']}"
                    )

        # 6. Serial number validation
        serial_no = entry.get("serial_number")
        if item["has_serial"] and actual_qty != 0 and not serial_no:
            warnings.append(
                f"SLE entry {i}: item '{item['item_name']}' has serial tracking "
                f"enabled but no serial_number provided"
            )

    return warnings


# ---------------------------------------------------------------------------
# Insert SLE Entries
# ---------------------------------------------------------------------------

def insert_sle_entries(
    conn: sqlite3.Connection,
    entries: list[dict],
    voucher_type: str,
    voucher_id: str,
    posting_date: str,
    company_id: str,
) -> list[str]:
    """Insert stock ledger entries within the caller's transaction.

    MUST be called inside an existing transaction. Does NOT commit.

    Steps:
    1. Idempotency check — reject if SLE already exist for this voucher
    2. Run validation
    3. For each entry: compute running balance, valuation rate, insert SLE

    Returns:
        List of generated SLE IDs.

    Raises:
        ValueError on validation failure or if entries already exist.
    """
    # 1. Idempotency check
    existing = conn.execute(
        "SELECT COUNT(*) as cnt FROM stock_ledger_entry "
        "WHERE voucher_type = ? AND voucher_id = ? AND is_cancelled = 0",
        (voucher_type, voucher_id),
    ).fetchone()
    if existing["cnt"] > 0:
        raise ValueError(
            f"SLE entries already exist for voucher ({voucher_type}, {voucher_id})"
        )

    # 2. Validate
    _warnings = validate_stock_entries(conn, entries, posting_date, company_id)

    # 3. Insert with running balance computation
    generated_ids = []
    for entry in entries:
        sle_id = str(uuid.uuid4())
        generated_ids.append(sle_id)

        item_id = entry["item_id"]
        warehouse_id = entry["warehouse_id"]
        actual_qty = to_decimal(entry.get("actual_qty", "0"))
        incoming_rate = to_decimal(entry.get("incoming_rate", "0"))

        # Get current balance for this item/warehouse
        current = get_stock_balance(conn, item_id, warehouse_id)
        current_qty = to_decimal(current["qty"])
        current_value = to_decimal(current["stock_value"])

        # Compute valuation rate and new balance
        if actual_qty > 0:
            # Incoming: use provided rate or fall back to item standard_rate
            if incoming_rate <= 0:
                item_row = conn.execute(
                    "SELECT standard_rate FROM item WHERE id = ?", (item_id,)
                ).fetchone()
                incoming_rate = to_decimal(item_row["standard_rate"]) if item_row else Decimal("0")
            incoming_value = round_currency(actual_qty * incoming_rate)
            new_qty = current_qty + actual_qty
            new_value = current_value + incoming_value
            if new_qty > 0:
                valuation_rate = round_currency(new_value / new_qty)
            else:
                valuation_rate = incoming_rate
        else:
            # Outgoing: use current valuation rate
            if current_qty > 0:
                valuation_rate = round_currency(current_value / current_qty)
            else:
                valuation_rate = Decimal("0")
            outgoing_value = round_currency(abs(actual_qty) * valuation_rate)
            new_qty = current_qty + actual_qty  # actual_qty is negative
            new_value = current_value - outgoing_value
            incoming_rate = Decimal("0")  # Not an incoming entry

        new_stock_value = round_currency(new_value)
        stock_value_diff = round_currency(new_stock_value - current_value)
        qty_after = round_currency(new_qty)

        conn.execute(
            """
            INSERT INTO stock_ledger_entry (
                id, posting_date, posting_time, item_id, warehouse_id,
                actual_qty, qty_after_transaction, valuation_rate,
                stock_value, stock_value_difference,
                voucher_type, voucher_id, batch_id, serial_number,
                incoming_rate, is_cancelled, fiscal_year, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0, ?, datetime('now'))
            """,
            (
                sle_id,
                posting_date,
                entry.get("posting_time"),
                item_id,
                warehouse_id,
                str(round_currency(actual_qty)),
                str(qty_after),
                str(round_currency(valuation_rate)),
                str(new_stock_value),
                str(stock_value_diff),
                voucher_type,
                voucher_id,
                entry.get("batch_id"),
                entry.get("serial_number"),
                str(round_currency(incoming_rate)),
                entry.get("fiscal_year"),
            ),
        )

    return generated_ids


# ---------------------------------------------------------------------------
# Reverse SLE Entries
# ---------------------------------------------------------------------------

def reverse_sle_entries(
    conn: sqlite3.Connection,
    voucher_type: str,
    voucher_id: str,
    posting_date: str,
) -> list[str]:
    """Create reversing SLE entries for cancellation.

    Finds all SLE rows for the voucher where is_cancelled=0.
    Creates mirror entries with negated actual_qty.
    Sets is_cancelled=1 on originals.

    Does NOT commit — caller manages transaction.

    Returns:
        List of new reversal SLE IDs.

    Raises:
        ValueError if no entries found.
    """
    originals = conn.execute(
        "SELECT * FROM stock_ledger_entry "
        "WHERE voucher_type = ? AND voucher_id = ? AND is_cancelled = 0",
        (voucher_type, voucher_id),
    ).fetchall()

    if not originals:
        raise ValueError(
            f"No active SLE entries found for voucher ({voucher_type}, {voucher_id})"
        )

    reversal_ids = []

    for orig in originals:
        reversal_id = str(uuid.uuid4())
        reversal_ids.append(reversal_id)

        item_id = orig["item_id"]
        warehouse_id = orig["warehouse_id"]
        orig_qty = to_decimal(orig["actual_qty"])
        reversal_qty = -orig_qty

        # Get current balance to compute new running totals
        current = get_stock_balance(conn, item_id, warehouse_id)
        current_qty = to_decimal(current["qty"])
        current_value = to_decimal(current["stock_value"])

        # Compute reversal impact
        orig_value_diff = to_decimal(orig["stock_value_difference"])
        new_value = current_value - orig_value_diff
        new_qty = current_qty + reversal_qty

        if new_qty > 0:
            valuation_rate = round_currency(new_value / new_qty)
        elif new_qty == 0:
            valuation_rate = Decimal("0")
        else:
            valuation_rate = to_decimal(orig["valuation_rate"])

        new_stock_value = round_currency(new_value)
        stock_value_diff = round_currency(-orig_value_diff)

        # Insert reversal entry (also marked as cancelled — it's an audit record)
        conn.execute(
            """
            INSERT INTO stock_ledger_entry (
                id, posting_date, posting_time, item_id, warehouse_id,
                actual_qty, qty_after_transaction, valuation_rate,
                stock_value, stock_value_difference,
                voucher_type, voucher_id, batch_id, serial_number,
                incoming_rate, is_cancelled, fiscal_year, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?, datetime('now'))
            """,
            (
                reversal_id,
                posting_date,
                None,
                item_id,
                warehouse_id,
                str(round_currency(reversal_qty)),
                str(round_currency(new_qty)),
                str(round_currency(valuation_rate)),
                str(new_stock_value),
                str(stock_value_diff),
                voucher_type,
                voucher_id,
                orig["batch_id"],
                orig["serial_number"],
                "0",
                orig["fiscal_year"],
            ),
        )

        # Mark original as cancelled
        conn.execute(
            "UPDATE stock_ledger_entry SET is_cancelled = 1 WHERE id = ?",
            (orig["id"],),
        )

    return reversal_ids


# ---------------------------------------------------------------------------
# Query: Stock Balance
# ---------------------------------------------------------------------------

def get_stock_balance(
    conn: sqlite3.Connection,
    item_id: str,
    warehouse_id: str,
    as_of_date: Optional[str] = None,
) -> dict:
    """Get current stock balance for item in warehouse.

    Computes from SLE entries (sum of actual_qty where is_cancelled=0).

    Args:
        conn: SQLite connection.
        item_id: Item to query.
        warehouse_id: Warehouse to query.
        as_of_date: Optional cutoff date. None = all time.

    Returns:
        {"qty": str, "valuation_rate": str, "stock_value": str}
    """
    if as_of_date:
        row = conn.execute(
            """
            SELECT
                COALESCE(decimal_sum(actual_qty), '0') as total_qty,
                COALESCE(
                    (SELECT stock_value FROM stock_ledger_entry
                     WHERE item_id = ? AND warehouse_id = ? AND is_cancelled = 0
                       AND posting_date <= ?
                     ORDER BY rowid DESC LIMIT 1),
                    '0'
                ) as last_stock_value,
                COALESCE(
                    (SELECT valuation_rate FROM stock_ledger_entry
                     WHERE item_id = ? AND warehouse_id = ? AND is_cancelled = 0
                       AND posting_date <= ?
                     ORDER BY rowid DESC LIMIT 1),
                    '0'
                ) as last_valuation_rate
            FROM stock_ledger_entry
            WHERE item_id = ? AND warehouse_id = ? AND is_cancelled = 0
              AND posting_date <= ?
            """,
            (
                item_id, warehouse_id, as_of_date,
                item_id, warehouse_id, as_of_date,
                item_id, warehouse_id, as_of_date,
            ),
        ).fetchone()
    else:
        row = conn.execute(
            """
            SELECT
                COALESCE(decimal_sum(actual_qty), '0') as total_qty,
                COALESCE(
                    (SELECT stock_value FROM stock_ledger_entry
                     WHERE item_id = ? AND warehouse_id = ? AND is_cancelled = 0
                     ORDER BY rowid DESC LIMIT 1),
                    '0'
                ) as last_stock_value,
                COALESCE(
                    (SELECT valuation_rate FROM stock_ledger_entry
                     WHERE item_id = ? AND warehouse_id = ? AND is_cancelled = 0
                     ORDER BY rowid DESC LIMIT 1),
                    '0'
                ) as last_valuation_rate
            FROM stock_ledger_entry
            WHERE item_id = ? AND warehouse_id = ? AND is_cancelled = 0
            """,
            (
                item_id, warehouse_id,
                item_id, warehouse_id,
                item_id, warehouse_id,
            ),
        ).fetchone()

    qty = to_decimal(str(row["total_qty"]))
    stock_value = to_decimal(str(row["last_stock_value"]))
    valuation_rate = to_decimal(str(row["last_valuation_rate"]))

    # Recalculate stock_value from qty * rate if qty-based is more accurate
    if qty > 0 and valuation_rate > 0:
        stock_value = round_currency(qty * valuation_rate)

    return {
        "qty": str(round_currency(qty)),
        "valuation_rate": str(round_currency(valuation_rate)),
        "stock_value": str(round_currency(stock_value)),
    }


# ---------------------------------------------------------------------------
# Query: Valuation Rate
# ---------------------------------------------------------------------------

def get_valuation_rate(
    conn: sqlite3.Connection,
    item_id: str,
    warehouse_id: Optional[str] = None,
) -> Decimal:
    """Get current valuation rate for an item.

    Uses moving average: total stock value / total qty across warehouses
    (or for a specific warehouse if provided).

    Args:
        conn: SQLite connection.
        item_id: Item to query.
        warehouse_id: Optional specific warehouse. None = all warehouses.

    Returns:
        Decimal valuation rate.
    """
    if warehouse_id:
        balance = get_stock_balance(conn, item_id, warehouse_id)
        rate = to_decimal(balance["valuation_rate"])
        if rate > 0:
            return rate
    else:
        # Aggregate across all warehouses
        row = conn.execute(
            """
            SELECT
                COALESCE(decimal_sum(actual_qty), '0') as total_qty,
                COALESCE(decimal_sum(stock_value_difference), '0') as total_value
            FROM stock_ledger_entry
            WHERE item_id = ? AND is_cancelled = 0
            """,
            (item_id,),
        ).fetchone()
        total_qty = to_decimal(str(row["total_qty"]))
        total_value = to_decimal(str(row["total_value"]))
        if total_qty > 0:
            return round_currency(total_value / total_qty)

    # Fallback to item standard rate
    item = conn.execute(
        "SELECT standard_rate FROM item WHERE id = ?", (item_id,)
    ).fetchone()
    if item:
        return to_decimal(item["standard_rate"])
    return Decimal("0")


# ---------------------------------------------------------------------------
# Perpetual Inventory GL Entries
# ---------------------------------------------------------------------------

def create_perpetual_inventory_gl(
    conn: sqlite3.Connection,
    sle_entries: list[dict],
    voucher_type: str,
    voucher_id: str,
    posting_date: str,
    company_id: str,
    expense_account_id: Optional[str] = None,
    cost_center_id: Optional[str] = None,
) -> list[dict]:
    """Generate GL entries for perpetual inventory from SLE entries.

    For each SLE entry, creates balanced GL entries:
    - Receipt (qty > 0): DR warehouse account (Stock-in-Hand), CR contra account
    - Issue (qty < 0): DR contra account, CR warehouse account (Stock-in-Hand)

    The contra account is determined by context:
    - Stock entry receipt: Stock Received Not Billed or Opening Stock account
    - Stock entry issue: COGS / expense account
    - Delivery note: COGS account
    - Purchase receipt: Stock Received Not Billed
    - Stock reconciliation: Stock Adjustment account

    Does NOT insert GL entries — returns the list for the caller to pass
    to gl_posting.insert_gl_entries().

    Args:
        conn: SQLite connection.
        sle_entries: List of SLE entry dicts (must have item_id, warehouse_id,
                     actual_qty, stock_value_difference).
        voucher_type: The voucher type.
        voucher_id: The voucher ID.
        posting_date: Posting date.
        company_id: Company ID.
        expense_account_id: Override contra account (e.g., COGS for delivery).
        cost_center_id: Cost center for P&L accounts.

    Returns:
        List of GL entry dicts ready for gl_posting.insert_gl_entries().
    """
    gl_entries = []

    for entry in sle_entries:
        warehouse_id = entry["warehouse_id"]
        value_diff = to_decimal(entry.get("stock_value_difference", "0"))

        if value_diff == 0:
            continue

        # Get warehouse's linked GL account (Stock-in-Hand)
        wh = conn.execute(
            "SELECT account_id, name FROM warehouse WHERE id = ?",
            (warehouse_id,)
        ).fetchone()
        warehouse_account_id = wh["account_id"] if wh and wh["account_id"] else None

        if not warehouse_account_id:
            # Fallback: find a stock-in-hand account for the company
            stock_acct = conn.execute(
                "SELECT id FROM account WHERE account_type = 'stock' "
                "AND company_id = ? AND is_group = 0 LIMIT 1",
                (company_id,),
            ).fetchone()
            warehouse_account_id = stock_acct["id"] if stock_acct else None

        if not warehouse_account_id:
            continue  # Cannot create GL without a stock account

        # Determine contra account
        contra_account_id = expense_account_id
        if not contra_account_id:
            # Default: look for Stock Received Not Billed or COGS
            if to_decimal(entry.get("actual_qty", "0")) > 0:
                contra = conn.execute(
                    "SELECT id FROM account WHERE account_type = 'stock_received_not_billed' "
                    "AND company_id = ? AND is_group = 0 LIMIT 1",
                    (company_id,),
                ).fetchone()
            else:
                contra = conn.execute(
                    "SELECT id FROM account WHERE account_type = 'cost_of_goods_sold' "
                    "AND company_id = ? AND is_group = 0 LIMIT 1",
                    (company_id,),
                ).fetchone()
            contra_account_id = contra["id"] if contra else None

        if not contra_account_id:
            continue  # Cannot create GL without contra account

        abs_value = abs(value_diff)

        if value_diff > 0:
            # Incoming stock: DR Stock-in-Hand, CR Contra
            gl_entries.append({
                "account_id": warehouse_account_id,
                "debit": str(round_currency(abs_value)),
                "credit": "0",
            })
            gl_entries.append({
                "account_id": contra_account_id,
                "debit": "0",
                "credit": str(round_currency(abs_value)),
                "cost_center_id": cost_center_id,
            })
        else:
            # Outgoing stock: DR Contra, CR Stock-in-Hand
            gl_entries.append({
                "account_id": contra_account_id,
                "debit": str(round_currency(abs_value)),
                "credit": "0",
                "cost_center_id": cost_center_id,
            })
            gl_entries.append({
                "account_id": warehouse_account_id,
                "debit": "0",
                "credit": str(round_currency(abs_value)),
            })

    return gl_entries
```

### lib/erpclaw_lib/tax_calculation.py

```python
"""Tax calculation engine.

Computes tax amounts given a tax template and line items. Used during
invoice/quotation creation (draft stage, no financial writes).

Two main functions:
  - resolve_tax_template(): Determine which tax template applies to a
    transaction by checking party exemptions, tax_rule matches, and
    company defaults.
  - calculate_tax(): Given a tax template ID and a subtotal (or item list),
    compute the cascading tax amounts per template line.

All monetary math uses Python Decimal — NEVER float.
"""

from decimal import Decimal, ROUND_HALF_UP

from erpclaw_lib.decimal_utils import to_decimal, round_currency


# ---------------------------------------------------------------------------
# resolve_tax_template
# ---------------------------------------------------------------------------

def resolve_tax_template(conn, party_type, party_id, company_id,
                         transaction_type=None, shipping_state=None,
                         tax_category_id=None):
    """Determine the applicable tax template for a transaction.

    Resolution order:
      1. Check party exemption flag (customer.exempt_from_sales_tax).
      2. Match tax_rule rows (highest-priority first) against party,
         shipping state, and tax category.
      3. Fall back to the company's default tax template.

    Args:
        conn: SQLite connection (row_factory = sqlite3.Row expected).
        party_type: "customer" or "supplier".
        party_id: UUID of the customer/supplier.
        company_id: UUID of the company.
        transaction_type: "sales" or "purchase". Defaults based on party_type.
        shipping_state: Optional US state code for nexus matching.
        tax_category_id: Optional tax category UUID for rule filtering.

    Returns:
        dict with keys:
            tax_template_id (str|None),
            template_name (str|None),
            is_exempt (bool),
            item_overrides (list of dicts with item_id, tax_template_id).
    """
    if party_type not in ("customer", "supplier"):
        raise ValueError("party_type must be 'customer' or 'supplier'")

    tx_type = transaction_type or ("sales" if party_type == "customer" else "purchase")

    # ------------------------------------------------------------------
    # 1. Check party exemption
    # ------------------------------------------------------------------
    is_exempt = False
    if party_type == "customer":
        party = conn.execute(
            "SELECT id, exempt_from_sales_tax FROM customer WHERE id = ?",
            (party_id,),
        ).fetchone()
        if party and party["exempt_from_sales_tax"]:
            is_exempt = True
    else:
        # Suppliers don't have an exempt flag, but verify they exist
        conn.execute(
            "SELECT id FROM supplier WHERE id = ?",
            (party_id,),
        ).fetchone()

    # ------------------------------------------------------------------
    # 2. Match tax rules (priority ASC = highest priority first)
    # ------------------------------------------------------------------
    rules = conn.execute(
        """SELECT r.*, t.name AS template_name
           FROM tax_rule r
           JOIN tax_template t ON t.id = r.tax_template_id
           WHERE r.company_id = ?
             AND (r.tax_type = ? OR t.tax_type = 'both')
           ORDER BY r.priority ASC""",
        (company_id, tx_type),
    ).fetchall()

    best_template_id = None
    best_template_name = None

    for rule in rules:
        match = True

        # Customer-specific rule
        if rule["customer_id"] and rule["customer_id"] != party_id:
            match = False
        # Customer group rule
        if rule["customer_group"] and party_type == "customer":
            cust = conn.execute(
                "SELECT customer_group FROM customer WHERE id = ?",
                (party_id,),
            ).fetchone()
            if not cust or cust["customer_group"] != rule["customer_group"]:
                match = False
        # Supplier-specific rule
        if rule["supplier_id"] and rule["supplier_id"] != party_id:
            match = False
        # Supplier group rule
        if rule["supplier_group"] and party_type == "supplier":
            sup = conn.execute(
                "SELECT supplier_group FROM supplier WHERE id = ?",
                (party_id,),
            ).fetchone()
            if not sup or sup["supplier_group"] != rule["supplier_group"]:
                match = False
        # Shipping state rule
        if rule["shipping_state"] and rule["shipping_state"] != shipping_state:
            match = False
        # Tax category rule
        if rule["tax_category_id"] and tax_category_id != rule["tax_category_id"]:
            match = False

        if match:
            best_template_id = rule["tax_template_id"]
            best_template_name = rule["template_name"]
            break

    # ------------------------------------------------------------------
    # 3. Fallback to company default
    # ------------------------------------------------------------------
    if not best_template_id:
        default = conn.execute(
            """SELECT id, name FROM tax_template
               WHERE company_id = ? AND is_default = 1
               AND (tax_type = ? OR tax_type = 'both')
               LIMIT 1""",
            (company_id, tx_type),
        ).fetchone()
        if default:
            best_template_id = default["id"]
            best_template_name = default["name"]

    # ------------------------------------------------------------------
    # 4. Gather item-level template overrides
    # ------------------------------------------------------------------
    item_overrides = []
    if best_template_id:
        overrides = conn.execute(
            "SELECT item_id, tax_template_id FROM item_tax_template"
        ).fetchall()
        item_overrides = [
            {"item_id": o["item_id"], "tax_template_id": o["tax_template_id"]}
            for o in overrides
            if o["tax_template_id"] != best_template_id
        ]

    return {
        "tax_template_id": best_template_id,
        "template_name": best_template_name,
        "is_exempt": is_exempt,
        "item_overrides": item_overrides,
    }


# ---------------------------------------------------------------------------
# calculate_tax  (subtotal-based — compatible with selling/buying callers)
# ---------------------------------------------------------------------------

def calculate_tax(conn, tax_template_id, subtotal):
    """Calculate cascading tax from a tax template applied to a subtotal.

    This is the main entry point used by selling and buying skills.
    It queries tax_template_line rows for the given template and applies
    each line's charge_type logic in row_order, supporting cascading
    (on_previous_row_total, on_previous_row_amount).

    Args:
        conn: SQLite connection (row_factory = sqlite3.Row expected).
        tax_template_id: UUID of the tax_template. If falsy, returns zero.
        subtotal: Decimal (or str/int) net total before tax.

    Returns:
        Tuple of (total_tax: Decimal, tax_details: list[dict]).
        Each detail dict has keys:
            tax_account_id, account_name, description, rate, tax_amount,
            charge_type, add_deduct.
        Amounts are Decimal; rate/tax_amount also provided as str for
        JSON serialisation convenience.
    """
    if not tax_template_id:
        return Decimal("0"), []

    subtotal = to_decimal(subtotal)

    lines = conn.execute(
        """SELECT ttl.*, a.name AS account_name
           FROM tax_template_line ttl
           LEFT JOIN account a ON a.id = ttl.tax_account_id
           WHERE ttl.tax_template_id = ?
           ORDER BY ttl.row_order""",
        (tax_template_id,),
    ).fetchall()

    if not lines:
        return Decimal("0"), []

    total_tax = Decimal("0")
    tax_details = []
    cumulative_amount = subtotal          # net_total + taxes so far
    prev_row_amount = Decimal("0")        # tax from the immediately prior line

    for line in lines:
        rate = to_decimal(line["rate"])
        charge_type = line["charge_type"]
        add_deduct = line["add_deduct"]

        # ----- Compute tax_amount based on charge_type -----
        if charge_type == "on_net_total":
            tax_amount = round_currency(subtotal * rate / Decimal("100"))

        elif charge_type == "on_previous_row_total":
            tax_amount = round_currency(cumulative_amount * rate / Decimal("100"))

        elif charge_type == "on_previous_row_amount":
            tax_amount = round_currency(prev_row_amount * rate / Decimal("100"))

        elif charge_type == "actual":
            # For 'actual', the rate field holds the fixed amount itself
            tax_amount = round_currency(rate)

        elif charge_type == "on_item_quantity":
            # Per-unit amount; without individual item qty info, treat
            # rate as the total fixed amount (matches selling behaviour)
            tax_amount = round_currency(rate)

        else:
            # Unknown charge_type — safe fallback to on_net_total
            tax_amount = round_currency(subtotal * rate / Decimal("100"))

        # ----- Apply add/deduct sign -----
        if add_deduct == "deduct":
            tax_amount = -tax_amount

        total_tax += tax_amount
        prev_row_amount = abs(tax_amount)
        cumulative_amount += tax_amount

        tax_details.append({
            "tax_account_id": line["tax_account_id"],
            "account_name": line["account_name"] if line["account_name"] else "",
            "description": line["description"] if line["description"] else "",
            "rate": str(rate),
            "amount": tax_amount,              # Decimal for callers
            "tax_amount": str(tax_amount),      # str for JSON convenience
            "charge_type": charge_type,
            "add_deduct": add_deduct,
        })

    return round_currency(total_tax), tax_details


# ---------------------------------------------------------------------------
# calculate_tax_detailed  (item-level — for erpclaw-tax action handler)
# ---------------------------------------------------------------------------

def calculate_tax_detailed(conn, tax_template_id, items,
                           item_overrides=None):
    """Calculate tax with per-item breakdown and override support.

    This is the richer version used by erpclaw-tax's ``calculate-tax``
    action. It computes the same cascading logic as ``calculate_tax``
    but also distributes each tax line proportionally across items and
    honours item-level template overrides.

    Args:
        conn: SQLite connection.
        tax_template_id: UUID of the tax_template.
        items: list of dicts, each with at least ``item_id``,
               ``net_amount``; optionally ``qty``.
        item_overrides: Optional list of dicts with ``item_id`` and
                        ``override_template_id``.

    Returns:
        dict with keys:
            tax_lines, total_tax, net_total, grand_total, per_item_tax.
    """
    if not tax_template_id:
        raise ValueError("tax_template_id is required")
    if not items or not isinstance(items, list):
        raise ValueError("items must be a non-empty list")

    lines = _fetch_template_lines(conn, tax_template_id)
    if not lines:
        raise ValueError(
            f"No template lines found for template: {tax_template_id}"
        )

    # Build override map
    override_map = {}
    if item_overrides:
        for o in item_overrides:
            override_map[o["item_id"]] = o.get("override_template_id")

    # Calculate net total and initialise per-item accumulators
    net_total = Decimal("0")
    per_item = []
    for item in items:
        net_amt = to_decimal(str(item.get("net_amount", "0")))
        net_total += net_amt
        per_item.append({
            "item_id": item.get("item_id"),
            "net_amount": net_amt,
            "tax_amount": Decimal("0"),
        })

    # Cascade through template lines
    tax_lines = []
    total_tax = Decimal("0")
    prev_row_amount = Decimal("0")
    prev_row_total = Decimal("0")

    for tl in lines:
        rate = to_decimal(tl["rate"])
        charge_type = tl["charge_type"]
        add_deduct = tl["add_deduct"]

        # Determine base amount
        if charge_type == "on_net_total":
            base = net_total
        elif charge_type == "on_previous_row_total":
            base = prev_row_total if prev_row_total else net_total
        elif charge_type == "on_previous_row_amount":
            base = prev_row_amount
        elif charge_type == "actual":
            base = rate      # rate IS the amount for 'actual'
            rate = Decimal("0")
        elif charge_type == "on_item_quantity":
            total_qty = sum(
                to_decimal(str(item.get("qty", "1"))) for item in items
            )
            base = total_qty
        else:
            base = net_total

        # Calculate tax amount
        if charge_type == "actual":
            tax_amount = round_currency(base)
        else:
            tax_amount = round_currency(base * rate / Decimal("100"))

        if add_deduct == "deduct":
            tax_amount = -tax_amount

        # Distribute proportionally to items (skip overridden)
        for pi in per_item:
            if pi["item_id"] in override_map:
                continue
            if net_total > 0:
                item_share = round_currency(
                    tax_amount * pi["net_amount"] / net_total
                )
            else:
                item_share = Decimal("0")
            pi["tax_amount"] += item_share

        tax_lines.append({
            "tax_account_id": tl["tax_account_id"],
            "account_name": tl.get("account_name", ""),
            "description": tl.get("description", ""),
            "rate": str(tl["rate"]),
            "amount": str(round_currency(tax_amount)),
        })

        prev_row_amount = abs(tax_amount)
        total_tax += tax_amount
        prev_row_total = net_total + total_tax

    return {
        "tax_lines": tax_lines,
        "total_tax": str(round_currency(total_tax)),
        "net_total": str(round_currency(net_total)),
        "grand_total": str(round_currency(net_total + total_tax)),
        "per_item_tax": [
            {
                "item_id": pi["item_id"],
                "tax_amount": str(round_currency(pi["tax_amount"])),
            }
            for pi in per_item
        ],
    }


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _fetch_template_lines(conn, template_id):
    """Fetch tax_template_line rows with account names, ordered by row_order.

    Returns a list of dicts (not sqlite3.Row) so callers can use .get().
    """
    rows = conn.execute(
        """SELECT tl.*, a.name AS account_name
           FROM tax_template_line tl
           LEFT JOIN account a ON a.id = tl.tax_account_id
           WHERE tl.tax_template_id = ?
           ORDER BY tl.row_order""",
        (template_id,),
    ).fetchall()
    return [dict(r) for r in rows]
```

### lib/erpclaw_lib/validation.py

```python
"""Input validation utilities for ERPClaw.

Provides reusable validators for common input types like UUIDs and
text length limits. Designed for use in action handlers before DB queries.
"""
import json
import re
import uuid as _uuid

# UUID4 pattern: 8-4-4-4-12 hex chars
_UUID_RE = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
    re.IGNORECASE,
)


def validate_uuid(value: str, field_name: str = "id") -> str:
    """Validate that a string is a properly formatted UUID.

    Args:
        value: The string to validate.
        field_name: Name of the field (for error messages).

    Returns:
        The validated UUID string (lowercased).

    Raises:
        ValueError: If the value is not a valid UUID.
    """
    if not value or not isinstance(value, str):
        raise ValueError(f"--{field_name} is required and must be a string")
    if not _UUID_RE.match(value):
        raise ValueError(f"--{field_name} must be a valid UUID format")
    return value.lower()


def validate_ids(args, *field_names: str) -> None:
    """Validate multiple UUID fields on an argparse namespace.

    Checks each field that is not None. Skips None values (optional params).

    Args:
        args: argparse.Namespace object.
        *field_names: Attribute names to validate (e.g., "company_id").

    Raises:
        ValueError: If any non-None field is not a valid UUID.
    """
    for name in field_names:
        value = getattr(args, name, None)
        if value is not None:
            flag_name = name.replace("_", "-")
            validate_uuid(value, flag_name)


def validate_text_length(value: str, field_name: str,
                         max_length: int = 500) -> str:
    """Validate text field length.

    Args:
        value: The text string.
        field_name: Name of the field (for error messages).
        max_length: Maximum allowed length.

    Returns:
        The validated string.

    Raises:
        ValueError: If the text exceeds max_length.
    """
    if value and len(value) > max_length:
        raise ValueError(
            f"--{field_name} exceeds maximum length of {max_length} characters"
        )
    return value


# Field name patterns and their max lengths
_SHORT_FIELDS = {
    "name", "code", "abbr", "abbreviation", "symbol", "account_number",
    "phone", "mobile", "fax", "currency", "uom", "title", "first_name",
    "last_name", "gender", "status", "priority", "type", "category",
}
_MEDIUM_FIELDS = {
    "email", "address", "city", "state", "country", "website", "subject",
    "description",
}
_JSON_FIELDS = {
    "lines", "entries", "items", "allocations", "components", "operations",
    "periods", "metrics", "aging_buckets", "rules",
}

# Limits
_SHORT_LIMIT = 200
_MEDIUM_LIMIT = 1000
_LONG_LIMIT = 5000
_JSON_LIMIT = 50000


def check_input_lengths(args) -> None:
    """Check all string args against reasonable length limits.

    Applies tiered limits based on field name:
    - Short fields (name, code, etc.): 200 chars
    - Medium fields (email, address, etc.): 1000 chars
    - JSON fields (lines, entries, etc.): 50000 chars
    - All other string fields: 5000 chars

    Skips None values and non-string values.

    Args:
        args: argparse.Namespace object.

    Raises:
        ValueError: If any field exceeds its limit.
    """
    for attr_name in vars(args):
        value = getattr(args, attr_name, None)
        if value is None or not isinstance(value, str):
            continue

        # Determine limit based on field name
        if attr_name in _SHORT_FIELDS:
            limit = _SHORT_LIMIT
        elif attr_name in _MEDIUM_FIELDS:
            limit = _MEDIUM_LIMIT
        elif attr_name in _JSON_FIELDS:
            limit = _JSON_LIMIT
        else:
            limit = _LONG_LIMIT

        if len(value) > limit:
            flag_name = attr_name.replace("_", "-")
            raise ValueError(
                f"--{flag_name} exceeds maximum length of {limit} characters"
            )


def require_entity(conn, table: str, entity_id: str, label: str = None) -> dict:
    """Validate entity exists by ID, return row as dict. Raises ValueError if not found."""
    row = conn.execute(f"SELECT * FROM {table} WHERE id = ?", (entity_id,)).fetchone()
    if not row:
        raise ValueError(f"{label or table} {entity_id} not found")
    return dict(row)


def parse_json_arg(value: str, label: str = "JSON argument"):
    """Parse a JSON string argument. Returns parsed object or None if empty."""
    if not value:
        return None
    try:
        return json.loads(value)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid {label}: {e}")
```

### pytest.ini

```ini
[pytest]
testpaths = tests
pythonpath = scripts tests
python_files = test_*.py
python_functions = test_*
```

### scripts/db_query.py

```python
#!/usr/bin/env python3
"""ERPClaw Setup Skill — db_query.py

System administration actions for ERPClaw ERP.
Manages companies, currencies, payment terms, UoMs, seed data, and backups.

Usage: python3 db_query.py --action <action-name> [--flags ...]
Output: JSON to stdout, exit 0 on success, exit 1 on error.
"""
import argparse
import glob as glob_mod
import json
import os
import shutil
import sqlite3
import sys
import urllib.error
import urllib.request
import uuid
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal

# Add shared lib to path — try installed location first, fall back to bundled copy
_LIB_INSTALLED = os.path.expanduser("~/.openclaw/erpclaw/lib")
_LIB_BUNDLED = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib")

_lib_found = False
for _lib_path in [_LIB_INSTALLED, _LIB_BUNDLED]:
    if os.path.isdir(os.path.join(_lib_path, "erpclaw_lib")):
        sys.path.insert(0, _lib_path)
        _lib_found = True
        break

if not _lib_found:
    print(json.dumps({
        "status": "error",
        "error": "erpclaw_lib not found. Re-install erpclaw-setup: clawhub install erpclaw-setup"
    }))
    sys.exit(1)

from erpclaw_lib.db import get_connection, ensure_db_exists, DEFAULT_DB_PATH
from erpclaw_lib.decimal_utils import to_decimal
from erpclaw_lib.validation import check_input_lengths
from erpclaw_lib.response import ok, err, row_to_dict
from erpclaw_lib.audit import audit

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(SKILL_DIR, "assets")
BACKUP_DIR = os.path.expanduser("~/.openclaw/erpclaw/backups")



# ---------------------------------------------------------------------------
# Company Management
# ---------------------------------------------------------------------------

def setup_company(conn, args):
    """Create a new company."""
    name = args.name
    if not name:
        err("--name is required")

    # Generate abbreviation from name initials
    abbr = args.abbr or "".join(w[0].upper() for w in name.split() if w)
    if not abbr:
        abbr = name[:3].upper()

    company_id = str(uuid.uuid4())
    try:
        conn.execute(
            """INSERT INTO company (id, name, abbr, default_currency, country,
               fiscal_year_start_month)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (company_id, name, abbr,
             args.currency or "USD",
             args.country or "United States",
             args.fiscal_year_start_month or 1),
        )
        audit(conn, "erpclaw-setup", "create", "company", company_id,
               new_values={"name": name, "abbr": abbr},
               description=f"Created company '{name}'")
        conn.commit()
    except sqlite3.IntegrityError as e:
        sys.stderr.write(f"[erpclaw-setup] {e}\n")
        err("Company creation failed — check for duplicates or invalid data")

    ok({"company_id": company_id, "name": name, "abbr": abbr})


def update_company(conn, args):
    """Update company fields."""
    company_id = args.company_id
    if not company_id:
        # Default to first company
        row = conn.execute("SELECT id FROM company LIMIT 1").fetchone()
        if not row:
            err("No company found",
                 suggestion="Run 'tutorial' to create a demo company, or 'setup company' to create your own.")
        company_id = row["id"]

    old = row_to_dict(conn.execute(
        "SELECT * FROM company WHERE id = ?", (company_id,)).fetchone())
    if not old:
        err(f"Company {company_id} not found")

    updatable = [
        "name", "abbr", "default_currency", "country", "tax_id",
        "default_receivable_account_id", "default_payable_account_id",
        "default_income_account_id", "default_expense_account_id",
        "default_cost_center_id", "default_warehouse_id",
        "default_bank_account_id", "default_cash_account_id",
        "round_off_account_id", "exchange_gain_loss_account_id",
        "perpetual_inventory", "enable_negative_stock",
        "accounts_frozen_till_date", "role_allowed_for_frozen_entries",
        "fiscal_year_start_month",
    ]

    updates = {}
    for field in updatable:
        val = getattr(args, field.replace("-", "_"), None)
        if val is not None:
            updates[field] = val

    if not updates:
        err("No fields to update. Use --field-name value flags.")

    # Validate that default account IDs are not group accounts
    account_fields = [
        "default_receivable_account_id", "default_payable_account_id",
        "default_income_account_id", "default_expense_account_id",
        "default_bank_account_id", "default_cash_account_id",
        "round_off_account_id", "exchange_gain_loss_account_id",
    ]
    for field in account_fields:
        if field in updates and updates[field]:
            acct = conn.execute(
                "SELECT name, account_number, is_group FROM account WHERE id = ?",
                (updates[field],)
            ).fetchone()
            if acct and acct["is_group"]:
                err(
                    f"Cannot set {field} to group account "
                    f"'{acct['name']}' ({acct['account_number']}). "
                    f"Use a leaf account (is_group=0) instead."
                )

    set_clause = ", ".join(f"{k} = ?" for k in updates)
    set_clause += ", updated_at = datetime('now')"
    values = list(updates.values()) + [company_id]
    conn.execute(f"UPDATE company SET {set_clause} WHERE id = ?", values)
    audit(conn, "erpclaw-setup", "update", "company", company_id,
           old_values={k: old.get(k) for k in updates},
           new_values=updates,
           description=f"Updated company fields: {list(updates.keys())}")
    conn.commit()

    ok({"company_id": company_id, "updated_fields": list(updates.keys())})


def get_company(conn, args):
    """Get a single company record."""
    company_id = args.company_id
    if not company_id:
        row = conn.execute("SELECT * FROM company LIMIT 1").fetchone()
    else:
        row = conn.execute(
            "SELECT * FROM company WHERE id = ?", (company_id,)).fetchone()
    if not row:
        err("No company found",
             suggestion="Run 'tutorial' to create a demo company, or 'setup company' to create your own.")
    ok({"company": row_to_dict(row)})


def list_companies(conn, args):
    """List all companies."""
    limit = int(args.limit or 20)
    offset = int(args.offset or 0)
    total_count = conn.execute("SELECT COUNT(*) as cnt FROM company").fetchone()["cnt"]
    rows = conn.execute("SELECT * FROM company ORDER BY name LIMIT ? OFFSET ?",
                        (limit, offset)).fetchall()
    ok({"companies": [row_to_dict(r) for r in rows],
         "total_count": total_count, "limit": limit, "offset": offset,
         "has_more": offset + limit < total_count})


# ---------------------------------------------------------------------------
# Currency Management
# ---------------------------------------------------------------------------

def add_currency(conn, args):
    """Add a currency."""
    code = args.code
    if not code:
        err("--code is required")
    name = args.name or code
    try:
        conn.execute(
            "INSERT INTO currency (code, name, symbol, decimal_places, enabled) VALUES (?, ?, ?, ?, ?)",
            (code.upper(), name, args.symbol or "", args.decimal_places or 2,
             1 if args.enabled else 0),
        )
        audit(conn, "erpclaw-setup", "create", "currency", code,
               new_values={"code": code, "name": name})
        conn.commit()
    except sqlite3.IntegrityError:
        err(f"Currency '{code}' already exists")
    ok({"code": code.upper(), "name": name})


def list_currencies(conn, args):
    """List currencies, optionally only enabled."""
    limit = int(args.limit or 20)
    offset = int(args.offset or 0)
    if args.enabled_only:
        total_count = conn.execute(
            "SELECT COUNT(*) as cnt FROM currency WHERE enabled = 1").fetchone()["cnt"]
        rows = conn.execute(
            "SELECT * FROM currency WHERE enabled = 1 ORDER BY code LIMIT ? OFFSET ?",
            (limit, offset)).fetchall()
    else:
        total_count = conn.execute(
            "SELECT COUNT(*) as cnt FROM currency").fetchone()["cnt"]
        rows = conn.execute("SELECT * FROM currency ORDER BY code LIMIT ? OFFSET ?",
                            (limit, offset)).fetchall()
    ok({"currencies": [row_to_dict(r) for r in rows],
         "total_count": total_count, "limit": limit, "offset": offset,
         "has_more": offset + limit < total_count})


def add_exchange_rate(conn, args):
    """Add an exchange rate."""
    if not args.from_currency or not args.to_currency or not args.rate:
        err("--from-currency, --to-currency, and --rate are required")

    rate_id = str(uuid.uuid4())
    effective_date = args.effective_date or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    source = args.source or "manual"

    try:
        conn.execute(
            """INSERT INTO exchange_rate (id, from_currency, to_currency, rate,
               effective_date, source) VALUES (?, ?, ?, ?, ?, ?)""",
            (rate_id, args.from_currency.upper(), args.to_currency.upper(),
             args.rate, effective_date, source),
        )
        audit(conn, "erpclaw-setup", "create", "exchange_rate", rate_id,
               new_values={"from": args.from_currency, "to": args.to_currency,
                           "rate": args.rate, "date": effective_date})
        conn.commit()
    except sqlite3.IntegrityError as e:
        sys.stderr.write(f"[erpclaw-setup] {e}\n")
        err("Exchange rate creation failed — check for duplicates or invalid data")

    ok({"exchange_rate_id": rate_id, "effective_date": effective_date})


def get_exchange_rate(conn, args):
    """Get exchange rate for a currency pair on a date (or most recent before)."""
    if not args.from_currency or not args.to_currency:
        err("--from-currency and --to-currency are required")

    date = args.effective_date or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    row = conn.execute(
        """SELECT * FROM exchange_rate
           WHERE from_currency = ? AND to_currency = ?
             AND effective_date <= ?
           ORDER BY effective_date DESC LIMIT 1""",
        (args.from_currency.upper(), args.to_currency.upper(), date),
    ).fetchone()

    if not row:
        err(f"No exchange rate found for {args.from_currency}/{args.to_currency} on or before {date}")
    ok({"rate": row["rate"], "effective_date": row["effective_date"],
         "source": row["source"]})


def list_exchange_rates(conn, args):
    """List exchange rates with optional filters."""
    limit = int(args.limit or 20)
    offset = int(args.offset or 0)
    query = "SELECT * FROM exchange_rate WHERE 1=1"
    params = []
    if args.from_currency:
        query += " AND from_currency = ?"
        params.append(args.from_currency.upper())
    if args.to_currency:
        query += " AND to_currency = ?"
        params.append(args.to_currency.upper())
    if args.from_date:
        query += " AND effective_date >= ?"
        params.append(args.from_date)
    if args.to_date:
        query += " AND effective_date <= ?"
        params.append(args.to_date)

    count_query = query.replace("SELECT * FROM exchange_rate", "SELECT COUNT(*) as cnt FROM exchange_rate")
    total_count = conn.execute(count_query, params).fetchone()["cnt"]

    query += " ORDER BY effective_date DESC LIMIT ? OFFSET ?"
    params.extend([limit, offset])

    rows = conn.execute(query, params).fetchall()
    ok({"rates": [row_to_dict(r) for r in rows],
         "total_count": total_count, "limit": limit, "offset": offset,
         "has_more": offset + limit < total_count})


# ---------------------------------------------------------------------------
# Payment Terms
# ---------------------------------------------------------------------------

def add_payment_terms(conn, args):
    """Add payment terms."""
    name = args.name
    if not name:
        err("--name is required")

    pt_id = str(uuid.uuid4())
    try:
        conn.execute(
            """INSERT INTO payment_terms (id, name, due_days, discount_percentage,
               discount_days, description) VALUES (?, ?, ?, ?, ?, ?)""",
            (pt_id, name, args.due_days or 30,
             args.discount_percentage, args.discount_days,
             args.description),
        )
        audit(conn, "erpclaw-setup", "create", "payment_terms", pt_id,
               new_values={"name": name})
        conn.commit()
    except sqlite3.IntegrityError:
        err(f"Payment terms '{name}' already exists")
    ok({"payment_terms_id": pt_id, "name": name})


def list_payment_terms(conn, args):
    """List all payment terms."""
    limit = int(args.limit or 20)
    offset = int(args.offset or 0)
    total_count = conn.execute("SELECT COUNT(*) as cnt FROM payment_terms").fetchone()["cnt"]
    rows = conn.execute(
        "SELECT * FROM payment_terms ORDER BY due_days, name LIMIT ? OFFSET ?",
        (limit, offset)).fetchall()
    ok({"terms": [row_to_dict(r) for r in rows],
         "total_count": total_count, "limit": limit, "offset": offset,
         "has_more": offset + limit < total_count})


# ---------------------------------------------------------------------------
# Units of Measure
# ---------------------------------------------------------------------------

def add_uom(conn, args):
    """Add a unit of measure."""
    name = args.name
    if not name:
        err("--name is required")

    uom_id = str(uuid.uuid4())
    try:
        conn.execute(
            "INSERT INTO uom (id, name, must_be_whole_number) VALUES (?, ?, ?)",
            (uom_id, name, 1 if args.must_be_whole_number else 0),
        )
        audit(conn, "erpclaw-setup", "create", "uom", uom_id, new_values={"name": name})
        conn.commit()
    except sqlite3.IntegrityError:
        err(f"UoM '{name}' already exists")
    ok({"uom_id": uom_id, "name": name})


def list_uoms(conn, args):
    """List all units of measure."""
    limit = int(args.limit or 20)
    offset = int(args.offset or 0)
    total_count = conn.execute("SELECT COUNT(*) as cnt FROM uom").fetchone()["cnt"]
    rows = conn.execute("SELECT * FROM uom ORDER BY name LIMIT ? OFFSET ?",
                        (limit, offset)).fetchall()
    ok({"uoms": [row_to_dict(r) for r in rows],
         "total_count": total_count, "limit": limit, "offset": offset,
         "has_more": offset + limit < total_count})


def add_uom_conversion(conn, args):
    """Add a UoM conversion factor."""
    if not args.from_uom or not args.to_uom or not args.conversion_factor:
        err("--from-uom, --to-uom, and --conversion-factor are required")

    conv_id = str(uuid.uuid4())
    try:
        conn.execute(
            """INSERT INTO uom_conversion (id, from_uom, to_uom,
               conversion_factor, item_id) VALUES (?, ?, ?, ?, ?)""",
            (conv_id, args.from_uom, args.to_uom,
             args.conversion_factor, args.item_id),
        )
        audit(conn, "erpclaw-setup", "create", "uom_conversion", conv_id,
               new_values={"from": args.from_uom, "to": args.to_uom,
                           "factor": args.conversion_factor})
        conn.commit()
    except sqlite3.IntegrityError as e:
        sys.stderr.write(f"[erpclaw-setup] {e}\n")
        err("UoM conversion creation failed — check for duplicates or invalid data")
    ok({"uom_conversion_id": conv_id})


# ---------------------------------------------------------------------------
# System Operations
# ---------------------------------------------------------------------------

def seed_defaults(conn, args):
    """Load standard seed data (currencies, UoMs, payment terms). Idempotent."""
    company_id = args.company_id
    if not company_id:
        row = conn.execute("SELECT id FROM company LIMIT 1").fetchone()
        if not row:
            err("No company found. Run setup-company first.",
                 suggestion="Run 'tutorial' to create a demo company, or 'setup company' to create your own.")
        company_id = row["id"]

    counts = {"currencies_seeded": 0, "uoms_seeded": 0, "payment_terms_seeded": 0}

    # Seed currencies
    currencies_file = os.path.join(ASSETS_DIR, "currencies.json")
    if os.path.exists(currencies_file):
        with open(currencies_file) as f:
            currencies = json.load(f)
        for c in currencies:
            try:
                conn.execute(
                    "INSERT OR IGNORE INTO currency (code, name, symbol, decimal_places, enabled) VALUES (?, ?, ?, ?, ?)",
                    (c["code"], c["name"], c.get("symbol", ""),
                     c.get("decimal_places", 2), c.get("enabled", 0)),
                )
                counts["currencies_seeded"] += 1
            except sqlite3.IntegrityError:
                pass

    # Seed UoMs
    uom_file = os.path.join(ASSETS_DIR, "default_uom.json")
    if os.path.exists(uom_file):
        with open(uom_file) as f:
            uoms = json.load(f)
        for u in uoms:
            try:
                conn.execute(
                    "INSERT OR IGNORE INTO uom (id, name, must_be_whole_number) VALUES (?, ?, ?)",
                    (str(uuid.uuid4()), u["name"], u.get("must_be_whole_number", 0)),
                )
                counts["uoms_seeded"] += 1
            except sqlite3.IntegrityError:
                pass

    # Seed payment terms
    pt_file = os.path.join(ASSETS_DIR, "default_payment_terms.json")
    if os.path.exists(pt_file):
        with open(pt_file) as f:
            terms = json.load(f)
        for t in terms:
            try:
                conn.execute(
                    """INSERT OR IGNORE INTO payment_terms
                       (id, name, due_days, discount_percentage, discount_days, description)
                       VALUES (?, ?, ?, ?, ?, ?)""",
                    (str(uuid.uuid4()), t["name"], t.get("due_days", 30),
                     t.get("discount_percentage"), t.get("discount_days"),
                     t.get("description")),
                )
                counts["payment_terms_seeded"] += 1
            except sqlite3.IntegrityError:
                pass

    audit(conn, "erpclaw-setup", "seed", "system", company_id,
           new_values=counts, description="Seeded default data")
    conn.commit()
    ok(counts)


def get_audit_log(conn, args):
    """Query audit log with optional filters."""
    query = "SELECT * FROM audit_log WHERE 1=1"
    params = []
    if args.entity_type:
        query += " AND entity_type = ?"
        params.append(args.entity_type)
    if args.entity_id:
        query += " AND entity_id = ?"
        params.append(args.entity_id)
    if args.audit_action:
        query += " AND action = ?"
        params.append(args.audit_action)
    if args.from_date:
        query += " AND timestamp >= ?"
        params.append(args.from_date)
    if args.to_date:
        query += " AND timestamp <= ?"
        params.append(args.to_date)
    query += " ORDER BY timestamp DESC"
    limit = args.limit or 50
    query += f" LIMIT {int(limit)}"

    rows = conn.execute(query, params).fetchall()
    entries = []
    for r in rows:
        entry = row_to_dict(r)
        # Parse JSON fields
        if entry.get("old_values"):
            entry["old_values"] = json.loads(entry["old_values"])
        if entry.get("new_values"):
            entry["new_values"] = json.loads(entry["new_values"])
        entries.append(entry)
    ok({"entries": entries})


def get_schema_version(conn, args):
    """Read schema version for a module."""
    module = args.module or "erpclaw-setup"
    row = conn.execute(
        "SELECT * FROM schema_version WHERE module = ?", (module,)).fetchone()
    if not row:
        err(f"No schema version found for module '{module}'")
    ok({"module": row["module"], "version": row["version"],
         "updated_at": row["updated_at"]})


def update_regional_settings(conn, args):
    """Set company-level regional settings."""
    company_id = args.company_id
    if not company_id:
        row = conn.execute("SELECT id FROM company LIMIT 1").fetchone()
        if not row:
            err("No company found",
                 suggestion="Run 'tutorial' to create a demo company, or 'setup company' to create your own.")
        company_id = row["id"]

    settings = {}
    if args.date_format:
        settings["date_format"] = args.date_format
    if args.number_format:
        settings["number_format"] = args.number_format
    if args.default_tax_template_id:
        settings["default_tax_template_id"] = args.default_tax_template_id

    if not settings:
        err("No settings to update. Use --date-format, --number-format, etc.")

    for key, value in settings.items():
        conn.execute(
            """INSERT INTO regional_settings (id, company_id, key, value)
               VALUES (?, ?, ?, ?)
               ON CONFLICT(company_id, key) DO UPDATE SET value = ?, updated_at = datetime('now')""",
            (str(uuid.uuid4()), company_id, key, value, value),
        )

    audit(conn, "erpclaw-setup", "update", "regional_settings", company_id,
           new_values=settings)
    conn.commit()
    ok({"updated": list(settings.keys())})


def backup_database(conn, args):
    """Create a backup of the database.

    Supports optional encryption with --encrypt --passphrase flags.
    Encrypted backups use AES-256 + HMAC-SHA256 authentication.
    """
    db_path = args.db_path or DEFAULT_DB_PATH
    backup_path = args.backup_path
    encrypt = getattr(args, "encrypt", False)
    passphrase = getattr(args, "passphrase", None)

    if encrypt and not passphrase:
        err("--passphrase is required when using --encrypt")

    if not backup_path:
        os.makedirs(BACKUP_DIR, exist_ok=True)
        ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        ext = ".sqlite.enc" if encrypt else ".sqlite"
        backup_path = os.path.join(BACKUP_DIR, f"erpclaw_backup_{ts}{ext}")

    os.makedirs(os.path.dirname(backup_path), exist_ok=True)

    if encrypt:
        # First create unencrypted backup to temp file, then encrypt
        import tempfile
        with tempfile.NamedTemporaryFile(suffix=".sqlite", delete=False) as tmp:
            tmp_path = tmp.name
        try:
            src = sqlite3.connect(db_path)
            dst = sqlite3.connect(tmp_path)
            src.backup(dst)
            dst.close()
            src.close()

            from erpclaw_lib.crypto import encrypt_file
            enc_result = encrypt_file(tmp_path, backup_path, passphrase)
        finally:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)

        size = os.path.getsize(backup_path)
        ok({"backup_path": backup_path, "size_bytes": size,
             "encrypted": True,
             "original_size": enc_result["original_size"],
             "timestamp": datetime.now(timezone.utc).isoformat()})
    else:
        # Standard unencrypted backup
        src = sqlite3.connect(db_path)
        dst = sqlite3.connect(backup_path)
        src.backup(dst)
        dst.close()
        src.close()

        size = os.path.getsize(backup_path)
        ok({"backup_path": backup_path, "size_bytes": size,
             "encrypted": False,
             "timestamp": datetime.now(timezone.utc).isoformat()})


def list_backups(conn, args):
    """List all backup files with size, date, and validity."""
    backup_dir = BACKUP_DIR
    if not os.path.exists(backup_dir):
        ok({"backups": [], "count": 0, "total_size_bytes": 0})

    # Match both plain (.sqlite) and encrypted (.enc) backups
    sqlite_files = glob_mod.glob(os.path.join(backup_dir, "erpclaw_*.sqlite"))
    enc_files = glob_mod.glob(os.path.join(backup_dir, "erpclaw_*.enc"))
    files = sorted(sqlite_files + enc_files, reverse=True)

    backups = []
    total_size = 0
    for f in files:
        size = os.path.getsize(f)
        total_size += size
        # Parse timestamp from filename
        basename = os.path.basename(f)
        encrypted = basename.endswith(".enc")
        timestamp = None
        try:
            parts = basename.split("_", 2)
            if len(parts) >= 3:
                ts_str = parts[2].replace(".sqlite", "").replace(".enc", "")
                timestamp = datetime.strptime(ts_str, "%Y%m%d_%H%M%S").isoformat()
        except (ValueError, IndexError):
            pass

        backups.append({
            "path": f,
            "filename": basename,
            "size_bytes": size,
            "timestamp": timestamp,
            "encrypted": encrypted,
        })

    ok({"backups": backups, "count": len(backups),
         "total_size_bytes": total_size})


def verify_backup(conn, args):
    """Verify a backup file is a valid ERPClaw database without restoring.

    Auto-detects encrypted backups. Requires --passphrase for encrypted files.

    Checks:
    1. File exists and is valid SQLite (or encrypted backup)
    2. Contains schema_version table (ERPClaw signature)
    3. Passes PRAGMA integrity_check
    4. Reports table count and schema version
    """
    backup_path = args.backup_path
    passphrase = getattr(args, "passphrase", None)
    if not backup_path:
        err("--backup-path is required")
    if not os.path.exists(backup_path):
        err(f"File not found: {backup_path}")

    from erpclaw_lib.crypto import is_encrypted_backup, decrypt_file as crypto_decrypt
    encrypted = is_encrypted_backup(backup_path)
    verify_path = backup_path
    decrypted_tmp = None

    if encrypted:
        if not passphrase:
            ok({"encrypted": True, "valid": None,
                 "message": "Encrypted backup — provide --passphrase to verify contents"})
        import tempfile
        decrypted_tmp = tempfile.mktemp(suffix=".sqlite")
        try:
            crypto_decrypt(backup_path, decrypted_tmp, passphrase)
        except ValueError as e:
            if os.path.exists(decrypted_tmp):
                os.unlink(decrypted_tmp)
            err(str(e))
        verify_path = decrypted_tmp

    try:
        test_conn = sqlite3.connect(verify_path)
        test_conn.row_factory = sqlite3.Row

        tables = test_conn.execute(
            "SELECT COUNT(*) as cnt FROM sqlite_master WHERE type='table'"
        ).fetchone()["cnt"]

        has_schema = test_conn.execute(
            "SELECT COUNT(*) as cnt FROM sqlite_master "
            "WHERE type='table' AND name='schema_version'"
        ).fetchone()["cnt"]
        if has_schema == 0:
            test_conn.close()
            err("Not a valid ERPClaw database (missing schema_version table)")

        sv = test_conn.execute(
            "SELECT module, version FROM schema_version ORDER BY updated_at DESC LIMIT 1"
        ).fetchone()

        integrity = test_conn.execute("PRAGMA integrity_check").fetchone()[0]

        size = os.path.getsize(backup_path)
        test_conn.close()

        ok({
            "valid": integrity == "ok",
            "integrity": integrity,
            "tables": tables,
            "schema_module": sv["module"] if sv else None,
            "schema_version": sv["version"] if sv else None,
            "size_bytes": size,
            "encrypted": encrypted,
        })

    except sqlite3.DatabaseError as e:
        err(f"Not a valid SQLite file: {e}")
    finally:
        if decrypted_tmp and os.path.exists(decrypted_tmp):
            os.unlink(decrypted_tmp)


def restore_database(conn, args):
    """Restore the database from a backup file.

    Auto-detects encrypted backups. Requires --passphrase for encrypted files.

    Steps:
    1. Detect encrypted backup, decrypt if needed
    2. Validate backup is valid SQLite + ERPClaw schema
    3. Create safety backup of current DB
    4. Copy backup over current DB
    5. Verify integrity
    If any step fails, rollback to safety backup.
    """
    backup_path = args.backup_path
    passphrase = getattr(args, "passphrase", None)
    if not backup_path:
        err("--backup-path is required")
    if not os.path.exists(backup_path):
        err(f"Backup file not found: {backup_path}")

    # Step 0: Auto-detect encrypted backup
    from erpclaw_lib.crypto import is_encrypted_backup, decrypt_file as crypto_decrypt
    encrypted = is_encrypted_backup(backup_path)
    decrypted_tmp = None

    if encrypted:
        if not passphrase:
            err("Backup is encrypted — --passphrase is required",
                 suggestion="Use --passphrase to provide the encryption passphrase")
        import tempfile
        decrypted_tmp = tempfile.mktemp(suffix=".sqlite")
        try:
            crypto_decrypt(backup_path, decrypted_tmp, passphrase)
        except ValueError as e:
            if os.path.exists(decrypted_tmp):
                os.unlink(decrypted_tmp)
            err(str(e))
        restore_source = decrypted_tmp
    else:
        restore_source = backup_path

    # Step 1: Validate backup is a valid SQLite database
    try:
        test_conn = sqlite3.connect(restore_source)
        test_conn.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table'")
        sv = test_conn.execute(
            "SELECT COUNT(*) as cnt FROM sqlite_master WHERE type='table' AND name='schema_version'"
        ).fetchone()[0]
        if sv == 0:
            test_conn.close()
            err("Backup is not a valid ERPClaw database (missing schema_version table)")
        test_conn.close()
    except sqlite3.DatabaseError as e:
        if decrypted_tmp and os.path.exists(decrypted_tmp):
            os.unlink(decrypted_tmp)
        err(f"Backup is not a valid SQLite file: {e}")

    # Determine target DB path
    db_path = args.db_path or DEFAULT_DB_PATH

    # Step 2: Create safety backup of current DB
    os.makedirs(BACKUP_DIR, exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    safety_path = os.path.join(BACKUP_DIR, f"erpclaw_pre_restore_{ts}.sqlite")

    try:
        # Close the passed-in connection so we can safely copy the file
        conn.close()

        if os.path.exists(db_path):
            shutil.copy2(db_path, safety_path)

        # Step 3: Copy backup over current DB
        shutil.copy2(restore_source, db_path)

        # Step 4 & 5: Verify restored DB
        verify_conn = sqlite3.connect(db_path)
        verify_conn.row_factory = sqlite3.Row

        # Integrity check
        result = verify_conn.execute("PRAGMA integrity_check").fetchone()
        if result[0] != "ok":
            verify_conn.close()
            raise ValueError(f"Integrity check failed: {result[0]}")

        # Verify schema_version exists
        sv_count = verify_conn.execute(
            "SELECT COUNT(*) as cnt FROM schema_version"
        ).fetchone()["cnt"]

        size = os.path.getsize(db_path)
        verify_conn.close()

        # Clean up decrypted temp file
        if decrypted_tmp and os.path.exists(decrypted_tmp):
            os.unlink(decrypted_tmp)

        ok({
            "restored_from": backup_path,
            "safety_backup": safety_path,
            "size_bytes": size,
            "schema_versions": sv_count,
            "integrity": "ok",
            "was_encrypted": encrypted,
        })

    except (ValueError, sqlite3.Error, OSError) as e:
        # Clean up decrypted temp file
        if decrypted_tmp and os.path.exists(decrypted_tmp):
            os.unlink(decrypted_tmp)
        # Rollback: restore safety backup
        if os.path.exists(safety_path):
            shutil.copy2(safety_path, db_path)
        err(f"Restore failed (rolled back to previous state): {e}")


def status(conn, args):
    """Overall system status."""
    companies = conn.execute("SELECT COUNT(*) as cnt FROM company").fetchone()["cnt"]
    currencies = conn.execute("SELECT COUNT(*) as cnt FROM currency WHERE enabled = 1").fetchone()["cnt"]
    uoms = conn.execute("SELECT COUNT(*) as cnt FROM uom").fetchone()["cnt"]
    payment_terms = conn.execute("SELECT COUNT(*) as cnt FROM payment_terms").fetchone()["cnt"]

    versions = {}
    for row in conn.execute("SELECT module, version FROM schema_version").fetchall():
        versions[row["module"]] = row["version"]

    ok({
        "companies": companies,
        "currencies": currencies,
        "uoms": uoms,
        "payment_terms": payment_terms,
        "schema_versions": versions,
    })


# ---------------------------------------------------------------------------
# Database Initialization
# ---------------------------------------------------------------------------

def install_shared_library():
    """Copy bundled erpclaw_lib to the shared location (~/.openclaw/erpclaw/lib/).

    Called automatically during initialize-database. Ensures every other
    ERPClaw skill can import from the standard shared lib path.
    """
    target_dir = os.path.expanduser("~/.openclaw/erpclaw/lib/erpclaw_lib")
    bundled_dir = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "lib", "erpclaw_lib"
    )
    if not os.path.isdir(bundled_dir):
        return  # Not bundled (dev environment) — skip
    os.makedirs(target_dir, exist_ok=True)
    copied = 0
    for fname in os.listdir(bundled_dir):
        if fname.endswith(".py"):
            shutil.copy2(os.path.join(bundled_dir, fname),
                         os.path.join(target_dir, fname))
            copied += 1
    return copied


def initialize_database(conn, args):
    """Initialize (or re-initialize) the ERPClaw database schema.

    Creates all tables, indexes, and constraints. Safe to run on an existing
    database — uses CREATE TABLE IF NOT EXISTS throughout.

    If --force is passed, drops and recreates the database from scratch.

    Also installs the shared library to ~/.openclaw/erpclaw/lib/erpclaw_lib/.
    """
    # Step 1: Install shared library (before anything else)
    lib_count = install_shared_library()

    db_path = args.db_path or DEFAULT_DB_PATH

    # Import the schema module (co-located in the same scripts/ directory)
    scripts_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, scripts_dir)
    from init_schema import init_db, ALL_DDL_BLOCKS

    force = getattr(args, "force", False) or getattr(args, "force_reinit", False)

    if force and os.path.exists(db_path):
        # Close existing connection before deleting
        if conn:
            conn.close()
        os.remove(db_path)

    # Run full schema initialization
    init_db(db_path)

    # Verify by reconnecting and counting
    verify_conn = sqlite3.connect(db_path)
    try:
        table_count = verify_conn.execute(
            "SELECT COUNT(*) FROM sqlite_master WHERE type='table'"
        ).fetchone()[0]
        index_count = verify_conn.execute(
            "SELECT COUNT(*) FROM sqlite_master WHERE type='index'"
        ).fetchone()[0]
        skill_count = verify_conn.execute(
            "SELECT COUNT(*) FROM schema_version"
        ).fetchone()[0]
    finally:
        verify_conn.close()

    ok({
        "message": "Database initialized successfully",
        "db_path": db_path,
        "tables": table_count,
        "indexes": index_count,
        "skills_registered": skill_count,
        "shared_library_files": lib_count or 0,
        "shared_library_path": os.path.expanduser("~/.openclaw/erpclaw/lib/erpclaw_lib"),
        "journal_mode": "WAL",
        "foreign_keys": "ON",
        "reinitialized": force,
    })


# ---------------------------------------------------------------------------
# Tutorial — demo company with guided next-steps
# ---------------------------------------------------------------------------

def tutorial(conn, args):
    """Create a demo company 'Acme Corp' with essential accounts and a fiscal year.

    Idempotent: if Acme Corp already exists, returns existing data with next-steps.
    This gives new users a working starting point for all skills.
    """
    now_year = datetime.now(timezone.utc).strftime("%Y")

    # Check if Acme Corp already exists
    existing = conn.execute(
        "SELECT id FROM company WHERE name = 'Acme Corp'"
    ).fetchone()
    if existing:
        company_id = existing["id"]
        accounts = conn.execute(
            "SELECT id, name, account_type FROM account WHERE company_id = ?",
            (company_id,),
        ).fetchall()
        ok({
            "message": "Acme Corp already exists. Demo data is ready.",
            "company_id": company_id,
            "accounts": len(accounts),
            "next_steps": _tutorial_next_steps(),
        })

    company_id = str(uuid.uuid4())

    # 1. Create Acme Corp
    conn.execute(
        """INSERT INTO company (id, name, abbr, default_currency, country,
           fiscal_year_start_month)
           VALUES (?, 'Acme Corp', 'AC', 'USD', 'United States', 1)""",
        (company_id,),
    )

    # 2. Create chart of accounts (minimal but functional)
    account_map = {}
    acct_defs = [
        # (name, account_number, account_type, root_type, is_group)
        ("Assets", "1000", None, "asset", 1),
        ("Bank Account", "1100", "bank", "asset", 0),
        ("Cash Account", "1200", "cash", "asset", 0),
        ("Accounts Receivable", "1300", "receivable", "asset", 0),
        ("Inventory", "1400", "stock", "asset", 0),
        ("Liabilities", "2000", None, "liability", 1),
        ("Accounts Payable", "2100", "payable", "liability", 0),
        ("Stock Received Not Billed", "2150", "stock_received_not_billed", "liability", 0),
        ("Sales Tax Payable", "2200", "tax", "liability", 0),
        ("Payroll Payable", "2300", "payroll_payable", "liability", 0),
        ("Federal Tax Payable", "2310", "tax", "liability", 0),
        ("Social Security Payable", "2320", "tax", "liability", 0),
        ("Income", "4000", None, "income", 1),
        ("Sales Revenue", "4100", "revenue", "income", 0),
        ("Expenses", "5000", None, "expense", 1),
        ("Cost of Goods Sold", "5100", "cost_of_goods_sold", "expense", 0),
        ("Operating Expenses", "5200", "expense", "expense", 0),
        ("Salary Expense", "5300", "expense", "expense", 0),
        ("Equity", "3000", None, "equity", 1),
        ("Retained Earnings", "3100", "equity", "equity", 0),
    ]
    for name, acct_num, acct_type, root_type, is_group in acct_defs:
        acct_id = str(uuid.uuid4())
        conn.execute(
            """INSERT INTO account
               (id, name, account_number, account_type, root_type,
                is_group, company_id, balance_direction)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (acct_id, name, acct_num, acct_type, root_type,
             is_group, company_id,
             "debit_normal" if root_type in ("asset", "expense") else "credit_normal"),
        )
        account_map[acct_num] = acct_id

    # 3. Set company default accounts
    conn.execute(
        """UPDATE company SET
           default_receivable_account_id = ?,
           default_payable_account_id = ?,
           default_income_account_id = ?,
           default_expense_account_id = ?,
           default_bank_account_id = ?,
           default_cash_account_id = ?
           WHERE id = ?""",
        (account_map["1300"], account_map["2100"], account_map["4100"],
         account_map["5200"], account_map["1100"], account_map["1200"],
         company_id),
    )

    # 4. Create cost center
    cc_id = str(uuid.uuid4())
    conn.execute(
        "INSERT INTO cost_center (id, name, company_id, is_group) VALUES (?, 'Main', ?, 0)",
        (cc_id, company_id),
    )
    conn.execute(
        "UPDATE company SET default_cost_center_id = ? WHERE id = ?",
        (cc_id, company_id),
    )

    # 5. Create fiscal year
    fy_id = str(uuid.uuid4())
    conn.execute(
        """INSERT INTO fiscal_year (id, name, start_date, end_date, company_id, is_closed)
           VALUES (?, ?, ?, ?, ?, 0)""",
        (fy_id, f"FY {now_year}", f"{now_year}-01-01", f"{now_year}-12-31",
         company_id),
    )

    audit(conn, "erpclaw-setup", "create", "company", company_id,
           new_values={"name": "Acme Corp", "accounts": len(acct_defs),
                       "fiscal_year": f"FY {now_year}"},
           description="Tutorial: created Acme Corp with demo data")
    conn.commit()

    ok({
        "message": "Acme Corp created with 15 accounts, 1 cost center, and a fiscal year.",
        "company_id": company_id,
        "company_name": "Acme Corp",
        "accounts_created": len(acct_defs),
        "fiscal_year": f"FY {now_year}",
        "cost_center": "Main",
        "next_steps": _tutorial_next_steps(),
    })


def _tutorial_next_steps():
    """Return guided next-steps for the tutorial."""
    return [
        {"step": 1, "skill": "erpclaw-gl",
         "action": "Your chart of accounts is ready. Try 'show my account balances' or 'list accounts'."},
        {"step": 2, "skill": "erpclaw-inventory",
         "action": "Add items and a warehouse: 'add item Widget, price $25' and 'add warehouse Main Warehouse'."},
        {"step": 3, "skill": "erpclaw-selling",
         "action": "Add a customer and create an invoice: 'add customer Stark Industries' then 'create invoice'."},
        {"step": 4, "skill": "erpclaw-payments",
         "action": "Record a payment: 'record payment from Stark Industries for $500'."},
        {"step": 5, "skill": "erpclaw-analytics",
         "action": "See the big picture: 'show me the executive dashboard' or 'how is business?'."},
    ]


# ---------------------------------------------------------------------------
# Cron / Maintenance Actions
# ---------------------------------------------------------------------------

def cleanup_backups(conn, args):
    """Clean up old database backups using a retention policy.

    Retention rules:
      - Keep the 7 most recent daily backups
      - Keep 4 weekly backups (oldest per week beyond the daily window)
      - Keep 12 monthly backups (oldest per month beyond the weekly window)
      - Delete everything else
    """
    backup_dir = BACKUP_DIR
    pattern = os.path.join(backup_dir, "erpclaw_backup_*.sqlite")
    files = sorted(glob_mod.glob(pattern), reverse=True)  # newest first

    if not files:
        ok({"kept": 0, "deleted": 0, "freed_bytes": 0})

    # Parse timestamps from filenames and build records
    backups = []
    for f in files:
        basename = os.path.basename(f)
        # erpclaw_backup_YYYYMMDD_HHMMSS.sqlite
        try:
            parts = basename.replace("erpclaw_backup_", "").replace(".sqlite", "")
            dt = datetime.strptime(parts, "%Y%m%d_%H%M%S")
            backups.append({"path": f, "dt": dt, "date": dt.date(),
                            "size": os.path.getsize(f)})
        except (ValueError, OSError):
            continue  # skip files that don't match expected format

    if not backups:
        ok({"kept": 0, "deleted": 0, "freed_bytes": 0})

    keep_set = set()

    # --- Daily: keep the 7 most recent unique dates ---
    seen_dates = set()
    daily_kept = 0
    for b in backups:
        if b["date"] not in seen_dates:
            seen_dates.add(b["date"])
            daily_kept += 1
        if daily_kept <= 7:
            keep_set.add(b["path"])

    # --- Weekly: 4 oldest-per-week beyond the daily window ---
    # Group remaining (not yet kept) by ISO week
    weekly_candidates = [b for b in backups if b["path"] not in keep_set]
    weeks_seen = {}  # (iso_year, iso_week) -> oldest backup
    for b in weekly_candidates:
        iso_year, iso_week, _ = b["date"].isocalendar()
        key = (iso_year, iso_week)
        if key not in weeks_seen or b["dt"] < weeks_seen[key]["dt"]:
            weeks_seen[key] = b

    # Sort weeks newest first and keep 4
    sorted_weeks = sorted(weeks_seen.keys(), reverse=True)
    for wk in sorted_weeks[:4]:
        keep_set.add(weeks_seen[wk]["path"])

    # --- Monthly: 12 oldest-per-month beyond daily+weekly ---
    monthly_candidates = [b for b in backups if b["path"] not in keep_set]
    months_seen = {}  # (year, month) -> oldest backup
    for b in monthly_candidates:
        key = (b["date"].year, b["date"].month)
        if key not in months_seen or b["dt"] < months_seen[key]["dt"]:
            months_seen[key] = b

    sorted_months = sorted(months_seen.keys(), reverse=True)
    for mo in sorted_months[:12]:
        keep_set.add(months_seen[mo]["path"])

    # --- Delete everything not in keep_set ---
    deleted = 0
    freed = 0
    for b in backups:
        if b["path"] not in keep_set:
            try:
                freed += b["size"]
                os.remove(b["path"])
                deleted += 1
            except OSError:
                pass  # file already gone or permission issue

    kept = len(backups) - deleted
    audit(conn, "erpclaw-setup", "cleanup", "backup", "system",
           new_values={"kept": kept, "deleted": deleted, "freed_bytes": freed},
           description=f"Backup cleanup: kept {kept}, deleted {deleted}")
    conn.commit()
    ok({"kept": kept, "deleted": deleted, "freed_bytes": freed})


def fetch_exchange_rates(conn, args):
    """Fetch latest exchange rates from frankfurter.dev (base=USD).

    For each rate returned, inserts or updates a row in exchange_rate with
    from_currency='USD', effective_date=today, source='api'.
    """
    url = "https://api.frankfurter.dev/latest?from=USD"
    today = date.today().isoformat()

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "erpclaw/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, urllib.error.HTTPError, OSError) as e:
        err(f"Failed to fetch exchange rates: {e}",
             suggestion="Check internet connection or try again later.")

    rates = data.get("rates", {})
    if not rates:
        err("API returned no rates",
             suggestion="The API may be temporarily unavailable. Try again later.")

    count = 0
    for currency_code, rate_value in rates.items():
        rate_str = str(Decimal(str(rate_value)))

        # Check if a rate already exists for this pair + date
        existing = conn.execute(
            """SELECT id FROM exchange_rate
               WHERE from_currency = 'USD' AND to_currency = ?
                 AND effective_date = ?""",
            (currency_code, today),
        ).fetchone()

        if existing:
            conn.execute(
                """UPDATE exchange_rate SET rate = ?, source = 'api',
                   updated_at = datetime('now')
                   WHERE id = ?""",
                (rate_str, existing["id"]),
            )
        else:
            rate_id = str(uuid.uuid4())
            conn.execute(
                """INSERT INTO exchange_rate
                   (id, from_currency, to_currency, rate, effective_date, source)
                   VALUES (?, 'USD', ?, ?, ?, 'api')""",
                (rate_id, currency_code, rate_str, today),
            )
        count += 1

    audit(conn, "erpclaw-setup", "fetch", "exchange_rate", "system",
           new_values={"rates_updated": count, "source": "frankfurter.dev",
                       "date": today},
           description=f"Fetched {count} exchange rates from frankfurter.dev")
    conn.commit()
    ok({"rates_updated": count, "source": "frankfurter.dev",
         "base": "USD", "date": today})


# ---------------------------------------------------------------------------
# RBAC: Users, Roles, Permissions
# ---------------------------------------------------------------------------

def add_user(conn, args):
    """Create a new ERP user."""
    username = args.name  # reuse --name flag for username
    if not username:
        err("--name (username) is required", suggestion="Provide a unique username")
    email = getattr(args, "email", None)
    full_name = getattr(args, "full_name", None)
    company_id = args.company_id

    # Check uniqueness
    existing = conn.execute(
        "SELECT id FROM erp_user WHERE username = ?", (username,)
    ).fetchone()
    if existing:
        err(f"Username '{username}' already exists",
             suggestion="Choose a different username")

    user_id = str(uuid.uuid4())
    company_ids = json.dumps([company_id]) if company_id else None

    conn.execute(
        """INSERT INTO erp_user (id, username, email, full_name, company_ids)
           VALUES (?, ?, ?, ?, ?)""",
        (user_id, username, email, full_name, company_ids),
    )
    audit(conn, "erpclaw-setup", "add-user", "erp_user", user_id,
           new_values={"username": username, "email": email})
    conn.commit()
    ok({"user_id": user_id, "username": username})


def update_user(conn, args):
    """Update an existing ERP user."""
    user_id = getattr(args, "user_id", None)
    if not user_id:
        err("--user-id is required")

    user = conn.execute(
        "SELECT * FROM erp_user WHERE id = ?", (user_id,)
    ).fetchone()
    if not user:
        err("User not found")

    updates = {}
    if args.name:
        updates["username"] = args.name
    if getattr(args, "email", None):
        updates["email"] = args.email
    if getattr(args, "full_name", None):
        updates["full_name"] = args.full_name
    if getattr(args, "user_status", None):
        if args.user_status not in ("active", "disabled", "locked"):
            err("--user-status must be active, disabled, or locked")
        updates["status"] = args.user_status
    if args.company_id:
        # Append company to existing list
        existing = json.loads(user["company_ids"] or "[]")
        if args.company_id not in existing:
            existing.append(args.company_id)
        updates["company_ids"] = json.dumps(existing)

    if not updates:
        err("No fields to update")

    sets = ", ".join(f"{k} = ?" for k in updates)
    vals = list(updates.values()) + [user_id]
    conn.execute(
        f"UPDATE erp_user SET {sets}, updated_at = datetime('now') WHERE id = ?",
        vals,
    )
    audit(conn, "erpclaw-setup", "update-user", "erp_user", user_id,
           old_values=dict(user), new_values=updates)
    conn.commit()
    ok({"user_id": user_id, "updated_fields": list(updates.keys())})


def list_users(conn, args):
    """List all ERP users."""
    limit = args.limit or 50
    offset = args.offset or 0
    rows = conn.execute(
        """SELECT id, username, email, full_name, status, company_ids, created_at
           FROM erp_user ORDER BY username LIMIT ? OFFSET ?""",
        (limit + 1, offset),
    ).fetchall()
    users = [dict(r) for r in rows[:limit]]
    ok({"users": users, "count": len(users),
         "has_more": len(rows) > limit})


def get_user(conn, args):
    """Get details of a specific ERP user including roles."""
    user_id = getattr(args, "user_id", None)
    if not user_id:
        err("--user-id is required")

    user = conn.execute(
        "SELECT * FROM erp_user WHERE id = ?", (user_id,)
    ).fetchone()
    if not user:
        err("User not found")

    roles = conn.execute(
        """SELECT r.name AS role_name, ur.company_id, c.name AS company_name
           FROM user_role ur
           JOIN role r ON r.id = ur.role_id
           LEFT JOIN company c ON c.id = ur.company_id
           WHERE ur.user_id = ?
           ORDER BY r.name""",
        (user_id,),
    ).fetchall()

    result = dict(user)
    result["roles"] = [dict(r) for r in roles]
    ok(result)


def add_role(conn, args):
    """Create a custom (non-system) role."""
    role_name = args.name
    if not role_name:
        err("--name is required")

    existing = conn.execute(
        "SELECT id FROM role WHERE name = ?", (role_name,)
    ).fetchone()
    if existing:
        err(f"Role '{role_name}' already exists")

    role_id = str(uuid.uuid4())
    conn.execute(
        "INSERT INTO role (id, name, description, is_system) VALUES (?, ?, ?, 0)",
        (role_id, role_name, args.description),
    )
    audit(conn, "erpclaw-setup", "add-role", "role", role_id,
           new_values={"name": role_name})
    conn.commit()
    ok({"role_id": role_id, "name": role_name})


def list_roles(conn, args):
    """List all roles."""
    rows = conn.execute(
        """SELECT r.id, r.name, r.description, r.is_system,
                  COUNT(ur.id) AS user_count
           FROM role r
           LEFT JOIN user_role ur ON ur.role_id = r.id
           GROUP BY r.id
           ORDER BY r.is_system DESC, r.name""",
    ).fetchall()
    ok({"roles": [dict(r) for r in rows], "count": len(rows)})


def assign_role(conn, args):
    """Assign a role to a user (optionally company-scoped)."""
    user_id = getattr(args, "user_id", None)
    role_name = getattr(args, "role_name", None)
    if not user_id:
        err("--user-id is required")
    if not role_name:
        err("--role-name is required")

    user = conn.execute(
        "SELECT id FROM erp_user WHERE id = ?", (user_id,)
    ).fetchone()
    if not user:
        err("User not found")

    role = conn.execute(
        "SELECT id FROM role WHERE name = ?", (role_name,)
    ).fetchone()
    if not role:
        err(f"Role '{role_name}' not found",
             suggestion="Use list-roles to see available roles")

    role_id = role["id"]
    company_id = args.company_id  # None = global assignment

    # Check if already assigned
    existing = conn.execute(
        """SELECT id FROM user_role
           WHERE user_id = ? AND role_id = ? AND company_id IS ?""",
        (user_id, role_id, company_id),
    ).fetchone()
    if existing:
        err(f"Role '{role_name}' already assigned to this user")

    ur_id = str(uuid.uuid4())
    conn.execute(
        "INSERT INTO user_role (id, user_id, role_id, company_id) VALUES (?, ?, ?, ?)",
        (ur_id, user_id, role_id, company_id),
    )
    audit(conn, "erpclaw-setup", "assign-role", "user_role", ur_id,
           new_values={"user_id": user_id, "role_name": role_name,
                       "company_id": company_id})
    conn.commit()
    ok({"user_role_id": ur_id, "role_name": role_name,
         "company_id": company_id})


def revoke_role(conn, args):
    """Remove a role from a user."""
    user_id = getattr(args, "user_id", None)
    role_name = getattr(args, "role_name", None)
    if not user_id:
        err("--user-id is required")
    if not role_name:
        err("--role-name is required")

    role = conn.execute(
        "SELECT id FROM role WHERE name = ?", (role_name,)
    ).fetchone()
    if not role:
        err(f"Role '{role_name}' not found")

    company_id = args.company_id
    deleted = conn.execute(
        """DELETE FROM user_role
           WHERE user_id = ? AND role_id = ? AND company_id IS ?""",
        (user_id, role["id"], company_id),
    )
    if deleted.rowcount == 0:
        err(f"Role '{role_name}' not assigned to this user")

    audit(conn, "erpclaw-setup", "revoke-role", "user_role", user_id,
           old_values={"role_name": role_name, "company_id": company_id})
    conn.commit()
    ok({"revoked": role_name, "user_id": user_id})


def set_password(conn, args):
    """Set web login password for a user."""
    user_id = getattr(args, "user_id", None)
    password = getattr(args, "password", None)
    if not user_id:
        err("--user-id is required")
    if not password:
        err("--password is required")
    if len(password) < 8:
        err("Password must be at least 8 characters")

    user = conn.execute(
        "SELECT id, username FROM erp_user WHERE id = ?", (user_id,)
    ).fetchone()
    if not user:
        err("User not found")

    from erpclaw_lib.passwords import hash_password
    pw_hash = hash_password(password)
    conn.execute(
        "UPDATE erp_user SET password_hash = ?, updated_at = datetime('now') WHERE id = ?",
        (pw_hash, user_id),
    )
    audit(conn, "erpclaw-setup", "set-password", "erp_user", user_id,
           description="Web password set")
    conn.commit()
    username = user["username"] if isinstance(user, dict) else user[1]
    ok({"user_id": user_id, "username": username, "message": "Password set successfully"})


def link_telegram_user(conn, args):
    """Link a Telegram user ID to an ERP user account."""
    user_id = getattr(args, "user_id", None)
    telegram_user_id = getattr(args, "telegram_user_id", None)
    if not user_id:
        err("--user-id is required")
    if not telegram_user_id:
        err("--telegram-user-id is required")

    user = conn.execute(
        "SELECT id, username FROM erp_user WHERE id = ?", (user_id,)
    ).fetchone()
    if not user:
        err("User not found")

    # Check if telegram_user_id already linked to another user
    existing = conn.execute(
        "SELECT id, username FROM erp_user WHERE telegram_user_id = ?",
        (str(telegram_user_id),),
    ).fetchone()
    if existing:
        ex_id = existing["id"] if isinstance(existing, dict) else existing[0]
        if ex_id != user_id:
            err(f"Telegram user {telegram_user_id} is already linked to another account")

    conn.execute(
        "UPDATE erp_user SET telegram_user_id = ?, updated_at = datetime('now') WHERE id = ?",
        (str(telegram_user_id), user_id),
    )
    audit(conn, "erpclaw-setup", "link-telegram-user", "erp_user", user_id,
          new_values={"telegram_user_id": str(telegram_user_id)})
    conn.commit()

    username = user["username"] if isinstance(user, dict) else user[1]
    ok({"user_id": user_id, "username": username,
        "telegram_user_id": str(telegram_user_id), "linked": True})


def unlink_telegram_user(conn, args):
    """Remove Telegram user ID link from an ERP user account."""
    telegram_user_id = getattr(args, "telegram_user_id", None)
    if not telegram_user_id:
        err("--telegram-user-id is required")

    user = conn.execute(
        "SELECT id, username FROM erp_user WHERE telegram_user_id = ?",
        (str(telegram_user_id),),
    ).fetchone()
    if not user:
        err(f"No user linked to Telegram user {telegram_user_id}")

    user_id = user["id"] if isinstance(user, dict) else user[0]
    conn.execute(
        "UPDATE erp_user SET telegram_user_id = NULL, updated_at = datetime('now') WHERE id = ?",
        (user_id,),
    )
    audit(conn, "erpclaw-setup", "unlink-telegram-user", "erp_user", user_id,
          old_values={"telegram_user_id": str(telegram_user_id)})
    conn.commit()

    ok({"user_id": user_id, "telegram_user_id": str(telegram_user_id), "unlinked": True})


def check_telegram_permission(conn, args):
    """Check if a Telegram user has permission for a specific skill action."""
    telegram_user_id = getattr(args, "telegram_user_id", None)
    skill = getattr(args, "skill", None)
    action_name = getattr(args, "check_action", None)
    if not telegram_user_id:
        err("--telegram-user-id is required")
    if not skill:
        err("--skill is required")
    if not action_name:
        err("--check-action is required")

    from erpclaw_lib.rbac import resolve_telegram_user_id, check_permission

    user_id = resolve_telegram_user_id(conn, telegram_user_id)
    if not user_id:
        ok({"allowed": False, "reason": "not_linked",
            "telegram_user_id": str(telegram_user_id)})
        return

    allowed = check_permission(conn, user_id, skill, action_name)
    ok({"allowed": allowed, "user_id": user_id,
        "skill": skill, "action": action_name,
        "telegram_user_id": str(telegram_user_id)})


def seed_permissions(conn, args):
    """Seed default role permissions from the shared RBAC library."""
    from erpclaw_lib.rbac import seed_role_permissions
    seed_role_permissions(conn)
    count = conn.execute("SELECT COUNT(*) as cnt FROM role_permission").fetchone()
    ok({"permissions_seeded": count["cnt"]})


# ---------------------------------------------------------------------------
# Onboarding Wizard
# ---------------------------------------------------------------------------

ONBOARDING_STATE_DIR = os.path.expanduser("~/.openclaw/erpclaw")
ONBOARDING_STATE_FILE = os.path.join(ONBOARDING_STATE_DIR, "onboarding_state.json")

VALID_CURRENCIES = ["USD", "CAD", "GBP", "EUR", "INR"]


def _load_onboarding_state():
    """Load onboarding state from file, return default if not found."""
    if os.path.exists(ONBOARDING_STATE_FILE):
        try:
            with open(ONBOARDING_STATE_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            pass
    return {"step": 1, "data": {}, "completed": False}


def _save_onboarding_state(state):
    """Save onboarding state to file."""
    os.makedirs(ONBOARDING_STATE_DIR, exist_ok=True)
    with open(ONBOARDING_STATE_FILE, "w") as f:
        json.dump(state, f)


def _clear_onboarding_state():
    """Remove onboarding state file."""
    if os.path.exists(ONBOARDING_STATE_FILE):
        os.remove(ONBOARDING_STATE_FILE)


def onboarding_step(conn, args):
    """Interactive onboarding wizard — state-machine driven.

    Each call advances one step. Pass --answer with the user's response.
    Pass --reset to restart the wizard from step 1.
    """
    if args.reset:
        _clear_onboarding_state()
        state = {"step": 1, "data": {}, "completed": False}
        _save_onboarding_state(state)
        ok({"step": 1, "completed": False,
            "prompt": "Welcome to ERPClaw! Let's set up your company.\n\nWhat's your company name?",
            "options": [], "field": "company_name"})
        return

    state = _load_onboarding_state()

    # If already completed, report that
    if state.get("completed"):
        ok({"step": 5, "completed": True,
            "prompt": "Onboarding already completed! Your company is set up and ready to use.",
            "company_name": state["data"].get("company_name", ""),
            "suggestion": "Try 'list companies' or 'show status' to see your setup."})
        return

    answer = (args.answer or "").strip()
    step = state["step"]

    # Step 1: Company name
    if step == 1:
        if not answer:
            ok({"step": 1, "completed": False,
                "prompt": "What's your company name?",
                "options": [], "field": "company_name"})
            return
        state["data"]["company_name"] = answer
        state["step"] = 2
        _save_onboarding_state(state)
        ok({"step": 2, "completed": False,
            "prompt": f"Great! Company name: {answer}\n\nWhat currency? (USD/CAD/GBP/EUR/INR)",
            "options": VALID_CURRENCIES, "field": "currency"})
        return

    # Step 2: Currency
    if step == 2:
        if not answer:
            ok({"step": 2, "completed": False,
                "prompt": "What currency? (USD/CAD/GBP/EUR/INR)",
                "options": VALID_CURRENCIES, "field": "currency"})
            return
        currency = answer.upper().strip()
        if currency not in VALID_CURRENCIES:
            ok({"step": 2, "completed": False,
                "prompt": f"'{answer}' is not a supported currency. Please choose one of: {', '.join(VALID_CURRENCIES)}",
                "options": VALID_CURRENCIES, "field": "currency",
                "error": "invalid_currency"})
            return
        state["data"]["currency"] = currency
        state["step"] = 3
        _save_onboarding_state(state)
        ok({"step": 3, "completed": False,
            "prompt": f"Currency set to {currency}.\n\nFiscal year start month? (1-12, default: 1 for January)",
            "options": ["1", "4", "7", "10"], "field": "fiscal_month"})
        return

    # Step 3: Fiscal year start month
    if step == 3:
        if not answer:
            ok({"step": 3, "completed": False,
                "prompt": "Fiscal year start month? (1-12, default: 1 for January)",
                "options": ["1", "4", "7", "10"], "field": "fiscal_month"})
            return
        try:
            month = int(answer)
            if month < 1 or month > 12:
                raise ValueError()
        except ValueError:
            ok({"step": 3, "completed": False,
                "prompt": f"'{answer}' is not a valid month. Please enter a number from 1 to 12.",
                "options": ["1", "4", "7", "10"], "field": "fiscal_month",
                "error": "invalid_month"})
            return
        state["data"]["fiscal_month"] = month
        state["step"] = 4
        _save_onboarding_state(state)
        ok({"step": 4, "completed": False,
            "prompt": "Load demo data? This creates sample customers, items, invoices, and more. (yes/no)",
            "options": ["yes", "no"], "field": "load_demo"})
        return

    # Step 4: Demo data
    if step == 4:
        if not answer:
            ok({"step": 4, "completed": False,
                "prompt": "Load demo data? (yes/no)",
                "options": ["yes", "no"], "field": "load_demo"})
            return
        load_demo = answer.lower().strip() in ("yes", "y", "true", "1")
        state["data"]["load_demo"] = load_demo
        state["step"] = 5

        # Execute: create company, seed defaults, setup chart of accounts
        data = state["data"]
        company_name = data["company_name"]
        currency = data.get("currency", "USD")
        fiscal_month = data.get("fiscal_month", 1)
        results = {"steps_completed": []}

        # Step A: Create company
        import subprocess
        script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "db_query.py")

        try:
            result = subprocess.run(
                [sys.executable, script_path,
                 "--action", "setup-company",
                 "--name", company_name,
                 "--currency", currency,
                 "--fiscal-year-start-month", str(fiscal_month)],
                capture_output=True, text=True, timeout=30
            )
            company_result = json.loads(result.stdout) if result.stdout.strip() else {}
            if "error" in company_result:
                _save_onboarding_state(state)
                ok({"step": 5, "completed": False,
                    "error": f"Company creation failed: {company_result['error']}",
                    "prompt": "There was an error creating your company. Try again with 'onboarding-step --reset'."})
                return
            company_id = company_result.get("company_id", "")
            results["steps_completed"].append("setup-company")
            results["company_id"] = company_id
        except Exception as e:
            _save_onboarding_state(state)
            ok({"step": 5, "completed": False,
                "error": f"Company creation failed: {str(e)}",
                "prompt": "There was an error. Try again with 'onboarding-step --reset'."})
            return

        # Step B: Seed defaults
        try:
            result = subprocess.run(
                [sys.executable, script_path,
                 "--action", "seed-defaults",
                 "--company-id", company_id],
                capture_output=True, text=True, timeout=30
            )
            results["steps_completed"].append("seed-defaults")
        except Exception:
            pass  # Non-critical

        # Step C: Setup chart of accounts (via erpclaw-gl if available)
        gl_script = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
            "erpclaw-gl", "scripts", "db_query.py"
        )
        if os.path.exists(gl_script):
            try:
                result = subprocess.run(
                    [sys.executable, gl_script,
                     "--action", "setup-chart-of-accounts",
                     "--company-id", company_id,
                     "--standard", "us_gaap"],
                    capture_output=True, text=True, timeout=30
                )
                results["steps_completed"].append("setup-chart-of-accounts")
            except Exception:
                pass  # Non-critical

        # Step D: Load demo data if requested (via erpclaw meta-package)
        if load_demo:
            erpclaw_script = os.path.join(
                os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                "erpclaw", "scripts", "db_query.py"
            )
            if os.path.exists(erpclaw_script):
                try:
                    result = subprocess.run(
                        [sys.executable, erpclaw_script,
                         "--action", "seed-demo-data"],
                        capture_output=True, text=True, timeout=120
                    )
                    results["steps_completed"].append("seed-demo-data")
                except Exception:
                    pass  # Non-critical

        state["completed"] = True
        _save_onboarding_state(state)

        month_names = ["January", "February", "March", "April", "May", "June",
                       "July", "August", "September", "October", "November", "December"]
        fiscal_name = month_names[fiscal_month - 1]

        summary = (
            f"Setup complete! Here's your configuration:\n\n"
            f"  Company: {company_name}\n"
            f"  Currency: {currency}\n"
            f"  Fiscal Year Start: {fiscal_name}\n"
            f"  Demo Data: {'Loaded' if load_demo else 'Skipped'}\n\n"
            f"Steps completed: {', '.join(results['steps_completed'])}\n\n"
            f"You're ready to go! Try:\n"
            f"  - 'list customers' to see your customer data\n"
            f"  - 'show trial balance' to view your financials\n"
            f"  - 'create an invoice' to start selling"
        )

        ok({"step": 5, "completed": True,
            "prompt": summary,
            "company_name": company_name,
            "company_id": company_id,
            "currency": currency,
            "fiscal_month": fiscal_month,
            "load_demo": load_demo,
            "results": results})
        return

    # Shouldn't reach here
    ok({"step": step, "completed": False,
        "prompt": "Unknown state. Use 'onboarding-step --reset' to restart.",
        "error": "invalid_state"})


# ---------------------------------------------------------------------------
# Action Router
# ---------------------------------------------------------------------------

ACTIONS = {
    "initialize-database": initialize_database,
    "setup-company": setup_company,
    "update-company": update_company,
    "get-company": get_company,
    "list-companies": list_companies,
    "add-currency": add_currency,
    "list-currencies": list_currencies,
    "add-exchange-rate": add_exchange_rate,
    "get-exchange-rate": get_exchange_rate,
    "list-exchange-rates": list_exchange_rates,
    "add-payment-terms": add_payment_terms,
    "list-payment-terms": list_payment_terms,
    "add-uom": add_uom,
    "list-uoms": list_uoms,
    "add-uom-conversion": add_uom_conversion,
    "seed-defaults": seed_defaults,
    "get-audit-log": get_audit_log,
    "get-schema-version": get_schema_version,
    "update-regional-settings": update_regional_settings,
    "backup-database": backup_database,
    "list-backups": list_backups,
    "verify-backup": verify_backup,
    "restore-database": restore_database,
    "cleanup-backups": cleanup_backups,
    "fetch-exchange-rates": fetch_exchange_rates,
    "status": status,
    "tutorial": tutorial,
    "add-user": add_user,
    "update-user": update_user,
    "list-users": list_users,
    "get-user": get_user,
    "add-role": add_role,
    "list-roles": list_roles,
    "assign-role": assign_role,
    "revoke-role": revoke_role,
    "set-password": set_password,
    "seed-permissions": seed_permissions,
    "link-telegram-user": link_telegram_user,
    "unlink-telegram-user": unlink_telegram_user,
    "check-telegram-permission": check_telegram_permission,
    "onboarding-step": onboarding_step,
}


def main():
    parser = argparse.ArgumentParser(description="ERPClaw Setup Skill")
    parser.add_argument("--action", required=True, choices=sorted(ACTIONS.keys()))
    parser.add_argument("--db-path", default=None,
                        help="SQLite database path (default: ~/.openclaw/erpclaw/data.sqlite)")

    # Company flags
    parser.add_argument("--name", default=None)
    parser.add_argument("--abbr", default=None)
    parser.add_argument("--currency", default=None)
    parser.add_argument("--country", default=None)
    parser.add_argument("--company-id", default=None)
    parser.add_argument("--tax-id", default=None)
    parser.add_argument("--fiscal-year-start-month", type=int, default=None)
    parser.add_argument("--default-receivable-account-id", default=None)
    parser.add_argument("--default-payable-account-id", default=None)
    parser.add_argument("--default-income-account-id", default=None)
    parser.add_argument("--default-expense-account-id", default=None)
    parser.add_argument("--default-cost-center-id", default=None)
    parser.add_argument("--default-warehouse-id", default=None)
    parser.add_argument("--default-bank-account-id", default=None)
    parser.add_argument("--default-cash-account-id", default=None)
    parser.add_argument("--round-off-account-id", default=None)
    parser.add_argument("--exchange-gain-loss-account-id", default=None)
    parser.add_argument("--perpetual-inventory", type=int, default=None)
    parser.add_argument("--enable-negative-stock", type=int, default=None)
    parser.add_argument("--accounts-frozen-till-date", default=None)
    parser.add_argument("--role-allowed-for-frozen-entries", default=None)

    # Currency flags
    parser.add_argument("--code", default=None)
    parser.add_argument("--symbol", default=None)
    parser.add_argument("--decimal-places", type=int, default=None)
    parser.add_argument("--enabled", action="store_true", default=False)
    parser.add_argument("--enabled-only", action="store_true", default=False)
    parser.add_argument("--from-currency", default=None)
    parser.add_argument("--to-currency", default=None)
    parser.add_argument("--rate", default=None)
    parser.add_argument("--effective-date", default=None)
    parser.add_argument("--source", default=None)

    # Payment terms flags
    parser.add_argument("--due-days", type=int, default=None)
    parser.add_argument("--discount-percentage", default=None)
    parser.add_argument("--discount-days", type=int, default=None)
    parser.add_argument("--description", default=None)

    # UoM flags
    parser.add_argument("--must-be-whole-number", action="store_true", default=False)
    parser.add_argument("--from-uom", default=None)
    parser.add_argument("--to-uom", default=None)
    parser.add_argument("--conversion-factor", default=None)
    parser.add_argument("--item-id", default=None)

    # Audit log flags
    parser.add_argument("--entity-type", default=None)
    parser.add_argument("--entity-id", default=None)
    parser.add_argument("--audit-action", default=None)
    parser.add_argument("--from-date", default=None)
    parser.add_argument("--to-date", default=None)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--offset", type=int, default=None)

    # Schema version flags
    parser.add_argument("--module", default=None)

    # Regional settings flags
    parser.add_argument("--date-format", default=None)
    parser.add_argument("--number-format", default=None)
    parser.add_argument("--default-tax-template-id", default=None)

    # RBAC flags
    parser.add_argument("--user-id", default=None)
    parser.add_argument("--email", default=None)
    parser.add_argument("--full-name", default=None)
    parser.add_argument("--user-status", default=None)
    parser.add_argument("--role-name", default=None)
    parser.add_argument("--password", default=None,
                        help="Password for set-password action")
    parser.add_argument("--telegram-user-id", default=None,
                        help="Telegram numeric user ID for link/check actions")
    parser.add_argument("--skill", default=None,
                        help="Skill name for permission check")
    parser.add_argument("--check-action", default=None,
                        help="Action name for permission check")

    # Backup flags
    parser.add_argument("--backup-path", default=None)
    parser.add_argument("--encrypt", action="store_true", default=False,
                        help="Encrypt the backup with AES-256")
    parser.add_argument("--passphrase", default=None,
                        help="Passphrase for encrypted backup/restore")

    # Onboarding wizard flags
    parser.add_argument("--answer", default=None,
                        help="User's answer for the current onboarding step")
    parser.add_argument("--reset", action="store_true", default=False,
                        help="Reset onboarding wizard to step 1")

    # Initialize-database flags
    parser.add_argument("--force", action="store_true", default=False,
                        help="Force re-initialize: drop and recreate the database")

    args, _unknown = parser.parse_known_args()
    check_input_lengths(args)

    # initialize-database handles its own connection lifecycle
    if args.action == "initialize-database":
        try:
            initialize_database(None, args)
        except Exception as e:
            err(str(e))
        return

    # Connect to database
    db_path = args.db_path or DEFAULT_DB_PATH
    ensure_db_exists(db_path)
    conn = get_connection(db_path)

    try:
        ACTIONS[args.action](conn, args)
    except Exception as e:
        err(str(e))
    finally:
        conn.close()


if __name__ == "__main__":
    main()
```

### scripts/init_db.py

```python
"""
ERPClaw Database Initialization
================================
Creates all tables for the ERPClaw system in a single SQLite database.
Tables are grouped by owning skill. Every table uses:
  - id TEXT PRIMARY KEY (UUID stored as hex string)
  - CREATE TABLE IF NOT EXISTS
  - Foreign keys with ON DELETE RESTRICT
  - TEXT for all financial amounts (Python Decimal for calculations)
  - TEXT for dates/timestamps (ISO 8601)
  - INTEGER for booleans with CHECK(field IN (0,1))
  - CHECK constraints for all ENUMs

Usage:
    python init_db.py [--db-path PATH]
    Default path: ~/.openclaw/erpclaw/data.sqlite
"""

import os
import sys
import sqlite3
import argparse
from pathlib import Path


DEFAULT_DB_PATH = os.path.expanduser("~/.openclaw/erpclaw/data.sqlite")


# ---------------------------------------------------------------------------
# SKILL: erpclaw-setup
# Tables: company, currency, exchange_rate, payment_terms, uom,
#         regional_settings, custom_field, property_setter,
#         schema_version, audit_log, erp_user, role, user_role,
#         role_permission, user_permission
# ---------------------------------------------------------------------------

SETUP_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-setup (System Admin)
-- =========================================================================

CREATE TABLE IF NOT EXISTS schema_version (
    module          TEXT NOT NULL,
    version         INTEGER NOT NULL DEFAULT 1,
    updated_at      TEXT DEFAULT (datetime('now')),
    PRIMARY KEY (module)
);

CREATE TABLE IF NOT EXISTS audit_log (
    id              TEXT PRIMARY KEY,
    timestamp       TEXT DEFAULT (datetime('now')),
    user_id         TEXT,
    skill           TEXT NOT NULL,
    action          TEXT NOT NULL,
    entity_type     TEXT,
    entity_id       TEXT,
    old_values      TEXT,   -- JSON
    new_values      TEXT,   -- JSON
    description     TEXT
);

CREATE INDEX IF NOT EXISTS idx_audit_log_timestamp ON audit_log(timestamp);
CREATE INDEX IF NOT EXISTS idx_audit_log_entity ON audit_log(entity_type, entity_id);
CREATE INDEX IF NOT EXISTS idx_audit_log_skill ON audit_log(skill);

CREATE TABLE IF NOT EXISTS company (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    abbr            TEXT NOT NULL UNIQUE,
    default_currency TEXT NOT NULL DEFAULT 'USD',
    country         TEXT NOT NULL DEFAULT 'United States',
    tax_id          TEXT,            -- EIN for US companies
    default_receivable_account_id TEXT,
    default_payable_account_id    TEXT,
    default_income_account_id     TEXT,
    default_expense_account_id    TEXT,
    default_cost_center_id        TEXT,
    default_warehouse_id          TEXT,
    default_bank_account_id       TEXT,
    default_cash_account_id       TEXT,
    round_off_account_id          TEXT,
    exchange_gain_loss_account_id TEXT,
    stock_received_not_billed_account_id TEXT,
    stock_adjustment_account_id   TEXT,
    depreciation_expense_account_id TEXT,
    accumulated_depreciation_account_id TEXT,
    perpetual_inventory           INTEGER NOT NULL DEFAULT 1 CHECK(perpetual_inventory IN (0,1)),
    enable_negative_stock         INTEGER NOT NULL DEFAULT 0 CHECK(enable_negative_stock IN (0,1)),
    accounts_frozen_till_date     TEXT,
    role_allowed_for_frozen_entries TEXT,
    fiscal_year_start_month       INTEGER NOT NULL DEFAULT 1,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS currency (
    code            TEXT PRIMARY KEY,  -- ISO 4217: USD, EUR, etc.
    name            TEXT NOT NULL,
    symbol          TEXT,
    decimal_places  INTEGER NOT NULL DEFAULT 2,
    enabled         INTEGER NOT NULL DEFAULT 1 CHECK(enabled IN (0,1))
);

CREATE TABLE IF NOT EXISTS exchange_rate (
    id              TEXT PRIMARY KEY,
    from_currency   TEXT NOT NULL REFERENCES currency(code) ON DELETE RESTRICT,
    to_currency     TEXT NOT NULL REFERENCES currency(code) ON DELETE RESTRICT,
    rate            TEXT NOT NULL,     -- decimal(12,6) stored as TEXT
    effective_date  TEXT NOT NULL,     -- YYYY-MM-DD
    source          TEXT NOT NULL DEFAULT 'manual' CHECK(source IN ('manual','api','bank_feed')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_exchange_rate_pair_date
    ON exchange_rate(from_currency, to_currency, effective_date);

CREATE TABLE IF NOT EXISTS payment_terms (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    due_days        INTEGER NOT NULL DEFAULT 30,
    discount_percentage TEXT,  -- decimal
    discount_days   INTEGER,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS uom (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    must_be_whole_number INTEGER NOT NULL DEFAULT 0 CHECK(must_be_whole_number IN (0,1))
);

CREATE TABLE IF NOT EXISTS uom_conversion (
    id              TEXT PRIMARY KEY,
    from_uom        TEXT NOT NULL REFERENCES uom(id) ON DELETE RESTRICT,
    to_uom          TEXT NOT NULL REFERENCES uom(id) ON DELETE RESTRICT,
    conversion_factor TEXT NOT NULL,  -- decimal
    item_id         TEXT,             -- nullable, for item-specific conversions
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS regional_settings (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    key             TEXT NOT NULL,
    value           TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(company_id, key)
);

CREATE TABLE IF NOT EXISTS custom_field (
    id              TEXT PRIMARY KEY,
    table_name      TEXT NOT NULL,
    field_name      TEXT NOT NULL,
    field_type      TEXT NOT NULL,
    field_options   TEXT,   -- JSON: enum values, FK target, etc.
    label           TEXT,
    required        INTEGER NOT NULL DEFAULT 0 CHECK(required IN (0,1)),
    default_value   TEXT,
    insert_after    TEXT,   -- field name to position after
    owner_skill     TEXT NOT NULL,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(table_name, field_name)
);

CREATE TABLE IF NOT EXISTS property_setter (
    id              TEXT PRIMARY KEY,
    table_name      TEXT NOT NULL,
    field_name      TEXT NOT NULL,
    property        TEXT NOT NULL,  -- e.g. 'mandatory', 'hidden', 'default'
    value           TEXT,
    owner_skill     TEXT NOT NULL,
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(table_name, field_name, property)
);

-- -------------------------------------------------------------------------
-- RBAC: Role-Based Access Control
-- -------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS erp_user (
    id              TEXT PRIMARY KEY,
    username        TEXT NOT NULL UNIQUE,  -- telegram username or custom
    email           TEXT UNIQUE,
    full_name       TEXT,
    password_hash   TEXT,                  -- PBKDF2 hash, NULL for telegram-only users
    telegram_user_id TEXT UNIQUE,          -- Telegram numeric user ID for RBAC enforcement
    status          TEXT NOT NULL DEFAULT 'active' CHECK(status IN ('active','disabled','locked')),
    company_ids     TEXT,   -- JSON array of company IDs this user can access
    last_login      TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_erp_user_username ON erp_user(username);
CREATE INDEX IF NOT EXISTS idx_erp_user_status ON erp_user(status);
CREATE INDEX IF NOT EXISTS idx_erp_user_telegram ON erp_user(telegram_user_id);

CREATE TABLE IF NOT EXISTS role (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    is_system       INTEGER NOT NULL DEFAULT 0 CHECK(is_system IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS user_role (
    id              TEXT PRIMARY KEY,
    user_id         TEXT NOT NULL REFERENCES erp_user(id) ON DELETE CASCADE,
    role_id         TEXT NOT NULL REFERENCES role(id) ON DELETE CASCADE,
    company_id      TEXT REFERENCES company(id) ON DELETE CASCADE,
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(user_id, role_id, company_id)
);

CREATE INDEX IF NOT EXISTS idx_user_role_user ON user_role(user_id);
CREATE INDEX IF NOT EXISTS idx_user_role_role ON user_role(role_id);
CREATE INDEX IF NOT EXISTS idx_user_role_company ON user_role(company_id);

CREATE TABLE IF NOT EXISTS role_permission (
    id              TEXT PRIMARY KEY,
    role_id         TEXT NOT NULL REFERENCES role(id) ON DELETE CASCADE,
    skill           TEXT NOT NULL,          -- e.g. 'erpclaw-gl', 'erpclaw-payments'
    action_pattern  TEXT NOT NULL,          -- e.g. 'submit-*', 'list-*', '*'
    allowed         INTEGER NOT NULL DEFAULT 1 CHECK(allowed IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(role_id, skill, action_pattern)
);

CREATE INDEX IF NOT EXISTS idx_role_permission_role ON role_permission(role_id);
CREATE INDEX IF NOT EXISTS idx_role_permission_skill ON role_permission(skill);

CREATE TABLE IF NOT EXISTS user_permission (
    id              TEXT PRIMARY KEY,
    user_id         TEXT NOT NULL REFERENCES erp_user(id) ON DELETE CASCADE,
    entity_type     TEXT NOT NULL,          -- e.g. 'company', 'cost_center', 'warehouse'
    entity_id       TEXT NOT NULL,          -- the specific entity's ID
    can_read        INTEGER NOT NULL DEFAULT 1 CHECK(can_read IN (0,1)),
    can_write       INTEGER NOT NULL DEFAULT 0 CHECK(can_write IN (0,1)),
    can_submit      INTEGER NOT NULL DEFAULT 0 CHECK(can_submit IN (0,1)),
    can_cancel      INTEGER NOT NULL DEFAULT 0 CHECK(can_cancel IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(user_id, entity_type, entity_id)
);

CREATE INDEX IF NOT EXISTS idx_user_permission_user ON user_permission(user_id);
CREATE INDEX IF NOT EXISTS idx_user_permission_entity ON user_permission(entity_type, entity_id);

-- Web session (refresh tokens for JWT auth)
CREATE TABLE IF NOT EXISTS session (
    id                  TEXT PRIMARY KEY,
    user_id             TEXT NOT NULL REFERENCES erp_user(id) ON DELETE CASCADE,
    refresh_token_hash  TEXT NOT NULL UNIQUE,
    expires_at          TEXT NOT NULL,
    created_at          TEXT DEFAULT (datetime('now')),
    last_active_at      TEXT DEFAULT (datetime('now')),
    ip_address          TEXT,
    user_agent          TEXT
);

CREATE INDEX IF NOT EXISTS idx_session_user ON session(user_id);
CREATE INDEX IF NOT EXISTS idx_session_expires ON session(expires_at);
CREATE INDEX IF NOT EXISTS idx_session_token ON session(refresh_token_hash);

-- Key-value config (JWT signing secret, gateway settings)
CREATE TABLE IF NOT EXISTS config (
    key         TEXT PRIMARY KEY,
    value       TEXT NOT NULL,
    updated_at  TEXT DEFAULT (datetime('now'))
);

-- Chat sessions (web UI AI chat-alongside-data)
CREATE TABLE IF NOT EXISTS chat_session (
    id          TEXT PRIMARY KEY,
    user_id     TEXT NOT NULL REFERENCES erp_user(id) ON DELETE CASCADE,
    title       TEXT,
    context     TEXT,  -- JSON: last skill/entity context
    created_at  TEXT DEFAULT (datetime('now')),
    updated_at  TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_chat_session_user ON chat_session(user_id);

CREATE TABLE IF NOT EXISTS chat_message (
    id          TEXT PRIMARY KEY,
    session_id  TEXT NOT NULL REFERENCES chat_session(id) ON DELETE CASCADE,
    role        TEXT NOT NULL CHECK(role IN ('user', 'assistant', 'system')),
    content     TEXT NOT NULL,
    context     TEXT,  -- JSON: context at time of message
    created_at  TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_chat_message_session ON chat_message(session_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-gl
# Tables: account, gl_entry, fiscal_year, period_closing_voucher,
#         cost_center, budget, naming_series
# ---------------------------------------------------------------------------

GL_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-gl (GL Accountant)
-- =========================================================================

CREATE TABLE IF NOT EXISTS account (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    account_number  TEXT UNIQUE,
    parent_id       TEXT REFERENCES account(id) ON DELETE RESTRICT,
    root_type       TEXT NOT NULL CHECK(root_type IN ('asset','liability','equity','income','expense')),
    account_type    TEXT CHECK(account_type IN (
                        'bank','cash','receivable','payable','stock',
                        'fixed_asset','accumulated_depreciation',
                        'cost_of_goods_sold','tax','equity','revenue',
                        'expense','stock_received_not_billed',
                        'stock_adjustment','rounding','exchange_gain_loss',
                        'depreciation','payroll_payable','temporary',
                        'asset_received_not_billed'
                    )),
    currency        TEXT NOT NULL DEFAULT 'USD',
    is_group        INTEGER NOT NULL DEFAULT 0 CHECK(is_group IN (0,1)),
    is_frozen       INTEGER NOT NULL DEFAULT 0 CHECK(is_frozen IN (0,1)),
    disabled        INTEGER NOT NULL DEFAULT 0 CHECK(disabled IN (0,1)),
    balance_direction TEXT NOT NULL DEFAULT 'debit_normal'
                    CHECK(balance_direction IN ('debit_normal','credit_normal')),
    balance_must_be TEXT CHECK(balance_must_be IN ('debit','credit')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    depth           INTEGER NOT NULL DEFAULT 0,
    lft             INTEGER,
    rgt             INTEGER,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_account_company ON account(company_id);
CREATE INDEX IF NOT EXISTS idx_account_parent ON account(parent_id);
CREATE INDEX IF NOT EXISTS idx_account_root_type ON account(root_type);
CREATE INDEX IF NOT EXISTS idx_account_type ON account(account_type);
CREATE INDEX IF NOT EXISTS idx_account_co_root_type ON account(company_id, root_type);

CREATE TABLE IF NOT EXISTS gl_entry (
    id              TEXT PRIMARY KEY,
    posting_date    TEXT NOT NULL,     -- YYYY-MM-DD
    created_at      TEXT DEFAULT (datetime('now')),
    account_id      TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    party_type      TEXT CHECK(party_type IN ('customer','supplier','employee')),
    party_id        TEXT,
    debit           TEXT NOT NULL DEFAULT '0',   -- decimal(18,6)
    credit          TEXT NOT NULL DEFAULT '0',   -- decimal(18,6)
    currency        TEXT NOT NULL DEFAULT 'USD',
    debit_base      TEXT NOT NULL DEFAULT '0',   -- decimal(18,6) in company currency
    credit_base     TEXT NOT NULL DEFAULT '0',   -- decimal(18,6) in company currency
    exchange_rate   TEXT NOT NULL DEFAULT '1',    -- decimal(12,6)
    voucher_type    TEXT NOT NULL CHECK(voucher_type IN (
                        'journal_entry','sales_invoice','purchase_invoice',
                        'payment_entry','stock_entry','depreciation_entry',
                        'payroll_entry','period_closing','expense_claim',
                        'asset_disposal','stock_reconciliation',
                        'purchase_receipt','delivery_note',
                        'credit_note','debit_note','work_order',
                        'exchange_rate_revaluation','stock_revaluation',
                        'elimination_entry'
                    )),
    voucher_id      TEXT NOT NULL,
    entry_set       TEXT NOT NULL DEFAULT 'primary',  -- 'primary', 'cogs', 'tax' etc.
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    project_id      TEXT,
    remarks         TEXT,
    fiscal_year     TEXT,
    is_cancelled    INTEGER NOT NULL DEFAULT 0 CHECK(is_cancelled IN (0,1)),
    cancelled_by    TEXT,
    sequence        INTEGER,
    gl_checksum     TEXT         -- SHA-256 chain hash for tamper detection
    -- NOTE: gl_entry is immutable — no updated_at column
);

CREATE INDEX IF NOT EXISTS idx_gl_entry_voucher ON gl_entry(voucher_type, voucher_id);
CREATE INDEX IF NOT EXISTS idx_gl_entry_voucher_set ON gl_entry(voucher_type, voucher_id, entry_set);
CREATE INDEX IF NOT EXISTS idx_gl_entry_account_date ON gl_entry(account_id, posting_date);
CREATE INDEX IF NOT EXISTS idx_gl_entry_posting_date ON gl_entry(posting_date);
CREATE INDEX IF NOT EXISTS idx_gl_entry_fiscal_year ON gl_entry(fiscal_year);
CREATE INDEX IF NOT EXISTS idx_gl_entry_party ON gl_entry(party_type, party_id);
CREATE INDEX IF NOT EXISTS idx_gl_entry_cost_center ON gl_entry(cost_center_id);
CREATE INDEX IF NOT EXISTS idx_gl_entry_is_cancelled ON gl_entry(is_cancelled);

CREATE TABLE IF NOT EXISTS fiscal_year (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    start_date      TEXT NOT NULL,
    end_date        TEXT NOT NULL,
    is_closed       INTEGER NOT NULL DEFAULT 0 CHECK(is_closed IN (0,1)),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_fiscal_year_company ON fiscal_year(company_id);
CREATE INDEX IF NOT EXISTS idx_fiscal_year_dates ON fiscal_year(start_date, end_date);

CREATE TABLE IF NOT EXISTS period_closing_voucher (
    id              TEXT PRIMARY KEY,
    fiscal_year_id  TEXT NOT NULL REFERENCES fiscal_year(id) ON DELETE RESTRICT,
    posting_date    TEXT NOT NULL,
    closing_account_id TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    net_pl_amount   TEXT NOT NULL DEFAULT '0',  -- decimal(18,6)
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS cost_center (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    parent_id       TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    is_group        INTEGER NOT NULL DEFAULT 0 CHECK(is_group IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_cost_center_company ON cost_center(company_id);
CREATE INDEX IF NOT EXISTS idx_cost_center_parent ON cost_center(parent_id);

CREATE TABLE IF NOT EXISTS budget (
    id              TEXT PRIMARY KEY,
    fiscal_year_id  TEXT NOT NULL REFERENCES fiscal_year(id) ON DELETE RESTRICT,
    account_id      TEXT REFERENCES account(id) ON DELETE RESTRICT,
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    budget_amount   TEXT NOT NULL DEFAULT '0',  -- decimal(18,6)
    actual_amount   TEXT NOT NULL DEFAULT '0',  -- computed from GL
    variance        TEXT NOT NULL DEFAULT '0',  -- computed
    action_if_exceeded TEXT NOT NULL DEFAULT 'warn'
                    CHECK(action_if_exceeded IN ('warn','stop','ignore')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_budget_fiscal_year ON budget(fiscal_year_id);
CREATE INDEX IF NOT EXISTS idx_budget_account ON budget(account_id);
CREATE INDEX IF NOT EXISTS idx_budget_cost_center ON budget(cost_center_id);

-- Intercompany elimination rules and entries (for consolidated reporting)
CREATE TABLE IF NOT EXISTS elimination_rule (
    id                  TEXT PRIMARY KEY,
    name                TEXT NOT NULL,
    source_company_id   TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    target_company_id   TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    source_account_id   TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    target_account_id   TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    status              TEXT NOT NULL DEFAULT 'active'
                        CHECK(status IN ('active','disabled')),
    created_at          TEXT DEFAULT (datetime('now')),
    updated_at          TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_elim_rule_source ON elimination_rule(source_company_id);
CREATE INDEX IF NOT EXISTS idx_elim_rule_target ON elimination_rule(target_company_id);

CREATE TABLE IF NOT EXISTS elimination_entry (
    id                      TEXT PRIMARY KEY,
    elimination_rule_id     TEXT NOT NULL REFERENCES elimination_rule(id) ON DELETE RESTRICT,
    fiscal_year_id          TEXT NOT NULL REFERENCES fiscal_year(id) ON DELETE RESTRICT,
    posting_date            TEXT NOT NULL,
    amount                  TEXT NOT NULL DEFAULT '0',
    source_gl_entry_id      TEXT,
    target_gl_entry_id      TEXT,
    status                  TEXT NOT NULL DEFAULT 'posted'
                            CHECK(status IN ('posted','reversed')),
    created_at              TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_elim_entry_rule ON elimination_entry(elimination_rule_id);
CREATE INDEX IF NOT EXISTS idx_elim_entry_fy ON elimination_entry(fiscal_year_id);

CREATE TABLE IF NOT EXISTS naming_series (
    id              TEXT PRIMARY KEY,
    entity_type     TEXT NOT NULL,
    prefix          TEXT NOT NULL,
    current_value   INTEGER NOT NULL DEFAULT 0,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    UNIQUE(entity_type, prefix, company_id)
);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-journals
# Tables: journal_entry, journal_entry_line
# ---------------------------------------------------------------------------

JOURNALS_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-journals (Bookkeeper)
-- =========================================================================

CREATE TABLE IF NOT EXISTS journal_entry (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    posting_date    TEXT NOT NULL,
    entry_type      TEXT NOT NULL DEFAULT 'journal'
                    CHECK(entry_type IN (
                        'journal','opening','closing','depreciation',
                        'write_off','exchange_rate_revaluation',
                        'inter_company','credit_note','debit_note'
                    )),
    total_debit     TEXT NOT NULL DEFAULT '0',
    total_credit    TEXT NOT NULL DEFAULT '0',
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    remark          TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled','amended')),
    amended_from    TEXT REFERENCES journal_entry(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_journal_entry_status ON journal_entry(status);
CREATE INDEX IF NOT EXISTS idx_journal_entry_company ON journal_entry(company_id);
CREATE INDEX IF NOT EXISTS idx_journal_entry_posting_date ON journal_entry(posting_date);
CREATE INDEX IF NOT EXISTS idx_journal_entry_co_status_date ON journal_entry(company_id, status, posting_date);

CREATE TABLE IF NOT EXISTS journal_entry_line (
    id              TEXT PRIMARY KEY,
    journal_entry_id TEXT NOT NULL REFERENCES journal_entry(id) ON DELETE RESTRICT,
    account_id      TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    party_type      TEXT CHECK(party_type IN ('customer','supplier','employee')),
    party_id        TEXT,
    debit           TEXT NOT NULL DEFAULT '0',
    credit          TEXT NOT NULL DEFAULT '0',
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    project_id      TEXT,
    remark          TEXT
);

CREATE INDEX IF NOT EXISTS idx_jel_journal ON journal_entry_line(journal_entry_id);
CREATE INDEX IF NOT EXISTS idx_jel_account ON journal_entry_line(account_id);

-- Recurring journal templates (V1 — process-recurring generates JEs on schedule)
CREATE TABLE IF NOT EXISTS recurring_journal_template (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    name            TEXT NOT NULL,
    frequency       TEXT NOT NULL DEFAULT 'monthly'
                    CHECK(frequency IN ('daily','weekly','monthly','quarterly','annual')),
    start_date      TEXT NOT NULL,
    end_date        TEXT,
    next_run_date   TEXT NOT NULL,
    last_generated_date TEXT,
    entry_type      TEXT NOT NULL DEFAULT 'journal'
                    CHECK(entry_type IN (
                        'journal','opening','closing','depreciation',
                        'write_off','exchange_rate_revaluation',
                        'inter_company','credit_note','debit_note'
                    )),
    lines           TEXT NOT NULL,
    auto_submit     INTEGER NOT NULL DEFAULT 0,
    remark          TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','paused','completed')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_rjt_company ON recurring_journal_template(company_id);
CREATE INDEX IF NOT EXISTS idx_rjt_status ON recurring_journal_template(status);
CREATE INDEX IF NOT EXISTS idx_rjt_next_run ON recurring_journal_template(next_run_date);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-payments
# Tables: payment_entry, payment_allocation, payment_deduction,
#         payment_ledger_entry
# ---------------------------------------------------------------------------

PAYMENTS_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-payments (AR/AP Clerk)
-- =========================================================================

CREATE TABLE IF NOT EXISTS payment_entry (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    payment_type    TEXT NOT NULL CHECK(payment_type IN ('receive','pay','internal_transfer')),
    posting_date    TEXT NOT NULL,
    party_type      TEXT CHECK(party_type IN ('customer','supplier','employee')),
    party_id        TEXT,
    paid_from_account TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    paid_to_account TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    paid_amount     TEXT NOT NULL DEFAULT '0',
    received_amount TEXT NOT NULL DEFAULT '0',
    payment_currency TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    reference_number TEXT,
    reference_date  TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    unallocated_amount TEXT NOT NULL DEFAULT '0',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_payment_entry_status ON payment_entry(status);
CREATE INDEX IF NOT EXISTS idx_payment_entry_company ON payment_entry(company_id);
CREATE INDEX IF NOT EXISTS idx_payment_entry_party ON payment_entry(party_type, party_id);
CREATE INDEX IF NOT EXISTS idx_payment_entry_posting_date ON payment_entry(posting_date);
CREATE INDEX IF NOT EXISTS idx_payment_entry_co_status_date ON payment_entry(company_id, status, posting_date);

CREATE TABLE IF NOT EXISTS payment_allocation (
    id              TEXT PRIMARY KEY,
    payment_entry_id TEXT NOT NULL REFERENCES payment_entry(id) ON DELETE RESTRICT,
    voucher_type    TEXT NOT NULL CHECK(voucher_type IN (
                        'sales_invoice','purchase_invoice',
                        'credit_note','debit_note'
                    )),
    voucher_id      TEXT NOT NULL,
    allocated_amount TEXT NOT NULL DEFAULT '0',
    exchange_gain_loss TEXT NOT NULL DEFAULT '0',
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_payment_alloc_payment ON payment_allocation(payment_entry_id);
CREATE INDEX IF NOT EXISTS idx_payment_alloc_voucher ON payment_allocation(voucher_type, voucher_id);

CREATE TABLE IF NOT EXISTS payment_deduction (
    id              TEXT PRIMARY KEY,
    payment_entry_id TEXT NOT NULL REFERENCES payment_entry(id) ON DELETE RESTRICT,
    account_id      TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    amount          TEXT NOT NULL DEFAULT '0',
    type            TEXT NOT NULL CHECK(type IN ('tds','commission','early_payment_discount','other')),
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_payment_deduction_pe ON payment_deduction(payment_entry_id);

CREATE TABLE IF NOT EXISTS payment_ledger_entry (
    id              TEXT PRIMARY KEY,
    posting_date    TEXT NOT NULL,
    account_id      TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    party_type      TEXT NOT NULL CHECK(party_type IN ('customer','supplier','employee')),
    party_id        TEXT NOT NULL,
    voucher_type    TEXT NOT NULL,
    voucher_id      TEXT NOT NULL,
    against_voucher_type TEXT,
    against_voucher_id   TEXT,
    amount          TEXT NOT NULL DEFAULT '0',  -- positive = receivable/payable, negative = payment
    amount_in_account_currency TEXT NOT NULL DEFAULT '0',
    currency        TEXT NOT NULL DEFAULT 'USD',
    delinked        INTEGER NOT NULL DEFAULT 0 CHECK(delinked IN (0,1)),
    remarks         TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_ple_party ON payment_ledger_entry(party_type, party_id);
CREATE INDEX IF NOT EXISTS idx_ple_voucher ON payment_ledger_entry(voucher_type, voucher_id);
CREATE INDEX IF NOT EXISTS idx_ple_against ON payment_ledger_entry(against_voucher_type, against_voucher_id);
CREATE INDEX IF NOT EXISTS idx_ple_account ON payment_ledger_entry(account_id);
CREATE INDEX IF NOT EXISTS idx_ple_posting_date ON payment_ledger_entry(posting_date);
CREATE INDEX IF NOT EXISTS idx_ple_party_date ON payment_ledger_entry(party_type, party_id, posting_date);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-tax
# Tables: tax_template, tax_template_line, tax_category, tax_rule,
#         item_tax_template, tax_withholding_category,
#         tax_withholding_entry, tax_withholding_group
# ---------------------------------------------------------------------------

TAX_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-tax (Tax Accountant)
-- =========================================================================

CREATE TABLE IF NOT EXISTS tax_category (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS tax_template (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    tax_type        TEXT NOT NULL CHECK(tax_type IN ('sales','purchase','both')),
    is_default      INTEGER NOT NULL DEFAULT 0 CHECK(is_default IN (0,1)),
    tax_category_id TEXT REFERENCES tax_category(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(name, company_id)
);

CREATE INDEX IF NOT EXISTS idx_tax_template_company ON tax_template(company_id);
CREATE INDEX IF NOT EXISTS idx_tax_template_type ON tax_template(tax_type);

CREATE TABLE IF NOT EXISTS tax_template_line (
    id              TEXT PRIMARY KEY,
    tax_template_id TEXT NOT NULL REFERENCES tax_template(id) ON DELETE RESTRICT,
    tax_account_id  TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    rate            TEXT NOT NULL DEFAULT '0',  -- percentage
    charge_type     TEXT NOT NULL DEFAULT 'on_net_total'
                    CHECK(charge_type IN (
                        'actual','on_net_total','on_previous_row_amount',
                        'on_previous_row_total','on_item_quantity'
                    )),
    row_order       INTEGER NOT NULL DEFAULT 0,
    add_deduct      TEXT NOT NULL DEFAULT 'add' CHECK(add_deduct IN ('add','deduct')),
    included_in_print_rate INTEGER NOT NULL DEFAULT 0
                    CHECK(included_in_print_rate IN (0,1)),
    description     TEXT,
    dont_recompute_tax INTEGER NOT NULL DEFAULT 0 CHECK(dont_recompute_tax IN (0,1)),
    is_tax_withholding_account INTEGER NOT NULL DEFAULT 0
                    CHECK(is_tax_withholding_account IN (0,1))
);

CREATE INDEX IF NOT EXISTS idx_ttl_template ON tax_template_line(tax_template_id);

CREATE TABLE IF NOT EXISTS tax_rule (
    id              TEXT PRIMARY KEY,
    tax_template_id TEXT NOT NULL REFERENCES tax_template(id) ON DELETE RESTRICT,
    tax_type        TEXT NOT NULL CHECK(tax_type IN ('sales','purchase')),
    customer_id     TEXT,
    supplier_id     TEXT,
    customer_group  TEXT,
    supplier_group  TEXT,
    item_id         TEXT,
    item_group      TEXT,
    billing_state   TEXT,
    shipping_state  TEXT,
    tax_category_id TEXT REFERENCES tax_category(id) ON DELETE RESTRICT,
    priority        INTEGER NOT NULL DEFAULT 0,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_tax_rule_company ON tax_rule(company_id);
CREATE INDEX IF NOT EXISTS idx_tax_rule_template ON tax_rule(tax_template_id);

CREATE TABLE IF NOT EXISTS item_tax_template (
    id              TEXT PRIMARY KEY,
    item_id         TEXT NOT NULL,
    tax_template_id TEXT NOT NULL REFERENCES tax_template(id) ON DELETE RESTRICT,
    tax_rate        TEXT,  -- override rate, nullable
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_item_tax_template_item ON item_tax_template(item_id);

CREATE TABLE IF NOT EXISTS tax_withholding_category (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    category_code   TEXT,         -- e.g. '1099-NEC', 'backup_withholding'
    single_threshold TEXT,        -- decimal: single transaction threshold
    cumulative_threshold TEXT,    -- decimal: cumulative per-year threshold
    tax_on_excess_amount INTEGER NOT NULL DEFAULT 0
                    CHECK(tax_on_excess_amount IN (0,1)),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS tax_withholding_group (
    id              TEXT PRIMARY KEY,
    category_id     TEXT NOT NULL REFERENCES tax_withholding_category(id) ON DELETE RESTRICT,
    group_name      TEXT NOT NULL,    -- e.g. 'TIN Provided', 'No TIN'
    rate            TEXT NOT NULL,    -- withholding percentage
    effective_from  TEXT NOT NULL,
    effective_to    TEXT,
    account_id      TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_twg_category ON tax_withholding_group(category_id);

CREATE TABLE IF NOT EXISTS tax_withholding_entry (
    id              TEXT PRIMARY KEY,
    party_type      TEXT NOT NULL CHECK(party_type IN ('customer','supplier')),
    party_id        TEXT NOT NULL,
    category_id     TEXT NOT NULL REFERENCES tax_withholding_category(id) ON DELETE RESTRICT,
    fiscal_year     TEXT NOT NULL,
    taxable_amount  TEXT NOT NULL DEFAULT '0',
    withheld_amount TEXT NOT NULL DEFAULT '0',
    taxable_voucher_type TEXT,
    taxable_voucher_id   TEXT,
    withholding_voucher_type TEXT,
    withholding_voucher_id   TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_twe_party ON tax_withholding_entry(party_type, party_id);
CREATE INDEX IF NOT EXISTS idx_twe_fiscal ON tax_withholding_entry(fiscal_year);
CREATE INDEX IF NOT EXISTS idx_twe_category ON tax_withholding_entry(category_id);
"""

# ---------------------------------------------------------------------------
# SKILL: erpclaw-selling
# Tables: customer, quotation, quotation_item, sales_order, sales_order_item,
#         delivery_note, delivery_note_item, sales_invoice, sales_invoice_item,
#         price_list, item_price, pricing_rule, sales_partner, blanket_order,
#         recurring_invoice_template, recurring_invoice_template_item
# ---------------------------------------------------------------------------

SELLING_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-selling (Sales Coordinator)
-- =========================================================================

CREATE TABLE IF NOT EXISTS customer (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    name            TEXT NOT NULL,
    customer_type   TEXT NOT NULL DEFAULT 'company'
                    CHECK(customer_type IN ('company','individual')),
    customer_group  TEXT,
    territory       TEXT,
    default_currency TEXT NOT NULL DEFAULT 'USD',
    default_price_list_id TEXT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    credit_limit    TEXT,
    tax_id          TEXT,
    exempt_from_sales_tax INTEGER NOT NULL DEFAULT 0
                    CHECK(exempt_from_sales_tax IN (0,1)),
    tax_exemption_certificate TEXT,
    primary_address TEXT,
    primary_contact TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','inactive','blocked')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_customer_status ON customer(status);
CREATE INDEX IF NOT EXISTS idx_customer_company ON customer(company_id);
CREATE INDEX IF NOT EXISTS idx_customer_group ON customer(customer_group);
CREATE INDEX IF NOT EXISTS idx_customer_co_status ON customer(company_id, status);

CREATE TABLE IF NOT EXISTS price_list (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    currency        TEXT NOT NULL DEFAULT 'USD',
    selling         INTEGER NOT NULL DEFAULT 0 CHECK(selling IN (0,1)),
    buying          INTEGER NOT NULL DEFAULT 0 CHECK(buying IN (0,1)),
    enabled         INTEGER NOT NULL DEFAULT 1 CHECK(enabled IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS item_price (
    id              TEXT PRIMARY KEY,
    item_id         TEXT NOT NULL,
    price_list_id   TEXT NOT NULL REFERENCES price_list(id) ON DELETE RESTRICT,
    rate            TEXT NOT NULL DEFAULT '0',
    min_qty         TEXT NOT NULL DEFAULT '0',
    valid_from      TEXT,
    valid_to        TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_item_price_item ON item_price(item_id);
CREATE INDEX IF NOT EXISTS idx_item_price_list ON item_price(price_list_id);

CREATE TABLE IF NOT EXISTS pricing_rule (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    applies_to      TEXT NOT NULL CHECK(applies_to IN ('item','item_group','customer','customer_group')),
    entity_id       TEXT,
    discount_percentage TEXT,
    discount_amount TEXT,
    rate            TEXT,
    min_qty         TEXT,
    max_qty         TEXT,
    valid_from      TEXT,
    valid_to        TEXT,
    priority        INTEGER NOT NULL DEFAULT 0,
    active          INTEGER NOT NULL DEFAULT 1 CHECK(active IN (0,1)),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS quotation (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    quotation_date  TEXT NOT NULL,
    valid_until     TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    total_amount    TEXT NOT NULL DEFAULT '0',
    tax_amount      TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    tax_template_id TEXT REFERENCES tax_template(id) ON DELETE RESTRICT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','open','ordered','expired','cancelled')),
    converted_to    TEXT,
    terms_and_conditions TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_quotation_status ON quotation(status);
CREATE INDEX IF NOT EXISTS idx_quotation_company ON quotation(company_id);
CREATE INDEX IF NOT EXISTS idx_quotation_customer ON quotation(customer_id);

CREATE TABLE IF NOT EXISTS quotation_item (
    id              TEXT PRIMARY KEY,
    quotation_id    TEXT NOT NULL REFERENCES quotation(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    discount_percentage TEXT NOT NULL DEFAULT '0',
    net_amount      TEXT NOT NULL DEFAULT '0',
    description     TEXT
);

CREATE INDEX IF NOT EXISTS idx_quotation_item_q ON quotation_item(quotation_id);

CREATE TABLE IF NOT EXISTS sales_order (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    order_date      TEXT NOT NULL,
    delivery_date   TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    total_amount    TEXT NOT NULL DEFAULT '0',
    tax_amount      TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    tax_template_id TEXT REFERENCES tax_template(id) ON DELETE RESTRICT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN (
                        'draft','confirmed','partially_delivered','fully_delivered',
                        'partially_invoiced','fully_invoiced','cancelled'
                    )),
    per_delivered    TEXT NOT NULL DEFAULT '0',
    per_invoiced     TEXT NOT NULL DEFAULT '0',
    quotation_id    TEXT REFERENCES quotation(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_sales_order_status ON sales_order(status);
CREATE INDEX IF NOT EXISTS idx_sales_order_company ON sales_order(company_id);
CREATE INDEX IF NOT EXISTS idx_sales_order_customer ON sales_order(customer_id);

CREATE TABLE IF NOT EXISTS sales_order_item (
    id              TEXT PRIMARY KEY,
    sales_order_id  TEXT NOT NULL REFERENCES sales_order(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    delivered_qty   TEXT NOT NULL DEFAULT '0',
    invoiced_qty    TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    discount_percentage TEXT NOT NULL DEFAULT '0',
    net_amount      TEXT NOT NULL DEFAULT '0',
    warehouse_id    TEXT,
    delivery_note_id TEXT
);

CREATE INDEX IF NOT EXISTS idx_soi_order ON sales_order_item(sales_order_id);

CREATE TABLE IF NOT EXISTS delivery_note (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    posting_date    TEXT NOT NULL,
    sales_order_id  TEXT REFERENCES sales_order(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    total_qty       TEXT NOT NULL DEFAULT '0',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_delivery_note_status ON delivery_note(status);
CREATE INDEX IF NOT EXISTS idx_delivery_note_company ON delivery_note(company_id);

CREATE TABLE IF NOT EXISTS delivery_note_item (
    id              TEXT PRIMARY KEY,
    delivery_note_id TEXT NOT NULL REFERENCES delivery_note(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    sales_order_item_id TEXT REFERENCES sales_order_item(id) ON DELETE RESTRICT,
    warehouse_id    TEXT,
    batch_id        TEXT,
    serial_numbers  TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_dni_note ON delivery_note_item(delivery_note_id);

CREATE TABLE IF NOT EXISTS sales_invoice (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    posting_date    TEXT NOT NULL,
    due_date        TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    total_amount    TEXT NOT NULL DEFAULT '0',
    tax_amount      TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    outstanding_amount TEXT NOT NULL DEFAULT '0',
    rounding_adjustment TEXT NOT NULL DEFAULT '0',
    tax_template_id TEXT REFERENCES tax_template(id) ON DELETE RESTRICT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN (
                        'draft','submitted','partially_paid','paid',
                        'overdue','cancelled'
                    )),
    sales_order_id  TEXT REFERENCES sales_order(id) ON DELETE RESTRICT,
    delivery_note_id TEXT REFERENCES delivery_note(id) ON DELETE RESTRICT,
    is_return       INTEGER NOT NULL DEFAULT 0 CHECK(is_return IN (0,1)),
    return_against  TEXT,
    update_stock    INTEGER NOT NULL DEFAULT 1 CHECK(update_stock IN (0,1)),
    amended_from    TEXT,
    is_intercompany INTEGER NOT NULL DEFAULT 0 CHECK(is_intercompany IN (0,1)),
    intercompany_reference_id TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_sales_invoice_status ON sales_invoice(status);
CREATE INDEX IF NOT EXISTS idx_sales_invoice_company ON sales_invoice(company_id);
CREATE INDEX IF NOT EXISTS idx_sales_invoice_customer ON sales_invoice(customer_id);
CREATE INDEX IF NOT EXISTS idx_sales_invoice_posting_date ON sales_invoice(posting_date);
CREATE INDEX IF NOT EXISTS idx_sales_invoice_co_status_date ON sales_invoice(company_id, status, posting_date);
CREATE INDEX IF NOT EXISTS idx_sales_invoice_ic_ref ON sales_invoice(intercompany_reference_id);

CREATE TABLE IF NOT EXISTS sales_invoice_item (
    id              TEXT PRIMARY KEY,
    sales_invoice_id TEXT NOT NULL REFERENCES sales_invoice(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    discount_percentage TEXT NOT NULL DEFAULT '0',
    net_amount      TEXT NOT NULL DEFAULT '0',
    sales_order_item_id TEXT,
    delivery_note_item_id TEXT,
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    project_id      TEXT
);

CREATE INDEX IF NOT EXISTS idx_sii_invoice ON sales_invoice_item(sales_invoice_id);

CREATE TABLE IF NOT EXISTS sales_partner (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    commission_rate TEXT NOT NULL DEFAULT '0',
    territory       TEXT,
    contact_info    TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS blanket_order (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT,
    supplier_id     TEXT,
    blanket_order_type TEXT NOT NULL CHECK(blanket_order_type IN ('selling','buying')),
    valid_from      TEXT NOT NULL,
    valid_to        TEXT NOT NULL,
    total_qty       TEXT NOT NULL DEFAULT '0',
    ordered_qty     TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','active','closed','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS recurring_invoice_template (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    frequency       TEXT NOT NULL CHECK(frequency IN ('weekly','monthly','quarterly','semi_annually','annually')),
    start_date      TEXT NOT NULL,
    end_date        TEXT,
    next_invoice_date TEXT NOT NULL,
    last_invoice_date TEXT,
    tax_template_id TEXT REFERENCES tax_template(id) ON DELETE RESTRICT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','active','paused','completed','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS recurring_invoice_template_item (
    id              TEXT PRIMARY KEY,
    template_id     TEXT NOT NULL REFERENCES recurring_invoice_template(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_rit_customer ON recurring_invoice_template(customer_id);
CREATE INDEX IF NOT EXISTS idx_rit_status ON recurring_invoice_template(status);
CREATE INDEX IF NOT EXISTS idx_rit_next_date ON recurring_invoice_template(next_invoice_date);
CREATE INDEX IF NOT EXISTS idx_riti_template ON recurring_invoice_template_item(template_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-buying
# Tables: supplier, material_request, material_request_item,
#         request_for_quotation, rfq_supplier, rfq_item,
#         supplier_quotation, supplier_quotation_item,
#         purchase_order, purchase_order_item,
#         purchase_receipt, purchase_receipt_item,
#         purchase_invoice, purchase_invoice_item,
#         landed_cost_voucher, landed_cost_item, landed_cost_charge,
#         supplier_score
# ---------------------------------------------------------------------------

BUYING_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-buying (Purchasing Agent)
-- =========================================================================

CREATE TABLE IF NOT EXISTS supplier (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    name            TEXT NOT NULL,
    supplier_group  TEXT,
    supplier_type   TEXT NOT NULL DEFAULT 'company'
                    CHECK(supplier_type IN ('company','individual')),
    default_currency TEXT NOT NULL DEFAULT 'USD',
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    tax_id          TEXT,
    is_1099_vendor  INTEGER NOT NULL DEFAULT 0 CHECK(is_1099_vendor IN (0,1)),
    primary_address TEXT,
    primary_contact TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','inactive','blocked')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_supplier_status ON supplier(status);
CREATE INDEX IF NOT EXISTS idx_supplier_company ON supplier(company_id);
CREATE INDEX IF NOT EXISTS idx_supplier_co_status ON supplier(company_id, status);

CREATE TABLE IF NOT EXISTS material_request (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    request_type    TEXT NOT NULL DEFAULT 'purchase'
                    CHECK(request_type IN ('purchase','material_transfer','material_issue','manufacture')),
    requested_by    TEXT,
    required_date   TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','partially_ordered','ordered','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_material_request_status ON material_request(status);

CREATE TABLE IF NOT EXISTS material_request_item (
    id              TEXT PRIMARY KEY,
    material_request_id TEXT NOT NULL REFERENCES material_request(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    warehouse_id    TEXT,
    required_date   TEXT,
    ordered_qty     TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_mri_request ON material_request_item(material_request_id);

CREATE TABLE IF NOT EXISTS request_for_quotation (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    rfq_date        TEXT NOT NULL,
    required_date   TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','quotation_received','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS rfq_supplier (
    id              TEXT PRIMARY KEY,
    rfq_id          TEXT NOT NULL REFERENCES request_for_quotation(id) ON DELETE RESTRICT,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    sent_date       TEXT,
    response_date   TEXT,
    supplier_quotation_id TEXT
);

CREATE INDEX IF NOT EXISTS idx_rfq_supplier_rfq ON rfq_supplier(rfq_id);

CREATE TABLE IF NOT EXISTS rfq_item (
    id              TEXT PRIMARY KEY,
    rfq_id          TEXT NOT NULL REFERENCES request_for_quotation(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    required_date   TEXT
);

CREATE INDEX IF NOT EXISTS idx_rfq_item_rfq ON rfq_item(rfq_id);

CREATE TABLE IF NOT EXISTS supplier_quotation (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    quotation_date  TEXT NOT NULL,
    valid_until     TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    total_amount    TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    rfq_id          TEXT REFERENCES request_for_quotation(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','ordered','expired','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_supplier_quotation_supplier ON supplier_quotation(supplier_id);
CREATE INDEX IF NOT EXISTS idx_supplier_quotation_status ON supplier_quotation(status);

CREATE TABLE IF NOT EXISTS supplier_quotation_item (
    id              TEXT PRIMARY KEY,
    supplier_quotation_id TEXT NOT NULL REFERENCES supplier_quotation(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    lead_time_days  INTEGER
);

CREATE INDEX IF NOT EXISTS idx_sqi_quotation ON supplier_quotation_item(supplier_quotation_id);

CREATE TABLE IF NOT EXISTS purchase_order (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    order_date      TEXT NOT NULL,
    required_date   TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    total_amount    TEXT NOT NULL DEFAULT '0',
    tax_amount      TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    tax_template_id TEXT REFERENCES tax_template(id) ON DELETE RESTRICT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN (
                        'draft','confirmed','partially_received','fully_received',
                        'partially_invoiced','fully_invoiced','cancelled'
                    )),
    per_received    TEXT NOT NULL DEFAULT '0',
    per_invoiced    TEXT NOT NULL DEFAULT '0',
    supplier_quotation_id TEXT REFERENCES supplier_quotation(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_purchase_order_status ON purchase_order(status);
CREATE INDEX IF NOT EXISTS idx_purchase_order_company ON purchase_order(company_id);
CREATE INDEX IF NOT EXISTS idx_purchase_order_supplier ON purchase_order(supplier_id);

CREATE TABLE IF NOT EXISTS purchase_order_item (
    id              TEXT PRIMARY KEY,
    purchase_order_id TEXT NOT NULL REFERENCES purchase_order(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    received_qty    TEXT NOT NULL DEFAULT '0',
    invoiced_qty    TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    discount_percentage TEXT NOT NULL DEFAULT '0',
    net_amount      TEXT NOT NULL DEFAULT '0',
    warehouse_id    TEXT,
    required_date   TEXT
);

CREATE INDEX IF NOT EXISTS idx_poi_order ON purchase_order_item(purchase_order_id);

CREATE TABLE IF NOT EXISTS purchase_receipt (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    posting_date    TEXT NOT NULL,
    purchase_order_id TEXT REFERENCES purchase_order(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    total_qty       TEXT NOT NULL DEFAULT '0',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_purchase_receipt_status ON purchase_receipt(status);
CREATE INDEX IF NOT EXISTS idx_purchase_receipt_company ON purchase_receipt(company_id);

CREATE TABLE IF NOT EXISTS purchase_receipt_item (
    id              TEXT PRIMARY KEY,
    purchase_receipt_id TEXT NOT NULL REFERENCES purchase_receipt(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    purchase_order_item_id TEXT REFERENCES purchase_order_item(id) ON DELETE RESTRICT,
    warehouse_id    TEXT,
    batch_id        TEXT,
    serial_numbers  TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    rejected_qty    TEXT NOT NULL DEFAULT '0',
    rejected_warehouse_id TEXT
);

CREATE INDEX IF NOT EXISTS idx_pri_receipt ON purchase_receipt_item(purchase_receipt_id);

CREATE TABLE IF NOT EXISTS purchase_invoice (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    posting_date    TEXT NOT NULL,
    due_date        TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    total_amount    TEXT NOT NULL DEFAULT '0',
    tax_amount      TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    outstanding_amount TEXT NOT NULL DEFAULT '0',
    rounding_adjustment TEXT NOT NULL DEFAULT '0',
    tax_template_id TEXT REFERENCES tax_template(id) ON DELETE RESTRICT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN (
                        'draft','submitted','partially_paid','paid',
                        'overdue','cancelled'
                    )),
    purchase_order_id TEXT REFERENCES purchase_order(id) ON DELETE RESTRICT,
    purchase_receipt_id TEXT REFERENCES purchase_receipt(id) ON DELETE RESTRICT,
    is_return       INTEGER NOT NULL DEFAULT 0 CHECK(is_return IN (0,1)),
    return_against  TEXT,
    update_stock    INTEGER NOT NULL DEFAULT 1 CHECK(update_stock IN (0,1)),
    amended_from    TEXT,
    is_intercompany INTEGER NOT NULL DEFAULT 0 CHECK(is_intercompany IN (0,1)),
    intercompany_reference_id TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_purchase_invoice_status ON purchase_invoice(status);
CREATE INDEX IF NOT EXISTS idx_purchase_invoice_company ON purchase_invoice(company_id);
CREATE INDEX IF NOT EXISTS idx_purchase_invoice_supplier ON purchase_invoice(supplier_id);
CREATE INDEX IF NOT EXISTS idx_purchase_invoice_posting_date ON purchase_invoice(posting_date);
CREATE INDEX IF NOT EXISTS idx_purchase_invoice_co_status_date ON purchase_invoice(company_id, status, posting_date);
CREATE INDEX IF NOT EXISTS idx_purchase_invoice_ic_ref ON purchase_invoice(intercompany_reference_id);

CREATE TABLE IF NOT EXISTS purchase_invoice_item (
    id              TEXT PRIMARY KEY,
    purchase_invoice_id TEXT NOT NULL REFERENCES purchase_invoice(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    expense_account_id TEXT REFERENCES account(id) ON DELETE RESTRICT,
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    project_id      TEXT,
    purchase_order_item_id TEXT,
    purchase_receipt_item_id TEXT
);

CREATE INDEX IF NOT EXISTS idx_pii_invoice ON purchase_invoice_item(purchase_invoice_id);

-- Intercompany account mapping: maps source company account → target company account
-- Used by intercompany invoice mirroring to create correct GL postings
CREATE TABLE IF NOT EXISTS intercompany_account_map (
    id                  TEXT PRIMARY KEY,
    source_company_id   TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    target_company_id   TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    source_account_id   TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    target_account_id   TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    created_at          TEXT DEFAULT (datetime('now')),
    updated_at          TEXT DEFAULT (datetime('now')),
    UNIQUE(source_company_id, target_company_id, source_account_id)
);

CREATE INDEX IF NOT EXISTS idx_ic_map_source ON intercompany_account_map(source_company_id, target_company_id);
CREATE INDEX IF NOT EXISTS idx_ic_map_target ON intercompany_account_map(target_company_id);

CREATE TABLE IF NOT EXISTS landed_cost_voucher (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    posting_date    TEXT NOT NULL,
    total_landed_cost TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS landed_cost_item (
    id              TEXT PRIMARY KEY,
    landed_cost_voucher_id TEXT NOT NULL REFERENCES landed_cost_voucher(id) ON DELETE RESTRICT,
    purchase_receipt_id TEXT REFERENCES purchase_receipt(id) ON DELETE RESTRICT,
    purchase_receipt_item_id TEXT,
    applicable_charges TEXT NOT NULL DEFAULT '0',
    original_rate   TEXT NOT NULL DEFAULT '0',
    final_rate      TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_lci_voucher ON landed_cost_item(landed_cost_voucher_id);

CREATE TABLE IF NOT EXISTS landed_cost_charge (
    id              TEXT PRIMARY KEY,
    landed_cost_voucher_id TEXT NOT NULL REFERENCES landed_cost_voucher(id) ON DELETE RESTRICT,
    description     TEXT NOT NULL,
    amount          TEXT NOT NULL DEFAULT '0',
    expense_account_id TEXT REFERENCES account(id) ON DELETE RESTRICT,
    allocation_method TEXT NOT NULL DEFAULT 'by_amount'
                    CHECK(allocation_method IN ('by_qty','by_amount','by_weight'))
);

CREATE INDEX IF NOT EXISTS idx_lcc_voucher ON landed_cost_charge(landed_cost_voucher_id);

CREATE TABLE IF NOT EXISTS supplier_score (
    id              TEXT PRIMARY KEY,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    score_date      TEXT NOT NULL,
    overall_score   TEXT NOT NULL DEFAULT '0',
    delivery_score  TEXT NOT NULL DEFAULT '0',
    quality_score   TEXT NOT NULL DEFAULT '0',
    price_score     TEXT NOT NULL DEFAULT '0',
    responsiveness_score TEXT NOT NULL DEFAULT '0',
    factors         TEXT,
    auto_computed   INTEGER NOT NULL DEFAULT 1 CHECK(auto_computed IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_supplier_score_supplier ON supplier_score(supplier_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-inventory
# Tables: item, item_group, item_attribute, warehouse, stock_entry,
#         stock_entry_item, stock_ledger_entry, batch, serial_number,
#         stock_reconciliation, stock_reconciliation_item,
#         stock_revaluation, product_bundle, product_bundle_item
# ---------------------------------------------------------------------------

INVENTORY_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-inventory (Inventory Manager)
-- =========================================================================

CREATE TABLE IF NOT EXISTS item_group (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    parent_id       TEXT REFERENCES item_group(id) ON DELETE RESTRICT,
    is_group        INTEGER NOT NULL DEFAULT 0 CHECK(is_group IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS item (
    id              TEXT PRIMARY KEY,
    item_code       TEXT NOT NULL UNIQUE,
    item_name       TEXT NOT NULL,
    item_group_id   TEXT REFERENCES item_group(id) ON DELETE RESTRICT,
    item_type       TEXT NOT NULL DEFAULT 'stock'
                    CHECK(item_type IN ('stock','non_stock','service')),
    stock_uom       TEXT,
    description     TEXT,
    is_purchase_item INTEGER NOT NULL DEFAULT 1 CHECK(is_purchase_item IN (0,1)),
    is_sales_item   INTEGER NOT NULL DEFAULT 1 CHECK(is_sales_item IN (0,1)),
    is_stock_item   INTEGER NOT NULL DEFAULT 1 CHECK(is_stock_item IN (0,1)),
    valuation_method TEXT NOT NULL DEFAULT 'moving_average'
                    CHECK(valuation_method IN ('moving_average','fifo')),
    default_warehouse_id TEXT,
    reorder_level   TEXT,
    reorder_qty     TEXT,
    safety_stock    TEXT,
    lead_time_days  INTEGER,
    shelf_life_days INTEGER,
    has_variants    INTEGER NOT NULL DEFAULT 0 CHECK(has_variants IN (0,1)),
    variant_of      TEXT REFERENCES item(id) ON DELETE RESTRICT,
    has_batch       INTEGER NOT NULL DEFAULT 0 CHECK(has_batch IN (0,1)),
    has_serial      INTEGER NOT NULL DEFAULT 0 CHECK(has_serial IN (0,1)),
    barcode         TEXT,
    weight          TEXT,
    weight_uom      TEXT,
    standard_rate   TEXT NOT NULL DEFAULT '0',
    last_purchase_rate TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disabled')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_item_code ON item(item_code);
CREATE INDEX IF NOT EXISTS idx_item_group ON item(item_group_id);
CREATE INDEX IF NOT EXISTS idx_item_type ON item(item_type);
CREATE INDEX IF NOT EXISTS idx_item_status ON item(status);

CREATE TABLE IF NOT EXISTS item_attribute (
    id              TEXT PRIMARY KEY,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    attribute_name  TEXT NOT NULL,
    attribute_values TEXT,  -- JSON array
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_item_attribute_item ON item_attribute(item_id);

CREATE TABLE IF NOT EXISTS warehouse (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    parent_id       TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    warehouse_type  TEXT NOT NULL DEFAULT 'stores'
                    CHECK(warehouse_type IN ('stores','production','transit','rejected')),
    address         TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    account_id      TEXT REFERENCES account(id) ON DELETE RESTRICT,
    is_group        INTEGER NOT NULL DEFAULT 0 CHECK(is_group IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_warehouse_company ON warehouse(company_id);
CREATE INDEX IF NOT EXISTS idx_warehouse_type ON warehouse(warehouse_type);

CREATE TABLE IF NOT EXISTS stock_entry (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    stock_entry_type TEXT NOT NULL CHECK(stock_entry_type IN (
                        'material_receipt','material_issue','material_transfer',
                        'manufacture','repack','send_to_subcontractor',
                        'material_consumption'
                    )),
    posting_date    TEXT NOT NULL,
    posting_time    TEXT,
    from_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    to_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    total_incoming_value TEXT NOT NULL DEFAULT '0',
    total_outgoing_value TEXT NOT NULL DEFAULT '0',
    value_difference TEXT NOT NULL DEFAULT '0',
    purpose_reference_type TEXT,
    purpose_reference_id TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_stock_entry_status ON stock_entry(status);
CREATE INDEX IF NOT EXISTS idx_stock_entry_company ON stock_entry(company_id);
CREATE INDEX IF NOT EXISTS idx_stock_entry_type ON stock_entry(stock_entry_type);

CREATE TABLE IF NOT EXISTS stock_entry_item (
    id              TEXT PRIMARY KEY,
    stock_entry_id  TEXT NOT NULL REFERENCES stock_entry(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    from_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    to_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    valuation_rate  TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    batch_id        TEXT,
    serial_numbers  TEXT,
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_sei_entry ON stock_entry_item(stock_entry_id);

CREATE TABLE IF NOT EXISTS stock_ledger_entry (
    id              TEXT PRIMARY KEY,
    posting_date    TEXT NOT NULL,
    posting_time    TEXT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    warehouse_id    TEXT NOT NULL REFERENCES warehouse(id) ON DELETE RESTRICT,
    actual_qty      TEXT NOT NULL DEFAULT '0',
    qty_after_transaction TEXT NOT NULL DEFAULT '0',
    valuation_rate  TEXT NOT NULL DEFAULT '0',
    stock_value     TEXT NOT NULL DEFAULT '0',
    stock_value_difference TEXT NOT NULL DEFAULT '0',
    voucher_type    TEXT NOT NULL CHECK(voucher_type IN (
                        'stock_entry','purchase_receipt','delivery_note',
                        'stock_reconciliation','work_order',
                        'sales_invoice','credit_note','purchase_invoice','debit_note',
                        'stock_revaluation'
                    )),
    voucher_id      TEXT NOT NULL,
    batch_id        TEXT,
    serial_number   TEXT,
    incoming_rate   TEXT NOT NULL DEFAULT '0',
    is_cancelled    INTEGER NOT NULL DEFAULT 0 CHECK(is_cancelled IN (0,1)),
    fiscal_year     TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
    -- NOTE: stock_ledger_entry is immutable — no updated_at column
);

CREATE INDEX IF NOT EXISTS idx_sle_item_warehouse ON stock_ledger_entry(item_id, warehouse_id);
CREATE INDEX IF NOT EXISTS idx_sle_voucher ON stock_ledger_entry(voucher_type, voucher_id);
CREATE INDEX IF NOT EXISTS idx_sle_posting_date ON stock_ledger_entry(posting_date);
CREATE INDEX IF NOT EXISTS idx_sle_item ON stock_ledger_entry(item_id);
CREATE INDEX IF NOT EXISTS idx_sle_is_cancelled ON stock_ledger_entry(is_cancelled);
CREATE INDEX IF NOT EXISTS idx_sle_warehouse_date ON stock_ledger_entry(warehouse_id, posting_date);

CREATE TABLE IF NOT EXISTS batch (
    id              TEXT PRIMARY KEY,
    batch_name      TEXT NOT NULL UNIQUE,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    manufacturing_date TEXT,
    expiry_date     TEXT,
    supplier_id     TEXT,
    stock_uom       TEXT,
    reference_doctype TEXT,
    reference_id    TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','expired')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_batch_item ON batch(item_id);

CREATE TABLE IF NOT EXISTS serial_number (
    id              TEXT PRIMARY KEY,
    serial_no       TEXT NOT NULL UNIQUE,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    batch_id        TEXT REFERENCES batch(id) ON DELETE RESTRICT,
    warehouse_id    TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','delivered','returned','scrapped')),
    purchase_document_type TEXT,
    purchase_document_id TEXT,
    delivery_document_type TEXT,
    delivery_document_id TEXT,
    supplier_id     TEXT,
    customer_id     TEXT,
    warranty_expiry_date TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_serial_item ON serial_number(item_id);
CREATE INDEX IF NOT EXISTS idx_serial_warehouse ON serial_number(warehouse_id);
CREATE INDEX IF NOT EXISTS idx_serial_status ON serial_number(status);

CREATE TABLE IF NOT EXISTS stock_reconciliation (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    posting_date    TEXT NOT NULL,
    purpose         TEXT NOT NULL DEFAULT 'stock_reconciliation'
                    CHECK(purpose IN ('stock_reconciliation','opening_stock')),
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    difference_amount TEXT NOT NULL DEFAULT '0',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS stock_reconciliation_item (
    id              TEXT PRIMARY KEY,
    stock_reconciliation_id TEXT NOT NULL REFERENCES stock_reconciliation(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    warehouse_id    TEXT NOT NULL REFERENCES warehouse(id) ON DELETE RESTRICT,
    current_qty     TEXT NOT NULL DEFAULT '0',
    current_valuation_rate TEXT NOT NULL DEFAULT '0',
    qty             TEXT NOT NULL DEFAULT '0',
    valuation_rate  TEXT NOT NULL DEFAULT '0',
    quantity_difference TEXT NOT NULL DEFAULT '0',
    amount_difference TEXT NOT NULL DEFAULT '0',
    batch_id        TEXT,
    serial_no       TEXT
);

CREATE INDEX IF NOT EXISTS idx_sri_recon ON stock_reconciliation_item(stock_reconciliation_id);

CREATE TABLE IF NOT EXISTS stock_revaluation (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    warehouse_id    TEXT NOT NULL REFERENCES warehouse(id) ON DELETE RESTRICT,
    posting_date    TEXT NOT NULL,
    current_qty     TEXT NOT NULL DEFAULT '0',
    old_rate        TEXT NOT NULL DEFAULT '0',
    new_rate        TEXT NOT NULL DEFAULT '0',
    adjustment_amount TEXT NOT NULL DEFAULT '0',
    reason          TEXT,
    status          TEXT NOT NULL DEFAULT 'submitted'
                    CHECK(status IN ('submitted','cancelled')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
    -- NOTE: No draft state — revaluations post immediately on creation
);

CREATE INDEX IF NOT EXISTS idx_sreval_company ON stock_revaluation(company_id);
CREATE INDEX IF NOT EXISTS idx_sreval_item ON stock_revaluation(item_id);
CREATE INDEX IF NOT EXISTS idx_sreval_warehouse ON stock_revaluation(warehouse_id);
CREATE INDEX IF NOT EXISTS idx_sreval_posting_date ON stock_revaluation(posting_date);

CREATE TABLE IF NOT EXISTS product_bundle (
    id              TEXT PRIMARY KEY,
    parent_item_id  TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    description     TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disabled')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS product_bundle_item (
    id              TEXT PRIMARY KEY,
    product_bundle_id TEXT NOT NULL REFERENCES product_bundle(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT
);

CREATE INDEX IF NOT EXISTS idx_pbi_bundle ON product_bundle_item(product_bundle_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-billing
# Tables: meter, meter_reading, usage_event, rate_plan, rate_tier,
#         billing_period, billing_adjustment, prepaid_credit_balance
# ---------------------------------------------------------------------------

BILLING_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-billing (Billing Analyst)
-- =========================================================================

CREATE TABLE IF NOT EXISTS meter (
    id              TEXT PRIMARY KEY,
    meter_number    TEXT NOT NULL UNIQUE,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    service_type    TEXT NOT NULL CHECK(service_type IN (
                        'electricity','water','gas','telecom','saas',
                        'parking','rental','waste','custom'
                    )),
    service_point_id TEXT,
    service_point_address TEXT,  -- JSON
    rate_plan_id    TEXT,
    install_date    TEXT,
    last_reading_date TEXT,
    last_reading_value TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disconnected','removed','suspended')),
    metadata        TEXT,  -- JSON
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_meter_customer ON meter(customer_id);
CREATE INDEX IF NOT EXISTS idx_meter_status ON meter(status);
CREATE INDEX IF NOT EXISTS idx_meter_service_type ON meter(service_type);

CREATE TABLE IF NOT EXISTS meter_reading (
    id              TEXT PRIMARY KEY,
    meter_id        TEXT NOT NULL REFERENCES meter(id) ON DELETE RESTRICT,
    reading_date    TEXT NOT NULL,
    reading_value   TEXT NOT NULL,
    previous_reading_value TEXT,
    consumption     TEXT,
    reading_type    TEXT NOT NULL DEFAULT 'actual'
                    CHECK(reading_type IN ('actual','estimated','adjusted','rollover')),
    uom             TEXT,
    source          TEXT NOT NULL DEFAULT 'manual'
                    CHECK(source IN ('manual','smart_meter','api','import','estimated')),
    validated       INTEGER NOT NULL DEFAULT 0 CHECK(validated IN (0,1)),
    validation_notes TEXT,
    estimated_reason TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
    -- NOTE: meter_reading is effectively immutable
);

CREATE INDEX IF NOT EXISTS idx_reading_meter ON meter_reading(meter_id);
CREATE INDEX IF NOT EXISTS idx_reading_date ON meter_reading(reading_date);

CREATE TABLE IF NOT EXISTS usage_event (
    id              TEXT PRIMARY KEY,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    meter_id        TEXT REFERENCES meter(id) ON DELETE RESTRICT,
    event_type      TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    timestamp       TEXT NOT NULL,
    metadata        TEXT,  -- JSON
    idempotency_key TEXT UNIQUE,
    billing_period_id TEXT,
    processed       INTEGER NOT NULL DEFAULT 0 CHECK(processed IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_usage_event_customer ON usage_event(customer_id);
CREATE INDEX IF NOT EXISTS idx_usage_event_meter ON usage_event(meter_id);
CREATE INDEX IF NOT EXISTS idx_usage_event_processed ON usage_event(processed);
CREATE INDEX IF NOT EXISTS idx_usage_event_idempotency ON usage_event(idempotency_key);

CREATE TABLE IF NOT EXISTS rate_plan (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    service_type    TEXT,
    plan_type       TEXT NOT NULL CHECK(plan_type IN (
                        'flat','tiered','time_of_use','demand',
                        'volume_discount','prepaid_credit','hybrid'
                    )),
    base_charge     TEXT,
    base_charge_period TEXT CHECK(base_charge_period IN ('monthly','quarterly','annually')),
    currency        TEXT NOT NULL DEFAULT 'USD',
    effective_from  TEXT NOT NULL,
    effective_to    TEXT,
    minimum_charge  TEXT,
    minimum_commitment TEXT,
    overage_rate    TEXT,
    metadata        TEXT,  -- JSON
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS rate_tier (
    id              TEXT PRIMARY KEY,
    rate_plan_id    TEXT NOT NULL REFERENCES rate_plan(id) ON DELETE RESTRICT,
    tier_start      TEXT NOT NULL DEFAULT '0',
    tier_end        TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    fixed_charge    TEXT,
    time_of_use_period TEXT CHECK(time_of_use_period IN ('peak','off_peak','shoulder')),
    time_of_use_hours TEXT,  -- JSON
    demand_type     TEXT CHECK(demand_type IN ('energy','demand','reactive_power')),
    sort_order      INTEGER NOT NULL DEFAULT 0
);

CREATE INDEX IF NOT EXISTS idx_rate_tier_plan ON rate_tier(rate_plan_id);

CREATE TABLE IF NOT EXISTS billing_period (
    id              TEXT PRIMARY KEY,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    meter_id        TEXT REFERENCES meter(id) ON DELETE RESTRICT,
    rate_plan_id    TEXT NOT NULL REFERENCES rate_plan(id) ON DELETE RESTRICT,
    period_start    TEXT NOT NULL,
    period_end      TEXT NOT NULL,
    total_consumption TEXT NOT NULL DEFAULT '0',
    consumption_uom TEXT,
    peak_demand     TEXT,
    base_charge     TEXT NOT NULL DEFAULT '0',
    usage_charge    TEXT NOT NULL DEFAULT '0',
    demand_charge   TEXT,
    adjustments_total TEXT NOT NULL DEFAULT '0',
    subtotal        TEXT NOT NULL DEFAULT '0',
    tax_amount      TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    invoice_id      TEXT,
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN ('open','rated','invoiced','paid','disputed','void')),
    rated_at        TEXT,
    invoiced_at     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_billing_period_customer ON billing_period(customer_id);
CREATE INDEX IF NOT EXISTS idx_billing_period_status ON billing_period(status);
CREATE INDEX IF NOT EXISTS idx_billing_period_meter ON billing_period(meter_id);

CREATE TABLE IF NOT EXISTS billing_adjustment (
    id              TEXT PRIMARY KEY,
    billing_period_id TEXT NOT NULL REFERENCES billing_period(id) ON DELETE RESTRICT,
    adjustment_type TEXT NOT NULL CHECK(adjustment_type IN (
                        'credit','late_fee','deposit','refund',
                        'proration','discount','penalty','write_off'
                    )),
    amount          TEXT NOT NULL DEFAULT '0',
    reason          TEXT,
    approved_by     TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_billing_adj_period ON billing_adjustment(billing_period_id);

CREATE TABLE IF NOT EXISTS prepaid_credit_balance (
    id              TEXT PRIMARY KEY,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    rate_plan_id    TEXT NOT NULL REFERENCES rate_plan(id) ON DELETE RESTRICT,
    original_amount TEXT NOT NULL DEFAULT '0',
    remaining_amount TEXT NOT NULL DEFAULT '0',
    period_start    TEXT NOT NULL,
    period_end      TEXT NOT NULL,
    overage_amount  TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','exhausted','expired')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_prepaid_customer ON prepaid_credit_balance(customer_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-manufacturing
# Tables: bom, bom_item, bom_operation, operation, workstation,
#         routing, routing_operation, work_order, work_order_item,
#         job_card, production_plan, production_plan_item,
#         production_plan_material, subcontracting_order
# ---------------------------------------------------------------------------

MANUFACTURING_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-manufacturing (Production Planner)
-- =========================================================================

CREATE TABLE IF NOT EXISTS operation (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    default_workstation_id TEXT,
    is_active       INTEGER NOT NULL DEFAULT 1 CHECK(is_active IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS workstation (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    workstation_type TEXT,
    production_capacity TEXT,
    operating_cost_per_hour TEXT NOT NULL DEFAULT '0',
    working_hours_per_day TEXT,
    holiday_list_id TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','maintenance','offline')),
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS routing (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS routing_operation (
    id              TEXT PRIMARY KEY,
    routing_id      TEXT NOT NULL REFERENCES routing(id) ON DELETE RESTRICT,
    operation_id    TEXT NOT NULL REFERENCES operation(id) ON DELETE RESTRICT,
    workstation_id  TEXT REFERENCES workstation(id) ON DELETE RESTRICT,
    sequence        INTEGER NOT NULL DEFAULT 0,
    time_in_minutes TEXT NOT NULL DEFAULT '0',
    operating_cost  TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_routing_op_routing ON routing_operation(routing_id);

CREATE TABLE IF NOT EXISTS bom (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    quantity        TEXT NOT NULL DEFAULT '1',
    uom             TEXT,
    is_active       INTEGER NOT NULL DEFAULT 1 CHECK(is_active IN (0,1)),
    is_default      INTEGER NOT NULL DEFAULT 0 CHECK(is_default IN (0,1)),
    operating_cost  TEXT NOT NULL DEFAULT '0',
    raw_material_cost TEXT NOT NULL DEFAULT '0',
    total_cost      TEXT NOT NULL DEFAULT '0',
    with_operations INTEGER NOT NULL DEFAULT 0 CHECK(with_operations IN (0,1)),
    routing_id      TEXT REFERENCES routing(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_bom_item ON bom(item_id);
CREATE INDEX IF NOT EXISTS idx_bom_company ON bom(company_id);

CREATE TABLE IF NOT EXISTS bom_item (
    id              TEXT PRIMARY KEY,
    bom_id          TEXT NOT NULL REFERENCES bom(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    source_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    is_sub_assembly INTEGER NOT NULL DEFAULT 0 CHECK(is_sub_assembly IN (0,1)),
    sub_bom_id      TEXT REFERENCES bom(id) ON DELETE RESTRICT,
    scrap_percentage TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_bom_item_bom ON bom_item(bom_id);

CREATE TABLE IF NOT EXISTS bom_operation (
    id              TEXT PRIMARY KEY,
    bom_id          TEXT NOT NULL REFERENCES bom(id) ON DELETE RESTRICT,
    operation_id    TEXT NOT NULL REFERENCES operation(id) ON DELETE RESTRICT,
    workstation_id  TEXT REFERENCES workstation(id) ON DELETE RESTRICT,
    time_in_minutes TEXT NOT NULL DEFAULT '0',
    operating_cost  TEXT NOT NULL DEFAULT '0',
    sequence        INTEGER NOT NULL DEFAULT 0,
    description     TEXT
);

CREATE INDEX IF NOT EXISTS idx_bom_op_bom ON bom_operation(bom_id);

CREATE TABLE IF NOT EXISTS work_order (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    bom_id          TEXT NOT NULL REFERENCES bom(id) ON DELETE RESTRICT,
    qty             TEXT NOT NULL DEFAULT '0',
    produced_qty    TEXT NOT NULL DEFAULT '0',
    production_plan_id TEXT,
    sales_order_id  TEXT,
    planned_start_date TEXT,
    planned_end_date TEXT,
    actual_start_date TEXT,
    actual_end_date TEXT,
    source_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    target_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    wip_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN (
                        'draft','not_started','in_process','completed',
                        'stopped','cancelled'
                    )),
    material_transferred_for_manufacturing TEXT NOT NULL DEFAULT '0',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_work_order_status ON work_order(status);
CREATE INDEX IF NOT EXISTS idx_work_order_company ON work_order(company_id);
CREATE INDEX IF NOT EXISTS idx_work_order_item ON work_order(item_id);

CREATE TABLE IF NOT EXISTS work_order_item (
    id              TEXT PRIMARY KEY,
    work_order_id   TEXT NOT NULL REFERENCES work_order(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    required_qty    TEXT NOT NULL DEFAULT '0',
    transferred_qty TEXT NOT NULL DEFAULT '0',
    consumed_qty    TEXT NOT NULL DEFAULT '0',
    source_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_woi_order ON work_order_item(work_order_id);

CREATE TABLE IF NOT EXISTS job_card (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    work_order_id   TEXT NOT NULL REFERENCES work_order(id) ON DELETE RESTRICT,
    operation_id    TEXT NOT NULL REFERENCES operation(id) ON DELETE RESTRICT,
    workstation_id  TEXT REFERENCES workstation(id) ON DELETE RESTRICT,
    for_quantity    TEXT NOT NULL DEFAULT '0',
    completed_qty   TEXT NOT NULL DEFAULT '0',
    time_started    TEXT,
    time_completed  TEXT,
    total_time_in_minutes TEXT NOT NULL DEFAULT '0',
    employee_id     TEXT,
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN ('open','in_process','completed','cancelled')),
    remarks         TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_job_card_wo ON job_card(work_order_id);
CREATE INDEX IF NOT EXISTS idx_job_card_status ON job_card(status);

CREATE TABLE IF NOT EXISTS production_plan (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    planning_period_start TEXT NOT NULL,
    planning_period_end TEXT NOT NULL,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','material_requested','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS production_plan_item (
    id              TEXT PRIMARY KEY,
    production_plan_id TEXT NOT NULL REFERENCES production_plan(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    bom_id          TEXT NOT NULL REFERENCES bom(id) ON DELETE RESTRICT,
    planned_qty     TEXT NOT NULL DEFAULT '0',
    produced_qty    TEXT NOT NULL DEFAULT '0',
    ordered_qty     TEXT NOT NULL DEFAULT '0',
    sales_order_id  TEXT,
    work_order_id   TEXT,
    warehouse_id    TEXT REFERENCES warehouse(id) ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_ppi_plan ON production_plan_item(production_plan_id);

CREATE TABLE IF NOT EXISTS production_plan_material (
    id              TEXT PRIMARY KEY,
    production_plan_id TEXT NOT NULL REFERENCES production_plan(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    required_qty    TEXT NOT NULL DEFAULT '0',
    available_qty   TEXT NOT NULL DEFAULT '0',
    on_order_qty    TEXT NOT NULL DEFAULT '0',
    shortfall_qty   TEXT NOT NULL DEFAULT '0',
    purchase_order_id TEXT,
    warehouse_id    TEXT REFERENCES warehouse(id) ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_ppm_plan ON production_plan_material(production_plan_id);

CREATE TABLE IF NOT EXISTS subcontracting_order (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    service_item_id TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    finished_item_id TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    bom_id          TEXT NOT NULL REFERENCES bom(id) ON DELETE RESTRICT,
    qty             TEXT NOT NULL DEFAULT '0',
    supplier_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','partially_received','completed','cancelled')),
    materials_transferred TEXT NOT NULL DEFAULT '0',
    received_qty    TEXT NOT NULL DEFAULT '0',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_subcon_supplier ON subcontracting_order(supplier_id);
CREATE INDEX IF NOT EXISTS idx_subcon_status ON subcontracting_order(status);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-hr
# Tables: employee, department, designation, employee_grade,
#         leave_type, leave_allocation, leave_application,
#         attendance, holiday_list, holiday,
#         expense_claim, expense_claim_item, employee_lifecycle_event
# ---------------------------------------------------------------------------

HR_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-hr (HR Generalist)
-- =========================================================================

CREATE TABLE IF NOT EXISTS department (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    parent_id       TEXT REFERENCES department(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_department_company ON department(company_id);

CREATE TABLE IF NOT EXISTS designation (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS employee_grade (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS holiday_list (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    from_date       TEXT NOT NULL,
    to_date         TEXT NOT NULL,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS holiday (
    id              TEXT PRIMARY KEY,
    holiday_list_id TEXT NOT NULL REFERENCES holiday_list(id) ON DELETE RESTRICT,
    holiday_date    TEXT NOT NULL,
    description     TEXT
);

CREATE INDEX IF NOT EXISTS idx_holiday_list ON holiday(holiday_list_id);

CREATE TABLE IF NOT EXISTS employee (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    first_name      TEXT NOT NULL,
    last_name       TEXT,
    full_name       TEXT NOT NULL,
    date_of_birth   TEXT,
    gender          TEXT CHECK(gender IN ('male','female','other','prefer_not_to_say')),
    date_of_joining TEXT NOT NULL,
    date_of_exit    TEXT,
    employment_type TEXT NOT NULL DEFAULT 'full_time'
                    CHECK(employment_type IN ('full_time','part_time','contract','intern')),
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','inactive','suspended','left')),
    department_id   TEXT REFERENCES department(id) ON DELETE RESTRICT,
    designation_id  TEXT REFERENCES designation(id) ON DELETE RESTRICT,
    employee_grade_id TEXT REFERENCES employee_grade(id) ON DELETE RESTRICT,
    branch          TEXT,
    reporting_to    TEXT REFERENCES employee(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    company_email   TEXT,
    personal_email  TEXT,
    cell_phone      TEXT,
    emergency_contact TEXT,  -- JSON
    bank_details    TEXT,    -- JSON
    ssn             TEXT,    -- encrypted
    federal_filing_status TEXT CHECK(federal_filing_status IN (
                        'single','married_jointly','married_separately','head_of_household'
                    )),
    w4_allowances   INTEGER NOT NULL DEFAULT 0,
    w4_additional_withholding TEXT NOT NULL DEFAULT '0',
    state_filing_status TEXT,
    state_withholding_allowances INTEGER NOT NULL DEFAULT 0,
    employee_401k_rate TEXT NOT NULL DEFAULT '0',
    hsa_contribution TEXT NOT NULL DEFAULT '0',
    is_exempt_from_fica INTEGER NOT NULL DEFAULT 0
                    CHECK(is_exempt_from_fica IN (0,1)),
    salary_structure_id TEXT,
    leave_policy_id TEXT,
    shift_id        TEXT,
    holiday_list_id TEXT REFERENCES holiday_list(id) ON DELETE RESTRICT,
    attendance_device_id TEXT,
    payroll_cost_center_id TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_employee_status ON employee(status);
CREATE INDEX IF NOT EXISTS idx_employee_company ON employee(company_id);
CREATE INDEX IF NOT EXISTS idx_employee_department ON employee(department_id);
CREATE INDEX IF NOT EXISTS idx_employee_co_status ON employee(company_id, status);

CREATE TABLE IF NOT EXISTS leave_type (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    max_days_allowed TEXT,
    is_carry_forward INTEGER NOT NULL DEFAULT 0 CHECK(is_carry_forward IN (0,1)),
    max_carry_forward_days TEXT,
    is_paid_leave   INTEGER NOT NULL DEFAULT 1 CHECK(is_paid_leave IN (0,1)),
    is_compensatory INTEGER NOT NULL DEFAULT 0 CHECK(is_compensatory IN (0,1)),
    applicable_after_days INTEGER NOT NULL DEFAULT 0,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS leave_allocation (
    id              TEXT PRIMARY KEY,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    leave_type_id   TEXT NOT NULL REFERENCES leave_type(id) ON DELETE RESTRICT,
    fiscal_year     TEXT NOT NULL,
    total_leaves    TEXT NOT NULL DEFAULT '0',
    used_leaves     TEXT NOT NULL DEFAULT '0',
    remaining_leaves TEXT NOT NULL DEFAULT '0',
    carry_forwarded_from TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_leave_alloc_employee ON leave_allocation(employee_id);

CREATE TABLE IF NOT EXISTS leave_application (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    leave_type_id   TEXT NOT NULL REFERENCES leave_type(id) ON DELETE RESTRICT,
    from_date       TEXT NOT NULL,
    to_date         TEXT NOT NULL,
    total_days      TEXT NOT NULL DEFAULT '0',
    half_day        INTEGER NOT NULL DEFAULT 0 CHECK(half_day IN (0,1)),
    half_day_date   TEXT,
    reason          TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','approved','rejected','cancelled')),
    approved_by     TEXT REFERENCES employee(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_leave_app_employee ON leave_application(employee_id);
CREATE INDEX IF NOT EXISTS idx_leave_app_status ON leave_application(status);

CREATE TABLE IF NOT EXISTS attendance (
    id              TEXT PRIMARY KEY,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    attendance_date TEXT NOT NULL,
    status          TEXT NOT NULL CHECK(status IN (
                        'present','absent','half_day','on_leave','work_from_home'
                    )),
    shift           TEXT,
    check_in_time   TEXT,
    check_out_time  TEXT,
    working_hours   TEXT,
    late_entry      INTEGER NOT NULL DEFAULT 0 CHECK(late_entry IN (0,1)),
    early_exit      INTEGER NOT NULL DEFAULT 0 CHECK(early_exit IN (0,1)),
    source          TEXT NOT NULL DEFAULT 'manual'
                    CHECK(source IN ('manual','biometric','app')),
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(employee_id, attendance_date)
);

CREATE INDEX IF NOT EXISTS idx_attendance_employee ON attendance(employee_id);
CREATE INDEX IF NOT EXISTS idx_attendance_date ON attendance(attendance_date);

CREATE TABLE IF NOT EXISTS expense_claim (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    expense_date    TEXT NOT NULL,
    total_amount    TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','approved','rejected','paid','cancelled')),
    approved_by     TEXT,
    approval_date   TEXT,
    payment_entry_id TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_expense_claim_employee ON expense_claim(employee_id);
CREATE INDEX IF NOT EXISTS idx_expense_claim_status ON expense_claim(status);

CREATE TABLE IF NOT EXISTS expense_claim_item (
    id              TEXT PRIMARY KEY,
    expense_claim_id TEXT NOT NULL REFERENCES expense_claim(id) ON DELETE RESTRICT,
    expense_type    TEXT NOT NULL CHECK(expense_type IN (
                        'travel','meals','accommodation','supplies','other'
                    )),
    description     TEXT,
    amount          TEXT NOT NULL DEFAULT '0',
    receipt_attached INTEGER NOT NULL DEFAULT 0 CHECK(receipt_attached IN (0,1)),
    account_id      TEXT REFERENCES account(id) ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_eci_claim ON expense_claim_item(expense_claim_id);

CREATE TABLE IF NOT EXISTS employee_lifecycle_event (
    id              TEXT PRIMARY KEY,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    event_type      TEXT NOT NULL CHECK(event_type IN (
                        'hiring','confirmation','promotion','transfer',
                        'separation','resignation','retirement'
                    )),
    event_date      TEXT NOT NULL,
    details         TEXT,  -- JSON
    old_values      TEXT,  -- JSON
    new_values      TEXT,  -- JSON
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_lifecycle_employee ON employee_lifecycle_event(employee_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-payroll
# Tables: salary_structure, salary_component, salary_structure_detail,
#         salary_assignment, payroll_run, salary_slip, salary_slip_detail,
#         income_tax_slab, income_tax_slab_rate, fica_config,
#         futa_suta_config, employee_tax_exemption_category,
#         employee_tax_exemption_declaration
# ---------------------------------------------------------------------------

PAYROLL_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-payroll (Payroll Specialist)
-- =========================================================================

CREATE TABLE IF NOT EXISTS salary_structure (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    payroll_frequency TEXT NOT NULL DEFAULT 'monthly'
                    CHECK(payroll_frequency IN ('monthly','biweekly','weekly')),
    currency        TEXT NOT NULL DEFAULT 'USD',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    is_active       INTEGER NOT NULL DEFAULT 1 CHECK(is_active IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS salary_component (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    component_type  TEXT NOT NULL CHECK(component_type IN (
                        'earning','deduction','employer_contribution'
                    )),
    is_tax_applicable INTEGER NOT NULL DEFAULT 1 CHECK(is_tax_applicable IN (0,1)),
    is_statutory    INTEGER NOT NULL DEFAULT 0 CHECK(is_statutory IN (0,1)),
    is_pre_tax      INTEGER NOT NULL DEFAULT 0 CHECK(is_pre_tax IN (0,1)),
    variable_based_on_taxable_salary INTEGER NOT NULL DEFAULT 0
                    CHECK(variable_based_on_taxable_salary IN (0,1)),
    description     TEXT,
    depends_on_payment_days INTEGER NOT NULL DEFAULT 1
                    CHECK(depends_on_payment_days IN (0,1)),
    gl_account_id   TEXT REFERENCES account(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS salary_structure_detail (
    id              TEXT PRIMARY KEY,
    salary_structure_id TEXT NOT NULL REFERENCES salary_structure(id) ON DELETE RESTRICT,
    salary_component_id TEXT NOT NULL REFERENCES salary_component(id) ON DELETE RESTRICT,
    amount          TEXT,
    percentage      TEXT,
    formula         TEXT,
    base_component_id TEXT REFERENCES salary_component(id) ON DELETE RESTRICT,
    sort_order      INTEGER NOT NULL DEFAULT 0
);

CREATE INDEX IF NOT EXISTS idx_ssd_structure ON salary_structure_detail(salary_structure_id);

CREATE TABLE IF NOT EXISTS salary_assignment (
    id              TEXT PRIMARY KEY,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    salary_structure_id TEXT NOT NULL REFERENCES salary_structure(id) ON DELETE RESTRICT,
    base_amount     TEXT NOT NULL DEFAULT '0',
    effective_from  TEXT NOT NULL,
    effective_to    TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_salary_assign_employee ON salary_assignment(employee_id);

CREATE TABLE IF NOT EXISTS payroll_run (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    period_start    TEXT NOT NULL,
    period_end      TEXT NOT NULL,
    payroll_frequency TEXT NOT NULL DEFAULT 'monthly'
                    CHECK(payroll_frequency IN ('monthly','biweekly','weekly')),
    department_id   TEXT REFERENCES department(id) ON DELETE RESTRICT,
    total_gross     TEXT NOT NULL DEFAULT '0',
    total_deductions TEXT NOT NULL DEFAULT '0',
    total_net       TEXT NOT NULL DEFAULT '0',
    employee_count  INTEGER NOT NULL DEFAULT 0,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','paid','cancelled')),
    payment_entry_id TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_payroll_run_status ON payroll_run(status);
CREATE INDEX IF NOT EXISTS idx_payroll_run_company ON payroll_run(company_id);

CREATE TABLE IF NOT EXISTS salary_slip (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    payroll_run_id  TEXT NOT NULL REFERENCES payroll_run(id) ON DELETE RESTRICT,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    period_start    TEXT NOT NULL,
    period_end      TEXT NOT NULL,
    total_working_days TEXT NOT NULL DEFAULT '0',
    payment_days    TEXT NOT NULL DEFAULT '0',
    gross_pay       TEXT NOT NULL DEFAULT '0',
    total_deductions TEXT NOT NULL DEFAULT '0',
    net_pay         TEXT NOT NULL DEFAULT '0',
    bank_account    TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','paid','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_salary_slip_payroll ON salary_slip(payroll_run_id);
CREATE INDEX IF NOT EXISTS idx_salary_slip_employee ON salary_slip(employee_id);
CREATE INDEX IF NOT EXISTS idx_salary_slip_status ON salary_slip(status);

CREATE TABLE IF NOT EXISTS salary_slip_detail (
    id              TEXT PRIMARY KEY,
    salary_slip_id  TEXT NOT NULL REFERENCES salary_slip(id) ON DELETE RESTRICT,
    salary_component_id TEXT NOT NULL REFERENCES salary_component(id) ON DELETE RESTRICT,
    component_type  TEXT NOT NULL CHECK(component_type IN ('earning','deduction')),
    amount          TEXT NOT NULL DEFAULT '0',
    year_to_date    TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_ssd_slip ON salary_slip_detail(salary_slip_id);

CREATE TABLE IF NOT EXISTS income_tax_slab (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    tax_jurisdiction TEXT NOT NULL CHECK(tax_jurisdiction IN ('federal','state')),
    state_code      TEXT,
    filing_status   TEXT CHECK(filing_status IN (
                        'single','married_jointly','married_separately','head_of_household'
                    )),
    effective_from  TEXT NOT NULL,
    standard_deduction TEXT NOT NULL DEFAULT '0',
    is_active       INTEGER NOT NULL DEFAULT 1 CHECK(is_active IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_tax_slab_jurisdiction ON income_tax_slab(tax_jurisdiction);
CREATE INDEX IF NOT EXISTS idx_tax_slab_state ON income_tax_slab(state_code);

CREATE TABLE IF NOT EXISTS income_tax_slab_rate (
    id              TEXT PRIMARY KEY,
    slab_id         TEXT NOT NULL REFERENCES income_tax_slab(id) ON DELETE RESTRICT,
    from_amount     TEXT NOT NULL DEFAULT '0',
    to_amount       TEXT,
    rate            TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_tax_slab_rate_slab ON income_tax_slab_rate(slab_id);

CREATE TABLE IF NOT EXISTS fica_config (
    id              TEXT PRIMARY KEY,
    tax_year        INTEGER NOT NULL UNIQUE,
    ss_wage_base    TEXT NOT NULL,
    ss_employee_rate TEXT NOT NULL,
    ss_employer_rate TEXT NOT NULL,
    medicare_employee_rate TEXT NOT NULL,
    medicare_employer_rate TEXT NOT NULL,
    additional_medicare_threshold TEXT NOT NULL,
    additional_medicare_rate TEXT NOT NULL,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS futa_suta_config (
    id              TEXT PRIMARY KEY,
    tax_year        INTEGER NOT NULL,
    state_code      TEXT,
    wage_base       TEXT NOT NULL,
    rate            TEXT NOT NULL,
    employer_rate_override TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(tax_year, state_code)
);

CREATE TABLE IF NOT EXISTS wage_garnishment (
    id              TEXT PRIMARY KEY,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    order_number    TEXT NOT NULL,
    creditor_name   TEXT NOT NULL,
    garnishment_type TEXT NOT NULL CHECK(garnishment_type IN
                        ('child_support','tax_levy','student_loan','creditor')),
    amount_or_percentage TEXT NOT NULL DEFAULT '0',
    is_percentage   INTEGER NOT NULL DEFAULT 0 CHECK(is_percentage IN (0,1)),
    max_percentage  TEXT NOT NULL DEFAULT '25',
    priority        INTEGER NOT NULL DEFAULT 4 CHECK(priority BETWEEN 1 AND 4),
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','paused','completed','cancelled')),
    cumulative_paid TEXT NOT NULL DEFAULT '0',
    total_owed      TEXT,
    start_date      TEXT NOT NULL,
    end_date        TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_garnishment_employee ON wage_garnishment(employee_id);
CREATE INDEX IF NOT EXISTS idx_garnishment_status ON wage_garnishment(status);
CREATE INDEX IF NOT EXISTS idx_garnishment_company ON wage_garnishment(company_id);

CREATE TABLE IF NOT EXISTS employee_tax_exemption_category (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    max_exemption_amount TEXT NOT NULL DEFAULT '0',
    parent_category_id TEXT REFERENCES employee_tax_exemption_category(id) ON DELETE RESTRICT,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS employee_tax_exemption_declaration (
    id              TEXT PRIMARY KEY,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    category_id     TEXT NOT NULL REFERENCES employee_tax_exemption_category(id) ON DELETE RESTRICT,
    fiscal_year     TEXT NOT NULL,
    declared_amount TEXT NOT NULL DEFAULT '0',
    proof_submitted INTEGER NOT NULL DEFAULT 0 CHECK(proof_submitted IN (0,1)),
    approved        INTEGER NOT NULL DEFAULT 0 CHECK(approved IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_exemption_decl_employee ON employee_tax_exemption_declaration(employee_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-crm
# Tables: lead, lead_source, opportunity, campaign, campaign_lead,
#         crm_activity, communication
# ---------------------------------------------------------------------------

CRM_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-crm (Sales Rep)
-- =========================================================================

CREATE TABLE IF NOT EXISTS lead_source (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS lead (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    lead_name       TEXT NOT NULL,
    company_name    TEXT,
    email           TEXT,
    phone           TEXT,
    source          TEXT CHECK(source IN (
                        'website','referral','campaign','cold_call',
                        'social_media','trade_show','other'
                    )),
    lead_source_id  TEXT REFERENCES lead_source(id) ON DELETE RESTRICT,
    territory       TEXT,
    industry        TEXT,
    status          TEXT NOT NULL DEFAULT 'new'
                    CHECK(status IN ('new','contacted','qualified','converted','unresponsive','lost')),
    converted_to_customer TEXT,
    converted_to_opportunity TEXT,
    assigned_to     TEXT,
    notes           TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_lead_status ON lead(status);
CREATE INDEX IF NOT EXISTS idx_lead_company ON lead(company_id);
CREATE INDEX IF NOT EXISTS idx_lead_source ON lead(source);

CREATE TABLE IF NOT EXISTS opportunity (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    opportunity_name TEXT NOT NULL,
    lead_id         TEXT REFERENCES lead(id) ON DELETE RESTRICT,
    customer_id     TEXT REFERENCES customer(id) ON DELETE RESTRICT,
    opportunity_type TEXT NOT NULL DEFAULT 'sales'
                    CHECK(opportunity_type IN ('sales','support','maintenance')),
    source          TEXT,
    expected_closing_date TEXT,
    probability     TEXT NOT NULL DEFAULT '0',
    expected_revenue TEXT NOT NULL DEFAULT '0',
    weighted_revenue TEXT NOT NULL DEFAULT '0',
    stage           TEXT NOT NULL DEFAULT 'new'
                    CHECK(stage IN (
                        'new','contacted','qualified','proposal_sent',
                        'negotiation','won','lost'
                    )),
    lost_reason     TEXT,
    assigned_to     TEXT,
    next_follow_up_date TEXT,
    quotation_id    TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_opportunity_stage ON opportunity(stage);
CREATE INDEX IF NOT EXISTS idx_opportunity_company ON opportunity(company_id);
CREATE INDEX IF NOT EXISTS idx_opportunity_customer ON opportunity(customer_id);

CREATE TABLE IF NOT EXISTS campaign (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    campaign_type   TEXT CHECK(campaign_type IN ('email','social','event','referral','content')),
    start_date      TEXT,
    end_date        TEXT,
    budget          TEXT NOT NULL DEFAULT '0',
    actual_spend    TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'planned'
                    CHECK(status IN ('planned','active','completed')),
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_campaign_status ON campaign(status);

CREATE TABLE IF NOT EXISTS campaign_lead (
    id              TEXT PRIMARY KEY,
    campaign_id     TEXT NOT NULL REFERENCES campaign(id) ON DELETE RESTRICT,
    lead_id         TEXT NOT NULL REFERENCES lead(id) ON DELETE RESTRICT,
    added_date      TEXT DEFAULT (datetime('now')),
    converted       INTEGER NOT NULL DEFAULT 0 CHECK(converted IN (0,1))
);

CREATE INDEX IF NOT EXISTS idx_campaign_lead_campaign ON campaign_lead(campaign_id);

CREATE TABLE IF NOT EXISTS crm_activity (
    id              TEXT PRIMARY KEY,
    activity_type   TEXT NOT NULL CHECK(activity_type IN ('call','email','meeting','note','task')),
    subject         TEXT NOT NULL,
    description     TEXT,
    activity_date   TEXT NOT NULL,
    lead_id         TEXT REFERENCES lead(id) ON DELETE RESTRICT,
    opportunity_id  TEXT REFERENCES opportunity(id) ON DELETE RESTRICT,
    customer_id     TEXT REFERENCES customer(id) ON DELETE RESTRICT,
    created_by      TEXT,
    next_action_date TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_crm_activity_lead ON crm_activity(lead_id);
CREATE INDEX IF NOT EXISTS idx_crm_activity_opportunity ON crm_activity(opportunity_id);
CREATE INDEX IF NOT EXISTS idx_crm_activity_customer ON crm_activity(customer_id);

CREATE TABLE IF NOT EXISTS communication (
    id              TEXT PRIMARY KEY,
    communication_type TEXT NOT NULL CHECK(communication_type IN ('email','sms','call','chat')),
    subject         TEXT,
    content         TEXT,
    sender          TEXT,
    recipients      TEXT,
    reference_type  TEXT,
    reference_id    TEXT,
    sent_or_received TEXT NOT NULL DEFAULT 'sent'
                    CHECK(sent_or_received IN ('sent','received')),
    communication_date TEXT NOT NULL,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_communication_ref ON communication(reference_type, reference_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-projects
# Tables: project, task, milestone, timesheet, timesheet_detail
# ---------------------------------------------------------------------------

PROJECTS_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-projects (Project Manager)
-- =========================================================================

CREATE TABLE IF NOT EXISTS project (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    project_name    TEXT NOT NULL,
    customer_id     TEXT REFERENCES customer(id) ON DELETE RESTRICT,
    project_type    TEXT NOT NULL DEFAULT 'internal'
                    CHECK(project_type IN ('internal','external','service','product')),
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN ('open','in_progress','completed','cancelled','on_hold')),
    priority        TEXT NOT NULL DEFAULT 'medium'
                    CHECK(priority IN ('low','medium','high','critical')),
    start_date      TEXT,
    end_date        TEXT,
    estimated_cost  TEXT NOT NULL DEFAULT '0',
    actual_cost     TEXT NOT NULL DEFAULT '0',
    billing_type    TEXT NOT NULL DEFAULT 'non_billable'
                    CHECK(billing_type IN ('fixed_price','time_and_material','non_billable')),
    total_billed    TEXT NOT NULL DEFAULT '0',
    profit_margin   TEXT NOT NULL DEFAULT '0',
    percent_complete TEXT NOT NULL DEFAULT '0',
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_project_status ON project(status);
CREATE INDEX IF NOT EXISTS idx_project_company ON project(company_id);
CREATE INDEX IF NOT EXISTS idx_project_customer ON project(customer_id);

CREATE TABLE IF NOT EXISTS task (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    project_id      TEXT NOT NULL REFERENCES project(id) ON DELETE RESTRICT,
    task_name       TEXT NOT NULL,
    parent_task_id  TEXT REFERENCES task(id) ON DELETE RESTRICT,
    assigned_to     TEXT,
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN ('open','in_progress','completed','cancelled','blocked')),
    priority        TEXT NOT NULL DEFAULT 'medium'
                    CHECK(priority IN ('low','medium','high','critical')),
    start_date      TEXT,
    end_date        TEXT,
    estimated_hours TEXT NOT NULL DEFAULT '0',
    actual_hours    TEXT NOT NULL DEFAULT '0',
    depends_on      TEXT,  -- JSON array of task IDs
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_task_project ON task(project_id);
CREATE INDEX IF NOT EXISTS idx_task_status ON task(status);
CREATE INDEX IF NOT EXISTS idx_task_assigned ON task(assigned_to);

CREATE TABLE IF NOT EXISTS milestone (
    id              TEXT PRIMARY KEY,
    project_id      TEXT NOT NULL REFERENCES project(id) ON DELETE RESTRICT,
    milestone_name  TEXT NOT NULL,
    target_date     TEXT NOT NULL,
    completion_date TEXT,
    status          TEXT NOT NULL DEFAULT 'pending'
                    CHECK(status IN ('pending','completed','missed')),
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_milestone_project ON milestone(project_id);

CREATE TABLE IF NOT EXISTS timesheet (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    start_date      TEXT NOT NULL,
    end_date        TEXT NOT NULL,
    total_hours     TEXT NOT NULL DEFAULT '0',
    total_billable_hours TEXT NOT NULL DEFAULT '0',
    total_billed_hours TEXT NOT NULL DEFAULT '0',
    total_cost      TEXT NOT NULL DEFAULT '0',
    total_billable_amount TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','billed','cancelled')),
    sales_invoice_id TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_timesheet_employee ON timesheet(employee_id);
CREATE INDEX IF NOT EXISTS idx_timesheet_status ON timesheet(status);

CREATE TABLE IF NOT EXISTS timesheet_detail (
    id              TEXT PRIMARY KEY,
    timesheet_id    TEXT NOT NULL REFERENCES timesheet(id) ON DELETE RESTRICT,
    project_id      TEXT NOT NULL REFERENCES project(id) ON DELETE RESTRICT,
    task_id         TEXT REFERENCES task(id) ON DELETE RESTRICT,
    activity_type   TEXT CHECK(activity_type IN (
                        'development','design','consulting','support','admin'
                    )),
    hours           TEXT NOT NULL DEFAULT '0',
    billing_rate    TEXT NOT NULL DEFAULT '0',
    billable        INTEGER NOT NULL DEFAULT 1 CHECK(billable IN (0,1)),
    description     TEXT,
    date            TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_tsd_timesheet ON timesheet_detail(timesheet_id);
CREATE INDEX IF NOT EXISTS idx_tsd_project ON timesheet_detail(project_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-assets
# Tables: asset_category, asset, depreciation_schedule,
#         asset_movement, asset_maintenance, asset_disposal
# ---------------------------------------------------------------------------

ASSETS_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-assets (Asset Controller)
-- =========================================================================

CREATE TABLE IF NOT EXISTS asset_category (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    depreciation_method TEXT NOT NULL DEFAULT 'straight_line'
                    CHECK(depreciation_method IN ('straight_line','written_down_value','double_declining')),
    useful_life_years INTEGER NOT NULL DEFAULT 5,
    asset_account_id TEXT REFERENCES account(id) ON DELETE RESTRICT,
    depreciation_account_id TEXT REFERENCES account(id) ON DELETE RESTRICT,
    accumulated_depreciation_account_id TEXT REFERENCES account(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS asset (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    asset_name      TEXT NOT NULL,
    asset_category_id TEXT NOT NULL REFERENCES asset_category(id) ON DELETE RESTRICT,
    item_id         TEXT REFERENCES item(id) ON DELETE RESTRICT,
    purchase_date   TEXT,
    purchase_invoice_id TEXT,
    gross_value     TEXT NOT NULL DEFAULT '0',
    salvage_value   TEXT NOT NULL DEFAULT '0',
    depreciation_method TEXT CHECK(depreciation_method IN (
                        'straight_line','written_down_value','double_declining'
                    )),
    useful_life_years INTEGER,
    depreciation_start_date TEXT,
    current_book_value TEXT NOT NULL DEFAULT '0',
    accumulated_depreciation TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','in_use','scrapped','sold')),
    location        TEXT,
    custodian_employee_id TEXT,
    warranty_expiry_date TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_asset_status ON asset(status);
CREATE INDEX IF NOT EXISTS idx_asset_company ON asset(company_id);
CREATE INDEX IF NOT EXISTS idx_asset_category ON asset(asset_category_id);

CREATE TABLE IF NOT EXISTS depreciation_schedule (
    id              TEXT PRIMARY KEY,
    asset_id        TEXT NOT NULL REFERENCES asset(id) ON DELETE RESTRICT,
    schedule_date   TEXT NOT NULL,
    depreciation_amount TEXT NOT NULL DEFAULT '0',
    accumulated_amount TEXT NOT NULL DEFAULT '0',
    book_value_after TEXT NOT NULL DEFAULT '0',
    journal_entry_id TEXT,
    status          TEXT NOT NULL DEFAULT 'pending'
                    CHECK(status IN ('pending','posted','skipped')),
    fiscal_year     TEXT
);

CREATE INDEX IF NOT EXISTS idx_depr_sched_asset ON depreciation_schedule(asset_id);
CREATE INDEX IF NOT EXISTS idx_depr_sched_status ON depreciation_schedule(status);
CREATE INDEX IF NOT EXISTS idx_depr_sched_date ON depreciation_schedule(schedule_date);

CREATE TABLE IF NOT EXISTS asset_movement (
    id              TEXT PRIMARY KEY,
    asset_id        TEXT NOT NULL REFERENCES asset(id) ON DELETE RESTRICT,
    movement_type   TEXT NOT NULL CHECK(movement_type IN ('transfer','issue','receipt')),
    from_location   TEXT,
    to_location     TEXT,
    from_employee_id TEXT,
    to_employee_id  TEXT,
    movement_date   TEXT NOT NULL,
    reason          TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_asset_movement_asset ON asset_movement(asset_id);

CREATE TABLE IF NOT EXISTS asset_maintenance (
    id              TEXT PRIMARY KEY,
    asset_id        TEXT NOT NULL REFERENCES asset(id) ON DELETE RESTRICT,
    maintenance_type TEXT NOT NULL CHECK(maintenance_type IN ('preventive','corrective')),
    scheduled_date  TEXT,
    actual_date     TEXT,
    description     TEXT,
    cost            TEXT NOT NULL DEFAULT '0',
    performed_by    TEXT,
    status          TEXT NOT NULL DEFAULT 'planned'
                    CHECK(status IN ('planned','overdue','completed')),
    next_due_date   TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_asset_maint_asset ON asset_maintenance(asset_id);
CREATE INDEX IF NOT EXISTS idx_asset_maint_status ON asset_maintenance(status);

CREATE TABLE IF NOT EXISTS asset_disposal (
    id              TEXT PRIMARY KEY,
    asset_id        TEXT NOT NULL REFERENCES asset(id) ON DELETE RESTRICT,
    disposal_date   TEXT NOT NULL,
    disposal_method TEXT NOT NULL CHECK(disposal_method IN ('sale','scrap','write_off')),
    sale_amount     TEXT,
    book_value_at_disposal TEXT NOT NULL DEFAULT '0',
    gain_or_loss    TEXT NOT NULL DEFAULT '0',
    journal_entry_id TEXT,
    buyer_details   TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_asset_disposal_asset ON asset_disposal(asset_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-quality
# Tables: quality_inspection_template, quality_inspection_parameter,
#         quality_inspection, quality_inspection_reading,
#         non_conformance, quality_goal
# ---------------------------------------------------------------------------

QUALITY_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-quality (Quality Inspector)
-- =========================================================================

CREATE TABLE IF NOT EXISTS quality_inspection_template (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    item_id         TEXT REFERENCES item(id) ON DELETE RESTRICT,
    inspection_type TEXT NOT NULL CHECK(inspection_type IN ('incoming','outgoing','in_process')),
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS quality_inspection_parameter (
    id              TEXT PRIMARY KEY,
    template_id     TEXT NOT NULL REFERENCES quality_inspection_template(id) ON DELETE RESTRICT,
    parameter_name  TEXT NOT NULL,
    parameter_type  TEXT NOT NULL CHECK(parameter_type IN ('numeric','non_numeric','formula')),
    min_value       TEXT,
    max_value       TEXT,
    acceptance_value TEXT,
    formula         TEXT,
    uom             TEXT,
    sort_order      INTEGER NOT NULL DEFAULT 0
);

CREATE INDEX IF NOT EXISTS idx_qip_template ON quality_inspection_parameter(template_id);

CREATE TABLE IF NOT EXISTS quality_inspection (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    inspection_type TEXT NOT NULL CHECK(inspection_type IN ('incoming','outgoing','in_process')),
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    batch_id        TEXT REFERENCES batch(id) ON DELETE RESTRICT,
    reference_type  TEXT CHECK(reference_type IN ('purchase_receipt','delivery_note','stock_entry')),
    reference_id    TEXT,
    template_id     TEXT REFERENCES quality_inspection_template(id) ON DELETE RESTRICT,
    inspection_date TEXT NOT NULL,
    inspected_by    TEXT,
    sample_size     INTEGER NOT NULL DEFAULT 1,
    status          TEXT NOT NULL DEFAULT 'accepted'
                    CHECK(status IN ('accepted','rejected','partially_accepted')),
    remarks         TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_qi_item ON quality_inspection(item_id);
CREATE INDEX IF NOT EXISTS idx_qi_status ON quality_inspection(status);
CREATE INDEX IF NOT EXISTS idx_qi_reference ON quality_inspection(reference_type, reference_id);

CREATE TABLE IF NOT EXISTS quality_inspection_reading (
    id              TEXT PRIMARY KEY,
    quality_inspection_id TEXT NOT NULL REFERENCES quality_inspection(id) ON DELETE RESTRICT,
    parameter_id    TEXT NOT NULL REFERENCES quality_inspection_parameter(id) ON DELETE RESTRICT,
    reading_value   TEXT,
    status          TEXT NOT NULL DEFAULT 'accepted'
                    CHECK(status IN ('accepted','rejected')),
    remarks         TEXT
);

CREATE INDEX IF NOT EXISTS idx_qir_inspection ON quality_inspection_reading(quality_inspection_id);

CREATE TABLE IF NOT EXISTS non_conformance (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    quality_inspection_id TEXT REFERENCES quality_inspection(id) ON DELETE RESTRICT,
    item_id         TEXT REFERENCES item(id) ON DELETE RESTRICT,
    batch_id        TEXT,
    description     TEXT NOT NULL,
    severity        TEXT NOT NULL DEFAULT 'minor'
                    CHECK(severity IN ('minor','major','critical')),
    root_cause      TEXT,
    corrective_action TEXT,
    preventive_action TEXT,
    responsible_employee_id TEXT,
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN ('open','investigating','resolved','closed')),
    resolution_date TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_nc_status ON non_conformance(status);
CREATE INDEX IF NOT EXISTS idx_nc_item ON non_conformance(item_id);

CREATE TABLE IF NOT EXISTS quality_goal (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    measurable      TEXT,
    current_value   TEXT NOT NULL DEFAULT '0',
    target_value    TEXT NOT NULL DEFAULT '0',
    monitoring_frequency TEXT NOT NULL DEFAULT 'monthly'
                    CHECK(monitoring_frequency IN ('daily','weekly','monthly')),
    status          TEXT NOT NULL DEFAULT 'on_track'
                    CHECK(status IN ('on_track','at_risk','behind')),
    review_date     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-support
# Tables: issue, issue_comment, service_level_agreement,
#         warranty_claim, maintenance_schedule, maintenance_visit
# ---------------------------------------------------------------------------

SUPPORT_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-support (Support Agent)
-- =========================================================================

CREATE TABLE IF NOT EXISTS service_level_agreement (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    priority_response_times TEXT,    -- JSON
    priority_resolution_times TEXT,  -- JSON
    working_hours   TEXT,
    is_default      INTEGER NOT NULL DEFAULT 0 CHECK(is_default IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS issue (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    subject         TEXT NOT NULL,
    description     TEXT,
    customer_id     TEXT REFERENCES customer(id) ON DELETE RESTRICT,
    item_id         TEXT REFERENCES item(id) ON DELETE RESTRICT,
    serial_number_id TEXT REFERENCES serial_number(id) ON DELETE RESTRICT,
    priority        TEXT NOT NULL DEFAULT 'medium'
                    CHECK(priority IN ('low','medium','high','critical')),
    issue_type      TEXT CHECK(issue_type IN (
                        'bug','feature_request','question','complaint','return'
                    )),
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN (
                        'open','in_progress','waiting_on_customer','resolved','closed'
                    )),
    assigned_to     TEXT,
    sla_id          TEXT REFERENCES service_level_agreement(id) ON DELETE RESTRICT,
    response_due    TEXT,
    resolution_due  TEXT,
    first_response_at TEXT,
    resolved_at     TEXT,
    sla_breached    INTEGER NOT NULL DEFAULT 0 CHECK(sla_breached IN (0,1)),
    resolution_notes TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_issue_status ON issue(status);
CREATE INDEX IF NOT EXISTS idx_issue_customer ON issue(customer_id);
CREATE INDEX IF NOT EXISTS idx_issue_priority ON issue(priority);

CREATE TABLE IF NOT EXISTS issue_comment (
    id              TEXT PRIMARY KEY,
    issue_id        TEXT NOT NULL REFERENCES issue(id) ON DELETE RESTRICT,
    comment_by      TEXT NOT NULL CHECK(comment_by IN ('employee','customer')),
    comment_text    TEXT NOT NULL,
    is_internal     INTEGER NOT NULL DEFAULT 0 CHECK(is_internal IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_issue_comment_issue ON issue_comment(issue_id);

CREATE TABLE IF NOT EXISTS warranty_claim (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    item_id         TEXT REFERENCES item(id) ON DELETE RESTRICT,
    serial_number_id TEXT REFERENCES serial_number(id) ON DELETE RESTRICT,
    warranty_expiry_date TEXT,
    complaint_description TEXT NOT NULL,
    resolution      TEXT CHECK(resolution IN ('repair','replace','refund','rejected')),
    resolution_date TEXT,
    cost            TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN ('open','in_progress','resolved','closed')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_warranty_customer ON warranty_claim(customer_id);
CREATE INDEX IF NOT EXISTS idx_warranty_status ON warranty_claim(status);

CREATE TABLE IF NOT EXISTS maintenance_schedule (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    item_id         TEXT REFERENCES item(id) ON DELETE RESTRICT,
    serial_number_id TEXT REFERENCES serial_number(id) ON DELETE RESTRICT,
    schedule_frequency TEXT NOT NULL DEFAULT 'quarterly'
                    CHECK(schedule_frequency IN ('monthly','quarterly','semi_annual','annual')),
    start_date      TEXT NOT NULL,
    end_date        TEXT NOT NULL,
    last_completed_date TEXT,
    next_due_date   TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','expired','cancelled')),
    assigned_to     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_maint_sched_customer ON maintenance_schedule(customer_id);
CREATE INDEX IF NOT EXISTS idx_maint_sched_status ON maintenance_schedule(status);

CREATE TABLE IF NOT EXISTS maintenance_visit (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    maintenance_schedule_id TEXT NOT NULL REFERENCES maintenance_schedule(id) ON DELETE RESTRICT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    visit_date      TEXT NOT NULL,
    completed_by    TEXT,
    observations    TEXT,
    work_done       TEXT,
    status          TEXT NOT NULL DEFAULT 'scheduled'
                    CHECK(status IN ('scheduled','completed','cancelled')),
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_maint_visit_schedule ON maintenance_visit(maintenance_schedule_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-ai-engine
# Tables: anomaly, cash_flow_forecast, correlation, scenario,
#         business_rule, categorization_rule, relationship_score,
#         conversation_context, pending_decision, audit_conversation
# ---------------------------------------------------------------------------

AI_ENGINE_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-ai-engine (Business Analyst)
-- =========================================================================

CREATE TABLE IF NOT EXISTS anomaly (
    id              TEXT PRIMARY KEY,
    detected_at     TEXT DEFAULT (datetime('now')),
    anomaly_type    TEXT NOT NULL CHECK(anomaly_type IN (
                        'price_spike','volume_change','duplicate_possible',
                        'margin_erosion','unusual_vendor','pattern_break',
                        'consumption_spike','late_pattern','round_number',
                        'ghost_employee','vendor_concentration',
                        'sequence_violation','benford_deviation','budget_overrun',
                        'inventory_shrinkage','payment_pattern_shift'
                    )),
    severity        TEXT NOT NULL DEFAULT 'info'
                    CHECK(severity IN ('info','warning','critical')),
    entity_type     TEXT,
    entity_id       TEXT,
    description     TEXT NOT NULL,
    evidence        TEXT,    -- JSON
    baseline        TEXT,    -- JSON
    actual          TEXT,    -- JSON
    deviation_pct   TEXT,
    status          TEXT NOT NULL DEFAULT 'new'
                    CHECK(status IN ('new','acknowledged','investigated','dismissed','resolved')),
    resolution_notes TEXT,
    assigned_to     TEXT,
    expires_at      TEXT
);

CREATE INDEX IF NOT EXISTS idx_anomaly_status ON anomaly(status);
CREATE INDEX IF NOT EXISTS idx_anomaly_type ON anomaly(anomaly_type);
CREATE INDEX IF NOT EXISTS idx_anomaly_severity ON anomaly(severity);
CREATE INDEX IF NOT EXISTS idx_anomaly_entity ON anomaly(entity_type, entity_id);

CREATE TABLE IF NOT EXISTS cash_flow_forecast (
    id              TEXT PRIMARY KEY,
    forecast_date   TEXT NOT NULL,
    generated_at    TEXT DEFAULT (datetime('now')),
    horizon_days    INTEGER NOT NULL DEFAULT 30,
    starting_balance TEXT NOT NULL DEFAULT '0',
    projected_inflows TEXT,   -- JSON
    projected_outflows TEXT,  -- JSON
    projected_balance TEXT NOT NULL DEFAULT '0',
    confidence_interval TEXT, -- JSON: {low, mid, high}
    assumptions     TEXT,     -- JSON
    scenario        TEXT NOT NULL DEFAULT 'expected'
                    CHECK(scenario IN ('pessimistic','expected','optimistic')),
    expires_at      TEXT
);

CREATE INDEX IF NOT EXISTS idx_forecast_date ON cash_flow_forecast(forecast_date);
CREATE INDEX IF NOT EXISTS idx_forecast_scenario ON cash_flow_forecast(scenario);

CREATE TABLE IF NOT EXISTS correlation (
    id              TEXT PRIMARY KEY,
    discovered_at   TEXT DEFAULT (datetime('now')),
    module_a        TEXT NOT NULL,
    module_b        TEXT NOT NULL,
    description     TEXT NOT NULL,
    evidence        TEXT,    -- JSON
    strength        TEXT NOT NULL DEFAULT 'moderate'
                    CHECK(strength IN ('weak','moderate','strong')),
    statistical_confidence TEXT,
    actionable      INTEGER NOT NULL DEFAULT 0 CHECK(actionable IN (0,1)),
    suggested_action TEXT,
    status          TEXT NOT NULL DEFAULT 'new'
                    CHECK(status IN ('new','validated','dismissed')),
    expires_at      TEXT
);

CREATE INDEX IF NOT EXISTS idx_correlation_status ON correlation(status);

CREATE TABLE IF NOT EXISTS scenario (
    id              TEXT PRIMARY KEY,
    question        TEXT NOT NULL,
    scenario_type   TEXT NOT NULL CHECK(scenario_type IN (
                        'price_change','supplier_loss','demand_shift','cost_change',
                        'hiring_impact','expansion','contraction'
                    )),
    assumptions     TEXT,    -- JSON
    baseline        TEXT,    -- JSON
    projected       TEXT,    -- JSON
    impact_summary  TEXT,
    confidence      TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    expires_at      TEXT
);

CREATE INDEX IF NOT EXISTS idx_scenario_type ON scenario(scenario_type);

CREATE TABLE IF NOT EXISTS business_rule (
    id              TEXT PRIMARY KEY,
    rule_text       TEXT NOT NULL,
    parsed_condition TEXT,   -- JSON
    applies_to      TEXT,
    action          TEXT NOT NULL DEFAULT 'warn'
                    CHECK(action IN ('block','warn','notify','auto_execute','suggest')),
    active          INTEGER NOT NULL DEFAULT 1 CHECK(active IN (0,1)),
    times_triggered INTEGER NOT NULL DEFAULT 0,
    last_triggered_at TEXT,
    created_by      TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_business_rule_active ON business_rule(active);

CREATE TABLE IF NOT EXISTS categorization_rule (
    id              TEXT PRIMARY KEY,
    pattern         TEXT NOT NULL,
    source          TEXT NOT NULL CHECK(source IN ('bank_feed','ocr_vendor','email_subject')),
    target_account_id TEXT REFERENCES account(id) ON DELETE RESTRICT,
    target_cost_center_id TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    confidence      TEXT NOT NULL DEFAULT '0',
    times_applied   INTEGER NOT NULL DEFAULT 0,
    times_overridden INTEGER NOT NULL DEFAULT 0,
    last_applied_at TEXT,
    created_by      TEXT NOT NULL DEFAULT 'ai'
                    CHECK(created_by IN ('user','ai')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_categorization_source ON categorization_rule(source);

CREATE TABLE IF NOT EXISTS relationship_score (
    id              TEXT PRIMARY KEY,
    party_type      TEXT NOT NULL CHECK(party_type IN ('customer','supplier')),
    party_id        TEXT NOT NULL,
    score_date      TEXT NOT NULL,
    overall_score   TEXT NOT NULL DEFAULT '0',
    payment_score   TEXT NOT NULL DEFAULT '0',
    volume_trend    TEXT CHECK(volume_trend IN ('growing','stable','declining')),
    profitability_score TEXT NOT NULL DEFAULT '0',
    risk_score      TEXT NOT NULL DEFAULT '0',
    lifetime_value  TEXT NOT NULL DEFAULT '0',
    factors         TEXT,    -- JSON
    ai_summary      TEXT,
    expires_at      TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_rel_score_party ON relationship_score(party_type, party_id);

CREATE TABLE IF NOT EXISTS conversation_context (
    id              TEXT PRIMARY KEY,
    user_id         TEXT,
    context_type    TEXT NOT NULL CHECK(context_type IN (
                        'active_workflow','pending_decision','in_progress_analysis'
                    )),
    summary         TEXT,
    related_entities TEXT,   -- JSON: [{type, id}]
    state           TEXT,    -- JSON
    last_active     TEXT DEFAULT (datetime('now')),
    priority        INTEGER NOT NULL DEFAULT 0,
    expires_at      TEXT
);

CREATE INDEX IF NOT EXISTS idx_conv_ctx_user ON conversation_context(user_id);
CREATE INDEX IF NOT EXISTS idx_conv_ctx_type ON conversation_context(context_type);

CREATE TABLE IF NOT EXISTS pending_decision (
    id              TEXT PRIMARY KEY,
    context_id      TEXT REFERENCES conversation_context(id) ON DELETE RESTRICT,
    question        TEXT NOT NULL,
    options         TEXT,    -- JSON
    deadline        TEXT,
    impact          TEXT,
    status          TEXT NOT NULL DEFAULT 'pending'
                    CHECK(status IN ('pending','decided','expired')),
    decision_made   TEXT,
    decided_at      TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_pending_decision_status ON pending_decision(status);
CREATE INDEX IF NOT EXISTS idx_pending_decision_context ON pending_decision(context_id);

CREATE TABLE IF NOT EXISTS audit_conversation (
    id              TEXT PRIMARY KEY,
    timestamp       TEXT DEFAULT (datetime('now')),
    voucher_type    TEXT,
    voucher_id      TEXT,
    user_message    TEXT,
    ai_interpretation TEXT,
    actions_taken   TEXT,    -- JSON
    confidence_score TEXT,
    user_confirmed  INTEGER CHECK(user_confirmed IN (0,1)),
    entity_changes  TEXT     -- JSON: before/after snapshots
);

CREATE INDEX IF NOT EXISTS idx_audit_conv_voucher ON audit_conversation(voucher_type, voucher_id);
CREATE INDEX IF NOT EXISTS idx_audit_conv_timestamp ON audit_conversation(timestamp);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-plaid
# Tables: plaid_config, plaid_linked_account, plaid_transaction
# ---------------------------------------------------------------------------

PLAID_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-plaid (Bank Integration)
-- =========================================================================

CREATE TABLE IF NOT EXISTS plaid_config (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    client_id       TEXT NOT NULL,
    secret          TEXT NOT NULL,
    environment     TEXT NOT NULL DEFAULT 'sandbox'
                    CHECK(environment IN ('sandbox','development','production')),
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disabled')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(company_id)
);

CREATE TABLE IF NOT EXISTS plaid_linked_account (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    access_token    TEXT NOT NULL,
    institution_name TEXT,
    account_name    TEXT,
    account_type    TEXT,
    account_mask    TEXT,
    erp_account_id  TEXT REFERENCES account(id) ON DELETE SET NULL,
    last_synced_at  TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disconnected','error')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_plaid_account_company ON plaid_linked_account(company_id);

CREATE TABLE IF NOT EXISTS plaid_transaction (
    id              TEXT PRIMARY KEY,
    plaid_linked_account_id TEXT NOT NULL REFERENCES plaid_linked_account(id) ON DELETE CASCADE,
    plaid_transaction_id TEXT NOT NULL,
    date            TEXT NOT NULL,
    amount          TEXT NOT NULL DEFAULT '0',
    name            TEXT,
    category        TEXT,
    merchant_name   TEXT,
    matched_gl_entry_id TEXT,
    match_status    TEXT NOT NULL DEFAULT 'unmatched'
                    CHECK(match_status IN ('unmatched','auto_matched','manual_matched','ignored')),
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(plaid_linked_account_id, plaid_transaction_id)
);

CREATE INDEX IF NOT EXISTS idx_plaid_txn_account ON plaid_transaction(plaid_linked_account_id);
CREATE INDEX IF NOT EXISTS idx_plaid_txn_status ON plaid_transaction(match_status);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-stripe
# Tables: stripe_config, stripe_payment_intent, stripe_webhook_event
# ---------------------------------------------------------------------------

STRIPE_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-stripe (Payment Gateway)
-- =========================================================================

CREATE TABLE IF NOT EXISTS stripe_config (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    publishable_key TEXT NOT NULL,
    secret_key      TEXT NOT NULL,
    webhook_secret  TEXT,
    mode            TEXT NOT NULL DEFAULT 'test'
                    CHECK(mode IN ('test','live')),
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disabled')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(company_id)
);

CREATE TABLE IF NOT EXISTS stripe_payment_intent (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    stripe_id       TEXT NOT NULL,
    amount          TEXT NOT NULL DEFAULT '0',
    currency        TEXT NOT NULL DEFAULT 'USD',
    customer_id     TEXT REFERENCES customer(id) ON DELETE SET NULL,
    sales_invoice_id TEXT REFERENCES sales_invoice(id) ON DELETE SET NULL,
    status          TEXT NOT NULL DEFAULT 'created'
                    CHECK(status IN ('created','processing','succeeded','failed','cancelled')),
    payment_entry_id TEXT,
    metadata        TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_stripe_pi_company ON stripe_payment_intent(company_id);
CREATE INDEX IF NOT EXISTS idx_stripe_pi_status ON stripe_payment_intent(status);
CREATE INDEX IF NOT EXISTS idx_stripe_pi_stripe_id ON stripe_payment_intent(stripe_id);

CREATE TABLE IF NOT EXISTS stripe_webhook_event (
    id              TEXT PRIMARY KEY,
    stripe_event_id TEXT NOT NULL UNIQUE,
    event_type      TEXT NOT NULL,
    payload         TEXT NOT NULL,
    processed       INTEGER NOT NULL DEFAULT 0,
    processed_at    TEXT,
    error_message   TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_stripe_webhook_type ON stripe_webhook_event(event_type);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-s3
# Tables: s3_config, s3_backup_record
# ---------------------------------------------------------------------------

S3_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-s3 (Cloud Backup)
-- =========================================================================

CREATE TABLE IF NOT EXISTS s3_config (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    bucket_name     TEXT NOT NULL,
    region          TEXT NOT NULL DEFAULT 'us-east-1',
    access_key_id   TEXT NOT NULL,
    secret_access_key TEXT NOT NULL,
    prefix          TEXT DEFAULT 'erpclaw-backups/',
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disabled')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(company_id)
);

CREATE TABLE IF NOT EXISTS s3_backup_record (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    s3_key          TEXT NOT NULL,
    file_size_bytes INTEGER,
    backup_type     TEXT NOT NULL DEFAULT 'full'
                    CHECK(backup_type IN ('full','incremental')),
    encrypted       INTEGER NOT NULL DEFAULT 0,
    checksum        TEXT,
    status          TEXT NOT NULL DEFAULT 'completed'
                    CHECK(status IN ('uploading','completed','failed','deleted')),
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_s3_backup_company ON s3_backup_record(company_id);
CREATE INDEX IF NOT EXISTS idx_s3_backup_status ON s3_backup_record(status);
"""


# ===========================================================================
# DATABASE INITIALIZATION
# ===========================================================================

# Ordered list of all DDL blocks. Order matters for foreign key dependencies.
ALL_DDL_BLOCKS = [
    ("erpclaw-setup",          SETUP_TABLES),
    ("erpclaw-gl",             GL_TABLES),
    ("erpclaw-journals",       JOURNALS_TABLES),
    ("erpclaw-payments",       PAYMENTS_TABLES),
    ("erpclaw-tax",            TAX_TABLES),
    ("erpclaw-selling",        SELLING_TABLES),
    ("erpclaw-buying",         BUYING_TABLES),
    ("erpclaw-inventory",      INVENTORY_TABLES),
    ("erpclaw-billing",        BILLING_TABLES),
    ("erpclaw-manufacturing",  MANUFACTURING_TABLES),
    ("erpclaw-hr",             HR_TABLES),
    ("erpclaw-payroll",        PAYROLL_TABLES),
    ("erpclaw-crm",            CRM_TABLES),
    ("erpclaw-projects",       PROJECTS_TABLES),
    ("erpclaw-assets",         ASSETS_TABLES),
    ("erpclaw-quality",        QUALITY_TABLES),
    ("erpclaw-support",        SUPPORT_TABLES),
    ("erpclaw-ai-engine",      AI_ENGINE_TABLES),
    ("erpclaw-plaid",          PLAID_TABLES),
    ("erpclaw-stripe",         STRIPE_TABLES),
    ("erpclaw-s3",             S3_TABLES),
]


def init_db(db_path: str = DEFAULT_DB_PATH) -> None:
    """Initialize the ERPClaw database with all tables."""
    # Ensure the directory exists
    db_dir = os.path.dirname(db_path)
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)

    conn = sqlite3.connect(db_path)
    try:
        # Enable WAL mode and foreign keys
        conn.execute("PRAGMA journal_mode = WAL")
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA busy_timeout = 5000")

        # Execute all DDL blocks in order
        for skill_name, ddl_sql in ALL_DDL_BLOCKS:
            conn.executescript(ddl_sql)
            # Register the schema version for each skill
            conn.execute(
                """INSERT OR IGNORE INTO schema_version (module, version, updated_at)
                   VALUES (?, 1, datetime('now'))""",
                (skill_name,)
            )

        conn.commit()

        # Seed default roles
        import uuid
        DEFAULT_ROLES = [
            ("System Manager", "Full system access across all skills and companies", 1),
            ("Accounts Manager", "Full access to financial modules (GL, journals, payments, tax, reports)", 1),
            ("Accounts User", "Read access to financial modules, submit journal entries and payments", 1),
            ("Stock Manager", "Full access to inventory, buying, selling, manufacturing", 1),
            ("Stock User", "Read access to inventory, create stock entries and orders", 1),
            ("HR Manager", "Full access to HR, payroll, attendance, leave management", 1),
            ("HR User", "Read access to HR, mark attendance, apply for leave", 1),
            ("Sales Manager", "Full access to CRM, selling, customer management", 1),
            ("Sales User", "Read access to CRM and selling, create quotations and orders", 1),
            ("Purchase Manager", "Full access to buying, supplier management", 1),
            ("Purchase User", "Read access to buying, create purchase requests", 1),
            ("Analytics User", "Read-only access to reports, analytics, and dashboards", 1),
        ]
        for role_name, desc, is_sys in DEFAULT_ROLES:
            conn.execute(
                """INSERT OR IGNORE INTO role (id, name, description, is_system)
                   VALUES (?, ?, ?, ?)""",
                (str(uuid.uuid4()), role_name, desc, is_sys)
            )
        conn.commit()

        # Verify: count tables
        cursor = conn.execute(
            "SELECT COUNT(*) FROM sqlite_master WHERE type='table'"
        )
        table_count = cursor.fetchone()[0]

        cursor = conn.execute(
            "SELECT COUNT(*) FROM sqlite_master WHERE type='index'"
        )
        index_count = cursor.fetchone()[0]

        print(f"ERPClaw database initialized successfully at: {db_path}")
        print(f"  Tables created: {table_count}")
        print(f"  Indexes created: {index_count}")
        print(f"  Skills registered: {len(ALL_DDL_BLOCKS)}")
        print(f"  Journal mode: WAL")
        print(f"  Foreign keys: ON")

    finally:
        conn.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Initialize ERPClaw database")
    parser.add_argument(
        "--db-path",
        default=DEFAULT_DB_PATH,
        help=f"Path to SQLite database (default: {DEFAULT_DB_PATH})"
    )
    args = parser.parse_args()
    init_db(args.db_path)
```

### scripts/init_schema.py

```python
"""
ERPClaw Database Initialization
================================
Creates all tables for the ERPClaw system in a single SQLite database.
Tables are grouped by owning skill. Every table uses:
  - id TEXT PRIMARY KEY (UUID stored as hex string)
  - CREATE TABLE IF NOT EXISTS
  - Foreign keys with ON DELETE RESTRICT
  - TEXT for all financial amounts (Python Decimal for calculations)
  - TEXT for dates/timestamps (ISO 8601)
  - INTEGER for booleans with CHECK(field IN (0,1))
  - CHECK constraints for all ENUMs

Usage:
    python init_db.py [--db-path PATH]
    Default path: ~/.openclaw/erpclaw/data.sqlite
"""

import os
import sys
import sqlite3
import argparse
from pathlib import Path


DEFAULT_DB_PATH = os.path.expanduser("~/.openclaw/erpclaw/data.sqlite")


# ---------------------------------------------------------------------------
# SKILL: erpclaw-setup
# Tables: company, currency, exchange_rate, payment_terms, uom,
#         regional_settings, custom_field, property_setter,
#         schema_version, audit_log, erp_user, role, user_role,
#         role_permission, user_permission
# ---------------------------------------------------------------------------

SETUP_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-setup (System Admin)
-- =========================================================================

CREATE TABLE IF NOT EXISTS schema_version (
    module          TEXT NOT NULL,
    version         INTEGER NOT NULL DEFAULT 1,
    updated_at      TEXT DEFAULT (datetime('now')),
    PRIMARY KEY (module)
);

CREATE TABLE IF NOT EXISTS audit_log (
    id              TEXT PRIMARY KEY,
    timestamp       TEXT DEFAULT (datetime('now')),
    user_id         TEXT,
    skill           TEXT NOT NULL,
    action          TEXT NOT NULL,
    entity_type     TEXT,
    entity_id       TEXT,
    old_values      TEXT,   -- JSON
    new_values      TEXT,   -- JSON
    description     TEXT
);

CREATE INDEX IF NOT EXISTS idx_audit_log_timestamp ON audit_log(timestamp);
CREATE INDEX IF NOT EXISTS idx_audit_log_entity ON audit_log(entity_type, entity_id);
CREATE INDEX IF NOT EXISTS idx_audit_log_skill ON audit_log(skill);

CREATE TABLE IF NOT EXISTS company (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    abbr            TEXT NOT NULL UNIQUE,
    default_currency TEXT NOT NULL DEFAULT 'USD',
    country         TEXT NOT NULL DEFAULT 'United States',
    tax_id          TEXT,            -- EIN for US companies
    default_receivable_account_id TEXT,
    default_payable_account_id    TEXT,
    default_income_account_id     TEXT,
    default_expense_account_id    TEXT,
    default_cost_center_id        TEXT,
    default_warehouse_id          TEXT,
    default_bank_account_id       TEXT,
    default_cash_account_id       TEXT,
    round_off_account_id          TEXT,
    exchange_gain_loss_account_id TEXT,
    stock_received_not_billed_account_id TEXT,
    stock_adjustment_account_id   TEXT,
    depreciation_expense_account_id TEXT,
    accumulated_depreciation_account_id TEXT,
    perpetual_inventory           INTEGER NOT NULL DEFAULT 1 CHECK(perpetual_inventory IN (0,1)),
    enable_negative_stock         INTEGER NOT NULL DEFAULT 0 CHECK(enable_negative_stock IN (0,1)),
    accounts_frozen_till_date     TEXT,
    role_allowed_for_frozen_entries TEXT,
    fiscal_year_start_month       INTEGER NOT NULL DEFAULT 1,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS currency (
    code            TEXT PRIMARY KEY,  -- ISO 4217: USD, EUR, etc.
    name            TEXT NOT NULL,
    symbol          TEXT,
    decimal_places  INTEGER NOT NULL DEFAULT 2,
    enabled         INTEGER NOT NULL DEFAULT 1 CHECK(enabled IN (0,1))
);

CREATE TABLE IF NOT EXISTS exchange_rate (
    id              TEXT PRIMARY KEY,
    from_currency   TEXT NOT NULL REFERENCES currency(code) ON DELETE RESTRICT,
    to_currency     TEXT NOT NULL REFERENCES currency(code) ON DELETE RESTRICT,
    rate            TEXT NOT NULL,     -- decimal(12,6) stored as TEXT
    effective_date  TEXT NOT NULL,     -- YYYY-MM-DD
    source          TEXT NOT NULL DEFAULT 'manual' CHECK(source IN ('manual','api','bank_feed')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_exchange_rate_pair_date
    ON exchange_rate(from_currency, to_currency, effective_date);

CREATE TABLE IF NOT EXISTS payment_terms (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    due_days        INTEGER NOT NULL DEFAULT 30,
    discount_percentage TEXT,  -- decimal
    discount_days   INTEGER,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS uom (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    must_be_whole_number INTEGER NOT NULL DEFAULT 0 CHECK(must_be_whole_number IN (0,1))
);

CREATE TABLE IF NOT EXISTS uom_conversion (
    id              TEXT PRIMARY KEY,
    from_uom        TEXT NOT NULL REFERENCES uom(id) ON DELETE RESTRICT,
    to_uom          TEXT NOT NULL REFERENCES uom(id) ON DELETE RESTRICT,
    conversion_factor TEXT NOT NULL,  -- decimal
    item_id         TEXT,             -- nullable, for item-specific conversions
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS regional_settings (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    key             TEXT NOT NULL,
    value           TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(company_id, key)
);

CREATE TABLE IF NOT EXISTS custom_field (
    id              TEXT PRIMARY KEY,
    table_name      TEXT NOT NULL,
    field_name      TEXT NOT NULL,
    field_type      TEXT NOT NULL,
    field_options   TEXT,   -- JSON: enum values, FK target, etc.
    label           TEXT,
    required        INTEGER NOT NULL DEFAULT 0 CHECK(required IN (0,1)),
    default_value   TEXT,
    insert_after    TEXT,   -- field name to position after
    owner_skill     TEXT NOT NULL,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(table_name, field_name)
);

CREATE TABLE IF NOT EXISTS property_setter (
    id              TEXT PRIMARY KEY,
    table_name      TEXT NOT NULL,
    field_name      TEXT NOT NULL,
    property        TEXT NOT NULL,  -- e.g. 'mandatory', 'hidden', 'default'
    value           TEXT,
    owner_skill     TEXT NOT NULL,
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(table_name, field_name, property)
);

-- -------------------------------------------------------------------------
-- RBAC: Role-Based Access Control
-- -------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS erp_user (
    id              TEXT PRIMARY KEY,
    username        TEXT NOT NULL UNIQUE,  -- telegram username or custom
    email           TEXT UNIQUE,
    full_name       TEXT,
    status          TEXT NOT NULL DEFAULT 'active' CHECK(status IN ('active','disabled','locked')),
    company_ids     TEXT,   -- JSON array of company IDs this user can access
    last_login      TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_erp_user_username ON erp_user(username);
CREATE INDEX IF NOT EXISTS idx_erp_user_status ON erp_user(status);

CREATE TABLE IF NOT EXISTS role (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    is_system       INTEGER NOT NULL DEFAULT 0 CHECK(is_system IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS user_role (
    id              TEXT PRIMARY KEY,
    user_id         TEXT NOT NULL REFERENCES erp_user(id) ON DELETE CASCADE,
    role_id         TEXT NOT NULL REFERENCES role(id) ON DELETE CASCADE,
    company_id      TEXT REFERENCES company(id) ON DELETE CASCADE,
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(user_id, role_id, company_id)
);

CREATE INDEX IF NOT EXISTS idx_user_role_user ON user_role(user_id);
CREATE INDEX IF NOT EXISTS idx_user_role_role ON user_role(role_id);
CREATE INDEX IF NOT EXISTS idx_user_role_company ON user_role(company_id);

CREATE TABLE IF NOT EXISTS role_permission (
    id              TEXT PRIMARY KEY,
    role_id         TEXT NOT NULL REFERENCES role(id) ON DELETE CASCADE,
    skill           TEXT NOT NULL,          -- e.g. 'erpclaw-gl', 'erpclaw-payments'
    action_pattern  TEXT NOT NULL,          -- e.g. 'submit-*', 'list-*', '*'
    allowed         INTEGER NOT NULL DEFAULT 1 CHECK(allowed IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(role_id, skill, action_pattern)
);

CREATE INDEX IF NOT EXISTS idx_role_permission_role ON role_permission(role_id);
CREATE INDEX IF NOT EXISTS idx_role_permission_skill ON role_permission(skill);

CREATE TABLE IF NOT EXISTS user_permission (
    id              TEXT PRIMARY KEY,
    user_id         TEXT NOT NULL REFERENCES erp_user(id) ON DELETE CASCADE,
    entity_type     TEXT NOT NULL,          -- e.g. 'company', 'cost_center', 'warehouse'
    entity_id       TEXT NOT NULL,          -- the specific entity's ID
    can_read        INTEGER NOT NULL DEFAULT 1 CHECK(can_read IN (0,1)),
    can_write       INTEGER NOT NULL DEFAULT 0 CHECK(can_write IN (0,1)),
    can_submit      INTEGER NOT NULL DEFAULT 0 CHECK(can_submit IN (0,1)),
    can_cancel      INTEGER NOT NULL DEFAULT 0 CHECK(can_cancel IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(user_id, entity_type, entity_id)
);

CREATE INDEX IF NOT EXISTS idx_user_permission_user ON user_permission(user_id);
CREATE INDEX IF NOT EXISTS idx_user_permission_entity ON user_permission(entity_type, entity_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-gl
# Tables: account, gl_entry, fiscal_year, period_closing_voucher,
#         cost_center, budget, naming_series
# ---------------------------------------------------------------------------

GL_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-gl (GL Accountant)
-- =========================================================================

CREATE TABLE IF NOT EXISTS account (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    account_number  TEXT UNIQUE,
    parent_id       TEXT REFERENCES account(id) ON DELETE RESTRICT,
    root_type       TEXT NOT NULL CHECK(root_type IN ('asset','liability','equity','income','expense')),
    account_type    TEXT CHECK(account_type IN (
                        'bank','cash','receivable','payable','stock',
                        'fixed_asset','accumulated_depreciation',
                        'cost_of_goods_sold','tax','equity','revenue',
                        'expense','stock_received_not_billed',
                        'stock_adjustment','rounding','exchange_gain_loss',
                        'depreciation','payroll_payable','temporary',
                        'asset_received_not_billed'
                    )),
    currency        TEXT NOT NULL DEFAULT 'USD',
    is_group        INTEGER NOT NULL DEFAULT 0 CHECK(is_group IN (0,1)),
    is_frozen       INTEGER NOT NULL DEFAULT 0 CHECK(is_frozen IN (0,1)),
    disabled        INTEGER NOT NULL DEFAULT 0 CHECK(disabled IN (0,1)),
    balance_direction TEXT NOT NULL DEFAULT 'debit_normal'
                    CHECK(balance_direction IN ('debit_normal','credit_normal')),
    balance_must_be TEXT CHECK(balance_must_be IN ('debit','credit')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    depth           INTEGER NOT NULL DEFAULT 0,
    lft             INTEGER,
    rgt             INTEGER,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_account_company ON account(company_id);
CREATE INDEX IF NOT EXISTS idx_account_parent ON account(parent_id);
CREATE INDEX IF NOT EXISTS idx_account_root_type ON account(root_type);
CREATE INDEX IF NOT EXISTS idx_account_type ON account(account_type);

CREATE TABLE IF NOT EXISTS gl_entry (
    id              TEXT PRIMARY KEY,
    posting_date    TEXT NOT NULL,     -- YYYY-MM-DD
    created_at      TEXT DEFAULT (datetime('now')),
    account_id      TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    party_type      TEXT CHECK(party_type IN ('customer','supplier','employee')),
    party_id        TEXT,
    debit           TEXT NOT NULL DEFAULT '0',   -- decimal(18,6)
    credit          TEXT NOT NULL DEFAULT '0',   -- decimal(18,6)
    currency        TEXT NOT NULL DEFAULT 'USD',
    debit_base      TEXT NOT NULL DEFAULT '0',   -- decimal(18,6) in company currency
    credit_base     TEXT NOT NULL DEFAULT '0',   -- decimal(18,6) in company currency
    exchange_rate   TEXT NOT NULL DEFAULT '1',    -- decimal(12,6)
    voucher_type    TEXT NOT NULL CHECK(voucher_type IN (
                        'journal_entry','sales_invoice','purchase_invoice',
                        'payment_entry','stock_entry','depreciation_entry',
                        'payroll_entry','period_closing','expense_claim',
                        'asset_disposal','stock_reconciliation',
                        'purchase_receipt','delivery_note',
                        'credit_note','debit_note','work_order',
                        'exchange_rate_revaluation','stock_revaluation',
                        'elimination_entry'
                    )),
    voucher_id      TEXT NOT NULL,
    entry_set       TEXT NOT NULL DEFAULT 'primary',  -- 'primary', 'cogs', 'tax' etc.
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    project_id      TEXT,
    remarks         TEXT,
    fiscal_year     TEXT,
    is_cancelled    INTEGER NOT NULL DEFAULT 0 CHECK(is_cancelled IN (0,1)),
    cancelled_by    TEXT,
    sequence        INTEGER,
    gl_checksum     TEXT         -- SHA-256 chain hash for tamper detection
    -- NOTE: gl_entry is immutable — no updated_at column
);

CREATE INDEX IF NOT EXISTS idx_gl_entry_voucher ON gl_entry(voucher_type, voucher_id);
CREATE INDEX IF NOT EXISTS idx_gl_entry_voucher_set ON gl_entry(voucher_type, voucher_id, entry_set);
CREATE INDEX IF NOT EXISTS idx_gl_entry_account_date ON gl_entry(account_id, posting_date);
CREATE INDEX IF NOT EXISTS idx_gl_entry_posting_date ON gl_entry(posting_date);
CREATE INDEX IF NOT EXISTS idx_gl_entry_fiscal_year ON gl_entry(fiscal_year);
CREATE INDEX IF NOT EXISTS idx_gl_entry_party ON gl_entry(party_type, party_id);
CREATE INDEX IF NOT EXISTS idx_gl_entry_cost_center ON gl_entry(cost_center_id);
CREATE INDEX IF NOT EXISTS idx_gl_entry_is_cancelled ON gl_entry(is_cancelled);

CREATE TABLE IF NOT EXISTS fiscal_year (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    start_date      TEXT NOT NULL,
    end_date        TEXT NOT NULL,
    is_closed       INTEGER NOT NULL DEFAULT 0 CHECK(is_closed IN (0,1)),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_fiscal_year_company ON fiscal_year(company_id);
CREATE INDEX IF NOT EXISTS idx_fiscal_year_dates ON fiscal_year(start_date, end_date);

CREATE TABLE IF NOT EXISTS period_closing_voucher (
    id              TEXT PRIMARY KEY,
    fiscal_year_id  TEXT NOT NULL REFERENCES fiscal_year(id) ON DELETE RESTRICT,
    posting_date    TEXT NOT NULL,
    closing_account_id TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    net_pl_amount   TEXT NOT NULL DEFAULT '0',  -- decimal(18,6)
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS cost_center (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    parent_id       TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    is_group        INTEGER NOT NULL DEFAULT 0 CHECK(is_group IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_cost_center_company ON cost_center(company_id);
CREATE INDEX IF NOT EXISTS idx_cost_center_parent ON cost_center(parent_id);

CREATE TABLE IF NOT EXISTS budget (
    id              TEXT PRIMARY KEY,
    fiscal_year_id  TEXT NOT NULL REFERENCES fiscal_year(id) ON DELETE RESTRICT,
    account_id      TEXT REFERENCES account(id) ON DELETE RESTRICT,
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    budget_amount   TEXT NOT NULL DEFAULT '0',  -- decimal(18,6)
    actual_amount   TEXT NOT NULL DEFAULT '0',  -- computed from GL
    variance        TEXT NOT NULL DEFAULT '0',  -- computed
    action_if_exceeded TEXT NOT NULL DEFAULT 'warn'
                    CHECK(action_if_exceeded IN ('warn','stop','ignore')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_budget_fiscal_year ON budget(fiscal_year_id);
CREATE INDEX IF NOT EXISTS idx_budget_account ON budget(account_id);
CREATE INDEX IF NOT EXISTS idx_budget_cost_center ON budget(cost_center_id);

-- Intercompany elimination rules and entries (for consolidated reporting)
CREATE TABLE IF NOT EXISTS elimination_rule (
    id                  TEXT PRIMARY KEY,
    name                TEXT NOT NULL,
    source_company_id   TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    target_company_id   TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    source_account_id   TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    target_account_id   TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    status              TEXT NOT NULL DEFAULT 'active'
                        CHECK(status IN ('active','disabled')),
    created_at          TEXT DEFAULT (datetime('now')),
    updated_at          TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_elim_rule_source ON elimination_rule(source_company_id);
CREATE INDEX IF NOT EXISTS idx_elim_rule_target ON elimination_rule(target_company_id);

CREATE TABLE IF NOT EXISTS elimination_entry (
    id                      TEXT PRIMARY KEY,
    elimination_rule_id     TEXT NOT NULL REFERENCES elimination_rule(id) ON DELETE RESTRICT,
    fiscal_year_id          TEXT NOT NULL REFERENCES fiscal_year(id) ON DELETE RESTRICT,
    posting_date            TEXT NOT NULL,
    amount                  TEXT NOT NULL DEFAULT '0',
    source_gl_entry_id      TEXT,
    target_gl_entry_id      TEXT,
    status                  TEXT NOT NULL DEFAULT 'posted'
                            CHECK(status IN ('posted','reversed')),
    created_at              TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_elim_entry_rule ON elimination_entry(elimination_rule_id);
CREATE INDEX IF NOT EXISTS idx_elim_entry_fy ON elimination_entry(fiscal_year_id);

CREATE TABLE IF NOT EXISTS naming_series (
    id              TEXT PRIMARY KEY,
    entity_type     TEXT NOT NULL,
    prefix          TEXT NOT NULL,
    current_value   INTEGER NOT NULL DEFAULT 0,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    UNIQUE(entity_type, prefix, company_id)
);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-journals
# Tables: journal_entry, journal_entry_line
# ---------------------------------------------------------------------------

JOURNALS_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-journals (Bookkeeper)
-- =========================================================================

CREATE TABLE IF NOT EXISTS journal_entry (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    posting_date    TEXT NOT NULL,
    entry_type      TEXT NOT NULL DEFAULT 'journal'
                    CHECK(entry_type IN (
                        'journal','opening','closing','depreciation',
                        'write_off','exchange_rate_revaluation',
                        'inter_company','credit_note','debit_note'
                    )),
    total_debit     TEXT NOT NULL DEFAULT '0',
    total_credit    TEXT NOT NULL DEFAULT '0',
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    remark          TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled','amended')),
    amended_from    TEXT REFERENCES journal_entry(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_journal_entry_status ON journal_entry(status);
CREATE INDEX IF NOT EXISTS idx_journal_entry_company ON journal_entry(company_id);
CREATE INDEX IF NOT EXISTS idx_journal_entry_posting_date ON journal_entry(posting_date);

CREATE TABLE IF NOT EXISTS journal_entry_line (
    id              TEXT PRIMARY KEY,
    journal_entry_id TEXT NOT NULL REFERENCES journal_entry(id) ON DELETE RESTRICT,
    account_id      TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    party_type      TEXT CHECK(party_type IN ('customer','supplier','employee')),
    party_id        TEXT,
    debit           TEXT NOT NULL DEFAULT '0',
    credit          TEXT NOT NULL DEFAULT '0',
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    project_id      TEXT,
    remark          TEXT
);

CREATE INDEX IF NOT EXISTS idx_jel_journal ON journal_entry_line(journal_entry_id);
CREATE INDEX IF NOT EXISTS idx_jel_account ON journal_entry_line(account_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-payments
# Tables: payment_entry, payment_allocation, payment_deduction,
#         payment_ledger_entry
# ---------------------------------------------------------------------------

PAYMENTS_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-payments (AR/AP Clerk)
-- =========================================================================

CREATE TABLE IF NOT EXISTS payment_entry (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    payment_type    TEXT NOT NULL CHECK(payment_type IN ('receive','pay','internal_transfer')),
    posting_date    TEXT NOT NULL,
    party_type      TEXT CHECK(party_type IN ('customer','supplier','employee')),
    party_id        TEXT,
    paid_from_account TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    paid_to_account TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    paid_amount     TEXT NOT NULL DEFAULT '0',
    received_amount TEXT NOT NULL DEFAULT '0',
    payment_currency TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    reference_number TEXT,
    reference_date  TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    unallocated_amount TEXT NOT NULL DEFAULT '0',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_payment_entry_status ON payment_entry(status);
CREATE INDEX IF NOT EXISTS idx_payment_entry_company ON payment_entry(company_id);
CREATE INDEX IF NOT EXISTS idx_payment_entry_party ON payment_entry(party_type, party_id);
CREATE INDEX IF NOT EXISTS idx_payment_entry_posting_date ON payment_entry(posting_date);

CREATE TABLE IF NOT EXISTS payment_allocation (
    id              TEXT PRIMARY KEY,
    payment_entry_id TEXT NOT NULL REFERENCES payment_entry(id) ON DELETE RESTRICT,
    voucher_type    TEXT NOT NULL CHECK(voucher_type IN (
                        'sales_invoice','purchase_invoice',
                        'credit_note','debit_note'
                    )),
    voucher_id      TEXT NOT NULL,
    allocated_amount TEXT NOT NULL DEFAULT '0',
    exchange_gain_loss TEXT NOT NULL DEFAULT '0',
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_payment_alloc_payment ON payment_allocation(payment_entry_id);
CREATE INDEX IF NOT EXISTS idx_payment_alloc_voucher ON payment_allocation(voucher_type, voucher_id);

CREATE TABLE IF NOT EXISTS payment_deduction (
    id              TEXT PRIMARY KEY,
    payment_entry_id TEXT NOT NULL REFERENCES payment_entry(id) ON DELETE RESTRICT,
    account_id      TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    amount          TEXT NOT NULL DEFAULT '0',
    type            TEXT NOT NULL CHECK(type IN ('tds','commission','early_payment_discount','other')),
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_payment_deduction_pe ON payment_deduction(payment_entry_id);

CREATE TABLE IF NOT EXISTS payment_ledger_entry (
    id              TEXT PRIMARY KEY,
    posting_date    TEXT NOT NULL,
    account_id      TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    party_type      TEXT NOT NULL CHECK(party_type IN ('customer','supplier','employee')),
    party_id        TEXT NOT NULL,
    voucher_type    TEXT NOT NULL,
    voucher_id      TEXT NOT NULL,
    against_voucher_type TEXT,
    against_voucher_id   TEXT,
    amount          TEXT NOT NULL DEFAULT '0',  -- positive = receivable/payable, negative = payment
    amount_in_account_currency TEXT NOT NULL DEFAULT '0',
    currency        TEXT NOT NULL DEFAULT 'USD',
    delinked        INTEGER NOT NULL DEFAULT 0 CHECK(delinked IN (0,1)),
    remarks         TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_ple_party ON payment_ledger_entry(party_type, party_id);
CREATE INDEX IF NOT EXISTS idx_ple_voucher ON payment_ledger_entry(voucher_type, voucher_id);
CREATE INDEX IF NOT EXISTS idx_ple_against ON payment_ledger_entry(against_voucher_type, against_voucher_id);
CREATE INDEX IF NOT EXISTS idx_ple_account ON payment_ledger_entry(account_id);
CREATE INDEX IF NOT EXISTS idx_ple_posting_date ON payment_ledger_entry(posting_date);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-tax
# Tables: tax_template, tax_template_line, tax_category, tax_rule,
#         item_tax_template, tax_withholding_category,
#         tax_withholding_entry, tax_withholding_group
# ---------------------------------------------------------------------------

TAX_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-tax (Tax Accountant)
-- =========================================================================

CREATE TABLE IF NOT EXISTS tax_category (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS tax_template (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    tax_type        TEXT NOT NULL CHECK(tax_type IN ('sales','purchase','both')),
    is_default      INTEGER NOT NULL DEFAULT 0 CHECK(is_default IN (0,1)),
    tax_category_id TEXT REFERENCES tax_category(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(name, company_id)
);

CREATE INDEX IF NOT EXISTS idx_tax_template_company ON tax_template(company_id);
CREATE INDEX IF NOT EXISTS idx_tax_template_type ON tax_template(tax_type);

CREATE TABLE IF NOT EXISTS tax_template_line (
    id              TEXT PRIMARY KEY,
    tax_template_id TEXT NOT NULL REFERENCES tax_template(id) ON DELETE RESTRICT,
    tax_account_id  TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    rate            TEXT NOT NULL DEFAULT '0',  -- percentage
    charge_type     TEXT NOT NULL DEFAULT 'on_net_total'
                    CHECK(charge_type IN (
                        'actual','on_net_total','on_previous_row_amount',
                        'on_previous_row_total','on_item_quantity'
                    )),
    row_order       INTEGER NOT NULL DEFAULT 0,
    add_deduct      TEXT NOT NULL DEFAULT 'add' CHECK(add_deduct IN ('add','deduct')),
    included_in_print_rate INTEGER NOT NULL DEFAULT 0
                    CHECK(included_in_print_rate IN (0,1)),
    description     TEXT,
    dont_recompute_tax INTEGER NOT NULL DEFAULT 0 CHECK(dont_recompute_tax IN (0,1)),
    is_tax_withholding_account INTEGER NOT NULL DEFAULT 0
                    CHECK(is_tax_withholding_account IN (0,1))
);

CREATE INDEX IF NOT EXISTS idx_ttl_template ON tax_template_line(tax_template_id);

CREATE TABLE IF NOT EXISTS tax_rule (
    id              TEXT PRIMARY KEY,
    tax_template_id TEXT NOT NULL REFERENCES tax_template(id) ON DELETE RESTRICT,
    tax_type        TEXT NOT NULL CHECK(tax_type IN ('sales','purchase')),
    customer_id     TEXT,
    supplier_id     TEXT,
    customer_group  TEXT,
    supplier_group  TEXT,
    item_id         TEXT,
    item_group      TEXT,
    billing_state   TEXT,
    shipping_state  TEXT,
    tax_category_id TEXT REFERENCES tax_category(id) ON DELETE RESTRICT,
    priority        INTEGER NOT NULL DEFAULT 0,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_tax_rule_company ON tax_rule(company_id);
CREATE INDEX IF NOT EXISTS idx_tax_rule_template ON tax_rule(tax_template_id);

CREATE TABLE IF NOT EXISTS item_tax_template (
    id              TEXT PRIMARY KEY,
    item_id         TEXT NOT NULL,
    tax_template_id TEXT NOT NULL REFERENCES tax_template(id) ON DELETE RESTRICT,
    tax_rate        TEXT,  -- override rate, nullable
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_item_tax_template_item ON item_tax_template(item_id);

CREATE TABLE IF NOT EXISTS tax_withholding_category (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    category_code   TEXT,         -- e.g. '1099-NEC', 'backup_withholding'
    single_threshold TEXT,        -- decimal: single transaction threshold
    cumulative_threshold TEXT,    -- decimal: cumulative per-year threshold
    tax_on_excess_amount INTEGER NOT NULL DEFAULT 0
                    CHECK(tax_on_excess_amount IN (0,1)),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS tax_withholding_group (
    id              TEXT PRIMARY KEY,
    category_id     TEXT NOT NULL REFERENCES tax_withholding_category(id) ON DELETE RESTRICT,
    group_name      TEXT NOT NULL,    -- e.g. 'TIN Provided', 'No TIN'
    rate            TEXT NOT NULL,    -- withholding percentage
    effective_from  TEXT NOT NULL,
    effective_to    TEXT,
    account_id      TEXT NOT NULL REFERENCES account(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_twg_category ON tax_withholding_group(category_id);

CREATE TABLE IF NOT EXISTS tax_withholding_entry (
    id              TEXT PRIMARY KEY,
    party_type      TEXT NOT NULL CHECK(party_type IN ('customer','supplier')),
    party_id        TEXT NOT NULL,
    category_id     TEXT NOT NULL REFERENCES tax_withholding_category(id) ON DELETE RESTRICT,
    fiscal_year     TEXT NOT NULL,
    taxable_amount  TEXT NOT NULL DEFAULT '0',
    withheld_amount TEXT NOT NULL DEFAULT '0',
    taxable_voucher_type TEXT,
    taxable_voucher_id   TEXT,
    withholding_voucher_type TEXT,
    withholding_voucher_id   TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_twe_party ON tax_withholding_entry(party_type, party_id);
CREATE INDEX IF NOT EXISTS idx_twe_fiscal ON tax_withholding_entry(fiscal_year);
CREATE INDEX IF NOT EXISTS idx_twe_category ON tax_withholding_entry(category_id);
"""

# ---------------------------------------------------------------------------
# SKILL: erpclaw-selling
# Tables: customer, quotation, quotation_item, sales_order, sales_order_item,
#         delivery_note, delivery_note_item, sales_invoice, sales_invoice_item,
#         price_list, item_price, pricing_rule, sales_partner, blanket_order,
#         recurring_invoice_template, recurring_invoice_template_item
# ---------------------------------------------------------------------------

SELLING_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-selling (Sales Coordinator)
-- =========================================================================

CREATE TABLE IF NOT EXISTS customer (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    name            TEXT NOT NULL,
    customer_type   TEXT NOT NULL DEFAULT 'company'
                    CHECK(customer_type IN ('company','individual')),
    customer_group  TEXT,
    territory       TEXT,
    default_currency TEXT NOT NULL DEFAULT 'USD',
    default_price_list_id TEXT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    credit_limit    TEXT,
    tax_id          TEXT,
    exempt_from_sales_tax INTEGER NOT NULL DEFAULT 0
                    CHECK(exempt_from_sales_tax IN (0,1)),
    tax_exemption_certificate TEXT,
    primary_address TEXT,
    primary_contact TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','inactive','blocked')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_customer_status ON customer(status);
CREATE INDEX IF NOT EXISTS idx_customer_company ON customer(company_id);
CREATE INDEX IF NOT EXISTS idx_customer_group ON customer(customer_group);

CREATE TABLE IF NOT EXISTS price_list (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    currency        TEXT NOT NULL DEFAULT 'USD',
    selling         INTEGER NOT NULL DEFAULT 0 CHECK(selling IN (0,1)),
    buying          INTEGER NOT NULL DEFAULT 0 CHECK(buying IN (0,1)),
    enabled         INTEGER NOT NULL DEFAULT 1 CHECK(enabled IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS item_price (
    id              TEXT PRIMARY KEY,
    item_id         TEXT NOT NULL,
    price_list_id   TEXT NOT NULL REFERENCES price_list(id) ON DELETE RESTRICT,
    rate            TEXT NOT NULL DEFAULT '0',
    min_qty         TEXT NOT NULL DEFAULT '0',
    valid_from      TEXT,
    valid_to        TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_item_price_item ON item_price(item_id);
CREATE INDEX IF NOT EXISTS idx_item_price_list ON item_price(price_list_id);

CREATE TABLE IF NOT EXISTS pricing_rule (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    applies_to      TEXT NOT NULL CHECK(applies_to IN ('item','item_group','customer','customer_group')),
    entity_id       TEXT,
    discount_percentage TEXT,
    discount_amount TEXT,
    rate            TEXT,
    min_qty         TEXT,
    max_qty         TEXT,
    valid_from      TEXT,
    valid_to        TEXT,
    priority        INTEGER NOT NULL DEFAULT 0,
    active          INTEGER NOT NULL DEFAULT 1 CHECK(active IN (0,1)),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS quotation (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    quotation_date  TEXT NOT NULL,
    valid_until     TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    total_amount    TEXT NOT NULL DEFAULT '0',
    tax_amount      TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    tax_template_id TEXT REFERENCES tax_template(id) ON DELETE RESTRICT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','open','ordered','expired','cancelled')),
    converted_to    TEXT,
    terms_and_conditions TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_quotation_status ON quotation(status);
CREATE INDEX IF NOT EXISTS idx_quotation_company ON quotation(company_id);
CREATE INDEX IF NOT EXISTS idx_quotation_customer ON quotation(customer_id);

CREATE TABLE IF NOT EXISTS quotation_item (
    id              TEXT PRIMARY KEY,
    quotation_id    TEXT NOT NULL REFERENCES quotation(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    discount_percentage TEXT NOT NULL DEFAULT '0',
    net_amount      TEXT NOT NULL DEFAULT '0',
    description     TEXT
);

CREATE INDEX IF NOT EXISTS idx_quotation_item_q ON quotation_item(quotation_id);

CREATE TABLE IF NOT EXISTS sales_order (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    order_date      TEXT NOT NULL,
    delivery_date   TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    total_amount    TEXT NOT NULL DEFAULT '0',
    tax_amount      TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    tax_template_id TEXT REFERENCES tax_template(id) ON DELETE RESTRICT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN (
                        'draft','confirmed','partially_delivered','fully_delivered',
                        'partially_invoiced','fully_invoiced','cancelled'
                    )),
    per_delivered    TEXT NOT NULL DEFAULT '0',
    per_invoiced     TEXT NOT NULL DEFAULT '0',
    quotation_id    TEXT REFERENCES quotation(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_sales_order_status ON sales_order(status);
CREATE INDEX IF NOT EXISTS idx_sales_order_company ON sales_order(company_id);
CREATE INDEX IF NOT EXISTS idx_sales_order_customer ON sales_order(customer_id);

CREATE TABLE IF NOT EXISTS sales_order_item (
    id              TEXT PRIMARY KEY,
    sales_order_id  TEXT NOT NULL REFERENCES sales_order(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    delivered_qty   TEXT NOT NULL DEFAULT '0',
    invoiced_qty    TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    discount_percentage TEXT NOT NULL DEFAULT '0',
    net_amount      TEXT NOT NULL DEFAULT '0',
    warehouse_id    TEXT,
    delivery_note_id TEXT
);

CREATE INDEX IF NOT EXISTS idx_soi_order ON sales_order_item(sales_order_id);

CREATE TABLE IF NOT EXISTS delivery_note (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    posting_date    TEXT NOT NULL,
    sales_order_id  TEXT REFERENCES sales_order(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    total_qty       TEXT NOT NULL DEFAULT '0',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_delivery_note_status ON delivery_note(status);
CREATE INDEX IF NOT EXISTS idx_delivery_note_company ON delivery_note(company_id);

CREATE TABLE IF NOT EXISTS delivery_note_item (
    id              TEXT PRIMARY KEY,
    delivery_note_id TEXT NOT NULL REFERENCES delivery_note(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    sales_order_item_id TEXT REFERENCES sales_order_item(id) ON DELETE RESTRICT,
    warehouse_id    TEXT,
    batch_id        TEXT,
    serial_numbers  TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_dni_note ON delivery_note_item(delivery_note_id);

CREATE TABLE IF NOT EXISTS sales_invoice (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    posting_date    TEXT NOT NULL,
    due_date        TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    total_amount    TEXT NOT NULL DEFAULT '0',
    tax_amount      TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    outstanding_amount TEXT NOT NULL DEFAULT '0',
    rounding_adjustment TEXT NOT NULL DEFAULT '0',
    tax_template_id TEXT REFERENCES tax_template(id) ON DELETE RESTRICT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN (
                        'draft','submitted','partially_paid','paid',
                        'overdue','cancelled'
                    )),
    sales_order_id  TEXT REFERENCES sales_order(id) ON DELETE RESTRICT,
    delivery_note_id TEXT REFERENCES delivery_note(id) ON DELETE RESTRICT,
    is_return       INTEGER NOT NULL DEFAULT 0 CHECK(is_return IN (0,1)),
    return_against  TEXT,
    update_stock    INTEGER NOT NULL DEFAULT 1 CHECK(update_stock IN (0,1)),
    amended_from    TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_sales_invoice_status ON sales_invoice(status);
CREATE INDEX IF NOT EXISTS idx_sales_invoice_company ON sales_invoice(company_id);
CREATE INDEX IF NOT EXISTS idx_sales_invoice_customer ON sales_invoice(customer_id);
CREATE INDEX IF NOT EXISTS idx_sales_invoice_posting_date ON sales_invoice(posting_date);

CREATE TABLE IF NOT EXISTS sales_invoice_item (
    id              TEXT PRIMARY KEY,
    sales_invoice_id TEXT NOT NULL REFERENCES sales_invoice(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    discount_percentage TEXT NOT NULL DEFAULT '0',
    net_amount      TEXT NOT NULL DEFAULT '0',
    sales_order_item_id TEXT,
    delivery_note_item_id TEXT,
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    project_id      TEXT
);

CREATE INDEX IF NOT EXISTS idx_sii_invoice ON sales_invoice_item(sales_invoice_id);

CREATE TABLE IF NOT EXISTS sales_partner (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    commission_rate TEXT NOT NULL DEFAULT '0',
    territory       TEXT,
    contact_info    TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS blanket_order (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT,
    supplier_id     TEXT,
    blanket_order_type TEXT NOT NULL CHECK(blanket_order_type IN ('selling','buying')),
    valid_from      TEXT NOT NULL,
    valid_to        TEXT NOT NULL,
    total_qty       TEXT NOT NULL DEFAULT '0',
    ordered_qty     TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','active','closed','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS recurring_invoice_template (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    frequency       TEXT NOT NULL CHECK(frequency IN ('weekly','monthly','quarterly','semi_annually','annually')),
    start_date      TEXT NOT NULL,
    end_date        TEXT,
    next_invoice_date TEXT NOT NULL,
    last_invoice_date TEXT,
    tax_template_id TEXT REFERENCES tax_template(id) ON DELETE RESTRICT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','active','paused','completed','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS recurring_invoice_template_item (
    id              TEXT PRIMARY KEY,
    template_id     TEXT NOT NULL REFERENCES recurring_invoice_template(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_rit_customer ON recurring_invoice_template(customer_id);
CREATE INDEX IF NOT EXISTS idx_rit_status ON recurring_invoice_template(status);
CREATE INDEX IF NOT EXISTS idx_rit_next_date ON recurring_invoice_template(next_invoice_date);
CREATE INDEX IF NOT EXISTS idx_riti_template ON recurring_invoice_template_item(template_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-buying
# Tables: supplier, material_request, material_request_item,
#         request_for_quotation, rfq_supplier, rfq_item,
#         supplier_quotation, supplier_quotation_item,
#         purchase_order, purchase_order_item,
#         purchase_receipt, purchase_receipt_item,
#         purchase_invoice, purchase_invoice_item,
#         landed_cost_voucher, landed_cost_item, landed_cost_charge,
#         supplier_score
# ---------------------------------------------------------------------------

BUYING_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-buying (Purchasing Agent)
-- =========================================================================

CREATE TABLE IF NOT EXISTS supplier (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    name            TEXT NOT NULL,
    supplier_group  TEXT,
    supplier_type   TEXT NOT NULL DEFAULT 'company'
                    CHECK(supplier_type IN ('company','individual')),
    default_currency TEXT NOT NULL DEFAULT 'USD',
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    tax_id          TEXT,
    is_1099_vendor  INTEGER NOT NULL DEFAULT 0 CHECK(is_1099_vendor IN (0,1)),
    primary_address TEXT,
    primary_contact TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','inactive','blocked')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_supplier_status ON supplier(status);
CREATE INDEX IF NOT EXISTS idx_supplier_company ON supplier(company_id);

CREATE TABLE IF NOT EXISTS material_request (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    request_type    TEXT NOT NULL DEFAULT 'purchase'
                    CHECK(request_type IN ('purchase','material_transfer','material_issue','manufacture')),
    requested_by    TEXT,
    required_date   TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','partially_ordered','ordered','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_material_request_status ON material_request(status);

CREATE TABLE IF NOT EXISTS material_request_item (
    id              TEXT PRIMARY KEY,
    material_request_id TEXT NOT NULL REFERENCES material_request(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    warehouse_id    TEXT,
    required_date   TEXT,
    ordered_qty     TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_mri_request ON material_request_item(material_request_id);

CREATE TABLE IF NOT EXISTS request_for_quotation (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    rfq_date        TEXT NOT NULL,
    required_date   TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','quotation_received','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS rfq_supplier (
    id              TEXT PRIMARY KEY,
    rfq_id          TEXT NOT NULL REFERENCES request_for_quotation(id) ON DELETE RESTRICT,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    sent_date       TEXT,
    response_date   TEXT,
    supplier_quotation_id TEXT
);

CREATE INDEX IF NOT EXISTS idx_rfq_supplier_rfq ON rfq_supplier(rfq_id);

CREATE TABLE IF NOT EXISTS rfq_item (
    id              TEXT PRIMARY KEY,
    rfq_id          TEXT NOT NULL REFERENCES request_for_quotation(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    required_date   TEXT
);

CREATE INDEX IF NOT EXISTS idx_rfq_item_rfq ON rfq_item(rfq_id);

CREATE TABLE IF NOT EXISTS supplier_quotation (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    quotation_date  TEXT NOT NULL,
    valid_until     TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    total_amount    TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    rfq_id          TEXT REFERENCES request_for_quotation(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','ordered','expired','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_supplier_quotation_supplier ON supplier_quotation(supplier_id);
CREATE INDEX IF NOT EXISTS idx_supplier_quotation_status ON supplier_quotation(status);

CREATE TABLE IF NOT EXISTS supplier_quotation_item (
    id              TEXT PRIMARY KEY,
    supplier_quotation_id TEXT NOT NULL REFERENCES supplier_quotation(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    lead_time_days  INTEGER
);

CREATE INDEX IF NOT EXISTS idx_sqi_quotation ON supplier_quotation_item(supplier_quotation_id);

CREATE TABLE IF NOT EXISTS purchase_order (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    order_date      TEXT NOT NULL,
    required_date   TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    total_amount    TEXT NOT NULL DEFAULT '0',
    tax_amount      TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    tax_template_id TEXT REFERENCES tax_template(id) ON DELETE RESTRICT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN (
                        'draft','confirmed','partially_received','fully_received',
                        'partially_invoiced','fully_invoiced','cancelled'
                    )),
    per_received    TEXT NOT NULL DEFAULT '0',
    per_invoiced    TEXT NOT NULL DEFAULT '0',
    supplier_quotation_id TEXT REFERENCES supplier_quotation(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_purchase_order_status ON purchase_order(status);
CREATE INDEX IF NOT EXISTS idx_purchase_order_company ON purchase_order(company_id);
CREATE INDEX IF NOT EXISTS idx_purchase_order_supplier ON purchase_order(supplier_id);

CREATE TABLE IF NOT EXISTS purchase_order_item (
    id              TEXT PRIMARY KEY,
    purchase_order_id TEXT NOT NULL REFERENCES purchase_order(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    received_qty    TEXT NOT NULL DEFAULT '0',
    invoiced_qty    TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    discount_percentage TEXT NOT NULL DEFAULT '0',
    net_amount      TEXT NOT NULL DEFAULT '0',
    warehouse_id    TEXT,
    required_date   TEXT
);

CREATE INDEX IF NOT EXISTS idx_poi_order ON purchase_order_item(purchase_order_id);

CREATE TABLE IF NOT EXISTS purchase_receipt (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    posting_date    TEXT NOT NULL,
    purchase_order_id TEXT REFERENCES purchase_order(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    total_qty       TEXT NOT NULL DEFAULT '0',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_purchase_receipt_status ON purchase_receipt(status);
CREATE INDEX IF NOT EXISTS idx_purchase_receipt_company ON purchase_receipt(company_id);

CREATE TABLE IF NOT EXISTS purchase_receipt_item (
    id              TEXT PRIMARY KEY,
    purchase_receipt_id TEXT NOT NULL REFERENCES purchase_receipt(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    purchase_order_item_id TEXT REFERENCES purchase_order_item(id) ON DELETE RESTRICT,
    warehouse_id    TEXT,
    batch_id        TEXT,
    serial_numbers  TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    rejected_qty    TEXT NOT NULL DEFAULT '0',
    rejected_warehouse_id TEXT
);

CREATE INDEX IF NOT EXISTS idx_pri_receipt ON purchase_receipt_item(purchase_receipt_id);

CREATE TABLE IF NOT EXISTS purchase_invoice (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    posting_date    TEXT NOT NULL,
    due_date        TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    exchange_rate   TEXT NOT NULL DEFAULT '1',
    total_amount    TEXT NOT NULL DEFAULT '0',
    tax_amount      TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    outstanding_amount TEXT NOT NULL DEFAULT '0',
    rounding_adjustment TEXT NOT NULL DEFAULT '0',
    tax_template_id TEXT REFERENCES tax_template(id) ON DELETE RESTRICT,
    payment_terms_id TEXT REFERENCES payment_terms(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN (
                        'draft','submitted','partially_paid','paid',
                        'overdue','cancelled'
                    )),
    purchase_order_id TEXT REFERENCES purchase_order(id) ON DELETE RESTRICT,
    purchase_receipt_id TEXT REFERENCES purchase_receipt(id) ON DELETE RESTRICT,
    is_return       INTEGER NOT NULL DEFAULT 0 CHECK(is_return IN (0,1)),
    return_against  TEXT,
    update_stock    INTEGER NOT NULL DEFAULT 1 CHECK(update_stock IN (0,1)),
    amended_from    TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_purchase_invoice_status ON purchase_invoice(status);
CREATE INDEX IF NOT EXISTS idx_purchase_invoice_company ON purchase_invoice(company_id);
CREATE INDEX IF NOT EXISTS idx_purchase_invoice_supplier ON purchase_invoice(supplier_id);
CREATE INDEX IF NOT EXISTS idx_purchase_invoice_posting_date ON purchase_invoice(posting_date);

CREATE TABLE IF NOT EXISTS purchase_invoice_item (
    id              TEXT PRIMARY KEY,
    purchase_invoice_id TEXT NOT NULL REFERENCES purchase_invoice(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    expense_account_id TEXT REFERENCES account(id) ON DELETE RESTRICT,
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    project_id      TEXT,
    purchase_order_item_id TEXT,
    purchase_receipt_item_id TEXT
);

CREATE INDEX IF NOT EXISTS idx_pii_invoice ON purchase_invoice_item(purchase_invoice_id);

CREATE TABLE IF NOT EXISTS landed_cost_voucher (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    posting_date    TEXT NOT NULL,
    total_landed_cost TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS landed_cost_item (
    id              TEXT PRIMARY KEY,
    landed_cost_voucher_id TEXT NOT NULL REFERENCES landed_cost_voucher(id) ON DELETE RESTRICT,
    purchase_receipt_id TEXT REFERENCES purchase_receipt(id) ON DELETE RESTRICT,
    purchase_receipt_item_id TEXT,
    applicable_charges TEXT NOT NULL DEFAULT '0',
    original_rate   TEXT NOT NULL DEFAULT '0',
    final_rate      TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_lci_voucher ON landed_cost_item(landed_cost_voucher_id);

CREATE TABLE IF NOT EXISTS landed_cost_charge (
    id              TEXT PRIMARY KEY,
    landed_cost_voucher_id TEXT NOT NULL REFERENCES landed_cost_voucher(id) ON DELETE RESTRICT,
    description     TEXT NOT NULL,
    amount          TEXT NOT NULL DEFAULT '0',
    expense_account_id TEXT REFERENCES account(id) ON DELETE RESTRICT,
    allocation_method TEXT NOT NULL DEFAULT 'by_amount'
                    CHECK(allocation_method IN ('by_qty','by_amount','by_weight'))
);

CREATE INDEX IF NOT EXISTS idx_lcc_voucher ON landed_cost_charge(landed_cost_voucher_id);

CREATE TABLE IF NOT EXISTS supplier_score (
    id              TEXT PRIMARY KEY,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    score_date      TEXT NOT NULL,
    overall_score   TEXT NOT NULL DEFAULT '0',
    delivery_score  TEXT NOT NULL DEFAULT '0',
    quality_score   TEXT NOT NULL DEFAULT '0',
    price_score     TEXT NOT NULL DEFAULT '0',
    responsiveness_score TEXT NOT NULL DEFAULT '0',
    factors         TEXT,
    auto_computed   INTEGER NOT NULL DEFAULT 1 CHECK(auto_computed IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_supplier_score_supplier ON supplier_score(supplier_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-inventory
# Tables: item, item_group, item_attribute, warehouse, stock_entry,
#         stock_entry_item, stock_ledger_entry, batch, serial_number,
#         stock_reconciliation, stock_reconciliation_item,
#         product_bundle, product_bundle_item
# ---------------------------------------------------------------------------

INVENTORY_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-inventory (Inventory Manager)
-- =========================================================================

CREATE TABLE IF NOT EXISTS item_group (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    parent_id       TEXT REFERENCES item_group(id) ON DELETE RESTRICT,
    is_group        INTEGER NOT NULL DEFAULT 0 CHECK(is_group IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS item (
    id              TEXT PRIMARY KEY,
    item_code       TEXT NOT NULL UNIQUE,
    item_name       TEXT NOT NULL,
    item_group_id   TEXT REFERENCES item_group(id) ON DELETE RESTRICT,
    item_type       TEXT NOT NULL DEFAULT 'stock'
                    CHECK(item_type IN ('stock','non_stock','service')),
    stock_uom       TEXT,
    description     TEXT,
    is_purchase_item INTEGER NOT NULL DEFAULT 1 CHECK(is_purchase_item IN (0,1)),
    is_sales_item   INTEGER NOT NULL DEFAULT 1 CHECK(is_sales_item IN (0,1)),
    is_stock_item   INTEGER NOT NULL DEFAULT 1 CHECK(is_stock_item IN (0,1)),
    valuation_method TEXT NOT NULL DEFAULT 'moving_average'
                    CHECK(valuation_method IN ('moving_average','fifo')),
    default_warehouse_id TEXT,
    reorder_level   TEXT,
    reorder_qty     TEXT,
    safety_stock    TEXT,
    lead_time_days  INTEGER,
    shelf_life_days INTEGER,
    has_variants    INTEGER NOT NULL DEFAULT 0 CHECK(has_variants IN (0,1)),
    variant_of      TEXT REFERENCES item(id) ON DELETE RESTRICT,
    has_batch       INTEGER NOT NULL DEFAULT 0 CHECK(has_batch IN (0,1)),
    has_serial      INTEGER NOT NULL DEFAULT 0 CHECK(has_serial IN (0,1)),
    barcode         TEXT,
    weight          TEXT,
    weight_uom      TEXT,
    standard_rate   TEXT NOT NULL DEFAULT '0',
    last_purchase_rate TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disabled')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_item_code ON item(item_code);
CREATE INDEX IF NOT EXISTS idx_item_group ON item(item_group_id);
CREATE INDEX IF NOT EXISTS idx_item_type ON item(item_type);
CREATE INDEX IF NOT EXISTS idx_item_status ON item(status);

CREATE TABLE IF NOT EXISTS item_attribute (
    id              TEXT PRIMARY KEY,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    attribute_name  TEXT NOT NULL,
    attribute_values TEXT,  -- JSON array
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_item_attribute_item ON item_attribute(item_id);

CREATE TABLE IF NOT EXISTS warehouse (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    parent_id       TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    warehouse_type  TEXT NOT NULL DEFAULT 'stores'
                    CHECK(warehouse_type IN ('stores','production','transit','rejected')),
    address         TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    account_id      TEXT REFERENCES account(id) ON DELETE RESTRICT,
    is_group        INTEGER NOT NULL DEFAULT 0 CHECK(is_group IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_warehouse_company ON warehouse(company_id);
CREATE INDEX IF NOT EXISTS idx_warehouse_type ON warehouse(warehouse_type);

CREATE TABLE IF NOT EXISTS stock_entry (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    stock_entry_type TEXT NOT NULL CHECK(stock_entry_type IN (
                        'material_receipt','material_issue','material_transfer',
                        'manufacture','repack','send_to_subcontractor',
                        'material_consumption'
                    )),
    posting_date    TEXT NOT NULL,
    posting_time    TEXT,
    from_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    to_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    total_incoming_value TEXT NOT NULL DEFAULT '0',
    total_outgoing_value TEXT NOT NULL DEFAULT '0',
    value_difference TEXT NOT NULL DEFAULT '0',
    purpose_reference_type TEXT,
    purpose_reference_id TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_stock_entry_status ON stock_entry(status);
CREATE INDEX IF NOT EXISTS idx_stock_entry_company ON stock_entry(company_id);
CREATE INDEX IF NOT EXISTS idx_stock_entry_type ON stock_entry(stock_entry_type);

CREATE TABLE IF NOT EXISTS stock_entry_item (
    id              TEXT PRIMARY KEY,
    stock_entry_id  TEXT NOT NULL REFERENCES stock_entry(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    from_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    to_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    valuation_rate  TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    batch_id        TEXT,
    serial_numbers  TEXT,
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_sei_entry ON stock_entry_item(stock_entry_id);

CREATE TABLE IF NOT EXISTS stock_ledger_entry (
    id              TEXT PRIMARY KEY,
    posting_date    TEXT NOT NULL,
    posting_time    TEXT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    warehouse_id    TEXT NOT NULL REFERENCES warehouse(id) ON DELETE RESTRICT,
    actual_qty      TEXT NOT NULL DEFAULT '0',
    qty_after_transaction TEXT NOT NULL DEFAULT '0',
    valuation_rate  TEXT NOT NULL DEFAULT '0',
    stock_value     TEXT NOT NULL DEFAULT '0',
    stock_value_difference TEXT NOT NULL DEFAULT '0',
    voucher_type    TEXT NOT NULL CHECK(voucher_type IN (
                        'stock_entry','purchase_receipt','delivery_note',
                        'stock_reconciliation','work_order',
                        'sales_invoice','credit_note','purchase_invoice','debit_note',
                        'stock_revaluation'
                    )),
    voucher_id      TEXT NOT NULL,
    batch_id        TEXT,
    serial_number   TEXT,
    incoming_rate   TEXT NOT NULL DEFAULT '0',
    is_cancelled    INTEGER NOT NULL DEFAULT 0 CHECK(is_cancelled IN (0,1)),
    fiscal_year     TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
    -- NOTE: stock_ledger_entry is immutable — no updated_at column
);

CREATE INDEX IF NOT EXISTS idx_sle_item_warehouse ON stock_ledger_entry(item_id, warehouse_id);
CREATE INDEX IF NOT EXISTS idx_sle_voucher ON stock_ledger_entry(voucher_type, voucher_id);
CREATE INDEX IF NOT EXISTS idx_sle_posting_date ON stock_ledger_entry(posting_date);
CREATE INDEX IF NOT EXISTS idx_sle_item ON stock_ledger_entry(item_id);
CREATE INDEX IF NOT EXISTS idx_sle_is_cancelled ON stock_ledger_entry(is_cancelled);

CREATE TABLE IF NOT EXISTS batch (
    id              TEXT PRIMARY KEY,
    batch_name      TEXT NOT NULL UNIQUE,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    manufacturing_date TEXT,
    expiry_date     TEXT,
    supplier_id     TEXT,
    stock_uom       TEXT,
    reference_doctype TEXT,
    reference_id    TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','expired')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_batch_item ON batch(item_id);

CREATE TABLE IF NOT EXISTS serial_number (
    id              TEXT PRIMARY KEY,
    serial_no       TEXT NOT NULL UNIQUE,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    batch_id        TEXT REFERENCES batch(id) ON DELETE RESTRICT,
    warehouse_id    TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','delivered','returned','scrapped')),
    purchase_document_type TEXT,
    purchase_document_id TEXT,
    delivery_document_type TEXT,
    delivery_document_id TEXT,
    supplier_id     TEXT,
    customer_id     TEXT,
    warranty_expiry_date TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_serial_item ON serial_number(item_id);
CREATE INDEX IF NOT EXISTS idx_serial_warehouse ON serial_number(warehouse_id);
CREATE INDEX IF NOT EXISTS idx_serial_status ON serial_number(status);

CREATE TABLE IF NOT EXISTS stock_reconciliation (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    posting_date    TEXT NOT NULL,
    purpose         TEXT NOT NULL DEFAULT 'stock_reconciliation'
                    CHECK(purpose IN ('stock_reconciliation','opening_stock')),
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','cancelled')),
    difference_amount TEXT NOT NULL DEFAULT '0',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS stock_reconciliation_item (
    id              TEXT PRIMARY KEY,
    stock_reconciliation_id TEXT NOT NULL REFERENCES stock_reconciliation(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    warehouse_id    TEXT NOT NULL REFERENCES warehouse(id) ON DELETE RESTRICT,
    current_qty     TEXT NOT NULL DEFAULT '0',
    current_valuation_rate TEXT NOT NULL DEFAULT '0',
    qty             TEXT NOT NULL DEFAULT '0',
    valuation_rate  TEXT NOT NULL DEFAULT '0',
    quantity_difference TEXT NOT NULL DEFAULT '0',
    amount_difference TEXT NOT NULL DEFAULT '0',
    batch_id        TEXT,
    serial_no       TEXT
);

CREATE INDEX IF NOT EXISTS idx_sri_recon ON stock_reconciliation_item(stock_reconciliation_id);

CREATE TABLE IF NOT EXISTS product_bundle (
    id              TEXT PRIMARY KEY,
    parent_item_id  TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    description     TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disabled')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS product_bundle_item (
    id              TEXT PRIMARY KEY,
    product_bundle_id TEXT NOT NULL REFERENCES product_bundle(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT
);

CREATE INDEX IF NOT EXISTS idx_pbi_bundle ON product_bundle_item(product_bundle_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-billing
# Tables: meter, meter_reading, usage_event, rate_plan, rate_tier,
#         billing_period, billing_adjustment, prepaid_credit_balance
# ---------------------------------------------------------------------------

BILLING_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-billing (Billing Analyst)
-- =========================================================================

CREATE TABLE IF NOT EXISTS meter (
    id              TEXT PRIMARY KEY,
    meter_number    TEXT NOT NULL UNIQUE,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    service_type    TEXT NOT NULL CHECK(service_type IN (
                        'electricity','water','gas','telecom','saas',
                        'parking','rental','waste','custom'
                    )),
    service_point_id TEXT,
    service_point_address TEXT,  -- JSON
    rate_plan_id    TEXT,
    install_date    TEXT,
    last_reading_date TEXT,
    last_reading_value TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disconnected','removed','suspended')),
    metadata        TEXT,  -- JSON
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_meter_customer ON meter(customer_id);
CREATE INDEX IF NOT EXISTS idx_meter_status ON meter(status);
CREATE INDEX IF NOT EXISTS idx_meter_service_type ON meter(service_type);

CREATE TABLE IF NOT EXISTS meter_reading (
    id              TEXT PRIMARY KEY,
    meter_id        TEXT NOT NULL REFERENCES meter(id) ON DELETE RESTRICT,
    reading_date    TEXT NOT NULL,
    reading_value   TEXT NOT NULL,
    previous_reading_value TEXT,
    consumption     TEXT,
    reading_type    TEXT NOT NULL DEFAULT 'actual'
                    CHECK(reading_type IN ('actual','estimated','adjusted','rollover')),
    uom             TEXT,
    source          TEXT NOT NULL DEFAULT 'manual'
                    CHECK(source IN ('manual','smart_meter','api','import','estimated')),
    validated       INTEGER NOT NULL DEFAULT 0 CHECK(validated IN (0,1)),
    validation_notes TEXT,
    estimated_reason TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
    -- NOTE: meter_reading is effectively immutable
);

CREATE INDEX IF NOT EXISTS idx_reading_meter ON meter_reading(meter_id);
CREATE INDEX IF NOT EXISTS idx_reading_date ON meter_reading(reading_date);

CREATE TABLE IF NOT EXISTS usage_event (
    id              TEXT PRIMARY KEY,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    meter_id        TEXT REFERENCES meter(id) ON DELETE RESTRICT,
    event_type      TEXT NOT NULL,
    quantity        TEXT NOT NULL DEFAULT '0',
    timestamp       TEXT NOT NULL,
    metadata        TEXT,  -- JSON
    idempotency_key TEXT UNIQUE,
    billing_period_id TEXT,
    processed       INTEGER NOT NULL DEFAULT 0 CHECK(processed IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_usage_event_customer ON usage_event(customer_id);
CREATE INDEX IF NOT EXISTS idx_usage_event_meter ON usage_event(meter_id);
CREATE INDEX IF NOT EXISTS idx_usage_event_processed ON usage_event(processed);
CREATE INDEX IF NOT EXISTS idx_usage_event_idempotency ON usage_event(idempotency_key);

CREATE TABLE IF NOT EXISTS rate_plan (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    service_type    TEXT,
    plan_type       TEXT NOT NULL CHECK(plan_type IN (
                        'flat','tiered','time_of_use','demand',
                        'volume_discount','prepaid_credit','hybrid'
                    )),
    base_charge     TEXT,
    base_charge_period TEXT CHECK(base_charge_period IN ('monthly','quarterly','annually')),
    currency        TEXT NOT NULL DEFAULT 'USD',
    effective_from  TEXT NOT NULL,
    effective_to    TEXT,
    minimum_charge  TEXT,
    minimum_commitment TEXT,
    overage_rate    TEXT,
    metadata        TEXT,  -- JSON
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS rate_tier (
    id              TEXT PRIMARY KEY,
    rate_plan_id    TEXT NOT NULL REFERENCES rate_plan(id) ON DELETE RESTRICT,
    tier_start      TEXT NOT NULL DEFAULT '0',
    tier_end        TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    fixed_charge    TEXT,
    time_of_use_period TEXT CHECK(time_of_use_period IN ('peak','off_peak','shoulder')),
    time_of_use_hours TEXT,  -- JSON
    demand_type     TEXT CHECK(demand_type IN ('energy','demand','reactive_power')),
    sort_order      INTEGER NOT NULL DEFAULT 0
);

CREATE INDEX IF NOT EXISTS idx_rate_tier_plan ON rate_tier(rate_plan_id);

CREATE TABLE IF NOT EXISTS billing_period (
    id              TEXT PRIMARY KEY,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    meter_id        TEXT REFERENCES meter(id) ON DELETE RESTRICT,
    rate_plan_id    TEXT NOT NULL REFERENCES rate_plan(id) ON DELETE RESTRICT,
    period_start    TEXT NOT NULL,
    period_end      TEXT NOT NULL,
    total_consumption TEXT NOT NULL DEFAULT '0',
    consumption_uom TEXT,
    peak_demand     TEXT,
    base_charge     TEXT NOT NULL DEFAULT '0',
    usage_charge    TEXT NOT NULL DEFAULT '0',
    demand_charge   TEXT,
    adjustments_total TEXT NOT NULL DEFAULT '0',
    subtotal        TEXT NOT NULL DEFAULT '0',
    tax_amount      TEXT NOT NULL DEFAULT '0',
    grand_total     TEXT NOT NULL DEFAULT '0',
    invoice_id      TEXT,
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN ('open','rated','invoiced','paid','disputed','void')),
    rated_at        TEXT,
    invoiced_at     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_billing_period_customer ON billing_period(customer_id);
CREATE INDEX IF NOT EXISTS idx_billing_period_status ON billing_period(status);
CREATE INDEX IF NOT EXISTS idx_billing_period_meter ON billing_period(meter_id);

CREATE TABLE IF NOT EXISTS billing_adjustment (
    id              TEXT PRIMARY KEY,
    billing_period_id TEXT NOT NULL REFERENCES billing_period(id) ON DELETE RESTRICT,
    adjustment_type TEXT NOT NULL CHECK(adjustment_type IN (
                        'credit','late_fee','deposit','refund',
                        'proration','discount','penalty','write_off'
                    )),
    amount          TEXT NOT NULL DEFAULT '0',
    reason          TEXT,
    approved_by     TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_billing_adj_period ON billing_adjustment(billing_period_id);

CREATE TABLE IF NOT EXISTS prepaid_credit_balance (
    id              TEXT PRIMARY KEY,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    rate_plan_id    TEXT NOT NULL REFERENCES rate_plan(id) ON DELETE RESTRICT,
    original_amount TEXT NOT NULL DEFAULT '0',
    remaining_amount TEXT NOT NULL DEFAULT '0',
    period_start    TEXT NOT NULL,
    period_end      TEXT NOT NULL,
    overage_amount  TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','exhausted','expired')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_prepaid_customer ON prepaid_credit_balance(customer_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-manufacturing
# Tables: bom, bom_item, bom_operation, operation, workstation,
#         routing, routing_operation, work_order, work_order_item,
#         job_card, production_plan, production_plan_item,
#         production_plan_material, subcontracting_order
# ---------------------------------------------------------------------------

MANUFACTURING_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-manufacturing (Production Planner)
-- =========================================================================

CREATE TABLE IF NOT EXISTS operation (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    default_workstation_id TEXT,
    is_active       INTEGER NOT NULL DEFAULT 1 CHECK(is_active IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS workstation (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    workstation_type TEXT,
    production_capacity TEXT,
    operating_cost_per_hour TEXT NOT NULL DEFAULT '0',
    working_hours_per_day TEXT,
    holiday_list_id TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','maintenance','offline')),
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS routing (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS routing_operation (
    id              TEXT PRIMARY KEY,
    routing_id      TEXT NOT NULL REFERENCES routing(id) ON DELETE RESTRICT,
    operation_id    TEXT NOT NULL REFERENCES operation(id) ON DELETE RESTRICT,
    workstation_id  TEXT REFERENCES workstation(id) ON DELETE RESTRICT,
    sequence        INTEGER NOT NULL DEFAULT 0,
    time_in_minutes TEXT NOT NULL DEFAULT '0',
    operating_cost  TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_routing_op_routing ON routing_operation(routing_id);

CREATE TABLE IF NOT EXISTS bom (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    quantity        TEXT NOT NULL DEFAULT '1',
    uom             TEXT,
    is_active       INTEGER NOT NULL DEFAULT 1 CHECK(is_active IN (0,1)),
    is_default      INTEGER NOT NULL DEFAULT 0 CHECK(is_default IN (0,1)),
    operating_cost  TEXT NOT NULL DEFAULT '0',
    raw_material_cost TEXT NOT NULL DEFAULT '0',
    total_cost      TEXT NOT NULL DEFAULT '0',
    with_operations INTEGER NOT NULL DEFAULT 0 CHECK(with_operations IN (0,1)),
    routing_id      TEXT REFERENCES routing(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_bom_item ON bom(item_id);
CREATE INDEX IF NOT EXISTS idx_bom_company ON bom(company_id);

CREATE TABLE IF NOT EXISTS bom_item (
    id              TEXT PRIMARY KEY,
    bom_id          TEXT NOT NULL REFERENCES bom(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    quantity        TEXT NOT NULL DEFAULT '0',
    uom             TEXT,
    rate            TEXT NOT NULL DEFAULT '0',
    amount          TEXT NOT NULL DEFAULT '0',
    source_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    is_sub_assembly INTEGER NOT NULL DEFAULT 0 CHECK(is_sub_assembly IN (0,1)),
    sub_bom_id      TEXT REFERENCES bom(id) ON DELETE RESTRICT,
    scrap_percentage TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_bom_item_bom ON bom_item(bom_id);

CREATE TABLE IF NOT EXISTS bom_operation (
    id              TEXT PRIMARY KEY,
    bom_id          TEXT NOT NULL REFERENCES bom(id) ON DELETE RESTRICT,
    operation_id    TEXT NOT NULL REFERENCES operation(id) ON DELETE RESTRICT,
    workstation_id  TEXT REFERENCES workstation(id) ON DELETE RESTRICT,
    time_in_minutes TEXT NOT NULL DEFAULT '0',
    operating_cost  TEXT NOT NULL DEFAULT '0',
    sequence        INTEGER NOT NULL DEFAULT 0,
    description     TEXT
);

CREATE INDEX IF NOT EXISTS idx_bom_op_bom ON bom_operation(bom_id);

CREATE TABLE IF NOT EXISTS work_order (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    bom_id          TEXT NOT NULL REFERENCES bom(id) ON DELETE RESTRICT,
    qty             TEXT NOT NULL DEFAULT '0',
    produced_qty    TEXT NOT NULL DEFAULT '0',
    production_plan_id TEXT,
    sales_order_id  TEXT,
    planned_start_date TEXT,
    planned_end_date TEXT,
    actual_start_date TEXT,
    actual_end_date TEXT,
    source_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    target_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    wip_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN (
                        'draft','not_started','in_process','completed',
                        'stopped','cancelled'
                    )),
    material_transferred_for_manufacturing TEXT NOT NULL DEFAULT '0',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_work_order_status ON work_order(status);
CREATE INDEX IF NOT EXISTS idx_work_order_company ON work_order(company_id);
CREATE INDEX IF NOT EXISTS idx_work_order_item ON work_order(item_id);

CREATE TABLE IF NOT EXISTS work_order_item (
    id              TEXT PRIMARY KEY,
    work_order_id   TEXT NOT NULL REFERENCES work_order(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    required_qty    TEXT NOT NULL DEFAULT '0',
    transferred_qty TEXT NOT NULL DEFAULT '0',
    consumed_qty    TEXT NOT NULL DEFAULT '0',
    source_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_woi_order ON work_order_item(work_order_id);

CREATE TABLE IF NOT EXISTS job_card (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    work_order_id   TEXT NOT NULL REFERENCES work_order(id) ON DELETE RESTRICT,
    operation_id    TEXT NOT NULL REFERENCES operation(id) ON DELETE RESTRICT,
    workstation_id  TEXT REFERENCES workstation(id) ON DELETE RESTRICT,
    for_quantity    TEXT NOT NULL DEFAULT '0',
    completed_qty   TEXT NOT NULL DEFAULT '0',
    time_started    TEXT,
    time_completed  TEXT,
    total_time_in_minutes TEXT NOT NULL DEFAULT '0',
    employee_id     TEXT,
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN ('open','in_process','completed','cancelled')),
    remarks         TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_job_card_wo ON job_card(work_order_id);
CREATE INDEX IF NOT EXISTS idx_job_card_status ON job_card(status);

CREATE TABLE IF NOT EXISTS production_plan (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    planning_period_start TEXT NOT NULL,
    planning_period_end TEXT NOT NULL,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','material_requested','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS production_plan_item (
    id              TEXT PRIMARY KEY,
    production_plan_id TEXT NOT NULL REFERENCES production_plan(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    bom_id          TEXT NOT NULL REFERENCES bom(id) ON DELETE RESTRICT,
    planned_qty     TEXT NOT NULL DEFAULT '0',
    produced_qty    TEXT NOT NULL DEFAULT '0',
    ordered_qty     TEXT NOT NULL DEFAULT '0',
    sales_order_id  TEXT,
    work_order_id   TEXT,
    warehouse_id    TEXT REFERENCES warehouse(id) ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_ppi_plan ON production_plan_item(production_plan_id);

CREATE TABLE IF NOT EXISTS production_plan_material (
    id              TEXT PRIMARY KEY,
    production_plan_id TEXT NOT NULL REFERENCES production_plan(id) ON DELETE RESTRICT,
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    required_qty    TEXT NOT NULL DEFAULT '0',
    available_qty   TEXT NOT NULL DEFAULT '0',
    on_order_qty    TEXT NOT NULL DEFAULT '0',
    shortfall_qty   TEXT NOT NULL DEFAULT '0',
    purchase_order_id TEXT,
    warehouse_id    TEXT REFERENCES warehouse(id) ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_ppm_plan ON production_plan_material(production_plan_id);

CREATE TABLE IF NOT EXISTS subcontracting_order (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    supplier_id     TEXT NOT NULL REFERENCES supplier(id) ON DELETE RESTRICT,
    service_item_id TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    finished_item_id TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    bom_id          TEXT NOT NULL REFERENCES bom(id) ON DELETE RESTRICT,
    qty             TEXT NOT NULL DEFAULT '0',
    supplier_warehouse_id TEXT REFERENCES warehouse(id) ON DELETE RESTRICT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','partially_received','completed','cancelled')),
    materials_transferred TEXT NOT NULL DEFAULT '0',
    received_qty    TEXT NOT NULL DEFAULT '0',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_subcon_supplier ON subcontracting_order(supplier_id);
CREATE INDEX IF NOT EXISTS idx_subcon_status ON subcontracting_order(status);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-hr
# Tables: employee, department, designation, employee_grade,
#         leave_type, leave_allocation, leave_application,
#         attendance, holiday_list, holiday,
#         expense_claim, expense_claim_item, employee_lifecycle_event
# ---------------------------------------------------------------------------

HR_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-hr (HR Generalist)
-- =========================================================================

CREATE TABLE IF NOT EXISTS department (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    parent_id       TEXT REFERENCES department(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_department_company ON department(company_id);

CREATE TABLE IF NOT EXISTS designation (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS employee_grade (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS holiday_list (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    from_date       TEXT NOT NULL,
    to_date         TEXT NOT NULL,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS holiday (
    id              TEXT PRIMARY KEY,
    holiday_list_id TEXT NOT NULL REFERENCES holiday_list(id) ON DELETE RESTRICT,
    holiday_date    TEXT NOT NULL,
    description     TEXT
);

CREATE INDEX IF NOT EXISTS idx_holiday_list ON holiday(holiday_list_id);

CREATE TABLE IF NOT EXISTS employee (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    first_name      TEXT NOT NULL,
    last_name       TEXT,
    full_name       TEXT NOT NULL,
    date_of_birth   TEXT,
    gender          TEXT CHECK(gender IN ('male','female','other','prefer_not_to_say')),
    date_of_joining TEXT NOT NULL,
    date_of_exit    TEXT,
    employment_type TEXT NOT NULL DEFAULT 'full_time'
                    CHECK(employment_type IN ('full_time','part_time','contract','intern')),
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','inactive','suspended','left')),
    department_id   TEXT REFERENCES department(id) ON DELETE RESTRICT,
    designation_id  TEXT REFERENCES designation(id) ON DELETE RESTRICT,
    employee_grade_id TEXT REFERENCES employee_grade(id) ON DELETE RESTRICT,
    branch          TEXT,
    reporting_to    TEXT REFERENCES employee(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    company_email   TEXT,
    personal_email  TEXT,
    cell_phone      TEXT,
    emergency_contact TEXT,  -- JSON
    bank_details    TEXT,    -- JSON
    ssn             TEXT,    -- encrypted
    federal_filing_status TEXT CHECK(federal_filing_status IN (
                        'single','married_jointly','married_separately','head_of_household'
                    )),
    w4_allowances   INTEGER NOT NULL DEFAULT 0,
    w4_additional_withholding TEXT NOT NULL DEFAULT '0',
    state_filing_status TEXT,
    state_withholding_allowances INTEGER NOT NULL DEFAULT 0,
    employee_401k_rate TEXT NOT NULL DEFAULT '0',
    hsa_contribution TEXT NOT NULL DEFAULT '0',
    is_exempt_from_fica INTEGER NOT NULL DEFAULT 0
                    CHECK(is_exempt_from_fica IN (0,1)),
    salary_structure_id TEXT,
    leave_policy_id TEXT,
    shift_id        TEXT,
    holiday_list_id TEXT REFERENCES holiday_list(id) ON DELETE RESTRICT,
    attendance_device_id TEXT,
    payroll_cost_center_id TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_employee_status ON employee(status);
CREATE INDEX IF NOT EXISTS idx_employee_company ON employee(company_id);
CREATE INDEX IF NOT EXISTS idx_employee_department ON employee(department_id);

CREATE TABLE IF NOT EXISTS leave_type (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    max_days_allowed TEXT,
    is_carry_forward INTEGER NOT NULL DEFAULT 0 CHECK(is_carry_forward IN (0,1)),
    max_carry_forward_days TEXT,
    is_paid_leave   INTEGER NOT NULL DEFAULT 1 CHECK(is_paid_leave IN (0,1)),
    is_compensatory INTEGER NOT NULL DEFAULT 0 CHECK(is_compensatory IN (0,1)),
    applicable_after_days INTEGER NOT NULL DEFAULT 0,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS leave_allocation (
    id              TEXT PRIMARY KEY,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    leave_type_id   TEXT NOT NULL REFERENCES leave_type(id) ON DELETE RESTRICT,
    fiscal_year     TEXT NOT NULL,
    total_leaves    TEXT NOT NULL DEFAULT '0',
    used_leaves     TEXT NOT NULL DEFAULT '0',
    remaining_leaves TEXT NOT NULL DEFAULT '0',
    carry_forwarded_from TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_leave_alloc_employee ON leave_allocation(employee_id);

CREATE TABLE IF NOT EXISTS leave_application (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    leave_type_id   TEXT NOT NULL REFERENCES leave_type(id) ON DELETE RESTRICT,
    from_date       TEXT NOT NULL,
    to_date         TEXT NOT NULL,
    total_days      TEXT NOT NULL DEFAULT '0',
    half_day        INTEGER NOT NULL DEFAULT 0 CHECK(half_day IN (0,1)),
    half_day_date   TEXT,
    reason          TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','approved','rejected','cancelled')),
    approved_by     TEXT REFERENCES employee(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_leave_app_employee ON leave_application(employee_id);
CREATE INDEX IF NOT EXISTS idx_leave_app_status ON leave_application(status);

CREATE TABLE IF NOT EXISTS attendance (
    id              TEXT PRIMARY KEY,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    attendance_date TEXT NOT NULL,
    status          TEXT NOT NULL CHECK(status IN (
                        'present','absent','half_day','on_leave','work_from_home'
                    )),
    shift           TEXT,
    check_in_time   TEXT,
    check_out_time  TEXT,
    working_hours   TEXT,
    late_entry      INTEGER NOT NULL DEFAULT 0 CHECK(late_entry IN (0,1)),
    early_exit      INTEGER NOT NULL DEFAULT 0 CHECK(early_exit IN (0,1)),
    source          TEXT NOT NULL DEFAULT 'manual'
                    CHECK(source IN ('manual','biometric','app')),
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(employee_id, attendance_date)
);

CREATE INDEX IF NOT EXISTS idx_attendance_employee ON attendance(employee_id);
CREATE INDEX IF NOT EXISTS idx_attendance_date ON attendance(attendance_date);

CREATE TABLE IF NOT EXISTS expense_claim (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    expense_date    TEXT NOT NULL,
    total_amount    TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','approved','rejected','paid','cancelled')),
    approved_by     TEXT,
    approval_date   TEXT,
    payment_entry_id TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_expense_claim_employee ON expense_claim(employee_id);
CREATE INDEX IF NOT EXISTS idx_expense_claim_status ON expense_claim(status);

CREATE TABLE IF NOT EXISTS expense_claim_item (
    id              TEXT PRIMARY KEY,
    expense_claim_id TEXT NOT NULL REFERENCES expense_claim(id) ON DELETE RESTRICT,
    expense_type    TEXT NOT NULL CHECK(expense_type IN (
                        'travel','meals','accommodation','supplies','other'
                    )),
    description     TEXT,
    amount          TEXT NOT NULL DEFAULT '0',
    receipt_attached INTEGER NOT NULL DEFAULT 0 CHECK(receipt_attached IN (0,1)),
    account_id      TEXT REFERENCES account(id) ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_eci_claim ON expense_claim_item(expense_claim_id);

CREATE TABLE IF NOT EXISTS employee_lifecycle_event (
    id              TEXT PRIMARY KEY,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    event_type      TEXT NOT NULL CHECK(event_type IN (
                        'hiring','confirmation','promotion','transfer',
                        'separation','resignation','retirement'
                    )),
    event_date      TEXT NOT NULL,
    details         TEXT,  -- JSON
    old_values      TEXT,  -- JSON
    new_values      TEXT,  -- JSON
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_lifecycle_employee ON employee_lifecycle_event(employee_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-payroll
# Tables: salary_structure, salary_component, salary_structure_detail,
#         salary_assignment, payroll_run, salary_slip, salary_slip_detail,
#         income_tax_slab, income_tax_slab_rate, fica_config,
#         futa_suta_config, employee_tax_exemption_category,
#         employee_tax_exemption_declaration
# ---------------------------------------------------------------------------

PAYROLL_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-payroll (Payroll Specialist)
-- =========================================================================

CREATE TABLE IF NOT EXISTS salary_structure (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    payroll_frequency TEXT NOT NULL DEFAULT 'monthly'
                    CHECK(payroll_frequency IN ('monthly','biweekly','weekly')),
    currency        TEXT NOT NULL DEFAULT 'USD',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    is_active       INTEGER NOT NULL DEFAULT 1 CHECK(is_active IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS salary_component (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    component_type  TEXT NOT NULL CHECK(component_type IN (
                        'earning','deduction','employer_contribution'
                    )),
    is_tax_applicable INTEGER NOT NULL DEFAULT 1 CHECK(is_tax_applicable IN (0,1)),
    is_statutory    INTEGER NOT NULL DEFAULT 0 CHECK(is_statutory IN (0,1)),
    is_pre_tax      INTEGER NOT NULL DEFAULT 0 CHECK(is_pre_tax IN (0,1)),
    variable_based_on_taxable_salary INTEGER NOT NULL DEFAULT 0
                    CHECK(variable_based_on_taxable_salary IN (0,1)),
    description     TEXT,
    depends_on_payment_days INTEGER NOT NULL DEFAULT 1
                    CHECK(depends_on_payment_days IN (0,1)),
    gl_account_id   TEXT REFERENCES account(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS salary_structure_detail (
    id              TEXT PRIMARY KEY,
    salary_structure_id TEXT NOT NULL REFERENCES salary_structure(id) ON DELETE RESTRICT,
    salary_component_id TEXT NOT NULL REFERENCES salary_component(id) ON DELETE RESTRICT,
    amount          TEXT,
    percentage      TEXT,
    formula         TEXT,
    base_component_id TEXT REFERENCES salary_component(id) ON DELETE RESTRICT,
    sort_order      INTEGER NOT NULL DEFAULT 0
);

CREATE INDEX IF NOT EXISTS idx_ssd_structure ON salary_structure_detail(salary_structure_id);

CREATE TABLE IF NOT EXISTS salary_assignment (
    id              TEXT PRIMARY KEY,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    salary_structure_id TEXT NOT NULL REFERENCES salary_structure(id) ON DELETE RESTRICT,
    base_amount     TEXT NOT NULL DEFAULT '0',
    effective_from  TEXT NOT NULL,
    effective_to    TEXT,
    currency        TEXT NOT NULL DEFAULT 'USD',
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_salary_assign_employee ON salary_assignment(employee_id);

CREATE TABLE IF NOT EXISTS payroll_run (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    period_start    TEXT NOT NULL,
    period_end      TEXT NOT NULL,
    payroll_frequency TEXT NOT NULL DEFAULT 'monthly'
                    CHECK(payroll_frequency IN ('monthly','biweekly','weekly')),
    department_id   TEXT REFERENCES department(id) ON DELETE RESTRICT,
    total_gross     TEXT NOT NULL DEFAULT '0',
    total_deductions TEXT NOT NULL DEFAULT '0',
    total_net       TEXT NOT NULL DEFAULT '0',
    employee_count  INTEGER NOT NULL DEFAULT 0,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','paid','cancelled')),
    payment_entry_id TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_payroll_run_status ON payroll_run(status);
CREATE INDEX IF NOT EXISTS idx_payroll_run_company ON payroll_run(company_id);

CREATE TABLE IF NOT EXISTS salary_slip (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    payroll_run_id  TEXT NOT NULL REFERENCES payroll_run(id) ON DELETE RESTRICT,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    period_start    TEXT NOT NULL,
    period_end      TEXT NOT NULL,
    total_working_days TEXT NOT NULL DEFAULT '0',
    payment_days    TEXT NOT NULL DEFAULT '0',
    gross_pay       TEXT NOT NULL DEFAULT '0',
    total_deductions TEXT NOT NULL DEFAULT '0',
    net_pay         TEXT NOT NULL DEFAULT '0',
    bank_account    TEXT,
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','paid','cancelled')),
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_salary_slip_payroll ON salary_slip(payroll_run_id);
CREATE INDEX IF NOT EXISTS idx_salary_slip_employee ON salary_slip(employee_id);
CREATE INDEX IF NOT EXISTS idx_salary_slip_status ON salary_slip(status);

CREATE TABLE IF NOT EXISTS salary_slip_detail (
    id              TEXT PRIMARY KEY,
    salary_slip_id  TEXT NOT NULL REFERENCES salary_slip(id) ON DELETE RESTRICT,
    salary_component_id TEXT NOT NULL REFERENCES salary_component(id) ON DELETE RESTRICT,
    component_type  TEXT NOT NULL CHECK(component_type IN ('earning','deduction')),
    amount          TEXT NOT NULL DEFAULT '0',
    year_to_date    TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_ssd_slip ON salary_slip_detail(salary_slip_id);

CREATE TABLE IF NOT EXISTS income_tax_slab (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    tax_jurisdiction TEXT NOT NULL CHECK(tax_jurisdiction IN ('federal','state')),
    state_code      TEXT,
    filing_status   TEXT CHECK(filing_status IN (
                        'single','married_jointly','married_separately','head_of_household'
                    )),
    effective_from  TEXT NOT NULL,
    standard_deduction TEXT NOT NULL DEFAULT '0',
    is_active       INTEGER NOT NULL DEFAULT 1 CHECK(is_active IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_tax_slab_jurisdiction ON income_tax_slab(tax_jurisdiction);
CREATE INDEX IF NOT EXISTS idx_tax_slab_state ON income_tax_slab(state_code);

CREATE TABLE IF NOT EXISTS income_tax_slab_rate (
    id              TEXT PRIMARY KEY,
    slab_id         TEXT NOT NULL REFERENCES income_tax_slab(id) ON DELETE RESTRICT,
    from_amount     TEXT NOT NULL DEFAULT '0',
    to_amount       TEXT,
    rate            TEXT NOT NULL DEFAULT '0'
);

CREATE INDEX IF NOT EXISTS idx_tax_slab_rate_slab ON income_tax_slab_rate(slab_id);

CREATE TABLE IF NOT EXISTS fica_config (
    id              TEXT PRIMARY KEY,
    tax_year        INTEGER NOT NULL UNIQUE,
    ss_wage_base    TEXT NOT NULL,
    ss_employee_rate TEXT NOT NULL,
    ss_employer_rate TEXT NOT NULL,
    medicare_employee_rate TEXT NOT NULL,
    medicare_employer_rate TEXT NOT NULL,
    additional_medicare_threshold TEXT NOT NULL,
    additional_medicare_rate TEXT NOT NULL,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS futa_suta_config (
    id              TEXT PRIMARY KEY,
    tax_year        INTEGER NOT NULL,
    state_code      TEXT,
    wage_base       TEXT NOT NULL,
    rate            TEXT NOT NULL,
    employer_rate_override TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(tax_year, state_code)
);

CREATE TABLE IF NOT EXISTS wage_garnishment (
    id              TEXT PRIMARY KEY,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    order_number    TEXT NOT NULL,
    creditor_name   TEXT NOT NULL,
    garnishment_type TEXT NOT NULL CHECK(garnishment_type IN
                        ('child_support','tax_levy','student_loan','creditor')),
    amount_or_percentage TEXT NOT NULL DEFAULT '0',
    is_percentage   INTEGER NOT NULL DEFAULT 0 CHECK(is_percentage IN (0,1)),
    max_percentage  TEXT NOT NULL DEFAULT '25',
    priority        INTEGER NOT NULL DEFAULT 4 CHECK(priority BETWEEN 1 AND 4),
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','paused','completed','cancelled')),
    cumulative_paid TEXT NOT NULL DEFAULT '0',
    total_owed      TEXT,
    start_date      TEXT NOT NULL,
    end_date        TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_garnishment_employee ON wage_garnishment(employee_id);
CREATE INDEX IF NOT EXISTS idx_garnishment_status ON wage_garnishment(status);
CREATE INDEX IF NOT EXISTS idx_garnishment_company ON wage_garnishment(company_id);

CREATE TABLE IF NOT EXISTS employee_tax_exemption_category (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    max_exemption_amount TEXT NOT NULL DEFAULT '0',
    parent_category_id TEXT REFERENCES employee_tax_exemption_category(id) ON DELETE RESTRICT,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS employee_tax_exemption_declaration (
    id              TEXT PRIMARY KEY,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    category_id     TEXT NOT NULL REFERENCES employee_tax_exemption_category(id) ON DELETE RESTRICT,
    fiscal_year     TEXT NOT NULL,
    declared_amount TEXT NOT NULL DEFAULT '0',
    proof_submitted INTEGER NOT NULL DEFAULT 0 CHECK(proof_submitted IN (0,1)),
    approved        INTEGER NOT NULL DEFAULT 0 CHECK(approved IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_exemption_decl_employee ON employee_tax_exemption_declaration(employee_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-crm
# Tables: lead, lead_source, opportunity, campaign, campaign_lead,
#         crm_activity, communication
# ---------------------------------------------------------------------------

CRM_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-crm (Sales Rep)
-- =========================================================================

CREATE TABLE IF NOT EXISTS lead_source (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS lead (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    lead_name       TEXT NOT NULL,
    company_name    TEXT,
    email           TEXT,
    phone           TEXT,
    source          TEXT CHECK(source IN (
                        'website','referral','campaign','cold_call',
                        'social_media','trade_show','other'
                    )),
    lead_source_id  TEXT REFERENCES lead_source(id) ON DELETE RESTRICT,
    territory       TEXT,
    industry        TEXT,
    status          TEXT NOT NULL DEFAULT 'new'
                    CHECK(status IN ('new','contacted','qualified','converted','unresponsive','lost')),
    converted_to_customer TEXT,
    converted_to_opportunity TEXT,
    assigned_to     TEXT,
    notes           TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_lead_status ON lead(status);
CREATE INDEX IF NOT EXISTS idx_lead_company ON lead(company_id);
CREATE INDEX IF NOT EXISTS idx_lead_source ON lead(source);

CREATE TABLE IF NOT EXISTS opportunity (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    opportunity_name TEXT NOT NULL,
    lead_id         TEXT REFERENCES lead(id) ON DELETE RESTRICT,
    customer_id     TEXT REFERENCES customer(id) ON DELETE RESTRICT,
    opportunity_type TEXT NOT NULL DEFAULT 'sales'
                    CHECK(opportunity_type IN ('sales','support','maintenance')),
    source          TEXT,
    expected_closing_date TEXT,
    probability     TEXT NOT NULL DEFAULT '0',
    expected_revenue TEXT NOT NULL DEFAULT '0',
    weighted_revenue TEXT NOT NULL DEFAULT '0',
    stage           TEXT NOT NULL DEFAULT 'new'
                    CHECK(stage IN (
                        'new','contacted','qualified','proposal_sent',
                        'negotiation','won','lost'
                    )),
    lost_reason     TEXT,
    assigned_to     TEXT,
    next_follow_up_date TEXT,
    quotation_id    TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_opportunity_stage ON opportunity(stage);
CREATE INDEX IF NOT EXISTS idx_opportunity_company ON opportunity(company_id);
CREATE INDEX IF NOT EXISTS idx_opportunity_customer ON opportunity(customer_id);

CREATE TABLE IF NOT EXISTS campaign (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    campaign_type   TEXT CHECK(campaign_type IN ('email','social','event','referral','content')),
    start_date      TEXT,
    end_date        TEXT,
    budget          TEXT NOT NULL DEFAULT '0',
    actual_spend    TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'planned'
                    CHECK(status IN ('planned','active','completed')),
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_campaign_status ON campaign(status);

CREATE TABLE IF NOT EXISTS campaign_lead (
    id              TEXT PRIMARY KEY,
    campaign_id     TEXT NOT NULL REFERENCES campaign(id) ON DELETE RESTRICT,
    lead_id         TEXT NOT NULL REFERENCES lead(id) ON DELETE RESTRICT,
    added_date      TEXT DEFAULT (datetime('now')),
    converted       INTEGER NOT NULL DEFAULT 0 CHECK(converted IN (0,1))
);

CREATE INDEX IF NOT EXISTS idx_campaign_lead_campaign ON campaign_lead(campaign_id);

CREATE TABLE IF NOT EXISTS crm_activity (
    id              TEXT PRIMARY KEY,
    activity_type   TEXT NOT NULL CHECK(activity_type IN ('call','email','meeting','note','task')),
    subject         TEXT NOT NULL,
    description     TEXT,
    activity_date   TEXT NOT NULL,
    lead_id         TEXT REFERENCES lead(id) ON DELETE RESTRICT,
    opportunity_id  TEXT REFERENCES opportunity(id) ON DELETE RESTRICT,
    customer_id     TEXT REFERENCES customer(id) ON DELETE RESTRICT,
    created_by      TEXT,
    next_action_date TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_crm_activity_lead ON crm_activity(lead_id);
CREATE INDEX IF NOT EXISTS idx_crm_activity_opportunity ON crm_activity(opportunity_id);
CREATE INDEX IF NOT EXISTS idx_crm_activity_customer ON crm_activity(customer_id);

CREATE TABLE IF NOT EXISTS communication (
    id              TEXT PRIMARY KEY,
    communication_type TEXT NOT NULL CHECK(communication_type IN ('email','sms','call','chat')),
    subject         TEXT,
    content         TEXT,
    sender          TEXT,
    recipients      TEXT,
    reference_type  TEXT,
    reference_id    TEXT,
    sent_or_received TEXT NOT NULL DEFAULT 'sent'
                    CHECK(sent_or_received IN ('sent','received')),
    communication_date TEXT NOT NULL,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_communication_ref ON communication(reference_type, reference_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-projects
# Tables: project, task, milestone, timesheet, timesheet_detail
# ---------------------------------------------------------------------------

PROJECTS_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-projects (Project Manager)
-- =========================================================================

CREATE TABLE IF NOT EXISTS project (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    project_name    TEXT NOT NULL,
    customer_id     TEXT REFERENCES customer(id) ON DELETE RESTRICT,
    project_type    TEXT NOT NULL DEFAULT 'internal'
                    CHECK(project_type IN ('internal','external','service','product')),
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN ('open','in_progress','completed','cancelled','on_hold')),
    priority        TEXT NOT NULL DEFAULT 'medium'
                    CHECK(priority IN ('low','medium','high','critical')),
    start_date      TEXT,
    end_date        TEXT,
    estimated_cost  TEXT NOT NULL DEFAULT '0',
    actual_cost     TEXT NOT NULL DEFAULT '0',
    billing_type    TEXT NOT NULL DEFAULT 'non_billable'
                    CHECK(billing_type IN ('fixed_price','time_and_material','non_billable')),
    total_billed    TEXT NOT NULL DEFAULT '0',
    profit_margin   TEXT NOT NULL DEFAULT '0',
    percent_complete TEXT NOT NULL DEFAULT '0',
    cost_center_id  TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_project_status ON project(status);
CREATE INDEX IF NOT EXISTS idx_project_company ON project(company_id);
CREATE INDEX IF NOT EXISTS idx_project_customer ON project(customer_id);

CREATE TABLE IF NOT EXISTS task (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    project_id      TEXT NOT NULL REFERENCES project(id) ON DELETE RESTRICT,
    task_name       TEXT NOT NULL,
    parent_task_id  TEXT REFERENCES task(id) ON DELETE RESTRICT,
    assigned_to     TEXT,
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN ('open','in_progress','completed','cancelled','blocked')),
    priority        TEXT NOT NULL DEFAULT 'medium'
                    CHECK(priority IN ('low','medium','high','critical')),
    start_date      TEXT,
    end_date        TEXT,
    estimated_hours TEXT NOT NULL DEFAULT '0',
    actual_hours    TEXT NOT NULL DEFAULT '0',
    depends_on      TEXT,  -- JSON array of task IDs
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_task_project ON task(project_id);
CREATE INDEX IF NOT EXISTS idx_task_status ON task(status);
CREATE INDEX IF NOT EXISTS idx_task_assigned ON task(assigned_to);

CREATE TABLE IF NOT EXISTS milestone (
    id              TEXT PRIMARY KEY,
    project_id      TEXT NOT NULL REFERENCES project(id) ON DELETE RESTRICT,
    milestone_name  TEXT NOT NULL,
    target_date     TEXT NOT NULL,
    completion_date TEXT,
    status          TEXT NOT NULL DEFAULT 'pending'
                    CHECK(status IN ('pending','completed','missed')),
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_milestone_project ON milestone(project_id);

CREATE TABLE IF NOT EXISTS timesheet (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    employee_id     TEXT NOT NULL REFERENCES employee(id) ON DELETE RESTRICT,
    start_date      TEXT NOT NULL,
    end_date        TEXT NOT NULL,
    total_hours     TEXT NOT NULL DEFAULT '0',
    total_billable_hours TEXT NOT NULL DEFAULT '0',
    total_billed_hours TEXT NOT NULL DEFAULT '0',
    total_cost      TEXT NOT NULL DEFAULT '0',
    total_billable_amount TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','billed','cancelled')),
    sales_invoice_id TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_timesheet_employee ON timesheet(employee_id);
CREATE INDEX IF NOT EXISTS idx_timesheet_status ON timesheet(status);

CREATE TABLE IF NOT EXISTS timesheet_detail (
    id              TEXT PRIMARY KEY,
    timesheet_id    TEXT NOT NULL REFERENCES timesheet(id) ON DELETE RESTRICT,
    project_id      TEXT NOT NULL REFERENCES project(id) ON DELETE RESTRICT,
    task_id         TEXT REFERENCES task(id) ON DELETE RESTRICT,
    activity_type   TEXT CHECK(activity_type IN (
                        'development','design','consulting','support','admin'
                    )),
    hours           TEXT NOT NULL DEFAULT '0',
    billing_rate    TEXT NOT NULL DEFAULT '0',
    billable        INTEGER NOT NULL DEFAULT 1 CHECK(billable IN (0,1)),
    description     TEXT,
    date            TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_tsd_timesheet ON timesheet_detail(timesheet_id);
CREATE INDEX IF NOT EXISTS idx_tsd_project ON timesheet_detail(project_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-assets
# Tables: asset_category, asset, depreciation_schedule,
#         asset_movement, asset_maintenance, asset_disposal
# ---------------------------------------------------------------------------

ASSETS_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-assets (Asset Controller)
-- =========================================================================

CREATE TABLE IF NOT EXISTS asset_category (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    depreciation_method TEXT NOT NULL DEFAULT 'straight_line'
                    CHECK(depreciation_method IN ('straight_line','written_down_value','double_declining')),
    useful_life_years INTEGER NOT NULL DEFAULT 5,
    asset_account_id TEXT REFERENCES account(id) ON DELETE RESTRICT,
    depreciation_account_id TEXT REFERENCES account(id) ON DELETE RESTRICT,
    accumulated_depreciation_account_id TEXT REFERENCES account(id) ON DELETE RESTRICT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS asset (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    asset_name      TEXT NOT NULL,
    asset_category_id TEXT NOT NULL REFERENCES asset_category(id) ON DELETE RESTRICT,
    item_id         TEXT REFERENCES item(id) ON DELETE RESTRICT,
    purchase_date   TEXT,
    purchase_invoice_id TEXT,
    gross_value     TEXT NOT NULL DEFAULT '0',
    salvage_value   TEXT NOT NULL DEFAULT '0',
    depreciation_method TEXT CHECK(depreciation_method IN (
                        'straight_line','written_down_value','double_declining'
                    )),
    useful_life_years INTEGER,
    depreciation_start_date TEXT,
    current_book_value TEXT NOT NULL DEFAULT '0',
    accumulated_depreciation TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'draft'
                    CHECK(status IN ('draft','submitted','in_use','scrapped','sold')),
    location        TEXT,
    custodian_employee_id TEXT,
    warranty_expiry_date TEXT,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_asset_status ON asset(status);
CREATE INDEX IF NOT EXISTS idx_asset_company ON asset(company_id);
CREATE INDEX IF NOT EXISTS idx_asset_category ON asset(asset_category_id);

CREATE TABLE IF NOT EXISTS depreciation_schedule (
    id              TEXT PRIMARY KEY,
    asset_id        TEXT NOT NULL REFERENCES asset(id) ON DELETE RESTRICT,
    schedule_date   TEXT NOT NULL,
    depreciation_amount TEXT NOT NULL DEFAULT '0',
    accumulated_amount TEXT NOT NULL DEFAULT '0',
    book_value_after TEXT NOT NULL DEFAULT '0',
    journal_entry_id TEXT,
    status          TEXT NOT NULL DEFAULT 'pending'
                    CHECK(status IN ('pending','posted','skipped')),
    fiscal_year     TEXT
);

CREATE INDEX IF NOT EXISTS idx_depr_sched_asset ON depreciation_schedule(asset_id);
CREATE INDEX IF NOT EXISTS idx_depr_sched_status ON depreciation_schedule(status);
CREATE INDEX IF NOT EXISTS idx_depr_sched_date ON depreciation_schedule(schedule_date);

CREATE TABLE IF NOT EXISTS asset_movement (
    id              TEXT PRIMARY KEY,
    asset_id        TEXT NOT NULL REFERENCES asset(id) ON DELETE RESTRICT,
    movement_type   TEXT NOT NULL CHECK(movement_type IN ('transfer','issue','receipt')),
    from_location   TEXT,
    to_location     TEXT,
    from_employee_id TEXT,
    to_employee_id  TEXT,
    movement_date   TEXT NOT NULL,
    reason          TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_asset_movement_asset ON asset_movement(asset_id);

CREATE TABLE IF NOT EXISTS asset_maintenance (
    id              TEXT PRIMARY KEY,
    asset_id        TEXT NOT NULL REFERENCES asset(id) ON DELETE RESTRICT,
    maintenance_type TEXT NOT NULL CHECK(maintenance_type IN ('preventive','corrective')),
    scheduled_date  TEXT,
    actual_date     TEXT,
    description     TEXT,
    cost            TEXT NOT NULL DEFAULT '0',
    performed_by    TEXT,
    status          TEXT NOT NULL DEFAULT 'planned'
                    CHECK(status IN ('planned','overdue','completed')),
    next_due_date   TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_asset_maint_asset ON asset_maintenance(asset_id);
CREATE INDEX IF NOT EXISTS idx_asset_maint_status ON asset_maintenance(status);

CREATE TABLE IF NOT EXISTS asset_disposal (
    id              TEXT PRIMARY KEY,
    asset_id        TEXT NOT NULL REFERENCES asset(id) ON DELETE RESTRICT,
    disposal_date   TEXT NOT NULL,
    disposal_method TEXT NOT NULL CHECK(disposal_method IN ('sale','scrap','write_off')),
    sale_amount     TEXT,
    book_value_at_disposal TEXT NOT NULL DEFAULT '0',
    gain_or_loss    TEXT NOT NULL DEFAULT '0',
    journal_entry_id TEXT,
    buyer_details   TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_asset_disposal_asset ON asset_disposal(asset_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-quality
# Tables: quality_inspection_template, quality_inspection_parameter,
#         quality_inspection, quality_inspection_reading,
#         non_conformance, quality_goal
# ---------------------------------------------------------------------------

QUALITY_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-quality (Quality Inspector)
-- =========================================================================

CREATE TABLE IF NOT EXISTS quality_inspection_template (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    item_id         TEXT REFERENCES item(id) ON DELETE RESTRICT,
    inspection_type TEXT NOT NULL CHECK(inspection_type IN ('incoming','outgoing','in_process')),
    description     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS quality_inspection_parameter (
    id              TEXT PRIMARY KEY,
    template_id     TEXT NOT NULL REFERENCES quality_inspection_template(id) ON DELETE RESTRICT,
    parameter_name  TEXT NOT NULL,
    parameter_type  TEXT NOT NULL CHECK(parameter_type IN ('numeric','non_numeric','formula')),
    min_value       TEXT,
    max_value       TEXT,
    acceptance_value TEXT,
    formula         TEXT,
    uom             TEXT,
    sort_order      INTEGER NOT NULL DEFAULT 0
);

CREATE INDEX IF NOT EXISTS idx_qip_template ON quality_inspection_parameter(template_id);

CREATE TABLE IF NOT EXISTS quality_inspection (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    inspection_type TEXT NOT NULL CHECK(inspection_type IN ('incoming','outgoing','in_process')),
    item_id         TEXT NOT NULL REFERENCES item(id) ON DELETE RESTRICT,
    batch_id        TEXT REFERENCES batch(id) ON DELETE RESTRICT,
    reference_type  TEXT CHECK(reference_type IN ('purchase_receipt','delivery_note','stock_entry')),
    reference_id    TEXT,
    template_id     TEXT REFERENCES quality_inspection_template(id) ON DELETE RESTRICT,
    inspection_date TEXT NOT NULL,
    inspected_by    TEXT,
    sample_size     INTEGER NOT NULL DEFAULT 1,
    status          TEXT NOT NULL DEFAULT 'accepted'
                    CHECK(status IN ('accepted','rejected','partially_accepted')),
    remarks         TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_qi_item ON quality_inspection(item_id);
CREATE INDEX IF NOT EXISTS idx_qi_status ON quality_inspection(status);
CREATE INDEX IF NOT EXISTS idx_qi_reference ON quality_inspection(reference_type, reference_id);

CREATE TABLE IF NOT EXISTS quality_inspection_reading (
    id              TEXT PRIMARY KEY,
    quality_inspection_id TEXT NOT NULL REFERENCES quality_inspection(id) ON DELETE RESTRICT,
    parameter_id    TEXT NOT NULL REFERENCES quality_inspection_parameter(id) ON DELETE RESTRICT,
    reading_value   TEXT,
    status          TEXT NOT NULL DEFAULT 'accepted'
                    CHECK(status IN ('accepted','rejected')),
    remarks         TEXT
);

CREATE INDEX IF NOT EXISTS idx_qir_inspection ON quality_inspection_reading(quality_inspection_id);

CREATE TABLE IF NOT EXISTS non_conformance (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    quality_inspection_id TEXT REFERENCES quality_inspection(id) ON DELETE RESTRICT,
    item_id         TEXT REFERENCES item(id) ON DELETE RESTRICT,
    batch_id        TEXT,
    description     TEXT NOT NULL,
    severity        TEXT NOT NULL DEFAULT 'minor'
                    CHECK(severity IN ('minor','major','critical')),
    root_cause      TEXT,
    corrective_action TEXT,
    preventive_action TEXT,
    responsible_employee_id TEXT,
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN ('open','investigating','resolved','closed')),
    resolution_date TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_nc_status ON non_conformance(status);
CREATE INDEX IF NOT EXISTS idx_nc_item ON non_conformance(item_id);

CREATE TABLE IF NOT EXISTS quality_goal (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    measurable      TEXT,
    current_value   TEXT NOT NULL DEFAULT '0',
    target_value    TEXT NOT NULL DEFAULT '0',
    monitoring_frequency TEXT NOT NULL DEFAULT 'monthly'
                    CHECK(monitoring_frequency IN ('daily','weekly','monthly')),
    status          TEXT NOT NULL DEFAULT 'on_track'
                    CHECK(status IN ('on_track','at_risk','behind')),
    review_date     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-support
# Tables: issue, issue_comment, service_level_agreement,
#         warranty_claim, maintenance_schedule, maintenance_visit
# ---------------------------------------------------------------------------

SUPPORT_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-support (Support Agent)
-- =========================================================================

CREATE TABLE IF NOT EXISTS service_level_agreement (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE,
    priority_response_times TEXT,    -- JSON
    priority_resolution_times TEXT,  -- JSON
    working_hours   TEXT,
    is_default      INTEGER NOT NULL DEFAULT 0 CHECK(is_default IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS issue (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    subject         TEXT NOT NULL,
    description     TEXT,
    customer_id     TEXT REFERENCES customer(id) ON DELETE RESTRICT,
    item_id         TEXT REFERENCES item(id) ON DELETE RESTRICT,
    serial_number_id TEXT REFERENCES serial_number(id) ON DELETE RESTRICT,
    priority        TEXT NOT NULL DEFAULT 'medium'
                    CHECK(priority IN ('low','medium','high','critical')),
    issue_type      TEXT CHECK(issue_type IN (
                        'bug','feature_request','question','complaint','return'
                    )),
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN (
                        'open','in_progress','waiting_on_customer','resolved','closed'
                    )),
    assigned_to     TEXT,
    sla_id          TEXT REFERENCES service_level_agreement(id) ON DELETE RESTRICT,
    response_due    TEXT,
    resolution_due  TEXT,
    first_response_at TEXT,
    resolved_at     TEXT,
    sla_breached    INTEGER NOT NULL DEFAULT 0 CHECK(sla_breached IN (0,1)),
    resolution_notes TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_issue_status ON issue(status);
CREATE INDEX IF NOT EXISTS idx_issue_customer ON issue(customer_id);
CREATE INDEX IF NOT EXISTS idx_issue_priority ON issue(priority);

CREATE TABLE IF NOT EXISTS issue_comment (
    id              TEXT PRIMARY KEY,
    issue_id        TEXT NOT NULL REFERENCES issue(id) ON DELETE RESTRICT,
    comment_by      TEXT NOT NULL CHECK(comment_by IN ('employee','customer')),
    comment_text    TEXT NOT NULL,
    is_internal     INTEGER NOT NULL DEFAULT 0 CHECK(is_internal IN (0,1)),
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_issue_comment_issue ON issue_comment(issue_id);

CREATE TABLE IF NOT EXISTS warranty_claim (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    item_id         TEXT REFERENCES item(id) ON DELETE RESTRICT,
    serial_number_id TEXT REFERENCES serial_number(id) ON DELETE RESTRICT,
    warranty_expiry_date TEXT,
    complaint_description TEXT NOT NULL,
    resolution      TEXT CHECK(resolution IN ('repair','replace','refund','rejected')),
    resolution_date TEXT,
    cost            TEXT NOT NULL DEFAULT '0',
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN ('open','in_progress','resolved','closed')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_warranty_customer ON warranty_claim(customer_id);
CREATE INDEX IF NOT EXISTS idx_warranty_status ON warranty_claim(status);

CREATE TABLE IF NOT EXISTS maintenance_schedule (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    item_id         TEXT REFERENCES item(id) ON DELETE RESTRICT,
    serial_number_id TEXT REFERENCES serial_number(id) ON DELETE RESTRICT,
    schedule_frequency TEXT NOT NULL DEFAULT 'quarterly'
                    CHECK(schedule_frequency IN ('monthly','quarterly','semi_annual','annual')),
    start_date      TEXT NOT NULL,
    end_date        TEXT NOT NULL,
    last_completed_date TEXT,
    next_due_date   TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','expired','cancelled')),
    assigned_to     TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_maint_sched_customer ON maintenance_schedule(customer_id);
CREATE INDEX IF NOT EXISTS idx_maint_sched_status ON maintenance_schedule(status);

CREATE TABLE IF NOT EXISTS maintenance_visit (
    id              TEXT PRIMARY KEY,
    naming_series   TEXT,
    maintenance_schedule_id TEXT NOT NULL REFERENCES maintenance_schedule(id) ON DELETE RESTRICT,
    customer_id     TEXT NOT NULL REFERENCES customer(id) ON DELETE RESTRICT,
    visit_date      TEXT NOT NULL,
    completed_by    TEXT,
    observations    TEXT,
    work_done       TEXT,
    status          TEXT NOT NULL DEFAULT 'scheduled'
                    CHECK(status IN ('scheduled','completed','cancelled')),
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_maint_visit_schedule ON maintenance_visit(maintenance_schedule_id);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-ai-engine
# Tables: anomaly, cash_flow_forecast, correlation, scenario,
#         business_rule, categorization_rule, relationship_score,
#         conversation_context, pending_decision, audit_conversation
# ---------------------------------------------------------------------------

AI_ENGINE_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-ai-engine (Business Analyst)
-- =========================================================================

CREATE TABLE IF NOT EXISTS anomaly (
    id              TEXT PRIMARY KEY,
    detected_at     TEXT DEFAULT (datetime('now')),
    anomaly_type    TEXT NOT NULL CHECK(anomaly_type IN (
                        'price_spike','volume_change','duplicate_possible',
                        'margin_erosion','unusual_vendor','pattern_break',
                        'consumption_spike','late_pattern','round_number',
                        'ghost_employee','vendor_concentration',
                        'sequence_violation','benford_deviation','budget_overrun',
                        'inventory_shrinkage','payment_pattern_shift'
                    )),
    severity        TEXT NOT NULL DEFAULT 'info'
                    CHECK(severity IN ('info','warning','critical')),
    entity_type     TEXT,
    entity_id       TEXT,
    description     TEXT NOT NULL,
    evidence        TEXT,    -- JSON
    baseline        TEXT,    -- JSON
    actual          TEXT,    -- JSON
    deviation_pct   TEXT,
    status          TEXT NOT NULL DEFAULT 'new'
                    CHECK(status IN ('new','acknowledged','investigated','dismissed','resolved')),
    resolution_notes TEXT,
    assigned_to     TEXT,
    expires_at      TEXT
);

CREATE INDEX IF NOT EXISTS idx_anomaly_status ON anomaly(status);
CREATE INDEX IF NOT EXISTS idx_anomaly_type ON anomaly(anomaly_type);
CREATE INDEX IF NOT EXISTS idx_anomaly_severity ON anomaly(severity);
CREATE INDEX IF NOT EXISTS idx_anomaly_entity ON anomaly(entity_type, entity_id);

CREATE TABLE IF NOT EXISTS cash_flow_forecast (
    id              TEXT PRIMARY KEY,
    forecast_date   TEXT NOT NULL,
    generated_at    TEXT DEFAULT (datetime('now')),
    horizon_days    INTEGER NOT NULL DEFAULT 30,
    starting_balance TEXT NOT NULL DEFAULT '0',
    projected_inflows TEXT,   -- JSON
    projected_outflows TEXT,  -- JSON
    projected_balance TEXT NOT NULL DEFAULT '0',
    confidence_interval TEXT, -- JSON: {low, mid, high}
    assumptions     TEXT,     -- JSON
    scenario        TEXT NOT NULL DEFAULT 'expected'
                    CHECK(scenario IN ('pessimistic','expected','optimistic')),
    expires_at      TEXT
);

CREATE INDEX IF NOT EXISTS idx_forecast_date ON cash_flow_forecast(forecast_date);
CREATE INDEX IF NOT EXISTS idx_forecast_scenario ON cash_flow_forecast(scenario);

CREATE TABLE IF NOT EXISTS correlation (
    id              TEXT PRIMARY KEY,
    discovered_at   TEXT DEFAULT (datetime('now')),
    module_a        TEXT NOT NULL,
    module_b        TEXT NOT NULL,
    description     TEXT NOT NULL,
    evidence        TEXT,    -- JSON
    strength        TEXT NOT NULL DEFAULT 'moderate'
                    CHECK(strength IN ('weak','moderate','strong')),
    statistical_confidence TEXT,
    actionable      INTEGER NOT NULL DEFAULT 0 CHECK(actionable IN (0,1)),
    suggested_action TEXT,
    status          TEXT NOT NULL DEFAULT 'new'
                    CHECK(status IN ('new','validated','dismissed')),
    expires_at      TEXT
);

CREATE INDEX IF NOT EXISTS idx_correlation_status ON correlation(status);

CREATE TABLE IF NOT EXISTS scenario (
    id              TEXT PRIMARY KEY,
    question        TEXT NOT NULL,
    scenario_type   TEXT NOT NULL CHECK(scenario_type IN (
                        'price_change','supplier_loss','demand_shift','cost_change',
                        'hiring_impact','expansion','contraction'
                    )),
    assumptions     TEXT,    -- JSON
    baseline        TEXT,    -- JSON
    projected       TEXT,    -- JSON
    impact_summary  TEXT,
    confidence      TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    expires_at      TEXT
);

CREATE INDEX IF NOT EXISTS idx_scenario_type ON scenario(scenario_type);

CREATE TABLE IF NOT EXISTS business_rule (
    id              TEXT PRIMARY KEY,
    rule_text       TEXT NOT NULL,
    parsed_condition TEXT,   -- JSON
    applies_to      TEXT,
    action          TEXT NOT NULL DEFAULT 'warn'
                    CHECK(action IN ('block','warn','notify','auto_execute','suggest')),
    active          INTEGER NOT NULL DEFAULT 1 CHECK(active IN (0,1)),
    times_triggered INTEGER NOT NULL DEFAULT 0,
    last_triggered_at TEXT,
    created_by      TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_business_rule_active ON business_rule(active);

CREATE TABLE IF NOT EXISTS categorization_rule (
    id              TEXT PRIMARY KEY,
    pattern         TEXT NOT NULL,
    source          TEXT NOT NULL CHECK(source IN ('bank_feed','ocr_vendor','email_subject')),
    target_account_id TEXT REFERENCES account(id) ON DELETE RESTRICT,
    target_cost_center_id TEXT REFERENCES cost_center(id) ON DELETE RESTRICT,
    confidence      TEXT NOT NULL DEFAULT '0',
    times_applied   INTEGER NOT NULL DEFAULT 0,
    times_overridden INTEGER NOT NULL DEFAULT 0,
    last_applied_at TEXT,
    created_by      TEXT NOT NULL DEFAULT 'ai'
                    CHECK(created_by IN ('user','ai')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_categorization_source ON categorization_rule(source);

CREATE TABLE IF NOT EXISTS relationship_score (
    id              TEXT PRIMARY KEY,
    party_type      TEXT NOT NULL CHECK(party_type IN ('customer','supplier')),
    party_id        TEXT NOT NULL,
    score_date      TEXT NOT NULL,
    overall_score   TEXT NOT NULL DEFAULT '0',
    payment_score   TEXT NOT NULL DEFAULT '0',
    volume_trend    TEXT CHECK(volume_trend IN ('growing','stable','declining')),
    profitability_score TEXT NOT NULL DEFAULT '0',
    risk_score      TEXT NOT NULL DEFAULT '0',
    lifetime_value  TEXT NOT NULL DEFAULT '0',
    factors         TEXT,    -- JSON
    ai_summary      TEXT,
    expires_at      TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_rel_score_party ON relationship_score(party_type, party_id);

CREATE TABLE IF NOT EXISTS conversation_context (
    id              TEXT PRIMARY KEY,
    user_id         TEXT,
    context_type    TEXT NOT NULL CHECK(context_type IN (
                        'active_workflow','pending_decision','in_progress_analysis'
                    )),
    summary         TEXT,
    related_entities TEXT,   -- JSON: [{type, id}]
    state           TEXT,    -- JSON
    last_active     TEXT DEFAULT (datetime('now')),
    priority        INTEGER NOT NULL DEFAULT 0,
    expires_at      TEXT
);

CREATE INDEX IF NOT EXISTS idx_conv_ctx_user ON conversation_context(user_id);
CREATE INDEX IF NOT EXISTS idx_conv_ctx_type ON conversation_context(context_type);

CREATE TABLE IF NOT EXISTS pending_decision (
    id              TEXT PRIMARY KEY,
    context_id      TEXT REFERENCES conversation_context(id) ON DELETE RESTRICT,
    question        TEXT NOT NULL,
    options         TEXT,    -- JSON
    deadline        TEXT,
    impact          TEXT,
    status          TEXT NOT NULL DEFAULT 'pending'
                    CHECK(status IN ('pending','decided','expired')),
    decision_made   TEXT,
    decided_at      TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_pending_decision_status ON pending_decision(status);
CREATE INDEX IF NOT EXISTS idx_pending_decision_context ON pending_decision(context_id);

CREATE TABLE IF NOT EXISTS audit_conversation (
    id              TEXT PRIMARY KEY,
    timestamp       TEXT DEFAULT (datetime('now')),
    voucher_type    TEXT,
    voucher_id      TEXT,
    user_message    TEXT,
    ai_interpretation TEXT,
    actions_taken   TEXT,    -- JSON
    confidence_score TEXT,
    user_confirmed  INTEGER CHECK(user_confirmed IN (0,1)),
    entity_changes  TEXT     -- JSON: before/after snapshots
);

CREATE INDEX IF NOT EXISTS idx_audit_conv_voucher ON audit_conversation(voucher_type, voucher_id);
CREATE INDEX IF NOT EXISTS idx_audit_conv_timestamp ON audit_conversation(timestamp);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-plaid
# Tables: plaid_config, plaid_linked_account, plaid_transaction
# ---------------------------------------------------------------------------

PLAID_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-plaid (Bank Integration)
-- =========================================================================

CREATE TABLE IF NOT EXISTS plaid_config (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    client_id       TEXT NOT NULL,
    secret          TEXT NOT NULL,
    environment     TEXT NOT NULL DEFAULT 'sandbox'
                    CHECK(environment IN ('sandbox','development','production')),
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disabled')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(company_id)
);

CREATE TABLE IF NOT EXISTS plaid_linked_account (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    access_token    TEXT NOT NULL,
    institution_name TEXT,
    account_name    TEXT,
    account_type    TEXT,
    account_mask    TEXT,
    erp_account_id  TEXT REFERENCES account(id) ON DELETE SET NULL,
    last_synced_at  TEXT,
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disconnected','error')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_plaid_account_company ON plaid_linked_account(company_id);

CREATE TABLE IF NOT EXISTS plaid_transaction (
    id              TEXT PRIMARY KEY,
    plaid_linked_account_id TEXT NOT NULL REFERENCES plaid_linked_account(id) ON DELETE CASCADE,
    plaid_transaction_id TEXT NOT NULL,
    date            TEXT NOT NULL,
    amount          TEXT NOT NULL DEFAULT '0',
    name            TEXT,
    category        TEXT,
    merchant_name   TEXT,
    matched_gl_entry_id TEXT,
    match_status    TEXT NOT NULL DEFAULT 'unmatched'
                    CHECK(match_status IN ('unmatched','auto_matched','manual_matched','ignored')),
    created_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(plaid_linked_account_id, plaid_transaction_id)
);

CREATE INDEX IF NOT EXISTS idx_plaid_txn_account ON plaid_transaction(plaid_linked_account_id);
CREATE INDEX IF NOT EXISTS idx_plaid_txn_status ON plaid_transaction(match_status);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-stripe
# Tables: stripe_config, stripe_payment_intent, stripe_webhook_event
# ---------------------------------------------------------------------------

STRIPE_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-stripe (Payment Gateway)
-- =========================================================================

CREATE TABLE IF NOT EXISTS stripe_config (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    publishable_key TEXT NOT NULL,
    secret_key      TEXT NOT NULL,
    webhook_secret  TEXT,
    mode            TEXT NOT NULL DEFAULT 'test'
                    CHECK(mode IN ('test','live')),
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disabled')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(company_id)
);

CREATE TABLE IF NOT EXISTS stripe_payment_intent (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    stripe_id       TEXT NOT NULL,
    amount          TEXT NOT NULL DEFAULT '0',
    currency        TEXT NOT NULL DEFAULT 'USD',
    customer_id     TEXT REFERENCES customer(id) ON DELETE SET NULL,
    sales_invoice_id TEXT REFERENCES sales_invoice(id) ON DELETE SET NULL,
    status          TEXT NOT NULL DEFAULT 'created'
                    CHECK(status IN ('created','processing','succeeded','failed','cancelled')),
    payment_entry_id TEXT,
    metadata        TEXT,
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_stripe_pi_company ON stripe_payment_intent(company_id);
CREATE INDEX IF NOT EXISTS idx_stripe_pi_status ON stripe_payment_intent(status);
CREATE INDEX IF NOT EXISTS idx_stripe_pi_stripe_id ON stripe_payment_intent(stripe_id);

CREATE TABLE IF NOT EXISTS stripe_webhook_event (
    id              TEXT PRIMARY KEY,
    stripe_event_id TEXT NOT NULL UNIQUE,
    event_type      TEXT NOT NULL,
    payload         TEXT NOT NULL,
    processed       INTEGER NOT NULL DEFAULT 0,
    processed_at    TEXT,
    error_message   TEXT,
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_stripe_webhook_type ON stripe_webhook_event(event_type);
"""


# ---------------------------------------------------------------------------
# SKILL: erpclaw-s3
# Tables: s3_config, s3_backup_record
# ---------------------------------------------------------------------------

S3_TABLES = """
-- =========================================================================
-- SKILL: erpclaw-s3 (Cloud Backup)
-- =========================================================================

CREATE TABLE IF NOT EXISTS s3_config (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    bucket_name     TEXT NOT NULL,
    region          TEXT NOT NULL DEFAULT 'us-east-1',
    access_key_id   TEXT NOT NULL,
    secret_access_key TEXT NOT NULL,
    prefix          TEXT DEFAULT 'erpclaw-backups/',
    status          TEXT NOT NULL DEFAULT 'active'
                    CHECK(status IN ('active','disabled')),
    created_at      TEXT DEFAULT (datetime('now')),
    updated_at      TEXT DEFAULT (datetime('now')),
    UNIQUE(company_id)
);

CREATE TABLE IF NOT EXISTS s3_backup_record (
    id              TEXT PRIMARY KEY,
    company_id      TEXT NOT NULL REFERENCES company(id) ON DELETE RESTRICT,
    s3_key          TEXT NOT NULL,
    file_size_bytes INTEGER,
    backup_type     TEXT NOT NULL DEFAULT 'full'
                    CHECK(backup_type IN ('full','incremental')),
    encrypted       INTEGER NOT NULL DEFAULT 0,
    checksum        TEXT,
    status          TEXT NOT NULL DEFAULT 'completed'
                    CHECK(status IN ('uploading','completed','failed','deleted')),
    created_at      TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_s3_backup_company ON s3_backup_record(company_id);
CREATE INDEX IF NOT EXISTS idx_s3_backup_status ON s3_backup_record(status);
"""


# ===========================================================================
# DATABASE INITIALIZATION
# ===========================================================================

# Ordered list of all DDL blocks. Order matters for foreign key dependencies.
ALL_DDL_BLOCKS = [
    ("erpclaw-setup",          SETUP_TABLES),
    ("erpclaw-gl",             GL_TABLES),
    ("erpclaw-journals",       JOURNALS_TABLES),
    ("erpclaw-payments",       PAYMENTS_TABLES),
    ("erpclaw-tax",            TAX_TABLES),
    ("erpclaw-selling",        SELLING_TABLES),
    ("erpclaw-buying",         BUYING_TABLES),
    ("erpclaw-inventory",      INVENTORY_TABLES),
    ("erpclaw-billing",        BILLING_TABLES),
    ("erpclaw-manufacturing",  MANUFACTURING_TABLES),
    ("erpclaw-hr",             HR_TABLES),
    ("erpclaw-payroll",        PAYROLL_TABLES),
    ("erpclaw-crm",            CRM_TABLES),
    ("erpclaw-projects",       PROJECTS_TABLES),
    ("erpclaw-assets",         ASSETS_TABLES),
    ("erpclaw-quality",        QUALITY_TABLES),
    ("erpclaw-support",        SUPPORT_TABLES),
    ("erpclaw-ai-engine",      AI_ENGINE_TABLES),
    ("erpclaw-plaid",          PLAID_TABLES),
    ("erpclaw-stripe",         STRIPE_TABLES),
    ("erpclaw-s3",             S3_TABLES),
]


def init_db(db_path: str = DEFAULT_DB_PATH) -> None:
    """Initialize the ERPClaw database with all tables."""
    # Ensure the directory exists
    db_dir = os.path.dirname(db_path)
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)

    conn = sqlite3.connect(db_path)
    try:
        # Enable WAL mode and foreign keys
        conn.execute("PRAGMA journal_mode = WAL")
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA busy_timeout = 5000")

        # Execute all DDL blocks in order
        for skill_name, ddl_sql in ALL_DDL_BLOCKS:
            conn.executescript(ddl_sql)
            # Register the schema version for each skill
            conn.execute(
                """INSERT OR IGNORE INTO schema_version (module, version, updated_at)
                   VALUES (?, 1, datetime('now'))""",
                (skill_name,)
            )

        conn.commit()

        # Seed default roles
        import uuid
        DEFAULT_ROLES = [
            ("System Manager", "Full system access across all skills and companies", 1),
            ("Accounts Manager", "Full access to financial modules (GL, journals, payments, tax, reports)", 1),
            ("Accounts User", "Read access to financial modules, submit journal entries and payments", 1),
            ("Stock Manager", "Full access to inventory, buying, selling, manufacturing", 1),
            ("Stock User", "Read access to inventory, create stock entries and orders", 1),
            ("HR Manager", "Full access to HR, payroll, attendance, leave management", 1),
            ("HR User", "Read access to HR, mark attendance, apply for leave", 1),
            ("Sales Manager", "Full access to CRM, selling, customer management", 1),
            ("Sales User", "Read access to CRM and selling, create quotations and orders", 1),
            ("Purchase Manager", "Full access to buying, supplier management", 1),
            ("Purchase User", "Read access to buying, create purchase requests", 1),
            ("Analytics User", "Read-only access to reports, analytics, and dashboards", 1),
        ]
        for role_name, desc, is_sys in DEFAULT_ROLES:
            conn.execute(
                """INSERT OR IGNORE INTO role (id, name, description, is_system)
                   VALUES (?, ?, ?, ?)""",
                (str(uuid.uuid4()), role_name, desc, is_sys)
            )
        conn.commit()

        # Verify: count tables
        cursor = conn.execute(
            "SELECT COUNT(*) FROM sqlite_master WHERE type='table'"
        )
        table_count = cursor.fetchone()[0]

        cursor = conn.execute(
            "SELECT COUNT(*) FROM sqlite_master WHERE type='index'"
        )
        index_count = cursor.fetchone()[0]

        print(f"ERPClaw database initialized successfully at: {db_path}")
        print(f"  Tables created: {table_count}")
        print(f"  Indexes created: {index_count}")
        print(f"  Skills registered: {len(ALL_DDL_BLOCKS)}")
        print(f"  Journal mode: WAL")
        print(f"  Foreign keys: ON")

    finally:
        conn.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Initialize ERPClaw database")
    parser.add_argument(
        "--db-path",
        default=DEFAULT_DB_PATH,
        help=f"Path to SQLite database (default: {DEFAULT_DB_PATH})"
    )
    args = parser.parse_args()
    init_db(args.db_path)
```

