# Finance Skill

Personal finance memory layer. Parse statements, store transactions, query spending.

## Data Location
- Transactions: `~/.openclaw/workspace/finance/transactions.json`
- Raw statements: `~/.openclaw/workspace/finance/statements/`

*Storage convention: OpenClaw workspace (`~/.openclaw/workspace/`) is the standard location for persistent user data. This matches where session-memory and other hooks store agent data. Credentials/config would go in `~/.config/finance/` if needed.*

## Tools

### 1. Parse Statement
When user shares a statement (image or PDF):

**⚠️ IMPORTANT: Telegram/channel previews truncate PDFs!**
Always extract with pypdf first to get ALL pages:

```bash
python3 -c "
import pypdf
reader = pypdf.PdfReader('/path/to/statement.pdf')
for i, page in enumerate(reader.pages):
    print(f'=== PAGE {i+1} ===')
    print(page.extract_text())
"
```

Then parse the full text output:
1. Extract transactions from ALL pages
2. Return JSON array: `[{date, merchant, amount, category}, ...]`
3. Run `scripts/add-transactions.sh` to append to store
4. **Verify total matches statement** (sum of expenses should equal "Total purchases")

**Extraction format:**
```
Each transaction: {"date": "YYYY-MM-DD", "merchant": "name", "amount": -XX.XX, "category": "food|transport|shopping|bills|entertainment|health|travel|other"}
Negative = expense, positive = income/refund.
```

**Categories:**
- food: restaurants, groceries, coffee, fast food
- transport: Waymo, Uber, gas, public transit
- shopping: retail, online purchases
- bills: utilities, subscriptions
- entertainment: movies, concerts, theme parks
- health: pharmacy, doctors
- travel: hotels, flights

### 2. Query Transactions
User asks about spending → read transactions.json → filter/aggregate → answer

**Example queries:**
- "How much did I spend last month?" → sum all negative amounts in date range
- "What did I spend on food?" → filter by category
- "Show my biggest expenses" → sort by amount

### 3. Add Manual Transaction
User says "I spent $X at Y" → append to transactions.json

## File Format

```json
{
  "transactions": [
    {
      "id": "uuid",
      "date": "2026-02-01",
      "merchant": "Whole Foods",
      "amount": -87.32,
      "category": "food",
      "source": "statement-2026-01.pdf",
      "added": "2026-02-09T19:48:00Z"
    }
  ],
  "accounts": [
    {
      "id": "uuid",
      "name": "Coinbase Card",
      "type": "credit",
      "lastUpdated": "2026-02-09T19:48:00Z"
    }
  ]
}
```

## Usage Flow

1. User: *shares statement image*
2. Agent: extracts transactions via vision, confirms count
3. Agent: runs add script to store
4. User: "how much did I spend on food?"
5. Agent: reads store, filters, answers

## Dependencies
- `jq` — for JSON transaction storage and querying (`apt install jq` / `brew install jq`)
- `pypdf` — for full PDF text extraction (`pip3 install pypdf`)

## Lessons Learned
- **Telegram truncates PDF previews** — always use pypdf to get all pages
- **Verify totals** — sum extracted expenses and compare to statement total before importing
- **Coinbase Card** — no Plaid support, statement upload only

## Future: Plaid Integration
- Add `finance_connect` tool for Plaid OAuth flow
- Auto-sync transactions from connected banks
- Same query interface, different data source

## [Additional Markdown]

### README.md

# Finance Skill for OpenClaw

Personal finance memory layer for OpenClaw. Parse bank statements, store transactions, query your spending with natural language.

## Features

- **Statement Parsing** — Upload PDF statements, AI extracts transactions automatically
- **Transaction Storage** — Local JSON store, no cloud, your data stays yours
- **Natural Queries** — "How much did I spend on food?" / "Show my biggest expenses"
- **Category Breakdown** — Auto-categorizes: groceries, restaurants, transport, entertainment, etc.

## Installation

```bash
# Clone into your OpenClaw skills directory
cd ~/.openclaw/skills
git clone https://github.com/safaiyeh/finance-skill.git finance
```

Or with ClawHub (coming soon):
```bash
clawhub install finance
```

## Usage

**Parse a statement:**
Share a PDF statement with your OpenClaw agent. It will:
1. Extract all transactions using pypdf
2. Categorize them automatically
3. Store in `~/.openclaw/workspace/finance/transactions.json`

**Query your spending:**
- "How much did I spend last month?"
- "What did I spend on food?"
- "Show my biggest expenses"
- "How much on Uber this year?"

## Data Storage

All data is stored locally:
- `~/.openclaw/workspace/finance/transactions.json` — your transactions
- `~/.openclaw/workspace/finance/statements/` — original statements

No cloud. No sync. Your financial data stays on your machine.

## Scripts

```bash
# Add transactions from JSON
echo '[{"date":"2026-01-15","merchant":"Starbucks","amount":-5.50,"category":"food"}]' | ./scripts/add-transactions.sh "manual"

# Query spending summary
./scripts/query.sh summary

# Query by category
./scripts/query.sh category food

# Search merchants
./scripts/query.sh search starbucks

# Recent transactions
./scripts/query.sh recent 10
```

## Requirements

- OpenClaw
- `jq` (`apt install jq` / `brew install jq`)
- Python 3 with `pypdf` (`pip3 install pypdf`)

## Roadmap

- [ ] Plaid integration for real-time bank sync
- [ ] Multi-currency support
- [ ] Budget tracking & alerts
- [ ] Export to CSV

## License

MIT

---

Built by [@jsontsx](https://x.com/jsontsx) while dogfooding personal finance automation.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "safaiyeh",
  "slug": "finance-skill",
  "displayName": "Finance Skill",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1770816253795,
    "commit": "https://github.com/openclaw/skills/commit/456dde77dff45dbacea044a8fce96725602ddd7e"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770687690011,
      "commit": "https://github.com/openclaw/skills/commit/d1c54257b300c082bd7fce8fef22cde08e0a7cb5"
    }
  ]
}
```

### scripts/add-transactions.sh

```shell
#!/bin/bash
# Add transactions to the store
# Usage: echo '[{...}]' | ./add-transactions.sh [source_name]

FINANCE_DIR="${HOME}/.openclaw/workspace/finance"
STORE="${FINANCE_DIR}/transactions.json"
SOURCE="${1:-manual}"

mkdir -p "$FINANCE_DIR/statements"

# Initialize store if doesn't exist
if [ ! -f "$STORE" ]; then
  echo '{"transactions":[],"accounts":[]}' > "$STORE"
fi

# Read new transactions from stdin
NEW_TXS=$(cat)

# Add source and timestamp to each transaction, merge into store
jq --arg source "$SOURCE" --arg now "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
  --argjson new "$NEW_TXS" \
  '.transactions += ($new | map(. + {source: $source, added: $now, id: (now | tostring + "-" + (. | @base64 | .[0:8]))}))' \
  "$STORE" > "${STORE}.tmp" && mv "${STORE}.tmp" "$STORE"

echo "Added $(echo "$NEW_TXS" | jq length) transactions from $SOURCE"
```

### scripts/query.sh

```shell
#!/bin/bash
# Query transactions
# Usage: ./query.sh [command] [args]
# Commands: summary, category, range, search

STORE="${HOME}/.openclaw/workspace/finance/transactions.json"

if [ ! -f "$STORE" ]; then
  echo "No transactions found"
  exit 1
fi

case "$1" in
  summary)
    # Overall spending summary
    jq -r '.transactions | group_by(.category) | map({category: .[0].category, total: (map(.amount) | add), count: length}) | sort_by(.total) | .[] | "\(.category): $\(.total | fabs | . * 100 | floor / 100) (\(.count) txns)"' "$STORE"
    ;;
  category)
    # Filter by category
    jq --arg cat "$2" '.transactions | map(select(.category == $cat))' "$STORE"
    ;;
  range)
    # Filter by date range: ./query.sh range 2026-01-01 2026-01-31
    jq --arg start "$2" --arg end "$3" '.transactions | map(select(.date >= $start and .date <= $end))' "$STORE"
    ;;
  search)
    # Search merchant names
    jq --arg q "$2" '.transactions | map(select(.merchant | ascii_downcase | contains($q | ascii_downcase)))' "$STORE"
    ;;
  recent)
    # Last N transactions (default 10)
    N="${2:-10}"
    jq --argjson n "$N" '.transactions | sort_by(.date) | reverse | .[:$n]' "$STORE"
    ;;
  total)
    # Total spending in date range
    jq --arg start "$2" --arg end "$3" '[.transactions[] | select(.date >= $start and .date <= $end and .amount < 0) | .amount] | add | fabs' "$STORE"
    ;;
  *)
    echo "Commands: summary, category <cat>, range <start> <end>, search <term>, recent [n], total <start> <end>"
    ;;
esac
```

