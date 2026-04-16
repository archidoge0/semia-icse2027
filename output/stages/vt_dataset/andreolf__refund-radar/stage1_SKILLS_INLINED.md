---
name: refund-radar
description: Scan bank statements to detect recurring charges, flag suspicious transactions, and draft refund requests with interactive HTML reports.
---

# refund-radar

Scan bank statements to detect recurring charges, flag suspicious transactions, identify duplicates and fees, draft refund request templates, and generate an interactive HTML audit report.

## Triggers

- "scan my bank statement for refunds"
- "analyze my credit card transactions"
- "find recurring charges in my statement"
- "check for duplicate or suspicious charges"
- "help me dispute a charge"
- "generate a refund request"
- "audit my subscriptions"

## Workflow

### 1. Get Transaction Data

Ask user for bank/card CSV export or pasted text. Common sources:

- Apple Card: Wallet → Card Balance → Export
- Chase: Accounts → Download activity → CSV
- Mint: Transactions → Export
- Any bank: Download as CSV from transaction history

Or accept pasted text format:
```
2026-01-03 Spotify -11.99 USD
2026-01-15 Salary +4500 USD
```

### 2. Parse and Normalize

Run the parser on their data:

```bash
python -m refund_radar analyze --csv statement.csv --month 2026-01
```

Or for pasted text:
```bash
python -m refund_radar analyze --stdin --month 2026-01 --default-currency USD
```

The parser auto-detects:
- Delimiter (comma, semicolon, tab)
- Date format (YYYY-MM-DD, DD/MM/YYYY, MM/DD/YYYY)
- Amount format (single column or debit/credit)
- Currency

### 3. Review Recurring Charges

Tool identifies recurring subscriptions by:
- Same merchant >= 2 times in 90 days
- Similar amounts (within 5% or $2)
- Consistent cadence (weekly, monthly, yearly)
- Known subscription keywords (Netflix, Spotify, etc.)

Output shows:
- Merchant name
- Average amount and cadence
- Last charge date
- Next expected charge

### 4. Flag Suspicious Charges

Tool automatically flags:

| Flag Type | Trigger | Severity |
|-----------|---------|----------|
| Duplicate | Same merchant + amount within 2 days | HIGH |
| Amount Spike | > 1.8x baseline, delta > $25 | HIGH |
| New Merchant | First time + amount > $30 | MEDIUM |
| Fee-like | Keywords (FEE, ATM, OVERDRAFT) + > $3 | LOW |
| Currency Anomaly | Unusual currency or DCC | LOW |

### 5. Clarify with User

For flagged items, ask in batches of 5-10:

- Is this charge legitimate?
- Should I mark this merchant as expected?
- Do you want a refund template for this?

Update state based on answers:
```bash
python -m refund_radar mark-expected --merchant "Costco"
python -m refund_radar mark-recurring --merchant "Netflix"
```

### 6. Generate HTML Report

Report saved to `~/.refund_radar/reports/YYYY-MM.html`

Copy [template.html](assets/template.html) structure. Sections:
- **Summary**: Transaction count, total spent, recurring count, flagged count
- **Recurring Charges**: Table with merchant, amount, cadence, next expected
- **Unexpected Charges**: Flagged items with severity and reason
- **Duplicates**: Same-day duplicate charges
- **Fee-like Charges**: ATM fees, FX fees, service charges
- **Refund Templates**: Ready-to-copy email/chat/dispute messages

Features:
- Privacy toggle (blur merchant names)
- Dark/light mode
- Collapsible sections
- Copy buttons on templates
- Auto-hide empty sections

### 7. Draft Refund Requests

For each flagged charge, generate three template types:
- **Email**: Formal refund request
- **Chat**: Quick message for live support
- **Dispute**: Bank dispute form text

Three tone variants each:
- Concise (default)
- Firm (assertive)
- Friendly (polite)

Templates include:
- Merchant name and date
- Charge amount
- Dispute reason based on flag type
- Placeholders for card last 4, reference number

**Important**: No apostrophes in any generated text.

## CLI Reference

```bash
# Analyze statement
python -m refund_radar analyze --csv file.csv --month 2026-01

# Analyze from stdin
python -m refund_radar analyze --stdin --month 2026-01 --default-currency CHF

# Mark merchant as expected
python -m refund_radar mark-expected --merchant "Amazon"

# Mark merchant as recurring
python -m refund_radar mark-recurring --merchant "Netflix"

# List expected merchants
python -m refund_radar expected

# Reset learned state
python -m refund_radar reset-state

# Export month data
python -m refund_radar export --month 2026-01 --out data.json
```

## Files Written

| Path | Purpose |
|------|---------|
| `~/.refund_radar/state.json` | Learned preferences, merchant history |
| `~/.refund_radar/reports/YYYY-MM.html` | Interactive audit report |
| `~/.refund_radar/reports/YYYY-MM.json` | Raw analysis data |

## Privacy

- **No network calls.** Everything runs locally.
- **No external APIs.** No Plaid, no cloud services.
- **Your data stays on your machine.**
- **Privacy toggle in reports.** Blur merchant names with one click.

## Requirements

- Python 3.9+
- No external dependencies

## Repository

https://github.com/andreolf/refund-radar

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to refund-radar will be documented in this file.

## [1.0.0] - 2026-01-26

### Added

- Initial release
- CSV parser with auto-detection of delimiter, date format, and amount format
- Text parser for pasted transaction data
- Recurring charge detection (frequency, amount similarity, cadence, subscription keywords)
- Unexpected charge detection:
  - New merchant (first time + amount > $30)
  - Amount spike (> 1.8x baseline, delta > $25)
  - Duplicate (same merchant + amount within 2 days)
  - Fee-like (ATM, overdraft, service fees > $3)
  - Currency anomaly (unusual currency or DCC indicator)
  - Missing refund (disputed charge without reversal in 14 days)
- Refund template generation (email, chat, bank dispute)
- Three tone variants (concise, firm, friendly)
- Interactive HTML report with:
  - Dark/light mode toggle
  - Privacy blur toggle
  - Collapsible sections
  - Copy-to-clipboard for templates
  - Auto-hide empty sections
- Persistent state storage (~/.refund_radar/state.json)
- CLI commands: analyze, mark-expected, mark-recurring, expected, reset-state, export
- Local-first, privacy-first: no network calls, no external APIs

### PUBLISH.md

# refund-radar

## Metadata

- **Name**: refund-radar
- **Version**: 1.0.0
- **Author**: andreolf
- **Repository**: https://github.com/andreolf/refund-radar
- **License**: MIT

## Description

Local-first bank statement auditor that detects recurring charges, flags suspicious transactions, and drafts ready-to-send refund request templates. Generates interactive HTML reports with privacy toggle.

## Tags

- finance
- bank
- statement
- refund
- subscription
- audit
- privacy
- local-first

## Features

- Parse CSV and text bank statements with auto-detection
- Detect recurring subscriptions with cadence estimation
- Flag duplicates, amount spikes, new merchants, fees
- Generate ready-to-send refund templates (email, chat, dispute)
- Interactive HTML reports with dark/light mode
- Privacy toggle to blur merchant names
- Persistent state for learning preferences
- Zero external dependencies

## Workflow Summary

1. User provides bank statement (CSV or pasted text)
2. Tool parses and normalizes transactions
3. Detects recurring charges automatically
4. Flags suspicious/unexpected charges
5. Asks clarifying questions in batches
6. Generates interactive HTML report
7. Drafts refund request templates
8. Learns from user decisions for future runs

## Requirements

- Python 3.9+
- No external packages required

## Privacy

All processing happens locally. No network calls. No external APIs.

## Screenshots

Report shows:
- Summary cards with totals
- Recurring charges table with next expected dates
- Flagged transactions with severity badges
- Copy-to-clipboard refund templates
- Dark mode and privacy blur toggle

### references/detection-rules.md

# Detection Rules Reference

## Recurring Charge Detection

A charge is considered recurring if:

### Frequency Rules
- Same normalized merchant appears >= 2 times in last 90 days
- Amounts are similar within `max(2.00, 0.05 * abs(amount))`
- Cadence matches one of:
  - Weekly: 5-9 days between charges
  - Monthly: 25-35 days between charges
  - Yearly: 330-400 days between charges

### Subscription Keywords
Automatic recurring detection for these merchants:
- NETFLIX, SPOTIFY, APPLE.COM/BILL, GOOGLE, ICLOUD
- ADOBE, MICROSOFT, DROPBOX, NOTION, SLACK
- OPENAI, CHATGPT, GITHUB, FIGMA
- HULU, DISNEY, HBO, PARAMOUNT, PEACOCK
- YOUTUBE, TWITCH, PATREON, SUBSTACK, MEDIUM
- ZOOM, ATLASSIAN, JIRA, ASANA, MONDAY
- AWS, AZURE, DIGITALOCEAN, HEROKU, VERCEL
- CANVA, GRAMMARLY, LASTPASS, 1PASSWORD
- NORDVPN, EXPRESSVPN, AUDIBLE, KINDLE
- PELOTON, STRAVA, HEADSPACE, CALM, DUOLINGO

## Unexpected Charge Detection

### 1. New Merchant (MEDIUM severity)
- First time seeing this merchant in history
- AND `abs(amount) > 30`
- Not in known recurring list

### 2. Amount Spike (HIGH severity)
- `abs(amount) > baseline * 1.8`
- AND `(amount - baseline) > 25`
- Baseline = average of last 20 charges from same merchant

### 3. Duplicate (HIGH severity)
- Same normalized merchant name
- Same amount (exact match)
- Within 0-2 days of each other

### 4. Fee-like (LOW severity)
- Description contains keywords:
  - FEE, COMMISSION, FX, ATM, OVERDRAFT, LATE
  - PENALTY, SERVICE CHARGE, MAINTENANCE
  - ANNUAL FEE, MONTHLY FEE, INTEREST
  - FINANCE CHARGE, CASH ADVANCE
  - FOREIGN TRANSACTION, WIRE TRANSFER
  - INSUFFICIENT FUNDS, NSF, RETURNED ITEM
- AND `abs(amount) > 3`

### 5. Currency Anomaly (LOW/MEDIUM severity)
- Transaction currency differs from main account currency
- Currency appears <= 2 times in statement
- MEDIUM if DCC indicators present:
  - DCC, DYNAMIC CURRENCY, CONVERSION FEE
  - EXCHANGE RATE, CURRENCY CONVERSION

### 6. Missing Refund (MEDIUM severity)
- Description contains dispute keywords:
  - DISPUTE, CHARGEBACK, UNAUTHORIZED, FRAUD
- No matching positive amount within 14 days
- Charge amount > 50

## Merchant Normalization

### Prefixes Removed
- POS, DEBIT, CREDIT, ACH, WIRE, CHECK
- PURCHASE, PAYMENT, TRANSFER, DEPOSIT
- CARD, VISA, MC, MASTERCARD, AMEX
- SQ *, SQUARE *, PAYPAL *, STRIPE, VENMO
- TST*, SP, DD

### Suffixes Removed
- Transaction IDs (6+ digit sequences)
- Reference numbers (REF #...)
- Location info (State + ZIP)
- Trailing asterisks and dashes

### Output
- Title case for readability
- Collapsed whitespace

### references/refund-templates.md

# Refund Template Reference

Templates are generated for HIGH and MEDIUM severity flags only.
All templates avoid apostrophes per spec.

## Template Types

### Email
Full formal email with subject line. Best for:
- First contact with merchant
- Documentation trail
- Larger amounts

### Chat
Short message for live support. Best for:
- Quick resolution
- Real-time support
- Smaller amounts

### Dispute
Formal bank dispute form text. Best for:
- Unauthorized charges
- Failed merchant resolution
- Fraud cases

## Tone Variants

### Concise (default)
- Direct and professional
- States facts clearly
- Requests action politely

### Firm
- Assertive language
- References consumer rights
- Sets deadlines
- Mentions escalation options

### Friendly
- Warm and polite
- Assumes good faith
- Asks for help
- Thanks in advance

## Template Placeholders

Templates include these placeholders for user to fill:

| Placeholder | Description |
|------------|-------------|
| `[YOUR NAME]` | Customer name |
| `[CARD ENDING IN XXXX]` | Last 4 digits of card |
| `[YOUR PHONE NUMBER]` | Contact phone |
| `[IF AVAILABLE]` | Reference number if known |

## Reason Text by Flag Type

### Duplicate
> This appears to be a duplicate charge. I was charged twice for the same transaction.

### Amount Spike
> This charge is significantly higher than my usual charges with this merchant. I believe there may be a billing error.

### New Merchant
> I do not recognize this merchant and did not authorize this transaction.

### Fee-like
> This fee was not disclosed or agreed upon. I am requesting a refund of this charge.

### Currency Anomaly
> This transaction was processed in an unexpected currency. I may have been subject to unauthorized currency conversion.

### Missing Refund
> I previously disputed this charge but have not received the refund. I am following up on this matter.

## Dispute Categories

| Flag Type | Dispute Category |
|-----------|-----------------|
| Duplicate | Duplicate Transaction |
| Amount Spike | Incorrect Amount Charged |
| New Merchant | Unauthorized Transaction / Fraud |
| Fee-like | Unauthorized Fee |
| Currency Anomaly | Currency/Conversion Error |
| Missing Refund | Refund Not Received |

## Example Email (Concise)

```
Subject: Refund Request - $29.99 charge on January 12, 2026

Hello,

I am requesting a refund for the following transaction:

Merchant: Amazon
Amount: $29.99
Date: January 12, 2026

Reason: This appears to be a duplicate charge. I was charged twice for the same transaction.

Please process this refund at your earliest convenience.

Thank you.
```

## Example Chat (Firm)

```
I need to dispute a charge immediately. $29.99 from Amazon on January 12, 2026. This is a duplicate charge. I need this refunded today or I will file a formal dispute.
```

## Example Dispute (Friendly)

```
Hi,

I would like to file a dispute for a charge on my account.

Here are the details:
- Merchant: Amazon
- Amount: $29.99
- Date: January 12, 2026
- My card ends in: [XXXX]

Reason for dispute: Duplicate Transaction

What happened: This appears to be a duplicate charge. I was charged twice for the same transaction.

I would appreciate it if you could look into this and help me get a refund. Please let me know if you need any additional information from me.

Thank you for your help!

[YOUR NAME]
[YOUR PHONE NUMBER]
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "andreolf",
  "slug": "refund-radar",
  "displayName": "Refund Radar",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769454098863,
    "commit": "https://github.com/clawdbot/skills/commit/a7327eee1d08a3c6cf34c4113bb834625438713f"
  },
  "history": []
}
```

### assets/template.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Refund Radar | {{MONTH}} Statement Audit</title>
    <style>
        :root {
            --bg-primary: #0d1117;
            --bg-secondary: #161b22;
            --bg-tertiary: #21262d;
            --text-primary: #e6edf3;
            --text-secondary: #8b949e;
            --text-muted: #6e7681;
            --accent: #58a6ff;
            --accent-hover: #79b8ff;
            --success: #3fb950;
            --warning: #d29922;
            --danger: #f85149;
            --border: #30363d;
            --shadow: rgba(0, 0, 0, 0.4);
            --font-mono: "SF Mono", "Fira Code", "JetBrains Mono", monospace;
            --font-sans: "Inter", -apple-system, BlinkMacSystemFont, sans-serif;
        }

        .light-mode {
            --bg-primary: #ffffff;
            --bg-secondary: #f6f8fa;
            --bg-tertiary: #eaeef2;
            --text-primary: #1f2328;
            --text-secondary: #656d76;
            --text-muted: #8c959f;
            --accent: #0969da;
            --accent-hover: #0550ae;
            --success: #1a7f37;
            --warning: #9a6700;
            --danger: #cf222e;
            --border: #d0d7de;
            --shadow: rgba(0, 0, 0, 0.1);
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: var(--font-sans);
            background: var(--bg-primary);
            color: var(--text-primary);
            line-height: 1.6;
            min-height: 100vh;
        }

        .container {
            max-width: 1100px;
            margin: 0 auto;
            padding: 2rem;
        }

        header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 2rem;
            padding-bottom: 1.5rem;
            border-bottom: 1px solid var(--border);
        }

        .logo {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }

        .logo-icon {
            font-size: 1.75rem;
        }

        h1 {
            font-size: 1.5rem;
            font-weight: 600;
            letter-spacing: -0.02em;
        }

        .month-badge {
            font-size: 0.875rem;
            color: var(--text-secondary);
            font-weight: 400;
            margin-left: 0.5rem;
        }

        .controls {
            display: flex;
            gap: 0.75rem;
        }

        .btn {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.5rem 1rem;
            border: 1px solid var(--border);
            border-radius: 6px;
            background: var(--bg-secondary);
            color: var(--text-primary);
            font-size: 0.875rem;
            cursor: pointer;
            transition: all 0.15s ease;
        }

        .btn:hover {
            background: var(--bg-tertiary);
            border-color: var(--text-muted);
        }

        .btn-icon {
            font-size: 1rem;
        }

        /* Summary Cards */
        .summary-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1rem;
            margin-bottom: 2rem;
        }

        .summary-card {
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-radius: 8px;
            padding: 1.25rem;
        }

        .summary-label {
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--text-muted);
            margin-bottom: 0.25rem;
        }

        .summary-value {
            font-size: 1.75rem;
            font-weight: 600;
            font-family: var(--font-mono);
        }

        .summary-value.danger { color: var(--danger); }
        .summary-value.warning { color: var(--warning); }
        .summary-value.success { color: var(--success); }
        .summary-value.accent { color: var(--accent); }

        /* Sections */
        .section {
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-radius: 8px;
            margin-bottom: 1.5rem;
            overflow: hidden;
        }

        .section.hidden {
            display: none;
        }

        .section-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1rem 1.25rem;
            background: var(--bg-tertiary);
            cursor: pointer;
            user-select: none;
            transition: background 0.15s ease;
        }

        .section-header:hover {
            background: var(--border);
        }

        .section-title {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            font-weight: 600;
            font-size: 0.9375rem;
        }

        .section-count {
            background: var(--bg-primary);
            color: var(--text-secondary);
            padding: 0.125rem 0.5rem;
            border-radius: 10px;
            font-size: 0.75rem;
            font-weight: 500;
        }

        .section-toggle {
            color: var(--text-muted);
            font-size: 0.875rem;
            transition: transform 0.2s ease;
        }

        .section.collapsed .section-toggle {
            transform: rotate(-90deg);
        }

        .section.collapsed .section-content {
            display: none;
        }

        .section-content {
            padding: 0;
        }

        /* Transaction Table */
        .tx-table {
            width: 100%;
            border-collapse: collapse;
        }

        .tx-table th,
        .tx-table td {
            padding: 0.875rem 1.25rem;
            text-align: left;
            border-bottom: 1px solid var(--border);
        }

        .tx-table th {
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--text-muted);
            font-weight: 500;
            background: var(--bg-secondary);
        }

        .tx-table tr:last-child td {
            border-bottom: none;
        }

        .tx-table tr:hover td {
            background: var(--bg-tertiary);
        }

        .tx-date {
            font-family: var(--font-mono);
            font-size: 0.8125rem;
            color: var(--text-secondary);
            white-space: nowrap;
        }

        .tx-merchant {
            font-weight: 500;
        }

        .tx-merchant.blurred {
            filter: blur(5px);
            user-select: none;
        }

        .tx-amount {
            font-family: var(--font-mono);
            font-weight: 500;
            text-align: right;
            white-space: nowrap;
        }

        .tx-amount.negative {
            color: var(--danger);
        }

        .tx-amount.positive {
            color: var(--success);
        }

        .tx-cadence {
            font-size: 0.8125rem;
            color: var(--text-muted);
        }

        .tx-next {
            font-size: 0.8125rem;
            color: var(--text-secondary);
            font-family: var(--font-mono);
        }

        /* Severity Badge */
        .severity {
            display: inline-flex;
            align-items: center;
            gap: 0.375rem;
            padding: 0.25rem 0.625rem;
            border-radius: 4px;
            font-size: 0.75rem;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.03em;
        }

        .severity.high {
            background: rgba(248, 81, 73, 0.15);
            color: var(--danger);
        }

        .severity.medium {
            background: rgba(210, 153, 34, 0.15);
            color: var(--warning);
        }

        .severity.low {
            background: rgba(139, 148, 158, 0.15);
            color: var(--text-secondary);
        }

        .tx-reason {
            font-size: 0.8125rem;
            color: var(--text-secondary);
            max-width: 300px;
        }

        /* Action Buttons */
        .tx-actions {
            display: flex;
            gap: 0.5rem;
            justify-content: flex-end;
        }

        .action-btn {
            display: inline-flex;
            align-items: center;
            gap: 0.375rem;
            padding: 0.375rem 0.75rem;
            border: 1px solid var(--border);
            border-radius: 4px;
            background: transparent;
            color: var(--accent);
            font-size: 0.75rem;
            cursor: pointer;
            transition: all 0.15s ease;
            white-space: nowrap;
        }

        .action-btn:hover {
            background: var(--accent);
            color: var(--bg-primary);
            border-color: var(--accent);
        }

        .action-btn.copied {
            background: var(--success);
            border-color: var(--success);
            color: white;
        }

        /* Refund Templates */
        .template-card {
            padding: 1.25rem;
            border-bottom: 1px solid var(--border);
        }

        .template-card:last-child {
            border-bottom: none;
        }

        .template-header {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            margin-bottom: 1rem;
        }

        .template-meta {
            display: flex;
            flex-direction: column;
            gap: 0.25rem;
        }

        .template-merchant {
            font-weight: 600;
            font-size: 1rem;
        }

        .template-merchant.blurred {
            filter: blur(5px);
            user-select: none;
        }

        .template-details {
            font-size: 0.8125rem;
            color: var(--text-secondary);
            font-family: var(--font-mono);
        }

        .template-tabs {
            display: flex;
            gap: 0.5rem;
            margin-bottom: 1rem;
        }

        .template-tab {
            padding: 0.375rem 0.75rem;
            border: 1px solid var(--border);
            border-radius: 4px;
            background: transparent;
            color: var(--text-secondary);
            font-size: 0.75rem;
            cursor: pointer;
            transition: all 0.15s ease;
        }

        .template-tab.active {
            background: var(--accent);
            border-color: var(--accent);
            color: var(--bg-primary);
        }

        .template-content {
            position: relative;
            background: var(--bg-primary);
            border: 1px solid var(--border);
            border-radius: 6px;
            padding: 1rem;
            font-family: var(--font-mono);
            font-size: 0.8125rem;
            line-height: 1.7;
            white-space: pre-wrap;
        }

        .template-copy {
            position: absolute;
            top: 0.75rem;
            right: 0.75rem;
        }

        /* Footer */
        footer {
            text-align: center;
            padding: 2rem;
            color: var(--text-muted);
            font-size: 0.8125rem;
        }

        footer a {
            color: var(--accent);
            text-decoration: none;
        }

        footer a:hover {
            text-decoration: underline;
        }

        /* Empty state */
        .empty-state {
            padding: 3rem;
            text-align: center;
            color: var(--text-muted);
        }

        .empty-state-icon {
            font-size: 2.5rem;
            margin-bottom: 1rem;
            opacity: 0.5;
        }

        /* Responsive */
        @media (max-width: 768px) {
            .container {
                padding: 1rem;
            }

            header {
                flex-direction: column;
                gap: 1rem;
                align-items: flex-start;
            }

            .controls {
                width: 100%;
            }

            .btn {
                flex: 1;
                justify-content: center;
            }

            .summary-grid {
                grid-template-columns: repeat(2, 1fr);
            }

            .tx-table {
                font-size: 0.875rem;
            }

            .tx-table th,
            .tx-table td {
                padding: 0.75rem;
            }

            .tx-reason {
                max-width: 150px;
            }
        }

        /* Print styles */
        @media print {
            .controls, .action-btn, .template-copy {
                display: none !important;
            }

            .section.collapsed .section-content {
                display: block !important;
            }

            body {
                background: white;
                color: black;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <div class="logo">
                <span class="logo-icon">📡</span>
                <h1>Refund Radar<span class="month-badge">{{MONTH}}</span></h1>
            </div>
            <div class="controls">
                <button class="btn" onclick="togglePrivacy()" id="privacyBtn">
                    <span class="btn-icon">👁</span>
                    <span id="privacyLabel">Hide Names</span>
                </button>
                <button class="btn" onclick="toggleTheme()">
                    <span class="btn-icon" id="themeIcon">☀️</span>
                    <span id="themeLabel">Light</span>
                </button>
            </div>
        </header>

        <!-- Summary -->
        <div class="summary-grid">
            <div class="summary-card">
                <div class="summary-label">Total Transactions</div>
                <div class="summary-value accent">{{TOTAL_TRANSACTIONS}}</div>
            </div>
            <div class="summary-card">
                <div class="summary-label">Total Spent</div>
                <div class="summary-value danger">{{TOTAL_SPENT}}</div>
            </div>
            <div class="summary-card">
                <div class="summary-label">Recurring</div>
                <div class="summary-value warning">{{RECURRING_COUNT}}</div>
            </div>
            <div class="summary-card">
                <div class="summary-label">Flagged</div>
                <div class="summary-value danger">{{FLAGGED_COUNT}}</div>
            </div>
        </div>

        <!-- Recurring Charges -->
        <div class="section {{RECURRING_HIDDEN}}" id="recurring-section">
            <div class="section-header" onclick="toggleSection('recurring-section')">
                <div class="section-title">
                    <span>🔄</span>
                    Recurring Charges
                    <span class="section-count">{{RECURRING_COUNT}}</span>
                </div>
                <span class="section-toggle">▼</span>
            </div>
            <div class="section-content">
                <table class="tx-table">
                    <thead>
                        <tr>
                            <th>Merchant</th>
                            <th>Amount</th>
                            <th>Cadence</th>
                            <th>Last Charge</th>
                            <th>Next Expected</th>
                        </tr>
                    </thead>
                    <tbody>
                        {{RECURRING_ROWS}}
                    </tbody>
                </table>
            </div>
        </div>

        <!-- Unexpected Charges -->
        <div class="section {{UNEXPECTED_HIDDEN}}" id="unexpected-section">
            <div class="section-header" onclick="toggleSection('unexpected-section')">
                <div class="section-title">
                    <span>⚠️</span>
                    Unexpected Charges
                    <span class="section-count">{{UNEXPECTED_COUNT}}</span>
                </div>
                <span class="section-toggle">▼</span>
            </div>
            <div class="section-content">
                <table class="tx-table">
                    <thead>
                        <tr>
                            <th>Date</th>
                            <th>Merchant</th>
                            <th>Amount</th>
                            <th>Severity</th>
                            <th>Reason</th>
                            <th></th>
                        </tr>
                    </thead>
                    <tbody>
                        {{UNEXPECTED_ROWS}}
                    </tbody>
                </table>
            </div>
        </div>

        <!-- Duplicates -->
        <div class="section {{DUPLICATES_HIDDEN}}" id="duplicates-section">
            <div class="section-header" onclick="toggleSection('duplicates-section')">
                <div class="section-title">
                    <span>📋</span>
                    Duplicates
                    <span class="section-count">{{DUPLICATES_COUNT}}</span>
                </div>
                <span class="section-toggle">▼</span>
            </div>
            <div class="section-content">
                <table class="tx-table">
                    <thead>
                        <tr>
                            <th>Date</th>
                            <th>Merchant</th>
                            <th>Amount</th>
                            <th>Reason</th>
                            <th></th>
                        </tr>
                    </thead>
                    <tbody>
                        {{DUPLICATES_ROWS}}
                    </tbody>
                </table>
            </div>
        </div>

        <!-- Fee-like Charges -->
        <div class="section {{FEES_HIDDEN}}" id="fees-section">
            <div class="section-header" onclick="toggleSection('fees-section')">
                <div class="section-title">
                    <span>💸</span>
                    Fee-like Charges
                    <span class="section-count">{{FEES_COUNT}}</span>
                </div>
                <span class="section-toggle">▼</span>
            </div>
            <div class="section-content">
                <table class="tx-table">
                    <thead>
                        <tr>
                            <th>Date</th>
                            <th>Merchant</th>
                            <th>Amount</th>
                            <th>Reason</th>
                            <th></th>
                        </tr>
                    </thead>
                    <tbody>
                        {{FEES_ROWS}}
                    </tbody>
                </table>
            </div>
        </div>

        <!-- Refund Templates -->
        <div class="section {{TEMPLATES_HIDDEN}}" id="templates-section">
            <div class="section-header" onclick="toggleSection('templates-section')">
                <div class="section-title">
                    <span>✉️</span>
                    Refund Request Templates
                    <span class="section-count">{{TEMPLATES_COUNT}}</span>
                </div>
                <span class="section-toggle">▼</span>
            </div>
            <div class="section-content">
                {{TEMPLATE_CARDS}}
            </div>
        </div>

        <!-- Needs Review -->
        <div class="section {{REVIEW_HIDDEN}}" id="review-section">
            <div class="section-header" onclick="toggleSection('review-section')">
                <div class="section-title">
                    <span>🔍</span>
                    Needs Review
                    <span class="section-count">{{REVIEW_COUNT}}</span>
                </div>
                <span class="section-toggle">▼</span>
            </div>
            <div class="section-content">
                <table class="tx-table">
                    <thead>
                        <tr>
                            <th>Date</th>
                            <th>Merchant</th>
                            <th>Amount</th>
                            <th>Reason</th>
                        </tr>
                    </thead>
                    <tbody>
                        {{REVIEW_ROWS}}
                    </tbody>
                </table>
            </div>
        </div>

        <footer>
            Generated by <a href="https://clawdhub.com">refund-radar</a> • {{GENERATED_AT}}
        </footer>
    </div>

    <script>
        // Data injected by Python
        const reportData = {{REPORT_DATA_JSON}};

        // Privacy toggle
        let privacyMode = false;
        function togglePrivacy() {
            privacyMode = !privacyMode;
            document.querySelectorAll('.tx-merchant, .template-merchant').forEach(el => {
                el.classList.toggle('blurred', privacyMode);
            });
            document.getElementById('privacyLabel').textContent = privacyMode ? 'Show Names' : 'Hide Names';
        }

        // Theme toggle
        function toggleTheme() {
            document.body.classList.toggle('light-mode');
            const isLight = document.body.classList.contains('light-mode');
            document.getElementById('themeIcon').textContent = isLight ? '🌙' : '☀️';
            document.getElementById('themeLabel').textContent = isLight ? 'Dark' : 'Light';
            localStorage.setItem('refund-radar-theme', isLight ? 'light' : 'dark');
        }

        // Load saved theme
        if (localStorage.getItem('refund-radar-theme') === 'light') {
            document.body.classList.add('light-mode');
            document.getElementById('themeIcon').textContent = '🌙';
            document.getElementById('themeLabel').textContent = 'Dark';
        }

        // Section collapse
        function toggleSection(sectionId) {
            document.getElementById(sectionId).classList.toggle('collapsed');
        }

        // Copy to clipboard
        function copyTemplate(btn, templateId) {
            const content = document.getElementById(templateId).textContent;
            navigator.clipboard.writeText(content).then(() => {
                btn.classList.add('copied');
                btn.innerHTML = '✓ Copied';
                setTimeout(() => {
                    btn.classList.remove('copied');
                    btn.innerHTML = '📋 Copy';
                }, 2000);
            });
        }

        function copyRefundRequest(btn, merchant, amount, date) {
            const template = `Hello,

I am writing to request a refund for a charge on my account.

Merchant: ${merchant}
Amount: ${amount}
Date: ${date}

I did not authorize this transaction and request a full refund.

Please confirm receipt of this request and provide a timeline for resolution.

Thank you.`;
            navigator.clipboard.writeText(template).then(() => {
                btn.classList.add('copied');
                btn.innerHTML = '✓';
                setTimeout(() => {
                    btn.classList.remove('copied');
                    btn.innerHTML = '📋';
                }, 2000);
            });
        }

        // Template tab switching
        function switchTemplate(cardId, tone) {
            const card = document.getElementById(cardId);
            card.querySelectorAll('.template-tab').forEach(tab => {
                tab.classList.toggle('active', tab.dataset.tone === tone);
            });
            card.querySelectorAll('.template-content').forEach(content => {
                content.style.display = content.dataset.tone === tone ? 'block' : 'none';
            });
        }
    </script>
</body>
</html>
```

