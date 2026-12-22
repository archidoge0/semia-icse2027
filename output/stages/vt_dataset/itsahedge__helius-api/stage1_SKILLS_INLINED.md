---
name: helius-api
description: >
  Query Solana data via the Helius API. Use when the user asks about Solana wallet balances,
  token holdings, NFT holdings, transaction history, transfer activity, wallet identity/labels,
  wallet funding sources, parsing transactions, or other Solana on-chain data. Triggers on:
  "solana wallet", "sol balance", "solana transactions", "wallet history", "who funded this wallet",
  "wallet identity", "solana transfers", "solana NFTs", "helius", "check solana address",
  "solana data", "parse transaction", "enhanced transactions", "transaction details".
---

# Helius API

Query comprehensive Solana data via REST endpoints. Requires `HELIUS_API_KEY` env var.

## Setup

```bash
export HELIUS_API_KEY="your-key-here"
```

Get a key at <https://dashboard.helius.dev>

## Base URLs

- **Wallet API:** `https://api.helius.xyz/v1/wallet/{address}/...?api-key=KEY`
- **Enhanced Transactions:** `https://api-mainnet.helius-rpc.com/v0/...?api-key=KEY`

Auth: `?api-key=$HELIUS_API_KEY` query param or `X-Api-Key` header.

## Wallet API Endpoints

| Endpoint | Path | Description |
|----------|------|-------------|
| Balances | `/v1/wallet/{address}/balances` | Token + NFT holdings with USD values |
| History | `/v1/wallet/{address}/history` | Parsed transaction history with balance changes |
| Transfers | `/v1/wallet/{address}/transfers` | Token transfer activity (sent/received) |
| Identity | `/v1/wallet/{address}/identity` | Known wallet labels (exchanges, protocols) |
| Batch Identity | `/v1/wallet/batch-identity` (POST) | Look up up to 100 addresses at once |
| Funded By | `/v1/wallet/{address}/funded-by` | Original funding source of a wallet |

## Enhanced Transactions Endpoints

| Endpoint | Path | Description |
|----------|------|-------------|
| Parse Transactions | `/v0/transactions/` (POST) | Parse signatures into human-readable data |
| Transaction History | `/v0/addresses/{address}/transactions` | Enhanced tx history with type/time/slot filtering |

## Reference Files

Read the appropriate file for detailed parameters, response formats, and examples:

- **Balances** (portfolio, holdings, USD values): See [references/balances.md](references/balances.md)
- **History** (wallet tx history, P&L, tax reports): See [references/history.md](references/history.md)
- **Transfers** (sent/received, payment tracking): See [references/transfers.md](references/transfers.md)
- **Identity** (wallet labels, exchange detection): See [references/identity.md](references/identity.md)
- **Funded By** (funding source, sybil detection): See [references/funded-by.md](references/funded-by.md)
- **Enhanced Transactions** (parse tx, enhanced history): See [references/enhanced-transactions.md](references/enhanced-transactions.md)

## Implementation Notes

- Use `curl` or `fetch` — no SDK required
- All endpoints return JSON
- Pagination: use `page` param (balances) or `before`/cursor (history, transfers)
- Default limit: 100 per request
- Wallet API requests cost 100 credits each
- Identity returns 404 for unknown wallets — handle gracefully
- Funded By returns 404 if wallet never received SOL
- Enhanced Transactions uses a different base URL (`api-mainnet.helius-rpc.com`)

## [Additional Markdown]

### README.md

# helius-api

An [OpenClaw](https://github.com/openclaw/openclaw) skill for querying Solana data via the [Helius API](https://www.helius.dev/).

## What's Covered

### Wallet API (Beta)
- **Balances** — Token + NFT holdings with USD values
- **History** — Parsed transaction history with balance changes
- **Transfers** — Sent/received activity with counterparty info
- **Identity** — Wallet labels (exchanges, protocols, known entities)
- **Batch Identity** — Look up 100 addresses at once
- **Funded By** — Original funding source for attribution & sybil detection

### Enhanced Transactions API
- **Parse Transactions** — Turn raw signatures into human-readable structured data
- **Transaction History** — Enhanced history with type, time, and slot filtering

## Setup

1. Get an API key at [dashboard.helius.dev](https://dashboard.helius.dev)
2. Set the environment variable:
   ```bash
   export HELIUS_API_KEY="your-key-here"
   ```

## Installation

Drop the `helius-api` folder into your OpenClaw skills directory:

```
~/.openclaw/skills/helius-api/
```

Or install the packaged `.skill` file via OpenClaw.

## Structure

```
helius-api/
├── SKILL.md                          # Main skill file (triggers + overview)
└── references/
    ├── balances.md                   # Wallet balances endpoint
    ├── history.md                    # Wallet transaction history
    ├── transfers.md                  # Token transfer activity
    ├── identity.md                   # Wallet identity lookup
    ├── funded-by.md                  # Wallet funding source
    └── enhanced-transactions.md      # Parse + enhanced tx history
```

## Links

- [Helius Docs](https://www.helius.dev/docs)
- [Wallet API Overview](https://www.helius.dev/docs/wallet-api/overview)
- [Enhanced Transactions Overview](https://www.helius.dev/docs/enhanced-transactions/overview)
- [OpenClaw](https://github.com/openclaw/openclaw)

### references/balances.md

# Balances Endpoint

`GET /v1/wallet/{address}/balances?api-key=KEY`

Returns all token and NFT holdings with USD pricing, sorted by value descending.

## Parameters

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| page | int | 1 | Page number (1-indexed) |
| limit | int | 100 | Max tokens per page (1-100) |
| showZeroBalance | bool | false | Include zero-balance tokens |
| showNative | bool | true | Include native SOL |
| showNfts | bool | false | Include NFTs (max 100, first page only) |

## Response

```json
{
  "balances": [
    {
      "mint": "So11111111111111111111111111111111111111112",
      "symbol": "SOL",
      "name": "Solana",
      "balance": 1.5,
      "decimals": 9,
      "pricePerToken": 145.32,
      "usdValue": 217.98,
      "logoUri": "https://...",
      "tokenProgram": "spl-token"
    }
  ],
  "nfts": [
    {
      "mint": "...",
      "name": "Degen Ape #1234",
      "imageUri": "https://...",
      "collectionName": "Degen Ape Academy",
      "collectionAddress": "...",
      "compressed": false
    }
  ],
  "totalUsdValue": 1218.48,
  "pagination": { "page": 1, "limit": 100, "hasMore": true }
}
```

## Pagination

```javascript
let allBalances = [];
let page = 1;
let hasMore = true;
while (hasMore) {
  const res = await fetch(`https://api.helius.xyz/v1/wallet/${addr}/balances?api-key=${KEY}&page=${page}`);
  const data = await res.json();
  allBalances.push(...data.balances);
  hasMore = data.pagination.hasMore;
  page++;
}
```

Supports both `spl-token` and `token-2022` programs.

### references/enhanced-transactions.md

# Enhanced Transactions API

Transforms raw Solana transactions into human-readable structured data.

**Note:** Uses a different base URL than the Wallet API: `https://api-mainnet.helius-rpc.com`

## Parse Transactions

`POST https://api-mainnet.helius-rpc.com/v0/transactions/?api-key=KEY`

Parse one or more transaction signatures into structured data.

### Request Body

```json
{ "transactions": ["sig1", "sig2"] }
```

### Response

```json
{
  "description": "Transfer 0.1 SOL to FXvSt...",
  "type": "TRANSFER",
  "source": "SYSTEM_PROGRAM",
  "fee": 5000,
  "feePayer": "M2mx9...",
  "signature": "5rfFL...",
  "slot": 171341028,
  "timestamp": 1674080473,
  "nativeTransfers": [
    { "fromUserAccount": "M2mx9...", "toUserAccount": "FXvSt...", "amount": 100000000 }
  ],
  "tokenTransfers": [],
  "events": {
    "sol": { "from": "M2mx9...", "to": "FXvSt...", "amount": 0.1 }
  }
}
```

Fields: `description` (human-readable summary), `type` (TRANSFER, SWAP, NFT_SALE, etc.), `source` (program), `nativeTransfers`, `tokenTransfers`, `events`.

---

## Enhanced Transaction History

`GET https://api-mainnet.helius-rpc.com/v0/addresses/{address}/transactions?api-key=KEY`

Returns enhanced parsed transactions for an address. Powered by `getTransactionsForAddress` RPC.

### Parameters

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| limit | int | 10 | Results per page (1-100) |
| before-signature | string | - | Pagination cursor (descending) |
| after-signature | string | - | Pagination cursor (ascending) |
| type | string | - | Filter: TRANSFER, SWAP, NFT_SALE, NFT_MINT, BURN, etc. |
| sort-order | string | desc | `asc` or `desc` |
| token-accounts | string | none | `none`, `balanceChanged` (recommended), `all` |
| commitment | string | finalized | `confirmed` or `finalized` |

### Time-Based Filtering

| Param | Description |
|-------|-------------|
| gt-time | After this Unix timestamp |
| gte-time | At or after this Unix timestamp |
| lt-time | Before this Unix timestamp |
| lte-time | At or before this Unix timestamp |

### Slot-Based Filtering

| Param | Description |
|-------|-------------|
| gt-slot | After this slot |
| gte-slot | At or after this slot |
| lt-slot | Before this slot |
| lte-slot | At or before this slot |

### Pagination

```javascript
let all = [], lastSig = null;
while (true) {
  let url = `https://api-mainnet.helius-rpc.com/v0/addresses/${addr}/transactions?api-key=${KEY}`;
  if (lastSig) url += `&before-signature=${lastSig}`;
  const txs = await (await fetch(url)).json();
  if (!Array.isArray(txs) || txs.length === 0) break;
  all.push(...txs);
  lastSig = txs[txs.length - 1].signature;
}
```

### Type Filter Continuation

When filtering by type, if no matches exist in current search window, API returns:
```json
{ "error": "Failed to find events within the search period. To continue search, query the API again with the `before-signature` parameter set to <sig>." }
```
Extract the signature from the error and retry with `before-signature=<sig>`.

### Network Support

- **Mainnet:** Unlimited retention
- **Devnet:** 2 weeks retention
- **Testnet:** Not supported

### references/funded-by.md

# Funded By Endpoint

`GET /v1/wallet/{address}/funded-by?api-key=KEY`

Returns the original funding source (first incoming SOL transfer). Returns 404 if never funded.

## Response

```json
{
  "funder": "26MAyP...",
  "funderName": null,
  "funderType": null,
  "mint": "So111...112",
  "symbol": "SOL",
  "amount": 0.098,
  "amountRaw": "98119720",
  "decimals": 9,
  "date": "2022-01-19T20:46:34.000Z",
  "signature": "5WX9C5...",
  "timestamp": 1642625194,
  "slot": 116984883,
  "explorerUrl": "https://orbmarkets.io/tx/..."
}
```

## Fields

- `funder` — address that sent first SOL
- `funderName` — human-readable name if known entity
- `funderType` — category (e.g. "exchange", "defi-protocol")
- `amount` — initial SOL amount (human-readable)

Use cases: sybil detection (cluster wallets by funder), exchange attribution, compliance/AML, bot farm detection.

### references/history.md

# History Endpoint

`GET /v1/wallet/{address}/history?api-key=KEY`

Returns parsed transaction history with balance changes, newest first.

## Parameters

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| limit | int | 100 | Max transactions (1-100) |
| before | string | - | Cursor for next page (use `pagination.nextCursor`) |
| after | string | - | Fetch transactions after this signature |
| type | string | - | Filter: SWAP, TRANSFER, NFT_SALE, NFT_BID, NFT_LISTING, NFT_MINT, TOKEN_MINT, BURN, etc. |
| tokenAccounts | string | balanceChanged | `none` (direct only), `balanceChanged` (recommended, filters spam), `all` |

## Response

```json
{
  "data": [
    {
      "signature": "5wHu1...",
      "timestamp": 1704067200,
      "slot": 250000000,
      "fee": 0.000005,
      "feePayer": "86xCnP...",
      "error": null,
      "balanceChanges": [
        { "mint": "So111...112", "amount": -0.05, "decimals": 9 },
        { "mint": "EPjFW...t1v", "amount": 50.0, "decimals": 6 }
      ]
    }
  ],
  "pagination": { "hasMore": true, "nextCursor": "5wHu1..." }
}
```

## Pagination

```javascript
let all = [], before = null;
do {
  const url = `https://api.helius.xyz/v1/wallet/${addr}/history?api-key=${KEY}${before ? `&before=${before}` : ''}`;
  const data = await (await fetch(url)).json();
  all.push(...data.data);
  before = data.pagination.hasMore ? data.pagination.nextCursor : null;
} while (before);
```

## Transaction Types

SWAP, TRANSFER, NFT_SALE, NFT_BID, NFT_LISTING, NFT_MINT, NFT_CANCEL_LISTING, TOKEN_MINT, BURN, COMPRESSED_NFT_MINT, COMPRESSED_NFT_TRANSFER, COMPRESSED_NFT_BURN, CREATE_STORE, WHITELIST_CREATOR, INIT_STAKE, MERGE_STAKE, SPLIT_STAKE, EXECUTE_TRANSACTION

### references/identity.md

# Identity Endpoint

## Single Lookup

`GET /v1/wallet/{address}/identity?api-key=KEY`

Returns 404 if wallet is unknown.

```json
{
  "address": "HXsKP7...",
  "type": "exchange",
  "name": "Binance 1",
  "category": "Centralized Exchange",
  "tags": ["Centralized Exchange"]
}
```

## Batch Lookup (up to 100)

`POST /v1/wallet/batch-identity?api-key=KEY`

```json
{ "addresses": ["addr1", "addr2"] }
```

Returns array of identity objects.

## Categories

Exchange, Cross-chain Bridge, DeFi, Key Opinion Leader, Market Maker, Trading Firm, Validator, Treasury, DAO, NFT, Stake Pool, Multisig, Oracle, Game, Payments, Tools, Airdrop, Governance, Authority, Jito, Memecoin, Casino & Gambling, DePIN, Proprietary AMM, Restaking, Vault, Fees, Fundraise, System, etc.

Malicious: Exploiter/Hackers/Scams, Hacker, Rugger, Scammer, Spam.

### references/transfers.md

# Transfers Endpoint

`GET /v1/wallet/{address}/transfers?api-key=KEY`

Returns token transfer activity with sender/recipient info.

## Parameters

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| limit | int | 50 | Max transfers (1-100) |
| cursor | string | - | Pagination cursor from `pagination.nextCursor` |

## Response

```json
{
  "data": [
    {
      "signature": "5wHu1...",
      "timestamp": 1704067200,
      "direction": "in",
      "counterparty": "HXsKP7...",
      "mint": "So111...112",
      "symbol": "SOL",
      "amount": 1.5,
      "amountRaw": "1500000000",
      "decimals": 9
    }
  ],
  "pagination": { "hasMore": true, "nextCursor": "..." }
}
```

## Direction

- `in` — tokens received; `counterparty` is the sender
- `out` — tokens sent; `counterparty` is the recipient


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "itsahedge",
  "slug": "helius-api",
  "displayName": "Helius API",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770828745099,
    "commit": "https://github.com/openclaw/skills/commit/5278974762a7d2203ef3ab2138bf009553317690"
  },
  "history": []
}
```

