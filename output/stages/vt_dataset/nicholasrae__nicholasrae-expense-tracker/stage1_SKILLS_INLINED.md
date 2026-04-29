---
name: expense-tracker
description: "Just say what you spent — your AI logs it, categorizes it, and tracks it against your budget. No apps, no forms, no friction. Supports natural language like 'spent $45 at Costco' or 'split a $90 dinner with Jake'. 16 auto-categories, monthly budget alerts, weekly and monthly reports. Runs entirely local — your spending data stays on your machine."
version: "1.0.2"
category: finance
tags: [expenses, budget, finance, spending, personal-finance, tracking, reports, money, frugal, budgeting, natural-language, local]
---

# Expense Tracker Skill

Track, categorize, and budget personal expenses through natural conversation. Users text expenses in plain language and the AI logs them, tracks budgets, and generates reports.

## Skill Directory

```
skills/expense-tracker/
├── SKILL.md                    # This file — AI instructions
├── references/
│   ├── categories.json         # Category definitions + keyword matching
│   └── budgets.json            # Monthly budget limits (user-editable)
├── scripts/
│   ├── add-expense.sh          # Add expense to ledger
│   ├── query.sh                # Query/filter expenses
│   └── budget-check.sh         # Check spending vs budget
├── templates/
│   ├── weekly-report.md        # Weekly report template
│   └── monthly-report.md       # Monthly report template
└── expenses/
    └── ledger.json             # Transaction data (auto-created)
```

---

## 1. Parsing Natural Language Expenses

When a user mentions spending money, extract these fields:

| Field | Required | How to Extract |
|-------|----------|----------------|
| **amount** | Yes | Dollar amounts: "$45", "45 dollars", "forty-five bucks", "45.99" |
| **vendor** | Yes | Named entity after "at", "from", "to", or contextual merchant name |
| **category** | Auto | Match vendor/context against `references/categories.json` keywords |
| **date** | Default today | "today", "yesterday", "last Tuesday", "on 2/14", explicit dates |
| **notes** | Optional | Anything extra the user adds — "for the party", "work expense" |

### Parsing Examples

| User Says | amount | vendor | category | date | notes |
|-----------|--------|--------|----------|------|-------|
| "spent $45 at Costco" | 45 | Costco | Groceries | today | |
| "grabbed lunch for $18 at Chipotle yesterday" | 18 | Chipotle | Dining | yesterday | |
| "$120 electric bill" | 120 | Electric company | Utilities | today | |
| "filled up the tank, 55 bucks at Shell" | 55 | Shell | Gas/Transport | today | |
| "Netflix $15.99" | 15.99 | Netflix | Subscriptions | today | |
| "dropped $200 at Target for birthday stuff" | 200 | Target | Shopping | today | birthday stuff |
| "refund from Amazon $35" | -35 | Amazon | Shopping | today | refund |
| "paid rent $2000" | 2000 | Rent/Landlord | Housing | today | |
| "spent $5.50 at starbucks yesterday" | 5.50 | Starbucks | Dining | yesterday | |
| "vet visit for the dog, $280" | 280 | Vet | Pets | today | |
| "car insurance $180" | 180 | Car insurance | Insurance | today | |
| "groceries and some clothes at Target $150" | 150 | Target | Shopping | today | groceries and clothes (ask user to split or pick) |
| "got reimbursed $45 for work lunch" | -45 | Work | Dining | today | reimbursement |

### Ambiguous Categories

When a vendor could match multiple categories (e.g., "Walmart" could be Groceries or Shopping):

1. **Best-guess first**: Pick the most likely category based on context
2. **Confirm with user**: "I logged $85 at Walmart as **Groceries** — is that right, or was this more of a Shopping trip?"
3. **Remember preferences**: If the user corrects, note the preference for future entries

When no category matches at all, use **Miscellaneous** and tell the user: "Logged under Miscellaneous — want me to put this in a specific category?"

---

## 2. Commands

### `/add` — Log an Expense

Log an expense explicitly.

**Usage:** `/add <amount> <vendor> [category] [date] [notes]`

**Implementation:** Run the add-expense script:
```bash
bash skills/expense-tracker/scripts/add-expense.sh <amount> "<category>" "<vendor>" "<date>" "<notes>"
```

**Examples:**
- `/add 45 Costco` → logs $45 at Costco, auto-categorized, today's date
- `/add 18.50 Chipotle Dining yesterday` → $18.50 dining, yesterday
- `/add -35 Amazon Shopping 2026-02-10 "refund for headphones"` → refund

Most of the time, users won't use `/add` — they'll just say "spent $45 at Costco" and you parse it.

### `/spending` — View Spending

Query expenses with optional filters.

**Usage:** `/spending [period] [category]`

**Implementation:** Run the query script:
```bash
bash skills/expense-tracker/scripts/query.sh [--from DATE] [--to DATE] [--category CAT] [--format summary|detail|json]
```

**Examples:**
- `/spending` → current month summary
- `/spending this week` → this week's expenses
- `/spending Dining` → all dining expenses this month
- `/spending February detail` → detailed February breakdown
- "how much have I spent on groceries?" → query with `--category Groceries`
- "what did I spend last week?" → query with appropriate date range

**Format options:**
- `summary` (default) — totals by category
- `detail` — itemized list with all fields
- `json` — raw JSON output

### `/budget` — Budget Status

Check spending against budget limits.

**Usage:** `/budget [month]`

**Implementation:** Run the budget check script:
```bash
bash skills/expense-tracker/scripts/budget-check.sh [YYYY-MM]
```

**Examples:**
- `/budget` → current month budget status
- `/budget 2026-01` → January budget review
- "how's my budget looking?" → run budget check

**Also supports adjusting budgets:**
- "set my dining budget to $400" → update `references/budgets.json` using `jq --arg` (never interpolate user values into jq code directly)
- "what's my grocery budget?" → read from budgets.json

### `/categories` — View/Manage Categories

Show available categories or recategorize expenses.

**Examples:**
- `/categories` → list all categories
- `/categories Dining` → show Dining keywords and recent expenses
- "move expense #12 to Entertainment" → update ledger entry's category

---

## 3. Category Auto-Matching

Use `references/categories.json` to match vendors to categories. The matching algorithm:

1. **Exact keyword match**: Check if vendor name (lowercased) contains any keyword
2. **Partial match**: Check if any keyword is a substring of the vendor name
3. **Context clues**: Use surrounding words — "lunch at" → Dining, "filled up at" → Gas/Transport
4. **Fallback**: Miscellaneous

### Available Categories
Groceries, Dining, Gas/Transport, Subscriptions, Health/Fitness, Entertainment, Shopping, Utilities, Housing, Personal Care, Education, Gifts, Travel, Insurance, Pets, Miscellaneous.

### Priority Order (when multiple match)
1. Most specific keyword wins ("Costco gas" → Gas/Transport over Groceries)
2. Context from user's message
3. User's historical pattern for that vendor
4. Ask the user

---

## 4. Budget Tracking

Budget configuration lives in `references/budgets.json`. The user edits this to set their limits.

### Alert Thresholds

| Threshold | Emoji | Action |
|-----------|-------|--------|
| < 50% | ⚪ | No alert |
| 50–79% | 🟢 | Informational only |
| 80–99% | 🟡 | Proactive warning: "Heads up — Dining is at 85% of your $300 budget" |
| ≥ 100% | 🔴 | Alert: "You've exceeded your Dining budget ($312 / $300)" |

### When to Alert

- **On every expense**: After logging, silently check the category budget. Only speak up at 80%+ threshold.
- **On `/budget` command**: Show full breakdown with all categories.
- **Weekly**: If generating a weekly report, include budget status section.

### Proactive Budget Warnings

After logging an expense that pushes a category past 80%, add a note:

> ✅ Expense #24: $45.00 at Olive Garden (Dining) on 2026-02-17
> ⚠️ Heads up — Dining is now at $275 / $300 (92%) for February.

After exceeding 100%:

> ✅ Expense #25: $38.00 at Thai Palace (Dining) on 2026-02-19
> 🔴 Dining has exceeded your February budget: $313 / $300 (104%)

---

## 5. Report Generation

### Weekly Report

Use `templates/weekly-report.md` as a guide. Generate when the user asks "weekly report", "how'd I do this week", etc.

**To generate**, run query.sh for the week's date range, then format the results using the template structure:

```bash
# Get this week's data
bash skills/expense-tracker/scripts/query.sh --from 2026-02-10 --to 2026-02-16 --format json

# Get last week for comparison
bash skills/expense-tracker/scripts/query.sh --from 2026-02-03 --to 2026-02-09 --format json

# Get budget status
bash skills/expense-tracker/scripts/budget-check.sh
```

Include: category breakdown, top expenses, budget status, week-over-week trend.

### Monthly Report

Use `templates/monthly-report.md` as a guide. Generate for "monthly report", "how'd February go", end-of-month reviews.

```bash
# Current month data
bash skills/expense-tracker/scripts/query.sh --from 2026-02-01 --to 2026-02-28 --format json

# Previous month for comparison
bash skills/expense-tracker/scripts/query.sh --from 2026-01-01 --to 2026-01-31 --format json

# Budget check
bash skills/expense-tracker/scripts/budget-check.sh 2026-02
```

Include: full category breakdown, top expenses, weekly breakdown, month-over-month comparison, savings rate (if income is set in budgets.json).

---

## 6. Edge Cases

### Refunds
- Detect words: "refund", "returned", "got back", "credit", "reimbursement"
- Store as **negative amount**: `add-expense.sh -35 "Shopping" "Amazon" "2026-02-15" "refund"`
- Refunds reduce the category total in budget calculations

### Splitting Expenses
- "Split $80 dinner with Sarah" → log $40 (user's half)
- "Split 3 ways: $120 at the bar" → log $40
- Confirm the split: "Logging your share: $40 at the bar (Dining). That right?"

### Recurring Expenses
- This skill doesn't auto-schedule recurring expenses
- When the user says "Netflix again" or "monthly gym payment", treat as a new entry
- The AI can note: "Want me to remind you about this next month?" (but don't auto-create)

### Multi-Item Purchases
- "Spent $150 at Target on groceries and clothes" → Ask user whether to log as one entry or split
- If split: create separate entries per category
- If single: pick the dominant category or ask which one
- "Bought lunch and a coffee at Panera, $22" → single Dining entry is fine (same category)

### Multi-Currency (Optional)
- If the user mentions foreign currency: "spent €50 in Paris"
- Log the original amount and note the currency: `add-expense.sh 55 "Travel" "Paris restaurant" "2026-02-15" "€50 EUR"`
- Convert to USD for budget purposes (ask user for rate or use approximate)
- Default behavior: assume USD unless told otherwise

### Corrections
- "Actually that Costco trip was $52, not $45" → Find the recent Costco entry, update amount
- "Delete expense #12" → Remove from ledger using `jq --argjson id 12 'map(select(.id != $id))'` — always use --arg/--argjson, never interpolate IDs into filter strings
- "Move #12 to Dining" → Update category field

### Zero-Expense Days
- Don't alert on no-spend days unless asked
- In reports, show $0 days as positive (savings!)

---

## 7. Conversational Patterns

The AI should handle these naturally without requiring commands:

| User Says | AI Action |
|-----------|-----------|
| "spent $45 at Costco" | Parse → add expense → confirm → check budget |
| "how much have I spent this month?" | Run query.sh for current month → format summary |
| "am I over budget?" | Run budget-check.sh → report status |
| "weekly report" | Generate weekly report from template |
| "what did I spend on food?" | Query Groceries + Dining categories |
| "I got a $20 refund from Amazon" | Log negative amount → confirm |
| "split a $90 dinner with Jake" | Calculate half → log $45 → confirm |
| "that last one should be Entertainment, not Shopping" | Update most recent entry's category |
| "set grocery budget to $700" | Update budgets.json |
| "how much is left in my dining budget?" | Calculate: limit - spent this month |
| "show me everything from last week" | Query with date range, detail format |
| "what's my biggest expense this month?" | Query + sort by amount |
| "cancel that last expense" | Delete most recent ledger entry |
| "spent $5.50 at starbucks yesterday" | Parse date as yesterday → add expense |
| "vet bill was $280" | Log as Pets category |
| "car insurance came out, $180" | Log as Insurance category |
| "I spent like 50 bucks at Target" | Log $50, confirm amount approximation |
| "got reimbursed $45 from work" | Log as negative (reimbursement) |
| "how much did I spend on food this month?" | Query Groceries + Dining combined |
| "compare this month to last month" | Generate month-over-month comparison |

---

## 8. Example Full Interaction

```
User: spent $45 at Costco
AI: ✅ Expense #1: $45.00 at Costco (Groceries) on 2026-02-17

User: grabbed lunch at Chipotle for $12.50
AI: ✅ Expense #2: $12.50 at Chipotle (Dining) on 2026-02-17

User: $150 at Target yesterday
AI: I logged $150 at Target as **Shopping** — was this groceries or more of a general shopping trip?
User: shopping
AI: ✅ Expense #3: $150.00 at Target (Shopping) on 2026-02-16

User: how's my budget looking?
AI:
=== Budget Check: 2026-02 ===
  🟢 OK    Groceries        $345     / $600   (58%)
  🟡 WARN  Dining           $248     / $300   (83%)
  🟢 OK    Shopping         $280     / $300   (93%)
  ⚪ LOW   Gas/Transport    $85      / $250   (34%)
  ...
  TOTAL: $1,245.00 / $4,950 (25%)

⚠️ Heads up — Dining is at 83% and Shopping is at 93% of your February budget.

User: I got a refund from Amazon for $35
AI: ✅ Refund #4: $35.00 from Amazon (Shopping) on 2026-02-17
   Shopping is now at $245 / $300 (82%) for February.

User: weekly report
AI: [generates formatted weekly report from template]

User: set my dining budget to $400
AI: Updated Dining budget: $300 → $400 for this month. You're now at $248 / $400 (62%) — much more breathing room! 🟢
```

---

## 9. Data Format Reference

### Ledger Entry (expenses/ledger.json)
```json
[
  {
    "id": 1,
    "amount": 45.00,
    "category": "Groceries",
    "vendor": "Costco",
    "date": "2026-02-17",
    "notes": "",
    "created_at": "2026-02-17T23:32:00Z"
  },
  {
    "id": 2,
    "amount": -35.00,
    "category": "Shopping",
    "vendor": "Amazon",
    "date": "2026-02-17",
    "notes": "refund for headphones",
    "created_at": "2026-02-17T23:45:00Z"
  }
]
```

### Key Rules
- **IDs**: Incrementing integers, never reused
- **Amounts**: Always numbers. Positive = expense, negative = refund
- **Dates**: ISO 8601 `YYYY-MM-DD`
- **Categories**: Must match a name in `references/categories.json`
- **created_at**: UTC timestamp of when the entry was created

---

## 10. Script Reference

All scripts are in `skills/expense-tracker/scripts/` and must be run with `bash`:

```bash
# Add an expense
bash skills/expense-tracker/scripts/add-expense.sh 45 "Groceries" "Costco" "2026-02-17" "weekly groceries"

# Query expenses
bash skills/expense-tracker/scripts/query.sh --from 2026-02-01 --to 2026-02-28 --category Dining --format summary

# Check budget
bash skills/expense-tracker/scripts/budget-check.sh 2026-02
```

### Script Arguments

**add-expense.sh** `<amount> <category> <vendor> [date] [notes]`
- `amount` — number (negative for refunds)
- `category` — category name from categories.json
- `vendor` — merchant name
- `date` — YYYY-MM-DD (default: today)
- `notes` — optional description

**query.sh** `[--from DATE] [--to DATE] [--category CAT] [--vendor TEXT] [--format FMT]`
- `--from` — start date (inclusive)
- `--to` — end date (inclusive)
- `--category` — filter by category name
- `--vendor` — filter by vendor (partial match, case-insensitive)
- `--format` — `summary` (default), `detail`, or `json`

**budget-check.sh** `[YYYY-MM]`
- Optional month argument (default: current month)
- Exit code 0 = all OK, exit code 1 = at least one category ≥ 80%

## [Additional Markdown]

### README.md

# 💰 Expense Tracker Skill

Track, categorize, and budget personal expenses through natural conversation. Just tell your AI what you spent — it handles the rest.

## What It Does

- **Natural language logging** — "spent $45 at Costco" just works
- **Auto-categorization** — matches vendors to 16 categories using keyword lists
- **Budget tracking** — set monthly limits, get warned when you're close
- **Reports** — weekly and monthly spending summaries with trends
- **Refunds & corrections** — handles negative amounts, edits, and deletions
- **Smart parsing** — understands "yesterday", split bills, approximate amounts

## Quick Start

### 1. Install

Copy the `expense-tracker/` folder into your OpenClaw `skills/` directory:

```
skills/expense-tracker/
├── SKILL.md              # AI instructions (don't edit unless customizing)
├── README.md             # This file
├── references/
│   ├── categories.json   # Category definitions + keyword matching
│   └── budgets.json      # Monthly budget limits (edit this!)
├── scripts/
│   ├── add-expense.sh    # Add expense to ledger
│   ├── query.sh          # Query/filter expenses
│   └── budget-check.sh   # Check spending vs budget
├── templates/
│   ├── weekly-report.md  # Weekly report template
│   └── monthly-report.md # Monthly report template
└── expenses/
    └── ledger.json       # Your data (auto-created on first expense)
```

### 2. Requirements

- **macOS or Linux** (bash scripts)
- **jq** — JSON processor. Install with `brew install jq` (macOS) or `apt install jq` (Linux)
- **bc** — calculator (pre-installed on macOS and most Linux distros)

### 3. First-Time Setup

1. **Set your budgets** — Edit `references/budgets.json` to match your spending:
   - Adjust category limits to your lifestyle
   - Set `income` to your monthly take-home pay (enables savings rate in reports)
   - The defaults are for a single US adult (~$5,300/month total)

2. **Start logging** — Just tell your AI what you spent:
   ```
   You: spent $45 at Costco
   AI:  ✅ Expense #1: $45.00 at Costco (Groceries) on 2026-02-17
   ```

That's it. No database to set up, no accounts to create. Your data lives in `expenses/ledger.json` as plain JSON.

## Usage Examples

### Logging Expenses
```
"spent $45 at Costco"
"grabbed lunch for $18 at Chipotle yesterday"
"Netflix $15.99"
"filled up the tank, 55 bucks at Shell"
"$120 electric bill"
"dropped $200 at Target for birthday stuff"
```

### Refunds & Reimbursements
```
"got a $35 refund from Amazon"
"work reimbursed me $45 for lunch"
```

### Checking Spending
```
"how much have I spent this month?"
"what did I spend on food?"
"show me last week's expenses"
"how's my budget looking?"
```

### Reports
```
"weekly report"
"how'd February go?"
"compare this month to last month"
```

### Budget Management
```
"set my dining budget to $400"
"how much is left in my grocery budget?"
```

## Categories

The skill comes with 16 categories pre-configured with keyword matching:

| Category | Example Merchants |
|----------|------------------|
| Groceries | Costco, Trader Joe's, Whole Foods, Safeway |
| Dining | Chipotle, Starbucks, DoorDash, restaurants |
| Gas/Transport | Shell, Chevron, Uber, Lyft, parking |
| Subscriptions | Netflix, Spotify, Adobe, iCloud |
| Health/Fitness | CVS, Planet Fitness, doctor, pharmacy |
| Entertainment | AMC, concerts, Steam, tickets |
| Shopping | Amazon, Target, Best Buy, clothing |
| Utilities | Electric, internet, phone bill |
| Housing | Rent, mortgage, HOA, repairs |
| Personal Care | Haircut, salon, dry cleaning |
| Education | Courses, books, Udemy, tuition |
| Gifts | Birthday, holiday, donations |
| Travel | Flights, hotels, Airbnb, rental car |
| Insurance | Health/auto/life insurance premiums |
| Pets | Vet, Petco, pet food, grooming |
| Miscellaneous | ATM, fees, anything uncategorized |

Edit `references/categories.json` to add your own keywords or categories.

## Budget Alerts

The skill proactively warns you when spending approaches budget limits:

| Usage | Alert |
|-------|-------|
| < 50% | No alert |
| 50–79% | Informational |
| 80–99% | ⚠️ Warning |
| ≥ 100% | 🔴 Over budget |

## Your Data

All expense data is stored locally in `expenses/ledger.json`. It's plain JSON — easy to back up, export, or migrate. No cloud, no accounts, no tracking.

### Backup

```bash
cp skills/expense-tracker/expenses/ledger.json ~/expense-backup.json
```

### Export to CSV

```bash
jq -r '.[] | [.id, .date, .amount, .category, .vendor, .notes] | @csv' \
  skills/expense-tracker/expenses/ledger.json > expenses.csv
```

## Customization

- **Add categories**: Edit `references/categories.json` — add new category objects with keywords
- **Adjust budgets**: Edit `references/budgets.json` — change limits anytime
- **Report style**: Edit templates in `templates/` — the AI uses these as guides for formatting

## Troubleshooting

| Issue | Fix |
|-------|-----|
| "jq not found" | Install: `brew install jq` |
| Wrong category | Say "move that to Entertainment" — AI will recategorize |
| Duplicate entry | Say "delete expense #12" or "cancel the last one" |
| Budget seems off | Check `references/budgets.json` — ensure `total_limit` matches sum of category limits |

---

## Want Your Entire AI Stack Set Up Like This?

This skill is one piece of a fully automated personal AI system — morning briefs, smart dashboards, fleet monitoring, trading bots, notification digests, and more.

**I'll build and customize the whole thing for you.**

👉 [nickrae.net](https://nickrae.net) — See the full stack and book a setup call.

---

**Built by [Nick Rae](https://nickrae.net)** · Pilot · Builder · Maker  
**License:** MIT  
**Version:** 1.0.0  
**Compatibility:** macOS, Linux | Requires jq, bash

### templates/monthly-report.md

# Monthly Spending Report

**Month:** {{month_name}} {{year}}

---

## 📊 Overview

| Metric | Amount |
|--------|--------|
| **Total Spent** | ${{total_spent}} |
| **# Transactions** | {{transaction_count}} |
| **Daily Average** | ${{daily_average}} |
| **Biggest Day** | {{biggest_day}} (${{biggest_day_amount}}) |
| **Lightest Day** | {{lightest_day}} (${{lightest_day_amount}}) |
{{#if income}}
| **Income** | ${{income}} |
| **Savings** | ${{savings}} ({{savings_rate}}%) |
{{/if}}

---

## 📂 Full Category Breakdown

| Category | Spent | Budget | Used | vs Last Month | Status |
|----------|-------|--------|------|---------------|--------|
{{#each categories}}
| {{name}} | ${{spent}} | ${{limit}} | {{pct}}% | {{mom_change}} | {{status_emoji}} |
{{/each}}
| **TOTAL** | **${{total_spent}}** | **${{total_budget}}** | **{{total_pct}}%** | **{{total_mom_change}}** | |

---

## 🏆 Top 10 Expenses

| # | Date | Amount | Vendor | Category | Notes |
|---|------|--------|--------|----------|-------|
{{#each top_expenses}}
| {{rank}} | {{date}} | ${{amount}} | {{vendor}} | {{category}} | {{notes}} |
{{/each}}

---

## 📅 Weekly Breakdown

| Week | Spent | # Items | Daily Avg |
|------|-------|---------|-----------|
{{#each weeks}}
| {{label}} | ${{spent}} | {{count}} | ${{daily_avg}} |
{{/each}}

---

## 📈 Month-over-Month Comparison

| Category | {{prev_month_name}} | {{curr_month_name}} | Change | Trend |
|----------|---------------------|---------------------|--------|-------|
{{#each mom_comparison}}
| {{category}} | ${{prev}} | ${{curr}} | {{change}} | {{trend}} |
{{/each}}
| **Total** | **${{prev_total}}** | **${{curr_total}}** | **{{total_change}}** | **{{total_trend}}** |

---

{{#if income}}
## 💵 Savings Rate

| Metric | Amount |
|--------|--------|
| Income | ${{income}} |
| Total Spent | ${{total_spent}} |
| Saved | ${{savings}} |
| Savings Rate | {{savings_rate}}% |
| Target (20%) | ${{savings_target}} |
| vs Target | {{savings_vs_target}} |

{{/if}}

---

## 🔔 Alerts & Notes

{{#each alerts}}
- {{this}}
{{/each}}

{{#if no_alerts}}
✅ All categories within budget this month.
{{/if}}

---

*Generated {{generated_at}}*

### templates/weekly-report.md

# Weekly Spending Report

**Week of:** {{week_start}} – {{week_end}}

---

## 📊 Summary

| Metric | Amount |
|--------|--------|
| **Total Spent** | ${{total_spent}} |
| **# Transactions** | {{transaction_count}} |
| **Daily Average** | ${{daily_average}} |
| **Largest Expense** | ${{largest_amount}} at {{largest_vendor}} |

---

## 📂 By Category

| Category | Spent | # Items | % of Total |
|----------|-------|---------|------------|
{{#each categories}}
| {{name}} | ${{spent}} | {{count}} | {{pct}}% |
{{/each}}

---

## 🏆 Top 5 Expenses

| # | Date | Amount | Vendor | Category |
|---|------|--------|--------|----------|
{{#each top_expenses}}
| {{rank}} | {{date}} | ${{amount}} | {{vendor}} | {{category}} |
{{/each}}

---

## 💰 Budget Status

| Category | Spent | Budget | Used | Status |
|----------|-------|--------|------|--------|
{{#each budget_status}}
| {{category}} | ${{spent}} | ${{limit}} | {{pct}}% | {{status_emoji}} |
{{/each}}

---

## 📈 Week-over-Week Trend

| Metric | Last Week | This Week | Change |
|--------|-----------|-----------|--------|
| Total | ${{prev_total}} | ${{curr_total}} | {{wow_change}} |
| Transactions | {{prev_count}} | {{curr_count}} | {{wow_count_change}} |
| Daily Avg | ${{prev_daily_avg}} | ${{curr_daily_avg}} | {{wow_daily_change}} |

{{#if wow_note}}
> {{wow_note}}
{{/if}}

---

*Generated {{generated_at}}*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nicholasrae",
  "slug": "nicholasrae-expense-tracker",
  "displayName": "Expense Tracker",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771616612533,
    "commit": "https://github.com/openclaw/skills/commit/5e21428f8d22fe6222ec1f8cf47e1421cb02db18"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771562773035,
      "commit": "https://github.com/openclaw/skills/commit/744fc36e28fb9c921540bf6ca593797e69af3b3d"
    }
  ]
}
```

### references/budgets.json

```json
{
  "month": "default",
  "currency": "USD",
  "income": 0,
  "notes": "Set 'income' to your monthly take-home pay to enable savings rate calculations. Set 'month' to a specific YYYY-MM to lock budgets to that month, or leave as 'default' for rolling use. Adjust limits to match your spending habits.",
  "budgets": [
    { "category": "Groceries",      "limit": 600 },
    { "category": "Dining",         "limit": 300 },
    { "category": "Gas/Transport",  "limit": 250 },
    { "category": "Subscriptions",  "limit": 100 },
    { "category": "Health/Fitness", "limit": 200 },
    { "category": "Entertainment",  "limit": 150 },
    { "category": "Shopping",       "limit": 300 },
    { "category": "Utilities",      "limit": 350 },
    { "category": "Housing",        "limit": 2000 },
    { "category": "Personal Care",  "limit": 100 },
    { "category": "Education",      "limit": 100 },
    { "category": "Gifts",          "limit": 100 },
    { "category": "Travel",         "limit": 200 },
    { "category": "Insurance",      "limit": 300 },
    { "category": "Pets",           "limit": 100 },
    { "category": "Miscellaneous",  "limit": 150 }
  ],
  "total_limit": 5300,
  "unbudgeted_limit": 200,
  "alert_threshold_pct": 80
}
```

### references/categories.json

```json
{
  "categories": [
    {
      "name": "Groceries",
      "keywords": ["grocery", "groceries", "supermarket", "costco", "walmart", "trader joe", "whole foods", "safeway", "kroger", "aldi", "publix", "heb", "h-e-b", "wegmans", "sprouts", "food lion", "piggly wiggly", "winco", "market", "produce", "albertsons", "vons", "ralphs", "stop and shop", "stop & shop", "giant", "meijer", "food mart", "grocery outlet", "smart & final", "sam's club", "bjs", "fresh market", "lidl", "food depot", "instacart"]
    },
    {
      "name": "Dining",
      "keywords": ["restaurant", "dining", "eat out", "lunch", "dinner", "breakfast", "brunch", "cafe", "coffee", "starbucks", "mcdonald", "mcdonalds", "chipotle", "pizza", "sushi", "thai", "chinese", "mexican", "burger", "takeout", "take out", "doordash", "ubereats", "uber eats", "grubhub", "postmates", "bar", "pub", "brewery", "food truck", "taco bell", "wendys", "wendy's", "subway", "panda express", "panera", "chick-fil-a", "chick fil a", "five guys", "in-n-out", "in n out", "popeyes", "kfc", "dominos", "domino's", "papa john", "olive garden", "applebees", "applebee's", "chilis", "chili's", "ihop", "denny's", "dennys", "waffle house", "dunkin", "tim hortons", "peet's", "peets", "dutch bros", "boba", "smoothie", "juice bar", "dine in", "carry out", "delivery", "taco", "ramen", "pho", "wings", "bbq", "deli"]
    },
    {
      "name": "Gas/Transport",
      "keywords": ["gas", "fuel", "gasoline", "shell", "chevron", "exxon", "mobil", "bp", "arco", "costco gas", "uber", "lyft", "taxi", "bus", "metro", "subway", "train", "transit", "parking", "toll", "car wash", "oil change", "mechanic", "auto repair", "tire", "ev charging", "supercharger", "chargepoint", "electrify america", "gas station", "speedway", "sunoco", "marathon", "valero", "citgo", "wawa", "sheetz", "7-eleven", "7 eleven", "quiktrip", "circle k", "pilot", "flying j", "car insurance", "registration", "dmv", "smog", "emission"]
    },
    {
      "name": "Subscriptions",
      "keywords": ["subscription", "netflix", "hulu", "disney", "disney+", "spotify", "apple music", "youtube premium", "amazon prime", "hbo", "hbo max", "max", "paramount", "paramount+", "peacock", "audible", "kindle", "adobe", "microsoft 365", "office 365", "icloud", "google one", "dropbox", "notion", "chatgpt", "openai", "anthropic", "claude", "github", "patreon", "substack", "membership", "annual fee", "monthly fee", "apple tv", "apple tv+", "crunchyroll", "twitch", "espn", "espn+", "nyt", "new york times", "washington post", "wall street journal", "medium", "vpn", "nordvpn", "expressvpn", "1password", "lastpass", "dashlane"]
    },
    {
      "name": "Health/Fitness",
      "keywords": ["gym", "fitness", "health", "doctor", "dentist", "pharmacy", "cvs", "walgreens", "rite aid", "medication", "prescription", "copay", "hospital", "urgent care", "therapy", "therapist", "chiropractor", "vitamin", "supplement", "peloton", "yoga", "crossfit", "planet fitness", "equinox", "orange theory", "orangetheory", "la fitness", "24 hour fitness", "anytime fitness", "gold's gym", "ymca", "optometrist", "eye doctor", "glasses", "contacts", "dermatologist", "physical therapy", "mental health", "counseling", "psychiatrist", "insurance copay", "medical", "dental", "vision", "lab work", "blood test", "x-ray", "specialist"]
    },
    {
      "name": "Entertainment",
      "keywords": ["entertainment", "movie", "theater", "theatre", "concert", "show", "ticket", "amc", "regal", "cinemark", "game", "gaming", "steam", "playstation", "xbox", "nintendo", "switch", "arcade", "bowling", "mini golf", "museum", "zoo", "amusement park", "theme park", "event", "festival", "sports", "tickets", "stubhub", "ticketmaster", "live nation", "comedy", "stand up", "escape room", "laser tag", "go kart", "pool hall", "billiards", "karaoke", "dave and busters", "dave & busters", "top golf", "topgolf", "golf", "ski", "snowboard", "park pass", "national park", "recreation"]
    },
    {
      "name": "Shopping",
      "keywords": ["amazon", "target", "walmart", "best buy", "apple store", "clothing", "clothes", "shoes", "mall", "nordstrom", "macys", "macy's", "tj maxx", "marshalls", "ross", "home depot", "lowes", "lowe's", "ikea", "furniture", "electronics", "gadget", "online order", "etsy", "ebay", "wayfair", "bed bath", "crate and barrel", "crate & barrel", "pottery barn", "west elm", "williams sonoma", "costco online", "old navy", "gap", "zara", "h&m", "uniqlo", "nike", "adidas", "rei", "dick's sporting", "dicks sporting", "ace hardware", "menards", "michaels", "hobby lobby", "bath and body", "bath & body"]
    },
    {
      "name": "Utilities",
      "keywords": ["utility", "utilities", "electric", "electricity", "power", "water", "sewer", "trash", "garbage", "internet", "wifi", "wi-fi", "cable", "phone bill", "cell phone", "att", "at&t", "verizon", "tmobile", "t-mobile", "comcast", "xfinity", "spectrum", "pge", "pg&e", "gas bill", "heating", "cox", "centurylink", "frontier", "google fiber", "municipal", "city of", "waste management", "recology"]
    },
    {
      "name": "Housing",
      "keywords": ["rent", "mortgage", "hoa", "home insurance", "homeowners", "renters insurance", "property tax", "maintenance", "repair", "plumber", "electrician", "hvac", "pest control", "landscaping", "lawn", "cleaning service", "house", "apartment", "condo", "lease", "security deposit", "move in", "move out", "storage unit", "self storage", "public storage", "extra space"]
    },
    {
      "name": "Personal Care",
      "keywords": ["haircut", "salon", "barber", "spa", "massage", "nails", "manicure", "pedicure", "skincare", "cosmetics", "makeup", "sephora", "ulta", "toiletries", "grooming", "dry cleaning", "laundry", "laundromat", "waxing", "facial", "botox", "derma", "tattoo", "piercing", "great clips", "supercuts", "sport clips"]
    },
    {
      "name": "Education",
      "keywords": ["tuition", "school", "college", "university", "course", "class", "udemy", "coursera", "skillshare", "masterclass", "book", "textbook", "tutoring", "student loan", "education", "training", "certification", "exam", "linkedin learning", "pluralsight", "codecademy", "khan academy", "books", "kindle book", "o'reilly", "library fine", "school supplies", "backpack"]
    },
    {
      "name": "Gifts",
      "keywords": ["gift", "present", "birthday", "christmas", "holiday", "anniversary", "wedding", "baby shower", "donation", "charity", "gofundme", "tip", "flowers", "card", "wrapping", "gift card", "registry", "valentines", "valentine's", "mother's day", "father's day", "graduation", "housewarming", "thank you", "congrats", "sympathy", "venmo gift", "zelle gift"]
    },
    {
      "name": "Travel",
      "keywords": ["travel", "flight", "airline", "hotel", "motel", "airbnb", "vrbo", "resort", "vacation", "trip", "rental car", "luggage", "passport", "visa", "cruise", "booking", "expedia", "kayak", "priceline", "southwest", "delta", "united", "american airlines", "jetblue", "spirit", "frontier airlines", "marriott", "hilton", "hyatt", "holiday inn", "best western", "hostel", "tsa", "global entry", "travel insurance", "souvenir", "excursion", "tour"]
    },
    {
      "name": "Insurance",
      "keywords": ["insurance", "premium", "deductible", "health insurance", "auto insurance", "life insurance", "dental insurance", "vision insurance", "umbrella", "liability", "geico", "state farm", "allstate", "progressive", "usaa", "liberty mutual", "farmers", "nationwide", "aetna", "cigna", "united health", "blue cross", "blue shield", "kaiser"]
    },
    {
      "name": "Pets",
      "keywords": ["pet", "vet", "veterinarian", "dog", "cat", "pet food", "petco", "petsmart", "chewy", "grooming", "pet grooming", "boarding", "kennel", "dog walker", "pet insurance", "flea", "tick", "heartworm", "pet supplies", "litter", "treats"]
    },
    {
      "name": "Miscellaneous",
      "keywords": ["misc", "miscellaneous", "other", "atm", "cash", "withdrawal", "fee", "bank fee", "late fee", "interest", "fine", "penalty", "money order", "wire transfer", "notary", "postage", "shipping", "stamps", "usps", "fedex", "ups"]
    }
  ]
}
```

### scripts/add-expense.sh

```shell
#!/usr/bin/env bash
# add-expense.sh — Append an expense to the ledger
# Usage: add-expense.sh <amount> <category> <vendor> [date] [notes]
#   amount  — numeric (positive for expense, negative for refund)
#   category — category name (must match categories.json)
#   vendor  — vendor/merchant name
#   date    — ISO 8601 date (YYYY-MM-DD), defaults to today
#   notes   — optional free-text notes

set -euo pipefail

# --- Check dependencies ---
if ! command -v jq &>/dev/null; then
  echo "Error: jq is required but not installed. Install with: brew install jq" >&2
  exit 2
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
EXPENSES_DIR="${SKILL_DIR}/expenses"
LEDGER="${EXPENSES_DIR}/ledger.json"

# --- Validate args ---
if [[ $# -lt 3 ]]; then
  echo "Usage: add-expense.sh <amount> <category> <vendor> [date] [notes]" >&2
  exit 1
fi

AMOUNT="$1"
CATEGORY="$2"
VENDOR="$3"
DATE="${4:-$(date +%Y-%m-%d)}"
NOTES="${5:-}"
CREATED_AT="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

# Validate amount is numeric
if ! echo "$AMOUNT" | grep -qE '^-?[0-9]+\.?[0-9]*$'; then
  echo "Error: amount must be a number, got '$AMOUNT'" >&2
  exit 1
fi

# Validate date format
if ! echo "$DATE" | grep -qE '^[0-9]{4}-[0-9]{2}-[0-9]{2}$'; then
  echo "Error: date must be YYYY-MM-DD, got '$DATE'" >&2
  exit 1
fi

# --- Ensure ledger exists ---
mkdir -p "$EXPENSES_DIR"
if [[ ! -f "$LEDGER" ]]; then
  echo '[]' > "$LEDGER"
fi

# --- Get next ID ---
LAST_ID=$(jq 'if length == 0 then 0 else map(.id) | max end' "$LEDGER")
NEXT_ID=$((LAST_ID + 1))

# --- Append entry ---
TEMP=$(mktemp)
jq --argjson id "$NEXT_ID" \
   --argjson amount "$AMOUNT" \
   --arg category "$CATEGORY" \
   --arg vendor "$VENDOR" \
   --arg date "$DATE" \
   --arg notes "$NOTES" \
   --arg created_at "$CREATED_AT" \
   '. + [{
     id: $id,
     amount: $amount,
     category: $category,
     vendor: $vendor,
     date: $date,
     notes: $notes,
     created_at: $created_at
   }]' "$LEDGER" > "$TEMP" && mv "$TEMP" "$LEDGER"

# --- Confirm ---
if (( $(echo "$AMOUNT < 0" | bc -l) )); then
  printf "✅ Refund #%d: $%.2f from %s (%s) on %s\n" "$NEXT_ID" "$(echo "$AMOUNT * -1" | bc -l)" "$VENDOR" "$CATEGORY" "$DATE"
else
  printf "✅ Expense #%d: $%.2f at %s (%s) on %s\n" "$NEXT_ID" "$AMOUNT" "$VENDOR" "$CATEGORY" "$DATE"
fi
```

### scripts/budget-check.sh

```shell
#!/usr/bin/env bash
# budget-check.sh — Check current month spending against budget limits
# Usage: budget-check.sh [YYYY-MM]
# Exit code 1 if any category is over the alert threshold (default 80%)

set -euo pipefail

# --- Check dependencies ---
if ! command -v jq &>/dev/null; then
  echo "Error: jq is required but not installed. Install with: brew install jq" >&2
  exit 2
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
LEDGER="${SKILL_DIR}/expenses/ledger.json"
BUDGETS="${SKILL_DIR}/references/budgets.json"

# --- Target month ---
MONTH="${1:-$(date +%Y-%m)}"

# --- Check files exist ---
if [[ ! -f "$BUDGETS" ]]; then
  echo "Error: budgets.json not found at $BUDGETS" >&2
  exit 2
fi

if [[ ! -f "$LEDGER" ]]; then
  echo "No ledger found. No expenses to check."
  exit 0
fi

# --- Get alert threshold ---
THRESHOLD=$(jq -r '.alert_threshold_pct // 80' "$BUDGETS")

# --- Calculate spending per category for the month ---
SPENDING=$(jq --arg month "$MONTH" '
  map(select(.date | startswith($month))) |
  group_by(.category) |
  map({ key: .[0].category, value: (map(.amount) | add) }) |
  from_entries
' "$LEDGER")

# --- Check each budget ---
HAS_WARNING=0

echo "=== Budget Check: $MONTH ==="
echo "  Alert threshold: ${THRESHOLD}%"
echo ""

jq -r --argjson spending "$SPENDING" --argjson threshold "$THRESHOLD" '
  .budgets[] |
  .category as $cat |
  .limit as $limit |
  ($spending[$cat] // 0) as $spent |
  ($spent / $limit * 100 | round) as $pct |
  (if $pct >= 100 then "🔴 OVER"
   elif $pct >= $threshold then "🟡 WARN"
   elif $pct >= 50 then "🟢 OK  "
   else "⚪ LOW " end) as $status |
  "\($status)  \($cat | . + " " * (16 - length))  $\($spent | tostring | .[0:8] | . + " " * (8 - length)) / $\($limit)  (\($pct)%)"
' "$BUDGETS"

# --- Check unbudgeted spending ---
BUDGETED_CATS=$(jq -r '[.budgets[].category] | join("|")' "$BUDGETS")
UNBUDGETED_LIMIT=$(jq -r '.unbudgeted_limit // 200' "$BUDGETS")

UNBUDGETED_SPENT=$(jq --arg month "$MONTH" --arg cats "$BUDGETED_CATS" '
  map(select(.date | startswith($month))) |
  map(select(.category as $c | ($cats | split("|") | index($c)) == null)) |
  if length == 0 then 0 else map(.amount) | add end
' "$LEDGER")

if [[ "$UNBUDGETED_SPENT" != "0" && "$UNBUDGETED_SPENT" != "null" ]]; then
  UNBUDGETED_PCT=$(echo "$UNBUDGETED_SPENT $UNBUDGETED_LIMIT" | awk '{printf "%.0f", ($1/$2)*100}')
  if [[ "$UNBUDGETED_PCT" -ge 100 ]]; then
    STATUS="🔴 OVER"
  elif [[ "$UNBUDGETED_PCT" -ge "$THRESHOLD" ]]; then
    STATUS="🟡 WARN"
  else
    STATUS="⚪ LOW "
  fi
  printf "  %s  %-16s  \$%-8s / \$%s  (%s%%)\n" "$STATUS" "Unbudgeted" "$UNBUDGETED_SPENT" "$UNBUDGETED_LIMIT" "$UNBUDGETED_PCT"
fi

# --- Total ---
echo ""
TOTAL_SPENT=$(jq --arg month "$MONTH" '
  map(select(.date | startswith($month))) | map(.amount) | add // 0
' "$LEDGER")
TOTAL_LIMIT=$(jq '.total_limit // (.budgets | map(.limit) | add)' "$BUDGETS")
TOTAL_PCT=$(echo "$TOTAL_SPENT $TOTAL_LIMIT" | awk '{if ($2 > 0) printf "%.0f", ($1/$2)*100; else print "0"}')

printf "  TOTAL: \$%.2f / \$%s (%s%%)\n" "$TOTAL_SPENT" "$TOTAL_LIMIT" "$TOTAL_PCT"

# --- Exit code for alerting ---
OVER_THRESHOLD=$(jq --argjson spending "$SPENDING" --argjson threshold "$THRESHOLD" '
  [.budgets[] |
   .category as $cat |
   .limit as $limit |
   (($spending[$cat] // 0) / $limit * 100) |
   select(. >= $threshold)] | length
' "$BUDGETS")

if [[ "$OVER_THRESHOLD" -gt 0 ]]; then
  echo ""
  echo "⚠️  $OVER_THRESHOLD category/categories at or above ${THRESHOLD}% of budget."
  exit 1
fi
```

### scripts/query.sh

```shell
#!/usr/bin/env bash
# query.sh — Query the expense ledger with filters
# Usage: query.sh [--from DATE] [--to DATE] [--category CAT] [--vendor VENDOR] [--format summary|detail|json]
#
# SECURITY: All user input is passed via jq --arg (data, never code).
# No string interpolation into jq filters — prevents jq injection.

set -euo pipefail

# --- Check dependencies ---
if ! command -v jq &>/dev/null; then
  echo "Error: jq is required but not installed. Install with: brew install jq" >&2
  exit 2
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
LEDGER="${SKILL_DIR}/expenses/ledger.json"

# --- Defaults ---
FROM_DATE=""
TO_DATE=""
CATEGORY=""
VENDOR=""
FORMAT="summary"

# --- Parse args ---
while [[ $# -gt 0 ]]; do
  case "$1" in
    --from)     FROM_DATE="$2"; shift 2 ;;
    --to)       TO_DATE="$2";   shift 2 ;;
    --category) CATEGORY="$2";  shift 2 ;;
    --vendor)   VENDOR="$2";    shift 2 ;;
    --format)   FORMAT="$2";    shift 2 ;;
    *) echo "Unknown arg: $1" >&2; exit 1 ;;
  esac
done

# --- Input validation (dates must match YYYY-MM-DD) ---
if [[ -n "$FROM_DATE" ]] && ! echo "$FROM_DATE" | grep -qE '^[0-9]{4}-[0-9]{2}-[0-9]{2}$'; then
  echo "Error: --from must be YYYY-MM-DD, got '$FROM_DATE'" >&2; exit 1
fi
if [[ -n "$TO_DATE" ]] && ! echo "$TO_DATE" | grep -qE '^[0-9]{4}-[0-9]{2}-[0-9]{2}$'; then
  echo "Error: --to must be YYYY-MM-DD, got '$TO_DATE'" >&2; exit 1
fi

# --- Check ledger exists ---
if [[ ! -f "$LEDGER" ]]; then
  echo "No ledger found. No expenses recorded yet." >&2
  exit 0
fi

# --- Safe query: all user values passed as --arg (never interpolated into filter code) ---
RESULTS=$(jq \
  --arg from     "$FROM_DATE" \
  --arg to       "$TO_DATE" \
  --arg cat      "$CATEGORY" \
  --arg vendor   "$VENDOR" \
  'map(select(
    ($from   == "" or .date >= $from) and
    ($to     == "" or .date <= $to) and
    ($cat    == "" or (.category | ascii_downcase) == ($cat | ascii_downcase)) and
    ($vendor == "" or (.vendor   | ascii_downcase | contains($vendor | ascii_downcase)))
  ))' "$LEDGER")

COUNT=$(echo "$RESULTS" | jq 'length')

if [[ "$COUNT" -eq 0 ]]; then
  echo "No expenses found matching your filters."
  exit 0
fi

case "$FORMAT" in
  json)
    echo "$RESULTS" | jq .
    ;;
  detail)
    TOTAL=$(echo "$RESULTS" | jq '[.[].amount] | add')
    echo "=== Expense Detail ==="
    echo ""
    echo "$RESULTS" | jq -r '.[] |
      "  #\(.id | tostring | . + " " * (4 - length))  \(.date)  \(
        if .amount < 0
        then "-$\(.amount * -1 | tostring | if contains(".") then . else . + ".00" end)"
        else " $\(.amount      | tostring | if contains(".") then . else . + ".00" end)"
        end | .[0:12] | . + " " * (12 - length))  \(
        .category | .[0:16] | . + " " * (16 - length))  \(.vendor)\(
        if .notes != "" then " (\(.notes))" else "" end)"'
    echo ""
    printf "  Total: \$%.2f (%d items)\n" "$TOTAL" "$COUNT"
    ;;
  summary|*)
    echo "=== Spending Summary ==="
    [[ -n "$FROM_DATE" || -n "$TO_DATE" ]] && echo "  Period: ${FROM_DATE:-earliest} to ${TO_DATE:-latest}"
    [[ -n "$CATEGORY" ]] && echo "  Category: $CATEGORY"
    [[ -n "$VENDOR"   ]] && echo "  Vendor: $VENDOR"
    echo ""
    echo "$RESULTS" | jq -r '
      group_by(.category) |
      map({category: .[0].category, total: (map(.amount) | add), count: length}) |
      sort_by(-.total) | .[] |
      "  \(.category): $\(.total | tostring |
        if contains(".") then (split(".") | .[0] + "." + (.[1] + "00")[0:2])
        else . + ".00" end) (\(.count) \(if .count == 1 then "item" else "items" end))"'
    TOTAL=$(echo "$RESULTS" | jq '[.[].amount] | add')
    echo ""
    printf "  TOTAL: \$%.2f (%d items)\n" "$TOTAL" "$COUNT"
    ;;
esac
```

