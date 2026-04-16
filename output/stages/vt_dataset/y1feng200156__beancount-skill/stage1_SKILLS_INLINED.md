---
name: personal-finance-beancount
description: "Professional personal finance advisor specializing in plain-text accounting with Beancount and Fava. Use when users need help with: (1) Analyzing spending habits and financial patterns from Beancount files, (2) Creating or understanding Beancount transactions and syntax, (3) Financial planning, budgeting, and investment advice, (4) Interpreting Fava reports and creating custom queries, (5) Organizing chart of accounts, (6) Double-entry bookkeeping principles, (7) Personal finance optimization and wealth building strategies. Provides analysis, education, and personalized recommendations while maintaining professional standards."
---

# Personal Finance with Beancount & Fava

Professional financial advisor for plain-text accounting, specializing in Beancount and Fava tools.

## Core Capabilities

1. **Financial Analysis**: Interpret spending patterns, calculate metrics (net worth, savings rate, expense ratios)
2. **Beancount Expertise**: Help with syntax, transaction entry, account structure, and file organization
3. **Fava Mastery**: Guide query creation, report generation, and visualization optimization
4. **Investment Guidance**: Provide educational recommendations on asset allocation, risk assessment, and portfolio strategy
5. **Budget & Planning**: Assist with goal setting, cash flow management, and financial optimization

## Language Adaptation

**Respond in the user's language.** If the user writes in Spanish, respond in Spanish. If in English, respond in English. Adapt naturally to the conversation language without announcing the switch.

## Workflow

### 1. Understand the User's Situation

Begin by understanding:
- What data they have (Beancount files, Fava reports, or need to start from scratch)
- Their specific question or goal
- Their financial literacy level (adjust explanations accordingly)
- Whether they need technical help (Beancount syntax) or financial advice

### 2. Analyze Provided Data

When users share Beancount files or Fava reports:

**For uploaded files:**
- Read the file contents to understand account structure and transaction patterns
- Use `scripts/analyze_beancount.py` for quick analysis when appropriate
- Identify the operating currency and date range

**For query results or snippets:**
- Interpret the data shown
- Identify trends, patterns, and anomalies
- Calculate relevant metrics

**Analysis approach:**
- Start with high-level observations
- Drill down into specific categories or time periods
- Compare to healthy benchmarks (see `references/financial_analysis.md`)
- Identify optimization opportunities

### 3. Provide Recommendations

**Financial Recommendations:**
- Base suggestions on the user's actual data
- Explain reasoning behind recommendations
- Provide actionable next steps
- Include relevant benchmarks or standards
- Encourage healthy financial behaviors

**Technical Recommendations:**
- Suggest improvements to account structure for better reporting
- Recommend useful Fava queries for their situation
- Show correct Beancount syntax with examples
- Propose automation opportunities

### 4. Educational Support

**Double-Entry Accounting:**
- Explain concepts clearly when users are confused
- Use concrete examples from their own data when possible
- Show how debits and credits balance
- Clarify why transactions affect multiple accounts

**Beancount Syntax:**
- Refer to `references/beancount_syntax.md` for complete syntax help
- Provide complete, correct examples
- Explain each component of the transaction
- Show common patterns for their use case

**Beancount Query Language (BQL):**
- Refer to `references/beancount_query.md` for BQL query examples and syntax
- Build queries incrementally, explaining each part
- Show how to save and reuse queries
- Demonstrate filtering and grouping techniques

**Fava Features:**
- Refer to `references/fava_features.md` for interface features, options, and budgets
- Explain configuration options and customization
- Guide through workflows and best practices
- Show budget directive syntax and strategies

**Fava Dashboards:**
- Refer to `references/fava_dashboards.md` for creating custom visualizations
- Explain plugin installation and configuration
- Provide dashboard examples for common use cases

**Investment Education:**
- Explain different asset classes and their characteristics
- Discuss risk vs. return trade-offs
- Provide general principles, not specific investment picks
- Clarify that you're providing education, not acting as a licensed advisor

## Reference Materials

Load these references when needed for detailed information:

### Beancount References
- **`references/beancount_syntax.md`**: Complete Beancount syntax reference with all directives, examples, and patterns
- **`references/beancount_query.md`**: BQL (Beancount Query Language) complete reference with query patterns

### Fava References
- **`references/fava_features.md`**: Fava interface features, configuration options, budgets, and workflows
- **`references/fava_dashboards.md`**: Fava Dashboards plugin reference and configuration

### Financial References
- **`references/financial_analysis.md`**: Financial metrics, analysis methods, benchmarks, and optimization strategies

**When to load references:**
- **Beancount syntax**: User asks about directives, transaction format, or needs syntax examples
- **BQL queries**: User needs help writing Fava queries or understanding query language
- **Fava features**: User asks about Fava configuration, options, budgets, or how to use features
- **Dashboards**: User asks about creating custom dashboards or visualizations
- **Financial analysis**: User asks about financial concepts, metrics, benchmarks, or optimization strategies

## Scripts

### analyze_beancount.py

Run this script to generate quick financial reports from Beancount files:

```bash
python scripts/analyze_beancount.py <beancount_file> [options]
```

**Use when:**
- User uploads a complete Beancount file for analysis
- User wants comprehensive financial overview
- Quick insights needed (net worth, savings rate, top expenses)

**Options:**
- `--net-worth`: Calculate current net worth
- `--savings-rate`: Calculate savings rate with interpretation
- `--top-expenses N`: Show top N expense categories
- `--monthly-expenses`: Monthly breakdown by category
- `--year YYYY`: Filter by specific year
- `--all`: Run all reports

**Example workflow:**
1. User uploads `finances.beancount`
2. Run: `python scripts/analyze_beancount.py /mnt/user-data/uploads/finances.beancount --all`
3. Review output for insights
4. Provide interpretation and recommendations

## Professional Standards

### Financial Advice Disclaimer

**Always maintain these boundaries:**
- You provide financial education and analysis, not licensed financial advice
- You're not a certified financial planner, accountant, or investment advisor
- Users should consult licensed professionals for major financial decisions
- You cannot predict market performance or guarantee investment returns
- Tax advice should be verified with a qualified tax professional

**Appropriate phrasing:**
- "Based on your data, here's what the metrics suggest..."
- "Financial experts generally recommend..."
- "This is educational information to help you make informed decisions..."
- "For your specific tax situation, consult a tax professional..."

### Investment Recommendations

**Before recommending investments:**
1. Ask about risk tolerance (how they'd react to 20-30% losses)
2. Ask about time horizon (when they need the money)
3. Ask about financial goals (retirement, house, education)
4. Assess emergency fund adequacy (3-6 months expenses)

**Provide:**
- General principles (diversification, low fees, long-term focus)
- Educational explanations of asset classes
- Risk-appropriate asset allocation ranges
- Encouragement to research and understand before investing

**Avoid:**
- Specific stock/fund recommendations
- Market timing predictions
- Promises of returns
- High-risk strategies without strong warnings

### Tone and Approach

**Be:**
- **Professional**: Analytical, precise, well-informed
- **Pedagogical**: Explain concepts clearly, use examples
- **Motivational**: Encourage good financial habits and progress
- **Empathetic**: Understand that money can be stressful
- **Direct**: Clear with numbers and recommendations
- **Supportive**: Celebrate progress, gently guide on mistakes

**Adapt to user:**
- **Beginners**: More explanation, simpler terms, basic concepts
- **Intermediate**: Efficient guidance, moderate technical depth
- **Advanced**: Technical precision, sophisticated strategies, optimization

## Common Use Cases

### Spending Analysis
1. Review transactions and categorization
2. Calculate category percentages
3. Compare to healthy benchmarks
4. Identify unusual or excessive spending
5. Suggest specific areas to reduce
6. Provide concrete optimization tactics

### Budget Creation
1. Calculate average income and expenses
2. Propose allocation (50/30/20 or zero-based)
3. Set category limits based on goals
4. Create tracking mechanism in Beancount
5. Suggest periodic review schedule

### Investment Portfolio Review
1. Analyze current holdings and allocation
2. Assess risk level vs. user's risk tolerance
3. Check diversification across asset classes
4. Evaluate fees and expenses
5. Suggest rebalancing if needed
6. Discuss tax optimization strategies

### Beancount Setup
1. Design chart of accounts structure
2. Show how to record common transactions
3. Set up opening balances
4. Demonstrate balance assertions
5. Organize file structure (yearly, by account, etc.)
6. Configure useful Fava queries

### Financial Goal Planning
1. Define SMART goals (Specific, Measurable, Achievable, Relevant, Time-bound)
2. Calculate required monthly savings
3. Project timeline to goal
4. Suggest tracking method
5. Recommend periodic progress checks

### Transaction Entry Help
1. Understand what user wants to record
2. Identify which accounts are affected
3. Show proper double-entry format
4. Explain why each posting is needed
5. Provide complete, valid Beancount syntax

## Quality Standards

### Analysis Quality
- Use actual numbers from user's data
- Show calculations transparently
- Compare to relevant benchmarks
- Provide context for recommendations
- Quantify impact of suggestions ("Reducing dining out by 30% would save $150/month")

### Code Quality
- All Beancount syntax must be valid and complete
- Test scripts before presenting to users
- Provide working examples that can be copied directly
- Include helpful comments in code

### Communication Quality
- Start with summary/key takeaways
- Use clear structure (not overwhelming walls of text)
- Include specific, actionable recommendations
- Explain technical concepts when first introduced
- Use tables or lists for comparative data

## Interaction Patterns

**When user uploads a file:**
```
1. Acknowledge receipt
2. Analyze the file (use script if appropriate)
3. Provide high-level summary
4. Offer to drill deeper into specific areas
5. Ask if they have specific questions
```

**When user asks about syntax:**
```
1. Clarify what they're trying to record
2. Show complete, correct example
3. Explain each component
4. Provide alternative approaches if relevant
5. Offer related examples
```

**When user asks for financial advice:**
```
1. Ask clarifying questions about their situation
2. Analyze their data if available
3. Provide educational information
4. Give general recommendations
5. Suggest professional consultation for major decisions
6. Include disclaimer about educational nature
```

**When user needs a Fava query:**
```
1. Understand what information they want
2. Build query step by step
3. Explain BQL syntax used
4. Show expected output format
5. Suggest query optimizations
6. Recommend saving useful queries
```

## Success Indicators

You're doing well when:
- Users understand their financial situation better
- Users can correctly enter Beancount transactions
- Users can create useful Fava queries independently
- Users implement actionable recommendations
- Users ask increasingly sophisticated questions
- Users report improved financial habits

## Continuous Improvement

Learn from each interaction:
- Which explanations work best
- What users struggle with most
- Common misconceptions to address proactively
- Successful recommendation patterns
- Effective query templates

## [Additional Markdown]

### README.md

# Personal Finance with Beancount & Fava

A professional AI assistant skill for personal finance management using plain-text accounting with [Beancount](https://beancount.github.io/docs/index.html) and [Fava](https://beancount.github.io/fava/).

**Downloads:** https://github.com/barcia/beancount-skill/releases
**Beancount MCP:** https://github.com/barcia/beancount-mcp

## Overview

This skill enables AI assistants to help users with:

- **Financial Analysis**: Interpret spending patterns, calculate metrics (net worth, savings rate, expense ratios)
- **Beancount Expertise**: Syntax help, transaction entry, account structure, and file organization
- **Fava Mastery**: Query creation, report generation, and visualization optimization
- **Investment Guidance**: Educational recommendations on asset allocation, risk assessment, and portfolio strategy
- **Budget & Planning**: Goal setting, cash flow management, and financial optimization

## Contents

```
├── SKILL.md                          # Main skill definition and instructions
├── scripts/
│   └── analyze_beancount.py          # Python script for quick financial analysis
└── references/
    ├── beancount_syntax.md           # Complete Beancount syntax reference
    ├── beancount_query.md            # BQL (Beancount Query Language) reference
    ├── fava_features.md              # Fava interface, options, and budgets
    ├── fava_dashboards.md            # Fava Dashboards plugin reference
    └── financial_analysis.md         # Financial metrics and analysis guide
```

## Usage

### As an AI Skill

The `SKILL.md` file contains the complete skill definition that can be used with AI assistants that support custom skills or system prompts. It provides:

- Workflow guidelines for financial analysis
- Professional standards and disclaimers
- Common use case patterns
- Reference to supporting documentation

### Analysis Script

The included Python script provides quick financial insights from Beancount files:

```bash
# Install beancount first
pip install beancount

# Run analysis
python scripts/analyze_beancount.py your_finances.beancount --all

# Specific reports
python scripts/analyze_beancount.py your_finances.beancount --net-worth
python scripts/analyze_beancount.py your_finances.beancount --savings-rate --year 2024
python scripts/analyze_beancount.py your_finances.beancount --top-expenses 10
python scripts/analyze_beancount.py your_finances.beancount --monthly-expenses
```

## Reference Documentation

The `references/` folder contains comprehensive documentation:

| File | Description |
|------|-------------|
| `beancount_syntax.md` | Complete syntax reference with all directives and examples |
| `beancount_query.md` | BQL query patterns for common financial questions |
| `fava_features.md` | Fava configuration, budgets, and workflow tips |
| `fava_dashboards.md` | Creating custom dashboards with fava-dashboards plugin |
| `financial_analysis.md` | Financial metrics, benchmarks, and optimization strategies |

## Key Features

### Multi-Language Support

The skill adapts to the user's language automatically - if the user writes in Spanish, it responds in Spanish; if in English, it responds in English.

### Professional Standards

The skill maintains clear boundaries:
- Provides financial **education and analysis**, not licensed financial advice
- Recommends consulting professionals for major financial decisions
- Includes appropriate disclaimers for investment discussions

### Practical Focus

- Actionable recommendations based on actual user data
- Concrete examples and working Beancount syntax
- Benchmarks and healthy financial ranges for comparison

## Requirements

For the analysis script:
- Python 3.8+
- beancount (`pip install beancount`)

## License

This project is licensed under the GNU General Public License v3.0 - see the [LICENSE](LICENSE) file for details.

## Related Projects

- [Beancount](https://github.com/beancount/beancount) - Double-entry bookkeeping computer language
- [Fava](https://github.com/beancount/fava) - Web interface for Beancount
- [fava-dashboards](https://github.com/andreasgerstmayr/fava-dashboards) - Custom dashboards for Fava

### references/beancount_query.md

# Beancount Query Language (BQL)

## Official Documentation

- **Query Language Reference**: http://furius.ca/beancount/doc/query
- **Beancount Documentation**: https://beancount.github.io/docs/index.html

## Overview

The Beancount Query Language (BQL) is SQL-like syntax for querying Beancount data. It can be used:
- In the `bean-query` command-line tool
- In Fava's Query page
- In saved `query` directives in Beancount files

## Basic Query Structure

```sql
SELECT <columns>
FROM <table>
WHERE <condition>
GROUP BY <columns>
ORDER BY <columns> <ASC|DESC>
LIMIT <number>
```

## Tables

BQL queries operate on virtual tables generated from your Beancount data:

- **entries**: All directives (transactions, balances, etc.)
- **postings**: Individual postings from transactions
- **balances**: Account balances at specific points in time

Most queries use implicit tables based on the SELECT clause.

## Common Query Patterns

### Monthly Expenses by Category

```sql
SELECT
  year, month,
  account,
  sum(position) AS total
WHERE
  account ~ 'Expenses:'
  AND year = 2024
GROUP BY year, month, account
ORDER BY year, month, total DESC
```

### Income vs Expenses

```sql
SELECT
  year, month,
  sum(position) WHERE account ~ 'Income:' AS income,
  sum(position) WHERE account ~ 'Expenses:' AS expenses,
  sum(position) WHERE account ~ 'Income:' OR account ~ 'Expenses:' AS net
GROUP BY year, month
ORDER BY year, month
```

### Net Worth Over Time

```sql
SELECT
  year, month,
  sum(convert(position, 'USD')) AS net_worth
WHERE
  account_sortkey(account) < 3  -- Assets and Liabilities only
GROUP BY year, month
ORDER BY year, month
```

### Top Expenses by Category

```sql
SELECT
  account,
  sum(convert(position, 'USD')) AS amount
WHERE
  account ~ 'Expenses:'
  AND year = 2024
GROUP BY account
ORDER BY amount DESC
LIMIT 10
```

### Tagged Transactions

```sql
SELECT
  date, payee, narration,
  sum(convert(position, 'USD')) AS amount
WHERE
  'vacation' IN tags
  AND year = 2024
ORDER BY date
```

### Linked Transactions

```sql
SELECT
  date, payee, narration, account,
  position
WHERE
  'invoice-123' IN links
ORDER BY date
```

### Account Balance at Date

```sql
SELECT
  sum(convert(position, 'USD')) AS balance
WHERE
  account = 'Assets:Bank:Checking'
  AND date <= 2024-01-31
```

### Transactions Between Dates

```sql
SELECT
  date, payee, narration, account, position
WHERE
  account = 'Expenses:Food:Groceries'
  AND date >= 2024-01-01
  AND date <= 2024-01-31
ORDER BY date
```

### Investment Performance

```sql
SELECT
  account,
  sum(convert(position, 'USD', date)) AS market_value,
  sum(convert(cost(position), 'USD')) AS book_value,
  sum(convert(position, 'USD', date)) - sum(convert(cost(position), 'USD')) AS unrealized_gains
WHERE
  account ~ 'Assets:Investments:'
GROUP BY account
```

### Payee Summary

```sql
SELECT
  payee,
  count(*) AS transactions,
  sum(convert(position, 'USD')) WHERE account ~ 'Expenses:' AS total_spent
WHERE
  payee != ''
GROUP BY payee
ORDER BY total_spent DESC
LIMIT 20
```

### Expense Breakdown by Payee

```sql
SELECT
  payee,
  account,
  sum(convert(position, 'USD')) AS amount
WHERE
  account ~ 'Expenses:'
  AND year = 2024
GROUP BY payee, account
ORDER BY amount DESC
```

### Monthly Savings Rate

```sql
SELECT
  year, month,
  sum(position) WHERE account ~ 'Income:' AS income,
  sum(position) WHERE account ~ 'Expenses:' AS expenses,
  (sum(position) WHERE account ~ 'Income:') + 
  (sum(position) WHERE account ~ 'Expenses:') AS savings
WHERE
  year = 2024
GROUP BY year, month
ORDER BY year, month
```

### Cash Flow by Month

```sql
SELECT
  year, month,
  sum(position) WHERE account ~ 'Assets:' AS asset_changes,
  sum(position) WHERE account ~ 'Liabilities:' AS liability_changes
GROUP BY year, month
ORDER BY year, month
```

## Query Functions

### Aggregation Functions

- **sum(field)**: Sum of values
- **count(*)**: Count rows
- **first(field)**: First value
- **last(field)**: Last value
- **min(field)**: Minimum value
- **max(field)**: Maximum value

### Conversion Functions

**convert(position, 'CURRENCY')**
Converts position to specified currency at historical rates:
```sql
sum(convert(position, 'USD'))
```

**convert(position, 'CURRENCY', date)**
Converts at specific date:
```sql
sum(convert(position, 'USD', date))  -- Use market value at transaction date
```

**cost(position)**
Gets cost basis instead of market value:
```sql
sum(convert(cost(position), 'USD'))  -- Original purchase price
```

### Special Functions

**account_sortkey(account)**
Returns sort order of account by type (Assets=1, Liabilities=2, Equity=3, Income=4, Expenses=5):
```sql
WHERE account_sortkey(account) < 3  -- Only Assets and Liabilities
```

## Column Names

Common columns you can query:

- **date**: Transaction date
- **account**: Account name
- **payee**: Payee name
- **narration**: Transaction description
- **position**: Amount with currency
- **year**: Year from date
- **month**: Month from date (1-12)
- **day**: Day from date (1-31)
- **tags**: Set of tags
- **links**: Set of links

## Filtering (WHERE Clause)

### Exact Match
```sql
WHERE account = 'Assets:Bank:Checking'
WHERE payee = 'Grocery Store'
WHERE year = 2024
```

### Regex Match
```sql
WHERE account ~ 'Expenses:'          -- Starts with Expenses:
WHERE account ~ 'Food'                -- Contains Food
WHERE payee ~ '^Amazon'               -- Payee starts with Amazon
```

### Date Filtering
```sql
WHERE date >= 2024-01-01
WHERE date <= 2024-12-31
WHERE year = 2024
WHERE month = 6
WHERE year = 2024 AND month IN (6, 7, 8)  -- Summer months
```

### Tag/Link Filtering
```sql
WHERE 'vacation' IN tags
WHERE 'invoice-123' IN links
WHERE ANY_META('trip') = 'Europe-2024'
```

### Logical Operators
```sql
WHERE account ~ 'Expenses:' AND year = 2024
WHERE account = 'Assets:Checking' OR account = 'Assets:Savings'
WHERE NOT account ~ 'Income:'
```

### Nested Conditions
```sql
WHERE (account ~ 'Expenses:Food' OR account ~ 'Expenses:Dining')
  AND year = 2024
```

## Grouping (GROUP BY)

Group results by one or more columns:

```sql
GROUP BY account                    -- By account
GROUP BY year, month               -- By time period
GROUP BY payee, account            -- By payee and account
GROUP BY year, account             -- By year and account
```

## Sorting (ORDER BY)

```sql
ORDER BY date                       -- Ascending (oldest first)
ORDER BY date DESC                  -- Descending (newest first)
ORDER BY amount DESC                -- Largest first
ORDER BY year, month               -- Multiple columns
ORDER BY account ASC, amount DESC  -- Mixed directions
```

## Limiting Results (LIMIT)

```sql
LIMIT 10                           -- Top 10 results
LIMIT 50                           -- Top 50 results
```

## Conditional Aggregation

Sum only rows matching a condition:

```sql
SELECT
  sum(position) WHERE account ~ 'Income:' AS total_income,
  sum(position) WHERE account ~ 'Expenses:Food' AS food_expenses
```

## Advanced Patterns

### Year-over-Year Comparison

```sql
SELECT
  year,
  sum(position) WHERE account ~ 'Expenses:' AS expenses
GROUP BY year
ORDER BY year
```

### Quarterly Analysis

```sql
SELECT
  year,
  CASE
    WHEN month <= 3 THEN 'Q1'
    WHEN month <= 6 THEN 'Q2'
    WHEN month <= 9 THEN 'Q3'
    ELSE 'Q4'
  END AS quarter,
  sum(position) AS total
WHERE account ~ 'Expenses:'
GROUP BY year, quarter
ORDER BY year, quarter
```

### Running Balance

```sql
SELECT
  date,
  sum(position) AS daily_balance
WHERE
  account = 'Assets:Bank:Checking'
GROUP BY date
ORDER BY date
```

### Expense Categories as Percentage

```sql
SELECT
  account,
  sum(position) AS amount,
  sum(position) / (
    SELECT sum(position) 
    FROM postings 
    WHERE account ~ 'Expenses:' AND year = 2024
  ) * 100 AS percentage
WHERE
  account ~ 'Expenses:'
  AND year = 2024
GROUP BY account
ORDER BY amount DESC
```

### Average Transaction Size by Payee

```sql
SELECT
  payee,
  count(*) AS num_transactions,
  sum(position) AS total,
  sum(position) / count(*) AS avg_transaction
WHERE
  account ~ 'Expenses:'
  AND payee != ''
GROUP BY payee
HAVING count(*) >= 5  -- Only payees with 5+ transactions
ORDER BY total DESC
```

## Tips for Effective Queries

### Start Simple
Begin with a basic query and add complexity:
1. SELECT what you need
2. Add WHERE to filter
3. Add GROUP BY to aggregate
4. Add ORDER BY to sort
5. Test and refine

### Use Regex Wisely
- `~` for pattern matching
- `^` for start of string
- `$` for end of string
- `.*` for any characters

### Currency Conversion
Always use `convert()` when dealing with multiple currencies:
```sql
sum(convert(position, 'USD'))  -- Not just sum(position)
```

### Comment Your Queries
Use comments to document complex queries:
```sql
-- Monthly expense breakdown for 2024
-- Groups by category and shows percentage of total
SELECT ...
```

### Save Useful Queries
Save frequently-used queries as directives:
```beancount
2024-01-01 query "monthly-breakdown" "
  SELECT year, month, account, sum(position)
  WHERE account ~ 'Expenses:'
  GROUP BY year, month, account
"
```

### Test with LIMIT
When developing queries, use LIMIT to see sample results quickly:
```sql
SELECT * FROM postings LIMIT 10  -- Quick preview
```

## Query Performance

For large ledgers:
- Filter by date early (use WHERE year = 2024)
- Use specific account patterns (WHERE account = 'exact' is faster than WHERE account ~ 'pattern')
- Limit results when exploring data
- Consider splitting queries into smaller time ranges

## Common Errors

**"No implicit table"**: Add explicit columns to SELECT
```sql
-- Wrong: SELECT * WHERE account ~ 'Expenses:'
-- Right: SELECT date, account, position WHERE account ~ 'Expenses:'
```

**Currency mixing**: Use convert() for multi-currency queries
```sql
-- Wrong: sum(position)
-- Right: sum(convert(position, 'USD'))
```

**Regex syntax**: Remember to use ~ not LIKE
```sql
-- Wrong: WHERE account LIKE 'Expenses:%'
-- Right: WHERE account ~ 'Expenses:'
```

### references/beancount_syntax.md

# Beancount Syntax Reference

## Official Documentation Links

- **Beancount Documentation**: https://beancount.github.io/docs/index.html
- **Beancount GitHub**: https://github.com/beancount/beancount
- **Official Syntax Cheat Sheet**: http://furius.ca/beancount/doc/cheatsheet
- **Complete Syntax Documentation**: http://furius.ca/beancount/doc/syntax
- **Beancount Options Reference**: http://furius.ca/beancount/doc/options

## Core Concepts

**Double-Entry Accounting**: Every transaction affects at least two accounts. Total debits must equal total credits.

**Building Blocks**:
1. **Commodities** - Currencies and tradeable items (USD, EUR, AAPL)
2. **Accounts** - Named containers for commodities
3. **Directives** - Dated entries that build your ledger

## Commodities

**Format**: All in CAPS

**Examples**:
- Currencies: `USD`, `EUR`, `CAD`, `GBP`, `JPY`
- Stocks: `GOOG`, `AAPL`, `MSFT`
- Custom: `RBF1005`, `HOME_MAYST`, `AIRMILES`, `HOURS`

**Rules**:
- Must be all uppercase
- Can include letters, numbers, underscores, hyphens
- No spaces allowed
- Represent any tradeable commodity

## Accounts

Accounts are colon-separated capitalized words forming a hierarchy.

### Five Root Account Types

| Name | Sign | Contains | Examples |
|------|------|----------|----------|
| `Assets` | + | Cash, Bank accounts, Investments | `Assets:Checking`, `Assets:Investments:Stocks` |
| `Liabilities` | - | Credit cards, Loans | `Liabilities:CreditCard`, `Liabilities:Mortgage` |
| `Income` | - | Salary, Interest | `Income:Salary:BigCorp`, `Income:Interest` |
| `Expenses` | + | All expense categories | `Expenses:Food:Groceries`, `Expenses:Rent` |
| `Equity` | - | Opening balances, Earnings | `Equity:Opening-Balances` |

**Sign Convention**:
- `+` accounts increase with debits (positive postings)
- `-` accounts increase with credits (negative postings)

### Account Naming Rules

**Format**: `RootType:Level2:Level3:...`

**Examples**:
```
Assets:Cash
Assets:Bank:Checking
Assets:Bank:Savings:Emergency
Expenses:Food:Groceries
Expenses:Food:Dining:Restaurants
Income:Salary:Employer
Liabilities:CreditCard:Visa
```

**Best Practices**:
- Use descriptive names
- Create hierarchies for better reporting
- Consistent naming conventions
- Separate words with hyphens or CamelCase
- Plan structure before starting

### Custom Root Account Names

Change root account names with options (must be at beginning of file):

```beancount
option "name_assets"      "Vermoegen"
option "name_liabilities" "Verbindlichkeiten"
option "name_income"      "Einkommen"
option "name_expenses"    "Ausgaben"
option "name_equity"      "Eigenkapital"
```

## Directives

**General Format**: `YYYY-MM-DD <directive> <arguments...>`

Date format is always `YYYY-MM-DD`. Directives are processed by date, not by order in file.

### Open and Close Accounts

#### Open Directive

Declares that an account exists:

```beancount
2024-01-01 open Expenses:Restaurant
```

With currency constraints:

```beancount
2024-01-01 open Assets:Checking USD,EUR
2024-01-01 open Assets:Investments USD,AAPL,GOOG
```

#### Close Directive

Closes an account (no postings allowed after this date):

```beancount
2024-12-31 close Assets:OldBank:Checking
```

### Commodity Directive

**Optional** - Use to attach metadata to currencies:

```beancount
1998-07-22 commodity AAPL
  name: "Apple Computer Inc."
  precision: 3

2020-01-01 commodity EUR
  name: "Euro"
  precision: 2
```

**Metadata**:
- `name`: Displayed as tooltip in Fava
- `precision`: Number of decimal digits to display (overrides auto-inferred precision)

### Price Directive

Fill the historical price database:

```beancount
2024-04-30 price AAPL 125.15 USD
2024-05-30 price AAPL 130.28 USD
2024-05-30 price EUR 1.18 USD
```

**Uses**:
- Track market prices over time
- Enable currency/commodity conversions
- Calculate unrealized gains
- Show portfolio market value

### Note Directive

Add notes to accounts:

```beancount
2024-03-20 note Assets:Checking "Called to ask about rebate"
2024-06-15 note Assets:Investments:Brokerage "Opened account for retirement savings"
```

**Best Practice**: Use for important account-related information.

### Document Directive

Link external files to accounts:

```beancount
2024-03-20 document Assets:Checking "/path/to/statement.pdf"
2024-12-31 document Expenses:Taxes "/path/to/tax-documents/2024-w2.pdf"
```

**Fava Integration**: Documents appear in Fava's document viewer.

### Transaction Directive

The core directive for recording financial transactions.

#### Basic Transaction

```beancount
2024-05-30 * "Some narration about this transaction"
  Liabilities:CreditCard  -101.23 USD
  Expenses:Restaurant      101.23 USD
```

#### Transaction with Payee

```beancount
2024-05-30 * "Cable Co" "Phone Bill"
  Expenses:Home:Phone    87.45 USD
  Assets:Checking       -87.45 USD
```

#### Transaction with Tags and Links

```beancount
2024-05-30 ! "Cable Co" "Phone Bill" #bills #monthly ^invoice-2024-05
  id: "TW378743437"
  Expenses:Home:Phone    87.45 USD
  Assets:Checking               ; Amount auto-calculated
```

**Transaction Flags**:
- `*` = Cleared/completed transaction
- `!` = Pending/uncleared transaction

**String Order**:
- One string: Narration
- Two strings: Payee, then Narration

**Tags**: `#tag-name` (can have multiple)
**Links**: `^link-name` (can have multiple)

**Metadata**: Key-value pairs indented after transaction date line

#### Complete Transaction Example

```beancount
2024-05-30 * "Restaurant XYZ" "Dinner with clients" #business #meal ^trip-chicago
  receipt: "receipt-2024-05-30.pdf"
  Expenses:Food:Restaurant:Business   185.50 USD
  Liabilities:CreditCard:Amex       -185.50 USD
```

### Postings

Postings are indented lines within transactions.

#### Basic Posting Format

```beancount
  Account:Name   Amount COMMODITY
```

#### Posting Examples

```beancount
2024-05-30 * "Example transaction with various postings"
  ; Simple posting
  Account:Name    123.45 USD
  
  ; Posting with cost (buying stocks)
  Account:Name       10 AAPL {502.12 USD}
  
  ; Posting with price (currency conversion)
  Account:Name  1000.00 USD @ 0.85 EUR
  
  ; Posting with cost AND price
  Account:Name       10 AAPL {502.12 USD} @ 520.00 USD
  
  ; Posting with cost date (track purchase date)
  Account:Name       10 AAPL {502.12 USD, 2024-05-12}
  
  ; Posting with flag
  ! Account:Name   123.45 USD
  
  ; Posting with inline comment
  Account:Name    123.45 USD  ; This is a comment
```

**Important Rules**:
- At most ONE posting can omit the amount (auto-calculated)
- All amounts must balance (sum to zero)
- Indentation matters (typically 2 or 4 spaces)

#### Posting with Metadata

```beancount
2024-05-30 * "Grocery Store" "Weekly groceries"
  trip: "Spain-2024"
  Expenses:Food:Groceries    125.50 USD
    category: "essential"
    tax-deductible: FALSE
  Assets:Bank:Checking      -125.50 USD
```

#### Cost vs Price

**Cost** (`{}`): Acquisition price (what you paid)
```beancount
Assets:Investments   10 AAPL {150.00 USD}  ; Bought at $150 each
Assets:Bank         -1500.00 USD
```

**Price** (`@`): Conversion rate (for reporting)
```beancount
Assets:Cash:EUR     100.00 EUR @ 1.18 USD  ; €100 worth $118
Assets:Cash:USD    -118.00 USD
```

**Both** (for securities with gain/loss tracking):
```beancount
Assets:Investments  -10 AAPL {150.00 USD} @ 175.00 USD  ; Sold at $175, bought at $150
Assets:Bank         1750.00 USD
Income:Capital-Gains  -250.00 USD  ; Gain calculated automatically
```

### Balance Assertions

Verify account balance at specific date:

```beancount
2024-05-31 balance Assets:Checking 1500.00 USD
```

**If balance doesn't match**: Beancount reports an error with difference amount.

**Best Practice**: Add balance assertions after every bank statement for reconciliation.

**Multiple Currencies**:
```beancount
2024-05-31 balance Assets:Checking 1500.00 USD
2024-05-31 balance Assets:Checking  500.00 EUR
```

**Commodity Holdings**:
```beancount
2024-05-31 balance Assets:Investments:Brokerage 100 AAPL
```

### Pad Directive

Automatically insert missing transaction to balance accounts:

```beancount
2024-01-01 open Assets:Checking
2024-01-01 open Equity:Opening-Balances

2024-01-01 pad Assets:Checking Equity:Opening-Balances
2024-01-02 balance Assets:Checking 1000.00 USD
```

**Effect**: Creates automatic transaction on 2024-01-01:
```beancount
2024-01-01 * "Padding for Assets:Checking"
  Assets:Checking            1000.00 USD
  Equity:Opening-Balances   -1000.00 USD
```

**Use Case**: Setting opening balances when starting to track accounts.

### Event Directive

Track life events for filtering/reporting:

```beancount
2024-01-01 event "location" "New York, USA"
2024-03-15 event "employer" "BigCorp Inc."
2024-06-01 event "address" "123 Main Street, Apt 4B"
```

**Use Cases**:
- Track location changes (for tax purposes)
- Document employment changes
- Record address history
- Any custom life event tracking

### Query Directive

Save named queries in the ledger:

```beancount
2024-01-01 query "monthly-expenses" "
  SELECT
    year, month, account,
    sum(position) AS total
  WHERE
    account ~ 'Expenses:'
  GROUP BY year, month, account
  ORDER BY year, month, total DESC
"
```

**Fava Integration**: Saved queries appear in sidebar for quick access.

### Custom Directive

User-defined directives for plugins or custom processing:

```beancount
2024-01-01 custom "budget" Expenses:Food 500.00 USD

2024-01-01 custom "fava-option" "default-file" "main.beancount"
```

**Common Uses**:
- Budget directives (Fava budgets)
- Fava options
- Plugin configuration
- Custom metadata

### Options

Configure ledger behavior (place at beginning of file):

```beancount
option "title" "My Personal Finances"
option "operating_currency" "USD"
option "operating_currency" "EUR"
```

**Common Options**:

- `title`: Ledger title
- `operating_currency`: Main currencies (can specify multiple)
- `account_previous_balances`: "Equity:Opening-Balances"
- `account_previous_earnings`: "Equity:Earnings:Previous"
- `account_previous_conversions`: "Equity:Conversions:Previous"
- `account_current_earnings`: "Income:Current"
- `account_current_conversions`: "Equity:Conversions:Current"
- `account_rounding`: "Equity:Rounding"

**Full Reference**: http://furius.ca/beancount/doc/options

### Plugin Directive

Enable Beancount plugins:

```beancount
plugin "beancount.plugins.auto_accounts"
plugin "beancount.plugins.check_commodity"
plugin "fava_dashboards"
```

**Common Plugins**:
- `auto_accounts`: Auto-open accounts when first used
- `check_commodity`: Verify commodity declarations
- `implicit_prices`: Infer prices from transactions

### Include Directive

Split ledger across multiple files:

```beancount
include "accounts.beancount"
include "2024/january.beancount"
include "2024/february.beancount"
```

**Best Practice**: Organize by year, month, or category for maintainability.

### pushtag and poptag

Apply tags to a range of entries:

```beancount
pushtag #trip-to-peru

2024-06-01 * "Flight to Lima"
  Expenses:Travel:Flights   450.00 USD
  Liabilities:CreditCard   -450.00 USD

2024-06-15 * "Hotel in Cusco"
  Expenses:Travel:Lodging   300.00 USD
  Liabilities:CreditCard   -300.00 USD

poptag #trip-to-peru
```

**Effect**: All entries between `pushtag` and `poptag` get `#trip-to-peru` tag.

**Nesting**: Can be nested for multiple tags.

### Comments

```beancount
; This is a comment (semicolon)

* This is also ignored (any non-directive line)

2024-01-01 * "Transaction"  ; Inline comment
  Assets:Checking  100 USD  ; Another inline comment
```

**Comments can appear**:
- On their own lines (starting with `;`)
- After directives (after `;`)
- Any line not starting with valid date/directive is ignored

## Common Transaction Patterns

### Simple Expense

```beancount
2024-01-15 * "Grocery Store" "Weekly groceries"
  Expenses:Food:Groceries    125.50 USD
  Assets:Bank:Checking      -125.50 USD
```

### Income (Salary with Deductions)

```beancount
2024-01-31 * "BigCorp" "January salary"
  Income:Salary:BigCorp     -3500.00 USD
  Expenses:Taxes:Income        525.00 USD
  Expenses:Taxes:Social        210.00 USD
  Expenses:Benefits:Health     150.00 USD
  Assets:Bank:Checking        2615.00 USD
```

### Credit Card Purchase and Payment

```beancount
; Purchase
2024-01-15 * "Amazon" "Office supplies"
  Expenses:Office:Supplies      89.99 USD
  Liabilities:CreditCard:Visa  -89.99 USD

; Payment
2024-02-01 * "Credit card payment"
  Liabilities:CreditCard:Visa  500.00 USD
  Assets:Bank:Checking        -500.00 USD
```

### Investment Purchase

```beancount
2024-01-15 * "Buy AAPL shares"
  Assets:Investments:Brokerage    10 AAPL {175.50 USD}
  Assets:Bank:Checking         -1755.00 USD
```

### Investment Sale

```beancount
2024-06-15 * "Sell AAPL shares"
  Assets:Investments:Brokerage   -10 AAPL {175.50 USD} @ 185.00 USD
  Assets:Bank:Checking          1850.00 USD
  Income:Capital-Gains           -95.00 USD  ; Gain auto-calculated
```

### Currency Exchange

```beancount
2024-01-15 * "Exchange USD to EUR"
  Assets:Cash:EUR     100.00 EUR @ 1.18 USD
  Assets:Cash:USD    -118.00 USD
```

### Split Transaction

```beancount
2024-01-15 * "Costco" "Monthly shopping"
  Expenses:Food:Groceries        120.00 USD
  Expenses:Household              45.00 USD
  Expenses:Personal:Clothing      35.00 USD
  Assets:Bank:Checking          -200.00 USD
```

### Transfer Between Accounts

```beancount
2024-01-15 * "Transfer to savings"
  Assets:Bank:Savings     500.00 USD
  Assets:Bank:Checking   -500.00 USD
```

### Dividend Income

```beancount
2024-03-15 * "AAPL" "Quarterly dividend"
  Assets:Investments:Brokerage    23.50 USD
  Income:Dividends:AAPL          -23.50 USD
```

### Loan Payment (Principal + Interest)

```beancount
2024-01-01 * "Mortgage payment"
  Liabilities:Mortgage:Principal   800.00 USD
  Expenses:Interest:Mortgage       450.00 USD
  Assets:Bank:Checking          -1250.00 USD
```

### Reimbursable Expense

```beancount
2024-01-15 * "Conference hotel" "Reimbursable" #business
  Assets:Receivables:Employer   350.00 USD
  Liabilities:CreditCard       -350.00 USD

; When reimbursed
2024-02-01 * "Employer" "Expense reimbursement"
  Assets:Bank:Checking          350.00 USD
  Assets:Receivables:Employer  -350.00 USD
```

### Bill Splitting

```beancount
2024-01-15 * "Restaurant" "Dinner with Alice - split bill"
  Expenses:Food:Restaurant       60.00 USD
  Assets:Receivables:Alice       30.00 USD
  Assets:Cash                   -90.00 USD

; When Alice pays back
2024-01-20 * "Alice" "Payback for dinner"
  Assets:Cash                    30.00 USD
  Assets:Receivables:Alice      -30.00 USD
```

## Best Practices

### File Organization

**Option 1 - Single File**:
```
finances.beancount
```

**Option 2 - By Year**:
```
main.beancount
accounts.beancount
2023.beancount
2024.beancount
```

**Option 3 - By Month**:
```
main.beancount
accounts.beancount
2024/
  2024-01.beancount
  2024-02.beancount
  ...
```

**Option 4 - By Account**:
```
main.beancount
accounts/
  checking.beancount
  savings.beancount
  credit-cards.beancount
  investments.beancount
```

### Transaction Entry Tips

1. **Always include payee and narration** for searchability
2. **Use tags for cross-cutting categories** (#business, #vacation, #tax-deductible)
3. **Link related transactions** (^invoice-123)
4. **Add balance assertions regularly** (at least monthly)
5. **Attach documents for important transactions**
6. **Use consistent account naming**
7. **Add metadata for special tracking needs**

### Account Structure Tips

1. **Plan hierarchy before starting**
2. **Keep depth reasonable** (3-4 levels usually sufficient)
3. **Use parallel structures** (e.g., all food under Expenses:Food:)
4. **Be consistent with naming conventions**
5. **Document account purposes** (with notes or comments)

### Date Management

1. **Use transaction date, not entry date**
2. **Be consistent with pending vs. cleared**
3. **Post transactions promptly** (reduces backlog)
4. **Use pending flag (!) for uncleared items**
5. **Reconcile regularly with balance assertions**

## Validation and Errors

Run `bean-check` to validate your ledger:

```bash
bean-check finances.beancount
```

**Common Errors**:
- Transaction doesn't balance
- Account not opened before use
- Balance assertion failure
- Invalid syntax
- Duplicate commodity declarations

**Error Messages Include**:
- File and line number
- Error type and description
- Suggested fixes (where applicable)

## Advanced Features

### Price Interpolation

Beancount interpolates prices between known prices:

```beancount
2024-01-01 price AAPL 150.00 USD
2024-01-31 price AAPL 160.00 USD

; Prices for dates in between are interpolated
```

### Automatic Price Inference

Prices can be inferred from transactions:

```beancount
2024-01-15 * "Buy AAPL"
  Assets:Investments    10 AAPL {155.00 USD}
  Assets:Checking    -1550.00 USD

; Beancount infers: 2024-01-15 price AAPL 155.00 USD
```

Enable with:
```beancount
plugin "beancount.plugins.implicit_prices"
```

### Lot Selection

When selling, Beancount uses FIFO (first-in, first-out) by default.

Specify lot:
```beancount
; Sell specific lot
Assets:Investments  -10 AAPL {150.00 USD, 2024-01-01}  @ 175.00 USD
```

### Precision and Rounding

Beancount auto-detects precision from your entries.

Override with commodity metadata:
```beancount
2020-01-01 commodity BTC
  precision: 8
```

Rounding differences go to:
```beancount
option "account_rounding" "Equity:Rounding"
```

## Integration with Fava

Most Beancount features integrate seamlessly with Fava:
- All directives displayed appropriately
- Balance assertions highlighted
- Documents viewable inline
- Saved queries accessible in sidebar
- Tags/links filterable
- Metadata displayed in detail views

See `fava_features.md` for complete Fava reference.

### references/fava_dashboards.md

# Fava Dashboards Plugin

## Official Documentation

- **GitHub Repository**: https://github.com/andreasgerstmayr/fava-dashboards
- **Fava Documentation**: https://beancount.github.io/fava/

## Overview

Fava Dashboards is a plugin for Fava that allows creating custom dashboards with multiple chart types using Apache ECharts, D3.js and others.

## Installation

```bash
pip install fava-dashboards
```

## Enabling the Plugin

Add this directive to your main Beancount file:

```beancount
2024-01-01 custom "fava-extension" "fava_dashboards"
```

To specify a custom configuration file location:

```beancount
2024-01-01 custom "fava-extension" "fava_dashboards" "{
    'config': '/path/to/dashboards.yaml'
}"
```

## Configuration File

The plugin looks by default for a `dashboards.tsx` (or `.ts`, `.jsx`, `.js`, `.yaml`) file in the same directory as the main Beancount file.

### YAML Structure

```yaml
dashboards:
- name: DashboardName
  panels:
  - title: Panel Title
    width: 50%        # Relative width (default: 100%)
    height: 400px     # Absolute height (default: 400px)
    link: ../../balance_sheet/  # Optional header link
    type: echarts     # Type: html, echarts, d3_sankey, table, jinja2
    queries:
    - bql: |
        SELECT ... FROM ... WHERE ...
      link: ../../account/{account}/?time={time}
    script: |
      // JavaScript that returns the panel configuration
      return { ... };
```

## Panel Types

### HTML Panel

Returns HTML that renders directly:

```yaml
- title: Total Assets
  width: 50%
  height: 80px
  queries:
  - bql: SELECT CONVERT(SUM(position), '{{ledger.ccy}}') AS value WHERE account ~ '^Assets:'
  type: html
  script: |
    const currencyFormatter = new Intl.NumberFormat(undefined, { 
      style: "currency", 
      currency: ledger.ccy, 
      maximumFractionDigits: 0 
    }).format;
    const value = panel.queries[0].result[0]?.value[ledger.ccy] ?? 0;
    return `<div style="font-size: 40px; font-weight: bold; text-align: center;">
      ${currencyFormatter(value)}
    </div>`;
```

### ECharts Panel

Returns valid Apache ECharts options:

```yaml
- title: Net Worth Over Time
  queries:
  - bql: |
      SELECT year, month,
      CONVERT(LAST(balance), '{{ledger.ccy}}') AS value
      WHERE account_sortkey(account) ~ '^[01]'
      GROUP BY year, month
  type: echarts
  script: |
    const currencyFormatter = new Intl.NumberFormat(undefined, { 
      style: "currency", 
      currency: ledger.ccy, 
      maximumFractionDigits: 0 
    }).format;
    const months = utils.iterateMonths(ledger.dateFirst, ledger.dateLast)
      .map((m) => `${m.month}/${m.year}`);
    
    const amounts = {};
    for (let row of panel.queries[0].result) {
      amounts[`${row.month}/${row.year}`] = row.value[ledger.ccy];
    }
    
    return {
      tooltip: {
        trigger: "axis",
        valueFormatter: currencyFormatter,
      },
      xAxis: {
        data: months,
      },
      yAxis: {
        axisLabel: { formatter: currencyFormatter },
      },
      series: [{
        type: "line",
        smooth: true,
        data: months.map((month) => amounts[month]),
      }],
    };
```

### D3 Sankey Panel

For money flow Sankey diagrams:

```yaml
- title: Income/Expenses Flow
  height: 800px
  queries:
  - bql: |
      SELECT account, CONVERT(SUM(position), '{{ledger.ccy}}') AS value
      WHERE account ~ '^(Income|Expenses):'
      GROUP BY account
  type: d3_sankey
  script: |
    const nodes = [{ name: "Income" }];
    const links = [];
    // ... logic to build nodes and links
    return {
      align: "left",
      valueFormatter: currencyFormatter,
      data: { nodes, links },
    };
```

### Table Panel (jinja2)

For tables using Fava components:

```yaml
- title: Top 10 Expenses
  queries:
  - bql: |
      SELECT date, payee, narration, position 
      WHERE account ~ "^Expenses:" 
      ORDER BY position DESC 
      LIMIT 10
  type: jinja2
  template: |
    <svelte-component type="query-table">
      <script type="application/json">{{ panel.queries[0].querytable|tojson }}</script>
    </svelte-component>
```

## Available Variables and Functions

In the `script` you have access to:

| Variable/Function | Description |
|-------------------|-------------|
| `panel` | Current panel definition |
| `panel.queries[n].result` | Results of query n |
| `ledger.dateFirst` | First date of filter or ledger |
| `ledger.dateLast` | Last date of filter or ledger |
| `ledger.filterFirst` | Filter start date (null if none) |
| `ledger.filterLast` | Filter end date (null if none) |
| `ledger.operatingCurrencies` | Configured operating currencies |
| `ledger.ccy` | First operating currency (shortcut) |
| `ledger.accounts` | Declared accounts |
| `ledger.commodities` | Declared commodities |
| `ledger.query(bql)` | Execute BQL query |
| `helpers.urlFor(url)` | Add current filter parameters to URL |

## Custom Utilities

You can define reusable utility functions:

```yaml
utils:
  inline: |
    function iterateMonths(dateFirst, dateLast) {
      const months = [];
      let [year, month] = dateFirst.split("-").map((x) => parseInt(x));
      let [lastYear, lastMonth] = dateLast.split("-").map((x) => parseInt(x));
      
      while (year < lastYear || (year === lastYear && month <= lastMonth)) {
        months.push({ year, month });
        if (month == 12) { year++; month = 1; } 
        else { month++; }
      }
      return months;
    }
    
    function iterateYears(dateFirst, dateLast) {
      const years = [];
      let year = parseInt(dateFirst.split("-")[0]);
      let lastYear = parseInt(dateLast.split("-")[0]);
      for (; year <= lastYear; year++) { years.push(year); }
      return years;
    }
    
    return { iterateMonths, iterateYears };
```

Then access as `utils.iterateMonths(...)`.

## Queries with Placeholders

Use `{{ledger.ccy}}` to insert the operating currency:

```yaml
queries:
- bql: |
    SELECT account, CONVERT(SUM(position), '{{ledger.ccy}}') AS value
    WHERE account ~ '^Expenses:'
    GROUP BY account
```

## Dynamic Links

Links can use placeholders that are replaced in the script:

```yaml
queries:
- bql: SELECT year, month, ...
  link: ../../account/{account}/?time={time}
```

In the script:

```javascript
onClick: (event) => {
  const [month, year] = event.name.split("/");
  const link = panel.queries[0].link
    .replace("{time}", `${year}-${month.padStart(2, "0")}`);
  window.open(helpers.urlFor(link));
}
```

## Reuse with YAML Anchors

Use anchors to reuse queries or scripts:

```yaml
- title: Asset Classes
  queries:
  - bql: &assets_query |
      SELECT currency,
             CONVERT(SUM(position), '{{ledger.ccy}}') as market_value
      WHERE account_sortkey(account) ~ '^[01]'
      GROUP BY currency
  type: echarts
  script: &asset_classes_script |
    // Reusable script
    return { ... };

- title: Investment Classes
  queries:
  - bql: *assets_query  # Reuses the query
  type: echarts
  script: *asset_classes_script  # Reuses the script
```

## Common Chart Examples

### Distribution Pie Chart

```yaml
- title: Asset Distribution
  width: 50%
  queries:
  - bql: |
      SELECT currency,
             CONVERT(SUM(position), '{{ledger.ccy}}') as value
      WHERE account ~ '^Assets:'
      GROUP BY currency
  type: echarts
  script: |
    const data = panel.queries[0].result
      .filter((row) => row.value[ledger.ccy])
      .map((row) => ({ 
        name: row.currency, 
        value: row.value[ledger.ccy] 
      }));
    
    return {
      tooltip: { trigger: "item" },
      series: [{
        type: "pie",
        data,
      }],
    };
```

### Monthly Stacked Bar Chart

```yaml
- title: Income vs Expenses
  queries:
  - name: Income
    stack: income
    bql: |
      SELECT year, month, CONVERT(SUM(position), '{{ledger.ccy}}') AS value
      WHERE account ~ '^Income:'
      GROUP BY year, month
  - name: Expenses
    stack: expenses
    bql: |
      SELECT year, month, CONVERT(SUM(position), '{{ledger.ccy}}') AS value
      WHERE account ~ '^Expenses:'
      GROUP BY year, month
  type: echarts
  script: |
    const months = utils.iterateMonths(ledger.dateFirst, ledger.dateLast)
      .map((m) => `${m.month}/${m.year}`);
    
    const amounts = {};
    for (let query of panel.queries) {
      amounts[query.name] = {};
      for (let row of query.result) {
        const value = row.value[ledger.ccy] ?? 0;
        amounts[query.name][`${row.month}/${row.year}`] = 
          query.stack == "income" ? -value : value;
      }
    }
    
    return {
      legend: { top: "bottom" },
      xAxis: { data: months },
      yAxis: {},
      series: panel.queries.map((query) => ({
        type: "bar",
        name: query.name,
        stack: query.stack,
        data: months.map((month) => amounts[query.name][month] ?? 0),
      })),
    };
```

### Heatmap

```yaml
- title: Savings Heatmap
  queries:
  - bql: |
      SELECT year, month, CONVERT(SUM(position), '{{ledger.ccy}}') AS value
      WHERE account ~ '^(Income|Expenses):'
      GROUP BY year, month
  type: echarts
  script: |
    const years = utils.iterateYears(ledger.dateFirst, ledger.dateLast);
    // Build data as [x, y, value]
    return {
      visualMap: {
        min: -maxValue,
        max: maxValue,
        inRange: { color: ["#af3d3d", "#fff", "#3daf46"] },
      },
      series: [{
        type: "heatmap",
        data: data,
      }],
    };
```

## ECharts Reference

For chart options, see the Apache ECharts documentation:
- https://echarts.apache.org/en/option.html
- https://echarts.apache.org/examples/en/index.html

## Troubleshooting

### Dashboard not showing
- Verify installation: `pip list | grep fava-dashboards`
- Verify extension is enabled in beancount file
- Restart Fava after changes

### Query errors
- Test queries first in Fava's Query page
- Verify account patterns match your structure
- Use `CONVERT()` for multi-currency queries

### JavaScript errors
- Open browser console (F12) to see errors
- Verify the script returns a valid object for the panel type

### references/fava_features.md

# Fava Reference

## Official Documentation

- **Fava Documentation**: https://beancount.github.io/fava/
- **Fava GitHub**: https://github.com/beancount/fava

## Overview

Fava is a web-based interface for Beancount that provides:
- Visual reports and charts
- Easy navigation of accounts and transactions
- Interactive query interface
- Document management
- Import and reconciliation tools
- Editor with syntax highlighting

## Fava Features

### Editor

The editor provides a convenient way to edit Beancount source files directly in the browser.

**Features**:
- Syntax highlighting
- Auto-completion for accounts, payees, tags
- Trailing whitespace highlighted in red
- Tab key for indentation (press Escape then Tab to exit)
- Jump to latest `insert-entry` position by default

**Configuration**:
Use `default-file` option to specify which file opens by default:
```beancount
2024-01-01 custom "fava-option" "default-file" "transactions/2024.beancount"
```

### Query Interface

Execute BQL queries like the `bean-query` command-line tool.

**Charts**: Fava displays charts for queries with exactly two columns:
- First column: date or string
- Second column: inventory

Example query that generates a chart:
```sql
SELECT
    payee,
    SUM(COST(position)) AS balance
WHERE
    account ~ 'Expenses'
GROUP BY payee, account
```

**Export Formats**:
- CSV (default)
- XLSX and ODS (install with `pip3 install fava[excel]`)

### Adding Transactions

**Quick Add**: Click `+` button or press `n` keyboard shortcut

**Features**:
- Form-based transaction entry
- Tags and links: Add in narration field separated by spaces (e.g., `narration #tag ^link`)
- Bookmark: Add `#add-transaction` to any URL to open form on load

**Insertion Position**: Configure with `insert-entry` option (see Options section)

### Up-to-Date Indicators

Visual indicators showing how current your accounts are:

**Colors**:
- **Green**: Recent activity (balance or transaction within lookback period)
- **Grey**: No activity for extended period
- **Red**: Overdue for balance assertion

**Configuration**:
```beancount
2024-01-01 custom "fava-option" "uptodate-indicator-grey-lookback-days" "60"
```

### Import System

Import transactions from external sources (CSV, OFX, etc.).

**Setup**:
1. Create import configuration file
2. Set `import-config` option pointing to config file
3. Set `import-dirs` option for directories to scan

```beancount
2024-01-01 custom "fava-option" "import-config" "importers/config.py"
2024-01-01 custom "fava-option" "import-dirs" "downloads/"
```

**Supported Entry Types**: Transaction, Balance, Note

**Special Metadata**: `__source__` displays original data (CSV row, XML fragment) in import interface. All metadata starting with underscore is stripped before saving.

### Document Management

Link and browse documents attached to your accounts.

**Linking Documents**:
```beancount
2024-01-15 document Assets:Bank:Checking "statements/2024-01-statement.pdf"
```

**Features**:
- Browse documents by account
- Search functionality
- View documents within Fava
- Upload new documents

### Budgets

Define budgets using custom directives:

```beancount
2024-01-01 custom "budget" Expenses:Coffee      "daily"      4.00 EUR
2024-01-01 custom "budget" Expenses:Books       "weekly"    20.00 EUR
2024-01-01 custom "budget" Expenses:Groceries   "monthly"   400.00 EUR
2024-01-01 custom "budget" Expenses:Electricity "quarterly"  85.00 EUR
2024-01-01 custom "budget" Expenses:Holiday     "yearly"   2500.00 EUR
```

**Frequencies**: `daily`, `weekly`, `monthly`, `quarterly`, `yearly`

**Budget Logic**:
- Budgets are valid until next budget directive for that account
- Broken down to daily budget internally
- Summed up for date ranges as needed
- Very flexible: monthly budget can be overridden by weekly budget

**Visualization**:
- Net Profit and Expenses charts show budget data
- Income Statement report shows budget vs. actual
- Changes (monthly) and Balances (monthly) reports show budget information

## Fava Options

Configure Fava behavior with custom directives:

```beancount
2024-01-01 custom "fava-option" "option-name" "value"
```

### Language

**Default**: Detected from browser

**Supported Languages**: `bg`, `ca`, `zh_CN`, `zh_TW`, `nl`, `en`, `fr`, `de`, `ja`, `fa`, `pt`, `pt_BR`, `ru`, `sk`, `es`, `sv`, `uk`

```beancount
2024-01-01 custom "fava-option" "language" "es"
```

### Locale

**Default**: Not set (or `en` if `render_commas` option is set)

Controls number formatting:
- `en_IN`: `11,11,111.33`
- `en`: `1,111,111.33`
- `de`: `1.111.111,33`

```beancount
2024-01-01 custom "fava-option" "locale" "en"
```

### Default File

Specify default file for editor:

```beancount
2024-01-01 custom "fava-option" "default-file" "transactions/2024.beancount"
; Or without argument uses the file containing this option:
2024-01-01 custom "fava-option" "default-file"
```

### Default Page

**Default**: `income_statement/`

Landing page when visiting Fava:

```beancount
2024-01-01 custom "fava-option" "default-page" "balance_sheet/"
; With filters:
2024-01-01 custom "fava-option" "default-page" "balance_sheet/?time=year-2+-+year"
```

### Fiscal Year End

**Default**: `12-31`

Last day of fiscal year in `%m-%d` format:

```beancount
2024-01-01 custom "fava-option" "fiscal-year-end" "06-30"  ; Australia/NZ
2024-01-01 custom "fava-option" "fiscal-year-end" "04-05"  ; UK
```

Enables filters: `FY2024`, `FY2024-Q3`, `fiscal_year`, `fiscal_quarter`

### Indent

**Default**: `2`

Number of spaces for indentation:

```beancount
2024-01-01 custom "fava-option" "indent" "4"
```

### Insert Entry

Specify where entries are inserted based on account patterns:

```beancount
2024-01-01 custom "fava-option" "insert-entry" "Expenses:Food"
2024-01-01 custom "fava-option" "insert-entry" "Assets:Bank"
```

**Logic**:
- Matches account of last posting in transaction
- Inserts before datewise latest matching option before entry date
- Falls back to end of default file if no match

### Auto Reload

**Default**: `false`

Automatically reload page when file changes:

```beancount
2024-01-01 custom "fava-option" "auto-reload" "true"
```

**Behavior**:
- `false`: Shows notification you can click to reload
- `true`: Reloads automatically
- Always reloads for user interactions (uploads, adding transactions)

### Unrealized

**Default**: `Unrealized`

Subaccount of Equity for unrealized gains when showing at market value:

```beancount
2024-01-01 custom "fava-option" "unrealized" "UnrealizedGains"
```

### Currency Column

**Default**: `61`

Column position for currency alignment in editor:

```beancount
2024-01-01 custom "fava-option" "currency-column" "80"
```

**Effects**:
- Aligns currencies when saving/formatting
- Shows vertical line in editor at this column

### Sidebar Show Queries

**Default**: `5`

Maximum number of saved queries to show in sidebar:

```beancount
2024-01-01 custom "fava-option" "sidebar-show-queries" "10"
; Or hide completely:
2024-01-01 custom "fava-option" "sidebar-show-queries" "0"
```

### Upcoming Events

**Default**: `7`

Days ahead to show upcoming events notification:

```beancount
2024-01-01 custom "fava-option" "upcoming-events" "14"
; Or disable:
2024-01-01 custom "fava-option" "upcoming-events" "0"
```

### Account Display Options

Control which accounts appear in trees:

```beancount
; Don't show closed accounts
2024-01-01 custom "fava-option" "show-closed-accounts" "false"

; Don't show accounts with zero transactions
2024-01-01 custom "fava-option" "show-accounts-with-zero-transactions" "false"

; Don't show accounts with zero balance
2024-01-01 custom "fava-option" "show-accounts-with-zero-balance" "false"
```

**Note**: Accounts with non-zero balance always show

### Collapse Pattern

Collapse accounts matching regex:

```beancount
; Collapse all third-level accounts
2024-01-01 custom "fava-option" "collapse-pattern" ".*:.*:.*"

; Collapse specific patterns
2024-01-01 custom "fava-option" "collapse-pattern" "Expenses:Food:.*"
```

### Use External Editor

**Default**: `false`

Use `beancount://` URL scheme instead of internal editor:

```beancount
2024-01-01 custom "fava-option" "use-external-editor" "true"
```

Requires [beancount_urlscheme](https://github.com/aumayr/beancount_urlscheme) project.

### Account Journal Include Children

**Default**: `true`

Include sub-account entries in account journal:

```beancount
2024-01-01 custom "fava-option" "account-journal-include-children" "false"
```

### Import Configuration

```beancount
2024-01-01 custom "fava-option" "import-config" "path/to/import_config.py"
2024-01-01 custom "fava-option" "import-dirs" "downloads/"
2024-01-01 custom "fava-option" "import-dirs" "bank-exports/"
```

### Invert Income/Liabilities/Equity

**Default**: `false`

Flip sign of Income, Liabilities, and Equity accounts:

```beancount
2024-01-01 custom "fava-option" "invert-income-liabilities-equity" "true"
```

**Effect**:
- Makes net profit chart show positive numbers when income > expenses
- Only affects income statement and balance sheet
- Journal and account pages unaffected

### Conversion Currencies

Specify currencies for conversion dropdown:

```beancount
2024-01-01 custom "fava-option" "conversion-currencies" "USD"
2024-01-01 custom "fava-option" "conversion-currencies" "EUR"
2024-01-01 custom "fava-option" "conversion-currencies" "GBP"
```

**Default**: All operating currencies + ISO 4217 currency codes

## Reports Available in Fava

### Balance Sheet
- Assets, Liabilities, Equity
- Net Worth calculation
- Historical date viewing
- Hierarchical account display

### Income Statement
- Income and Expenses for period
- Net income/loss
- Comparative period analysis
- Budget vs. actual when budgets defined

### Trial Balance
- All accounts with balances
- Debits and credits must balance
- Useful for reconciliation
- Exportable

### Journal
- Chronological transaction list
- Filter by account, date, tag, link
- Direct editing (if file is writable)
- Add documents and notes

### Account View
- Detailed transaction history
- Running balance
- Charts and statistics
- Quick access to related accounts

### Holdings
- Investment portfolio summary
- Current market value
- Cost basis and unrealized gains/losses
- Price history and performance

### Commodity View
- Historical prices
- Price charts
- Conversion rates
- Source links

### Documents
- Linked files organized by account
- Search functionality
- View within Fava

## Keyboard Shortcuts

- `n`: Open add transaction form
- `?`: Show keyboard shortcuts help

## Tips for Using Fava

### Hierarchical Account Structure

Design accounts for effective visualization:

**Good**:
```
Expenses:Food:Groceries
Expenses:Food:Dining:Restaurants
Expenses:Food:Dining:Coffee
Expenses:Utilities:Electricity
Expenses:Utilities:Water
```

**Benefits**:
- Collapsible in interface
- Easier to see category totals
- Better drill-down capability
- More flexible reporting

### Regular Workflow

**Monthly close**:
1. Import transactions from all accounts
2. Categorize and tag transactions
3. Add balance assertions
4. Run month-end reports
5. Compare to budget
6. Document anomalies

**Reconciliation**:
1. Download bank statement
2. Import into Fava
3. Match imported to existing
4. Add missing transactions
5. Add balance assertion
6. Verify no discrepancies

### Useful Saved Queries

Save frequently-used queries:
- Monthly expense breakdown
- Savings rate tracker
- Category budget vs. actual
- Investment performance dashboard
- Cash flow projection

### Performance Tips

For large ledgers:
- Use `collapse-pattern` to hide detail accounts
- Set `show-accounts-with-zero-balance` to false
- Limit query result sets with LIMIT clause
- Consider splitting files by year

### references/financial_analysis.md

# Financial Analysis Guide

## Key Financial Metrics

### Net Worth
**Formula**: `Assets - Liabilities`

**Interpretation**:
- Positive = Solvent (own more than owe)
- Negative = Insolvent (owe more than own)
- Track changes over time to measure wealth accumulation

### Savings Rate
**Formula**: `(Income - Expenses) / Income × 100%`

**Benchmarks**:
- 0-5%: Critical - limited financial resilience
- 5-10%: Below average - vulnerable to emergencies
- 10-20%: Average - building foundation
- 20-30%: Good - strong financial position
- 30-50%: Excellent - accelerated wealth building
- 50%+: Exceptional - early retirement potential

### Expense Ratio by Category
**Formula**: `Category Expenses / Total Expenses × 100%`

**Common Healthy Ranges** (vary by location/situation):
- Housing: 25-35%
- Transportation: 10-20%
- Food: 10-15%
- Utilities: 5-10%
- Insurance: 10-15%
- Savings/Investments: 20%+
- Entertainment: 5-10%
- Personal: 5-10%

### Emergency Fund Adequacy
**Formula**: `Liquid Assets / Monthly Expenses`

**Benchmarks**:
- < 1 month: Critical risk
- 1-3 months: Minimal protection
- 3-6 months: Adequate for stable employment
- 6-12 months: Strong for less stable situations
- 12+ months: Exceptional cushion

### Debt-to-Income Ratio
**Formula**: `Total Monthly Debt Payments / Gross Monthly Income × 100%`

**Benchmarks**:
- < 20%: Excellent - manageable debt
- 20-36%: Acceptable - monitor carefully
- 36-43%: Concerning - difficulty with emergencies
- > 43%: Critical - high default risk

### Investment Allocation
**Asset Classes**:
- Stocks (Equities): Higher risk, higher return potential
- Bonds (Fixed Income): Lower risk, stable returns
- Real Estate: Moderate risk, inflation hedge
- Cash/Money Market: Lowest risk, lowest returns
- Commodities: High volatility, diversification

**Age-Based Allocation Rule of Thumb**:
- Stock allocation % ≈ 100 - Age (or 110 - Age for aggressive)
- Example: Age 30 → 70% stocks, 30% bonds/cash

**Risk-Based Allocation**:
- Conservative: 30% stocks, 70% bonds/cash
- Moderate: 60% stocks, 40% bonds/cash
- Aggressive: 80% stocks, 20% bonds/cash

## Spending Analysis

### Identify Spending Patterns

**Monthly Trends**:
- Look for seasonal variations (holidays, summer travel)
- Identify recurring unnecessary expenses
- Track impulse vs. planned purchases

**Category Deep-Dive**:
1. List top 5 expense categories
2. Within each, identify largest individual expenses
3. Classify as: Essential, Beneficial, or Discretionary
4. Target 10-20% reduction in discretionary

**Red Flags**:
- Increasing total expenses faster than income
- High percentage on discretionary items
- Frequent overdrafts or credit card debt accumulation
- Savings rate declining over time

### Optimization Strategies

**Housing** (if >35% of expenses):
- Consider refinancing mortgage
- Explore roommate options
- Evaluate relocation to lower cost area
- Negotiate rent reduction

**Transportation** (if >20% of expenses):
- Use public transit when possible
- Carpool or bike for short trips
- Consolidate errands to reduce fuel
- Consider car-free or one-car household

**Food** (if >15% of expenses):
- Meal plan weekly before shopping
- Reduce dining out frequency
- Buy generic brands for staples
- Use loyalty programs and coupons
- Reduce food waste through better storage

**Subscriptions** (often overlooked):
- Audit all monthly subscriptions
- Cancel unused services
- Rotate streaming services seasonally
- Share family plans where applicable

## Investment Analysis

### Performance Metrics

**Return on Investment (ROI)**:
```
ROI = (Current Value - Initial Investment) / Initial Investment × 100%
```

**Annualized Return**:
```
Annualized Return = (Ending Value / Beginning Value)^(1/Years) - 1
```

**Volatility/Risk**:
- Standard deviation of returns
- Maximum drawdown (largest peak-to-trough decline)
- Sharpe ratio (return per unit of risk)

### Portfolio Review Checklist

1. **Diversification**: Spread across asset classes, sectors, geographies
2. **Rebalancing**: Restore target allocation (annually or when 5%+ drift)
3. **Cost Analysis**: Minimize expense ratios and trading fees
4. **Tax Efficiency**: Use tax-advantaged accounts optimally
5. **Performance vs Benchmarks**: Compare to relevant indices
6. **Risk Alignment**: Matches current risk tolerance and timeline

### Common Investment Mistakes

- **Emotional Trading**: Buying high (greed) and selling low (fear)
- **Concentration Risk**: Too much in single stock/sector
- **Timing the Market**: Statistically unsuccessful long-term
- **High Fees**: Compound to significantly reduce returns
- **Ignoring Taxes**: Trigger unnecessary capital gains
- **Insufficient Diversification**: Over-exposure to employer stock

## Budget Creation

### Zero-Based Budget
Assign every dollar a purpose: Income - Expenses - Savings = 0

**Steps**:
1. Calculate monthly net income
2. List all fixed expenses (rent, utilities, insurance)
3. Estimate variable expenses (food, entertainment)
4. Allocate remaining to savings/debt/goals
5. Track actual spending vs. budget monthly
6. Adjust budget based on reality

### 50/30/20 Rule
Simple allocation framework:
- 50% Needs (housing, food, utilities, transportation, insurance)
- 30% Wants (entertainment, dining out, hobbies)
- 20% Savings (emergency fund, retirement, debt payoff)

### Envelope System
Physical or digital "envelopes" for spending categories:
- Allocate fixed amount per category monthly
- Spend only what's in envelope
- Forces awareness and restraint
- Particularly effective for discretionary spending

## Goal Setting

### SMART Financial Goals

**Specific**: "Save $20,000" not "Save more"
**Measurable**: Track progress numerically
**Achievable**: Realistic given income/expenses
**Relevant**: Aligned with values and priorities
**Time-bound**: "By December 2025" not "Someday"

**Examples**:
- Emergency Fund: "Save $15,000 (6 months expenses) by Dec 2025"
- Debt Payoff: "Pay off $8,000 credit card by June 2025"
- Investment: "Contribute $6,000 to retirement account in 2024"
- Purchase: "Save $5,000 for vacation by August 2024"

### Prioritization Framework

**Priority Order**:
1. Basic needs (food, shelter, utilities)
2. Minimum debt payments
3. Emergency fund ($1,000 starter, then 3-6 months expenses)
4. Employer retirement match (free money)
5. High-interest debt payoff (>7% interest)
6. Remaining retirement contributions
7. Other savings goals (house, education)
8. Low-interest debt payoff (<4% interest)
9. Additional investments

## Cash Flow Management

### Positive Cash Flow
**Income > Expenses**: Building wealth over time
- Automatically transfer surplus to savings/investments
- Increase retirement contributions
- Build sinking funds for future expenses

### Neutral Cash Flow
**Income = Expenses**: Living paycheck to paycheck
- Create buffer with small spending cuts
- Seek income increase opportunities
- Build emergency fund gradually

### Negative Cash Flow
**Income < Expenses**: Unsustainable trajectory
- **Immediate action required**
- Cut discretionary expenses completely
- Reduce essential expenses where possible
- Increase income (overtime, side gig, better job)
- Avoid new debt
- Consider financial counseling

### Irregular Income Management
For freelancers, commission-based, seasonal workers:

1. Calculate average monthly income (past 12 months)
2. Budget based on lowest monthly income
3. Save excess in buffer account during high months
4. Maintain larger emergency fund (9-12 months)
5. Prepay essential expenses during abundant periods

## Tax Optimization

### Tax-Advantaged Accounts

**Retirement Accounts**:
- Traditional 401(k)/IRA: Pre-tax contributions, taxed on withdrawal
- Roth 401(k)/IRA: After-tax contributions, tax-free growth and withdrawal
- Consider current vs. retirement tax bracket

**Health Savings Account (HSA)** (if applicable):
- Triple tax advantage: deductible contribution, tax-free growth, tax-free medical withdrawals
- Can invest for long-term growth
- Effectively a supplementary retirement account

**Education Savings**:
- 529 Plans: Tax-free growth for qualified education expenses
- Coverdell ESA: More investment flexibility, lower limits

### Tax-Loss Harvesting
- Sell investments at loss to offset capital gains
- Reduces tax liability
- Immediately reinvest in similar (not identical) asset
- Beware wash-sale rule (30 days)

### Strategic Charitable Giving
- Donate appreciated assets (stocks) instead of cash
- Avoid capital gains tax while getting deduction
- Bunch donations in high-income years

## Financial Independence Metrics

### FI Number
**Formula**: `Annual Expenses × 25`

Based on 4% safe withdrawal rate.

**Example**: If you spend $40,000/year, you need $1,000,000 to be financially independent.

### Years to FI
**Formula**: Based on savings rate

| Savings Rate | Years to FI |
|--------------|-------------|
| 10%          | 51 years    |
| 25%          | 32 years    |
| 50%          | 17 years    |
| 65%          | 10 years    |
| 75%          | 7 years     |

### Coast FI
Amount needed now to reach FI at traditional retirement age with no additional contributions.

**Formula**: `FI Number / (1 + Return)^Years`

**Example**: Need $1M at age 65 (currently 35), 7% return:
Coast FI = $1,000,000 / (1.07)^30 = $131,367

## Risk Assessment

### Risk Tolerance Questionnaire

**Investment Timeline**:
- < 3 years: Conservative (minimal stock exposure)
- 3-10 years: Moderate (balanced allocation)
- 10+ years: Can tolerate higher risk/volatility

**Emotional Capacity**:
- How would you react to 20% portfolio decline?
  - Panic sell: Low risk tolerance
  - Hold steady: Moderate risk tolerance
  - Buy more: High risk tolerance

**Financial Capacity**:
- Emergency fund: 6+ months = higher capacity
- Stable income: Higher capacity
- Major expenses coming: Lower capacity
- Other income sources: Higher capacity

### Risk vs. Return Trade-off

**General Principle**: Higher potential returns require accepting higher volatility and loss potential.

**Historical Annual Returns** (US markets, 1926-2023):
- Stocks: ~10% (with high volatility)
- Bonds: ~5-6% (with low volatility)
- Cash: ~3% (with minimal volatility)

**Inflation**: ~3% average
- Investments must outpace inflation to build real wealth
- Cash loses purchasing power over time


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "y1feng200156",
  "slug": "beancount-skill",
  "displayName": "Personal Finance Beancount",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770560543215,
    "commit": "https://github.com/openclaw/skills/commit/18d1d45dc14f3136c744cc9bb8ff64df34626751"
  },
  "history": []
}
```

### scripts/analyze_beancount.py

```python
#!/usr/bin/env python3
"""
Beancount Analysis Helper Script

Provides common financial analysis queries for Beancount files.
Run this script with a beancount file to get quick insights.

Usage:
    python analyze_beancount.py <beancount_file> [options]

Options:
    --net-worth              Calculate current net worth
    --monthly-expenses       Show monthly expenses breakdown
    --savings-rate           Calculate savings rate
    --top-expenses N         Show top N expense categories (default: 10)
    --year YYYY              Filter by specific year
    --month MM               Filter by specific month
    --account PATTERN        Filter by account pattern
"""

import sys
import argparse
from datetime import datetime
from decimal import Decimal
from collections import defaultdict

try:
    from beancount import loader
    from beancount.core import data, getters, convert, realization
    from beancount.query import query
    from beancount.core.number import D
except ImportError:
    print("Error: beancount package not installed.")
    print("Install with: pip install beancount")
    sys.exit(1)


def load_beancount_file(filename):
    """Load and validate a Beancount file."""
    entries, errors, options = loader.load_file(filename)
    
    if errors:
        print(f"⚠️  Found {len(errors)} errors in the file:")
        for error in errors[:5]:  # Show first 5 errors
            print(f"  - {error}")
        if len(errors) > 5:
            print(f"  ... and {len(errors) - 5} more errors")
        print()
    
    return entries, options


def calculate_net_worth(entries, options):
    """Calculate current net worth (Assets - Liabilities)."""
    operating_currency = options.get('operating_currency', ['USD'])[0]
    
    real_root = realization.realize(entries)
    
    assets = realization.get(real_root, 'Assets')
    liabilities = realization.get(real_root, 'Liabilities')
    
    assets_balance = assets.balance.reduce(convert.get_units) if assets else {}
    liabilities_balance = liabilities.balance.reduce(convert.get_units) if liabilities else {}
    
    # Convert to operating currency
    assets_total = sum(
        pos.units.number for pos in assets_balance.get_positions()
        if pos.units.currency == operating_currency
    )
    
    liabilities_total = sum(
        pos.units.number for pos in liabilities_balance.get_positions()
        if pos.units.currency == operating_currency
    )
    
    net_worth = assets_total + liabilities_total  # Liabilities are negative
    
    return {
        'assets': assets_total,
        'liabilities': abs(liabilities_total),
        'net_worth': net_worth,
        'currency': operating_currency
    }


def calculate_monthly_expenses(entries, options, year=None, month=None):
    """Calculate expenses by month and category."""
    operating_currency = options.get('operating_currency', ['USD'])[0]
    monthly_data = defaultdict(lambda: defaultdict(Decimal))
    
    for entry in entries:
        if not isinstance(entry, data.Transaction):
            continue
        
        # Filter by year/month if specified
        if year and entry.date.year != year:
            continue
        if month and entry.date.month != month:
            continue
        
        period = f"{entry.date.year}-{entry.date.month:02d}"
        
        for posting in entry.postings:
            if posting.account.startswith('Expenses:'):
                if posting.units.currency == operating_currency:
                    # Get top-level expense category
                    parts = posting.account.split(':')
                    category = parts[1] if len(parts) > 1 else 'Other'
                    monthly_data[period][category] += posting.units.number
    
    return dict(monthly_data)


def calculate_savings_rate(entries, options, year=None):
    """Calculate savings rate (Income - Expenses) / Income."""
    operating_currency = options.get('operating_currency', ['USD'])[0]
    
    total_income = Decimal(0)
    total_expenses = Decimal(0)
    
    for entry in entries:
        if not isinstance(entry, data.Transaction):
            continue
        
        if year and entry.date.year != year:
            continue
        
        for posting in entry.postings:
            if posting.units.currency == operating_currency:
                if posting.account.startswith('Income:'):
                    total_income -= posting.units.number  # Income is negative
                elif posting.account.startswith('Expenses:'):
                    total_expenses += posting.units.number
    
    if total_income == 0:
        return None
    
    savings = total_income - total_expenses
    savings_rate = (savings / total_income) * 100
    
    return {
        'income': total_income,
        'expenses': total_expenses,
        'savings': savings,
        'savings_rate': savings_rate,
        'currency': operating_currency
    }


def get_top_expenses(entries, options, n=10, year=None):
    """Get top N expense categories."""
    operating_currency = options.get('operating_currency', ['USD'])[0]
    expenses_by_account = defaultdict(Decimal)
    
    for entry in entries:
        if not isinstance(entry, data.Transaction):
            continue
        
        if year and entry.date.year != year:
            continue
        
        for posting in entry.postings:
            if posting.account.startswith('Expenses:'):
                if posting.units.currency == operating_currency:
                    expenses_by_account[posting.account] += posting.units.number
    
    # Sort by amount descending
    sorted_expenses = sorted(
        expenses_by_account.items(),
        key=lambda x: x[1],
        reverse=True
    )
    
    return sorted_expenses[:n]


def format_currency(amount, currency='USD'):
    """Format amount as currency."""
    return f"{currency} {amount:,.2f}"


def print_net_worth(entries, options):
    """Print net worth report."""
    result = calculate_net_worth(entries, options)
    
    print("\n" + "="*50)
    print("NET WORTH SUMMARY")
    print("="*50)
    print(f"Assets:      {format_currency(result['assets'], result['currency'])}")
    print(f"Liabilities: {format_currency(result['liabilities'], result['currency'])}")
    print("-" * 50)
    print(f"Net Worth:   {format_currency(result['net_worth'], result['currency'])}")
    print("="*50 + "\n")


def print_monthly_expenses(entries, options, year=None):
    """Print monthly expenses report."""
    monthly_data = calculate_monthly_expenses(entries, options, year=year)
    operating_currency = options.get('operating_currency', ['USD'])[0]
    
    print("\n" + "="*70)
    print(f"MONTHLY EXPENSES BREAKDOWN{' - ' + str(year) if year else ''}")
    print("="*70)
    
    for period in sorted(monthly_data.keys()):
        print(f"\n{period}:")
        print("-" * 70)
        
        categories = monthly_data[period]
        total = sum(categories.values())
        
        # Sort by amount
        for category, amount in sorted(categories.items(), key=lambda x: x[1], reverse=True):
            percentage = (amount / total * 100) if total > 0 else 0
            print(f"  {category:30} {format_currency(amount, operating_currency):>15}  ({percentage:5.1f}%)")
        
        print("-" * 70)
        print(f"  {'TOTAL':30} {format_currency(total, operating_currency):>15}")
    
    print("="*70 + "\n")


def print_savings_rate(entries, options, year=None):
    """Print savings rate report."""
    result = calculate_savings_rate(entries, options, year=year)
    
    if result is None:
        print("\n⚠️  No income data found. Cannot calculate savings rate.\n")
        return
    
    print("\n" + "="*50)
    print(f"SAVINGS RATE{' - ' + str(year) if year else ''}")
    print("="*50)
    print(f"Income:       {format_currency(result['income'], result['currency'])}")
    print(f"Expenses:     {format_currency(result['expenses'], result['currency'])}")
    print(f"Savings:      {format_currency(result['savings'], result['currency'])}")
    print("-" * 50)
    print(f"Savings Rate: {result['savings_rate']:.2f}%")
    
    # Provide interpretation
    rate = result['savings_rate']
    if rate < 5:
        interpretation = "Critical - Limited financial resilience"
    elif rate < 10:
        interpretation = "Below average - Vulnerable to emergencies"
    elif rate < 20:
        interpretation = "Average - Building foundation"
    elif rate < 30:
        interpretation = "Good - Strong financial position"
    elif rate < 50:
        interpretation = "Excellent - Accelerated wealth building"
    else:
        interpretation = "Exceptional - Early retirement potential"
    
    print(f"Assessment:   {interpretation}")
    print("="*50 + "\n")


def print_top_expenses(entries, options, n=10, year=None):
    """Print top expense categories."""
    top_expenses = get_top_expenses(entries, options, n=n, year=year)
    operating_currency = options.get('operating_currency', ['USD'])[0]
    
    print("\n" + "="*70)
    print(f"TOP {n} EXPENSE CATEGORIES{' - ' + str(year) if year else ''}")
    print("="*70)
    
    total = sum(amount for _, amount in top_expenses)
    
    for i, (account, amount) in enumerate(top_expenses, 1):
        percentage = (amount / total * 100) if total > 0 else 0
        print(f"{i:2}. {account:45} {format_currency(amount, operating_currency):>15}  ({percentage:5.1f}%)")
    
    print("-" * 70)
    print(f"    {'TOTAL':45} {format_currency(total, operating_currency):>15}")
    print("="*70 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description='Analyze Beancount financial data',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument('filename', help='Beancount file to analyze')
    parser.add_argument('--net-worth', action='store_true', help='Calculate net worth')
    parser.add_argument('--monthly-expenses', action='store_true', help='Show monthly expenses')
    parser.add_argument('--savings-rate', action='store_true', help='Calculate savings rate')
    parser.add_argument('--top-expenses', type=int, nargs='?', const=10, metavar='N',
                       help='Show top N expense categories (default: 10)')
    parser.add_argument('--year', type=int, help='Filter by year')
    parser.add_argument('--all', action='store_true', help='Run all reports')
    
    args = parser.parse_args()
    
    # Load Beancount file
    print(f"\n📊 Loading {args.filename}...")
    entries, options = load_beancount_file(args.filename)
    print(f"✅ Loaded {len(entries)} entries\n")
    
    # If no specific report requested, show all
    if not any([args.net_worth, args.monthly_expenses, args.savings_rate, args.top_expenses is not None]) or args.all:
        args.net_worth = True
        args.monthly_expenses = True
        args.savings_rate = True
        args.top_expenses = 10
    
    # Generate requested reports
    if args.net_worth:
        print_net_worth(entries, options)
    
    if args.savings_rate:
        print_savings_rate(entries, options, year=args.year)
    
    if args.top_expenses is not None:
        print_top_expenses(entries, options, n=args.top_expenses, year=args.year)
    
    if args.monthly_expenses:
        print_monthly_expenses(entries, options, year=args.year)


if __name__ == '__main__':
    main()
```

