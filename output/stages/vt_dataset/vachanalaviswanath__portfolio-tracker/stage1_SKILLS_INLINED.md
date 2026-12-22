---
name: portfolio-tracker
description: Automates live portfolio tracking and analysis using browser automation on Yahoo Finance. Fetches real-time prices for Vish's 27 stocks/ETFs + 4 cryptos, updates portfolio-tracker.md, generates performance summaries, winners/losers, rebalancing suggestions, and market news. Use for: portfolio value checks, performance analysis, daily/heartbeat updates, averaging opportunities, or when user mentions stocks, portfolio, investments, or market updates.
---

# Portfolio Tracker

## Quick Start
Run `portfolio update` or ask \"update my portfolio\" to fetch live prices via browser and generate analysis.

## Workflow
1. **Read holdings** from `references/portfolio-holdings.md`
2. **Browser automation**: Attach Chrome extension (profile=open-claw-chrome) to Yahoo Finance
3. **Fetch prices**: Snapshot ticker pages or portfolio view
4. **Update portfolio-tracker.md** with new values/performance
5. **Generate analysis**: Winners/losers, total value, suggestions

## Update Portfolio
```
1. browser action=tabs profile=open-claw-chrome (attach Yahoo Finance tab)
2. For each ticker in holdings:
   - browser navigate https://finance.yahoo.com/quote/[TICKER]
   - browser snapshot refs=aria (extract price, change, %change)
3. Parse snapshots, calculate values (shares * price)
4. edit portfolio-tracker.md with new table
5. Add analysis section (winners/losers, market summary)
```

**Crypto**: Use https://finance.yahoo.com/quote/BTC-USD etc.

## Analysis Patterns
- **Winners/Losers**: Top 5 +5% / -5%
- **Concentration Risk**: Flag if any position >15% total
- **Market Context**: S&P500/Nasdaq from ^GSPC/^IXIC snapshots
- **Suggestions**: Beaten-down positions (< -5% today)

## Structuring This Skill

[TODO: Choose the structure that best fits this skill's purpose. Common patterns:

**1. Workflow-Based** (best for sequential processes)
- Works well when there are clear step-by-step procedures
- Example: DOCX skill with "Workflow Decision Tree" -> "Reading" -> "Creating" -> "Editing"
- Structure: ## Overview -> ## Workflow Decision Tree -> ## Step 1 -> ## Step 2...

**2. Task-Based** (best for tool collections)
- Works well when the skill offers different operations/capabilities
- Example: PDF skill with "Quick Start" -> "Merge PDFs" -> "Split PDFs" -> "Extract Text"
- Structure: ## Overview -> ## Quick Start -> ## Task Category 1 -> ## Task Category 2...

**3. Reference/Guidelines** (best for standards or specifications)
- Works well for brand guidelines, coding standards, or requirements
- Example: Brand styling with "Brand Guidelines" -> "Colors" -> "Typography" -> "Features"
- Structure: ## Overview -> ## Guidelines -> ## Specifications -> ## Usage...

**4. Capabilities-Based** (best for integrated systems)
- Works well when the skill provides multiple interrelated features
- Example: Product Management with "Core Capabilities" -> numbered capability list
- Structure: ## Overview -> ## Core Capabilities -> ### 1. Feature -> ### 2. Feature...

Patterns can be mixed and matched as needed. Most skills combine patterns (e.g., start with task-based, add workflow for complex operations).

Delete this entire "Structuring This Skill" section when done - it's just guidance.]

## [TODO: Replace with the first main section based on chosen structure]

[TODO: Add content here. See examples in existing skills:
- Code samples for technical skills
- Decision trees for complex workflows
- Concrete examples with realistic user requests
- References to scripts/templates/references as needed]

## Resources

### references/portfolio-holdings.md
Vish's exact holdings (shares/amounts). Update manually when buying/selling.

### scripts/update-portfolio.py
Parses holdings, processes browser data (future: full automation).

## [Additional Markdown]

### references/portfolio-holdings.md

# Vish's Portfolio Holdings

## Stocks & ETFs (27 positions)
```
TSLA: 30.18 shares
CVNA: 25.00 shares
NVDA: 40.11 shares
RIVN: 483.54 shares
META: 5.12 shares
NFLX: 33.45 shares
AMZN: 10.00 shares
AAPL: 7.49 shares
AMD: 8.82 shares
TSM: 4.79 shares
GOOGL: 4.03 shares
CMG: 33.06 shares
F: 71.32 shares
UNH: 3.04 shares
SNOW: 4.87 shares
VOO: 0.97 shares
VOOG: 34.54 shares
AXP: 4.74 shares
TTD: 11.00 shares
HOOD: 3.00 shares
RGTI: 12.00 shares
KLAR: 14.00 shares
KITT: 166.00 shares
GPRO: 227.57 shares
CAR: 0.63 shares
OPK: 1.00 shares
MSFT: 1.03 shares
```

## Crypto (4 positions)
```
BTC: 0.0164
ETH: 1.0141
DOGE: 27,088.22
SHIB: 20,068,122.52
```

**Target Allocation (optional):** Update here if you have preferred weights (e.g., Tech 40%, Crypto 10%).

**Last Manual Update:** 2026-02-05


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vachanalaviswanath",
  "slug": "portfolio-tracker",
  "displayName": "Portfolio Tracker",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1770329528165,
    "commit": "https://github.com/clawdbot/skills/commit/807be6287f608917cfc6846cee097790b894ee12"
  },
  "history": []
}
```

### scripts/update-portfolio.py

```python
#!/usr/bin/env python3
import re
import sys
from datetime import datetime
import os

# Read holdings from references/portfolio-holdings.md
with open(os.path.join(os.path.dirname(__file__), '../references/portfolio-holdings.md'), 'r') as f:
    holdings_text = f.read()

# Parse tickers and shares (simple regex)
stocks = re.findall(r'([A-Z]+):\\s*([0-9.]+)', holdings_text)
crypto = re.findall(r'([A-Z]+):\\s*([0-9.]+)', holdings_text, re.MULTILINE)

print('Holdings parsed. Ready for browser data input.')
print('stocks:', stocks[:5])  # Sample
print('crypto:', crypto)
```

