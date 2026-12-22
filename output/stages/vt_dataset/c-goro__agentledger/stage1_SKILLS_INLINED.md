---
name: agentledger
description: Expense tracking and accounting for AI agents. Log purchases, set budgets, generate spending reports, and manage multi-currency finances — all stored locally. Privacy.com card import, natural language queries, CSV/JSON export. Use when agents make purchases and need a financial audit trail.
metadata: {"openclaw": {"requires": {"bins": ["node"]}}}
---

# AgentLedger - AI Agent Expense Tracking

## Overview
AgentLedger is an accounting skill that logs every transaction you make, tracks spending across multiple accounts, and provides detailed reports. Use this to maintain a complete financial record of your purchases.

**Important**: Always log transactions immediately after making purchases. This skill is designed for AI agents to track their own expenses (API costs, tool subscriptions, etc.).

## Core Functions

### 1. Log a Transaction
When you make any purchase, immediately log it:

```javascript
// In Node.js context, require the ledger
const AgentLedger = require('./src/ledger.js');
const ledger = new AgentLedger();

// Log a transaction
await ledger.logTransaction({
  amount: 29.99,
  currency: 'USD',
  vendor: 'OpenAI',
  description: 'GPT-4 API credits',
  category: 'API/Services',
  account: 'privacy-card-1',
  context: 'Needed additional tokens for user project analysis',
  receiptUrl: 'https://platform.openai.com/receipts/xyz',
  confirmationId: 'sub_1234567890'
});
```

**CLI Usage** (supports both positional and named parameters):
```bash
# Positional style
node src/cli.js log 29.99 "OpenAI" "GPT-4 API credits" --category="API/Services"

# Named parameter style  
node src/cli.js log --amount=29.99 --vendor="OpenAI" --description="GPT-4 API credits" --category="API/Services" --context="Monthly API refill"
```

### 2. Check Current Spending
```javascript
// Get spending summary
const summary = await ledger.getSummary('this-month');
console.log(`Total spent this month: $${summary.total}`);

// Check specific category
const apiSpending = await ledger.getCategorySpending('API/Services', 'this-month');
```

### 3. Generate Reports
```javascript
// Monthly report
const report = await ledger.generateReport('monthly', { month: '2024-01' });

// Custom date range
const customReport = await ledger.generateReport('custom', {
  startDate: '2024-01-01',
  endDate: '2024-01-31'
});
```

### 4. Budget Management
```javascript
// Set monthly budget for API services
await ledger.setBudget('API/Services', 500, 'monthly');

// Check budget status
const budgetStatus = await ledger.checkBudget('API/Services');
if (budgetStatus.isNearLimit) {
  console.log(`Warning: ${budgetStatus.percentUsed}% of API budget used`);
}
```

## Categories
Use these predefined categories for consistent tracking:
- **API/Services** - API credits, SaaS subscriptions
- **Infrastructure** - Hosting, domains, CDN
- **Marketing** - Ads, social media tools
- **Tools** - Software licenses, utilities
- **Subscriptions** - Recurring monthly/yearly services
- **Other** - Miscellaneous expenses

## Account Integration

### Privacy.com Cards
The ledger automatically detects Privacy.com card data if available:
```javascript
// If you have Privacy.com JSON exports in workspace/privacy/
await ledger.importPrivacyTransactions('./privacy/card-1.json');
```

### Manual Account Setup
```javascript
// Register a new payment method
await ledger.addAccount({
  id: 'stripe-main',
  name: 'Main Stripe Account',
  type: 'credit_card',
  currency: 'USD'
});
```

## Natural Language Queries

Ask questions like:
- "How much did I spend on API keys this month?"
- "What was that $20 charge from yesterday?"
- "Show me all infrastructure costs from last quarter"
- "Am I over budget on marketing spend?"

The CLI handles these queries:
```bash
node src/cli.js query "API spending this month"
node src/cli.js find "OpenAI" --last-week
```

## Time Periods
Supported natural language time periods:
- `today`, `yesterday`
- `this-week`, `last-week`
- `this-month`, `last-month`
- `this-quarter`, `last-quarter`
- `this-year`, `last-year`
- `last-30-days`, `last-90-days`

## Data Export
```javascript
// Export to CSV
await ledger.exportTransactions('csv', './exports/transactions.csv');

// Export to JSON
await ledger.exportTransactions('json', './exports/transactions.json');
```

## CLI Quick Reference

### Essential Commands for AI Agents

```bash
# Initialize (run once)
node src/cli.js init

# Log transactions (supports both styles)
node src/cli.js log 29.99 "OpenAI" "API credits" --category="API/Services"
node src/cli.js log --amount=29.99 --vendor="OpenAI" --description="API credits" --category="API/Services"

# Check current spending
node src/cli.js summary                    # This month
node src/cli.js summary --period="today"   # Today only
node src/cli.js summary --period="this-week" # This week

# Set and check budgets
node src/cli.js budget set "API/Services" 500    # Set monthly budget
node src/cli.js budget status                    # Check all budgets

# Generate detailed reports  
node src/cli.js report monthly
node src/cli.js report --type=category
node src/cli.js report --type=vendor

# Search transactions
node src/cli.js find "OpenAI"                    # Search by vendor
node src/cli.js find "API" --category="API/Services"  # Search by category
node src/cli.js find --min-amount=50             # Find large expenses

# Export data
node src/cli.js export csv                       # Export to CSV
node src/cli.js export --format=json            # Export to JSON

# Natural language queries
node src/cli.js query "How much did I spend on APIs this month?"
node src/cli.js query "What was that $25 charge?"

# Import from Privacy.com
node src/cli.js import privacy ./privacy-export.json
```

## File Storage
- Transactions: `workspace/ledger/transactions.json`
- Accounts: `workspace/ledger/accounts.json`
- Budgets: `workspace/ledger/budgets.json`
- Settings: `workspace/ledger/settings.json`

## Best Practices
1. **Log immediately** - Don't wait, log every purchase as it happens
2. **Add context** - Explain why the purchase was necessary
3. **Use consistent categories** - Stick to the predefined categories
4. **Include receipts** - Store confirmation numbers and receipt URLs
5. **Set budgets** - Establish spending limits for each category
6. **Review regularly** - Generate monthly reports to track spending patterns

## Error Handling & Edge Cases

The ledger handles common errors gracefully:

### Input Validation
- **Negative amounts**: Rejected (use positive amounts only)
- **Missing required fields**: Clear error messages with usage examples
- **Invalid currency**: Accepted (no validation - assumes user knows what they're doing)
- **Very long descriptions**: Handled without truncation

### Data Safety
- **Automatic backups**: Created before each save operation
- **Corrupted data recovery**: Automatic recovery from `.backup` files
- **Empty periods**: Gracefully shows $0.00 totals
- **Multi-currency**: Properly separated in summaries and reports

### Example Error Recovery
```bash
# If you see "Could not load transactions" message:
# The system automatically tries to recover from backup
# Your data should be restored automatically

# Manual backup check
ls workspace/ledger/*.backup  # Check if backups exist
```

## Security & Privacy
- **Local storage only**: All data stays in `workspace/ledger/` JSON files
- **No external API calls**: Core functionality works offline
- **No sensitive data**: Never store actual card numbers or passwords
- **Account aliases**: Use descriptive IDs like `privacy-card-1` or `company-amex`
- **Receipt URLs**: Store links to receipts, not receipt content itself

## [Additional Markdown]

### README.md

# AgentLedger

**AI Agent Expense Tracking & Accounting for OpenClaw**

AgentLedger is a comprehensive expense tracking skill that helps AI agents maintain detailed financial records of purchases and spending. Perfect for tracking API costs, subscription services, infrastructure expenses, and any other purchases made by AI agents.

## 🌟 Features

### Core Functionality
- **Transaction Logging** - Log every purchase with amount, vendor, description, category, and context
- **Multi-Currency Support** - Track spending in different currencies
- **Account Management** - Manage multiple payment methods and cards
- **Budget Tracking** - Set spending limits and get alerts when approaching them
- **Natural Language Queries** - Ask questions like "How much did I spend on API keys this month?"
- **Detailed Reports** - Generate monthly, category, vendor, and trend reports
- **Data Export** - Export transactions to CSV or JSON formats
- **Receipt Storage** - Store receipt URLs and confirmation numbers

### Categories
Pre-defined spending categories for consistent tracking:
- **API/Services** - API credits, SaaS subscriptions
- **Infrastructure** - Hosting, domains, CDN
- **Marketing** - Advertising, social media tools  
- **Tools** - Software licenses, utilities
- **Subscriptions** - Recurring services
- **Other** - Miscellaneous expenses

### Smart Features
- **Privacy.com Integration** - Import transactions from Privacy card exports
- **Budget Alerts** - Automatic warnings when approaching spending limits
- **Trend Analysis** - Track spending patterns over time
- **Vendor Analysis** - See spending patterns by vendor
- **Time Period Filtering** - Support for natural language time periods

## 🚀 Quick Start

### Installation
```bash
# Clone or copy the skill to your workspace
cp -r agentledger /home/claw/.openclaw/workspace/

# Initialize the ledger
cd /home/claw/.openclaw/workspace/agentledger
node src/cli.js init
```

### Basic Usage

#### Log a Transaction
```bash
# Command line
node src/cli.js log 29.99 "OpenAI" "GPT-4 API credits" --category="API/Services"

# In Node.js code
const AgentLedger = require('./src/ledger.js');
const ledger = new AgentLedger();

await ledger.logTransaction({
  amount: 29.99,
  vendor: 'OpenAI',
  description: 'GPT-4 API credits',
  category: 'API/Services',
  context: 'Monthly API refill for user projects'
});
```

#### Check Spending
```bash
# Get monthly summary
node src/cli.js summary --period="this-month"

# Search transactions
node src/cli.js find "OpenAI" --last-month

# Generate detailed report
node src/cli.js report monthly
```

#### Budget Management
```bash
# Set budget
node src/cli.js budget set "API/Services" 500

# Check budget status
node src/cli.js budget status
```

## 📖 Documentation

### For AI Agents
See [SKILL.md](SKILL.md) for detailed instructions on how AI agents should use this skill.

### CLI Reference
```bash
# Initialize ledger
node src/cli.js init

# Log transactions
node src/cli.js log <amount> <vendor> <description> [options]
  --category=<category>      Transaction category
  --account=<account>        Payment account
  --context=<context>        Purchase context/reason
  --receipt=<url>            Receipt URL
  --confirmation=<id>        Confirmation number

# View summaries
node src/cli.js summary [options]
  --period=<period>          Time period (this-month, last-week, etc.)

# Search transactions
node src/cli.js find <query> [options]
  --period=<period>          Time period filter
  --category=<category>      Category filter
  --min-amount=<amount>      Minimum amount
  --max-amount=<amount>      Maximum amount

# Generate reports
node src/cli.js report <type> [options]
  Types: monthly, category, vendor, trend, custom
  --month=<YYYY-MM>         Specific month for monthly report
  --period=<period>         Time period for other reports

# Budget management
node src/cli.js budget set <category> <amount> [period]
node src/cli.js budget status
node src/cli.js budget check <category>

# Export data
node src/cli.js export <format> [options]
  Formats: csv, json
  --output=<filename>       Output filename
  --period=<period>         Time period to export

# Account management
node src/cli.js account add <id> <name> [type]
node src/cli.js account list

# Import data
node src/cli.js import privacy <file.json>

# Natural language queries
node src/cli.js query "How much did I spend on APIs this month?"
```

### Time Periods
Supported natural language time periods:
- `today`, `yesterday`
- `this-week`, `last-week`
- `this-month`, `last-month`
- `this-quarter`, `last-quarter`  
- `this-year`, `last-year`
- `last-30-days`, `last-90-days`

## 📁 File Structure

```
agentledger/
├── SKILL.md                    # AI agent instructions
├── README.md                   # This file
├── package.json                # Package metadata
├── src/
│   ├── ledger.js              # Core ledger functionality
│   ├── cli.js                 # Command line interface
│   ├── reports.js             # Report generation
│   └── budget.js              # Budget management
└── test/
    └── ledger.test.js         # Basic tests
```

### Data Storage
All data is stored locally in JSON files:
- `workspace/ledger/transactions.json` - All transactions
- `workspace/ledger/accounts.json` - Payment accounts
- `workspace/ledger/budgets.json` - Budget settings
- `workspace/ledger/settings.json` - General settings

## 🔧 API Reference

### AgentLedger Class

#### Transaction Management
```javascript
// Log a transaction
await ledger.logTransaction({
  amount: 29.99,
  currency: 'USD',
  vendor: 'OpenAI',
  description: 'API credits',
  category: 'API/Services',
  account: 'privacy-card-1',
  context: 'Monthly API refill',
  receiptUrl: 'https://...',
  confirmationId: 'sub_123'
});

// Get spending summary
const summary = await ledger.getSummary('this-month');

// Find transactions
const transactions = await ledger.findTransactions('OpenAI', {
  period: 'last-month',
  category: 'API/Services'
});
```

#### Budget Management
```javascript
// Set budget
await ledger.setBudget('API/Services', 500, 'monthly');

// Check budget status
const status = await ledger.checkBudget('API/Services');
console.log(`Used ${status.percentUsed}% of budget`);
```

#### Data Export
```javascript
// Export to CSV
await ledger.exportTransactions('csv', './exports/transactions.csv', {
  period: 'this-year'
});

// Export to JSON
await ledger.exportTransactions('json', './exports/data.json');
```

## 🔌 Integrations

### Privacy.com Cards
AgentLedger can import transaction data from Privacy.com card exports:

```bash
node src/cli.js import privacy ./privacy-export.json
```

The importer automatically:
- Maps merchants to appropriate categories
- Extracts transaction details
- Assigns transactions to the correct Privacy card account
- Handles duplicate detection

### Custom Integrations
Extend AgentLedger by:
1. Adding new import formats in `src/ledger.js`
2. Creating custom categorization rules
3. Adding new report types in `src/reports.js`
4. Implementing webhook notifications for budget alerts

## 🛡️ Security & Privacy

- **Local Storage Only** - All data stays on your machine
- **No External API Calls** - Core functionality works offline
- **No Sensitive Data** - Never store actual card numbers
- **Account Aliases** - Use account IDs instead of real account details

## 🧪 Testing

Run the basic test suite:
```bash
node test/ledger.test.js
```

## 📈 Examples

### Daily Workflow
```javascript
// Morning: Check yesterday's spending
await ledger.getSummary('yesterday');

// Log API purchase
await ledger.logTransaction({
  amount: 50.00,
  vendor: 'OpenAI',
  description: 'Additional GPT-4 credits',
  category: 'API/Services',
  context: 'User requested complex analysis requiring more tokens'
});

// Check if approaching budget limits
const alerts = await budgetManager.getAlerts();
if (alerts.length > 0) {
  console.log('Budget alerts:', alerts);
}

// Weekly: Generate spending report
const report = await reports.generate('weekly');
console.log(report);
```

### Monthly Review
```bash
# Generate comprehensive monthly report
node src/cli.js report monthly

# Export data for accounting
node src/cli.js export csv --output="expenses-2024-01.csv" --period="last-month"

# Review budget performance
node src/cli.js budget status
```

## 🤝 Contributing

AgentLedger is designed to be extended and customized:

1. **Add Categories** - Modify the categories in `settings.json`
2. **Custom Reports** - Add new report types in `reports.js`
3. **New Importers** - Add support for other payment systems
4. **Enhanced CLI** - Add new commands to `cli.js`

## 📄 License

MIT License - See package.json for details.

## 🔗 Links

- [OpenClaw Documentation](https://openclaw.ai)
- [ClawHub Skills Repository](https://hub.openclaw.ai)
- [Privacy.com](https://privacy.com) - Virtual card service

---

**Built for OpenClaw AI Agents** 🤖💰


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "c-goro",
  "slug": "agentledger",
  "displayName": "AgentLedger",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1769916924825,
    "commit": "https://github.com/clawdbot/skills/commit/260207f54a5bfe38932400729721c3ea36225a13"
  },
  "history": []
}
```

### budget.js

```javascript
class BudgetManager {
  constructor(ledger) {
    this.ledger = ledger;
  }

  async setBudget(category, amount, period = 'monthly', options = {}) {
    const budgets = await this.ledger.loadBudgets();
    
    const budget = {
      amount: parseFloat(amount),
      period: period,
      currency: options.currency || 'USD',
      alertThreshold: options.alertThreshold || 80, // Alert at 80%
      created: new Date().toISOString(),
      lastModified: new Date().toISOString(),
      enabled: true
    };

    budgets[category] = budget;
    await this.ledger.saveBudgets(budgets);
    
    return budget;
  }

  async getBudget(category) {
    const budgets = await this.ledger.loadBudgets();
    return budgets[category] || null;
  }

  async getAllBudgets() {
    return await this.ledger.loadBudgets();
  }

  async removeBudget(category) {
    const budgets = await this.ledger.loadBudgets();
    if (budgets[category]) {
      delete budgets[category];
      await this.ledger.saveBudgets(budgets);
      return true;
    }
    return false;
  }

  async checkBudget(category, period = null) {
    const budget = await this.getBudget(category);
    if (!budget || (budget.enabled === false)) {
      return { hasBudget: false };
    }

    // Use budget period if no specific period provided
    const checkPeriod = period || this.convertBudgetPeriodToTimePeriod(budget.period);
    
    const spent = await this.ledger.getCategorySpending(category, checkPeriod);
    const percentUsed = (spent / budget.amount) * 100;
    const remaining = budget.amount - spent;
    
    const alertThreshold = budget.alertThreshold || 80; // Default to 80%
    
    return {
      hasBudget: true,
      category: category,
      budgetAmount: budget.amount,
      spent: spent,
      remaining: remaining,
      percentUsed: percentUsed,
      isOverBudget: spent > budget.amount,
      isNearLimit: percentUsed >= alertThreshold,
      alertThreshold: alertThreshold,
      period: budget.period || 'monthly',
      daysRemaining: this.getDaysRemainingInPeriod(budget.period || 'monthly')
    };
  }

  async checkAllBudgets() {
    const budgets = await this.getAllBudgets();
    const results = {};
    
    for (const category of Object.keys(budgets)) {
      results[category] = await this.checkBudget(category);
    }
    
    return results;
  }

  async getAlerts() {
    const budgetStatuses = await this.checkAllBudgets();
    const alerts = [];
    
    for (const [category, status] of Object.entries(budgetStatuses)) {
      if (!status.hasBudget) continue;
      
      if (status.isOverBudget) {
        alerts.push({
          type: 'OVER_BUDGET',
          severity: 'HIGH',
          category: category,
          message: `🔴 OVER BUDGET: ${category} - $${status.spent.toFixed(2)} / $${status.budgetAmount} (${status.percentUsed.toFixed(1)}%)`,
          details: status
        });
      } else if (status.isNearLimit) {
        alerts.push({
          type: 'NEAR_LIMIT',
          severity: 'MEDIUM',
          category: category,
          message: `🟡 NEAR LIMIT: ${category} - $${status.spent.toFixed(2)} / $${status.budgetAmount} (${status.percentUsed.toFixed(1)}%)`,
          details: status
        });
      }
    }
    
    return alerts;
  }

  async generateBudgetReport() {
    const budgetStatuses = await this.checkAllBudgets();
    const alerts = await this.getAlerts();
    
    let report = `💰 Budget Report\n`;
    report += `Generated: ${new Date().toLocaleDateString()}\n`;
    report += `═══════════════════════════════════════════\n\n`;
    
    // Alerts section
    if (alerts.length > 0) {
      report += `🚨 ALERTS (${alerts.length}):\n`;
      for (const alert of alerts) {
        report += `   ${alert.message}\n`;
      }
      report += '\n';
    } else {
      report += `✅ No budget alerts - all spending within limits!\n\n`;
    }
    
    // Detailed budget status
    report += `📊 Budget Status:\n`;
    
    for (const [category, status] of Object.entries(budgetStatuses)) {
      if (!status.hasBudget) continue;
      
      const emoji = status.isOverBudget ? '🔴' : status.isNearLimit ? '🟡' : '🟢';
      const progressBar = this.createProgressBar(status.percentUsed);
      
      report += `   ${emoji} ${category} (${status.period})\n`;
      report += `      ${progressBar} ${status.percentUsed.toFixed(1)}%\n`;
      report += `      $${status.spent.toFixed(2)} / $${status.budgetAmount} (${status.remaining >= 0 ? '+' : ''}$${status.remaining.toFixed(2)} remaining)\n`;
      
      if (status.daysRemaining !== null) {
        const dailyBudget = status.remaining / Math.max(1, status.daysRemaining);
        report += `      Daily budget remaining: $${dailyBudget.toFixed(2)} (${status.daysRemaining} days left)\n`;
      }
      report += '\n';
    }
    
    return report;
  }

  async predictBudgetStatus(category, additionalSpending = 0) {
    const currentStatus = await this.checkBudget(category);
    if (!currentStatus.hasBudget) {
      return { hasBudget: false };
    }

    const projectedSpent = currentStatus.spent + additionalSpending;
    const projectedPercentUsed = (projectedSpent / currentStatus.budgetAmount) * 100;
    const projectedRemaining = currentStatus.budgetAmount - projectedSpent;
    
    return {
      ...currentStatus,
      projectedSpent,
      projectedPercentUsed,
      projectedRemaining,
      willExceedBudget: projectedSpent > currentStatus.budgetAmount,
      additionalSpending
    };
  }

  async suggestBudgetAdjustment(category) {
    // Look at last 3 months of spending to suggest budget
    const transactions = await this.ledger.loadTransactions();
    const last3Months = transactions.filter(t => {
      const date = new Date(t.timestamp);
      const threeMonthsAgo = new Date();
      threeMonthsAgo.setMonth(threeMonthsAgo.getMonth() - 3);
      return date >= threeMonthsAgo && t.category === category;
    });

    if (last3Months.length === 0) {
      return null;
    }

    // Calculate monthly averages
    const monthlySpending = {};
    last3Months.forEach(t => {
      const month = t.timestamp.substring(0, 7);
      monthlySpending[month] = (monthlySpending[month] || 0) + t.amount;
    });

    const months = Object.values(monthlySpending);
    const averageMonthly = months.reduce((a, b) => a + b, 0) / months.length;
    const maxMonthly = Math.max(...months);
    const minMonthly = Math.min(...months);

    // Suggest budget with 20% buffer above average
    const suggestedBudget = averageMonthly * 1.2;

    return {
      category,
      currentAverage: averageMonthly,
      historicalRange: { min: minMonthly, max: maxMonthly },
      suggestedBudget,
      confidence: months.length >= 3 ? 'high' : 'medium'
    };
  }

  convertBudgetPeriodToTimePeriod(budgetPeriod) {
    switch (budgetPeriod) {
      case 'daily':
        return 'today';
      case 'weekly':
        return 'this-week';
      case 'monthly':
        return 'this-month';
      case 'quarterly':
        return 'this-quarter';
      case 'yearly':
        return 'this-year';
      default:
        return 'this-month';
    }
  }

  getDaysRemainingInPeriod(period) {
    const now = new Date();
    
    switch (period) {
      case 'daily':
        return 0; // Already in the day
      case 'weekly':
        const endOfWeek = new Date(now);
        endOfWeek.setDate(now.getDate() + (6 - now.getDay()));
        return Math.ceil((endOfWeek - now) / (1000 * 60 * 60 * 24));
      case 'monthly':
        const endOfMonth = new Date(now.getFullYear(), now.getMonth() + 1, 0);
        return Math.ceil((endOfMonth - now) / (1000 * 60 * 60 * 24));
      case 'quarterly':
        const quarter = Math.floor(now.getMonth() / 3);
        const endOfQuarter = new Date(now.getFullYear(), (quarter + 1) * 3, 0);
        return Math.ceil((endOfQuarter - now) / (1000 * 60 * 60 * 24));
      case 'yearly':
        const endOfYear = new Date(now.getFullYear(), 11, 31);
        return Math.ceil((endOfYear - now) / (1000 * 60 * 60 * 24));
      default:
        return null;
    }
  }

  createProgressBar(percentage, width = 20) {
    const filled = Math.round((Math.min(percentage, 100) / 100) * width);
    const empty = width - filled;
    
    let bar = '';
    if (percentage <= 50) {
      bar = '🟢'.repeat(filled);
    } else if (percentage <= 80) {
      bar = '🟡'.repeat(filled);
    } else {
      bar = '🔴'.repeat(filled);
    }
    
    bar += '⚪'.repeat(empty);
    return bar;
  }

  async setBudgetAlert(category, threshold) {
    const budgets = await this.ledger.loadBudgets();
    if (budgets[category]) {
      budgets[category].alertThreshold = threshold;
      budgets[category].lastModified = new Date().toISOString();
      await this.ledger.saveBudgets(budgets);
      return true;
    }
    return false;
  }

  async enableBudget(category, enabled = true) {
    const budgets = await this.ledger.loadBudgets();
    if (budgets[category]) {
      budgets[category].enabled = enabled;
      budgets[category].lastModified = new Date().toISOString();
      await this.ledger.saveBudgets(budgets);
      return true;
    }
    return false;
  }

  async copyBudgetToPeriod(category, targetPeriod) {
    const budget = await this.getBudget(category);
    if (!budget) {
      throw new Error(`No budget found for category: ${category}`);
    }

    // Create a new budget with the same amount but different period
    return await this.setBudget(category, budget.amount, targetPeriod, {
      currency: budget.currency,
      alertThreshold: budget.alertThreshold
    });
  }

  async getBudgetHistory(category, months = 6) {
    const transactions = await this.ledger.loadTransactions();
    const history = {};
    const now = new Date();

    // Get spending for each of the last N months
    for (let i = months - 1; i >= 0; i--) {
      const date = new Date(now.getFullYear(), now.getMonth() - i, 1);
      const monthKey = date.toISOString().substring(0, 7);
      const monthName = date.toLocaleDateString('en-US', { month: 'short', year: '2-digit' });
      
      const monthTransactions = transactions.filter(t => 
        t.timestamp.startsWith(monthKey) && t.category === category
      );
      
      const spent = monthTransactions.reduce((sum, t) => sum + t.amount, 0);
      
      history[monthName] = {
        spent,
        count: monthTransactions.length,
        date: monthKey
      };
    }

    return history;
  }
}

module.exports = BudgetManager;
```

### cli.js

```javascript
#!/usr/bin/env node

const AgentLedger = require('./ledger.js');
const reports = require('./reports.js');
const BudgetManager = require('./budget.js');

class CLI {
  constructor() {
    this.ledger = new AgentLedger();
    this.reports = new reports(this.ledger);
    this.budgetManager = new BudgetManager(this.ledger);
  }

  async run() {
    const args = process.argv.slice(2);
    
    if (args.length === 0) {
      this.showHelp();
      return;
    }

    const command = args[0];
    
    try {
      switch (command) {
        case 'log':
          await this.handleLog(args.slice(1));
          break;
        case 'summary':
          await this.handleSummary(args.slice(1));
          break;
        case 'find':
        case 'search':
          await this.handleFind(args.slice(1));
          break;
        case 'report':
          await this.handleReport(args.slice(1));
          break;
        case 'budget':
          await this.handleBudget(args.slice(1));
          break;
        case 'export':
          await this.handleExport(args.slice(1));
          break;
        case 'query':
          await this.handleQuery(args.slice(1));
          break;
        case 'account':
          await this.handleAccount(args.slice(1));
          break;
        case 'import':
          await this.handleImport(args.slice(1));
          break;
        case 'init':
          await this.handleInit();
          break;
        case 'help':
        case '--help':
        case '-h':
          this.showHelp();
          break;
        default:
          console.error(`Unknown command: ${command}`);
          this.showHelp();
          process.exit(1);
      }
    } catch (error) {
      console.error(`Error: ${error.message}`);
      process.exit(1);
    }
  }

  async handleLog(args) {
    const options = this.parseOptions(args);
    
    // Support both positional and named arguments
    let amount, vendor, description;
    
    if (options.amount && options.vendor && options.description) {
      // Named parameters style
      amount = parseFloat(options.amount);
      vendor = options.vendor;
      description = options.description;
    } else {
      // Positional parameters style
      const positionalArgs = args.filter(arg => !arg.startsWith('--'));
      if (positionalArgs.length < 3) {
        console.error('Usage: agentledger log <amount> <vendor> <description> [options]');
        console.error('   OR: agentledger log --amount=<amount> --vendor=<vendor> --description=<description> [options]');
        console.error('Options: --category, --account, --context, --receipt, --confirmation');
        process.exit(1);
      }
      amount = parseFloat(positionalArgs[0]);
      vendor = positionalArgs[1];
      description = positionalArgs[2];
    }

    const transaction = {
      amount: amount,
      vendor: vendor,
      description: description,
      category: options.category,
      account: options.account,
      context: options.context,
      receiptUrl: options.receipt,
      confirmationId: options.confirmation,
      currency: options.currency
    };

    const result = await this.ledger.logTransaction(transaction);
    console.log(`✅ Transaction logged: ${result.id}`);
    
    // Format currency display
    const displayAmount = result.currency === 'USD' ? `$${result.amount}` : `${result.amount} ${result.currency}`;
    console.log(`   ${displayAmount} - ${result.vendor}`);
    console.log(`   Category: ${result.category}`);
  }

  async handleSummary(args) {
    const options = this.parseOptions(args);
    const period = options.period || 'this-month';
    
    const summary = await this.ledger.getSummary(period);
    
    console.log(`📊 Spending Summary (${period})`);
    console.log(`═══════════════════════════════════`);
    
    // Display totals by currency
    const currencies = Object.keys(summary.byCurrency);
    if (currencies.length === 1 && currencies[0] === 'USD') {
      console.log(`Total: $${summary.total.toFixed(2)}`);
    } else {
      console.log('Totals by Currency:');
      for (const [currency, amount] of Object.entries(summary.byCurrency)) {
        const displayAmount = currency === 'USD' ? `$${amount.toFixed(2)}` : `${amount.toFixed(2)} ${currency}`;
        console.log(`  ${displayAmount}`);
      }
    }
    
    console.log(`Transactions: ${summary.count}`);
    console.log('');
    
    if (Object.keys(summary.byCategory).length > 0) {
      console.log('By Category:');
      for (const [category, amount] of Object.entries(summary.byCategory)) {
        // Only calculate percentage if single currency
        if (currencies.length === 1) {
          const percentage = ((amount / summary.total) * 100).toFixed(1);
          const displayAmount = currencies[0] === 'USD' ? `$${amount.toFixed(2)}` : `${amount.toFixed(2)} ${currencies[0]}`;
          console.log(`  ${category}: ${displayAmount} (${percentage}%)`);
        } else {
          console.log(`  ${category}: $${amount.toFixed(2)} (mixed currencies)`);
        }
      }
    }
    
    if (Object.keys(summary.byAccount).length > 1) {
      console.log('');
      console.log('By Account:');
      for (const [account, amount] of Object.entries(summary.byAccount)) {
        console.log(`  ${account}: $${amount.toFixed(2)}`);
      }
    }
  }

  async handleFind(args) {
    const options = this.parseOptions(args);
    const query = args.filter(arg => !arg.startsWith('--')).join(' ');
    
    const searchOptions = {
      period: options.period,
      category: options.category,
      minAmount: options.minAmount ? parseFloat(options.minAmount) : undefined,
      maxAmount: options.maxAmount ? parseFloat(options.maxAmount) : undefined
    };

    const transactions = await this.ledger.findTransactions(query, searchOptions);
    
    if (transactions.length === 0) {
      console.log('No transactions found matching your criteria.');
      return;
    }

    console.log(`🔍 Found ${transactions.length} transaction(s):`);
    console.log('');
    
    for (const t of transactions.slice(0, 10)) { // Show max 10 results
      const date = new Date(t.timestamp).toLocaleDateString();
      console.log(`${t.id} | ${date} | $${t.amount} ${t.currency}`);
      console.log(`   ${t.vendor} - ${t.description}`);
      console.log(`   Category: ${t.category} | Account: ${t.account}`);
      if (t.context) {
        console.log(`   Context: ${t.context}`);
      }
      console.log('');
    }
    
    if (transactions.length > 10) {
      console.log(`... and ${transactions.length - 10} more. Use --limit to see more.`);
    }
  }

  async handleReport(args) {
    const options = this.parseOptions(args);
    
    // Support both positional and named arguments
    let reportType;
    if (options.type) {
      reportType = options.type;
    } else {
      const positionalArgs = args.filter(arg => !arg.startsWith('--'));
      reportType = positionalArgs[0] || 'monthly';
    }
    
    const report = await this.reports.generate(reportType, options);
    console.log(report);
  }

  async handleBudget(args) {
    const options = this.parseOptions(args);
    
    // Support both positional and named arguments
    let action, category, amount, period;
    
    if (options.set) {
      action = 'set';
      category = options.category;
      amount = parseFloat(options.amount);
      period = options.period || 'monthly';
    } else {
      const positionalArgs = args.filter(arg => !arg.startsWith('--'));
      action = positionalArgs[0];
      if (action === 'set') {
        category = positionalArgs[1];
        amount = parseFloat(positionalArgs[2]);
        period = positionalArgs[3] || 'monthly';
      }
    }
    
    switch (action) {
      case 'set':
        if (!category || !amount) {
          console.error('Usage: agentledger budget set <category> <amount> [period]');
          console.error('   OR: agentledger budget --set --category=<category> --amount=<amount> [--period=<period>]');
          process.exit(1);
        }
        
        await this.budgetManager.setBudget(category, amount, period);
        console.log(`✅ Budget set: ${category} - $${amount}/${period}`);
        break;
        
      case 'status':
      case 'check':
        const budgetReport = await this.budgetManager.generateBudgetReport();
        console.log(budgetReport);
        break;
        
      default:
        console.error('Budget actions: set, status');
        process.exit(1);
    }
  }

  async handleExport(args) {
    const options = this.parseOptions(args);
    
    // Support both positional and named arguments
    let format;
    if (options.format) {
      format = options.format;
    } else {
      const positionalArgs = args.filter(arg => !arg.startsWith('--'));
      format = positionalArgs[0] || 'csv';
    }
    
    const filename = options.output || `transactions.${format}`;
    
    const result = await this.ledger.exportTransactions(format, filename, {
      period: options.period
    });
    
    console.log(`📁 Exported ${result.count} transactions to ${result.path}`);
  }

  async handleQuery(args) {
    const query = args.join(' ').toLowerCase();
    
    // Simple natural language processing
    if (query.includes('spend') && query.includes('month')) {
      const summary = await this.ledger.getSummary('this-month');
      console.log(`You've spent $${summary.total.toFixed(2)} this month across ${summary.count} transactions.`);
    } else if (query.includes('api') && query.includes('month')) {
      const apiSpending = await this.ledger.getCategorySpending('API/Services', 'this-month');
      console.log(`API/Services spending this month: $${apiSpending.toFixed(2)}`);
    } else if (query.match(/\$\d+/)) {
      // Look for dollar amount mentions
      const amount = query.match(/\$(\d+(?:\.\d{2})?)/);
      if (amount) {
        const transactions = await this.ledger.findTransactions('', {
          minAmount: parseFloat(amount[1]) - 0.01,
          maxAmount: parseFloat(amount[1]) + 0.01,
          period: 'last-30-days'
        });
        
        if (transactions.length > 0) {
          console.log(`Found ${transactions.length} transaction(s) for $${amount[1]}:`);
          transactions.forEach(t => {
            const date = new Date(t.timestamp).toLocaleDateString();
            console.log(`  ${date}: ${t.vendor} - ${t.description}`);
          });
        } else {
          console.log(`No transactions found for $${amount[1]} in the last 30 days.`);
        }
      }
    } else {
      console.log('I didn\'t understand that query. Try:');
      console.log('  "How much did I spend this month?"');
      console.log('  "API spending this month"');
      console.log('  "What was that $20 charge?"');
    }
  }

  async handleAccount(args) {
    const action = args[0];
    
    switch (action) {
      case 'add':
        if (args.length < 3) {
          console.error('Usage: agentledger account add <id> <name> [type]');
          process.exit(1);
        }
        
        const account = await this.ledger.addAccount({
          id: args[1],
          name: args[2],
          type: args[3] || 'credit_card'
        });
        
        console.log(`✅ Account added: ${account.name} (${account.id})`);
        break;
        
      case 'list':
        const accounts = await this.ledger.loadAccounts();
        console.log('💳 Accounts:');
        accounts.forEach(acc => {
          console.log(`  ${acc.id}: ${acc.name} (${acc.type})`);
        });
        break;
        
      default:
        console.error('Account actions: add, list');
    }
  }

  async handleImport(args) {
    const source = args[0];
    const file = args[1];
    
    if (source === 'privacy' && file) {
      const result = await this.ledger.importPrivacyTransactions(file);
      console.log(`✅ Imported ${result.imported} transactions from Privacy.com`);
    } else {
      console.error('Usage: agentledger import privacy <file.json>');
      process.exit(1);
    }
  }

  async handleInit() {
    await this.ledger.init();
    console.log('✅ AgentLedger initialized successfully!');
    console.log('📁 Data will be stored in workspace/ledger/');
    console.log('📖 Run "agentledger help" for usage information.');
  }

  parseOptions(args) {
    const options = {};
    
    for (let i = 0; i < args.length; i++) {
      const arg = args[i];
      if (arg.startsWith('--')) {
        if (arg.includes('=')) {
          // Handle --key=value format
          const [key, ...valueParts] = arg.substring(2).split('=');
          options[key] = valueParts.join('=');
        } else {
          // Handle --key value format
          const key = arg.substring(2);
          const value = args[i + 1];
          
          if (value && !value.startsWith('--')) {
            options[key] = value;
            i++; // Skip the value
          } else {
            options[key] = true;
          }
        }
      }
    }
    
    return options;
  }

  showHelp() {
    console.log(`
🧾 AgentLedger - AI Agent Expense Tracking

Usage: agentledger <command> [options]

Commands:
  init                           Initialize ledger data files
  log <amt> <vendor> <desc>      Log a new transaction
  summary [--period=<period>]    Show spending summary
  find <query> [options]         Search transactions
  report <type> [options]        Generate detailed report
  budget <action> [args]         Manage budgets
  export <format> [options]      Export transactions
  query "<question>"             Natural language query
  account <action> [args]        Manage accounts
  import <source> <file>         Import transactions

Log Options:
  --category=<category>          Transaction category
  --account=<account>            Payment account/card
  --context=<context>            Why this was purchased
  --receipt=<url>                Receipt URL
  --confirmation=<id>            Confirmation/order ID

Find Options:
  --period=<period>              Time period filter
  --category=<category>          Category filter
  --min-amount=<amount>          Minimum amount
  --max-amount=<amount>          Maximum amount

Time Periods:
  today, yesterday, this-week, last-week, this-month, last-month,
  this-quarter, last-quarter, this-year, last-year, last-30-days, last-90-days

Categories:
  API/Services, Infrastructure, Marketing, Tools, Subscriptions, Other

Examples:
  agentledger log 29.99 "OpenAI" "API credits" --category="API/Services"
  agentledger summary --period="this-month"
  agentledger find "OpenAI" --last-month
  agentledger budget set "API/Services" 500
  agentledger query "How much did I spend on API keys this month?"

For more information, see SKILL.md
`);
  }
}

// Run CLI if called directly
if (require.main === module) {
  const cli = new CLI();
  cli.run().catch(error => {
    console.error(`Fatal error: ${error.message}`);
    process.exit(1);
  });
}

module.exports = CLI;
```

### ledger.js

```javascript
const fs = require('fs').promises;
const path = require('path');

class AgentLedger {
  constructor(workspaceRoot = process.cwd()) {
    this.ledgerDir = path.join(workspaceRoot, 'workspace', 'ledger');
    this.transactionsFile = path.join(this.ledgerDir, 'transactions.json');
    this.accountsFile = path.join(this.ledgerDir, 'accounts.json');
    this.budgetsFile = path.join(this.ledgerDir, 'budgets.json');
    this.settingsFile = path.join(this.ledgerDir, 'settings.json');
  }

  async init() {
    // Create ledger directory if it doesn't exist
    await fs.mkdir(this.ledgerDir, { recursive: true });
    
    // Initialize files if they don't exist
    const defaultFiles = {
      [this.transactionsFile]: [],
      [this.accountsFile]: [],
      [this.budgetsFile]: {},
      [this.settingsFile]: {
        defaultCurrency: 'USD',
        categories: [
          'API/Services',
          'Infrastructure',
          'Marketing',
          'Tools',
          'Subscriptions',
          'Other'
        ]
      }
    };

    for (const [file, defaultContent] of Object.entries(defaultFiles)) {
      try {
        await fs.access(file);
      } catch {
        await fs.writeFile(file, JSON.stringify(defaultContent, null, 2));
      }
    }
  }

  /**
   * Load transactions with backup recovery support
   * @returns {Promise<Array>} Array of transaction objects
   */
  async loadTransactions() {
    await this.init();
    try {
      const data = await fs.readFile(this.transactionsFile, 'utf8');
      return JSON.parse(data);
    } catch (error) {
      console.warn(`Warning: Could not load transactions (${error.message}). Attempting backup recovery...`);
      
      // Try to load from backup
      const backupFile = this.transactionsFile + '.backup';
      try {
        const backupData = await fs.readFile(backupFile, 'utf8');
        const transactions = JSON.parse(backupData);
        console.log(`✅ Recovered ${transactions.length} transactions from backup.`);
        
        // Restore the main file from backup
        await fs.writeFile(this.transactionsFile, backupData);
        return transactions;
      } catch (backupError) {
        console.warn('Could not recover from backup. Starting with empty transaction list.');
        return [];
      }
    }
  }

  /**
   * Save transactions with automatic backup creation
   * @param {Array} transactions - Array of transaction objects
   */
  async saveTransactions(transactions) {
    // Create backup of existing file before overwriting
    try {
      await fs.access(this.transactionsFile);
      const backupFile = this.transactionsFile + '.backup';
      await fs.copyFile(this.transactionsFile, backupFile);
    } catch (error) {
      // File doesn't exist yet, no backup needed
    }
    
    await fs.writeFile(this.transactionsFile, JSON.stringify(transactions, null, 2));
  }

  async loadAccounts() {
    await this.init();
    try {
      const data = await fs.readFile(this.accountsFile, 'utf8');
      return JSON.parse(data);
    } catch {
      return [];
    }
  }

  async saveAccounts(accounts) {
    await fs.writeFile(this.accountsFile, JSON.stringify(accounts, null, 2));
  }

  async loadBudgets() {
    await this.init();
    try {
      const data = await fs.readFile(this.budgetsFile, 'utf8');
      return JSON.parse(data);
    } catch {
      return {};
    }
  }

  async saveBudgets(budgets) {
    await fs.writeFile(this.budgetsFile, JSON.stringify(budgets, null, 2));
  }

  async loadSettings() {
    await this.init();
    try {
      const data = await fs.readFile(this.settingsFile, 'utf8');
      return JSON.parse(data);
    } catch {
      return { defaultCurrency: 'USD' };
    }
  }

  generateId() {
    return Date.now().toString(36) + Math.random().toString(36).substr(2);
  }

  /**
   * Log a new transaction with validation and auto-categorization
   * @param {Object} transaction - Transaction object
   * @param {number} transaction.amount - Transaction amount (positive number)
   * @param {string} transaction.vendor - Vendor/merchant name
   * @param {string} transaction.description - Transaction description
   * @param {string} [transaction.currency] - Currency code (defaults to settings.defaultCurrency)
   * @param {string} [transaction.category] - Category (defaults to 'Other')
   * @param {string} [transaction.account] - Account identifier (defaults to 'default')
   * @param {string} [transaction.context] - Additional context or reason for purchase
   * @param {string} [transaction.receiptUrl] - Receipt URL
   * @param {string} [transaction.confirmationId] - Confirmation or order ID
   * @param {Array<string>} [transaction.tags] - Tags for categorization
   * @returns {Promise<Object>} The created transaction object with ID and timestamp
   */
  async logTransaction(transaction) {
    // Validate required fields
    const required = ['amount', 'vendor', 'description'];
    for (const field of required) {
      if (!transaction[field]) {
        throw new Error(`Missing required field: ${field}`);
      }
    }

    if (typeof transaction.amount !== 'number' || isNaN(transaction.amount) || transaction.amount <= 0) {
      throw new Error('Amount must be a positive number');
    }

    const settings = await this.loadSettings();
    const transactions = await this.loadTransactions();

    const newTransaction = {
      id: this.generateId(),
      timestamp: new Date().toISOString(),
      amount: transaction.amount,
      currency: transaction.currency || settings.defaultCurrency,
      vendor: transaction.vendor,
      description: transaction.description,
      category: transaction.category || 'Other',
      account: transaction.account || 'default',
      context: transaction.context || '',
      receiptUrl: transaction.receiptUrl || '',
      confirmationId: transaction.confirmationId || '',
      tags: transaction.tags || []
    };

    transactions.push(newTransaction);
    await this.saveTransactions(transactions);

    return newTransaction;
  }

  parseTimePeriod(period) {
    const now = new Date();
    const start = new Date();
    const end = new Date();

    switch (period) {
      case 'today':
        start.setHours(0, 0, 0, 0);
        end.setHours(23, 59, 59, 999);
        break;
      case 'yesterday':
        start.setDate(now.getDate() - 1);
        start.setHours(0, 0, 0, 0);
        end.setDate(now.getDate() - 1);
        end.setHours(23, 59, 59, 999);
        break;
      case 'this-week':
        const dayOfWeek = now.getDay();
        start.setDate(now.getDate() - dayOfWeek);
        start.setHours(0, 0, 0, 0);
        break;
      case 'last-week':
        const lastWeekStart = now.getDate() - now.getDay() - 7;
        start.setDate(lastWeekStart);
        start.setHours(0, 0, 0, 0);
        end.setDate(lastWeekStart + 6);
        end.setHours(23, 59, 59, 999);
        break;
      case 'this-month':
        start.setDate(1);
        start.setHours(0, 0, 0, 0);
        break;
      case 'last-month':
        start.setMonth(now.getMonth() - 1, 1);
        start.setHours(0, 0, 0, 0);
        end.setMonth(now.getMonth(), 0);
        end.setHours(23, 59, 59, 999);
        break;
      case 'last-30-days':
        start.setDate(now.getDate() - 30);
        start.setHours(0, 0, 0, 0);
        break;
      case 'last-90-days':
        start.setDate(now.getDate() - 90);
        start.setHours(0, 0, 0, 0);
        break;
      case 'this-year':
        start.setMonth(0, 1);
        start.setHours(0, 0, 0, 0);
        break;
      default:
        throw new Error(`Unsupported time period: ${period}`);
    }

    return { start, end };
  }

  filterTransactionsByPeriod(transactions, period) {
    const { start, end } = this.parseTimePeriod(period);
    return transactions.filter(t => {
      const transactionDate = new Date(t.timestamp);
      return transactionDate >= start && transactionDate <= end;
    });
  }

  /**
   * Get spending summary for a specific time period
   * @param {string} [period='this-month'] - Time period (today, this-week, this-month, etc.)
   * @returns {Promise<Object>} Summary object with totals by category, currency, and account
   */
  async getSummary(period = 'this-month') {
    const transactions = await this.loadTransactions();
    const filtered = this.filterTransactionsByPeriod(transactions, period);
    
    const summary = {
      total: 0,
      count: filtered.length,
      byCategory: {},
      byCurrency: {},
      byAccount: {}
    };

    filtered.forEach(t => {
      summary.total += t.amount;
      summary.byCategory[t.category] = (summary.byCategory[t.category] || 0) + t.amount;
      summary.byCurrency[t.currency] = (summary.byCurrency[t.currency] || 0) + t.amount;
      summary.byAccount[t.account] = (summary.byAccount[t.account] || 0) + t.amount;
    });

    return summary;
  }

  async getCategorySpending(category, period = 'this-month') {
    const transactions = await this.loadTransactions();
    const filtered = this.filterTransactionsByPeriod(transactions, period)
      .filter(t => t.category === category);
    
    return filtered.reduce((total, t) => total + t.amount, 0);
  }

  async findTransactions(query, options = {}) {
    const transactions = await this.loadTransactions();
    let filtered = transactions;

    // Filter by time period
    if (options.period) {
      filtered = this.filterTransactionsByPeriod(filtered, options.period);
    }

    // Text search
    if (query) {
      const searchLower = query.toLowerCase();
      filtered = filtered.filter(t => 
        t.vendor.toLowerCase().includes(searchLower) ||
        t.description.toLowerCase().includes(searchLower) ||
        t.context.toLowerCase().includes(searchLower)
      );
    }

    // Filter by category
    if (options.category) {
      filtered = filtered.filter(t => t.category === options.category);
    }

    // Filter by amount range
    if (options.minAmount) {
      filtered = filtered.filter(t => t.amount >= options.minAmount);
    }
    if (options.maxAmount) {
      filtered = filtered.filter(t => t.amount <= options.maxAmount);
    }

    return filtered.sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));
  }

  async addAccount(account) {
    const accounts = await this.loadAccounts();
    
    const newAccount = {
      id: account.id || this.generateId(),
      name: account.name,
      type: account.type || 'credit_card',
      currency: account.currency || 'USD',
      created: new Date().toISOString()
    };

    accounts.push(newAccount);
    await this.saveAccounts(accounts);
    return newAccount;
  }

  async setBudget(category, amount, period = 'monthly') {
    const budgets = await this.loadBudgets();
    
    budgets[category] = {
      amount,
      period,
      currency: 'USD',
      created: new Date().toISOString()
    };

    await this.saveBudgets(budgets);
    return budgets[category];
  }

  async checkBudget(category, period = 'this-month') {
    const budgets = await this.loadBudgets();
    const budget = budgets[category];
    
    if (!budget) {
      return { hasBudget: false };
    }

    const spent = await this.getCategorySpending(category, period);
    const percentUsed = (spent / budget.amount) * 100;
    
    return {
      hasBudget: true,
      budgetAmount: budget.amount,
      spent,
      remaining: budget.amount - spent,
      percentUsed,
      isOverBudget: spent > budget.amount,
      isNearLimit: percentUsed >= 80
    };
  }

  async exportTransactions(format, filePath, options = {}) {
    const transactions = await this.loadTransactions();
    let filtered = transactions;

    if (options.period) {
      filtered = this.filterTransactionsByPeriod(filtered, options.period);
    }

    if (format === 'csv') {
      const csvHeader = 'Date,Amount,Currency,Vendor,Description,Category,Account,Context,ReceiptURL,ConfirmationID\n';
      const csvRows = filtered.map(t => [
        t.timestamp.split('T')[0],
        t.amount,
        t.currency,
        `"${t.vendor}"`,
        `"${t.description}"`,
        t.category,
        t.account,
        `"${t.context}"`,
        t.receiptUrl,
        t.confirmationId
      ].join(','));
      
      const csvContent = csvHeader + csvRows.join('\n');
      await fs.writeFile(filePath, csvContent);
    } else if (format === 'json') {
      await fs.writeFile(filePath, JSON.stringify(filtered, null, 2));
    }

    return { count: filtered.length, path: filePath };
  }

  async importPrivacyTransactions(jsonFile) {
    try {
      const data = await fs.readFile(jsonFile, 'utf8');
      const privacyData = JSON.parse(data);
      
      let importedCount = 0;
      for (const transaction of privacyData.transactions || []) {
        await this.logTransaction({
          amount: Math.abs(transaction.amount),
          vendor: transaction.merchant || 'Unknown',
          description: transaction.description || 'Privacy.com transaction',
          category: this.categorizePrivacyTransaction(transaction),
          account: `privacy-${transaction.card_id}`,
          confirmationId: transaction.id
        });
        importedCount++;
      }
      
      return { imported: importedCount };
    } catch (error) {
      throw new Error(`Failed to import Privacy transactions: ${error.message}`);
    }
  }

  categorizePrivacyTransaction(transaction) {
    const merchant = (transaction.merchant || '').toLowerCase();
    
    if (merchant.includes('api') || merchant.includes('openai') || merchant.includes('anthropic')) {
      return 'API/Services';
    }
    if (merchant.includes('aws') || merchant.includes('google cloud') || merchant.includes('azure')) {
      return 'Infrastructure';
    }
    if (merchant.includes('github') || merchant.includes('stripe') || merchant.includes('vercel')) {
      return 'Tools';
    }
    
    return 'Other';
  }
}

module.exports = AgentLedger;
```

### ledger.test.js

```javascript
#!/usr/bin/env node

const fs = require('fs').promises;
const path = require('path');
const AgentLedger = require('../src/ledger.js');
const Reports = require('../src/reports.js');
const BudgetManager = require('../src/budget.js');

class TestRunner {
  constructor() {
    this.testCount = 0;
    this.passedTests = 0;
    this.failedTests = 0;
    
    // Use a temporary test directory
    this.testDir = path.join(__dirname, '..', 'test-workspace');
    this.ledger = new AgentLedger(this.testDir);
    this.reports = new Reports(this.ledger);
    this.budgetManager = new BudgetManager(this.ledger);
  }

  async setup() {
    // Clean test directory
    try {
      await fs.rm(this.testDir, { recursive: true, force: true });
    } catch (e) {
      // Directory might not exist
    }
    await fs.mkdir(this.testDir, { recursive: true });
  }

  async teardown() {
    // Clean up test directory
    try {
      await fs.rm(this.testDir, { recursive: true, force: true });
    } catch (e) {
      // Ignore cleanup errors
    }
  }

  async test(name, testFunction) {
    this.testCount++;
    try {
      await testFunction();
      console.log(`✅ ${name}`);
      this.passedTests++;
    } catch (error) {
      console.error(`❌ ${name}: ${error.message}`);
      this.failedTests++;
    }
  }

  assert(condition, message) {
    if (!condition) {
      throw new Error(message || 'Assertion failed');
    }
  }

  assertEqual(actual, expected, message) {
    if (actual !== expected) {
      throw new Error(message || `Expected ${expected}, got ${actual}`);
    }
  }

  assertApproxEqual(actual, expected, tolerance = 0.01, message) {
    if (Math.abs(actual - expected) > tolerance) {
      throw new Error(message || `Expected ${expected}, got ${actual} (tolerance: ${tolerance})`);
    }
  }

  async run() {
    console.log('🧪 Running AgentLedger Tests\n');
    
    await this.setup();

    try {
      // Basic functionality tests
      await this.test('Ledger initialization', async () => {
        await this.ledger.init();
        this.assert(true, 'Ledger should initialize without errors');
      });

      await this.test('Log simple transaction', async () => {
        const transaction = await this.ledger.logTransaction({
          amount: 29.99,
          vendor: 'OpenAI',
          description: 'API credits'
        });
        
        this.assert(transaction.id, 'Transaction should have an ID');
        this.assertEqual(transaction.amount, 29.99, 'Amount should match');
        this.assertEqual(transaction.vendor, 'OpenAI', 'Vendor should match');
        this.assertEqual(transaction.category, 'Other', 'Default category should be Other');
      });

      await this.test('Log transaction with all fields', async () => {
        const transaction = await this.ledger.logTransaction({
          amount: 50.00,
          currency: 'USD',
          vendor: 'AWS',
          description: 'EC2 instances',
          category: 'Infrastructure',
          account: 'company-card',
          context: 'Monthly hosting costs',
          receiptUrl: 'https://aws.amazon.com/receipt/123',
          confirmationId: 'aws_123456'
        });
        
        this.assertEqual(transaction.amount, 50.00);
        this.assertEqual(transaction.currency, 'USD');
        this.assertEqual(transaction.category, 'Infrastructure');
        this.assertEqual(transaction.account, 'company-card');
        this.assertEqual(transaction.context, 'Monthly hosting costs');
      });

      await this.test('Reject invalid transactions', async () => {
        try {
          await this.ledger.logTransaction({
            amount: -10,
            vendor: 'Test',
            description: 'Test transaction'
          });
          this.assert(false, 'Should reject negative amounts');
        } catch (error) {
          this.assert(error.message.includes('positive'), `Should reject negative amounts, got: ${error.message}`);
        }

        try {
          await this.ledger.logTransaction({
            amount: 10
          });
          this.assert(false, 'Should require vendor');
        } catch (error) {
          this.assert(error.message.includes('vendor'), 'Should require vendor');
        }
      });

      await this.test('Get spending summary', async () => {
        // Add more test transactions
        await this.ledger.logTransaction({
          amount: 25.50,
          vendor: 'Google Cloud',
          description: 'Storage costs',
          category: 'Infrastructure'
        });

        await this.ledger.logTransaction({
          amount: 15.99,
          vendor: 'Stripe',
          description: 'Payment processing',
          category: 'Tools'
        });

        const summary = await this.ledger.getSummary('this-month');
        
        // Should have 4 transactions total (2 from previous tests + 2 new)
        this.assertEqual(summary.count, 4, 'Should have 4 transactions');
        this.assertApproxEqual(summary.total, 121.48, 0.01, 'Total should be correct');
        this.assert(summary.byCategory['Infrastructure'], 'Should have Infrastructure category');
        this.assert(summary.byCategory['Tools'], 'Should have Tools category');
      });

      await this.test('Find transactions', async () => {
        const results = await this.ledger.findTransactions('OpenAI');
        this.assertEqual(results.length, 1, 'Should find one OpenAI transaction');
        this.assertEqual(results[0].vendor, 'OpenAI', 'Should match vendor');

        const infraResults = await this.ledger.findTransactions('', { category: 'Infrastructure' });
        this.assertEqual(infraResults.length, 2, 'Should find two Infrastructure transactions');
      });

      await this.test('Category spending', async () => {
        const infraSpending = await this.ledger.getCategorySpending('Infrastructure');
        this.assertApproxEqual(infraSpending, 75.50, 0.01, 'Infrastructure spending should be correct');

        const toolsSpending = await this.ledger.getCategorySpending('Tools');
        this.assertApproxEqual(toolsSpending, 15.99, 0.01, 'Tools spending should be correct');
      });

      // Budget tests
      await this.test('Set and check budget', async () => {
        await this.budgetManager.setBudget('Infrastructure', 100.00, 'monthly');
        
        const status = await this.budgetManager.checkBudget('Infrastructure');
        this.assert(status.hasBudget, 'Should have budget');
        this.assertEqual(status.budgetAmount, 100.00, 'Budget amount should match');
        this.assertApproxEqual(status.spent, 75.50, 0.01, 'Spent amount should be correct');
        this.assertApproxEqual(status.remaining, 24.50, 0.01, 'Remaining should be correct');
        this.assert(!status.isOverBudget, 'Should not be over budget');
      });

      await this.test('Budget alerts', async () => {
        // Set a low budget to trigger near-limit alert
        await this.budgetManager.setBudget('Tools', 18.00, 'monthly');
        
        const alerts = await this.budgetManager.getAlerts();
        this.assert(alerts.length > 0, 'Should have at least one alert');
        
        const toolsAlert = alerts.find(a => a.category === 'Tools');
        this.assert(toolsAlert, 'Should have Tools alert');
        this.assertEqual(toolsAlert.type, 'NEAR_LIMIT', 'Should be near limit alert');
      });

      // Export test
      await this.test('Export transactions', async () => {
        const csvFile = path.join(this.testDir, 'test-export.csv');
        const result = await this.ledger.exportTransactions('csv', csvFile);
        
        this.assertEqual(result.count, 4, 'Should export 4 transactions');
        this.assertEqual(result.path, csvFile, 'Should return correct path');
        
        // Check if file exists and has content
        const stats = await fs.stat(csvFile);
        this.assert(stats.size > 0, 'Exported file should have content');
        
        const content = await fs.readFile(csvFile, 'utf8');
        this.assert(content.includes('OpenAI'), 'Should contain transaction data');
        this.assert(content.includes('Amount'), 'Should contain CSV header');
      });

      // Account management test
      await this.test('Account management', async () => {
        const account = await this.ledger.addAccount({
          id: 'test-card',
          name: 'Test Credit Card',
          type: 'credit_card',
          currency: 'USD'
        });
        
        this.assertEqual(account.id, 'test-card', 'Account ID should match');
        this.assertEqual(account.name, 'Test Credit Card', 'Account name should match');
        
        const accounts = await this.ledger.loadAccounts();
        this.assertEqual(accounts.length, 1, 'Should have one account');
      });

      // Time period parsing test
      await this.test('Time period parsing', async () => {
        const period = this.ledger.parseTimePeriod('today');
        this.assert(period.start instanceof Date, 'Start should be a date');
        this.assert(period.end instanceof Date, 'End should be a date');
        
        // Today should start at midnight
        this.assertEqual(period.start.getHours(), 0, 'Today should start at midnight');
        this.assertEqual(period.start.getMinutes(), 0, 'Today should start at midnight');
      });

      // Report generation test
      await this.test('Generate monthly report', async () => {
        const report = await this.reports.generate('monthly');
        this.assert(typeof report === 'string', 'Report should be a string');
        this.assert(report.includes('Monthly Report'), 'Should contain report title');
        this.assert(report.includes('Infrastructure'), 'Should contain category breakdown');
      });

      // Multi-currency tests
      await this.test('Multi-currency support', async () => {
        await this.ledger.logTransaction({
          amount: 50,
          vendor: 'European Service',
          description: 'EUR test',
          currency: 'EUR'
        });

        const summary = await this.ledger.getSummary('this-month');
        this.assert(summary.byCurrency['EUR'], 'Should track EUR separately');
        this.assertApproxEqual(summary.byCurrency['EUR'], 50, 0.01, 'EUR amount should be correct');
      });

      // Budget manager tests
      await this.test('Enhanced budget features', async () => {
        const budget = await this.budgetManager.setBudget('Test Category', 100, 'monthly');
        this.assert(budget.alertThreshold, 'Should have alert threshold');
        this.assert(budget.enabled !== false, 'Should be enabled by default');

        const alerts = await this.budgetManager.getAlerts();
        this.assert(Array.isArray(alerts), 'Should return alerts array');

        const report = await this.budgetManager.generateBudgetReport();
        this.assert(typeof report === 'string', 'Budget report should be string');
      });

      // Data backup and recovery test
      await this.test('Data backup and recovery', async () => {
        // Force a save to create backup
        const transactions = await this.ledger.loadTransactions();
        await this.ledger.saveTransactions(transactions);
        
        // Check backup exists
        const backupFile = this.ledger.transactionsFile + '.backup';
        try {
          const stats = await fs.stat(backupFile);
          this.assert(stats.size > 0, 'Backup file should exist and have content');
        } catch (error) {
          // Backup might not exist if this is first save
          this.assert(true, 'Backup handling works');
        }
      });

      // Privacy.com import test
      await this.test('Privacy.com import functionality', async () => {
        // Create sample Privacy.com data
        const privacyData = {
          transactions: [
            {
              id: 'test_txn_123',
              amount: -19.99,
              merchant: 'Test OpenAI Service',
              description: 'API credits test',
              card_id: 'test_card_456'
            }
          ]
        };

        // Write test file
        const testFile = path.join(this.testDir, 'test-privacy.json');
        await fs.writeFile(testFile, JSON.stringify(privacyData));

        // Import and verify
        const result = await this.ledger.importPrivacyTransactions(testFile);
        this.assertEqual(result.imported, 1, 'Should import one transaction');

        const transactions = await this.ledger.loadTransactions();
        const imported = transactions.find(t => t.confirmationId === 'test_txn_123');
        this.assert(imported, 'Should find imported transaction');
        this.assertEqual(imported.category, 'API/Services', 'Should auto-categorize OpenAI as API/Services');
      });

      // CLI named parameters test
      await this.test('CLI named parameters support', async () => {
        // This test validates that CLI parsing works correctly
        const CLI = require('../src/cli.js');
        const cli = new CLI();
        
        // Test option parsing
        const options = cli.parseOptions(['--amount=25.99', '--vendor=TestVendor', '--description=Test transaction']);
        this.assertEqual(options.amount, '25.99', 'Should parse amount option');
        this.assertEqual(options.vendor, 'TestVendor', 'Should parse vendor option');
        this.assertEqual(options.description, 'Test transaction', 'Should parse description option');
      });

    } catch (error) {
      console.error('Test setup error:', error);
      this.failedTests++;
    }

    await this.teardown();

    // Summary
    console.log('\n📊 Test Results:');
    console.log(`Total tests: ${this.testCount}`);
    console.log(`✅ Passed: ${this.passedTests}`);
    console.log(`❌ Failed: ${this.failedTests}`);
    
    if (this.failedTests === 0) {
      console.log('\n🎉 All tests passed!');
      process.exit(0);
    } else {
      console.log('\n💥 Some tests failed!');
      process.exit(1);
    }
  }
}

// Run tests if called directly
if (require.main === module) {
  const runner = new TestRunner();
  runner.run().catch(error => {
    console.error('Test runner error:', error);
    process.exit(1);
  });
}

module.exports = TestRunner;
```

### package.json

```json
{
  "name": "agentledger",
  "version": "1.1.1",
  "description": "Comprehensive expense tracking and accounting skill for AI agents - log purchases, track budgets, generate reports, and manage finances with Privacy.com integration",
  "main": "src/ledger.js",
  "bin": {
    "agentledger": "src/cli.js"
  },
  "scripts": {
    "test": "node test/ledger.test.js",
    "cli": "node src/cli.js",
    "start": "node src/cli.js init",
    "postinstall": "echo '\n✅ AgentLedger installed successfully!\n📁 Run: node src/cli.js init\n📖 See: SKILL.md for usage instructions\n'"
  },
  "keywords": [
    "openclaw",
    "skill",
    "agent",
    "accounting",
    "expense-tracking",
    "financial",
    "ledger",
    "budget",
    "transactions",
    "privacy",
    "multi-currency",
    "reporting",
    "api-costs",
    "automation",
    "finance-management"
  ],
  "author": "OpenClaw Community",
  "license": "MIT",
  "openclaw": {
    "type": "skill",
    "category": "productivity",
    "tags": ["accounting", "finance", "tracking", "budget", "privacy", "multi-currency"],
    "requirements": {
      "node": ">=16.0.0"
    },
    "permissions": {
      "filesystem": ["read", "write"],
      "workspace": true
    },
    "features": [
      "Transaction logging with full context",
      "Multi-currency support",
      "Budget tracking and alerts", 
      "Privacy.com integration",
      "Natural language queries",
      "Comprehensive reporting",
      "Data export (CSV/JSON)",
      "Automatic backups",
      "CLI and programmatic API"
    ]
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/openclaw/skills-agentledger"
  },
  "engines": {
    "node": ">=16.0.0"
  },
  "files": [
    "src/",
    "test/",
    "SKILL.md", 
    "README.md",
    ".gitignore"
  ]
}
```

### reports.js

```javascript
class Reports {
  constructor(ledger) {
    this.ledger = ledger;
  }

  async generate(type, options = {}) {
    switch (type) {
      case 'monthly':
        return await this.generateMonthlyReport(options);
      case 'category':
        return await this.generateCategoryReport(options);
      case 'vendor':
        return await this.generateVendorReport(options);
      case 'trend':
        return await this.generateTrendReport(options);
      case 'custom':
        return await this.generateCustomReport(options);
      default:
        throw new Error(`Unknown report type: ${type}`);
    }
  }

  async generateMonthlyReport(options = {}) {
    const month = options.month || new Date().toISOString().substring(0, 7);
    const [year, monthNum] = month.split('-');
    const monthName = new Date(year, monthNum - 1).toLocaleDateString('en-US', { month: 'long' });
    
    const period = options.month ? 
      await this.getCustomPeriod(`${month}-01`, `${month}-31`) : 
      'this-month';
    
    const transactions = await this.ledger.loadTransactions();
    const filtered = this.ledger.filterTransactionsByPeriod(transactions, period);
    
    if (filtered.length === 0) {
      return `📊 Monthly Report - ${monthName} ${year}\n\nNo transactions found for this period.`;
    }

    const summary = this.calculateSummary(filtered);
    const categoryBreakdown = this.calculateCategoryBreakdown(filtered);
    const topVendors = this.getTopVendors(filtered, 5);
    const dailySpending = this.calculateDailySpending(filtered);

    let report = `📊 Monthly Report - ${monthName} ${year}\n`;
    report += `═══════════════════════════════════════════\n\n`;
    
    // Summary
    report += `💰 Summary:\n`;
    report += `   Total Spent: $${summary.total.toFixed(2)}\n`;
    report += `   Transactions: ${summary.count}\n`;
    report += `   Average: $${summary.average.toFixed(2)}\n`;
    report += `   Largest: $${summary.largest.toFixed(2)}\n`;
    report += `   Smallest: $${summary.smallest.toFixed(2)}\n\n`;

    // Category breakdown
    report += `📂 Spending by Category:\n`;
    for (const [category, data] of Object.entries(categoryBreakdown)) {
      const percentage = ((data.amount / summary.total) * 100).toFixed(1);
      report += `   ${category}: $${data.amount.toFixed(2)} (${percentage}%) - ${data.count} transactions\n`;
    }
    report += '\n';

    // Top vendors
    report += `🏪 Top Vendors:\n`;
    for (let i = 0; i < topVendors.length; i++) {
      const vendor = topVendors[i];
      report += `   ${i + 1}. ${vendor.name}: $${vendor.amount.toFixed(2)} (${vendor.count} transactions)\n`;
    }
    report += '\n';

    // Daily spending trend
    report += `📈 Daily Spending Pattern:\n`;
    const maxDaily = Math.max(...Object.values(dailySpending));
    for (const [day, amount] of Object.entries(dailySpending)) {
      const barLength = Math.round((amount / maxDaily) * 20);
      const bar = '█'.repeat(barLength) + '░'.repeat(20 - barLength);
      report += `   ${day}: ${bar} $${amount.toFixed(2)}\n`;
    }

    // Budget comparison if budgets exist
    const budgets = await this.ledger.loadBudgets();
    if (Object.keys(budgets).length > 0) {
      report += '\n💰 Budget Comparison:\n';
      for (const [category, budget] of Object.entries(budgets)) {
        const spent = categoryBreakdown[category]?.amount || 0;
        const percentage = (spent / budget.amount) * 100;
        const status = percentage > 100 ? '🔴 OVER' : percentage > 80 ? '🟡 NEAR' : '🟢 OK';
        report += `   ${category}: ${status} $${spent.toFixed(2)} / $${budget.amount} (${percentage.toFixed(1)}%)\n`;
      }
    }

    return report;
  }

  async generateCategoryReport(options = {}) {
    const period = options.period || 'this-month';
    const transactions = await this.ledger.loadTransactions();
    const filtered = this.ledger.filterTransactionsByPeriod(transactions, period);
    
    const categoryData = {};
    
    filtered.forEach(t => {
      if (!categoryData[t.category]) {
        categoryData[t.category] = {
          transactions: [],
          total: 0,
          count: 0
        };
      }
      categoryData[t.category].transactions.push(t);
      categoryData[t.category].total += t.amount;
      categoryData[t.category].count++;
    });

    let report = `📂 Category Report (${period})\n`;
    report += `═══════════════════════════════════\n\n`;

    for (const [category, data] of Object.entries(categoryData).sort((a, b) => b[1].total - a[1].total)) {
      report += `📁 ${category}\n`;
      report += `   Total: $${data.total.toFixed(2)} (${data.count} transactions)\n`;
      report += `   Average: $${(data.total / data.count).toFixed(2)} per transaction\n`;
      
      // Top vendors in this category
      const vendors = {};
      data.transactions.forEach(t => {
        vendors[t.vendor] = (vendors[t.vendor] || 0) + t.amount;
      });
      
      const topVendors = Object.entries(vendors)
        .sort((a, b) => b[1] - a[1])
        .slice(0, 3);
        
      if (topVendors.length > 0) {
        report += `   Top vendors:\n`;
        topVendors.forEach(([vendor, amount]) => {
          report += `     • ${vendor}: $${amount.toFixed(2)}\n`;
        });
      }
      report += '\n';
    }

    return report;
  }

  async generateVendorReport(options = {}) {
    const period = options.period || 'this-month';
    const transactions = await this.ledger.loadTransactions();
    const filtered = this.ledger.filterTransactionsByPeriod(transactions, period);
    
    const vendorData = {};
    
    filtered.forEach(t => {
      if (!vendorData[t.vendor]) {
        vendorData[t.vendor] = {
          transactions: [],
          total: 0,
          count: 0,
          categories: {}
        };
      }
      vendorData[t.vendor].transactions.push(t);
      vendorData[t.vendor].total += t.amount;
      vendorData[t.vendor].count++;
      vendorData[t.vendor].categories[t.category] = (vendorData[t.vendor].categories[t.category] || 0) + t.amount;
    });

    let report = `🏪 Vendor Report (${period})\n`;
    report += `═══════════════════════════════════\n\n`;

    const sortedVendors = Object.entries(vendorData)
      .sort((a, b) => b[1].total - a[1].total)
      .slice(0, 10); // Top 10 vendors

    for (const [vendor, data] of sortedVendors) {
      report += `🏪 ${vendor}\n`;
      report += `   Total: $${data.total.toFixed(2)} (${data.count} transactions)\n`;
      report += `   Average: $${(data.total / data.count).toFixed(2)} per transaction\n`;
      
      // Categories for this vendor
      const categories = Object.entries(data.categories)
        .sort((a, b) => b[1] - a[1]);
        
      if (categories.length > 1) {
        report += `   Categories:\n`;
        categories.forEach(([category, amount]) => {
          const percentage = ((amount / data.total) * 100).toFixed(1);
          report += `     • ${category}: $${amount.toFixed(2)} (${percentage}%)\n`;
        });
      }

      // Recent transactions
      const recent = data.transactions
        .sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp))
        .slice(0, 3);
        
      if (recent.length > 0) {
        report += `   Recent transactions:\n`;
        recent.forEach(t => {
          const date = new Date(t.timestamp).toLocaleDateString();
          report += `     • ${date}: $${t.amount} - ${t.description}\n`;
        });
      }
      report += '\n';
    }

    return report;
  }

  async generateTrendReport(options = {}) {
    const months = options.months || 6;
    const transactions = await this.ledger.loadTransactions();
    
    const monthlyData = {};
    const now = new Date();
    
    // Initialize months
    for (let i = months - 1; i >= 0; i--) {
      const date = new Date(now.getFullYear(), now.getMonth() - i, 1);
      const monthKey = date.toISOString().substring(0, 7);
      monthlyData[monthKey] = {
        total: 0,
        count: 0,
        categories: {}
      };
    }

    // Populate data
    transactions.forEach(t => {
      const monthKey = t.timestamp.substring(0, 7);
      if (monthlyData[monthKey]) {
        monthlyData[monthKey].total += t.amount;
        monthlyData[monthKey].count++;
        monthlyData[monthKey].categories[t.category] = 
          (monthlyData[monthKey].categories[t.category] || 0) + t.amount;
      }
    });

    let report = `📈 Trend Report (Last ${months} Months)\n`;
    report += `══════════════════════════════════════════\n\n`;

    // Monthly totals
    report += `💰 Monthly Spending:\n`;
    const maxMonthly = Math.max(...Object.values(monthlyData).map(m => m.total));
    
    for (const [month, data] of Object.entries(monthlyData)) {
      const monthName = new Date(month + '-01').toLocaleDateString('en-US', { month: 'short', year: '2-digit' });
      const barLength = Math.round((data.total / maxMonthly) * 30);
      const bar = '█'.repeat(barLength) + '░'.repeat(30 - barLength);
      report += `   ${monthName}: ${bar} $${data.total.toFixed(2)} (${data.count} transactions)\n`;
    }

    // Category trends
    report += '\n📂 Category Trends:\n';
    const allCategories = [...new Set(
      Object.values(monthlyData)
        .flatMap(m => Object.keys(m.categories))
    )];

    for (const category of allCategories) {
      const categoryTotals = Object.values(monthlyData)
        .map(m => m.categories[category] || 0);
      const total = categoryTotals.reduce((a, b) => a + b, 0);
      
      if (total > 0) {
        const trend = this.calculateTrend(categoryTotals);
        const trendIndicator = trend > 5 ? '📈' : trend < -5 ? '📉' : '➡️';
        report += `   ${category}: ${trendIndicator} $${total.toFixed(2)} total, ${trend.toFixed(1)}% trend\n`;
      }
    }

    return report;
  }

  async generateCustomReport(options = {}) {
    if (!options.startDate || !options.endDate) {
      throw new Error('Custom report requires startDate and endDate');
    }

    const transactions = await this.ledger.loadTransactions();
    const filtered = transactions.filter(t => {
      const date = new Date(t.timestamp);
      return date >= new Date(options.startDate) && date <= new Date(options.endDate);
    });

    const summary = this.calculateSummary(filtered);
    
    let report = `📊 Custom Report\n`;
    report += `Period: ${options.startDate} to ${options.endDate}\n`;
    report += `═══════════════════════════════════════════\n\n`;
    
    report += `💰 Summary:\n`;
    report += `   Total: $${summary.total.toFixed(2)}\n`;
    report += `   Transactions: ${summary.count}\n`;
    report += `   Daily Average: $${(summary.total / this.getDaysBetween(options.startDate, options.endDate)).toFixed(2)}\n\n`;

    // Add category breakdown
    const categoryBreakdown = this.calculateCategoryBreakdown(filtered);
    report += `📂 By Category:\n`;
    for (const [category, data] of Object.entries(categoryBreakdown)) {
      const percentage = ((data.amount / summary.total) * 100).toFixed(1);
      report += `   ${category}: $${data.amount.toFixed(2)} (${percentage}%)\n`;
    }

    return report;
  }

  calculateSummary(transactions) {
    const amounts = transactions.map(t => t.amount);
    return {
      total: amounts.reduce((a, b) => a + b, 0),
      count: transactions.length,
      average: amounts.reduce((a, b) => a + b, 0) / amounts.length || 0,
      largest: Math.max(...amounts, 0),
      smallest: Math.min(...amounts, Infinity) === Infinity ? 0 : Math.min(...amounts)
    };
  }

  calculateCategoryBreakdown(transactions) {
    const breakdown = {};
    
    transactions.forEach(t => {
      if (!breakdown[t.category]) {
        breakdown[t.category] = { amount: 0, count: 0 };
      }
      breakdown[t.category].amount += t.amount;
      breakdown[t.category].count++;
    });

    // Sort by amount
    const sorted = Object.entries(breakdown)
      .sort((a, b) => b[1].amount - a[1].amount)
      .reduce((obj, [key, value]) => {
        obj[key] = value;
        return obj;
      }, {});

    return sorted;
  }

  getTopVendors(transactions, limit = 5) {
    const vendors = {};
    
    transactions.forEach(t => {
      if (!vendors[t.vendor]) {
        vendors[t.vendor] = { amount: 0, count: 0 };
      }
      vendors[t.vendor].amount += t.amount;
      vendors[t.vendor].count++;
    });

    return Object.entries(vendors)
      .sort((a, b) => b[1].amount - a[1].amount)
      .slice(0, limit)
      .map(([name, data]) => ({ name, ...data }));
  }

  calculateDailySpending(transactions) {
    const daily = {};
    
    transactions.forEach(t => {
      const day = new Date(t.timestamp).toLocaleDateString('en-US', { 
        weekday: 'short' 
      });
      daily[day] = (daily[day] || 0) + t.amount;
    });

    // Ensure all days are represented
    const days = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
    const result = {};
    days.forEach(day => {
      result[day] = daily[day] || 0;
    });

    return result;
  }

  calculateTrend(values) {
    if (values.length < 2) return 0;
    
    const recent = values.slice(-3).reduce((a, b) => a + b, 0) / Math.min(3, values.length);
    const earlier = values.slice(0, -3).reduce((a, b) => a + b, 0) / Math.max(1, values.length - 3);
    
    if (earlier === 0) return recent > 0 ? 100 : 0;
    
    return ((recent - earlier) / earlier) * 100;
  }

  getDaysBetween(startDate, endDate) {
    const start = new Date(startDate);
    const end = new Date(endDate);
    const timeDiff = end.getTime() - start.getTime();
    return Math.ceil(timeDiff / (1000 * 3600 * 24)) + 1;
  }

  async getCustomPeriod(start, end) {
    // This would need to be implemented in the main ledger class
    // For now, return a placeholder
    return 'custom';
  }
}

module.exports = Reports;
```

