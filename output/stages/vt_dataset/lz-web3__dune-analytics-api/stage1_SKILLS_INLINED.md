---
name: dune-analytics-api
version: 1.0.0
description: "Dune Analytics API for blockchain data queries. Use for: (1) Discovering tables and inspecting schemas, (2) Executing/refreshing Dune queries, (3) SQL query optimization for Solana/EVM chains, (4) Understanding dex.trades vs dex_aggregator.trades, (5) Working with Solana transactions and log parsing, (6) Managing query parameters and results, (7) Uploading CSV/NDJSON data to Dune tables. Triggers on: Dune query, blockchain data, DEX trades, Solana transactions, on-chain analytics, query optimization, data upload, CSV upload, table discovery, find table, schema inspection."
homepage: https://github.com/LZ-Web3/dune-analytics-api-skills
metadata:
  clawdbot:
    emoji: "📊"
    requires:
      bins:
        - python3
      env:
        - DUNE_API_KEY
    primaryEnv: DUNE_API_KEY
    files:
      - "references/*"
---

# Dune Analytics API

A skill for querying and analyzing blockchain data via the [Dune Analytics](https://dune.com) API.

## Setup

```bash
pip install dune-client
```

Set `DUNE_API_KEY` via environment variable, `.env` file, or agent config.

## ⚠️ Usage Rules

1. **Read before writing SQL** — Select and read the relevant reference files (see [Reference Selection](#reference-selection)) **before** writing any query. Do not skip this step.
2. **Prefer Private Queries** — Try `is_private=True` first. Fall back to public if it fails (free plan), and notify the user.
3. **Don't create duplicates** — Reuse/update existing queries unless explicitly asked to create new ones.
4. **Confirm before updating** — Ask the user before modifying an existing query.
5. **Track credits** — Report credits consumed after each execution. See [query-execution.md](references/query-execution.md#credits-tracking).

## Reference Selection

**Before writing any SQL, route to the correct reference file(s) based on your task:**

| Task involves... | Read this reference |
|-----------------|-------------------|
| Finding tables / inspecting schema / discovering protocols | [table-discovery.md](references/table-discovery.md) |
| Wallet / address tracking / router identification | [wallet-analysis.md](references/wallet-analysis.md) |
| Table selection / common table names | [common-tables.md](references/common-tables.md) |
| SQL performance / complex joins / array ops | [sql-optimization.md](references/sql-optimization.md) |
| API calls / execution / caching / parameters | [query-execution.md](references/query-execution.md) |
| Uploading CSV/NDJSON data to Dune | [data-upload.md](references/data-upload.md) |

If your task spans multiple categories, read **all** relevant files. Do not guess table names or query patterns — the references contain critical details (e.g., specialized tables, anti-patterns) that are not covered in this overview.

## Quick Start

```python
from dune_client.client import DuneClient
from dune_client.query import QueryBase
import os

client = DuneClient(api_key=os.environ['DUNE_API_KEY'])

# Execute a query
result = client.run_query(query=QueryBase(query_id=123456), performance='medium', ping_frequency=5)
print(f"Rows: {len(result.result.rows)}")

# Get cached result (no re-execution)
result = client.get_latest_result(query_id=123456)

# Get/update SQL
sql = client.get_query(123456).sql
client.update_query(query_id=123456, query_sql="SELECT ...")

# Upload CSV data (quick, overwrites existing)
client.upload_csv(
    data="col1,col2\nval1,val2",
    description="My data",
    table_name="my_table",
    is_private=True
)

# Create table + insert (supports append)
client.create_table(
    namespace="my_user",
    table_name="my_table",
    schema=[{"name": "col1", "type": "varchar"}, {"name": "col2", "type": "double"}],
    is_private=True
)
import io
client.insert_data(
    namespace="my_user",
    table_name="my_table",
    data=io.BytesIO(b"col1,col2\nabc,1.5"),
    content_type="text/csv"
)
```

## Subscription Tiers

| Method | Description | Plan |
|--------|-------------|------|
| `run_query` | Execute saved query (supports `{{param}}`) | Free |
| `run_sql` | Execute SQL directly (no params) | Plus |

## Key Concepts

### dex.trades vs dex_aggregator.trades

| Table | Use Case | Volume |
|-------|----------|--------|
| `dex.trades` | Per-pool analysis | ⚠️ Inflated ~30% (multi-hop counted multiple times) |
| `dex_aggregator.trades` | User/wallet analysis | Accurate |

> ⚠️ **For wallet/address analysis**, use `dex_aggregator.trades` with `tx_to` matching router addresses from `dune.lz_web3.dataset_crypto_wallet_router`. Do **not** use `labels.all` for wallet router lookups. See [wallet-analysis.md](references/wallet-analysis.md) for full patterns.

Solana has no `dex_aggregator_solana.trades`. Dedupe by `tx_id`:
```sql
SELECT tx_id, MAX(amount_usd) as amount_usd
FROM dex_solana.trades
GROUP BY tx_id
```

### Data Freshness

| Layer | Delay | Example |
|-------|-------|---------|
| Raw | < 1 min | `ethereum.transactions`, `solana.transactions` |
| Decoded | 15-60 sec | `uniswap_v3_ethereum.evt_Swap` |
| Curated | ~1 hour+ | `dex.trades`, `dex_solana.trades` |

Query previous day's data after **UTC 12:00** for completeness.

## References

Detailed documentation is organized in the `references/` directory:

| File | Description |
|------|-------------|
| [table-discovery.md](references/table-discovery.md) | Table discovery: search tables by name, inspect schema/columns, list schemas and uploads |
| [query-execution.md](references/query-execution.md) | API patterns: execute, update, cache, multi-day fetch, credits tracking, subqueries |
| [common-tables.md](references/common-tables.md) | Quick reference of commonly used tables: raw, decoded, curated, community data |
| [sql-optimization.md](references/sql-optimization.md) | SQL optimization: CTE, JOIN strategies, array ops, partition pruning |
| [wallet-analysis.md](references/wallet-analysis.md) | Wallet tracking: Solana/EVM queries, multi-chain aggregation, fee analysis |
| [data-upload.md](references/data-upload.md) | Data upload: CSV/NDJSON upload, create table, insert data, manage tables, credits |

## [Additional Markdown]

### README.md

# Dune Analytics API Skill

📊 An [Agent Skill](https://github.com/agentskills/agentskills) for querying and analyzing blockchain data via the [Dune Analytics](https://dune.com) API.

## What's Included

- **API Usage** — Execute queries, manage SQL, track credits, handle parameters
- **40+ Common Tables** — Raw, decoded, curated (DEX/NFT/tokens/prices/labels) across EVM & Solana
- **SQL Optimization** — CTE patterns, JOIN strategies, array operations, partition pruning
- **Wallet Analysis** — Cross-chain wallet tracking, fee analysis, multi-chain aggregation

## Installation

### Claude Code / Codex / Gemini CLI / Cursor
```bash
# Copy to your agent's skills directory
cp -r dune-analytics-api ~/.claude/skills/
# or
cp -r dune-analytics-api ~/.codex/skills/
```

### OpenClaw
```bash
# Via ClawHub
clawhub install dune-analytics-api

# Or copy to workspace
cp -r dune-analytics-api /path/to/workspace/skills/
```

## Requirements

- Python 3.x
- `pip install dune-client`
- `DUNE_API_KEY` environment variable ([get one here](https://dune.com/settings/api))

## Structure

```
dune-analytics-api/
├── SKILL.md                      # Core skill instructions
├── README.md                     # This file
└── references/
    ├── index.md                  # Reference directory
    ├── query-execution.md        # API patterns & code examples
    ├── common-tables.md          # Dune table reference
    ├── sql-optimization.md       # SQL optimization techniques
    └── wallet-analysis.md        # Wallet tracking queries
```

## License

MIT

### references/common-tables.md

# Dune Common Tables Reference

Quick reference for frequently used tables. This is **not** an exhaustive list — if the table you need isn't listed here, use the [Table Discovery](table-discovery.md) methods to search by keyword, inspect schemas, and find decoded tables for specific protocols.

## 1. Raw Tables

Table naming: `<chain>.<table>`, e.g. `ethereum.transactions`

| Table | Description | Delay |
|-------|-------------|-------|
| `<chain>.blocks` | Block info (number, timestamp, base_fee, miner) | < 1 min |
| `<chain>.transactions` | All transactions (from/to/value/gas/hash) | < 1 min |
| `<chain>.traces` | Internal call traces (call/create/delegatecall) | < 1 min |
| `<chain>.logs` | Event logs (topics[], data) | < 1 min |
| `<chain>.creation_traces` | Contract creation records | < 1 min |

**Supported EVM chains:** ethereum, polygon, arbitrum, base, optimism, bnb, fantom, zksync, blast, linea, avalanche, gnosis, celo, scroll, etc. (40+)

**Solana raw:**

| Table | Description |
|-------|-------------|
| `solana.transactions` | Raw transactions (account_keys, log_messages, signatures) |
| `solana.blocks` | Block data |
| `solana.rewards` | Staking/voting rewards |
| `solana.account_activity` | Account-level activity |

## 2. Decoded Tables

Table naming: `<project>_<chain>.evt_<EventName>` / `<project>_<chain>.call_<FuncName>`

Examples:
- `uniswap_v3_ethereum.evt_PoolCreated` — Uniswap V3 pool creation events
- `uniswap_v3_ethereum.call_swap` — Uniswap V3 swap function calls
- `erc20_ethereum.evt_Transfer` — ERC20 Transfer events

## 3. Curated / Spellbook Tables

### DEX Trading

| Table | Description | Notes |
|-------|-------------|-------|
| `dex.trades` | All EVM DEX trades (cross-chain) | ⚠️ Multi-hop counted multiple times, volume inflated ~30% |
| `dex_aggregator.trades` | Aggregator-level trades | Accurate volume, no multi-hop duplication |
| `dex_solana.trades` | Solana DEX trades | No aggregator table; dedupe by tx_id |

### NFT

| Table | Description |
|-------|-------------|
| `nft.trades` | NFT trades across marketplaces |
| `nft.mints` | NFT minting events |
| `nft.transfers` | NFT transfer records |
| `tokens.nft` | NFT metadata (name, collection, etc.) |

### Token / Asset Tracking

| Table | Description |
|-------|-------------|
| `tokens.erc20` | ERC20 token metadata (symbol, name, decimals, contract_address) |
| `tokens_<chain>.transfers` | Token transfer events (ERC20 + native) |
| `tokens_<chain>.balances` | Address balances (daily snapshot) |

### Prices

| Table | Description |
|-------|-------------|
| `prices.usd` | Historical token USD prices (JOIN by contract_address + minute) |
| `prices.usd_latest` | Latest token prices |

### Labels

| Table | Description |
|-------|-------------|
| `labels.all` | Address labels (exchanges, projects, whales, contracts, etc.) |

### Solana Curated

| Table | Description |
|-------|-------------|
| `dex_solana.trades` | Solana DEX trades with token info |
| `tokens_solana.transfers` | SPL token + SOL transfers |

## 4. Community / Off-Chain Data

| Table | Description |
|-------|-------------|
| `farcaster.*` | Farcaster social data |
| `hyperliquid.*` | Hyperliquid perps/spot data |
| `snapshot.*` | Governance voting data |
| `reservoir.*` | NFT marketplace data |

## 5. Data Freshness

| Data Layer | Delay | Tables |
|------------|-------|--------|
| Raw | < 1 min | `solana.transactions`, `ethereum.transactions` |
| Decoded | 15-60 sec | Program-specific |
| Curated | ~1 hour+ | `dex.trades`, `dex_solana.trades` |

**Recommendation:** Query previous day's data after **UTC 12:00** for completeness.

## 6. Common Query Patterns

```sql
-- Get token price at trade time
SELECT t.*, p.price
FROM dex.trades t
LEFT JOIN prices.usd p
  ON p.contract_address = t.token_bought_address
  AND p.blockchain = t.blockchain
  AND p.minute = date_trunc('minute', t.block_time)

-- Get address label
SELECT a.address, l.name, l.category
FROM my_addresses a
LEFT JOIN labels.all l ON l.address = a.address

-- Token balance with metadata
SELECT b.*, t.symbol, t.decimals
FROM tokens_ethereum.balances b
LEFT JOIN tokens.erc20 t
  ON t.contract_address = b.token_address
  AND t.blockchain = 'ethereum'
WHERE b.address = 0x...
```

### references/data-upload.md

# Data Upload (CSV/NDJSON)

Upload custom data to Dune as user-owned tables. Two approaches:

| Approach | Use Case | Append Support | Schema Control |
|----------|----------|----------------|----------------|
| `upload_csv` | Quick one-shot upload, auto schema inference | ❌ Overwrites | Auto-inferred |
| `create_table` + `insert_data` | Production pipelines, incremental loads | ✅ Append | Explicit schema |

## Setup

```python
from dune_client.client import DuneClient
import os

client = DuneClient(api_key=os.environ['DUNE_API_KEY'])
```

## Approach 1: Quick CSV Upload (upload_csv)

Simplest method. Uploads CSV string, auto-infers schema. **Overwrites** existing table data.

```python
# From CSV string
result = client.upload_csv(
    data="date,price\n2025-01-01,42000.5\n2025-01-02,43000.0",
    description="BTC daily prices",
    table_name="btc_prices",
    is_private=True
)
print(result.table_name)  # "dataset_btc_prices" (auto-prefixed with "dataset_")

# From CSV file
with open("data.csv") as f:
    result = client.upload_csv(
        data=f.read(),
        description="My dataset",
        table_name="my_data",
        is_private=True
    )
```

**⚠️ Notes:**
- Table name gets `dataset_` prefix automatically → query as `dune.<namespace>.dataset_<table_name>`
- Re-uploading to same name **overwrites** all existing data
- Schema is auto-inferred from CSV headers and values
- Max file size: 500MB per upload

## Approach 2: Create + Insert (Recommended for Production)

More control: define schema explicitly, supports **appending** data.

### Step 1: Create Table (once)

```python
result = client.create_table(
    namespace="my_namespace",       # Your Dune username or team name
    table_name="btc_prices",
    description="BTC daily prices",
    schema=[
        {"name": "date", "type": "timestamp"},
        {"name": "price", "type": "double", "nullable": True},
        {"name": "symbol", "type": "varchar", "nullable": False}
    ],
    is_private=True
)
print(result.full_name)       # "dune.my_namespace.btc_prices"
print(result.example_query)   # "select * from dune.my_namespace.btc_prices limit 10"
```

**Supported column types:** `varchar`, `integer`, `bigint`, `double`, `boolean`, `timestamp`, `varbinary`

### Step 2: Insert Data (repeatable, appends)

```python
import io

# From CSV bytes
csv_data = io.BytesIO(b"date,price,symbol\n2025-01-01T00:00:00Z,42000.5,BTC\n2025-01-02T00:00:00Z,43000.0,BTC")
result = client.insert_data(
    namespace="my_namespace",
    table_name="btc_prices",
    data=csv_data,
    content_type="text/csv"
)
print(f"Rows: {result.rows_written}, Bytes: {result.bytes_written}")

# From CSV file
with open("prices.csv", "rb") as f:
    result = client.insert_data(
        namespace="my_namespace",
        table_name="btc_prices",
        data=f,
        content_type="text/csv"
    )

# From NDJSON bytes
import json
rows = [
    {"date": "2025-01-01T00:00:00Z", "price": 42000.5, "symbol": "BTC"},
    {"date": "2025-01-02T00:00:00Z", "price": 43000.0, "symbol": "BTC"}
]
ndjson = "\n".join(json.dumps(r) for r in rows).encode()
result = client.insert_data(
    namespace="my_namespace",
    table_name="btc_prices",
    data=io.BytesIO(ndjson),
    content_type="application/x-ndjson"
)
```

**⚠️ Notes:**
- Data must conform to the table schema (same column names)
- Each insert **appends** to existing data
- Timestamps must be ISO 8601 format
- Varbinary: use hex (`0x...`) or base64 encoding
- Max request size: 1.2GB
- Concurrent inserts supported (keep under 5-10 for best performance)
- All-or-nothing: either all rows inserted, or none (safe to retry on error)

## Manage Tables

### List Uploaded Tables

```python
result = client.list_uploads(limit=10)
for table in result.tables:
    print(f"{table.full_name} ({table.table_size_bytes} bytes, private={table.is_private})")
    for col in table.columns:
        print(f"  - {col.name}: {col.type} (nullable={col.nullable})")
```

### Clear Table Data (keep schema)

```python
result = client.clear_table(
    namespace="my_namespace",
    table_name="btc_prices"
)
print(result.message)
```

### Delete Table (permanent)

```python
result = client.delete_table(
    namespace="my_namespace",
    table_name="btc_prices"
)
print(result.message)
```

## Complete Example: Upload DataFrame to Dune

```python
import pandas as pd
import io
from dune_client.client import DuneClient
import os

client = DuneClient(api_key=os.environ['DUNE_API_KEY'])

NAMESPACE = "my_namespace"
TABLE_NAME = "my_analysis"

# Prepare DataFrame
df = pd.DataFrame({
    "date": ["2025-01-01", "2025-01-02"],
    "wallet": ["0xabc...", "0xdef..."],
    "volume_usd": [1000.5, 2500.0]
})

# Method A: Quick upload (overwrites)
csv_str = df.to_csv(index=False)
client.upload_csv(
    data=csv_str,
    description="Wallet analysis results",
    table_name=TABLE_NAME,
    is_private=True
)
# Query as: SELECT * FROM dune.<namespace>.dataset_<table_name>

# Method B: Create + Insert (append-friendly)
client.create_table(
    namespace=NAMESPACE,
    table_name=TABLE_NAME,
    description="Wallet analysis results",
    schema=[
        {"name": "date", "type": "varchar"},
        {"name": "wallet", "type": "varchar"},
        {"name": "volume_usd", "type": "double"}
    ],
    is_private=True
)

csv_bytes = df.to_csv(index=False).encode()
client.insert_data(
    namespace=NAMESPACE,
    table_name=TABLE_NAME,
    data=io.BytesIO(csv_bytes),
    content_type="text/csv"
)
# Query as: SELECT * FROM dune.<namespace>.<table_name>
```

## Credits & Limits

| Action | Credits | Limits |
|--------|---------|--------|
| Create table | 10 credits | — |
| Upload CSV / Insert data | 3 credits per GB written (min 1) | 500MB per upload, 1.2GB per insert |
| List uploads | Free | — |
| Clear table | Free | — |
| Delete table | Free | — |
| **Storage** | — | Free: 100MB, Plus: 15GB, Enterprise: 200GB+ |

## Querying Uploaded Data

```sql
-- Tables created via create_table:
SELECT * FROM dune.<namespace>.<table_name>

-- Tables created via upload_csv (auto-prefixed):
SELECT * FROM dune.<namespace>.dataset_<table_name>

-- Join with on-chain data:
SELECT t.wallet, t.volume_usd, b.eth_balance
FROM dune.my_namespace.my_analysis t
LEFT JOIN ethereum.balances b ON t.wallet = b.address
```

### references/query-execution.md

# Query Execution Patterns

## Setup

```bash
pip install dune-client
```

```python
from dune_client.client import DuneClient
import os

client = DuneClient(api_key=os.environ['DUNE_API_KEY'])
```

## Execute a Query

```python
from dune_client.query import QueryBase
from dune_client.types import QueryParameter

query = QueryBase(query_id=123456)

# With parameters
params = [QueryParameter.text_type(name='dt', value='2025-01-28')]

# Run and wait for result
result = client.run_query(query=query, performance='medium', ping_frequency=5)
print(f"Rows: {len(result.result.rows)}")
```

## Get Latest Cached Result (No Re-execution)

```python
result = client.get_latest_result(query_id=123456)
```

## Get Query SQL

```python
query = client.get_query(123456)
print(query.sql)
```

## Update Query SQL

```python
client.update_query(query_id=123456, query_sql="SELECT ...")
```

## Create a Query

```python
# ✅ Prefer private, fall back to public
try:
    query = client.create_query(
        name="My Query",
        query_sql=sql,
        params=params,
        is_private=True
    )
except Exception as e:
    # Private queries require a paid plan, fall back to public
    query = client.create_query(
        name="My Query",
        query_sql=sql,
        params=params,
        is_private=False
    )
    print("⚠️ Private query not available on your plan, created as public instead.")
```

## Run SQL Directly (Plus Plan Only)

Execute SQL without creating/saving a query.

```python
result = client.run_sql(
    query_sql="SELECT * FROM ethereum.transactions LIMIT 10",
    performance='medium',
    ping_frequency=5
)
print(f"Rows: {len(result.result.rows)}")
```

**⚠️ Notes:**
- `{{param}}` not supported — values must be hardcoded in SQL
- Best for ad-hoc testing and one-off queries

| Method | Requires Saved Query | Supports Parameters | Plan Required |
|--------|---------------------|-------------------|---------------|
| `run_query` | ✅ needs query_id | ✅ `{{param}}` | Free |
| `run_sql` | ❌ direct execution | ❌ not supported | Plus |

## Subqueries (Calling Other Queries)

**Wrap parameterized subquery calls in double quotes:**

```sql
-- ✅ Correct
SELECT * FROM "query_123456(dt='{{dt}}')"

-- ❌ Wrong: will error
SELECT * FROM query_123456(dt='{{dt}}')

-- ✅ No-param subqueries don't need quotes
SELECT * FROM query_123456
```

Union multiple subqueries:
```sql
SELECT * FROM "query_111111(dt='{{dt}}')"
UNION ALL
SELECT * FROM "query_222222(dt='{{dt}}')"
```

## Fetching Multi-Day Data

Many Dune queries use a `{{dt}}` parameter for single-day data. Loop through dates:

```python
from datetime import datetime, timedelta
import time

query_id = 123456
days = 3

today = datetime.now()
dates = [(today - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(days)]

all_results = []
for date in dates:
    query = QueryBase(
        query_id=query_id,
        params=[QueryParameter.text_type(name='dt', value=date)]
    )
    result = client.run_query(query=query, performance='medium', ping_frequency=5)

    if result and result.result and result.result.rows:
        all_results.extend(result.result.rows)

    time.sleep(1)  # Rate limiting
```

**Key Points:**
- Check query SQL first with `client.get_query(query_id).sql` to identify parameters
- Each `run_query` takes 30-90 seconds depending on complexity
- Use `time.sleep(1)` between requests to avoid rate limiting
- Today's data may be empty if query depends on end-of-day aggregation
- For historical data, prefer previous days (data more complete after UTC 12:00)

## Credits Tracking

```python
def get_credits_used(client):
    """Get credits used in current billing period"""
    try:
        usage = client.get_usage()
        if usage and usage.billing_periods:
            return usage.billing_periods[0].credits_used
        return None
    except Exception as e:
        print(f"⚠️ Failed to get usage: {e}")
        return None

# Before execution
credits_before = get_credits_used(client)

# ... execute query ...

# After execution
credits_after = get_credits_used(client)
credits_consumed = credits_after - credits_before
print(f"💰 Credits consumed: {credits_consumed}")
```

**Reporting format:**
```
📊 Dune Credits consumed: X credits
   Before: YYYY | After: ZZZZ
```

### references/sql-optimization.md

# SQL Optimization Patterns for Dune

## Table of Contents
1. [CTE Optimization](#cte-optimization)
2. [JOIN Strategies](#join-strategies)
3. [Array Operations](#array-operations)
4. [Aggregation Patterns](#aggregation-patterns)
5. [Partition Pruning](#partition-pruning)

---

## CTE Optimization

### Merge CTEs to Reduce Nesting
```sql
-- ❌ Too many CTE layers
WITH step1 AS (...),
     step2 AS (SELECT * FROM step1 WHERE ...),
     step3 AS (SELECT * FROM step2 WHERE ...)
SELECT * FROM step3

-- ✅ Combine where possible
WITH combined AS (
  SELECT ... FROM base_table
  WHERE condition1 AND condition2
)
SELECT * FROM combined
```

### Materialize Heavy CTEs
For CTEs used multiple times, consider materializing:
```sql
WITH heavy_cte AS (
  SELECT /*+ MATERIALIZED */ ...
)
```

---

## JOIN Strategies

### Push Filters Before JOIN
```sql
-- ❌ Filter after JOIN (scans entire table)
SELECT * FROM big_table a
JOIN small_table b ON a.id = b.id
WHERE b.type = 'target'

-- ✅ Filter in subquery/CTE first
WITH filtered AS (
  SELECT * FROM small_table WHERE type = 'target'
)
SELECT * FROM big_table a
JOIN filtered b ON a.id = b.id
```

### Use Semi-JOIN for Existence Checks
```sql
-- ❌ Using IN with subquery
WHERE tx_id IN (SELECT tx_id FROM other_table)

-- ✅ Using EXISTS or JOIN
WHERE EXISTS (SELECT 1 FROM other_table o WHERE o.tx_id = t.tx_id)

-- Or INNER JOIN with DISTINCT
SELECT DISTINCT t.* FROM trades t
INNER JOIN other_table o ON t.tx_id = o.tx_id
```

### JOIN Order Matters
Place smaller/filtered tables first in JOIN chain.

---

## Array Operations

### Efficient Array Contains
```sql
-- For single value
CONTAINS(array_col, 'value')

-- For multiple values (check if ANY match)
cardinality(filter(array_col, x -> x IN ('v1','v2','v3'))) > 0

-- Using ANY_MATCH (cleaner)
ANY_MATCH(array_col, x -> x IN ('v1','v2','v3'))
```

### Avoid Double UNNEST
```sql
-- ❌ Creates cartesian product!
FROM table t, UNNEST(t.arr1) a1, UNNEST(t.arr2) a2

-- ✅ Process arrays separately or use FILTER
SELECT 
  FILTER(arr1, x -> condition) as filtered_arr1
FROM table
```

### Log Message Parsing
```sql
-- Extract order_id from "Program log: order_id: 12345"
REGEXP_EXTRACT(
  ARRAY_MIN(FILTER(log_messages, x -> x LIKE '%order_id:%')),
  'order_id: ([0-9]+)', 
  1
)

-- More efficient: check directly if order_id matches
ANY_MATCH(log_messages, x -> x LIKE '%order_id: 12345%')
```

---

## Aggregation Patterns

### Remove Constants from GROUP BY
```sql
-- ❌ Constants in GROUP BY (unnecessary)
SELECT 'solana' as chain, token, SUM(volume)
GROUP BY 1, 2

-- ✅ Only group by actual variables
SELECT 'solana' as chain, token, SUM(volume)
GROUP BY token  -- or GROUP BY 2
```

### Pre-aggregate Before JOIN
```sql
-- ❌ Aggregate after large JOIN
SELECT wallet, SUM(t.volume)
FROM huge_trades t
JOIN wallets w ON t.user = w.address
GROUP BY wallet

-- ✅ Aggregate first, then JOIN
WITH agg AS (
  SELECT user, SUM(volume) as total_volume
  FROM huge_trades
  GROUP BY user
)
SELECT w.wallet, a.total_volume
FROM agg a
JOIN wallets w ON a.user = w.address
```

### Use APPROX functions for large datasets
```sql
-- Exact (slow on large data)
COUNT(DISTINCT user)

-- Approximate (fast, ~2% error)
APPROX_DISTINCT(user)
```

---

## Partition Pruning

### Always Filter on Partition Columns
Most Dune tables are partitioned by date:
```sql
-- ✅ Uses partition pruning
WHERE block_date = DATE('2025-01-28')

-- ❌ No partition pruning (scans all)
WHERE DATE(block_time) = DATE('2025-01-28')

-- ✅ For ranges, be explicit
WHERE block_date >= DATE('2025-01-01') 
  AND block_date < DATE('2025-02-01')
```

### Common Partition Columns
- `block_date` - Most tables
- `block_month` - Some aggregated tables
- `evt_block_time` - Event tables

### Check Table Partitioning
```sql
SHOW CREATE TABLE dex_solana.trades
```

### references/table-discovery.md

# Table Discovery

Find and inspect Dune tables programmatically before writing SQL.

## Table of Contents
1. [Get Table Schema](#get-table-schema)
2. [Search Tables by Name](#search-tables-by-name)
3. [List Schemas](#list-schemas)
4. [List User Uploads](#list-user-uploads)
5. [Common Discovery Patterns](#common-discovery-patterns)

---

## Get Table Schema

Inspect columns, types, and nullability of any table using its slug (e.g., `dex.trades`, `ethereum.transactions`).

```python
from dune_client.client import DuneClient
import os

client = DuneClient(api_key=os.environ['DUNE_API_KEY'])

# Get schema for a curated table
result = client.get_dataset("dex.trades")
print(f"Table: {result.full_name}")
print(f"Type: {result.type}")
for col in result.columns:
    print(f"  {col.name}: {col.type} (nullable={col.nullable})")
```

**Supported slugs:** Use `schema.table` format:
- Curated: `dex.trades`, `dex_aggregator.trades`, `dex_solana.trades`, `nft.trades`, `tokens.erc20`, `prices.usd`
- Raw: `ethereum.transactions`, `solana.transactions`, `polygon.logs`
- User uploads: `dune.<namespace>.dataset_<table_name>`

## Search Tables by Name

Use `information_schema.tables` via SQL to search for tables by keyword:

```python
# Search for tables containing a keyword
result = client.run_sql(
    query_sql="""
    SELECT table_schema, table_name
    FROM information_schema.tables
    WHERE CAST(table_schema AS VARCHAR) LIKE '%keyword%'
       OR CAST(table_name AS VARCHAR) LIKE '%keyword%'
    LIMIT 20
    """,
    performance='medium',
    ping_frequency=5
)
for row in result.result.rows:
    print(f"{row['table_schema']}.{row['table_name']}")
```

**⚠️ Notes:**
- `information_schema` queries consume credits (uses `run_sql`, Plus plan required)
- Cast columns to VARCHAR for LIKE comparisons
- Use specific filters to avoid scanning millions of decoded tables

### Targeted Search Examples

```python
# Find all event tables for a protocol on a specific chain
result = client.run_sql(
    query_sql="""
    SELECT table_schema, table_name
    FROM information_schema.tables
    WHERE CAST(table_schema AS VARCHAR) = 'uniswap_v3_ethereum'
      AND CAST(table_name AS VARCHAR) LIKE 'evt_%'
    LIMIT 50
    """,
    performance='medium',
    ping_frequency=5
)

# Find all tables related to a token/project
result = client.run_sql(
    query_sql="""
    SELECT table_schema, table_name
    FROM information_schema.tables
    WHERE CAST(table_name AS VARCHAR) LIKE '%swap%'
      AND CAST(table_schema AS VARCHAR) LIKE '%ethereum%'
    LIMIT 20
    """,
    performance='medium',
    ping_frequency=5
)
```

## List Schemas

Find available schemas (protocol + chain namespaces):

```python
# List all schemas matching a keyword
result = client.run_sql(
    query_sql="SHOW SCHEMAS LIKE '%uniswap%'",
    performance='medium',
    ping_frequency=5
)
for row in result.result.rows:
    print(row['Schema'])
```

**Schema naming conventions:**
- Decoded tables: `<protocol>_<chain>` (e.g., `uniswap_v3_ethereum`, `aave_v3_polygon`)
- Raw tables: `<chain>` (e.g., `ethereum`, `solana`, `polygon`)
- Curated: `dex`, `dex_solana`, `nft`, `tokens`, `prices`, `labels`
- User uploads: `dune.<namespace>`

## List User Uploads

List tables uploaded via CSV or create_table API:

```python
result = client.list_uploads(limit=50)
for table in result.tables:
    print(f"{table.full_name} ({table.table_size_bytes} bytes)")
    for col in table.columns:
        print(f"  - {col.name}: {col.type}")
```

## Common Discovery Patterns

### 1. "What tables exist for protocol X on chain Y?"

```python
# Step 1: Find the schema
result = client.run_sql(
    query_sql="SHOW SCHEMAS LIKE '%aave%ethereum%'",
    performance='medium', ping_frequency=5
)
# → aave_v3_ethereum, aave_v2_ethereum, ...

# Step 2: List tables in that schema
result = client.run_sql(
    query_sql="""
    SELECT table_name FROM information_schema.tables
    WHERE CAST(table_schema AS VARCHAR) = 'aave_v3_ethereum'
    LIMIT 50
    """,
    performance='medium', ping_frequency=5
)

# Step 3: Inspect a specific table
schema = client.get_dataset("aave_v3_ethereum.evt_Supply")
```

### 2. "What columns does this table have?"

```python
result = client.get_dataset("dex_aggregator.trades")
for col in result.columns:
    print(f"{col.name}: {col.type}")
```

### 3. "What curated/spell tables are available?"

```python
result = client.list_datasets(type="spell", limit=250)
for ds in result.datasets:
    print(f"{ds.full_name}")
```

Available types: `spell`, `decoded_table`, `uploaded_table`, `transformation_view`, `transformation_table`, `dune_table`

### references/wallet-analysis.md

# Wallet Analysis Patterns

## Table of Contents
1. [Wallet Identification](#wallet-identification)
2. [Solana Wallet Queries](#solana-wallet-queries)
3. [EVM Wallet Queries](#evm-wallet-queries)
4. [Multi-chain Aggregation](#multi-chain-aggregation)
5. [Fee Analysis](#fee-analysis)

---

## Wallet Identification

### Common Wallet Router Addresses

Check `dune.lz_web3.dataset_crypto_wallet_router` for known wallet addresses:
```sql
SELECT DISTINCT address, name
FROM dune.lz_web3.dataset_crypto_wallet_router
WHERE name IN ('OKX', 'BinanceWallet', 'Rabby', 'Phantom')
```

### ⚠️ JOIN Type Casting Rule

When joining `dune.lz_web3.dataset_crypto_wallet_router` with other Dune tables (e.g., `dex_aggregator.trades`, `dex.trades`), the `address` column in the router table is `varchar`. **Always cast the address column from the other Dune table to `varchar`**, not the other way around.

```sql
-- ✅ Correct: cast Dune table's address to varchar
WHERE CAST(tx_to AS VARCHAR) IN (
  SELECT address FROM dune.lz_web3.dataset_crypto_wallet_router
)

-- ❌ Wrong: do NOT cast router table's address to varbinary
WHERE tx_to IN (
  SELECT CAST(address AS VARBINARY) FROM dune.lz_web3.dataset_crypto_wallet_router
)
```

**Reason:** The router table stores addresses as `varchar`. Converting `varchar` → `varbinary` can cause silent mismatches due to encoding/checksum differences. Always convert the Dune native table's `varbinary` address → `varchar` instead.

### Identifying by Program/Contract

**Solana:** Check account_keys for known program addresses
```sql
WHERE CONTAINS(account_keys, 'known_program_address')
```

**EVM:** Check tx_to for router contracts
```sql
WHERE tx_to IN (SELECT address FROM wallet_routers)
```

---

## Solana Wallet Queries

### Basic DEX Volume by Wallet
```sql
SELECT
  DATE(block_time) as dt,
  COUNT(DISTINCT tx_id) as tx_count,
  COUNT(DISTINCT trader_id) as active_traders,
  SUM(amount_usd) as volume_usd
FROM dex_solana.trades
WHERE block_date = DATE('{{dt}}')
  AND tx_id IN (
    SELECT id FROM solana.transactions
    WHERE block_date = DATE('{{dt}}')
      AND CONTAINS(account_keys, 'wallet_program_address')
  )
GROUP BY 1
```

### With Token Breakdown
```sql
SELECT
  token_sold_symbol,
  token_bought_symbol,
  CAST(token_sold_mint_address AS VARCHAR) as from_contract,
  CAST(token_bought_mint_address AS VARCHAR) as to_contract,
  COUNT(DISTINCT tx_id) as tx_count,
  SUM(amount_usd) as volume_usd
FROM dex_solana.trades
WHERE block_date = DATE('{{dt}}')
  AND tx_id IN (SELECT tx_id FROM wallet_filtered_txs)
GROUP BY 1, 2, 3, 4
ORDER BY volume_usd DESC
LIMIT 1000
```

### Parsing Order ID from Logs
```sql
WITH wallet_txs AS (
  SELECT
    id as tx_id,
    account_keys[4] as user_address,  -- typical user position
    FILTER(log_messages, x -> x LIKE '%order_id:%') as order_logs
  FROM solana.transactions
  WHERE block_date = DATE('{{dt}}')
    AND CONTAINS(account_keys, 'wallet_program')
)
SELECT
  tx_id,
  user_address,
  REGEXP_EXTRACT(ARRAY_MIN(order_logs), 'order_id: ([0-9]+)', 1) as order_id
FROM wallet_txs
```

---

## EVM Wallet Queries

### Using dex_aggregator.trades (Recommended)
```sql
SELECT
  blockchain,
  COUNT(DISTINCT tx_hash) as tx_count,
  COUNT(DISTINCT tx_from) as active_traders,
  SUM(amount_usd) as volume_usd
FROM dex_aggregator.trades
WHERE block_date = DATE('{{dt}}')
  AND tx_to IN (SELECT address FROM wallet_routers WHERE name = 'WalletName')
GROUP BY 1
```

### Cross-chain Token Breakdown
```sql
SELECT
  blockchain,
  token_sold_symbol,
  token_bought_symbol,
  CAST(token_sold_address AS VARCHAR) as from_contract,
  CAST(token_bought_address AS VARCHAR) as to_contract,
  COUNT(DISTINCT tx_hash) as tx_count,
  SUM(amount_usd) as volume_usd
FROM dex_aggregator.trades
WHERE block_date = DATE('{{dt}}')
  AND tx_to IN (SELECT address FROM wallet_routers)
GROUP BY 1, 2, 3, 4, 5
```

---

## Multi-chain Aggregation

### Union EVM + Solana
```sql
WITH evm_data AS (
  SELECT
    blockchain,
    token_bought_symbol,
    token_sold_symbol,
    CAST(token_bought_address AS VARCHAR) as token_bought_address,
    CAST(token_sold_address AS VARCHAR) as token_sold_address,
    amount_usd,
    CAST(tx_from AS VARCHAR) as user
  FROM dex_aggregator.trades  -- or dex.trades
  WHERE block_date = DATE('{{dt}}')
    AND tx_to IN (SELECT address FROM evm_routers)
),

solana_data AS (
  SELECT
    'solana' AS blockchain,
    token_bought_symbol,
    token_sold_symbol,
    CAST(token_bought_mint_address AS VARCHAR) as token_bought_address,
    CAST(token_sold_mint_address AS VARCHAR) as token_sold_address,
    amount_usd,
    CAST(trader_id AS VARCHAR) as user
  FROM dex_solana.trades
  WHERE block_date = DATE('{{dt}}')
    AND tx_id IN (SELECT tx_id FROM solana_wallet_txs)
),

combined AS (
  SELECT * FROM evm_data
  UNION ALL
  SELECT * FROM solana_data
)

SELECT
  blockchain,
  SUM(amount_usd) as volume_usd,
  COUNT(DISTINCT user) as active_traders
FROM combined
GROUP BY 1
```

---

## Fee Analysis

### Finding Fee Receiver Address
1. Get sample swap transactions from the wallet
2. Look for small percentage transfers (~0.25-0.5%) going to consistent address
3. Verify across multiple chains

### Fee Volume Query
```sql
-- Once fee address is identified
SELECT
  DATE(block_time) as dt,
  blockchain,
  SUM(amount_usd) as fee_volume_usd
FROM dex.trades
WHERE block_date >= DATE('{{start_dt}}')
  AND tx_to = 'fee_receiver_address'
GROUP BY 1, 2
```

### Calculating Fee Rate
```sql
WITH swap_with_fee AS (
  SELECT
    tx_hash,
    SUM(CASE WHEN tx_to = 'router' THEN amount_usd END) as swap_volume,
    SUM(CASE WHEN tx_to = 'fee_address' THEN amount_usd END) as fee_amount
  FROM dex.trades
  WHERE block_date = DATE('{{dt}}')
  GROUP BY 1
)
SELECT
  AVG(fee_amount / NULLIF(swap_volume, 0)) as avg_fee_rate
FROM swap_with_fee
WHERE fee_amount > 0
```

---

## Exclusions & Filters

### Exclude Wash Trading / Bots
```sql
-- Exclude known bot/internal addresses
WHERE trader_id NOT IN (
  'internal_address_1',
  'internal_address_2'
)

-- Exclude unrealistic volumes
AND amount_usd < 10000000  -- 10M cap

-- Exclude specific tokens (wrapped native, etc.)
AND token_bought_mint_address NOT IN (
  'So11111111111111111111111111111111111111112',  -- WSOL
  '0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2'   -- WETH
)
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lz-web3",
  "slug": "dune-analytics-api",
  "displayName": "Dune Analytics Api",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771923217964,
    "commit": "https://github.com/openclaw/skills/commit/45d00d5f0b949f2e2222ef13fb732a4771d3d330"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771688324333,
      "commit": "https://github.com/openclaw/skills/commit/5cd8d3be7fff230139f6754f17b7347326e7063d"
    }
  ]
}
```

