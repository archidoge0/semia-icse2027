---
name: ynab-api
description: YNAB (You Need A Budget) comprehensive budget management with automated tracking, goal monitoring, spending analysis, and daily budget check reports. Ready-to-use scripts included.
user-invocable: true
metadata: {"clawdbot":{"emoji":"💰","requires":{"env":["YNAB_API_KEY","YNAB_BUDGET_ID"]}}}
---

# YNAB Budget Management

Complete YNAB budget automation toolkit with best practices, automated monitoring, and ready-to-use helper scripts.

## ✨ Features

- 📊 **Goal Progress Tracking** - Monitor category goals with visual progress bars
- 📅 **Scheduled Transaction Alerts** - Never miss upcoming bills
- 💰 **Age of Money Monitoring** - Track financial stability
- 📈 **Month-over-Month Analysis** - Compare spending trends
- ⚠️ **Overspending Alerts** - Get notified when exceeding budgets
- 🔄 **Automated Daily Check** - Morning budget summary via WhatsApp/Telegram
- 🎯 **Smart Categorization** - Learn from transaction history
- 💸 **Real Transfer Support** - Properly linked account transfers

## 🚀 Quick Start

This skill provides best practices for managing YNAB budgets via API, including transaction categorization, data consistency, and automated workflows.

## 📋 Installation & Setup

### 1. Get Your YNAB API Key

1. Go to https://app.ynab.com/settings/developer
2. Click "New Token" and copy your Personal Access Token
3. Get your Budget ID from the YNAB URL (e.g., `https://app.ynab.com/abc123...` → `abc123...`)

### 2. Configure the Skill

Create config file at `~/.config/ynab/config.json`:

```json
{
  "api_key": "YOUR_YNAB_TOKEN_HERE",
  "budget_id": "YOUR_BUDGET_ID_HERE"
}
```

Or set environment variables:
```bash
export YNAB_API_KEY="your_token"
export YNAB_BUDGET_ID="your_budget_id"
```

### 3. Set Up Automated Reports (Recommended)

**🚀 ONE-COMMAND SETUP:**

```bash
/home/node/clawd/skills/ynab-api/scripts/setup-automation.sh
```

This interactive script creates all recommended cron jobs:
- ✅ **Daily Budget Check** (7:15 AM) - Age of Money, upcoming bills, alerts
- ✅ **Weekly Spending Review** (Monday 8:00 AM) - Month comparison
- ✅ **Mid-Month Goal Check** (15th, 9:00 AM) - Category goals progress
- ✅ **Upcoming Bills Alert** (10:00 AM daily) - Next 2 days transactions

**Preview changes first:**
```bash
/home/node/clawd/skills/ynab-api/scripts/setup-automation.sh --dry-run
```

**Manual setup (alternative):**

If you prefer to create cron jobs manually:

```bash
openclaw cron add --name "Daily Budget Check" \
  --schedule "15 7 * * *" \
  --session isolated \
  --model gemini-flash \
  --delivery announce \
  --task "Run YNAB daily budget check and send via WhatsApp"
```

### 4. Test Your Setup

Run a quick test:
```bash
/home/node/clawd/skills/ynab-api/scripts/goals-progress.sh
```

If you see your budget goals, you're all set! 🎉

## Core Best Practices

### 1. Always Categorize Immediately

**Never** create transactions without a category. Uncategorized transactions break budget tracking.

When adding a transaction, categorize it at creation time—don't defer.

### 2. Check Transaction History for Unknown Merchants

When you encounter an unfamiliar merchant/payee:

1. Search YNAB for past transactions with the same payee name
2. Use the same category as previous transactions
3. Maintain consistency with historical categorization

**Why**: This preserves categorization consistency and reduces user interruptions.

Example:
```bash
# Search for past transactions by payee
curl -s "https://api.ynab.com/v1/budgets/$BUDGET_ID/transactions" \
  -H "Authorization: Bearer $API_KEY" | \
  jq '.data.transactions[] | select(.payee_name | contains("MERCHANT_NAME"))'
```

### 3. Check for Pending Transactions Before Adding

Before creating a new transaction:
1. Check if an unapproved transaction already exists for the same amount
2. If found → approve it and update payee/memo if needed
3. If not found → create new transaction

**Why**: Avoids duplicates from imported bank transactions.

### 4. Use Milliunits for Amounts

YNAB API uses **milliunits** for all amounts:
- €10.00 = `10000` (positive for income)
- -€10.00 = `-10000` (negative for expenses)

**Always** divide by 1000 when displaying, multiply by 1000 when submitting.

### 5. Monthly Expense Calculation

When calculating monthly spending:
- Only count transactions with `amount < 0` (actual expenses)
- Consider excluding non-discretionary categories like:
  - Tax payments (mandatory, not spending choices)
  - Advances/reimbursements (temporary, not true expenses)
  - Uncategorized (often transfers/investments)
  - Extraordinary one-time expenses (if tracking discretionary budget)

**Note**: Exclusion rules depend on your budget goals. Configure your specific exclusions in a local config or notes file.

### 6. Handle Split Transactions

Transactions with category "Split" contain `subtransactions`.

**Never** show "Split" as a category in reports—always expand to subcategories:

```bash
# For each split transaction
if [ "$category_name" = "Split" ]; then
  for subtx in subtransactions; do
    echo "$subtx.category_name: $subtx.amount"
  done
fi
```

### 7. Transfer Transactions (CRITICAL)

**⚠️ IMPORTANT**: To create a **real** transfer that YNAB recognizes as linked transactions between accounts, you MUST use the account's `transfer_payee_id`, NOT a payee name.

#### How Transfers Work

Each account has a special field `transfer_payee_id` - this is the payee ID that represents transfers TO that account.

**✅ CORRECT - Real Transfer**:
```bash
# Transfer from Account A to Account B
# Get Account B's transfer_payee_id first, then:
curl -X POST "$YNAB_API/budgets/$BUDGET_ID/transactions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"transaction\": {
      \"account_id\": \"ACCOUNT_A_ID\",
      \"date\": \"2026-02-21\",
      \"amount\": -50000,
      \"payee_id\": \"ACCOUNT_B_TRANSFER_PAYEE_ID\",
      \"approved\": true
    }
  }"
```

**❌ WRONG - NOT a Real Transfer**:
```bash
# Using payee_name creates a regular transaction, NOT a transfer
"payee_name": "Transfer: To Account B"  # YNAB won't link this
```

#### Getting Transfer Payee IDs

Get all accounts with their transfer_payee_id:
```bash
curl "$YNAB_API/budgets/$BUDGET_ID/accounts" \
  -H "Authorization: Bearer $API_KEY" | \
  jq -r '.data.accounts[] | "\(.name): \(.transfer_payee_id)"'
```

Store these IDs in your personal config (TOOLS.md or local config file) for quick reference.

#### What Happens When Done Correctly

When you use `transfer_payee_id`:
- YNAB creates **two linked transactions** (one in each account)
- The matching transaction appears automatically in the destination account
- Both transactions are marked as transfers (not regular expenses/income)
- Category is automatically set to "Transfer" (no budget impact)
- Deleting one side deletes both

#### Common Transfer Mistakes

1. **Using payee_name** → Creates regular transaction, not a transfer
2. **Manually creating both sides** → Creates duplicates instead of linked pair
3. **Setting a category** → Transfers shouldn't have categories (YNAB ignores it)
4. **Wrong transfer_payee_id** → Transfer goes to wrong account

#### Transfer vs. Regular Transaction

| Transfer (payee_id = transfer_payee_id) | Regular Transaction (payee_name) |
|----------------------------------------|----------------------------------|
| Two linked transactions created        | Single transaction              |
| Automatically categorized as Transfer  | Needs category                  |
| No budget impact                       | Affects budget                  |
| Both sides auto-reconcile              | Manual reconciliation           |

## Common Account IDs Structure

Store account IDs in config (example structure):
```json
{
  "accounts": {
    "primary_checking": "UUID-HERE",
    "savings": "UUID-HERE",
    "cash": "UUID-HERE"
  },
  "default_account": "primary_checking"
}
```

**Never** hardcode account IDs in scripts—use config references.

## Common Operations

### Add Transaction

```bash
YNAB_API="https://api.ynab.com/v1"

curl -X POST "$YNAB_API/budgets/$BUDGET_ID/transactions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"transaction\": {
      \"account_id\": \"$ACCOUNT_ID\",
      \"date\": \"2026-02-21\",
      \"amount\": -10000,
      \"payee_name\": \"Coffee Shop\",
      \"category_id\": \"$CATEGORY_ID\",
      \"memo\": \"Morning coffee\",
      \"approved\": true
    }
  }"
```

### Create Transfer Between Accounts

```bash
# Step 1: Get destination account's transfer_payee_id
DEST_ACCOUNT_NAME="Savings"
TRANSFER_PAYEE_ID=$(curl -s "$YNAB_API/budgets/$BUDGET_ID/accounts" \
  -H "Authorization: Bearer $API_KEY" | \
  jq -r ".data.accounts[] | select(.name == \"$DEST_ACCOUNT_NAME\") | .transfer_payee_id")

# Step 2: Create transfer transaction
curl -X POST "$YNAB_API/budgets/$BUDGET_ID/transactions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"transaction\": {
      \"account_id\": \"$SOURCE_ACCOUNT_ID\",
      \"date\": \"2026-02-21\",
      \"amount\": -50000,
      \"payee_id\": \"$TRANSFER_PAYEE_ID\",
      \"memo\": \"Monthly savings transfer\",
      \"approved\": true
    }
  }"

# YNAB will automatically create the matching transaction in the destination account
```

**Important**: Only create ONE transaction - YNAB creates the matching side automatically.

### Search Transactions

```bash
# Get transactions since date
curl "$YNAB_API/budgets/$BUDGET_ID/transactions?since_date=2026-02-01" \
  -H "Authorization: Bearer $API_KEY"

# Filter by payee (client-side with jq)
... | jq '.data.transactions[] | select(.payee_name | contains("Coffee"))'
```

### Get Categories

```bash
curl "$YNAB_API/budgets/$BUDGET_ID/categories" \
  -H "Authorization: Bearer $API_KEY" | \
  jq '.data.category_groups[].categories[] | {id, name}'
```

## Monthly Spending Report

To calculate monthly spending:

1. Get all transactions for the month
2. Filter: `amount < 0` (expenses only)
3. Exclude configured non-discretionary categories (taxes, transfers, etc.)
4. Expand Split transactions into subcategories
5. Sum by category or total

**Tip**: Consider separating small recurring expenses from large one-time purchases for better budget analysis.

## 🛠️ Available Scripts

All scripts are in `/skills/ynab-api/scripts/` and ready to use.

### `setup-automation.sh [--dry-run]`
**⭐ START HERE** - One-command automation setup.

```bash
./setup-automation.sh          # Interactive setup
./setup-automation.sh --dry-run # Preview changes
```

Creates all recommended cron jobs:
- Daily Budget Check (7:15 AM)
- Weekly Spending Review (Monday 8 AM)  
- Mid-Month Goal Check (15th at 9 AM)
- Upcoming Bills Alert (10 AM daily)

**What it does:**
1. Validates YNAB config exists
2. Prompts for your WhatsApp number
3. Creates 4 automation cron jobs
4. Confirms successful setup

**This is the recommended way to get started!**

### `goals-progress.sh [month]`
Shows visual progress bars for all category goals.

```bash
./goals-progress.sh          # Current month
./goals-progress.sh 2026-01  # Specific month
```

**Example output:**
```
📊 PROGRESSI OBIETTIVI - 2026-02-01

Palestra 🏋️♂️:
  ████░░░░░░ 8% (€22/€270) 🟢

Salute ⚕️:
  ████████░░ 43% (€261/€500) 🟡

Mangiare Fuori 🍝:
  ██████████ 119% (€178/€150) 🔴
```

### `scheduled-upcoming.sh [days]`
Lists upcoming scheduled transactions.

```bash
./scheduled-upcoming.sh     # Next 7 days
./scheduled-upcoming.sh 30  # Next 30 days
```

**Example output:**
```
📅 TRANSAZIONI PROGRAMMATE - Prossimi 7 giorni

2026-03-01 💸 Lisa Valent: €-42.18 - Spotify
2026-03-02 💸 Andrea Schiffo: €-84.36 - Spotify lui e moglie
---
TOTALE: €-126.54
```

### `month-comparison.sh [month1] [month2]`
Compares spending between two months.

```bash
./month-comparison.sh                    # Current vs last month
./month-comparison.sh 2026-02 2026-01    # Specific months
```

**Example output:**
```
📊 CONFRONTO SPESE
2026-02-01 vs 2026-01-01

Casa 🏠: €1,241 (era €450) ⚠️ +176%
Mangiare Fuori 🍝: €178 (era €120) ↗️ +48%
Palestra 🏋️♂️: €100 (era €100) = 0%
---
TOTALE 2026-02: €5,298
TOTALE 2026-01: €3,450
Differenza: +€1,848 (+53.6%)
```

### `transfer.sh SOURCE_ACCOUNT DEST_ACCOUNT AMOUNT DATE [MEMO]`
Creates a proper linked transfer between accounts.

```bash
./transfer.sh abc-123 "Savings" 100.50 2026-02-21 "Monthly savings"
```

**Important**: Uses `transfer_payee_id` for real transfers recognized by YNAB.

### `daily-budget-check.sh`
Comprehensive morning budget report (designed for cron).

```bash
./daily-budget-check.sh
```

**Example output:**
```
☀️ BUDGET CHECK MATTUTINO

💰 Age of Money: 141 giorni ✅

📅 Prossime uscite (7gg)
• Domani: Lisa Valent €42.18

⚠️ Alert Budget Superato
• Mangiare Fuori 🍝: €178 / €150 (+€28)

🎯 Obiettivi in ritardo
• Palestra 🏋️♂️: 8% (€22/€270)
```

This script is perfect for automated cron jobs to get daily budget insights.

## Personal Configuration

For personal preferences (merchant mappings, category exclusions, default accounts):

**Option 1**: Add to your workspace `TOOLS.md`:
```markdown
## YNAB Personal Config
- Default account: [account_id]
- Exclude from budget: Category1, Category2
- Merchant mappings: Store → Category
```

**Option 2**: Create local config file (e.g., `~/.config/ynab/rules.json`):
```json
{
  "exclude_categories": ["Taxes", "Transfers"],
  "merchant_map": {
    "Coffee Shop": "category_id_here"
  }
}
```

The skill will check transaction history for consistency—your personal preferences stay private.

## Security Notes

- **Never** commit API keys to version control
- Store `YNAB_API_KEY` in environment or secure config (`~/.config/ynab/config.json` with 600 permissions)
- **Never** log or display full API keys in output

## API Documentation

Official YNAB API docs: https://api.ynab.com

Rate limit: ~200 requests per hour per IP.

## 🤖 Automation Ideas

### Daily Morning Check (Recommended)
Get a comprehensive budget overview every morning at 7:15 AM:
```bash
openclaw cron add --name "Daily Budget Check" \
  --schedule "15 7 * * *" \
  --session isolated \
  --model gemini-flash \
  --delivery announce \
  --task "Run YNAB daily budget check and send via WhatsApp"
```

### Weekly Spending Review
Every Monday morning, compare last week with previous week:
```bash
openclaw cron add --name "Weekly Spending Review" \
  --schedule "0 8 * * 1" \
  --session isolated \
  --model gemini-flash \
  --delivery announce \
  --task "Compare current month vs last month YNAB spending"
```

### Goal Progress Reminder
Mid-month reminder (15th) to check goal progress:
```bash
openclaw cron add --name "Mid-Month Goal Check" \
  --schedule "0 9 15 * *" \
  --session isolated \
  --model gemini-flash \
  --delivery announce \
  --task "Show YNAB goals progress for current month"
```

### Scheduled Transaction Alerts
Get notified 2 days before scheduled payments:
```bash
openclaw cron add --name "Upcoming Bills Alert" \
  --schedule "0 10 * * *" \
  --session isolated \
  --model gemini-flash \
  --delivery announce \
  --task "Show YNAB scheduled transactions for next 2 days"
```

## 💡 Pro Tips

1. **Set realistic goals**: Use YNAB's goal feature for categories you want to track closely
2. **Review Age of Money**: Target 30+ days minimum, 90+ is excellent
3. **Check scheduled transactions weekly**: Avoid surprises from forgotten subscriptions
4. **Use import_id**: When importing from CSV, use unique import_id to avoid duplicates
5. **Transfer payee IDs**: Store these in your personal TOOLS.md for quick reference
6. **Categorize immediately**: Never leave transactions uncategorized
7. **Monthly comparison**: Use month-comparison.sh to spot spending trends

## 🔒 Security Best Practices

- Store API key in config file with permissions `600`
- Never commit `config.json` to version control
- Add to `.gitignore`: `config/ynab.json`, `.config/ynab/`
- Rotate API tokens periodically (every 6-12 months)
- Use read-only tokens when possible (YNAB doesn't support this yet, but request it!)

## 🆘 Troubleshooting

**401 Unauthorized**: API key invalid or expired
- Regenerate token at https://app.ynab.com/settings/developer

**404 Not Found**: Budget ID or transaction ID doesn't exist
- Verify budget ID in YNAB URL or with `/budgets` endpoint

**429 Too Many Requests**: Rate limit exceeded (~200 requests/hour)
- Add delays between bulk operations
- Cache frequently-used data (accounts, categories)

**Transfer not linking**: Using payee_name instead of transfer_payee_id
- See "Transfer Transactions (CRITICAL)" section above

**Common mistakes**:
- Forgetting milliunits (using 10 instead of 10000)
- Wrong date format (use YYYY-MM-DD)
- Missing required fields (account_id, date, amount)
- Using payee_name for transfers (use transfer_payee_id)

## 📚 Resources

- **YNAB API Docs**: https://api.ynab.com
- **Budget templates**: https://www.ynab.com/learn
- **OpenAPI Spec**: https://github.com/ynab/ynab-sdk-ruby/blob/main/open_api_spec.yaml
- **Rate limits**: ~200 requests/hour per IP
- **Support**: https://support.ynab.com

## 🎉 What's Next?

After installation:
1. ✅ Test with `goals-progress.sh`
2. ✅ Set up daily budget check cron
3. ✅ Store transfer_payee_ids in TOOLS.md
4. ✅ Configure personal category exclusions
5. ✅ Enjoy automated budget insights!

**Happy budgeting!** 💰

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [2.1.1] - 2026-02-22

### 🐛 Fixed

- **CRITICAL**: `daily-budget-check.sh` error handling
  - Removed `set -e` that caused script crash on API errors
  - Added retry logic with exponential backoff (3 attempts, 2s → 4s → 8s)
  - Graceful degradation when API unavailable
  - HTTP error code handling (429, 500, 502, 503 trigger retry)
  - Always exits with code 0 (prevents cron job failure marking)
  - User-friendly error message displayed when API unreachable
  - Ensures morning report always completes successfully

**Impact**: Prevents silent failures of morning budget reports. Previously, a temporary API glitch would mark the cron job as failed and prevent report delivery. Now the script retries intelligently and degrades gracefully.

## [2.1.0] - 2026-02-21

### ✨ Added

- 🚀 **One-Command Setup** (`setup-automation.sh`)
  - Interactive script to configure all cron jobs automatically
  - Creates 4 recommended automation jobs:
    - Daily Budget Check (7:15 AM)
    - Weekly Spending Review (Monday 8 AM)
    - Mid-Month Goal Check (15th at 9 AM)
    - Upcoming Bills Alert (10 AM daily)
  - Dry-run mode to preview changes
  - Validates YNAB configuration before setup
  - Prompts for WhatsApp number for delivery

### 📚 Improved

- Updated Quick Start guide to highlight one-command setup
- Added setup-automation.sh to all documentation
- Simplified onboarding process for new users

## [2.0.0] - 2026-02-21

### 🎉 Major Update - Complete Automation Suite

#### Added
- 📊 **Goal Progress Tracking** (`goals-progress.sh`)
  - Visual progress bars for all category goals
  - Color-coded status indicators (🟢🟡🔴)
  - Support for any month (current or historical)

- 📅 **Scheduled Transaction Alerts** (`scheduled-upcoming.sh`)
  - Lists upcoming bills and recurring payments
  - Customizable time window (default 7 days)
  - Total calculation for planning

- 📈 **Month Comparison** (`month-comparison.sh`)
  - Compare spending between any two months
  - Percentage change indicators
  - Trend arrows (⚠️↗️↘️✅)

- 🌅 **Daily Budget Check** (`daily-budget-check.sh`)
  - Comprehensive morning report
  - Age of Money status
  - Upcoming transactions (7 days)
  - Overspending alerts
  - Low-progress goals
  - Designed for cron automation

- 💸 **Real Transfer Support** (`transfer.sh`)
  - Uses `transfer_payee_id` for proper transfers
  - Automatically creates linked transactions
  - YNAB recognizes as true transfers

#### Fixed
- ⚠️ **CRITICAL**: Transfer transactions now use `transfer_payee_id` instead of `payee_name`
  - Previous method created unlinked transactions
  - New method creates properly linked transfer pairs
  - Updated documentation with correct implementation

#### Improved
- 📚 Complete documentation overhaul
- 🚀 Quick start guide for new users
- 🤖 Cron job setup examples
- 💡 Pro tips section
- 🔒 Security best practices
- 🆘 Comprehensive troubleshooting

#### Documentation
- Added `README.md` for quick reference
- Expanded `SKILL.md` with all features
- Added automation ideas and examples
- Included example outputs for all scripts

## [1.0.0] - 2026-02-21

### Initial Release

#### Added
- Basic YNAB API best practices
- Transaction categorization guidelines
- Milliunits handling
- Split transaction support
- Monthly expense calculation
- Account management
- Helper script (`ynab-helper.sh`)

---

**Upgrade Note**: Version 2.0.0 is a major update with breaking changes. If you have existing transfers created with `payee_name`, they won't be recognized as proper transfers. Consider recreating them using the new `transfer.sh` script.

### README.md

# YNAB Budget Management Skill

Complete automation toolkit for YNAB (You Need A Budget) with goal tracking, spending analysis, and daily budget reports.

## Features

- 📊 **Goal Progress Tracking** with visual bars
- 📅 **Scheduled Transaction Alerts** (never miss bills)
- 💰 **Age of Money Monitoring** (financial health)
- 📈 **Month-over-Month Comparison** (spot trends)
- ⚠️ **Overspending Alerts** (stay on budget)
- 🔄 **Automated Daily Check** (morning WhatsApp summary)
- 🎯 **Smart Categorization** (learn from history)
- 💸 **Real Transfer Support** (properly linked)

## Quick Start

1. Install the skill:
```bash
clawhub install ynab-api
```

2. Get your YNAB API token: https://app.ynab.com/settings/developer

3. Create config file `~/.config/ynab/config.json`:
```json
{
  "api_key": "YOUR_TOKEN_HERE",
  "budget_id": "YOUR_BUDGET_ID"
}
```

4. Test it:
```bash
/home/node/clawd/skills/ynab-api/scripts/goals-progress.sh
```

5. Set up automated reports (recommended):
```bash
# One-command setup - creates all recommended cron jobs
/home/node/clawd/skills/ynab-api/scripts/setup-automation.sh

# Preview first (dry run)
/home/node/clawd/skills/ynab-api/scripts/setup-automation.sh --dry-run
```

This creates:
- Daily Budget Check (7:15 AM)
- Weekly Spending Review (Monday 8 AM)
- Mid-Month Goal Check (15th, 9 AM)
- Upcoming Bills Alert (10 AM daily)

## Available Scripts

All scripts in `scripts/` directory:

- `goals-progress.sh` - Show goal progress with visual bars
- `scheduled-upcoming.sh` - List upcoming scheduled transactions
- `month-comparison.sh` - Compare spending month-over-month
- `transfer.sh` - Create proper account transfers
- `daily-budget-check.sh` - Comprehensive morning report

## Full Documentation

See `SKILL.md` for:
- Complete API best practices
- Transfer transaction guide (critical!)
- Automation setup examples
- Troubleshooting
- Security tips

## Example Daily Report

```
☀️ BUDGET CHECK MATTUTINO

💰 Age of Money: 141 giorni ✅

📅 Prossime uscite (7gg)
• Domani: Netflix €12.99

⚠️ Alert Budget Superato
• Eating Out: €178 / €150 (+€28)

🎯 Obiettivi in ritardo
• Gym: 8% (€22/€270)
```

## License

MIT License - Free to use and modify

## Support

- YNAB API Docs: https://api.ynab.com
- ClawHub: https://clawhub.com
- Issues: Open on GitHub

---

Made with ❤️ for the OpenClaw community

### references/category-examples.md

# Category Examples

This reference provides examples of typical YNAB budget categories. Adapt these to your own budget structure.

## Common Category Groups

### Essential / Fixed Costs

Regular bills that must be paid:
- Rent/Mortgage
- Utilities (Electric, Gas, Water)
- Internet/Phone
- Insurance
- Groceries
- Healthcare
- Transportation

### Quality of Life

Investments in wellbeing:
- Fitness/Gym
- Education
- Books/Learning
- Hobbies

### Discretionary / Fun

Entertainment and treats:
- Dining Out
- Subscriptions (Streaming, etc.)
- Shopping
- Entertainment
- Social (Treating friends/family)

### Work/Business

If self-employed or tracking business expenses:
- Software/Services
- Professional Development
- Business Travel
- Equipment

### Variable but Necessary

Expenses that vary but are still needs:
- Car Maintenance
- Home Repairs
- Personal Care
- Gifts

### Savings/Investments

Future-focused:
- Emergency Fund
- Retirement
- Investments
- Large Purchase Savings

## Category Best Practices

### Be Specific Where It Matters

- **Too broad**: "Food" (mixes groceries with dining out)
- **Better**: "Groceries" + "Dining Out" (tracks spending habits clearly)

### Group Logically

Group related categories together:
- "Auto" group: Fuel, Maintenance, Insurance, Registration
- "Home" group: Mortgage/Rent, Utilities, Repairs, Furnishings

### Handle Edge Cases Consistently

**Parking**: Transportation or Auto? Pick one and stick to it.
**Fuel**: Auto or Transportation? Be consistent.
**Pet expenses**: Dedicated "Pet" category or split across categories?

Document your choices for consistency.

## Merchant-Category Mapping

Create a mapping of common merchants to categories for consistency:

| Type | Typical Category |
|------|------------------|
| Hair salon / Barber | Personal Care |
| Grocery stores | Groceries |
| Gas stations | Auto: Fuel |
| Parking | Transportation |
| Restaurants | Dining Out |
| Streaming services | Subscriptions |
| Gym | Fitness |
| Pharmacy | Healthcare |

Keep this mapping in a local note or config for reference when categorizing.

## Split Transaction Guidelines

Use split transactions when a single purchase spans multiple categories:

**Example**: Grocery store trip
- €50 food → Groceries
- €15 household items → Household Goods
- €10 pharmacy → Healthcare

**Why split**: Accurate category tracking for budgeting decisions.

## Categories to Exclude from Budget Totals

When calculating "true spending" vs income/expenses:

**Common exclusions**:
- **Tax payments**: Mandatory obligations (not discretionary spending)
- **Transfers**: Moving money between accounts (not spending)
- **Reimbursements/Advances**: Temporary (will be paid back)
- **Investments**: Capital allocation (not consumption)

**Depends on goals**:
- Major one-time purchases (car, home repairs) - may want separate "extraordinary" tracking
- Savings goals - are these "spending" or "allocation"?

Define your own exclusion rules based on what you're trying to measure.

## Multi-Currency Notes

If tracking expenses in multiple currencies:
- YNAB converts at entry time
- Consider separate budgets per currency for clarity
- Or use budget categories to track currency (e.g., "Travel: EUR", "Travel: USD")

## Tips

1. **Review monthly**: Are categories still useful? Merge unused ones.
2. **Consistency over perfection**: It's more important to be consistent than to have the "perfect" category structure.
3. **Rename as needed**: If a category name is confusing, rename it. YNAB history is preserved.
4. **Use memo field**: Add notes for unusual categorizations so you remember next time.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "f-liva",
  "slug": "ynab-api",
  "displayName": "Ynab Api",
  "latest": {
    "version": "2.1.1",
    "publishedAt": 1771752228914,
    "commit": "https://github.com/openclaw/skills/commit/cf4ab96c2e15be53dd75bff17e52c7e16184e9c4"
  },
  "history": [
    {
      "version": "2.1.0",
      "publishedAt": 1771675327209,
      "commit": "https://github.com/openclaw/skills/commit/4dc00abd10a0e7b84801973622df60c08f2d0ff7"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771671608298,
      "commit": "https://github.com/openclaw/skills/commit/5bc79493be3cb19651226ae6fc323a1908824dc1"
    }
  ]
}
```

### package.json

```json
{
  "name": "ynab-api",
  "version": "2.1.1",
  "description": "Comprehensive YNAB budget automation with goal tracking, spending analysis, and automated reports",
  "author": "f-liva",
  "license": "MIT",
  "keywords": [
    "ynab",
    "budget",
    "finance",
    "automation",
    "goals",
    "spending-analysis",
    "openclaw",
    "clawhub"
  ],
  "clawhub": {
    "category": "finance",
    "tags": ["budget", "ynab", "automation", "reports"],
    "requires": {
      "env": ["YNAB_API_KEY", "YNAB_BUDGET_ID"]
    }
  },
  "scripts": {
    "test": "bash scripts/goals-progress.sh"
  }
}
```

### scripts/daily-budget-check.sh

```shell
#!/bin/bash
# Daily budget check - comprehensive morning report
# Designed to be called by cron job with proper error handling

# Load config
if [ -f ~/.config/ynab/config.json ]; then
  API_KEY=$(jq -r '.api_key' ~/.config/ynab/config.json)
  BUDGET_ID=$(jq -r '.budget_id // "last-used"' ~/.config/ynab/config.json)
elif [ -f /home/node/clawd/config/ynab.json ]; then
  API_KEY=$(jq -r '.api_key' /home/node/clawd/config/ynab.json)
  BUDGET_ID="${YNAB_BUDGET_ID:-last-used}"
else
  echo "❌ Errore configurazione: file YNAB non trovato"
  exit 0  # Exit gracefully, don't crash cron job
fi

YNAB_API="https://api.ynab.com/v1"
TODAY=$(date -u '+%Y-%m-%d')
TOMORROW=$(date -u -d "+1 day" '+%Y-%m-%d')
END_7_DAYS=$(date -u -d "+7 days" '+%Y-%m-%d')

# Retry function for API calls
api_call() {
  local url="$1"
  local max_retries=3
  local retry_delay=2
  local response
  
  for i in $(seq 1 $max_retries); do
    response=$(curl -s -w "\n%{http_code}" "$url" -H "Authorization: Bearer $API_KEY")
    http_code=$(echo "$response" | tail -n1)
    body=$(echo "$response" | sed '$d')
    
    if [ "$http_code" = "200" ]; then
      echo "$body"
      return 0
    fi
    
    # Check if it's an error we should retry
    if [ "$http_code" = "429" ] || [ "$http_code" = "500" ] || [ "$http_code" = "502" ] || [ "$http_code" = "503" ]; then
      if [ $i -lt $max_retries ]; then
        sleep $retry_delay
        retry_delay=$((retry_delay * 2))
        continue
      fi
    fi
    
    # Non-retryable error or max retries reached
    echo "ERROR:$http_code" >&2
    return 1
  done
}

# Get current month data with error handling
MONTH_DATA=$(api_call "$YNAB_API/budgets/$BUDGET_ID/months/current")
if [ $? -ne 0 ]; then
  echo "*⚠️ BUDGET CHECK MATTUTINO*"
  echo ""
  echo "❌ Impossibile recuperare dati YNAB"
  echo ""
  echo "L'API YNAB non è al momento raggiungibile."
  echo "Riproverò domani alle 07:15."
  echo ""
  echo "_Ultimo tentativo: $(date '+%Y-%m-%d %H:%M')_"
  exit 0  # Graceful exit
fi

# Get scheduled transactions with error handling
SCHEDULED=$(api_call "$YNAB_API/budgets/$BUDGET_ID/scheduled_transactions")
if [ $? -ne 0 ]; then
  # Continue without scheduled transactions data
  SCHEDULED="{}"
fi

# Build report
echo "*☀️ BUDGET CHECK MATTUTINO*"
echo ""

# Age of Money
AGE_OF_MONEY=$(echo "$MONTH_DATA" | jq -r '.data.month.age_of_money // 0')
if [ "$AGE_OF_MONEY" -ge 120 ]; then
  AOM_ICON="✅"
elif [ "$AGE_OF_MONEY" -ge 60 ]; then
  AOM_ICON="🟡"
else
  AOM_ICON="⚠️"
fi
echo "*💰 Age of Money: $AGE_OF_MONEY giorni* $AOM_ICON"
echo ""

# Upcoming scheduled transactions (next 7 days)
UPCOMING_COUNT=$(echo "$SCHEDULED" | jq --arg today "$TODAY" --arg enddate "$END_7_DAYS" '[.data.scheduled_transactions[]? | select(.date_next >= $today and .date_next <= $enddate and .deleted == false)] | length' 2>/dev/null || echo "0")

if [ "$UPCOMING_COUNT" -gt 0 ]; then
  echo "*📅 Prossime uscite (7gg)*"
  echo "$SCHEDULED" | jq -r --arg today "$TODAY" --arg tomorrow "$TOMORROW" --arg enddate "$END_7_DAYS" '
  .data.scheduled_transactions[]?
  | select(.date_next >= $today and .date_next <= $enddate and .deleted == false and .amount < 0)
  | . as $tx
  | ($tx.amount / -1000) as $amount
  | if $tx.date_next == $today then "• Oggi: " elif $tx.date_next == $tomorrow then "• Domani: " else "• \($tx.date_next): " end + "\($tx.payee_name) €\($amount)"
  ' 2>/dev/null | head -5
  echo ""
fi

# Overspending alerts
OVERSPENT=$(echo "$MONTH_DATA" | jq -r '
.data.month.categories[]
| select(.goal_type != null and .deleted == false)
| . as $cat
| ($cat.activity / -1000) as $spent
| ($cat.goal_target / 1000) as $target
| if $target > 0 and $spent > $target then
    "\($cat.name): €\($spent | floor) / €\($target) (+€\(($spent - $target) | floor))"
  else empty end
' 2>/dev/null | head -3)

if [ -n "$OVERSPENT" ]; then
  echo "*⚠️ Alert Budget Superato*"
  echo "$OVERSPENT" | while IFS= read -r line; do
    echo "• $line"
  done
  echo ""
fi

# Goals needing attention (< 20% complete and significant target)
GOALS_LOW=$(echo "$MONTH_DATA" | jq -r '
.data.month.categories[]
| select(.goal_type != null and .deleted == false)
| . as $cat
| ($cat.activity / -1000) as $spent
| ($cat.goal_target / 1000) as $target
| if $target >= 100 then
    ($spent / $target * 100) as $pct
    | if $pct < 20 then
        "\($cat.name): \($pct | floor)% (€\($spent | floor)/€\($target))"
      else empty end
  else empty end
' 2>/dev/null | head -3)

if [ -n "$GOALS_LOW" ]; then
  echo "*🎯 Obiettivi in ritardo*"
  echo "$GOALS_LOW" | while IFS= read -r line; do
    echo "• $line"
  done
  echo ""
fi

# To be budgeted
TO_BE_BUDGETED=$(echo "$MONTH_DATA" | jq -r '.data.month.to_be_budgeted / 1000' 2>/dev/null || echo "0")
if (( $(awk -v n="$TO_BE_BUDGETED" 'BEGIN {print (n > 0)}') )); then
  echo "*💵 Da assegnare: €$TO_BE_BUDGETED*"
fi

exit 0
```

### scripts/goals-progress.sh

```shell
#!/bin/bash
# Show progress for all category goals in current month
# Usage: ./goals-progress.sh [month]  # default: current

set -e

# Load config
if [ -f ~/.config/ynab/config.json ]; then
  API_KEY=$(jq -r '.api_key' ~/.config/ynab/config.json)
  BUDGET_ID=$(jq -r '.budget_id // "last-used"' ~/.config/ynab/config.json)
elif [ -f /home/node/clawd/config/ynab.json ]; then
  API_KEY=$(jq -r '.api_key' /home/node/clawd/config/ynab.json)
  BUDGET_ID="${YNAB_BUDGET_ID:-last-used}"
else
  echo "Error: YNAB config not found" >&2
  exit 1
fi

MONTH="${1:-current}"
YNAB_API="https://api.ynab.com/v1"

# Get month data
MONTH_DATA=$(curl -s "$YNAB_API/budgets/$BUDGET_ID/months/$MONTH" \
  -H "Authorization: Bearer $API_KEY")

# Check for errors
ERROR=$(echo "$MONTH_DATA" | jq -r '.error.detail // empty')
if [ -n "$ERROR" ]; then
  echo "Error: $ERROR" >&2
  exit 1
fi

# Get month name
MONTH_NAME=$(echo "$MONTH_DATA" | jq -r '.data.month.month')

echo "📊 PROGRESSI OBIETTIVI - $MONTH_NAME"
echo ""

# Process categories with goals
echo "$MONTH_DATA" | jq -r '
.data.month.categories[] 
| select(.goal_type != null and .deleted == false)
| . as $cat
| ($cat.activity / -1000) as $spent
| ($cat.goal_target / 1000) as $target
| if $target > 0 then ($spent / $target * 100) else 0 end as $pct
| if $pct > 100 then "🔴" elif $pct > 80 then "⚠️" elif $pct > 50 then "🟡" else "🟢" end as $icon
| ($pct / 10 | floor) as $filled
| (["█","█","█","█","█","█","█","█","█","█"] | .[0:$filled] | join("")) as $bar_filled
| (["░","░","░","░","░","░","░","░","░","░"] | .[$filled:10] | join("")) as $bar_empty
| "\($cat.name):\n  \($bar_filled)\($bar_empty) \($pct | floor)% (€\($spent | floor)/€\($target)) \($icon)\n"
' | head -100

# Summary
TO_BE_BUDGETED=$(echo "$MONTH_DATA" | jq -r '.data.month.to_be_budgeted / 1000')
AGE_OF_MONEY=$(echo "$MONTH_DATA" | jq -r '.data.month.age_of_money // 0')

echo ""
echo "💰 Da assegnare: €$TO_BE_BUDGETED"
echo "⏱️  Age of Money: $AGE_OF_MONEY giorni"
```

### scripts/month-comparison.sh

```shell
#!/bin/bash
# Compare spending between two months
# Usage: ./month-comparison.sh [month1] [month2]  # default: current vs last month

set -e

# Load config
if [ -f ~/.config/ynab/config.json ]; then
  API_KEY=$(jq -r '.api_key' ~/.config/ynab/config.json)
  BUDGET_ID=$(jq -r '.budget_id // "last-used"' ~/.config/ynab/config.json)
elif [ -f /home/node/clawd/config/ynab.json ]; then
  API_KEY=$(jq -r '.api_key' /home/node/clawd/config/ynab.json)
  BUDGET_ID="${YNAB_BUDGET_ID:-last-used}"
else
  echo "Error: YNAB config not found" >&2
  exit 1
fi

YNAB_API="https://api.ynab.com/v1"

# Default: current month vs last month
if [ -z "$1" ]; then
  MONTH1=$(date -u '+%Y-%m-01')
  MONTH2=$(date -u -d "$(date -u '+%Y-%m-01') -1 month" '+%Y-%m-01')
else
  MONTH1="$1"
  MONTH2="$2"
fi

# Get month data
MONTH1_DATA=$(curl -s "$YNAB_API/budgets/$BUDGET_ID/months/$MONTH1" \
  -H "Authorization: Bearer $API_KEY")
MONTH2_DATA=$(curl -s "$YNAB_API/budgets/$BUDGET_ID/months/$MONTH2" \
  -H "Authorization: Bearer $API_KEY")

MONTH1_NAME=$(echo "$MONTH1_DATA" | jq -r '.data.month.month')
MONTH2_NAME=$(echo "$MONTH2_DATA" | jq -r '.data.month.month')

echo "📊 CONFRONTO SPESE"
echo "$MONTH1_NAME vs $MONTH2_NAME"
echo ""

# Combine categories from both months
CATEGORIES=$(echo "$MONTH1_DATA" "$MONTH2_DATA" | jq -s '
[.[0].data.month.categories[], .[1].data.month.categories[]]
| group_by(.id)
| map(select(.[0].deleted == false))
| map({
    name: .[0].name,
    id: .[0].id,
    activity_m1: (if .[0].month == "'"$MONTH1_NAME"'" then .[0].activity else (.[1].activity // 0) end),
    activity_m2: (if .[0].month == "'"$MONTH2_NAME"'" then (.[1].activity // 0) else .[0].activity end)
  })
')

# Calculate and display differences
echo "$CATEGORIES" | jq -r '
sort_by(-.activity_m1) | .[]
| ($m1: .activity_m1 / -1000) as $spent_m1
| ($m2: .activity_m2 / -1000) as $spent_m2
| if $spent_m1 > 0 or $spent_m2 > 0 then
    if $spent_m2 > 0 then
      (($spent_m1 - $spent_m2) / $spent_m2 * 100) as $pct_change
      | if $pct_change > 20 then "⚠️" elif $pct_change > 0 then "↗️" elif $pct_change < -20 then "✅" elif $pct_change < 0 then "↘️" else "=" end as $icon
      | "\(.name): €\($spent_m1 | floor) (era €\($spent_m2 | floor)) \($icon) \(if $pct_change > 0 then "+" else "" end)\($pct_change | floor)%"
    else
      "\(.name): €\($spent_m1 | floor) (nuova spesa)"
    end
  else empty end
' | head -15

# Total comparison
TOTAL_M1=$(echo "$MONTH1_DATA" | jq '[.data.month.categories[] | select(.activity < 0) | .activity] | add // 0 | . / -1000')
TOTAL_M2=$(echo "$MONTH2_DATA" | jq '[.data.month.categories[] | select(.activity < 0) | .activity] | add // 0 | . / -1000')

echo ""
echo "---"
echo "TOTALE $MONTH1_NAME: €$TOTAL_M1"
echo "TOTALE $MONTH2_NAME: €$TOTAL_M2"

if (( $(echo "$TOTAL_M2 > 0" | bc -l) )); then
  DIFF=$(echo "$TOTAL_M1 - $TOTAL_M2" | bc)
  PCT=$(echo "scale=1; ($TOTAL_M1 - $TOTAL_M2) / $TOTAL_M2 * 100" | bc)
  if (( $(echo "$DIFF > 0" | bc -l) )); then
    echo "Differenza: +€$DIFF (+$PCT%)"
  else
    echo "Differenza: €$DIFF ($PCT%)"
  fi
fi
```

### scripts/scheduled-upcoming.sh

```shell
#!/bin/bash
# Show upcoming scheduled transactions
# Usage: ./scheduled-upcoming.sh [days]  # default: 7 days

set -e

# Load config
if [ -f ~/.config/ynab/config.json ]; then
  API_KEY=$(jq -r '.api_key' ~/.config/ynab/config.json)
  BUDGET_ID=$(jq -r '.budget_id // "last-used"' ~/.config/ynab/config.json)
elif [ -f /home/node/clawd/config/ynab.json ]; then
  API_KEY=$(jq -r '.api_key' /home/node/clawd/config/ynab.json)
  BUDGET_ID="${YNAB_BUDGET_ID:-last-used}"
else
  echo "Error: YNAB config not found" >&2
  exit 1
fi

DAYS="${1:-7}"
YNAB_API="https://api.ynab.com/v1"
TODAY=$(date -u '+%Y-%m-%d')
END_DATE=$(date -u -d "+$DAYS days" '+%Y-%m-%d')

# Get scheduled transactions
SCHEDULED=$(curl -s "$YNAB_API/budgets/$BUDGET_ID/scheduled_transactions" \
  -H "Authorization: Bearer $API_KEY")

# Check for errors
ERROR=$(echo "$SCHEDULED" | jq -r '.error.detail // empty')
if [ -n "$ERROR" ]; then
  echo "Error: $ERROR" >&2
  exit 1
fi

echo "📅 TRANSAZIONI PROGRAMMATE - Prossimi $DAYS giorni"
echo ""

# Filter and display upcoming transactions
UPCOMING=$(echo "$SCHEDULED" | jq -r --arg today "$TODAY" --arg end "$END_DATE" '
.data.scheduled_transactions[]
| select(.date_next >= $today and .date_next <= $end and .deleted == false)
| . as $tx
| ($tx.amount / 1000) as $amount
| if $amount < 0 then "💸" else "💰" end as $icon
| "\($tx.date_next) \($icon) \($tx.payee_name): €\($amount) - \($tx.memo // "N/A")"
' | sort)

if [ -z "$UPCOMING" ]; then
  echo "Nessuna transazione programmata nei prossimi $DAYS giorni"
else
  echo "$UPCOMING"
  echo ""
  
  # Calculate total
  TOTAL=$(echo "$SCHEDULED" | jq --arg today "$TODAY" --arg end "$END_DATE" '
  [.data.scheduled_transactions[]
  | select(.date_next >= $today and .date_next <= $end and .deleted == false)
  | .amount / 1000] | add // 0
  ')
  
  echo "---"
  echo "TOTALE: €$TOTAL"
fi
```

### scripts/setup-automation.sh

```shell
#!/bin/bash
# Setup YNAB automation - creates recommended cron jobs
# Usage: ./setup-automation.sh [--dry-run]

set -e

DRY_RUN=false
if [ "$1" = "--dry-run" ]; then
  DRY_RUN=true
  echo "DRY RUN MODE - No changes will be made"
  echo ""
fi

# Check if openclaw CLI is available
if ! command -v openclaw &> /dev/null; then
  echo "Error: openclaw CLI not found" >&2
  exit 1
fi

# Load config to verify setup
if [ -f ~/.config/ynab/config.json ]; then
  API_KEY=$(jq -r '.api_key' ~/.config/ynab/config.json)
  BUDGET_ID=$(jq -r '.budget_id // "last-used"' ~/.config/ynab/config.json)
elif [ -f /home/node/clawd/config/ynab.json ]; then
  API_KEY=$(jq -r '.api_key' /home/node/clawd/config/ynab.json)
  BUDGET_ID="${YNAB_BUDGET_ID:-last-used}"
else
  echo "Error: YNAB config not found at ~/.config/ynab/config.json or /home/node/clawd/config/ynab.json" >&2
  echo "Please configure your API key first." >&2
  exit 1
fi

if [ "$API_KEY" = "null" ] || [ -z "$API_KEY" ]; then
  echo "Error: YNAB API key not configured" >&2
  exit 1
fi

echo "✅ YNAB configuration found"
echo ""

# Get skill path
SKILL_PATH="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
echo "📂 Skill path: $SKILL_PATH"
echo ""

# Get user's WhatsApp number
echo "📱 What's your WhatsApp number? (format: +393760105565)"
read -r WHATSAPP_NUMBER

if [ -z "$WHATSAPP_NUMBER" ]; then
  echo "Error: WhatsApp number required for delivery" >&2
  exit 1
fi

echo ""
echo "🤖 Setting up YNAB automation cron jobs..."
echo ""

# Function to create or skip cron job
create_cron() {
  local name="$1"
  local schedule="$2"
  local task="$3"
  
  if [ "$DRY_RUN" = true ]; then
    echo "  [DRY RUN] Would create: $name"
    echo "    Schedule: $schedule"
    echo "    Task: $task"
    echo ""
    return
  fi
  
  echo "  Creating: $name"
  openclaw cron add \
    --name "$name" \
    --schedule "$schedule" \
    --session isolated \
    --model gemini-flash \
    --delivery announce \
    --channel whatsapp \
    --to "$WHATSAPP_NUMBER" \
    --task "$task" 2>&1 | grep -E "(✓|Error)" || true
  echo ""
}

# 1. Daily Budget Check (7:15 AM)
create_cron \
  "[YNAB] Daily Budget Check" \
  "15 7 * * *" \
  "Run $SKILL_PATH/scripts/daily-budget-check.sh and format output for WhatsApp (single asterisks, no backticks). Add brief butler-style greeting at start."

# 2. Weekly Spending Review (Monday 8:00 AM)
create_cron \
  "[YNAB] Weekly Spending Review" \
  "0 8 * * 1" \
  "Run $SKILL_PATH/scripts/month-comparison.sh to compare current month with previous month. Format for WhatsApp and send with analysis."

# 3. Mid-Month Goal Check (15th at 9:00 AM)
create_cron \
  "[YNAB] Mid-Month Goal Check" \
  "0 9 15 * *" \
  "Run $SKILL_PATH/scripts/goals-progress.sh and send formatted WhatsApp report showing category goal progress."

# 4. Upcoming Bills Alert (Daily 10:00 AM)
create_cron \
  "[YNAB] Upcoming Bills Alert" \
  "0 10 * * *" \
  "Run $SKILL_PATH/scripts/scheduled-upcoming.sh 2 to show scheduled transactions for next 2 days. Only send if there are upcoming transactions."

if [ "$DRY_RUN" = true ]; then
  echo "✅ DRY RUN complete - no changes made"
  echo ""
  echo "Run without --dry-run to actually create cron jobs"
else
  echo "✅ YNAB automation setup complete!"
  echo ""
  echo "📅 Scheduled jobs:"
  echo "  • Daily Budget Check - 7:15 AM every day"
  echo "  • Weekly Spending Review - Monday 8:00 AM"
  echo "  • Mid-Month Goal Check - 15th at 9:00 AM"
  echo "  • Upcoming Bills Alert - 10:00 AM daily (if bills exist)"
  echo ""
  echo "To view your cron jobs: openclaw cron list"
  echo "To disable a job: openclaw cron update --id <job-id> --enabled false"
fi
```

### scripts/transfer.sh

```shell
#!/bin/bash
# Create a transfer between two YNAB accounts
# Usage: ./transfer.sh SOURCE_ACCOUNT_ID DEST_ACCOUNT_NAME AMOUNT_EUROS DATE [MEMO]

set -e

# Load config
if [ -f ~/.config/ynab/config.json ]; then
  API_KEY=$(jq -r '.api_key' ~/.config/ynab/config.json)
  BUDGET_ID=$(jq -r '.budget_id // "last-used"' ~/.config/ynab/config.json)
elif [ -f /home/node/clawd/config/ynab.json ]; then
  API_KEY=$(jq -r '.api_key' /home/node/clawd/config/ynab.json)
  BUDGET_ID="${YNAB_BUDGET_ID:-last-used}"
else
  echo "Error: YNAB config not found" >&2
  exit 1
fi

SOURCE_ACCOUNT_ID="$1"
DEST_ACCOUNT_NAME="$2"
AMOUNT_EUROS="$3"
DATE="$4"
MEMO="${5:-Transfer}"

if [ -z "$SOURCE_ACCOUNT_ID" ] || [ -z "$DEST_ACCOUNT_NAME" ] || [ -z "$AMOUNT_EUROS" ] || [ -z "$DATE" ]; then
  echo "Usage: $0 SOURCE_ACCOUNT_ID DEST_ACCOUNT_NAME AMOUNT_EUROS DATE [MEMO]" >&2
  echo "Example: $0 abc123 'Savings' 100.50 2026-02-21 'Monthly savings'" >&2
  exit 1
fi

YNAB_API="https://api.ynab.com/v1"

# Convert euros to milliunits (negative for outbound transfer)
AMOUNT_MILLIUNITS=$(echo "$AMOUNT_EUROS * -1000" | bc | cut -d. -f1)

# Get destination account's transfer_payee_id
echo "Getting transfer payee ID for '$DEST_ACCOUNT_NAME'..." >&2
TRANSFER_PAYEE_ID=$(curl -s "$YNAB_API/budgets/$BUDGET_ID/accounts" \
  -H "Authorization: Bearer $API_KEY" | \
  jq -r ".data.accounts[] | select(.name == \"$DEST_ACCOUNT_NAME\") | .transfer_payee_id")

if [ -z "$TRANSFER_PAYEE_ID" ] || [ "$TRANSFER_PAYEE_ID" = "null" ]; then
  echo "Error: Account '$DEST_ACCOUNT_NAME' not found or has no transfer_payee_id" >&2
  exit 1
fi

echo "Creating transfer: €$AMOUNT_EUROS from $SOURCE_ACCOUNT_ID to $DEST_ACCOUNT_NAME..." >&2

# Create transfer transaction
RESPONSE=$(curl -s -X POST "$YNAB_API/budgets/$BUDGET_ID/transactions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"transaction\": {
      \"account_id\": \"$SOURCE_ACCOUNT_ID\",
      \"date\": \"$DATE\",
      \"amount\": $AMOUNT_MILLIUNITS,
      \"payee_id\": \"$TRANSFER_PAYEE_ID\",
      \"memo\": \"$MEMO\",
      \"approved\": true
    }
  }")

# Check for errors
ERROR=$(echo "$RESPONSE" | jq -r '.error // empty')
if [ -n "$ERROR" ]; then
  echo "Error: $ERROR" >&2
  echo "$RESPONSE" | jq . >&2
  exit 1
fi

# Show result
TRANSACTION_ID=$(echo "$RESPONSE" | jq -r '.data.transaction.id')
TRANSFER_TRANSACTION_ID=$(echo "$RESPONSE" | jq -r '.data.transaction.transfer_transaction_id')

echo "✅ Transfer created successfully!" >&2
echo "Outbound transaction ID: $TRANSACTION_ID" >&2
echo "Inbound transaction ID: $TRANSFER_TRANSACTION_ID" >&2
echo "$RESPONSE" | jq .
```

### scripts/ynab-helper.sh

```shell
#!/bin/bash
# YNAB Helper Script
# Common operations for YNAB API

set -euo pipefail

# Load config
CONFIG_FILE="${YNAB_CONFIG:-$HOME/.config/ynab/config.json}"

if [ ! -f "$CONFIG_FILE" ]; then
  echo "Error: Config file not found at $CONFIG_FILE"
  echo "Create a config file with: {\"api_key\": \"YOUR_KEY\", \"budget_id\": \"YOUR_BUDGET_ID\"}"
  exit 1
fi

API_KEY=$(jq -r '.api_key' "$CONFIG_FILE")
BUDGET_ID=$(jq -r '.budget_id' "$CONFIG_FILE")
YNAB_API="https://api.ynab.com/v1"

if [ -z "$API_KEY" ] || [ "$API_KEY" = "null" ]; then
  echo "Error: api_key not found in config"
  exit 1
fi

if [ -z "$BUDGET_ID" ] || [ "$BUDGET_ID" = "null" ]; then
  echo "Error: budget_id not found in config"
  exit 1
fi

# Commands
case "${1:-}" in
  search-payee)
    PAYEE="$2"
    curl -s "$YNAB_API/budgets/$BUDGET_ID/transactions" \
      -H "Authorization: Bearer $API_KEY" | \
      jq ".data.transactions[] | select(.payee_name | contains(\"$PAYEE\"))"
    ;;
    
  list-categories)
    curl -s "$YNAB_API/budgets/$BUDGET_ID/categories" \
      -H "Authorization: Bearer $API_KEY" | \
      jq '.data.category_groups[] | .name as $group | .categories[] | {group: $group, id: .id, name: .name}'
    ;;
    
  month-spending)
    MONTH="${2:-$(date +%Y-%m)}"
    curl -s "$YNAB_API/budgets/$BUDGET_ID/transactions?since_date=$MONTH-01" \
      -H "Authorization: Bearer $API_KEY" | \
      jq --arg month "$MONTH" '
        .data.transactions[] | 
        select(.date | startswith($month)) | 
        select(.amount < 0) | 
        select(.category_name != null) |
        # Add custom category exclusions here if needed:
        # select(.category_name != "CategoryToExclude") |
        {date, payee_name, category_name, amount: (.amount / -1000)}
      '
    ;;
    
  add-transaction)
    echo "Interactive transaction entry:"
    read -p "Account ID (or press Enter for default): " ACCOUNT_ID
    if [ -z "$ACCOUNT_ID" ]; then
      ACCOUNT_ID=$(jq -r '.default_account_id // .accounts[0]' "$CONFIG_FILE")
    fi
    
    read -p "Date (YYYY-MM-DD, default today): " DATE
    DATE="${DATE:-$(date +%Y-%m-%d)}"
    
    read -p "Amount (negative for expense): " AMOUNT
    AMOUNT_MILLI=$((AMOUNT * 1000))
    
    read -p "Payee name: " PAYEE
    read -p "Category ID: " CATEGORY_ID
    read -p "Memo (optional): " MEMO
    
    curl -X POST "$YNAB_API/budgets/$BUDGET_ID/transactions" \
      -H "Authorization: Bearer $API_KEY" \
      -H "Content-Type: application/json" \
      -d "{
        \"transaction\": {
          \"account_id\": \"$ACCOUNT_ID\",
          \"date\": \"$DATE\",
          \"amount\": $AMOUNT_MILLI,
          \"payee_name\": \"$PAYEE\",
          \"category_id\": \"$CATEGORY_ID\",
          \"memo\": \"$MEMO\",
          \"approved\": true
        }
      }" | jq .
    ;;
    
  *)
    cat <<EOF
YNAB Helper Script

Usage: $0 <command> [args]

Commands:
  search-payee <name>       - Find past transactions by payee
  list-categories           - List all budget categories with IDs
  month-spending [YYYY-MM]  - Show spending for a month (default: current)
  add-transaction           - Interactive transaction entry

Config: $CONFIG_FILE
  {
    "api_key": "YOUR_YNAB_API_KEY",
    "budget_id": "YOUR_BUDGET_ID",
    "default_account_id": "ACCOUNT_UUID" (optional)
  }

EOF
    exit 1
    ;;
esac
```

