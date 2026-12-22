---
name: starling-bank
description: Manage Starling Bank accounts via the starling-bank-mcp server. Check balances, list transactions, create payees, make payments, manage savings goals, and track spending. Use when the user asks about their bank balance, transactions, payments, savings, direct debits, standing orders, or any Starling Bank operation. Requires the starling-bank-mcp npm package and a Starling personal access token.
---

# Starling Bank

Manage Starling Bank accounts through mcporter + starling-bank-mcp.

## Setup

### 1. Install the MCP server

```bash
npm i -g starling-bank-mcp
```

### 2. Get a Personal Access Token

Create one at https://developer.starlingbank.com/ (Personal Access Token with required scopes).

### 3. Configure mcporter

```bash
mcporter config add starling \
  --command "node $(npm root -g)/starling-bank-mcp/dist/main.js" \
  --env STARLING_BANK_ACCESS_TOKEN="YOUR_TOKEN"
```

### 4. Verify

```bash
mcporter list starling --schema
```

## Quick Reference

### Account basics

```bash
# List accounts (get accountUid and default categoryUid)
mcporter call starling.accounts_list

# Get balance
mcporter call starling.account_balance_get accountUid=ACCOUNT_UID

# Get account holder info
mcporter call starling.account_holder_get

# Get sort code / account number
mcporter call starling.account_identifiers_get accountUid=ACCOUNT_UID
```

### Transactions

```bash
# List transactions (ISO 8601 timestamps required)
mcporter call starling.transactions_list \
  accountUid=ACCOUNT_UID \
  categoryUid=CATEGORY_UID \
  minTransactionTimestamp=2026-01-01T00:00:00.000Z \
  maxTransactionTimestamp=2026-01-31T23:59:59.999Z

# Get single transaction detail
mcporter call starling.feed_item_get \
  accountUid=ACCOUNT_UID \
  categoryUid=CATEGORY_UID \
  feedItemUid=FEED_ITEM_UID
```

### Payments

```bash
# List payees
mcporter call starling.payees_list

# Create payee
mcporter call starling.payee_create \
  payeeName="John Smith" \
  payeeType=INDIVIDUAL \
  accountIdentifier=12345678 \
  bankIdentifier=608371 \
  bankIdentifierType=SORT_CODE \
  countryCode=GB

# Make payment (amount in minor units / pence)
mcporter call starling.payment_create \
  accountUid=ACCOUNT_UID \
  categoryUid=CATEGORY_UID \
  destinationPayeeAccountUid=PAYEE_ACCOUNT_UID \
  reference="Payment ref" \
  --args '{"amount":{"currency":"GBP","minorUnits":1000}}'
```

### Savings Goals

```bash
# List goals
mcporter call starling.savings_goals_list accountUid=ACCOUNT_UID

# Create goal
mcporter call starling.savings_goal_create \
  accountUid=ACCOUNT_UID name="Emergency Fund" currency=GBP \
  --args '{"target":{"currency":"GBP","minorUnits":100000}}'

# Deposit into goal
mcporter call starling.savings_goal_deposit \
  accountUid=ACCOUNT_UID savingsGoalUid=GOAL_UID \
  --args '{"amount":{"currency":"GBP","minorUnits":5000}}'

# Withdraw from goal
mcporter call starling.savings_goal_withdraw \
  accountUid=ACCOUNT_UID savingsGoalUid=GOAL_UID \
  --args '{"amount":{"currency":"GBP","minorUnits":5000}}'
```

### Other

```bash
# Direct debits
mcporter call starling.direct_debits_list accountUid=ACCOUNT_UID

# Standing orders
mcporter call starling.standing_orders_list \
  accountUid=ACCOUNT_UID categoryUid=CATEGORY_UID

# Cards
mcporter call starling.cards_list

# Lock/unlock card
mcporter call starling.card_lock_update cardUid=CARD_UID enabled=false
```

## Workflow: First-Time Setup

1. Run `accounts_list` to get `accountUid` and `defaultCategory` (categoryUid)
2. Save these IDs — they're needed for most operations
3. Run `account_balance_get` to verify access works
4. Store account details in your memory/config for future use

## Notes

- All amounts are in **minor units** (pence). £10.50 = 1050
- Timestamps must be **ISO 8601** format: `2026-02-17T00:00:00.000Z`
- `categoryUid` = the `defaultCategory` from `accounts_list` for main account transactions
- Balance fields: `clearedBalance` (settled), `effectiveBalance` (including pending)
- See [references/api-details.md](references/api-details.md) for full tool schemas

## [Additional Markdown]

### references/api-details.md

# Starling Bank API Details

## Available Tools (24 total)

### Account Management
| Tool | Description |
|------|------------|
| `accounts_list` | List all accounts for the account holder |
| `account_balance_get` | Get cleared and effective balance |
| `account_holder_get` | Get account holder personal details |
| `account_identifiers_get` | Get sort code, account number, BIC, IBAN |

### Transactions
| Tool | Description |
|------|------------|
| `transactions_list` | List feed items for a date range (requires accountUid, categoryUid, min/max timestamps) |
| `feed_item_get` | Get single transaction with attachments |
| `feed_item_spending_category_update` | Recategorise a transaction |
| `feed_item_note_update` | Add/update a note on a transaction |
| `feed_item_attachment_upload` | Attach a file (image/PDF) to a transaction |
| `feed_item_attachment_download` | Download an attachment (returns base64) |

### Payments
| Tool | Description |
|------|------------|
| `payees_list` | List all saved payees |
| `payee_create` | Create a new payee (INDIVIDUAL or BUSINESS) |
| `payee_delete` | Delete a payee |
| `payment_create` | Send money to a payee |

### Savings Goals
| Tool | Description |
|------|------------|
| `savings_goals_list` | List all savings goals |
| `savings_goal_create` | Create a new goal (optional target amount) |
| `savings_goal_update` | Update goal name/target |
| `savings_goal_delete` | Delete a goal |
| `savings_goal_deposit` | Move money into a goal |
| `savings_goal_withdraw` | Move money out of a goal |

### Direct Debits & Standing Orders
| Tool | Description |
|------|------------|
| `direct_debits_list` | List all direct debit mandates |
| `standing_orders_list` | List all standing orders |

### Cards
| Tool | Description |
|------|------------|
| `cards_list` | List all cards |
| `card_lock_update` | Enable or disable (lock/unlock) a card |

## Amount Format

All monetary amounts use this structure:
```json
{
  "currency": "GBP",
  "minorUnits": 1050
}
```
`minorUnits` = pence. So £10.50 = 1050, £1.00 = 100.

## Common Patterns

### Get balance in pounds
Response `effectiveBalance.minorUnits` / 100 = balance in £.

### Transaction date ranges
Both `minTransactionTimestamp` and `maxTransactionTimestamp` are required.
Format: ISO 8601 with timezone, e.g. `2026-02-01T00:00:00.000Z`

### Payee types
- `INDIVIDUAL` — personal accounts
- `BUSINESS` — business accounts

### Bank identifier types
- `SORT_CODE` — UK sort code (6 digits)
- `SWIFT_BIC` — international SWIFT/BIC code


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gpunter",
  "slug": "starling-bank",
  "displayName": "Starling Bank",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771370540859,
    "commit": "https://github.com/openclaw/skills/commit/5c912144e44da73f562c700335919a4206c9a57d"
  },
  "history": []
}
```

