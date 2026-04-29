---
name: nova-net-worth
description: Query your Nova Net Worth financial data — net worth, accounts, goals, spending, transactions, AI insights, and health score. Use when the user asks about their finances, money, net worth, account balances, financial goals, spending habits, budget, savings, investments, debt, transactions, or financial health. Requires NOVA_API_KEY environment variable (API key from app.novanetworth.com → Settings → Integrations).
metadata:
  openclaw:
    requires:
      env:
        - NOVA_API_KEY
---

# Nova Net Worth API Skill

Query your complete financial picture from Nova Net Worth via the Agent API v1.

## Setup

Set the `NOVA_API_KEY` environment variable with your Nova API key:
```bash
export NOVA_API_KEY=nova_your_key_here
```

Generate your API key at: **app.novanetworth.com → Settings → Integrations**
Requires SuperNova ($19.99/mo) or Galaxy (enterprise) subscription.

## Quick Start

For any "how are my finances?" or daily briefing question, use the composite endpoint:
```bash
node scripts/nova-api.js briefing --pretty
```

## Available Commands

Run `scripts/nova-api.js` with a subcommand:

```bash
# Full financial briefing (RECOMMENDED — one call gets everything)
node scripts/nova-api.js briefing
node scripts/nova-api.js briefing --pretty    # Human-readable format

# Net worth summary
node scripts/nova-api.js summary

# All accounts with balances, grouped by type
node scripts/nova-api.js accounts

# Recent transactions with filtering
node scripts/nova-api.js transactions
node scripts/nova-api.js transactions --days 7 --limit 20
node scripts/nova-api.js transactions --category FOOD_AND_DRINK
node scripts/nova-api.js transactions --account acct_123
node scripts/nova-api.js transactions --since 2026-02-20T00:00:00Z  # Delta polling

# Financial goals with progress
node scripts/nova-api.js goals

# Monthly spending by category
node scripts/nova-api.js spending
node scripts/nova-api.js spending --months 3

# AI-generated financial insights
node scripts/nova-api.js insights

# Net worth trend over time
node scripts/nova-api.js history
node scripts/nova-api.js history --days 90

# Financial health score breakdown
node scripts/nova-api.js health
```

All commands support `--pretty` for human-readable output or `--json` (default) for raw JSON.

## When to Use Which Endpoint

| User Question | Command | Why |
|---|---|---|
| "How are my finances?" / "Financial update" | `briefing` | Everything in one call |
| "What's my net worth?" | `summary` | Quick headline number |
| "Show my accounts" / "How much in savings?" | `accounts` | All accounts with balances |
| "What did I spend on food?" / "Recent purchases" | `transactions --category FOOD_AND_DRINK` | Filterable transaction list |
| "Monthly spending breakdown" | `spending` | Categories with comparison |
| "Am I on track for my goals?" | `goals` | Progress tracking |
| "Any financial insights?" | `insights` | AI recommendations |
| "Net worth trend this year" | `history --days 365` | Historical snapshots |
| "How's my financial health?" | `health` | Score with recommendations |

## Response Format

All responses: `{ success: true, data: {...}, meta: { requestId, timestamp } }`

Money values are in **cents** (integer) with a `currency` field. Divide by 100 for display.
Example: `45840017` = `$458,400.17`

## Transaction Categories (Plaid)

Common categories for filtering: `FOOD_AND_DRINK`, `RENT_AND_UTILITIES`, `TRANSPORTATION`, `GENERAL_MERCHANDISE`, `TRANSFER_OUT`, `TRANSFER_IN`, `LOAN_PAYMENTS`, `ENTERTAINMENT`, `PERSONAL_CARE`, `MEDICAL`, `TRAVEL`, `INCOME`, `UNCATEGORIZED`

## Rate Limits

- SuperNova: 100 requests/hour
- Galaxy: 1,000 requests/hour
- Headers: `X-RateLimit-Remaining` shows remaining calls

## Delta Polling

For efficient monitoring, use `--since` with the timestamp of your last request:
```bash
node scripts/nova-api.js transactions --since 2026-02-25T12:00:00Z
```
This returns only new transactions since that time, minimizing data transfer.

## Environment

- `NOVA_API_KEY` (required) — Your Nova API key starting with `nova_`. Generate at app.novanetworth.com → Settings → Integrations.
- `NOVA_API_URL` (optional) — API base URL, defaults to `https://app.novanetworth.com`

## API Documentation

- OpenAPI spec: https://app.novanetworth.com/api-docs/openapi.yaml
- Interactive docs: https://novanetworth.com/api-docs
- AI plugin: https://novanetworth.com/.well-known/ai-plugin.json

## [Additional Markdown]

### references/api-docs.md

# Nova Net Worth Public API v1 — Reference

## Base URL
`https://app.novanetworth.com/api/v1/agent`

## Authentication
All requests require an API key in the Authorization header:
```
Authorization: Bearer nova_your_key_here
```

Generate API keys at: Settings → Integrations in your Nova dashboard.
Requires SuperNova ($19.99/mo) or Galaxy (enterprise) subscription.

## Endpoints

### GET /briefing ⭐ (Recommended)
Complete financial snapshot in a single call. Use for "how are my finances?" queries.

Response:
```json
{
  "success": true,
  "data": {
    "user": { "firstName": "Jesse", "subscriptionTier": "GALAXY", "currency": "USD" },
    "netWorth": { "current": 65063889, "previousMonth": 65272195, "change": -208306, "currency": "USD" },
    "spending": { "currentMonth": 14320857, "previousMonth": 7134804, "changePercent": 100.7, "currency": "USD" },
    "topAccounts": [
      { "id": "acct_1", "name": "Brokerage", "type": "INVESTMENT", "balance": 25400000, "currency": "USD", "mask": "****1234" }
    ],
    "goals": [
      { "id": "goal_1", "name": "Emergency Fund", "targetAmount": 2500000, "currentAmount": 1825000, "progressPercent": 73.0, "status": "on_track" }
    ],
    "healthScore": { "score": 69, "grade": "C" },
    "insights": [
      { "id": "ins_1", "type": "celebration", "title": "Amazing Savings Rate", "recommendation": "..." }
    ],
    "accountCount": 10
  },
  "meta": { "requestId": "req_abc123", "timestamp": "2026-02-25T18:31:41.138Z" }
}
```
Combines summary, top accounts, goals, spending, health, and insights. One call for a full briefing.

### GET /summary
Net worth headline numbers.

Response:
```json
{
  "success": true,
  "data": {
    "user": { "firstName": "Jesse" },
    "netWorth": { "amount": 65063889, "currency": "USD" },
    "monthOverMonthChange": { "amount": -208306, "currency": "USD" },
    "accountCount": 34,
    "subscriptionTier": "GALAXY",
    "financialHealthScore": 69,
    "lastSyncTime": "2026-02-25T12:00:00Z"
  },
  "meta": { "requestId": "req_abc123", "timestamp": "..." }
}
```

### GET /accounts
All financial accounts with balances, grouped by type.

Response:
```json
{
  "success": true,
  "data": {
    "accounts": [
      {
        "id": "acct_123",
        "name": "Checking Account",
        "type": "CHECKING",
        "institution": "Chase",
        "currentBalance": 1234500,
        "currency": "USD",
        "isActive": true,
        "mask": "****4567",
        "group": "depository"
      }
    ],
    "groupedByType": {
      "depository": [...],
      "investment": [...]
    }
  }
}
```
Groups: depository, investment, loan, credit, property, vehicle, crypto, other.

### GET /transactions
Recent transactions with filtering and delta polling.

Query params:
- `days` (1-90, default 30) — lookback window (ignored if `since` is set)
- `limit` (1-100, default 50) — max results
- `category` (string) — filter by Plaid category (e.g. FOOD_AND_DRINK)
- `account` (string) — filter by account ID
- `since` (ISO date) — delta polling: only transactions after this timestamp

Response:
```json
{
  "success": true,
  "data": {
    "transactions": [
      {
        "id": "txn_123",
        "name": "Starbucks",
        "merchant": "Starbucks",
        "amount": 575,
        "currency": "USD",
        "date": "2026-02-25T14:30:00.000Z",
        "pending": false,
        "category": "FOOD_AND_DRINK",
        "categoryDetail": "FOOD_AND_DRINK_COFFEE",
        "account": { "id": "acct_1", "name": "Checking", "type": "CHECKING" }
      }
    ],
    "count": 1,
    "filters": { "days": 30, "since": null, "limit": 50, "category": null, "account": null }
  }
}
```

### GET /goals
Financial goals with progress tracking.

Response:
```json
{
  "success": true,
  "data": {
    "goals": [
      {
        "id": "goal_123",
        "name": "Emergency Fund",
        "targetAmount": 2500000,
        "currentAmount": 1825000,
        "progressPercent": 73.0,
        "targetDate": "2026-08-01T00:00:00.000Z",
        "status": "on_track"
      }
    ]
  }
}
```
Status values: `on_track`, `overdue`, `completed`.

### GET /spending?months=1
Monthly spending by category.

Query params:
- `months` (1-12, default 1)

Response:
```json
{
  "success": true,
  "data": {
    "months": 1,
    "currency": "USD",
    "total": 485000,
    "byCategory": [
      { "category": "FOOD_AND_DRINK", "amount": 84700 },
      { "category": "RENT_AND_UTILITIES", "amount": 150000 }
    ],
    "comparisonToPreviousPeriod": {
      "previousTotal": 462000,
      "changeAmount": 23000,
      "changePercent": 4.98
    }
  }
}
```

### GET /insights
AI-generated financial insights.

Response:
```json
{
  "success": true,
  "data": {
    "insights": [
      {
        "id": "ins_123",
        "type": "celebration",
        "title": "Amazing Savings Rate",
        "recommendation": "Your savings rate is exceptional. Keep it up!",
        "createdAt": "2026-02-24T09:00:00.000Z"
      }
    ]
  }
}
```

### GET /net-worth/history?days=30
Net worth snapshots over time.

Query params:
- `days` (1-365, default 30)

Response:
```json
{
  "success": true,
  "data": {
    "days": 30,
    "history": [
      {
        "date": "2026-02-25T00:00:00.000Z",
        "netWorth": 65063889,
        "totalAssets": 79100000,
        "totalLiabilities": 14036111,
        "currency": "USD"
      }
    ]
  }
}
```

### GET /health-score
Financial health score with component breakdown.

Response:
```json
{
  "success": true,
  "data": {
    "totalScore": 69,
    "grade": "C",
    "breakdown": {
      "netWorthGrowth": { "score": 100, "weight": 0.25 },
      "debtToAssetRatio": { "score": 45, "weight": 0.2 },
      "creditUtilization": { "score": 78, "weight": 0.15 },
      "emergencyFund": { "score": 30, "weight": 0.2 },
      "savingsRate": { "score": 90, "weight": 0.2 }
    },
    "insights": ["Your net worth growth is excellent!"],
    "recommendations": ["Build emergency fund to cover 6 months"],
    "hasBureauCreditScore": false
  }
}
```

## Rate Limits

| Tier | Limit | Window |
|------|-------|--------|
| SuperNova ($19.99/mo) | 100 requests | per hour |
| Galaxy (Enterprise) | 1,000 requests | per hour |

Response headers:
- `X-RateLimit-Limit` — Max requests per window
- `X-RateLimit-Remaining` — Remaining requests
- `X-RateLimit-Reset` — Unix timestamp when window resets
- `Retry-After` — Seconds to wait (on 429 only)

## Error Codes

| HTTP Status | Code | Meaning |
|-------------|------|---------|
| 401 | UNAUTHORIZED | Invalid, expired, or missing API key |
| 403 | FORBIDDEN | Key lacks permission for this endpoint |
| 429 | RATE_LIMITED | Too many requests, check Retry-After |
| 500 | INTERNAL_SERVER_ERROR | Server error, try again later |

## Money Values

All monetary values are in **cents** (integer). Divide by 100 for dollars.
Example: `45840017` = `$458,400.17`

Always check the `currency` field (default: `USD`).

## Permissions

| Permission | Endpoints | Default |
|------------|-----------|---------|
| canReadNetWorth | summary, briefing, insights, net-worth/history, health-score | ✅ On |
| canReadAccounts | accounts | ✅ On |
| canReadGoals | goals | ✅ On |
| canReadBudgets | spending, transactions | ❌ Off |

## Transaction Categories

Common Plaid categories for filtering:
`FOOD_AND_DRINK`, `RENT_AND_UTILITIES`, `TRANSPORTATION`, `GENERAL_MERCHANDISE`,
`TRANSFER_OUT`, `TRANSFER_IN`, `LOAN_PAYMENTS`, `ENTERTAINMENT`, `PERSONAL_CARE`,
`MEDICAL`, `TRAVEL`, `INCOME`, `UNCATEGORIZED`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jessewunderlich",
  "slug": "nova-net-worth",
  "displayName": "Nova Net Worth",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1772048587584,
    "commit": "https://github.com/openclaw/skills/commit/3c5b24a7789a9f91b2e7cc8efa642c31c09c46fe"
  },
  "history": []
}
```

### scripts/nova-api.js

```javascript
#!/usr/bin/env node

/**
 * Nova Net Worth API Client
 *
 * Query your financial data from Nova Net Worth.
 * Requires: NOVA_API_KEY environment variable
 *
 * Usage:
 *   node nova-api.js <command> [options]
 *
 * Commands:
 *   briefing             Full financial snapshot (recommended for "how are my finances?")
 *   summary              Net worth, MoM change, health score
 *   accounts             All accounts with balances
 *   transactions         Recent transactions (filterable)
 *   goals                Financial goals with progress
 *   spending [--months]  Monthly spending by category
 *   insights             AI-generated financial insights
 *   history [--days]     Net worth trend over time
 *   health               Financial health score breakdown
 *
 * Options:
 *   --months N           Months of spending data (1-12)
 *   --days N             Days of history (1-365)
 *   --limit N            Max transactions (1-100)
 *   --category CAT       Filter transactions by Plaid category
 *   --account ID         Filter transactions by account ID
 *   --since ISO_DATE     Delta polling — only transactions after this date
 *   --pretty             Human-readable formatted output
 *   --json               Raw JSON output (default)
 */

const https = require('https');
const http = require('http');

const API_KEY = process.env.NOVA_API_KEY;
const BASE_URL = process.env.NOVA_API_URL || 'https://app.novanetworth.com';

if (!API_KEY) {
  console.error(JSON.stringify({
    success: false,
    error: {
      code: 'MISSING_API_KEY',
      message: 'Set NOVA_API_KEY environment variable. Get your key at app.novanetworth.com → Settings → Integrations'
    }
  }, null, 2));
  process.exit(1);
}

if (!API_KEY.startsWith('nova_')) {
  console.error(JSON.stringify({
    success: false,
    error: {
      code: 'INVALID_API_KEY',
      message: 'API key must start with "nova_". Get your key at app.novanetworth.com → Settings → Integrations'
    }
  }, null, 2));
  process.exit(1);
}

// Parse CLI args
const args = process.argv.slice(2);
const command = args.find(a => !a.startsWith('--'));
const pretty = args.includes('--pretty');

function parseFlag(flag, defaultValue) {
  const idx = args.indexOf(flag);
  if (idx === -1 || idx + 1 >= args.length) return defaultValue;
  return args[idx + 1];
}

function parseIntFlag(flag, defaultValue) {
  const val = parseFlag(flag, null);
  if (val === null) return defaultValue;
  return parseInt(val, 10) || defaultValue;
}

// Map commands to API paths
const ENDPOINTS = {
  briefing: '/api/v1/agent/briefing',
  summary: '/api/v1/agent/summary',
  accounts: '/api/v1/agent/accounts',
  transactions: () => {
    const params = new URLSearchParams();
    const days = parseIntFlag('--days', 30);
    const limit = parseIntFlag('--limit', 50);
    const category = parseFlag('--category', null);
    const account = parseFlag('--account', null);
    const since = parseFlag('--since', null);
    if (since) params.set('since', since);
    else params.set('days', String(days));
    params.set('limit', String(limit));
    if (category) params.set('category', category);
    if (account) params.set('account', account);
    return `/api/v1/agent/transactions?${params}`;
  },
  goals: '/api/v1/agent/goals',
  spending: () => {
    const months = parseIntFlag('--months', 1);
    return `/api/v1/agent/spending?months=${months}`;
  },
  insights: '/api/v1/agent/insights',
  history: () => {
    const days = parseIntFlag('--days', 30);
    return `/api/v1/agent/net-worth/history?days=${days}`;
  },
  health: '/api/v1/agent/health-score',
};

if (!command || !ENDPOINTS[command]) {
  console.error(`Usage: nova-api.js <command> [options]

Commands:
  briefing             Full financial snapshot (recommended first call)
  summary              Net worth, MoM change, health score
  accounts             All accounts with balances
  transactions         Recent transactions (filterable)
  goals                Financial goals with progress
  spending [--months]  Monthly spending by category (default: 1)
  insights             AI-generated financial insights
  history [--days]     Net worth trend over time (default: 30)
  health               Financial health score breakdown

Options:
  --months N           Months of spending data (1-12)
  --days N             Days of history/transactions (1-365/90)
  --limit N            Max transactions to return (1-100, default: 50)
  --category CAT       Filter transactions by Plaid category
  --account ID         Filter transactions by account ID
  --since ISO_DATE     Only transactions after this date
  --pretty             Human-readable output
  --json               Raw JSON output (default)`);
  process.exit(1);
}

// ---- Pretty formatters ----

function centsToMoney(cents, currency = 'USD') {
  const dollars = (cents / 100).toLocaleString('en-US', {
    style: 'currency',
    currency,
    minimumFractionDigits: 0,
    maximumFractionDigits: 0,
  });
  return dollars;
}

function signedMoney(cents, currency = 'USD') {
  const prefix = cents >= 0 ? '+' : '';
  return prefix + centsToMoney(cents, currency);
}

function formatDate(iso) {
  if (!iso) return 'N/A';
  return new Date(iso).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });
}

function prettyBriefing(data) {
  const lines = [];
  lines.push(`💰 ${data.user.firstName}'s Financial Briefing`);
  lines.push('─'.repeat(40));
  lines.push(`Net Worth:     ${centsToMoney(data.netWorth.current, data.netWorth.currency)}`);
  lines.push(`  vs Last Mo:  ${signedMoney(data.netWorth.change, data.netWorth.currency)}`);
  lines.push(`Spending:      ${centsToMoney(data.spending.currentMonth, data.spending.currency)} this month`);
  if (data.spending.changePercent !== null) {
    const arrow = data.spending.changePercent > 0 ? '↑' : data.spending.changePercent < 0 ? '↓' : '→';
    lines.push(`  vs Last Mo:  ${arrow} ${Math.abs(data.spending.changePercent)}%`);
  }
  lines.push(`Health Score:  ${data.healthScore.score}/100 (${data.healthScore.grade})`);
  lines.push(`Accounts:      ${data.accountCount}`);
  lines.push('');

  if (data.topAccounts.length > 0) {
    lines.push('📊 Top Accounts');
    for (const a of data.topAccounts.slice(0, 5)) {
      lines.push(`  ${a.name.padEnd(25)} ${centsToMoney(a.balance, a.currency).padStart(12)}`);
    }
    lines.push('');
  }

  if (data.goals.length > 0) {
    lines.push('🎯 Goals');
    for (const g of data.goals) {
      const bar = '█'.repeat(Math.round(g.progressPercent / 5)) + '░'.repeat(20 - Math.round(g.progressPercent / 5));
      lines.push(`  ${g.name}: ${bar} ${g.progressPercent}%`);
    }
    lines.push('');
  }

  if (data.insights.length > 0) {
    lines.push('💡 Insights');
    for (const i of data.insights) {
      lines.push(`  • ${i.title}`);
      if (i.recommendation) lines.push(`    → ${i.recommendation}`);
    }
  }

  return lines.join('\n');
}

function prettySummary(data) {
  return [
    `Net Worth: ${centsToMoney(data.netWorth.amount, data.netWorth.currency)}`,
    `Change:    ${signedMoney(data.monthOverMonthChange.amount, data.monthOverMonthChange.currency)}`,
    `Accounts:  ${data.accountCount}`,
    `Health:    ${data.financialHealthScore}/100`,
    `Tier:      ${data.subscriptionTier}`,
    `Last Sync: ${data.lastSyncTime ? formatDate(data.lastSyncTime) : 'N/A'}`,
  ].join('\n');
}

function prettyAccounts(data) {
  const lines = [`📊 ${data.accounts.length} Accounts\n`];
  for (const [group, accts] of Object.entries(data.groupedByType)) {
    lines.push(`${group.toUpperCase()}`);
    for (const a of accts) {
      const status = a.isActive ? '' : ' (inactive)';
      lines.push(`  ${a.name.padEnd(30)} ${centsToMoney(a.currentBalance, a.currency).padStart(12)}${status}`);
    }
    lines.push('');
  }
  return lines.join('\n');
}

function prettyTransactions(data) {
  const lines = [`📋 ${data.count} Transactions\n`];
  for (const tx of data.transactions) {
    const date = formatDate(tx.date);
    const pending = tx.pending ? ' (pending)' : '';
    lines.push(`  ${date}  ${(tx.merchant || tx.name).padEnd(25)} ${centsToMoney(tx.amount, tx.currency).padStart(10)}  ${tx.category}${pending}`);
  }
  return lines.join('\n');
}

function prettySpending(data) {
  const lines = [`💸 Spending — ${data.months} month(s)\n`];
  lines.push(`Total: ${centsToMoney(data.total, data.currency)}`);
  if (data.comparisonToPreviousPeriod.changePercent !== null) {
    const arrow = data.comparisonToPreviousPeriod.changePercent > 0 ? '↑' : '↓';
    lines.push(`vs Previous: ${arrow} ${Math.abs(data.comparisonToPreviousPeriod.changePercent)}%\n`);
  }
  for (const c of data.byCategory) {
    lines.push(`  ${c.category.padEnd(30)} ${centsToMoney(c.amount, data.currency).padStart(10)}`);
  }
  return lines.join('\n');
}

function prettyHealth(data) {
  const lines = [`❤️ Financial Health: ${data.totalScore}/100 (${data.grade})\n`];
  for (const [key, val] of Object.entries(data.breakdown)) {
    const label = key.replace(/([A-Z])/g, ' $1').trim();
    lines.push(`  ${label.padEnd(25)} ${val.score}/100 (weight: ${(val.weight * 100).toFixed(0)}%)`);
  }
  if (data.recommendations?.length > 0) {
    lines.push('\n📋 Recommendations');
    for (const r of data.recommendations) {
      lines.push(`  • ${r}`);
    }
  }
  return lines.join('\n');
}

const PRETTY_FORMATTERS = {
  briefing: prettyBriefing,
  summary: prettySummary,
  accounts: prettyAccounts,
  transactions: prettyTransactions,
  spending: prettySpending,
  health: prettyHealth,
};

// ---- Request ----

const endpoint = typeof ENDPOINTS[command] === 'function'
  ? ENDPOINTS[command]()
  : ENDPOINTS[command];

const fullUrl = `${BASE_URL}${endpoint}`;
const parsed = new URL(fullUrl);

const options = {
  hostname: parsed.hostname,
  port: parsed.port || (parsed.protocol === 'https:' ? 443 : 80),
  path: parsed.pathname + parsed.search,
  method: 'GET',
  headers: {
    'Authorization': `Bearer ${API_KEY}`,
    'Accept': 'application/json',
    'User-Agent': 'nova-openclaw-skill/1.1.0',
  },
};

const client = parsed.protocol === 'https:' ? https : http;

const req = client.request(options, (res) => {
  let data = '';
  res.on('data', (chunk) => { data += chunk; });
  res.on('end', () => {
    const remaining = res.headers['x-ratelimit-remaining'];
    const limit = res.headers['x-ratelimit-limit'];
    if (remaining !== undefined) {
      process.stderr.write(`Rate limit: ${remaining}/${limit} remaining\n`);
    }

    try {
      const json = JSON.parse(data);

      if (pretty && json.success && json.data && PRETTY_FORMATTERS[command]) {
        console.log(PRETTY_FORMATTERS[command](json.data));
      } else {
        console.log(JSON.stringify(json, null, 2));
      }

      process.exit(res.statusCode >= 400 ? 1 : 0);
    } catch {
      console.error(`HTTP ${res.statusCode}: ${data}`);
      process.exit(1);
    }
  });
});

req.on('error', (err) => {
  console.error(JSON.stringify({
    success: false,
    error: {
      code: 'NETWORK_ERROR',
      message: err.message,
    }
  }, null, 2));
  process.exit(1);
});

req.setTimeout(30000, () => {
  req.destroy();
  console.error(JSON.stringify({
    success: false,
    error: {
      code: 'TIMEOUT',
      message: 'Request timed out after 30 seconds',
    }
  }, null, 2));
  process.exit(1);
});

req.end();
```

