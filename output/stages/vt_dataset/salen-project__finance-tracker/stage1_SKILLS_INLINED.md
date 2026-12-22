# Finance Tracker v2.0

Complete personal finance management. Track expenses, recurring subscriptions, savings goals, multi-currency support, and smart insights.

## Installation

```bash
clawdhub install finance-tracker
```

Or add to PATH:
```bash
export PATH="$PATH:/path/to/finance-tracker/bin"
```

## Quick Start

```bash
# Log an expense
finance add 50k "lunch at cafe"

# Log with currency conversion
finance add $20 "online purchase"

# See what you spent
finance report week

# Get smart insights
finance insights
```

---

## Core Commands

### Add Expenses

```bash
finance add <amount> "<description>"
```

**Amount formats:**
- `50000` — plain number
- `50k` — with k suffix (= 50,000)
- `$50` — USD, auto-converts to your currency
- `€100` — EUR
- `100 USD` — explicit currency

**Examples:**
```bash
finance add 50000 "lunch"
finance add 50k "groceries"
finance add $25 "Netflix subscription"
```

### Undo & Edit

```bash
# Remove last transaction
finance undo

# Edit a transaction
finance edit <id> --amount=60000
finance edit <id> --desc="dinner with friends"
finance edit <id> --category=food

# Delete specific transaction
finance delete <id>
```

### View & Search

```bash
finance report [period]    # today, week, month, year, all
finance recent [n]         # last n transactions
finance search "food"      # search by keyword
```

---

## 🔄 Recurring Expenses

Track subscriptions and bills that repeat automatically.

### Add Recurring

```bash
finance recurring add <amount> "<description>" <frequency> [--day=N]
```

**Frequencies:** daily, weekly, biweekly, monthly, quarterly, yearly

**Examples:**
```bash
finance recurring add 110k "mobile provider" monthly --day=1
finance recurring add 50k "Netflix" monthly
finance recurring add 200k "gym membership" monthly --day=15
```

### Manage Recurring

```bash
finance recurring              # List all
finance recurring list         # Same as above
finance recurring due          # Show what's due today
finance recurring process      # Auto-log all due expenses
finance recurring remove <id>  # Deactivate
```

### How It Works

- Recurring expenses track their next due date
- Run `finance recurring process` daily (or in heartbeat) to auto-log
- Each logged expense appears in your regular transactions
- Monthly totals shown in the recurring report

---

## 🎯 Savings Goals

Set targets and track progress towards financial goals.

### Add Goals

```bash
finance goal add "<name>" <target> [--by=DATE] [--current=X]
```

**Examples:**
```bash
finance goal add "New Laptop" 5000000 --by=2026-06-01
finance goal add "Emergency Fund" 10000000
finance goal add "Vacation" 3000000 --by=2026-08-01 --current=500000
```

### Track Progress

```bash
# Add to goal (increment)
finance goal update "Laptop" 500k

# Set exact amount
finance goal set "Laptop" 2000000

# View all goals
finance goal
finance goal list
```

### Goal Features

- **Deadline tracking** — shows days remaining
- **Daily/weekly/monthly targets** — how much to save to hit deadline
- **Priority levels** — high, medium, low
- **Completion tracking** — celebrate when you hit targets!

---

## 💱 Multi-Currency

Automatic currency conversion with live exchange rates.

### View Rates

```bash
finance rates              # Show all common rates
finance rates USD          # Specific currency rate
finance rates EUR
```

### Convert

```bash
finance convert 100 USD UZS
finance convert 50 EUR USD
```

### Auto-Conversion in Expenses

```bash
# These auto-convert to your default currency (UZS)
finance add $50 "Amazon purchase"
finance add €30 "App subscription"
finance add 100 USD "Online course"
```

### Set Default Currency

```bash
finance currency         # Show current
finance currency USD     # Change default
```

**Rate caching:** Rates refresh every 6 hours automatically.

---

## 💡 Smart Insights

AI-powered spending analysis and alerts.

```bash
finance insights    # Full insights report
finance summary     # Quick daily summary
finance digest      # Weekly digest
```

### What Insights Shows

- **Spending velocity** — daily/weekly/monthly averages
- **Period comparison** — this week vs last week
- **Category changes** — which categories went up/down
- **Anomaly detection** — unusually large expenses flagged
- **Goal progress** — how much to save daily
- **Recurring due** — subscriptions due today

### Example Output

```
💡 Smart Insights
━━━━━━━━━━━━━━━━━━━━━

📈 Spending Velocity
   Daily avg: 85,000 UZS
   This month so far: 1,200,000 UZS
   Projected month total: 2,550,000 UZS

📊 This Week vs Last Week
   📈 Spending UP 23%
   This week: 595,000 UZS
   Last week: 484,000 UZS

🏷️ Notable Category Changes
   🍔 food: ↑ 45%
   🚗 transport: ↓ 20%

⚠️ Alerts
   • Unusually large expense: 350,000 on electronics

🎯 Savings Goals
   Need to save: 50,000 UZS/day
   Next deadline: Laptop in 45 days
```

---

## Income & Assets

### Log Income

```bash
finance income 5000000 "salary"
finance income 500k "freelance project"
```

Income types auto-detected: salary, freelance, business, investment, gift

### Manage Assets

```bash
finance asset add "Bank Account" 10000000 cash
finance asset add "Stocks" 5000000 stocks
finance asset add "Bitcoin" 2000000 crypto
finance asset remove "Old Account"
finance asset list
finance portfolio          # Net worth summary
```

Asset types: cash, stocks, crypto, realestate, savings, investments

---

## Analysis

```bash
finance trends [days]      # Spending patterns over time
finance compare [days]     # Compare current vs previous period
finance budget <daily>     # Check against daily budget
```

### Budget Check

```bash
finance budget 100k
```

Shows:
- Today's spending vs budget
- Week's spending vs weekly budget (7x daily)
- Remaining amounts
- Over-budget warnings

---

## Categories

Auto-detected from description:

| Category | Keywords |
|----------|----------|
| 🍔 Food | lunch, dinner, cafe, restaurant, grocery |
| 🚗 Transport | taxi, uber, bus, metro, fuel |
| 🛍️ Shopping | clothes, shoes, shopping |
| 📱 Tech | phone, laptop, headphones |
| 🎮 Entertainment | movie, game, netflix, spotify |
| 📚 Education | book, course, school |
| 💊 Health | medicine, pharmacy, doctor, gym |
| 🏠 Home | rent, utility, furniture, internet |
| 💇 Personal | haircut, barber, salon |
| 🎁 Gifts | gift, present |
| ✈️ Travel | travel, flight, hotel |
| 🔄 Subscriptions | subscription, monthly, plan |

---

## Data Storage

All data stored locally in `~/.finance-tracker/`:

```
~/.finance-tracker/
├── transactions.json     # All expenses
├── FINANCE_LOG.md        # Human-readable log
├── portfolio.json        # Assets
├── income.json           # Income records
├── recurring.json        # Recurring expenses
├── goals.json            # Savings goals
└── exchange_rates.json   # Cached rates
```

## Export

```bash
finance export csv
finance export json
```

---

## Telegram Integration

For quick logging in chat, common patterns:

```
"spent 50k lunch" → finance add 50000 "lunch"
"taxi 15k"        → finance add 15000 "taxi"
"coffee 8k"       → finance add 8000 "coffee"
```

### Heartbeat Integration

Add to your HEARTBEAT.md for automated processing:

```markdown
## Finance (daily)
- Run: finance recurring process
- Run: finance summary
```

---

## Complete Command Reference

```
EXPENSES:
  finance add <amt> "<desc>"        Log expense
  finance undo                      Remove last
  finance edit <id> [--amount=X]    Edit transaction
  finance delete <id>               Delete transaction
  finance report [period]           Spending report
  finance recent [n]                Recent transactions
  finance search "<query>"          Search

RECURRING:
  finance recurring                 List all
  finance recurring add ...         Add subscription
  finance recurring remove <id>     Remove
  finance recurring process         Log due items
  finance recurring due             Show due today

GOALS:
  finance goal                      List goals
  finance goal add "<name>" <target> [--by=DATE]
  finance goal update "<name>" <amt>
  finance goal set "<name>" <amt>
  finance goal remove "<name>"

CURRENCY:
  finance rates [currency]          Exchange rates
  finance convert <amt> <from> <to>
  finance currency [code]           Get/set currency

INCOME & ASSETS:
  finance income <amt> "<desc>"
  finance asset add/remove/list
  finance portfolio

ANALYSIS:
  finance insights                  Smart analysis
  finance summary                   Daily summary
  finance digest                    Weekly digest
  finance trends [days]
  finance compare [days]
  finance budget <daily>

OTHER:
  finance categories
  finance export [csv|json]
  finance help
```

---

## Tips

1. **Use 'k' for thousands** — `50k` is faster than `50000`
2. **Currency prefix** — `$50` auto-converts
3. **Daily recurring check** — run `finance recurring process` in heartbeat
4. **Weekly insights** — run `finance digest` for summaries
5. **Goal tracking** — update goals when you save money
6. **Budget alerts** — run `finance budget 100k` to stay on track

---

Made with 🦞 by Salen

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "salen-project",
  "slug": "finance-tracker",
  "displayName": "Finance Tracker",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1769925179589,
    "commit": "https://github.com/clawdbot/skills/commit/fea5a723138944f9d62373f54cac4e2e4ed95e46"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1769863482457,
      "commit": "https://github.com/clawdbot/skills/commit/221bfbe0ef554502e6e9f287fa08a6207143f9ca"
    }
  ]
}
```

### bin/finance.py

```python
#!/usr/bin/env python3
"""
Finance Tracker CLI v2.0
Complete personal finance management with recurring expenses, goals, multi-currency, and insights.

Usage:
    finance add <amount> "<description>"
    finance undo
    finance edit <id> [--amount=X] [--desc="Y"]
    finance recurring add <amount> "<desc>" <frequency>
    finance goal add "<name>" <target> [--by=DATE]
    finance insights
    finance rates
    ... and more. Run 'finance help' for full list.
"""

import sys
import os
import json

# Add lib to path - resolve symlinks
script_dir = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, os.path.join(script_dir, '..', 'lib'))

from categories import detect_category, get_emoji, list_categories, CATEGORIES
from storage import get_storage
from reports import generate_report, list_recent, search_transactions
from parser import parse_expense, parse_amount, format_confirmation, format_error
from portfolio import get_portfolio, Portfolio
from trends import analyze_trends, compare_periods, get_budget_status
from recurring import get_recurring_manager
from goals import get_goals_manager
from currency import get_converter
from insights import get_insights, get_daily_summary, get_weekly_digest


def parse_cli_amount(amount_str: str) -> int:
    """Parse amount from CLI, supporting k suffix and currency."""
    converter = get_converter()
    storage = get_storage()
    default_currency = storage.get_currency()
    
    amount, original_currency = converter.parse_amount(amount_str, default_currency)
    return amount


def cmd_add(args):
    """Add an expense."""
    if len(args) < 2:
        print(format_error("parse_failed", "Usage: finance add 50000 \"lunch\""))
        return 1
    
    amount = parse_cli_amount(args[0])
    
    if amount is None or amount <= 0:
        print(format_error("invalid_amount"))
        return 1
    
    # Get description
    description = " ".join(args[1:]).strip('"\'')
    
    if not description:
        print(format_error("no_description"))
        return 1
    
    # Add transaction
    storage = get_storage()
    tx = storage.add_transaction(amount, description)
    
    print(format_confirmation(
        tx["amount"],
        tx["category"],
        tx["description"],
        storage.get_currency()
    ))
    
    return 0


def cmd_undo(args):
    """Undo the last transaction."""
    storage = get_storage()
    removed = storage.undo_last()
    
    if removed:
        emoji = get_emoji(removed["category"])
        print(f"↩️ Removed: {emoji} {removed['amount']:,} — {removed['description']}")
    else:
        print("❌ No transactions to undo.")
    
    return 0


def cmd_edit(args):
    """Edit a transaction."""
    if len(args) < 1:
        print("❌ Usage: finance edit <id> [--amount=X] [--desc=\"Y\"] [--category=Z]")
        return 1
    
    try:
        tx_id = int(args[0])
    except ValueError:
        print("❌ Invalid transaction ID")
        return 1
    
    amount = None
    description = None
    category = None
    
    for arg in args[1:]:
        if arg.startswith("--amount="):
            amount = parse_cli_amount(arg.split("=", 1)[1])
        elif arg.startswith("--desc="):
            description = arg.split("=", 1)[1].strip('"\'')
        elif arg.startswith("--category="):
            category = arg.split("=", 1)[1].strip('"\'')
    
    storage = get_storage()
    tx = storage.edit_transaction(tx_id, amount, description, category)
    
    if tx:
        emoji = get_emoji(tx["category"])
        print(f"✏️ Updated: {emoji} {tx['amount']:,} — {tx['description']}")
    else:
        print(f"❌ Transaction #{tx_id} not found")
    
    return 0


def cmd_delete(args):
    """Delete a specific transaction."""
    if len(args) < 1:
        print("❌ Usage: finance delete <id>")
        return 1
    
    try:
        tx_id = int(args[0])
    except ValueError:
        print("❌ Invalid transaction ID")
        return 1
    
    storage = get_storage()
    if storage.delete_transaction(tx_id):
        print(f"🗑️ Deleted transaction #{tx_id}")
    else:
        print(f"❌ Transaction #{tx_id} not found")
    
    return 0


def cmd_report(args):
    """Generate spending report."""
    period = args[0] if args else "month"
    print(generate_report(period))
    return 0


def cmd_recent(args):
    """List recent transactions."""
    n = int(args[0]) if args else 5
    print(list_recent(n))
    return 0


def cmd_search(args):
    """Search transactions."""
    if not args:
        print(format_error("parse_failed", "Usage: finance search \"food\""))
        return 1
    
    query = " ".join(args).strip('"\'')
    print(search_transactions(query))
    return 0


def cmd_categories(args):
    """List all categories."""
    print(list_categories())
    return 0


def cmd_export(args):
    """Export transactions."""
    format_type = args[0] if args else "csv"
    storage = get_storage()
    
    if format_type == "csv":
        print(storage.export_csv())
    elif format_type == "json":
        transactions = storage.get_transactions()
        print(json.dumps(transactions, indent=2, ensure_ascii=False))
    else:
        print(f"Unknown format: {format_type}. Use 'csv' or 'json'.")
        return 1
    
    return 0


def cmd_currency(args):
    """Get or set currency, or show rates."""
    storage = get_storage()
    
    if args:
        storage.set_currency(args[0])
        print(f"✅ Currency set to {args[0].upper()}")
    else:
        print(f"💱 Currency: {storage.get_currency()}")
    
    return 0


def cmd_rates(args):
    """Show exchange rates."""
    converter = get_converter()
    
    if args:
        print(converter.get_rate_info(args[0]))
    else:
        print(converter.get_rates_report())
    
    return 0


def cmd_convert(args):
    """Convert between currencies."""
    if len(args) < 3:
        print("❌ Usage: finance convert 100 USD UZS")
        return 1
    
    try:
        amount = float(args[0].replace('k', '000').replace('K', '000'))
    except ValueError:
        print("❌ Invalid amount")
        return 1
    
    from_curr = args[1].upper()
    to_curr = args[2].upper()
    
    converter = get_converter()
    converted, rate = converter.convert(amount, from_curr, to_curr)
    
    from_formatted = converter.format_amount(amount, from_curr)
    to_formatted = converter.format_amount(converted, to_curr)
    
    print(f"💱 {from_formatted} = {to_formatted}")
    print(f"   Rate: 1 {from_curr} = {rate:.4f} {to_curr}")
    
    return 0


def cmd_income(args):
    """Log income."""
    if len(args) < 2:
        print("❌ Usage: finance income 5000000 \"salary\"")
        return 1
    
    amount = parse_cli_amount(args[0])
    if amount <= 0:
        print("❌ Invalid amount")
        return 1
    
    description = " ".join(args[1:]).strip('"\'')
    
    # Detect income type
    income_type = "other"
    desc_lower = description.lower()
    if any(w in desc_lower for w in ["salary", "wage", "paycheck"]):
        income_type = "salary"
    elif any(w in desc_lower for w in ["freelance", "gig", "contract"]):
        income_type = "freelance"
    elif any(w in desc_lower for w in ["business", "sales", "revenue"]):
        income_type = "business"
    elif any(w in desc_lower for w in ["dividend", "interest", "investment"]):
        income_type = "investment"
    elif any(w in desc_lower for w in ["gift", "bonus"]):
        income_type = "gift"
    
    portfolio = get_portfolio()
    income = portfolio.add_income(amount, description, income_type)
    
    emoji = Portfolio.INCOME_TYPES.get(income_type, {}).get("emoji", "💰")
    print(f"✅ Income logged: {emoji} {amount:,} UZS — {description}")
    return 0


def cmd_asset(args):
    """Manage assets."""
    if len(args) < 1:
        portfolio = get_portfolio()
        print(portfolio.get_portfolio_report())
        return 0
    
    action = args[0].lower()
    portfolio = get_portfolio()
    
    if action == "add" and len(args) >= 3:
        name = args[1].strip('"\'')
        value = parse_cli_amount(args[2])
        
        if value <= 0:
            print("❌ Invalid value")
            return 1
        
        asset_type = args[3] if len(args) > 3 else "other"
        asset = portfolio.add_asset(name, value, asset_type)
        
        emoji = Portfolio.ASSET_TYPES.get(asset_type, {}).get("emoji", "📦")
        print(f"✅ Asset added: {emoji} {name} = {value:,} UZS")
        return 0
    
    elif action == "remove" and len(args) >= 2:
        name = args[1].strip('"\'')
        if portfolio.remove_asset(name):
            print(f"✅ Removed: {name}")
        else:
            print(f"❌ Asset not found: {name}")
        return 0
    
    elif action == "list":
        print(portfolio.get_portfolio_report())
        return 0
    
    else:
        print("Usage: finance asset [add|remove|list] ...")
        return 1


def cmd_portfolio(args):
    """Show portfolio/net worth."""
    portfolio = get_portfolio()
    print(portfolio.get_portfolio_report())
    return 0


def cmd_trends(args):
    """Analyze spending trends."""
    days = int(args[0]) if args else 90
    print(analyze_trends(days))
    return 0


def cmd_compare(args):
    """Compare spending between periods."""
    days = int(args[0]) if args else 30
    print(compare_periods(days, days))
    return 0


def cmd_budget(args):
    """Check budget status."""
    if not args:
        print("Usage: finance budget <daily_amount>")
        print("Example: finance budget 100000")
        return 1
    
    daily = parse_cli_amount(args[0])
    if daily <= 0:
        print("❌ Invalid amount")
        return 1
    
    print(get_budget_status(daily))
    return 0


# ===== RECURRING COMMANDS =====

def cmd_recurring(args):
    """Manage recurring expenses."""
    if len(args) < 1:
        recurring = get_recurring_manager()
        print(recurring.get_report())
        return 0
    
    action = args[0].lower()
    recurring = get_recurring_manager()
    
    if action == "add" and len(args) >= 4:
        amount = parse_cli_amount(args[1])
        description = args[2].strip('"\'')
        frequency = args[3].lower()
        
        # Parse optional --day=X
        day = None
        for arg in args[4:]:
            if arg.startswith("--day="):
                day = int(arg.split("=")[1])
        
        if frequency not in recurring.FREQUENCIES:
            print(f"❌ Invalid frequency. Use: {', '.join(recurring.FREQUENCIES.keys())}")
            return 1
        
        item = recurring.add_recurring(amount, description, frequency, day)
        emoji = get_emoji(item["category"])
        print(f"✅ Recurring added: {emoji} {amount:,} — {description} ({frequency})")
        return 0
    
    elif action == "remove" and len(args) >= 2:
        id_or_name = args[1].strip('"\'')
        if recurring.remove_recurring(id_or_name):
            print(f"✅ Removed recurring expense")
        else:
            print(f"❌ Not found: {id_or_name}")
        return 0
    
    elif action == "list":
        print(recurring.get_report())
        return 0
    
    elif action == "process":
        logged = recurring.process_due()
        if logged:
            print(f"✅ Processed {len(logged)} recurring expense(s)")
            for tx in logged:
                emoji = get_emoji(tx["category"])
                print(f"   {emoji} {tx['amount']:,} — {tx['description']}")
        else:
            print("✅ No recurring expenses due today")
        return 0
    
    elif action == "due":
        due = recurring.get_due_today()
        if due:
            print("🔄 Due Today:")
            for item in due:
                emoji = get_emoji(item["category"])
                print(f"   {emoji} {item['amount']:,} — {item['description']}")
        else:
            print("✅ Nothing due today")
        return 0
    
    else:
        print("Usage: finance recurring [add|remove|list|process|due]")
        return 1


# ===== GOAL COMMANDS =====

def cmd_goal(args):
    """Manage savings goals."""
    if len(args) < 1:
        goals = get_goals_manager()
        print(goals.get_report())
        return 0
    
    action = args[0].lower()
    goals = get_goals_manager()
    
    if action == "add" and len(args) >= 3:
        name = args[1].strip('"\'')
        target = parse_cli_amount(args[2])
        
        # Parse optional --by=DATE, --current=X
        deadline = None
        current = 0
        for arg in args[3:]:
            if arg.startswith("--by="):
                deadline = arg.split("=")[1]
            elif arg.startswith("--current="):
                current = parse_cli_amount(arg.split("=")[1])
        
        goal = goals.add_goal(name, target, deadline, current)
        print(f"🎯 Goal added: {name}")
        print(f"   Target: {target:,} UZS")
        if deadline:
            print(f"   Deadline: {deadline}")
        return 0
    
    elif action == "update" and len(args) >= 3:
        name = args[1].strip('"\'')
        amount = parse_cli_amount(args[2])
        
        goal = goals.update_goal(name, amount)
        if goal:
            progress = goals.get_goal_progress(goal)
            print(f"✅ Added {amount:,} to {goal['name']}")
            print(f"   Progress: {progress['current']:,} / {progress['target']:,} ({progress['percentage']:.0f}%)")
            if goal.get("completed"):
                print(f"   🎉 GOAL COMPLETED!")
        else:
            print(f"❌ Goal not found: {name}")
        return 0
    
    elif action == "set" and len(args) >= 3:
        name = args[1].strip('"\'')
        amount = parse_cli_amount(args[2])
        
        goal = goals.set_goal_amount(name, amount)
        if goal:
            progress = goals.get_goal_progress(goal)
            print(f"✅ Set {goal['name']} to {amount:,}")
            print(f"   Progress: {progress['percentage']:.0f}%")
        else:
            print(f"❌ Goal not found: {name}")
        return 0
    
    elif action == "remove" and len(args) >= 2:
        name = args[1].strip('"\'')
        if goals.remove_goal(name):
            print(f"✅ Removed goal: {name}")
        else:
            print(f"❌ Goal not found: {name}")
        return 0
    
    elif action == "list":
        print(goals.get_report())
        return 0
    
    else:
        print("Usage: finance goal [add|update|set|remove|list]")
        print("  add <name> <target> [--by=DATE]")
        print("  update <name> <amount>  (adds to current)")
        print("  set <name> <amount>     (sets current)")
        return 1


# ===== INSIGHTS =====

def cmd_insights(args):
    """Show smart insights."""
    print(get_insights())
    return 0


def cmd_summary(args):
    """Quick daily summary."""
    print(get_daily_summary())
    return 0


def cmd_digest(args):
    """Weekly digest."""
    print(get_weekly_digest())
    return 0


# ===== QUICK SHORTCUTS =====

def cmd_quick(args):
    """Show quick action buttons info."""
    print("""
⚡ Quick Actions for Telegram

These shortcuts work in chat:
• "spent 50k lunch" → finance add 50000 "lunch"
• "taxi 15k" → finance add 15000 "taxi"  
• "coffee 8k" → finance add 8000 "coffee"

Common patterns:
• <amount>k <description>
• spent <amount> <description>
• bought <description> <amount>

Or use inline buttons (if enabled in your bot).
""")
    return 0


def cmd_help(args):
    """Show help."""
    help_text = """
💰 Finance Tracker v2.0 — Complete Personal Finance

EXPENSES:
  finance add <amount> "<desc>"     Log an expense
  finance undo                      Remove last transaction
  finance edit <id> [--amount=X]    Edit a transaction
  finance delete <id>               Delete a transaction
  finance report [period]           View spending report
  finance recent [n]                List recent transactions
  finance search "<query>"          Search transactions

RECURRING:
  finance recurring                 List recurring expenses
  finance recurring add <amt> "<desc>" <freq>  Add recurring
  finance recurring remove <id>     Remove recurring
  finance recurring process         Log all due today
  finance recurring due             Show what's due

GOALS:
  finance goal                      List savings goals
  finance goal add "<name>" <target> [--by=DATE]
  finance goal update "<name>" <amount>  Add to goal
  finance goal set "<name>" <amount>     Set goal amount
  finance goal remove "<name>"

CURRENCY:
  finance rates                     Show exchange rates
  finance rates USD                 Show specific rate
  finance convert 100 USD UZS       Convert currencies
  finance currency [code]           Get/set default currency

INCOME & ASSETS:
  finance income <amount> "<desc>"  Log income
  finance asset add "<name>" <value> [type]
  finance portfolio                 Show net worth

ANALYSIS:
  finance insights                  Smart spending insights
  finance summary                   Quick daily summary
  finance digest                    Weekly digest
  finance trends [days]             Analyze patterns
  finance compare [days]            Compare periods
  finance budget <daily_amount>     Check budget status

OTHER:
  finance categories                List expense categories
  finance export [csv|json]         Export data

EXAMPLES:
  finance add 50k "lunch at cafe"
  finance add $20 "online purchase"
  finance recurring add 110k "mobile" monthly --day=1
  finance goal add "Laptop" 5000000 --by=2026-06-01
  finance goal update "Laptop" 500k
  finance insights

AMOUNT FORMATS:
  50000, 50k, 50K, $50, €100, 100 USD

FREQUENCIES: daily, weekly, biweekly, monthly, quarterly, yearly

TIPS:
  • Use 'k' for thousands: 50k = 50,000
  • Prefix with $ or € for auto-conversion
  • Categories are auto-detected from description
  • Data stored in ~/.finance-tracker/
"""
    print(help_text)
    return 0


def main():
    if len(sys.argv) < 2:
        cmd_help([])
        return 0
    
    command = sys.argv[1].lower()
    args = sys.argv[2:]
    
    commands = {
        # Core
        "add": cmd_add,
        "undo": cmd_undo,
        "edit": cmd_edit,
        "delete": cmd_delete,
        "report": cmd_report,
        "recent": cmd_recent,
        "search": cmd_search,
        "categories": cmd_categories,
        "export": cmd_export,
        
        # Currency
        "currency": cmd_currency,
        "rates": cmd_rates,
        "convert": cmd_convert,
        
        # Income & Assets
        "income": cmd_income,
        "asset": cmd_asset,
        "portfolio": cmd_portfolio,
        "networth": cmd_portfolio,
        
        # Analysis
        "trends": cmd_trends,
        "analyze": cmd_trends,
        "compare": cmd_compare,
        "budget": cmd_budget,
        "insights": cmd_insights,
        "summary": cmd_summary,
        "digest": cmd_digest,
        
        # Recurring
        "recurring": cmd_recurring,
        "recur": cmd_recurring,
        "sub": cmd_recurring,
        "subscription": cmd_recurring,
        
        # Goals
        "goal": cmd_goal,
        "goals": cmd_goal,
        "save": cmd_goal,
        "saving": cmd_goal,
        
        # Other
        "quick": cmd_quick,
        "help": cmd_help,
        "--help": cmd_help,
        "-h": cmd_help,
    }
    
    if command in commands:
        return commands[command](args)
    else:
        print(f"Unknown command: {command}")
        print("Run 'finance help' for usage.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### lib/__init__.py

```python
"""Finance Tracker Library"""

from .categories import CATEGORIES, detect_category, get_emoji, get_name, list_categories
from .storage import FinanceStorage, get_storage
from .reports import generate_report, list_recent, search_transactions
from .parser import parse_expense, parse_amount, format_confirmation, format_error

__all__ = [
    "CATEGORIES",
    "detect_category",
    "get_emoji",
    "get_name", 
    "list_categories",
    "FinanceStorage",
    "get_storage",
    "generate_report",
    "list_recent",
    "search_transactions",
    "parse_expense",
    "parse_amount",
    "format_confirmation",
    "format_error",
]
```

### lib/categories.py

```python
"""
Finance Tracker — Category Definitions
Professional expense categorization with smart keyword detection
"""

CATEGORIES = {
    # Food & Dining
    "food": {
        "emoji": "🍔",
        "name": "Food & Dining",
        "keywords": [
            "food", "lunch", "dinner", "breakfast", "meal", "restaurant", 
            "cafe", "coffee", "snack", "grocery", "groceries", "supermarket",
            "eat", "eating", "pizza", "burger", "sushi", "takeout", "delivery",
            "ovqat", "tushlik", "nonushta", "kechki", "choy", "restoran"
        ]
    },
    
    # Transportation
    "transport": {
        "emoji": "🚗",
        "name": "Transportation",
        "keywords": [
            "taxi", "uber", "yandex", "bus", "metro", "subway", "train",
            "transport", "fuel", "gas", "petrol", "benzin", "parking",
            "fare", "ride", "driving", "car", "avtobuz", "taksi", "marshrutka"
        ]
    },
    
    # Shopping & Clothes
    "shopping": {
        "emoji": "🛍️",
        "name": "Shopping",
        "keywords": [
            "clothes", "clothing", "shirt", "pants", "jeans", "shoes", 
            "jacket", "coat", "dress", "shopping", "mall", "store",
            "kiyim", "oyoq kiyim", "ko'ylak", "shim", "kurtka"
        ]
    },
    
    # Technology
    "tech": {
        "emoji": "📱",
        "name": "Technology",
        "keywords": [
            "phone", "laptop", "computer", "headphones", "earbuds", "cable",
            "charger", "tech", "electronics", "gadget", "software", "app",
            "subscription", "iphone", "android", "macbook", "tablet", "ipad"
        ]
    },
    
    # Entertainment
    "entertainment": {
        "emoji": "🎮",
        "name": "Entertainment",
        "keywords": [
            "movie", "movies", "cinema", "game", "games", "gaming", "concert",
            "netflix", "spotify", "youtube", "premium", "fun", "party",
            "club", "bar", "entertainment", "stream", "kino", "o'yin"
        ]
    },
    
    # Education
    "education": {
        "emoji": "📚",
        "name": "Education",
        "keywords": [
            "book", "books", "course", "courses", "school", "university",
            "education", "learning", "class", "tutor", "tutoring", "lesson",
            "study", "studying", "exam", "test", "kitob", "darslik", "kurs",
            "o'qish", "ta'lim", "maktab", "universitet"
        ]
    },
    
    # Health & Medical
    "health": {
        "emoji": "💊",
        "name": "Health & Medical",
        "keywords": [
            "medicine", "pharmacy", "doctor", "hospital", "clinic", "health",
            "medical", "prescription", "pills", "vitamins", "gym", "fitness",
            "workout", "dori", "apteka", "shifoxona", "doktor", "vrach"
        ]
    },
    
    # Home & Utilities
    "home": {
        "emoji": "🏠",
        "name": "Home & Utilities",
        "keywords": [
            "rent", "utility", "utilities", "electricity", "water", "gas",
            "internet", "wifi", "furniture", "home", "house", "apartment",
            "cleaning", "repair", "maintenance", "uy", "kvartira", "ijara",
            "kommunal", "elektr", "suv"
        ]
    },
    
    # Personal Care
    "personal": {
        "emoji": "💇",
        "name": "Personal Care",
        "keywords": [
            "haircut", "barber", "salon", "spa", "massage", "grooming",
            "cosmetics", "makeup", "skincare", "personal", "beauty",
            "sartarosh", "soch", "salon"
        ]
    },
    
    # Gifts & Donations
    "gifts": {
        "emoji": "🎁",
        "name": "Gifts & Donations",
        "keywords": [
            "gift", "gifts", "present", "birthday", "wedding", "donation",
            "charity", "tip", "tips", "sovg'a", "tug'ilgan kun", "to'y"
        ]
    },
    
    # Subscriptions
    "subscriptions": {
        "emoji": "🔄",
        "name": "Subscriptions",
        "keywords": [
            "subscription", "monthly", "annual", "yearly", "membership",
            "premium", "pro", "plus", "obuna"
        ]
    },
    
    # Communication
    "communication": {
        "emoji": "📞",
        "name": "Communication",
        "keywords": [
            "phone bill", "mobile", "sim", "data", "minutes", "sms",
            "call", "calling", "telefon", "aloqa", "mobil"
        ]
    },
    
    # Travel
    "travel": {
        "emoji": "✈️",
        "name": "Travel",
        "keywords": [
            "travel", "trip", "flight", "hotel", "hostel", "airbnb",
            "vacation", "holiday", "tourism", "tourist", "sayohat",
            "mehmonxona", "parvoz", "samolyot"
        ]
    },
    
    # Finance & Banking
    "finance": {
        "emoji": "🏦",
        "name": "Finance & Banking",
        "keywords": [
            "bank", "fee", "fees", "transfer", "atm", "commission",
            "interest", "loan", "credit", "debit", "bank xizmati"
        ]
    },
    
    # Other
    "other": {
        "emoji": "❓",
        "name": "Other",
        "keywords": []  # Default category
    }
}


def detect_category(text: str) -> str:
    """
    Detect category from description text.
    Returns category key (e.g., 'food', 'transport').
    Falls back to 'other' if no match.
    """
    text_lower = text.lower()
    
    # Check each category's keywords
    for category, data in CATEGORIES.items():
        if category == "other":
            continue
        for keyword in data["keywords"]:
            if keyword in text_lower:
                return category
    
    return "other"


def get_emoji(category: str) -> str:
    """Get emoji for a category."""
    return CATEGORIES.get(category, CATEGORIES["other"])["emoji"]


def get_name(category: str) -> str:
    """Get display name for a category."""
    return CATEGORIES.get(category, CATEGORIES["other"])["name"]


def list_categories() -> str:
    """Return formatted list of all categories."""
    lines = ["📋 Available Categories:", ""]
    for key, data in CATEGORIES.items():
        lines.append(f"  {data['emoji']} {data['name']} ({key})")
    return "\n".join(lines)


if __name__ == "__main__":
    # Test
    print(list_categories())
    print()
    print(f"'lunch at cafe' -> {detect_category('lunch at cafe')}")
    print(f"'taxi home' -> {detect_category('taxi home')}")
    print(f"'haircut' -> {detect_category('haircut')}")
    print(f"'random stuff' -> {detect_category('random stuff')}")
```

### lib/currency.py

```python
"""
Finance Tracker — Multi-Currency Support
Convert between currencies with live rates
"""

import json
import urllib.request
import urllib.error
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, Dict, Any, Tuple


class CurrencyConverter:
    """Handle multi-currency conversions with cached rates."""
    
    # Fallback rates (approximate, updated periodically)
    FALLBACK_RATES = {
        "USD": 1.0,
        "UZS": 12850.0,
        "EUR": 0.92,
        "RUB": 97.0,
        "GBP": 0.79,
        "CNY": 7.25,
        "JPY": 149.0,
        "KRW": 1350.0,
        "TRY": 32.0,
        "KZT": 450.0,
    }
    
    # Common currency symbols
    SYMBOLS = {
        "USD": "$",
        "UZS": "сум",
        "EUR": "€",
        "RUB": "₽",
        "GBP": "£",
        "CNY": "¥",
        "JPY": "¥",
        "KRW": "₩",
        "TRY": "₺",
        "KZT": "₸",
    }
    
    def __init__(self, data_dir: Optional[Path] = None):
        if data_dir is None:
            data_dir = Path.home() / ".finance-tracker"
        
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        self.rates_file = self.data_dir / "exchange_rates.json"
        self.cache_hours = 6  # Refresh rates every 6 hours
    
    def _load_cached_rates(self) -> Optional[Dict[str, Any]]:
        """Load rates from cache if still valid."""
        if not self.rates_file.exists():
            return None
        
        try:
            with open(self.rates_file) as f:
                data = json.load(f)
            
            # Check if cache is still valid
            cached_at = datetime.fromisoformat(data["cached_at"])
            if datetime.now() - cached_at < timedelta(hours=self.cache_hours):
                return data["rates"]
        except:
            pass
        
        return None
    
    def _save_rates(self, rates: Dict[str, float]):
        """Save rates to cache."""
        with open(self.rates_file, 'w') as f:
            json.dump({
                "rates": rates,
                "cached_at": datetime.now().isoformat(),
                "base": "USD"
            }, f, indent=2)
    
    def _fetch_rates(self) -> Dict[str, float]:
        """Fetch current exchange rates from API."""
        try:
            # Using exchangerate-api.com (free, no API key needed for basic use)
            url = "https://open.er-api.com/v6/latest/USD"
            
            req = urllib.request.Request(url, headers={"User-Agent": "FinanceTracker/1.0"})
            with urllib.request.urlopen(req, timeout=5) as response:
                data = json.loads(response.read().decode())
            
            if data.get("result") == "success":
                return data["rates"]
        except Exception as e:
            pass
        
        # Try backup API
        try:
            url = "https://api.exchangerate.host/latest?base=USD"
            req = urllib.request.Request(url, headers={"User-Agent": "FinanceTracker/1.0"})
            with urllib.request.urlopen(req, timeout=5) as response:
                data = json.loads(response.read().decode())
            
            if data.get("success"):
                return data["rates"]
        except:
            pass
        
        return None
    
    def get_rates(self) -> Dict[str, float]:
        """Get current exchange rates (cached or fresh)."""
        # Try cache first
        rates = self._load_cached_rates()
        if rates:
            return rates
        
        # Fetch fresh rates
        rates = self._fetch_rates()
        if rates:
            self._save_rates(rates)
            return rates
        
        # Use fallback
        return self.FALLBACK_RATES
    
    def convert(
        self,
        amount: float,
        from_currency: str,
        to_currency: str
    ) -> Tuple[float, float]:
        """
        Convert amount between currencies.
        Returns (converted_amount, exchange_rate).
        """
        from_currency = from_currency.upper()
        to_currency = to_currency.upper()
        
        if from_currency == to_currency:
            return (amount, 1.0)
        
        rates = self.get_rates()
        
        # Get rates (relative to USD)
        from_rate = rates.get(from_currency, self.FALLBACK_RATES.get(from_currency, 1.0))
        to_rate = rates.get(to_currency, self.FALLBACK_RATES.get(to_currency, 1.0))
        
        # Convert: from_currency -> USD -> to_currency
        usd_amount = amount / from_rate
        converted = usd_amount * to_rate
        
        # Calculate direct exchange rate
        exchange_rate = to_rate / from_rate
        
        return (converted, exchange_rate)
    
    def format_amount(self, amount: float, currency: str) -> str:
        """Format amount with currency symbol."""
        currency = currency.upper()
        symbol = self.SYMBOLS.get(currency, currency)
        
        if currency in ["JPY", "KRW", "UZS", "KZT", "RUB"]:
            # No decimals for these currencies
            return f"{int(amount):,} {symbol}"
        else:
            return f"{symbol}{amount:,.2f}"
    
    def parse_amount(self, amount_str: str, default_currency: str = "UZS") -> Tuple[int, str]:
        """
        Parse amount string that might include currency.
        Returns (amount_in_default_currency, original_currency).
        
        Examples:
            "50000" -> (50000, "UZS")
            "$50" -> (converted_to_uzs, "USD")
            "50 USD" -> (converted_to_uzs, "USD")
            "€100" -> (converted_to_uzs, "EUR")
        """
        amount_str = amount_str.strip()
        original_currency = default_currency
        
        # Check for currency symbols at start
        symbol_to_currency = {v: k for k, v in self.SYMBOLS.items()}
        symbol_to_currency["$"] = "USD"
        symbol_to_currency["€"] = "EUR"
        symbol_to_currency["£"] = "GBP"
        symbol_to_currency["¥"] = "JPY"
        symbol_to_currency["₽"] = "RUB"
        
        for symbol, curr in symbol_to_currency.items():
            if amount_str.startswith(symbol):
                amount_str = amount_str[len(symbol):].strip()
                original_currency = curr
                break
        
        # Check for currency code at end
        for code in self.FALLBACK_RATES.keys():
            if amount_str.upper().endswith(code):
                amount_str = amount_str[:-len(code)].strip()
                original_currency = code
                break
        
        # Parse the number
        amount_str = amount_str.replace(",", "").replace(" ", "")
        amount_str = amount_str.replace("k", "000").replace("K", "000")
        
        try:
            amount = float(amount_str)
        except ValueError:
            return (0, default_currency)
        
        # Convert to default currency if different
        if original_currency != default_currency:
            converted, _ = self.convert(amount, original_currency, default_currency)
            return (int(converted), original_currency)
        
        return (int(amount), original_currency)
    
    def get_rate_info(self, currency: str = "USD") -> str:
        """Get formatted rate information."""
        rates = self.get_rates()
        currency = currency.upper()
        
        if currency not in rates and currency not in self.FALLBACK_RATES:
            return f"❌ Unknown currency: {currency}"
        
        rate = rates.get(currency, self.FALLBACK_RATES.get(currency))
        
        # Get UZS rate
        uzs_rate = rates.get("UZS", self.FALLBACK_RATES["UZS"])
        
        if currency == "USD":
            return f"💱 1 USD = {uzs_rate:,.0f} UZS"
        elif currency == "UZS":
            usd_per_uzs = 1 / uzs_rate
            return f"💱 1,000,000 UZS = ${1000000 * usd_per_uzs:,.2f} USD"
        else:
            # Convert to UZS
            uzs_per_unit, _ = self.convert(1, currency, "UZS")
            usd_per_unit, _ = self.convert(1, currency, "USD")
            return f"💱 1 {currency} = {uzs_per_unit:,.0f} UZS (${usd_per_unit:.2f})"
    
    def get_rates_report(self) -> str:
        """Generate a report of common exchange rates."""
        rates = self.get_rates()
        uzs_rate = rates.get("UZS", self.FALLBACK_RATES["UZS"])
        
        lines = [
            "💱 Exchange Rates",
            "━━━━━━━━━━━━━━━━━━━━━",
            f"📅 Base: 1 USD = {uzs_rate:,.0f} UZS",
            ""
        ]
        
        # Common currencies
        common = ["EUR", "RUB", "GBP", "CNY", "TRY", "KZT"]
        
        for curr in common:
            if curr in rates or curr in self.FALLBACK_RATES:
                uzs_per_unit, _ = self.convert(1, curr, "UZS")
                symbol = self.SYMBOLS.get(curr, curr)
                lines.append(f"   {symbol} 1 {curr} = {uzs_per_unit:,.0f} UZS")
        
        # Check cache status
        if self.rates_file.exists():
            try:
                with open(self.rates_file) as f:
                    data = json.load(f)
                cached_at = datetime.fromisoformat(data["cached_at"])
                age = datetime.now() - cached_at
                lines.append("")
                lines.append(f"⏰ Updated: {age.seconds // 3600}h {(age.seconds % 3600) // 60}m ago")
            except:
                pass
        
        return "\n".join(lines)


# Global instance
_converter: Optional[CurrencyConverter] = None

def get_converter(data_dir: Optional[Path] = None) -> CurrencyConverter:
    global _converter
    if _converter is None:
        _converter = CurrencyConverter(data_dir)
    return _converter
```

### lib/goals.py

```python
"""
Finance Tracker — Savings Goals
Track progress towards financial goals
"""

import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, List, Dict, Any

try:
    from .portfolio import get_portfolio
except ImportError:
    from portfolio import get_portfolio


class GoalsManager:
    """Manage savings goals and track progress."""
    
    def __init__(self, data_dir: Optional[Path] = None):
        if data_dir is None:
            data_dir = Path.home() / ".finance-tracker"
        
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        self.goals_file = self.data_dir / "goals.json"
        self._init_file()
    
    def _init_file(self):
        if not self.goals_file.exists():
            self._save({
                "goals": [],
                "created_at": datetime.now().isoformat()
            })
    
    def _load(self) -> Dict[str, Any]:
        try:
            with open(self.goals_file) as f:
                return json.load(f)
        except:
            return {"goals": []}
    
    def _save(self, data: Dict[str, Any]):
        with open(self.goals_file, 'w') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def add_goal(
        self,
        name: str,
        target_amount: int,
        deadline: Optional[str] = None,
        current_amount: int = 0,
        priority: str = "medium"
    ) -> Dict[str, Any]:
        """
        Add a new savings goal.
        
        Args:
            name: Name of the goal (e.g., "New Laptop")
            target_amount: Target amount to save
            deadline: Target date (ISO format or "YYYY-MM-DD")
            current_amount: Amount already saved towards this goal
            priority: low, medium, high
        """
        data = self._load()
        
        # Check for duplicate
        existing = next((g for g in data["goals"] if g["name"].lower() == name.lower()), None)
        if existing:
            # Update existing
            existing["target_amount"] = target_amount
            if deadline:
                existing["deadline"] = deadline
            existing["current_amount"] = current_amount
            existing["priority"] = priority
            existing["updated_at"] = datetime.now().isoformat()
            self._save(data)
            return existing
        
        goal = {
            "id": len(data["goals"]) + 1,
            "name": name,
            "target_amount": target_amount,
            "current_amount": current_amount,
            "deadline": deadline,
            "priority": priority,
            "completed": False,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        
        data["goals"].append(goal)
        self._save(data)
        return goal
    
    def update_goal(self, id_or_name: str, amount: int) -> Optional[Dict[str, Any]]:
        """Add to the current amount of a goal."""
        data = self._load()
        
        for goal in data["goals"]:
            if str(goal["id"]) == str(id_or_name) or goal["name"].lower() == id_or_name.lower():
                goal["current_amount"] += amount
                goal["updated_at"] = datetime.now().isoformat()
                
                # Check if completed
                if goal["current_amount"] >= goal["target_amount"]:
                    goal["completed"] = True
                    goal["completed_at"] = datetime.now().isoformat()
                
                self._save(data)
                return goal
        
        return None
    
    def set_goal_amount(self, id_or_name: str, amount: int) -> Optional[Dict[str, Any]]:
        """Set the current amount of a goal (not add)."""
        data = self._load()
        
        for goal in data["goals"]:
            if str(goal["id"]) == str(id_or_name) or goal["name"].lower() == id_or_name.lower():
                goal["current_amount"] = amount
                goal["updated_at"] = datetime.now().isoformat()
                
                if goal["current_amount"] >= goal["target_amount"]:
                    goal["completed"] = True
                    goal["completed_at"] = datetime.now().isoformat()
                
                self._save(data)
                return goal
        
        return None
    
    def remove_goal(self, id_or_name: str) -> bool:
        """Remove a goal."""
        data = self._load()
        original_len = len(data["goals"])
        
        data["goals"] = [
            g for g in data["goals"]
            if str(g["id"]) != str(id_or_name) and g["name"].lower() != id_or_name.lower()
        ]
        
        if len(data["goals"]) < original_len:
            self._save(data)
            return True
        return False
    
    def get_goals(self, active_only: bool = True) -> List[Dict[str, Any]]:
        """Get all goals."""
        data = self._load()
        goals = data["goals"]
        
        if active_only:
            goals = [g for g in goals if not g.get("completed", False)]
        
        # Sort by priority and deadline
        priority_order = {"high": 0, "medium": 1, "low": 2}
        return sorted(goals, key=lambda x: (
            priority_order.get(x.get("priority", "medium"), 1),
            x.get("deadline") or "9999-12-31"
        ))
    
    def get_goal_progress(self, goal: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate progress details for a goal."""
        current = goal["current_amount"]
        target = goal["target_amount"]
        remaining = max(0, target - current)
        percentage = min(100, (current / target * 100)) if target > 0 else 0
        
        result = {
            "current": current,
            "target": target,
            "remaining": remaining,
            "percentage": percentage,
            "completed": current >= target
        }
        
        # Calculate required savings rate if deadline exists
        if goal.get("deadline") and remaining > 0:
            try:
                deadline = datetime.fromisoformat(goal["deadline"].replace("Z", "+00:00"))
                if deadline.tzinfo is None:
                    deadline = deadline.replace(tzinfo=None)
                    
                now = datetime.now()
                days_left = (deadline.date() - now.date()).days
                
                if days_left > 0:
                    result["days_left"] = days_left
                    result["daily_required"] = remaining // days_left
                    result["weekly_required"] = (remaining * 7) // days_left
                    result["monthly_required"] = (remaining * 30) // days_left
                elif days_left <= 0:
                    result["overdue"] = True
                    result["days_overdue"] = abs(days_left)
            except:
                pass
        
        return result
    
    def get_report(self) -> str:
        """Generate a goals report."""
        goals = self.get_goals(active_only=False)
        active = [g for g in goals if not g.get("completed", False)]
        completed = [g for g in goals if g.get("completed", False)]
        
        if not goals:
            return "🎯 Savings Goals\n━━━━━━━━━━━━━━━━━━━━━\n\n📭 No goals set.\n\nAdd one: finance goal add \"Laptop\" 5000000 --by=2026-06-01"
        
        lines = [
            "🎯 Savings Goals",
            "━━━━━━━━━━━━━━━━━━━━━"
        ]
        
        # Active goals
        if active:
            total_target = sum(g["target_amount"] for g in active)
            total_saved = sum(g["current_amount"] for g in active)
            
            lines.append(f"💰 Total Saved: {total_saved:,} / {total_target:,} UZS")
            lines.append("")
            
            for goal in active:
                progress = self.get_goal_progress(goal)
                pct = progress["percentage"]
                
                # Progress bar
                filled = int(pct / 10)
                bar = "█" * filled + "░" * (10 - filled)
                
                priority_emoji = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(goal.get("priority", "medium"), "🟡")
                
                lines.append(f"{priority_emoji} **{goal['name']}**")
                lines.append(f"   [{bar}] {pct:.0f}%")
                lines.append(f"   {progress['current']:,} / {progress['target']:,} UZS")
                
                if progress.get("overdue"):
                    lines.append(f"   ⚠️ Overdue by {progress['days_overdue']} days!")
                elif progress.get("days_left"):
                    lines.append(f"   📅 {progress['days_left']} days left — need {progress['daily_required']:,}/day")
                
                lines.append("")
        
        # Completed goals
        if completed:
            lines.append("✅ Completed:")
            for goal in completed[-3:]:  # Show last 3
                lines.append(f"   🏆 {goal['name']} ({goal['target_amount']:,} UZS)")
        
        return "\n".join(lines)
    
    def get_daily_target(self) -> int:
        """Calculate total daily savings needed across all goals."""
        total = 0
        
        for goal in self.get_goals():
            progress = self.get_goal_progress(goal)
            if progress.get("daily_required"):
                total += progress["daily_required"]
        
        return total


# Global instance
_goals: Optional[GoalsManager] = None

def get_goals_manager(data_dir: Optional[Path] = None) -> GoalsManager:
    global _goals
    if _goals is None:
        _goals = GoalsManager(data_dir)
    return _goals
```

### lib/insights.py

```python
"""
Finance Tracker — Smart Insights
Analyze spending patterns and provide actionable alerts
"""

from datetime import datetime, timedelta
from collections import defaultdict
from typing import List, Dict, Any, Optional

try:
    from .storage import get_storage
    from .categories import get_emoji
    from .recurring import get_recurring_manager
    from .goals import get_goals_manager
except ImportError:
    from storage import get_storage
    from categories import get_emoji
    from recurring import get_recurring_manager
    from goals import get_goals_manager


def get_spending_velocity(days: int = 30) -> Dict[str, Any]:
    """Calculate spending velocity and project end-of-period totals."""
    storage = get_storage()
    
    transactions = storage.get_transactions(days=days)
    if not transactions:
        return {"has_data": False}
    
    total = sum(tx["amount"] for tx in transactions)
    
    # Get actual days with transactions
    dates = set()
    for tx in transactions:
        dt = datetime.fromisoformat(tx["date"])
        dates.add(dt.date())
    
    if len(dates) == 0:
        return {"has_data": False}
    
    # Calculate daily average based on actual spending days
    daily_avg = total / len(dates)
    
    # Project to end of month
    now = datetime.now()
    if now.month == 12:
        next_month = datetime(now.year + 1, 1, 1)
    else:
        next_month = datetime(now.year, now.month + 1, 1)
    days_left_in_month = (next_month - now).days
    
    # Current month spending
    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    month_tx = [tx for tx in transactions if datetime.fromisoformat(tx["date"]) >= month_start]
    month_total = sum(tx["amount"] for tx in month_tx)
    days_elapsed = now.day
    
    projected_month_total = month_total + (daily_avg * days_left_in_month)
    
    return {
        "has_data": True,
        "daily_avg": int(daily_avg),
        "weekly_avg": int(daily_avg * 7),
        "month_so_far": int(month_total),
        "days_elapsed": days_elapsed,
        "days_left": days_left_in_month,
        "projected_month": int(projected_month_total)
    }


def compare_to_last_period(days: int = 7) -> Dict[str, Any]:
    """Compare current period to previous period."""
    storage = get_storage()
    
    now = datetime.now()
    current_cutoff = now.timestamp() - (days * 86400)
    previous_cutoff = current_cutoff - (days * 86400)
    
    all_tx = storage.get_transactions()
    
    current = [tx for tx in all_tx if tx["timestamp"] >= current_cutoff]
    previous = [tx for tx in all_tx if previous_cutoff <= tx["timestamp"] < current_cutoff]
    
    current_total = sum(tx["amount"] for tx in current)
    previous_total = sum(tx["amount"] for tx in previous)
    
    if previous_total == 0:
        change_pct = 100 if current_total > 0 else 0
    else:
        change_pct = ((current_total - previous_total) / previous_total) * 100
    
    # Compare by category
    current_by_cat = defaultdict(int)
    previous_by_cat = defaultdict(int)
    
    for tx in current:
        current_by_cat[tx["category"]] += tx["amount"]
    for tx in previous:
        previous_by_cat[tx["category"]] += tx["amount"]
    
    category_changes = {}
    all_cats = set(current_by_cat.keys()) | set(previous_by_cat.keys())
    
    for cat in all_cats:
        curr = current_by_cat.get(cat, 0)
        prev = previous_by_cat.get(cat, 0)
        
        if prev == 0:
            pct = 100 if curr > 0 else 0
        else:
            pct = ((curr - prev) / prev) * 100
        
        category_changes[cat] = {
            "current": curr,
            "previous": prev,
            "change_pct": pct,
            "increased": curr > prev
        }
    
    return {
        "period_days": days,
        "current_total": current_total,
        "previous_total": previous_total,
        "change_pct": change_pct,
        "increased": current_total > previous_total,
        "by_category": category_changes
    }


def detect_anomalies(days: int = 30) -> List[Dict[str, Any]]:
    """Detect unusual spending patterns."""
    storage = get_storage()
    transactions = storage.get_transactions(days=days)
    
    if len(transactions) < 5:
        return []
    
    anomalies = []
    
    # Calculate average and std dev
    amounts = [tx["amount"] for tx in transactions]
    avg = sum(amounts) / len(amounts)
    variance = sum((x - avg) ** 2 for x in amounts) / len(amounts)
    std_dev = variance ** 0.5
    
    # Find transactions > 2 std devs above average
    threshold = avg + (2 * std_dev)
    
    for tx in transactions:
        if tx["amount"] > threshold:
            anomalies.append({
                "type": "large_expense",
                "transaction": tx,
                "amount": tx["amount"],
                "threshold": threshold,
                "message": f"Unusually large expense: {tx['amount']:,} on {tx['description']}"
            })
    
    # Detect category spikes
    comparison = compare_to_last_period(days // 2)
    for cat, data in comparison["by_category"].items():
        if data["change_pct"] > 50 and data["current"] > avg * 3:
            anomalies.append({
                "type": "category_spike",
                "category": cat,
                "change_pct": data["change_pct"],
                "current": data["current"],
                "message": f"{cat.capitalize()} spending up {data['change_pct']:.0f}% vs last period"
            })
    
    return anomalies


def get_insights() -> str:
    """Generate comprehensive insights report."""
    storage = get_storage()
    currency = storage.get_currency()
    
    lines = [
        "💡 Smart Insights",
        "━━━━━━━━━━━━━━━━━━━━━"
    ]
    
    # Spending velocity
    velocity = get_spending_velocity()
    if velocity.get("has_data"):
        lines.append("")
        lines.append("📈 **Spending Velocity**")
        lines.append(f"   Daily avg: {velocity['daily_avg']:,} {currency}")
        lines.append(f"   This month so far: {velocity['month_so_far']:,} {currency}")
        lines.append(f"   Projected month total: {velocity['projected_month']:,} {currency}")
    
    # Period comparison
    comparison = compare_to_last_period(7)
    lines.append("")
    lines.append("📊 **This Week vs Last Week**")
    
    if comparison["increased"]:
        emoji = "📈"
        direction = "UP"
    else:
        emoji = "📉"
        direction = "DOWN"
    
    lines.append(f"   {emoji} Spending {direction} {abs(comparison['change_pct']):.0f}%")
    lines.append(f"   This week: {comparison['current_total']:,} {currency}")
    lines.append(f"   Last week: {comparison['previous_total']:,} {currency}")
    
    # Category changes
    significant_changes = [
        (cat, data) for cat, data in comparison["by_category"].items()
        if abs(data["change_pct"]) > 30 and data["current"] > 10000
    ]
    
    if significant_changes:
        lines.append("")
        lines.append("🏷️ **Notable Category Changes**")
        for cat, data in sorted(significant_changes, key=lambda x: abs(x[1]["change_pct"]), reverse=True)[:3]:
            emoji = get_emoji(cat)
            arrow = "↑" if data["increased"] else "↓"
            lines.append(f"   {emoji} {cat}: {arrow} {abs(data['change_pct']):.0f}%")
    
    # Anomalies
    anomalies = detect_anomalies()
    if anomalies:
        lines.append("")
        lines.append("⚠️ **Alerts**")
        for anomaly in anomalies[:3]:
            lines.append(f"   • {anomaly['message']}")
    
    # Recurring expenses due
    try:
        recurring = get_recurring_manager()
        due = recurring.get_due_today()
        if due:
            lines.append("")
            lines.append("🔄 **Due Today**")
            for item in due:
                emoji = get_emoji(item["category"])
                lines.append(f"   {emoji} {item['amount']:,} — {item['description']}")
    except:
        pass
    
    # Goals progress
    try:
        goals_mgr = get_goals_manager()
        goals = goals_mgr.get_goals()
        if goals:
            daily_target = goals_mgr.get_daily_target()
            if daily_target > 0:
                lines.append("")
                lines.append("🎯 **Savings Goals**")
                lines.append(f"   Need to save: {daily_target:,} {currency}/day")
                
                # Show most urgent goal
                for goal in goals[:1]:
                    progress = goals_mgr.get_goal_progress(goal)
                    if progress.get("days_left"):
                        lines.append(f"   Next deadline: {goal['name']} in {progress['days_left']} days")
    except:
        pass
    
    return "\n".join(lines)


def get_daily_summary() -> str:
    """Generate a quick daily summary for notifications."""
    storage = get_storage()
    currency = storage.get_currency()
    
    # Today's spending
    today_tx = storage.get_transactions(days=1)
    today_total = sum(tx["amount"] for tx in today_tx)
    
    # This week
    week_tx = storage.get_transactions(days=7)
    week_total = sum(tx["amount"] for tx in week_tx)
    
    # Velocity
    velocity = get_spending_velocity()
    
    lines = [
        f"💰 Today: {today_total:,} {currency}",
        f"📅 This week: {week_total:,} {currency}",
    ]
    
    if velocity.get("has_data"):
        lines.append(f"📊 Daily avg: {velocity['daily_avg']:,} {currency}")
    
    # Alerts
    anomalies = detect_anomalies(7)
    if anomalies:
        lines.append(f"⚠️ {len(anomalies)} alert(s)")
    
    return "\n".join(lines)


def get_weekly_digest() -> str:
    """Generate a weekly digest for scheduled reports."""
    storage = get_storage()
    currency = storage.get_currency()
    
    comparison = compare_to_last_period(7)
    velocity = get_spending_velocity()
    
    lines = [
        "📊 Weekly Finance Digest",
        "━━━━━━━━━━━━━━━━━━━━━",
        "",
        f"💵 This week: {comparison['current_total']:,} {currency}",
        f"💵 Last week: {comparison['previous_total']:,} {currency}",
    ]
    
    if comparison["increased"]:
        lines.append(f"📈 Up {comparison['change_pct']:.0f}%")
    else:
        lines.append(f"📉 Down {abs(comparison['change_pct']):.0f}%")
    
    # Top categories
    lines.append("")
    lines.append("🏷️ Top Categories:")
    
    sorted_cats = sorted(
        comparison["by_category"].items(),
        key=lambda x: x[1]["current"],
        reverse=True
    )[:5]
    
    for cat, data in sorted_cats:
        emoji = get_emoji(cat)
        lines.append(f"   {emoji} {cat}: {data['current']:,}")
    
    # Projection
    if velocity.get("has_data"):
        lines.append("")
        lines.append(f"📅 Month projection: {velocity['projected_month']:,} {currency}")
    
    return "\n".join(lines)
```

### lib/parser.py

```python
"""
Finance Tracker — Natural Language Parser
Parses expense descriptions from natural language
"""

import re
from typing import Tuple, Optional


def parse_amount(text: str) -> Optional[int]:
    """
    Extract amount from text.
    Handles formats like: 50000, 50k, 50K, 50 000, 50,000
    
    Returns:
        Amount as integer, or None if not found
    """
    # Remove commas and spaces in numbers
    text = re.sub(r'(\d)\s+(\d)', r'\1\2', text)
    text = text.replace(',', '')
    
    # Look for number with optional k/K suffix
    patterns = [
        r'(\d+)\s*[kK]',           # 50k, 50K, 50 k
        r'(\d+(?:\.\d+)?)\s*[kK]', # 50.5k
        r'(\d+)',                   # plain number
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            num = float(match.group(1))
            
            # Check if 'k' suffix (case insensitive)
            full_match = text[match.start():match.end()].lower()
            if 'k' in full_match:
                num *= 1000
            
            return int(num)
    
    return None


def parse_description(text: str, amount: Optional[int] = None) -> str:
    """
    Extract description from text by removing amount and common words.
    
    Returns:
        Cleaned description string
    """
    # Remove the amount part
    text = re.sub(r'\d+\s*[kK]?', '', text)
    
    # Remove common filler words
    fillers = [
        r'\bspent\b', r'\bon\b', r'\bfor\b', r'\bbought\b', 
        r'\bpaid\b', r'\bgot\b', r'\bthe\b', r'\ba\b', r'\ban\b',
        r'\bsome\b', r'\bmy\b', r'\bjust\b', r'\btoday\b'
    ]
    
    for filler in fillers:
        text = re.sub(filler, '', text, flags=re.IGNORECASE)
    
    # Clean up whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Remove leading/trailing punctuation
    text = text.strip('.,!?;:')
    
    return text if text else "expense"


def parse_expense(text: str) -> Tuple[Optional[int], str]:
    """
    Parse a natural language expense statement.
    
    Examples:
        "spent 50k on lunch" -> (50000, "lunch")
        "taxi 15000" -> (15000, "taxi")
        "bought coffee for 5k" -> (5000, "coffee")
        "haircut 30000 sum" -> (30000, "haircut")
    
    Returns:
        Tuple of (amount, description)
    """
    # Get amount first
    amount = parse_amount(text)
    
    # Get description
    description = parse_description(text, amount)
    
    return amount, description


def format_confirmation(amount: int, category: str, description: str, currency: str = "UZS") -> str:
    """Format a confirmation message for an added expense."""
    try:
        from .categories import get_emoji
    except ImportError:
        from categories import get_emoji
    
    emoji = get_emoji(category)
    return f"✅ Logged: {emoji} {amount:,} {currency} — {description} ({category})"


def format_error(error_type: str, hint: str = "") -> str:
    """Format an error message."""
    errors = {
        "no_amount": "❌ Couldn't find an amount. Try: finance add 50000 \"lunch\"",
        "invalid_amount": "❌ Invalid amount. Use a positive number.",
        "no_description": "❌ Missing description. What was this expense for?",
        "parse_failed": "❌ Couldn't parse that. Try: finance add 50000 \"description\"",
    }
    
    msg = errors.get(error_type, f"❌ Error: {error_type}")
    if hint:
        msg += f"\n💡 {hint}"
    
    return msg


# Test
if __name__ == "__main__":
    test_cases = [
        "spent 50k on lunch",
        "taxi 15000",
        "bought coffee for 5k",
        "haircut 30000",
        "50000 groceries",
        "paid 100k for new shoes",
        "netflix subscription 50000",
        "30 000 for dinner",
    ]
    
    print("Testing parser:\n")
    for text in test_cases:
        amount, desc = parse_expense(text)
        print(f"  '{text}'")
        print(f"    -> Amount: {amount:,}, Description: '{desc}'")
        print()
```

### lib/portfolio.py

```python
"""
Finance Tracker — Portfolio & Net Worth
Track assets, income, and overall financial position
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Any


class Portfolio:
    """Track assets, income, and net worth."""
    
    ASSET_TYPES = {
        "cash": {"emoji": "💵", "name": "Cash & Bank"},
        "stocks": {"emoji": "📈", "name": "Stocks"},
        "crypto": {"emoji": "🪙", "name": "Cryptocurrency"},
        "realestate": {"emoji": "🏠", "name": "Real Estate"},
        "savings": {"emoji": "🏦", "name": "Savings"},
        "investments": {"emoji": "💼", "name": "Investments"},
        "other": {"emoji": "📦", "name": "Other Assets"}
    }
    
    INCOME_TYPES = {
        "salary": {"emoji": "💼", "name": "Salary"},
        "freelance": {"emoji": "💻", "name": "Freelance"},
        "business": {"emoji": "🏪", "name": "Business"},
        "investment": {"emoji": "📈", "name": "Investment Returns"},
        "gift": {"emoji": "🎁", "name": "Gifts"},
        "other": {"emoji": "💰", "name": "Other Income"}
    }
    
    def __init__(self, data_dir: Optional[Path] = None):
        if data_dir is None:
            data_dir = Path.home() / ".finance-tracker"
        
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        self.portfolio_file = self.data_dir / "portfolio.json"
        self.income_file = self.data_dir / "income.json"
        
        self._init_files()
    
    def _init_files(self):
        if not self.portfolio_file.exists():
            self._save_portfolio({
                "currency": "UZS",
                "assets": [],
                "updated_at": datetime.now().isoformat()
            })
        
        if not self.income_file.exists():
            self._save_income({
                "currency": "UZS",
                "income": [],
                "created_at": datetime.now().isoformat()
            })
    
    def _load_portfolio(self) -> Dict[str, Any]:
        try:
            with open(self.portfolio_file) as f:
                return json.load(f)
        except:
            return {"currency": "UZS", "assets": []}
    
    def _save_portfolio(self, data: Dict[str, Any]):
        data["updated_at"] = datetime.now().isoformat()
        with open(self.portfolio_file, 'w') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def _load_income(self) -> Dict[str, Any]:
        try:
            with open(self.income_file) as f:
                return json.load(f)
        except:
            return {"currency": "UZS", "income": []}
    
    def _save_income(self, data: Dict[str, Any]):
        with open(self.income_file, 'w') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    # ===== ASSETS =====
    
    def add_asset(self, name: str, value: int, asset_type: str = "other") -> Dict[str, Any]:
        """Add or update an asset."""
        data = self._load_portfolio()
        
        # Check if asset exists
        existing = next((a for a in data["assets"] if a["name"].lower() == name.lower()), None)
        
        if existing:
            existing["value"] = value
            existing["updated_at"] = datetime.now().isoformat()
            asset = existing
        else:
            asset = {
                "id": len(data["assets"]) + 1,
                "name": name,
                "value": value,
                "type": asset_type,
                "created_at": datetime.now().isoformat(),
                "updated_at": datetime.now().isoformat()
            }
            data["assets"].append(asset)
        
        self._save_portfolio(data)
        return asset
    
    def remove_asset(self, name: str) -> bool:
        """Remove an asset."""
        data = self._load_portfolio()
        original_len = len(data["assets"])
        data["assets"] = [a for a in data["assets"] if a["name"].lower() != name.lower()]
        
        if len(data["assets"]) < original_len:
            self._save_portfolio(data)
            return True
        return False
    
    def get_assets(self) -> List[Dict[str, Any]]:
        """Get all assets."""
        data = self._load_portfolio()
        return data["assets"]
    
    def get_net_worth(self) -> int:
        """Calculate total net worth."""
        assets = self.get_assets()
        return sum(a["value"] for a in assets)
    
    def get_portfolio_report(self) -> str:
        """Generate portfolio report."""
        assets = self.get_assets()
        data = self._load_portfolio()
        currency = data.get("currency", "UZS")
        
        if not assets:
            return "📊 Portfolio\n━━━━━━━━━━━━━━━━━━━━━\n\n📭 No assets tracked yet.\n\nAdd one: finance asset add \"Bank Account\" 5000000 cash"
        
        total = self.get_net_worth()
        
        lines = [
            "📊 Portfolio & Net Worth",
            "━━━━━━━━━━━━━━━━━━━━━",
            f"💎 Net Worth: {total:,} {currency}",
            ""
        ]
        
        # Group by type
        by_type = {}
        for asset in assets:
            t = asset.get("type", "other")
            if t not in by_type:
                by_type[t] = []
            by_type[t].append(asset)
        
        for asset_type, items in by_type.items():
            type_info = self.ASSET_TYPES.get(asset_type, self.ASSET_TYPES["other"])
            type_total = sum(a["value"] for a in items)
            pct = (type_total / total * 100) if total > 0 else 0
            
            lines.append(f"{type_info['emoji']} {type_info['name']}: {type_total:,} {currency} ({pct:.1f}%)")
            for item in items:
                lines.append(f"   • {item['name']}: {item['value']:,}")
        
        return "\n".join(lines)
    
    # ===== INCOME =====
    
    def add_income(self, amount: int, description: str, income_type: str = "other") -> Dict[str, Any]:
        """Log income."""
        data = self._load_income()
        
        income = {
            "id": len(data["income"]) + 1,
            "amount": amount,
            "description": description,
            "type": income_type,
            "date": datetime.now().isoformat(),
            "timestamp": int(datetime.now().timestamp())
        }
        
        data["income"].append(income)
        self._save_income(data)
        return income
    
    def get_income(self, days: Optional[int] = None) -> List[Dict[str, Any]]:
        """Get income entries."""
        data = self._load_income()
        income = data["income"]
        
        if days is not None:
            cutoff = datetime.now().timestamp() - (days * 86400)
            income = [i for i in income if i["timestamp"] >= cutoff]
        
        return sorted(income, key=lambda x: x["timestamp"], reverse=True)
    
    def get_income_report(self, days: int = 30) -> str:
        """Generate income report."""
        income = self.get_income(days=days)
        data = self._load_income()
        currency = data.get("currency", "UZS")
        
        if not income:
            return f"📈 Income (last {days} days)\n━━━━━━━━━━━━━━━━━━━━━\n\n📭 No income recorded.\n\nAdd: finance income 5000000 \"salary\""
        
        total = sum(i["amount"] for i in income)
        
        lines = [
            f"📈 Income (last {days} days)",
            "━━━━━━━━━━━━━━━━━━━━━",
            f"💵 Total: {total:,} {currency}",
            ""
        ]
        
        # Group by type
        by_type = {}
        for entry in income:
            t = entry.get("type", "other")
            if t not in by_type:
                by_type[t] = {"amount": 0, "count": 0}
            by_type[t]["amount"] += entry["amount"]
            by_type[t]["count"] += 1
        
        for income_type, data in sorted(by_type.items(), key=lambda x: x[1]["amount"], reverse=True):
            type_info = self.INCOME_TYPES.get(income_type, self.INCOME_TYPES["other"])
            pct = (data["amount"] / total * 100) if total > 0 else 0
            lines.append(f"{type_info['emoji']} {type_info['name']}: {data['amount']:,} {currency} ({pct:.1f}%)")
        
        lines.append(f"\n📝 {len(income)} entries")
        
        return "\n".join(lines)


# Global instance
_portfolio: Optional[Portfolio] = None

def get_portfolio(data_dir: Optional[Path] = None) -> Portfolio:
    global _portfolio
    if _portfolio is None:
        _portfolio = Portfolio(data_dir)
    return _portfolio
```

### lib/recurring.py

```python
"""
Finance Tracker — Recurring Expenses
Track subscriptions and bills that repeat
"""

import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, List, Dict, Any

try:
    from .storage import get_storage
    from .categories import get_emoji, detect_category
except ImportError:
    from storage import get_storage
    from categories import get_emoji, detect_category


class RecurringManager:
    """Manage recurring expenses like subscriptions and bills."""
    
    FREQUENCIES = {
        "daily": 1,
        "weekly": 7,
        "biweekly": 14,
        "monthly": 30,
        "quarterly": 90,
        "yearly": 365
    }
    
    def __init__(self, data_dir: Optional[Path] = None):
        if data_dir is None:
            data_dir = Path.home() / ".finance-tracker"
        
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        self.recurring_file = self.data_dir / "recurring.json"
        self._init_file()
    
    def _init_file(self):
        if not self.recurring_file.exists():
            self._save({
                "recurring": [],
                "created_at": datetime.now().isoformat()
            })
    
    def _load(self) -> Dict[str, Any]:
        try:
            with open(self.recurring_file) as f:
                return json.load(f)
        except:
            return {"recurring": []}
    
    def _save(self, data: Dict[str, Any]):
        with open(self.recurring_file, 'w') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def add_recurring(
        self,
        amount: int,
        description: str,
        frequency: str = "monthly",
        day: Optional[int] = None,
        category: Optional[str] = None,
        start_date: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Add a recurring expense.
        
        Args:
            amount: Amount in currency units
            description: Description of the expense
            frequency: daily, weekly, biweekly, monthly, quarterly, yearly
            day: Day of month (1-31) for monthly, or day of week (0-6) for weekly
            category: Category (auto-detected if not provided)
            start_date: When this subscription started (ISO format)
        """
        data = self._load()
        
        if category is None:
            category = detect_category(description)
        
        if day is None:
            day = datetime.now().day if frequency == "monthly" else datetime.now().weekday()
        
        recurring = {
            "id": len(data["recurring"]) + 1,
            "amount": amount,
            "description": description,
            "category": category,
            "frequency": frequency,
            "day": day,
            "start_date": start_date or datetime.now().isoformat(),
            "last_logged": None,
            "next_due": self._calculate_next_due(frequency, day),
            "active": True,
            "created_at": datetime.now().isoformat()
        }
        
        data["recurring"].append(recurring)
        self._save(data)
        return recurring
    
    def _calculate_next_due(self, frequency: str, day: int) -> str:
        """Calculate the next due date."""
        now = datetime.now()
        
        if frequency == "daily":
            next_due = now + timedelta(days=1)
        elif frequency == "weekly":
            days_ahead = day - now.weekday()
            if days_ahead <= 0:
                days_ahead += 7
            next_due = now + timedelta(days=days_ahead)
        elif frequency == "biweekly":
            days_ahead = day - now.weekday()
            if days_ahead <= 0:
                days_ahead += 14
            next_due = now + timedelta(days=days_ahead)
        elif frequency == "monthly":
            if now.day >= day:
                # Next month
                if now.month == 12:
                    next_due = now.replace(year=now.year + 1, month=1, day=min(day, 28))
                else:
                    next_due = now.replace(month=now.month + 1, day=min(day, 28))
            else:
                next_due = now.replace(day=min(day, 28))
        elif frequency == "quarterly":
            next_due = now + timedelta(days=90)
        elif frequency == "yearly":
            next_due = now.replace(year=now.year + 1)
        else:
            next_due = now + timedelta(days=30)
        
        return next_due.isoformat()
    
    def remove_recurring(self, id_or_name: str) -> bool:
        """Remove or deactivate a recurring expense."""
        data = self._load()
        
        for item in data["recurring"]:
            if str(item["id"]) == str(id_or_name) or item["description"].lower() == id_or_name.lower():
                item["active"] = False
                self._save(data)
                return True
        
        return False
    
    def get_recurring(self, active_only: bool = True) -> List[Dict[str, Any]]:
        """Get all recurring expenses."""
        data = self._load()
        items = data["recurring"]
        
        if active_only:
            items = [r for r in items if r.get("active", True)]
        
        return sorted(items, key=lambda x: x.get("next_due", ""))
    
    def get_due_today(self) -> List[Dict[str, Any]]:
        """Get recurring expenses due today."""
        today = datetime.now().date()
        due = []
        
        for item in self.get_recurring():
            next_due = datetime.fromisoformat(item["next_due"]).date()
            if next_due <= today:
                # Check if already logged today
                if item["last_logged"]:
                    last_logged = datetime.fromisoformat(item["last_logged"]).date()
                    if last_logged == today:
                        continue
                due.append(item)
        
        return due
    
    def log_recurring(self, recurring_id: int) -> Dict[str, Any]:
        """Log a recurring expense as a transaction."""
        data = self._load()
        storage = get_storage()
        
        for item in data["recurring"]:
            if item["id"] == recurring_id:
                # Add to transactions
                tx = storage.add_transaction(
                    item["amount"],
                    f"[Recurring] {item['description']}",
                    item["category"]
                )
                
                # Update recurring record
                item["last_logged"] = datetime.now().isoformat()
                item["next_due"] = self._calculate_next_due(item["frequency"], item["day"])
                self._save(data)
                
                return tx
        
        return None
    
    def process_due(self) -> List[Dict[str, Any]]:
        """Process all due recurring expenses. Returns list of logged transactions."""
        due = self.get_due_today()
        logged = []
        
        for item in due:
            tx = self.log_recurring(item["id"])
            if tx:
                logged.append(tx)
        
        return logged
    
    def get_monthly_total(self) -> int:
        """Calculate total monthly cost of all recurring expenses."""
        total = 0
        
        for item in self.get_recurring():
            freq = item["frequency"]
            amount = item["amount"]
            
            if freq == "daily":
                total += amount * 30
            elif freq == "weekly":
                total += amount * 4
            elif freq == "biweekly":
                total += amount * 2
            elif freq == "monthly":
                total += amount
            elif freq == "quarterly":
                total += amount // 3
            elif freq == "yearly":
                total += amount // 12
        
        return total
    
    def get_report(self) -> str:
        """Generate a report of recurring expenses."""
        items = self.get_recurring()
        
        if not items:
            return "🔄 Recurring Expenses\n━━━━━━━━━━━━━━━━━━━━━\n\n📭 No recurring expenses set up.\n\nAdd one: finance recurring add 110k \"mobile\" monthly"
        
        monthly_total = self.get_monthly_total()
        
        lines = [
            "🔄 Recurring Expenses",
            "━━━━━━━━━━━━━━━━━━━━━",
            f"💰 Monthly Total: {monthly_total:,} UZS",
            ""
        ]
        
        # Group by frequency
        by_freq = {}
        for item in items:
            freq = item["frequency"]
            if freq not in by_freq:
                by_freq[freq] = []
            by_freq[freq].append(item)
        
        freq_order = ["daily", "weekly", "biweekly", "monthly", "quarterly", "yearly"]
        
        for freq in freq_order:
            if freq not in by_freq:
                continue
            
            lines.append(f"📅 {freq.capitalize()}:")
            for item in by_freq[freq]:
                emoji = get_emoji(item["category"])
                next_due = datetime.fromisoformat(item["next_due"]).strftime("%m/%d")
                lines.append(f"   {emoji} {item['amount']:,} — {item['description']} (next: {next_due})")
            lines.append("")
        
        # Due today
        due = self.get_due_today()
        if due:
            lines.append("⚠️ DUE TODAY:")
            for item in due:
                emoji = get_emoji(item["category"])
                lines.append(f"   {emoji} {item['amount']:,} — {item['description']}")
        
        return "\n".join(lines)


# Global instance
_recurring: Optional[RecurringManager] = None

def get_recurring_manager(data_dir: Optional[Path] = None) -> RecurringManager:
    global _recurring
    if _recurring is None:
        _recurring = RecurringManager(data_dir)
    return _recurring
```

### lib/reports.py

```python
"""
Finance Tracker — Report Generation
Creates beautiful, readable spending reports
"""

from datetime import datetime, timedelta
from typing import Optional

try:
    from .storage import FinanceStorage, get_storage
    from .categories import get_emoji, get_name
except ImportError:
    from storage import FinanceStorage, get_storage
    from categories import get_emoji, get_name


def generate_report(
    period: str = "month",
    storage: Optional[FinanceStorage] = None
) -> str:
    """
    Generate a spending report for the given period.
    
    Args:
        period: 'today', 'week', 'month', 'year', or 'all'
        storage: Optional storage instance
    
    Returns:
        Formatted report string
    """
    if storage is None:
        storage = get_storage()
    
    # Determine days to look back
    days_map = {
        "today": 1,
        "day": 1,
        "week": 7,
        "month": 30,
        "year": 365,
        "all": None
    }
    
    days = days_map.get(period.lower(), 30)
    
    # Get period title
    now = datetime.now()
    if period == "today" or period == "day":
        title = f"📊 Today's Spending ({now.strftime('%b %d, %Y')})"
    elif period == "week":
        title = f"📊 This Week's Spending"
    elif period == "month":
        title = f"📊 This Month's Spending"
    elif period == "year":
        title = f"📊 This Year's Spending"
    else:
        title = f"📊 All-Time Spending"
    
    # Get stats
    stats = storage.get_stats(days=days)
    currency = storage.get_currency()
    
    if stats["count"] == 0:
        return f"{title}\n━━━━━━━━━━━━━━━━━━━━━\n\n📭 No transactions found for this period."
    
    # Build report
    lines = [
        title,
        "━━━━━━━━━━━━━━━━━━━━━",
        f"💵 Total: {stats['total']:,} {currency}",
        ""
    ]
    
    # Category breakdown
    for category, data in stats["by_category"].items():
        emoji = get_emoji(category)
        amount = data["amount"]
        count = data["count"]
        pct = (amount / stats["total"]) * 100
        
        lines.append(f"{emoji} {category.capitalize()}: {amount:,} {currency} ({pct:.1f}%)")
    
    lines.append("")
    lines.append(f"📝 {stats['count']} transactions")
    lines.append(f"📈 Average: {stats['average']:,} {currency}")
    
    return "\n".join(lines)


def list_recent(
    n: int = 5,
    storage: Optional[FinanceStorage] = None
) -> str:
    """
    List recent transactions.
    
    Args:
        n: Number of transactions to show
        storage: Optional storage instance
    
    Returns:
        Formatted list string
    """
    if storage is None:
        storage = get_storage()
    
    transactions = storage.get_transactions(limit=n)
    currency = storage.get_currency()
    
    if not transactions:
        return "📭 No transactions yet.\n\nAdd one: finance add 50000 \"coffee\""
    
    lines = [f"📝 Recent Transactions (last {len(transactions)}):", ""]
    
    for tx in transactions:
        emoji = get_emoji(tx["category"])
        date = datetime.fromisoformat(tx["date"]).strftime("%m/%d %H:%M")
        amount = f"{tx['amount']:,}"
        
        lines.append(f"  {date}  {emoji} {amount} {currency} — {tx['description']}")
    
    return "\n".join(lines)


def search_transactions(
    query: str,
    storage: Optional[FinanceStorage] = None
) -> str:
    """
    Search transactions and return formatted results.
    
    Args:
        query: Search query
        storage: Optional storage instance
    
    Returns:
        Formatted search results
    """
    if storage is None:
        storage = get_storage()
    
    results = storage.search(query)
    currency = storage.get_currency()
    
    if not results:
        return f"🔍 No transactions found matching '{query}'"
    
    total = sum(tx["amount"] for tx in results)
    
    lines = [
        f"🔍 Search: '{query}'",
        f"Found {len(results)} transactions (total: {total:,} {currency})",
        ""
    ]
    
    for tx in results[:10]:  # Limit to 10 results
        emoji = get_emoji(tx["category"])
        date = datetime.fromisoformat(tx["date"]).strftime("%m/%d")
        
        lines.append(f"  {date}  {emoji} {tx['amount']:,} — {tx['description']}")
    
    if len(results) > 10:
        lines.append(f"\n  ... and {len(results) - 10} more")
    
    return "\n".join(lines)
```

### lib/storage.py

```python
"""
Finance Tracker — Storage Module
Handles JSON and Markdown storage with automatic sync
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Any

try:
    from .categories import get_emoji, detect_category
except ImportError:
    from categories import get_emoji, detect_category


class FinanceStorage:
    """Handles all storage operations for the finance tracker."""
    
    VERSION = "1.0"
    
    def __init__(self, data_dir: Optional[Path] = None):
        """Initialize storage with data directory."""
        if data_dir is None:
            data_dir = Path.home() / ".finance-tracker"
        
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        self.json_file = self.data_dir / "transactions.json"
        self.md_file = self.data_dir / "FINANCE_LOG.md"
        
        self._init_files()
    
    def _init_files(self):
        """Initialize data files if they don't exist."""
        if not self.json_file.exists():
            self._save_json({
                "version": self.VERSION,
                "currency": "UZS",
                "created_at": datetime.now().isoformat(),
                "transactions": []
            })
        
        if not self.md_file.exists():
            self._init_markdown()
    
    def _init_markdown(self):
        """Create initial markdown file."""
        content = f"""# 💰 Finance Log

**Currency:** UZS  
**Started:** {datetime.now().strftime("%Y-%m-%d")}

---

## Transactions

| Date | Category | Amount | Description |
|------|----------|--------|-------------|
<!-- TRANSACTIONS -->

---

*Auto-generated by Finance Tracker*
"""
        self.md_file.write_text(content)
    
    def _load_json(self) -> Dict[str, Any]:
        """Load data from JSON file."""
        try:
            with open(self.json_file) as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {"version": self.VERSION, "currency": "UZS", "transactions": []}
    
    def _save_json(self, data: Dict[str, Any]):
        """Save data to JSON file."""
        with open(self.json_file, 'w') as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)
    
    def _append_markdown(self, tx: Dict[str, Any]):
        """Add transaction to markdown file."""
        content = self.md_file.read_text()
        
        date_str = datetime.fromisoformat(tx["date"]).strftime("%Y-%m-%d %H:%M")
        emoji = get_emoji(tx["category"])
        amount_str = f"{tx['amount']:,}"
        
        new_row = f"| {date_str} | {emoji} {tx['category']} | {amount_str} | {tx['description']} |\n"
        
        # Insert after marker
        marker = "<!-- TRANSACTIONS -->"
        if marker in content:
            content = content.replace(marker, new_row + marker)
        else:
            # Fallback: append to file
            content += f"\n{new_row}"
        
        self.md_file.write_text(content)
    
    def add_transaction(
        self,
        amount: int,
        description: str,
        category: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Add a new transaction.
        Returns the created transaction.
        """
        data = self._load_json()
        
        # Auto-detect category if not provided
        if category is None or category == "auto":
            category = detect_category(description)
        
        tx = {
            "id": len(data["transactions"]) + 1,
            "amount": amount,
            "category": category,
            "description": description,
            "date": datetime.now().isoformat(),
            "timestamp": int(datetime.now().timestamp())
        }
        
        data["transactions"].append(tx)
        self._save_json(data)
        self._append_markdown(tx)
        
        return tx
    
    def get_transactions(
        self,
        limit: Optional[int] = None,
        category: Optional[str] = None,
        days: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """Get transactions with optional filters."""
        data = self._load_json()
        transactions = data["transactions"]
        
        # Filter by days
        if days is not None:
            cutoff = datetime.now().timestamp() - (days * 86400)
            transactions = [tx for tx in transactions if tx["timestamp"] >= cutoff]
        
        # Filter by category
        if category is not None:
            transactions = [tx for tx in transactions if tx["category"] == category]
        
        # Sort by most recent
        transactions = sorted(transactions, key=lambda x: x["timestamp"], reverse=True)
        
        # Limit
        if limit is not None:
            transactions = transactions[:limit]
        
        return transactions
    
    def search(self, query: str) -> List[Dict[str, Any]]:
        """Search transactions by description."""
        data = self._load_json()
        query_lower = query.lower()
        
        results = [
            tx for tx in data["transactions"]
            if query_lower in tx["description"].lower()
        ]
        
        return sorted(results, key=lambda x: x["timestamp"], reverse=True)
    
    def get_currency(self) -> str:
        """Get the configured currency."""
        data = self._load_json()
        return data.get("currency", "UZS")
    
    def set_currency(self, currency: str):
        """Set the currency."""
        data = self._load_json()
        data["currency"] = currency.upper()
        self._save_json(data)
    
    def export_csv(self) -> str:
        """Export all transactions as CSV."""
        data = self._load_json()
        
        lines = ["date,category,amount,description"]
        for tx in data["transactions"]:
            date = datetime.fromisoformat(tx["date"]).strftime("%Y-%m-%d %H:%M")
            lines.append(f'{date},{tx["category"]},{tx["amount"]},"{tx["description"]}"')
        
        return "\n".join(lines)
    
    def undo_last(self) -> Optional[Dict[str, Any]]:
        """Remove the last transaction. Returns the removed transaction or None."""
        data = self._load_json()
        
        if not data["transactions"]:
            return None
        
        # Remove last transaction
        removed = data["transactions"].pop()
        self._save_json(data)
        
        # Also update markdown (remove last entry)
        self._remove_from_markdown(removed)
        
        return removed
    
    def _remove_from_markdown(self, tx: Dict[str, Any]):
        """Remove a transaction from the markdown file."""
        if not self.md_file.exists():
            return
        
        content = self.md_file.read_text()
        
        # Find and remove the line containing this transaction
        date_str = datetime.fromisoformat(tx["date"]).strftime("%Y-%m-%d %H:%M")
        lines = content.split("\n")
        new_lines = [line for line in lines if date_str not in line or tx["description"] not in line]
        
        self.md_file.write_text("\n".join(new_lines))
    
    def edit_transaction(
        self,
        tx_id: int,
        amount: Optional[int] = None,
        description: Optional[str] = None,
        category: Optional[str] = None
    ) -> Optional[Dict[str, Any]]:
        """Edit an existing transaction. Returns updated transaction or None."""
        data = self._load_json()
        
        for tx in data["transactions"]:
            if tx["id"] == tx_id:
                old_tx = tx.copy()
                
                if amount is not None:
                    tx["amount"] = amount
                if description is not None:
                    tx["description"] = description
                    # Re-detect category if description changed and no category specified
                    if category is None:
                        from categories import detect_category
                        tx["category"] = detect_category(description)
                if category is not None:
                    tx["category"] = category
                
                tx["updated_at"] = datetime.now().isoformat()
                
                self._save_json(data)
                
                # Update markdown
                self._remove_from_markdown(old_tx)
                self._append_markdown(tx)
                
                return tx
        
        return None
    
    def delete_transaction(self, tx_id: int) -> bool:
        """Delete a specific transaction by ID."""
        data = self._load_json()
        original_len = len(data["transactions"])
        
        removed = None
        new_transactions = []
        for tx in data["transactions"]:
            if tx["id"] == tx_id:
                removed = tx
            else:
                new_transactions.append(tx)
        
        if removed:
            data["transactions"] = new_transactions
            self._save_json(data)
            self._remove_from_markdown(removed)
            return True
        
        return False
    
    def get_stats(self, days: Optional[int] = None) -> Dict[str, Any]:
        """Get spending statistics."""
        transactions = self.get_transactions(days=days)
        
        if not transactions:
            return {
                "total": 0,
                "count": 0,
                "by_category": {},
                "average": 0
            }
        
        total = sum(tx["amount"] for tx in transactions)
        
        by_category = {}
        for tx in transactions:
            cat = tx["category"]
            if cat not in by_category:
                by_category[cat] = {"amount": 0, "count": 0}
            by_category[cat]["amount"] += tx["amount"]
            by_category[cat]["count"] += 1
        
        # Sort by amount
        by_category = dict(sorted(
            by_category.items(),
            key=lambda x: x[1]["amount"],
            reverse=True
        ))
        
        return {
            "total": total,
            "count": len(transactions),
            "by_category": by_category,
            "average": total // len(transactions) if transactions else 0
        }


# Global instance for convenience
_storage: Optional[FinanceStorage] = None


def get_storage(data_dir: Optional[Path] = None) -> FinanceStorage:
    """Get or create the global storage instance."""
    global _storage
    if _storage is None:
        _storage = FinanceStorage(data_dir)
    return _storage
```

### lib/trends.py

```python
"""
Finance Tracker — Trend Analysis
Find patterns in spending and income over time
"""

from datetime import datetime, timedelta
from collections import defaultdict
from typing import Optional, List, Dict, Any, Tuple

try:
    from .storage import get_storage
    from .categories import get_emoji
except ImportError:
    from storage import get_storage
    from categories import get_emoji


def analyze_trends(days: int = 90) -> str:
    """
    Analyze spending trends over the given period.
    Returns insights about patterns.
    """
    storage = get_storage()
    transactions = storage.get_transactions(days=days)
    currency = storage.get_currency()
    
    if len(transactions) < 5:
        return "📊 Need more data for trend analysis.\n\nKeep tracking expenses for a few weeks!"
    
    lines = [
        f"📊 Spending Trends (last {days} days)",
        "━━━━━━━━━━━━━━━━━━━━━",
        ""
    ]
    
    # === DAILY AVERAGES ===
    total = sum(tx["amount"] for tx in transactions)
    daily_avg = total // days
    lines.append(f"📅 Daily Average: {daily_avg:,} {currency}")
    lines.append(f"📅 Weekly Average: {daily_avg * 7:,} {currency}")
    lines.append(f"📅 Monthly Average: {daily_avg * 30:,} {currency}")
    lines.append("")
    
    # === DAY OF WEEK PATTERNS ===
    by_weekday = defaultdict(list)
    for tx in transactions:
        dt = datetime.fromisoformat(tx["date"])
        weekday = dt.strftime("%A")
        by_weekday[weekday].append(tx["amount"])
    
    weekday_avgs = {}
    for day, amounts in by_weekday.items():
        weekday_avgs[day] = sum(amounts) // len(amounts) if amounts else 0
    
    if weekday_avgs:
        max_day = max(weekday_avgs, key=weekday_avgs.get)
        min_day = min(weekday_avgs, key=weekday_avgs.get)
        
        lines.append("📆 Day of Week Patterns:")
        lines.append(f"   📈 Highest spending: {max_day} ({weekday_avgs[max_day]:,} avg)")
        lines.append(f"   📉 Lowest spending: {min_day} ({weekday_avgs[min_day]:,} avg)")
        lines.append("")
    
    # === CATEGORY TRENDS ===
    by_category = defaultdict(lambda: {"total": 0, "count": 0})
    for tx in transactions:
        cat = tx["category"]
        by_category[cat]["total"] += tx["amount"]
        by_category[cat]["count"] += 1
    
    sorted_cats = sorted(by_category.items(), key=lambda x: x[1]["total"], reverse=True)
    
    lines.append("🏷️ Top Categories:")
    for cat, data in sorted_cats[:5]:
        emoji = get_emoji(cat)
        pct = (data["total"] / total * 100) if total > 0 else 0
        lines.append(f"   {emoji} {cat}: {data['total']:,} {currency} ({pct:.1f}%)")
    lines.append("")
    
    # === LARGEST EXPENSES ===
    sorted_tx = sorted(transactions, key=lambda x: x["amount"], reverse=True)[:3]
    
    lines.append("💸 Biggest Expenses:")
    for tx in sorted_tx:
        emoji = get_emoji(tx["category"])
        date = datetime.fromisoformat(tx["date"]).strftime("%m/%d")
        lines.append(f"   {date} {emoji} {tx['amount']:,} — {tx['description']}")
    
    # === INSIGHTS ===
    lines.append("")
    lines.append("💡 Insights:")
    
    # Find if any category is growing
    if len(sorted_cats) > 0:
        top_cat = sorted_cats[0][0]
        top_pct = (sorted_cats[0][1]["total"] / total * 100) if total > 0 else 0
        
        if top_pct > 40:
            lines.append(f"   ⚠️ {get_emoji(top_cat)} {top_cat.capitalize()} is {top_pct:.0f}% of spending")
        
        if daily_avg > 100000:  # Arbitrary threshold
            lines.append(f"   📈 High daily spending: {daily_avg:,} {currency}/day")
    
    return "\n".join(lines)


def compare_periods(period1_days: int = 30, period2_days: int = 30) -> str:
    """
    Compare spending between two periods.
    Period 1 is the recent period, Period 2 is before that.
    """
    storage = get_storage()
    currency = storage.get_currency()
    
    now = datetime.now()
    
    # Get transactions for both periods
    all_tx = storage.get_transactions()
    
    cutoff1 = now.timestamp() - (period1_days * 86400)
    cutoff2 = cutoff1 - (period2_days * 86400)
    
    period1_tx = [tx for tx in all_tx if tx["timestamp"] >= cutoff1]
    period2_tx = [tx for tx in all_tx if cutoff2 <= tx["timestamp"] < cutoff1]
    
    total1 = sum(tx["amount"] for tx in period1_tx)
    total2 = sum(tx["amount"] for tx in period2_tx)
    
    if total2 == 0:
        change = 100 if total1 > 0 else 0
    else:
        change = ((total1 - total2) / total2) * 100
    
    lines = [
        "📊 Period Comparison",
        "━━━━━━━━━━━━━━━━━━━━━",
        f"📅 This period ({period1_days} days): {total1:,} {currency}",
        f"📅 Last period ({period2_days} days): {total2:,} {currency}",
        ""
    ]
    
    if change > 0:
        lines.append(f"📈 Spending UP {change:.1f}%")
    elif change < 0:
        lines.append(f"📉 Spending DOWN {abs(change):.1f}%")
    else:
        lines.append("➡️ Spending unchanged")
    
    return "\n".join(lines)


def get_budget_status(daily_budget: int) -> str:
    """
    Check spending against a daily budget.
    """
    storage = get_storage()
    currency = storage.get_currency()
    
    # Get today's spending
    today_tx = storage.get_transactions(days=1)
    today_total = sum(tx["amount"] for tx in today_tx)
    
    # Get this week's spending
    week_tx = storage.get_transactions(days=7)
    week_total = sum(tx["amount"] for tx in week_tx)
    week_budget = daily_budget * 7
    
    lines = [
        "💰 Budget Status",
        "━━━━━━━━━━━━━━━━━━━━━",
        f"📅 Daily Budget: {daily_budget:,} {currency}",
        ""
    ]
    
    # Today
    today_pct = (today_total / daily_budget * 100) if daily_budget > 0 else 0
    remaining = daily_budget - today_total
    
    if today_pct <= 50:
        status = "✅"
    elif today_pct <= 100:
        status = "⚠️"
    else:
        status = "🚨"
    
    lines.append(f"{status} Today: {today_total:,} / {daily_budget:,} ({today_pct:.0f}%)")
    
    if remaining > 0:
        lines.append(f"   💵 Remaining: {remaining:,}")
    else:
        lines.append(f"   🚨 Over budget by: {abs(remaining):,}")
    
    lines.append("")
    
    # Week
    week_pct = (week_total / week_budget * 100) if week_budget > 0 else 0
    week_remaining = week_budget - week_total
    
    if week_pct <= 70:
        status = "✅"
    elif week_pct <= 100:
        status = "⚠️"
    else:
        status = "🚨"
    
    lines.append(f"{status} This Week: {week_total:,} / {week_budget:,} ({week_pct:.0f}%)")
    
    return "\n".join(lines)
```

### package.json

```json
{
  "name": "finance-tracker",
  "version": "1.0.0",
  "description": "Track personal expenses with natural language. Simple, accurate, works with any model.",
  "author": "Salen",
  "license": "MIT",
  "homepage": "https://github.com/clawdbot/finance-tracker",
  "repository": {
    "type": "git",
    "url": "https://github.com/clawdbot/finance-tracker"
  },
  "keywords": [
    "finance",
    "expense",
    "tracker",
    "budget",
    "money",
    "spending",
    "personal-finance",
    "clawdbot",
    "agent"
  ],
  "clawdhub": {
    "category": "productivity",
    "emoji": "💰",
    "commands": ["finance"],
    "dataDir": "~/.finance-tracker",
    "requirements": {
      "python": ">=3.8"
    }
  },
  "bin": {
    "finance": "./bin/finance"
  },
  "files": [
    "bin/",
    "lib/",
    "SKILL.md",
    "README.md"
  ]
}
```

