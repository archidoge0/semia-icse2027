---
name: jupiter-skill
description: Execute Jupiter API operations on Solana - fetch quotes, sign transactions, execute swaps, prediction markets. Use when implementing token swaps, DCA, limit orders, lending, prediction markets, or any Jupiter integration. Includes scripts for Ultra and Metis swap flows.
metadata:
  primary_credential: JUP_API_KEY
  required_environment_variables:
    - JUP_API_KEY
  optional_environment_variables:
    - SOLANA_RPC_URL
  required_config_paths:
    - ~/.config/solana/id.json
  sensitive_inputs:
    - Solana wallet JSON file containing private key material
---

# Jupiter API Skill

Execute Jupiter API operations through 4 utility scripts for fetching data, signing transactions, and executing swaps on Solana.

**Base URL**: `https://api.jup.ag`

## Quick Reference

| Task | Script | Example |
|------|--------|---------|
| Fetch any Jupiter API | `fetch-api.ts` | `pnpm fetch-api -e /ultra/v1/search -p '{"query":"SOL"}'` |
| Sign a transaction | `wallet-sign.ts` | `pnpm wallet-sign -t "BASE64_TX" -w ~/.config/solana/id.json` |
| Execute Ultra order | `execute-ultra.ts` | `pnpm execute-ultra -r "REQUEST_ID" -t "SIGNED_TX"` |
| Send tx to RPC | `send-transaction.ts` | `pnpm send-transaction -t "SIGNED_TX"` |

## Setup

Install dependencies before using scripts:
```bash
cd /path/to/jup-skill
pnpm install
```

Run `pnpm install` once per clone (and again after dependency changes) before any `pnpm fetch-api`, `pnpm wallet-sign`, `pnpm execute-ultra`, or `pnpm send-transaction` command.

## API Key Setup

**ALWAYS required.** All Jupiter API endpoints require an `x-api-key` header.

1. Visit [portal.jup.ag](https://portal.jup.ag)
2. Create account and generate API key
3. Set via environment variable (recommended):
   ```bash
   export JUP_API_KEY=your_api_key_here
   ```
   Or pass via `--api-key` flag on each command.

## Wallet Safety

Signing requires access to a local Solana wallet JSON file (`--wallet`), which contains private key material.

- Do not use a high-value wallet for automation.
- Prefer a dedicated low-balance wallet for this workflow.
- For testing, prefer ephemeral keys.
- If your setup supports it, prefer hardware signing over raw key files.

## Scripts

### fetch-api.ts

Fetch data from any Jupiter API endpoint.

```bash
# Search for tokens
pnpm fetch-api -e /ultra/v1/search -p '{"query":"SOL"}'

# Get Ultra swap order (quote + unsigned transaction)
pnpm fetch-api -e /ultra/v1/order -p '{
  "inputMint": "So11111111111111111111111111111111111111112",
  "outputMint": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
  "amount": "1000000",
  "taker": "YOUR_WALLET_ADDRESS"
}'

# Get Metis quote
pnpm fetch-api -e /swap/v1/quote -p '{
  "inputMint": "So11111111111111111111111111111111111111112",
  "outputMint": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
  "amount": "1000000",
  "slippageBps": "50"
}'

# POST request (for Metis swap transaction)
pnpm fetch-api -e /swap/v1/swap -m POST -b '{
  "quoteResponse": {...},
  "userPublicKey": "YOUR_WALLET"
}'
```

**Arguments:**
- `-e, --endpoint` (required): API path, e.g., `/ultra/v1/order`
- `-p, --params`: Query params (GET) or body (POST) as JSON string
- `-b, --body`: Request body for POST requests
- `-m, --method`: HTTP method, `GET` (default) or `POST`
- `-k, --api-key`: API key (or use `JUP_API_KEY` env var)

### wallet-sign.ts

Sign transactions using a local wallet file.

> **SECURITY NOTE**: The `--wallet` flag is required. This script does not accept private keys via command line arguments to prevent exposure in shell history and process listings.

```bash
# Using Solana CLI wallet (JSON array format)
pnpm wallet-sign -t "BASE64_UNSIGNED_TX" --wallet ~/.config/solana/id.json

# Tilde expansion is supported
pnpm wallet-sign -t "BASE64_UNSIGNED_TX" --wallet ~/my-wallets/trading.json
```

**Arguments:**
- `-t, --unsigned-tx` (required): Base64-encoded unsigned transaction
- `-w, --wallet` (required): Path to Solana CLI JSON wallet file (supports ~ for home directory)

**Output:** Signed transaction (base64) to stdout.

### execute-ultra.ts

Execute Ultra orders after signing.

```bash
pnpm execute-ultra -r "REQUEST_ID_FROM_ORDER" -t "BASE64_SIGNED_TX"
```

**Arguments:**
- `-r, --request-id` (required): Request ID from `/ultra/v1/order` response
- `-t, --signed-tx` (required): Base64-encoded signed transaction
- `-k, --api-key`: API key (or use `JUP_API_KEY` env var)

**Output:** Execution result JSON including signature and status.

### send-transaction.ts

Send signed transactions to Solana RPC. **Use for Metis swaps** (Ultra handles RPC internally).

> **Warning**: The default public Solana RPC (`api.mainnet-beta.solana.com`) is rate-limited and unreliable for production use. Use a dedicated RPC provider (Helius, QuickNode, Triton, etc.) for production applications.

```bash
# Default RPC (mainnet-beta)
pnpm send-transaction -t "BASE64_SIGNED_TX"

# Custom RPC
pnpm send-transaction -t "BASE64_SIGNED_TX" -r "https://your-rpc.com"

# With environment variable
export SOLANA_RPC_URL="https://your-rpc.com"
pnpm send-transaction -t "BASE64_SIGNED_TX"
```

**Arguments:**
- `-t, --signed-tx` (required): Base64-encoded signed transaction
- `-r, --rpc-url`: RPC endpoint (default: `https://api.mainnet-beta.solana.com`)
- `--skip-preflight`: Skip preflight checks (faster, less safe)
- `--max-retries`: Max send retries (default: 3)

**Output:** Transaction signature to stdout.

---

## Workflows

### Ultra Swap (Recommended)

Ultra is RPC-less, gasless, with automatic slippage optimization.

```
Ultra Swap Progress:
- [ ] Step 1: Get order from /ultra/v1/order
- [ ] Step 2: Sign the transaction
- [ ] Step 3: Execute via /ultra/v1/execute
- [ ] Step 4: Verify result
```

**Step 1: Get Order**

```bash
ORDER=$(pnpm fetch-api -e /ultra/v1/order -p '{
  "inputMint": "So11111111111111111111111111111111111111112",
  "outputMint": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
  "amount": "1000000",
  "taker": "YOUR_WALLET_ADDRESS"
}')
echo "$ORDER"
```

Response contains `requestId` and `transaction` (base64 unsigned).

**Step 2: Sign Transaction**

Extract transaction from response and sign:

```bash
UNSIGNED_TX=$(echo "$ORDER" | jq -r '.transaction')
SIGNED_TX=$(pnpm wallet-sign -t "$UNSIGNED_TX" -w ~/.config/solana/id.json)
```

**Step 3: Execute Order**

```bash
REQUEST_ID=$(echo "$ORDER" | jq -r '.requestId')
pnpm execute-ultra -r "$REQUEST_ID" -t "$SIGNED_TX"
```

**Step 4: Verify**

Check the signature on [Solscan](https://solscan.io).

---

### Metis Swap (Advanced)

Use Metis when you need custom transaction composition or fine-grained control.

```
Metis Swap Progress:
- [ ] Step 1: Get quote from /swap/v1/quote
- [ ] Step 2: Build transaction via /swap/v1/swap
- [ ] Step 3: Sign the transaction
- [ ] Step 4: Send to RPC
- [ ] Step 5: Verify on-chain
```

**Step 1: Get Quote**

```bash
QUOTE=$(pnpm fetch-api -e /swap/v1/quote -p '{
  "inputMint": "So11111111111111111111111111111111111111112",
  "outputMint": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
  "amount": "1000000",
  "slippageBps": "50"
}')
```

**Step 2: Build Transaction**

```bash
SWAP_TX=$(pnpm fetch-api -e /swap/v1/swap -m POST -b "{
  \"quoteResponse\": $QUOTE,
  \"userPublicKey\": \"YOUR_WALLET_ADDRESS\",
  \"dynamicComputeUnitLimit\": true,
  \"prioritizationFeeLamports\": \"auto\"
}")
```

**Step 3: Sign**

```bash
UNSIGNED_TX=$(echo "$SWAP_TX" | jq -r '.swapTransaction')
SIGNED_TX=$(pnpm wallet-sign -t "$UNSIGNED_TX" --wallet ~/.config/solana/id.json)
```

**Step 4: Send to RPC**

```bash
pnpm send-transaction -t "$SIGNED_TX" -r "https://your-rpc.com"
```

**Step 5: Verify**

Check signature on Solscan.

---

### Prediction Markets (Beta)

Trade on real-world event outcomes. Contracts trade $0-$1 USD, with prices reflecting outcome probability.

```
Prediction Market Flow:
- [ ] Step 1: Browse events/markets
- [ ] Step 2: Create order (buy YES/NO contracts)
- [ ] Step 3: Sign and send transaction
- [ ] Step 4: Monitor position
- [ ] Step 5: Claim winnings (if correct)
```

**Step 1: Browse Events**

```bash
# Search for events
pnpm fetch-api -e /prediction/v1/events/search -p '{"query":"election","limit":"10"}'

# List all events
pnpm fetch-api -e /prediction/v1/events -p '{"category":"politics","includeMarkets":"true"}'

# Get specific event with markets
pnpm fetch-api -e /prediction/v1/events/{eventId} -p '{"includeMarkets":"true"}'
```

**Step 2: Create Order**

```bash
# Buy YES contracts on a market
ORDER=$(pnpm fetch-api -e /prediction/v1/orders -m POST -b '{
  "ownerPubkey": "YOUR_WALLET_ADDRESS",
  "marketId": "MARKET_ID",
  "isYes": true,
  "isBuy": true,
  "contracts": 10,
  "maxBuyPriceUsd": 0.65
}')
```

Response contains `transaction` (base64 unsigned) and order details.

**Step 3: Sign and Send**

```bash
UNSIGNED_TX=$(echo "$ORDER" | jq -r '.transaction')
SIGNED_TX=$(pnpm wallet-sign -t "$UNSIGNED_TX" -w ~/.config/solana/id.json)
pnpm send-transaction -t "$SIGNED_TX" -r "YOUR_RPC_URL"
```

**Step 4: Monitor Position**

```bash
# List your positions
pnpm fetch-api -e /prediction/v1/positions -p '{"ownerPubkey":"YOUR_WALLET_ADDRESS"}'

# Get specific position
pnpm fetch-api -e /prediction/v1/positions/{positionPubkey}

# View order history
pnpm fetch-api -e /prediction/v1/history -p '{"ownerPubkey":"YOUR_WALLET_ADDRESS"}'
```

**Step 5: Claim Winnings**

After market resolves, claim payout for winning positions:

```bash
CLAIM=$(pnpm fetch-api -e /prediction/v1/positions/{positionPubkey}/claim -m POST -b '{
  "ownerPubkey": "YOUR_WALLET_ADDRESS"
}')
UNSIGNED_TX=$(echo "$CLAIM" | jq -r '.transaction')
SIGNED_TX=$(pnpm wallet-sign -t "$UNSIGNED_TX" -w ~/.config/solana/id.json)
pnpm send-transaction -t "$SIGNED_TX" -r "YOUR_RPC_URL"
```

**Prediction API Endpoints**

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/prediction/v1/events` | List events with filters |
| GET | `/prediction/v1/events/search` | Search events by query |
| GET | `/prediction/v1/events/{eventId}` | Get event details |
| GET | `/prediction/v1/markets/{marketId}` | Get market details |
| GET | `/prediction/v1/orderbook/{marketId}` | Get orderbook |
| POST | `/prediction/v1/orders` | Create order (returns unsigned tx) |
| DELETE | `/prediction/v1/orders` | Close/cancel order |
| GET | `/prediction/v1/positions` | List user positions |
| DELETE | `/prediction/v1/positions/{positionPubkey}` | Sell position |
| POST | `/prediction/v1/positions/{positionPubkey}/claim` | Claim winnings |
| GET | `/prediction/v1/leaderboards` | View leaderboards |
| GET | `/prediction/v1/profiles/{ownerPubkey}` | User profile stats |

**Key Concepts**

- **Contracts**: Trade in units, each worth $0-$1 based on probability
- **YES/NO**: Binary outcomes - buy YES if you think event happens, NO otherwise
- **Settlement**: Winning contracts pay $1, losing contracts pay $0
- **No claim fees**: Winners receive full $1 per contract

---

### Jupiter Lend

Deposit tokens to earn yield or borrow against collateral.

**Deposit (Earn)**

```bash
# Get deposit transaction
DEPOSIT=$(pnpm fetch-api -e /lend/v1/earn/deposit -m POST -b '{
  "asset": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
  "amount": "1000000",
  "signer": "YOUR_WALLET_ADDRESS"
}')

# Sign and send
UNSIGNED_TX=$(echo "$DEPOSIT" | jq -r '.transaction')
SIGNED_TX=$(pnpm wallet-sign -t "$UNSIGNED_TX" -w ~/.config/solana/id.json)
pnpm send-transaction -t "$SIGNED_TX" -r "YOUR_RPC_URL"
```

**Withdraw**

```bash
WITHDRAW=$(pnpm fetch-api -e /lend/v1/earn/withdraw -m POST -b '{
  "asset": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
  "amount": "1000000",
  "signer": "YOUR_WALLET_ADDRESS"
}')
# Sign and send as above
```

---

### Portfolio API

Track DeFi positions, platform info, and staked JUP across Solana.

**Get Positions**

Fetch all positions for a wallet address across Jupiter products.

```bash
# Get all positions
pnpm fetch-api -e /portfolio/v1/positions/YOUR_WALLET_ADDRESS

# Filter by specific platforms
pnpm fetch-api -e /portfolio/v1/positions/YOUR_WALLET_ADDRESS -p '{"platforms":"jupiter-exchange,jupiter-governance"}'
```

Response includes:
- `elements`: Array of position types (Multiple, Liquidity, Leverage, BorrowLend, Trade)
- `tokenInfo`: Token metadata indexed by network and address
- `fetcherReports`: Status of each data fetcher

**Get Platforms**

List all available platforms tracked by the Portfolio API.

```bash
pnpm fetch-api -e /portfolio/v1/platforms
```

Response includes platform details:
- `id`: Platform identifier (e.g., `jupiter-exchange`)
- `name`: Display name
- `image`: Logo URL
- `description`: Platform summary
- `defiLlamaId`: DefiLlama reference
- `isDeprecated`: Whether platform is deprecated
- `tags`: Categorization tags
- `links`: Social/web links (website, discord, twitter, github, docs)

**Get Staked JUP**

Check staked JUP amounts and pending unstaking for a wallet.

```bash
pnpm fetch-api -e /portfolio/v1/staked-jup/YOUR_WALLET_ADDRESS
```

Response:
```json
{
  "stakedAmount": 15000.5,
  "unstaking": [
    {
      "amount": 500,
      "until": 1711000000000
    }
  ]
}
```

- `stakedAmount`: Total staked JUP
- `unstaking`: Pending unstakes with amount and completion timestamp (ms)

---

### Trigger API (Limit Orders)

Create orders that execute automatically when price conditions are met.

**Create Limit Order**

```bash
ORDER=$(pnpm fetch-api -e /trigger/v1/createOrder -m POST -b '{
  "inputMint": "So11111111111111111111111111111111111111112",
  "outputMint": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
  "maker": "YOUR_WALLET_ADDRESS",
  "payer": "YOUR_WALLET_ADDRESS",
  "params": {
    "makingAmount": "1000000000",
    "takingAmount": "150000000",
    "expiredAt": null
  }
}')

# Sign and send
UNSIGNED_TX=$(echo "$ORDER" | jq -r '.transaction')
SIGNED_TX=$(pnpm wallet-sign -t "$UNSIGNED_TX" -w ~/.config/solana/id.json)
pnpm send-transaction -t "$SIGNED_TX" -r "YOUR_RPC_URL"
```

Parameters:
- `makingAmount`: Amount of input token to sell (in smallest units)
- `takingAmount`: Minimum amount of output token to receive
- `expiredAt`: Unix timestamp for expiration (null = no expiry)
- `slippageBps`: Optional slippage tolerance (0 = exact price only)

**Get Orders**

```bash
# Get active orders
pnpm fetch-api -e /trigger/v1/getTriggerOrders -p '{"user":"YOUR_WALLET","orderStatus":"active"}'

# Get order history
pnpm fetch-api -e /trigger/v1/getTriggerOrders -p '{"user":"YOUR_WALLET","orderStatus":"history","page":"1"}'
```

**Cancel Order**

```bash
# Cancel single order
CANCEL=$(pnpm fetch-api -e /trigger/v1/cancelOrder -m POST -b '{
  "maker": "YOUR_WALLET_ADDRESS",
  "order": "ORDER_ACCOUNT_ADDRESS",
  "computeUnitPrice": "auto"
}')
# Sign and send transaction

# Cancel all orders (batched in groups of 5)
CANCEL_ALL=$(pnpm fetch-api -e /trigger/v1/cancelOrders -m POST -b '{
  "maker": "YOUR_WALLET_ADDRESS",
  "computeUnitPrice": "auto"
}')
```

**Trigger API Endpoints**

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/trigger/v1/createOrder` | Create limit order |
| GET | `/trigger/v1/getTriggerOrders` | Get orders by wallet |
| POST | `/trigger/v1/cancelOrder` | Cancel single order |
| POST | `/trigger/v1/cancelOrders` | Cancel multiple orders (batched) |

**Fees**: 0.03% for stable pairs, 0.1% for other pairs.

---

### Recurring API (DCA)

Automate recurring token purchases at specified intervals.

**Create DCA Order**

```bash
ORDER=$(pnpm fetch-api -e /recurring/v1/createOrder -m POST -b '{
  "user": "YOUR_WALLET_ADDRESS",
  "inputMint": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
  "outputMint": "So11111111111111111111111111111111111111112",
  "params": {
    "time": {
      "inAmount": "10000000",
      "numberOfOrders": 10,
      "interval": 86400,
      "minPrice": null,
      "maxPrice": null,
      "startAt": null
    }
  }
}')

# Sign and send
UNSIGNED_TX=$(echo "$ORDER" | jq -r '.transaction')
SIGNED_TX=$(pnpm wallet-sign -t "$UNSIGNED_TX" -w ~/.config/solana/id.json)
pnpm send-transaction -t "$SIGNED_TX" -r "YOUR_RPC_URL"
```

Parameters:
- `inAmount`: Total amount to spend (raw units)
- `numberOfOrders`: How many purchases to make
- `interval`: Seconds between purchases (86400 = daily)
- `minPrice`/`maxPrice`: Optional price bounds (null = any price)
- `startAt`: Unix timestamp to start (null = immediate)

**Get Orders**

```bash
# Get active DCA orders
pnpm fetch-api -e /recurring/v1/getRecurringOrders -p '{"user":"YOUR_WALLET","orderStatus":"active","recurringType":"time"}'

# Get order history
pnpm fetch-api -e /recurring/v1/getRecurringOrders -p '{"user":"YOUR_WALLET","orderStatus":"history","recurringType":"time","page":"1"}'
```

**Cancel Order**

```bash
CANCEL=$(pnpm fetch-api -e /recurring/v1/cancelOrder -m POST -b '{
  "user": "YOUR_WALLET_ADDRESS",
  "order": "ORDER_ACCOUNT_ADDRESS",
  "recurringType": "time"
}')
# Sign and send transaction
```

**Recurring API Endpoints**

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/recurring/v1/createOrder` | Create DCA order |
| GET | `/recurring/v1/getRecurringOrders` | Get orders by wallet |
| POST | `/recurring/v1/cancelOrder` | Cancel order |

**Fees**: 0.1% per execution. Token2022 tokens NOT supported.

---

## API Endpoints Reference

| Use Case | API | Endpoint |
|----------|-----|----------|
| Token swaps (default) | Ultra | `/ultra/v1/order`, `/ultra/v1/execute` |
| Swaps with control | Metis | `/swap/v1/quote`, `/swap/v1/swap` |
| Limit orders | Trigger | `/trigger/v1/createOrder`, `/trigger/v1/cancelOrder` |
| Get limit orders | Trigger | `/trigger/v1/getTriggerOrders` |
| DCA orders | Recurring | `/recurring/v1/createOrder`, `/recurring/v1/cancelOrder` |
| Get DCA orders | Recurring | `/recurring/v1/getRecurringOrders` |
| Token search | Ultra | `/ultra/v1/search` |
| Token holdings | Ultra | `/ultra/v1/holdings/{address}` |
| Token warnings | Ultra | `/ultra/v1/shield` |
| Token prices | Price | `/price/v3?ids={mints}` |
| Token metadata | Tokens | `/tokens/v2/search?query={query}` |
| Portfolio positions | Portfolio | `/portfolio/v1/positions/{address}` |
| Portfolio platforms | Portfolio | `/portfolio/v1/platforms` |
| Staked JUP | Portfolio | `/portfolio/v1/staked-jup/{address}` |
| Prediction markets | Prediction | `/prediction/v1/events`, `/prediction/v1/orders` |
| Lending deposit | Lend | `/lend/v1/earn/deposit` |
| Lending withdraw | Lend | `/lend/v1/earn/withdraw` |

---

## Caveats & Limitations

### API Key & Rate Limits

| Tier | Rate Limit |
|------|------------|
| Free | 60 requests/minute |
| Pro | Up to 30,000 requests/minute |
| Ultra | Dynamic scaling with executed swap volume |

Ultra rate limits increase as you execute more swaps. Base: 50 requests per 10-second window.

### Fees

| API | Fee |
|-----|-----|
| Ultra | 5-10 basis points per swap |
| Metis | No Jupiter fee (you pay gas) |

Integrators can add custom fees (50-255 bps). Jupiter takes 20% of integrator fees.

### Gasless Requirements

Ultra offers "gasless" swaps where Jupiter pays the transaction fees, but with important caveats:
- **User still needs SOL** for account rent (creating token accounts)
- **User must sign** the transaction (not truly "zero-touch")
- **Minimum trade amount**: ~$10 equivalent
- Automatic when taker has <0.01 SOL
- JupiterZ RFQ: market makers pay transaction fees

### Transaction Size Limit

Solana transactions are limited to **1232 bytes**. If you hit this:
- Reduce `maxAccounts` parameter in quote request
- Use `dynamicComputeUnitLimit: true` for Metis

### Token Limitations

- **Token2022**: NOT supported for Recurring (DCA) orders
- Some tokens may have transfer fees or freeze authority

### Ultra vs Metis

| Feature | Ultra | Metis |
|---------|-------|-------|
| RPC required | No (Jupiter handles) | Yes (your RPC) |
| Gasless | Yes (conditions apply) | No |
| Custom instructions | No | Yes |
| Transaction composition | No | Yes |
| Slippage | Auto-optimized | Manual |

**Use Ultra** for most swaps. **Use Metis** only when you need to add custom instructions or compose transactions.

### Common Errors

| Error | Cause | Fix |
|-------|-------|-----|
| `TransactionExpiredBlockhashNotFound` | Blockhash expired | Request fresh order/quote |
| `SlippageToleranceExceeded` | Price moved too much | Increase slippage or retry |
| `InsufficientFunds` | Not enough SOL/tokens | Check balances |
| `RateLimited (429)` | Too many requests | Wait and retry, or upgrade tier |
| `InvalidSignature` | Wrong signer or corrupted tx | Verify wallet matches taker address |

### Ultra Execute Error Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| -1 to -5 | Client/validation errors |
| -1000 to -1999 | Aggregator routing errors |
| -2000 to -2999 | RFQ (market maker) errors |

---

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `JUP_API_KEY` | Jupiter API key | (required) |
| `SOLANA_RPC_URL` | RPC endpoint for send-transaction | `https://api.mainnet-beta.solana.com` |

---

## Common Token Mints

| Token | Mint Address |
|-------|--------------|
| SOL (wrapped) | `So11111111111111111111111111111111111111112` |
| USDC | `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v` |
| USDT | `Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB` |
| JUP | `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` |

---

## Resources

**Freshness note:** This skill includes Jupiter API guidance, but the API can change. After each new run/session, verify endpoints and params against the latest docs at [dev.jup.ag](https://dev.jup.ag).

### Docs URLs for Claude Sync

Check these first on each run/session:

- `https://dev.jup.ag/llms.txt`
- `https://dev.jup.ag/llms-full.txt`

Then verify workflow-specific pages:

- `https://dev.jup.ag/get-started/index.md`
- `https://dev.jup.ag/portal/setup.md`
- `https://dev.jup.ag/portal/rate-limit.md`
- `https://dev.jup.ag/portal/responses.md`
- `https://dev.jup.ag/docs/ultra/index.md`
- `https://dev.jup.ag/docs/ultra/get-started.md`
- `https://dev.jup.ag/docs/ultra/get-order.md`
- `https://dev.jup.ag/docs/ultra/execute-order.md`
- `https://dev.jup.ag/docs/ultra/response.md`
- `https://dev.jup.ag/docs/ultra/rate-limit.md`
- `https://dev.jup.ag/docs/ultra/search-token.md`
- `https://dev.jup.ag/docs/swap/index.md`
- `https://dev.jup.ag/docs/swap/get-quote.md`
- `https://dev.jup.ag/docs/swap/build-swap-transaction.md`
- `https://dev.jup.ag/docs/swap/send-swap-transaction.md`
- `https://dev.jup.ag/docs/swap/common-errors.md`
- `https://dev.jup.ag/updates/index.md`

Any Jupiter docs page can also be fetched as markdown by appending `.md` to the path.

- [Jupiter Portal](https://portal.jup.ag) - API key management
- [Jupiter Docs](https://dev.jup.ag) - Full documentation
- [Status Page](https://status.jup.ag) - API status
- [Solscan](https://solscan.io) - Transaction explorer

## [Additional Markdown]

### README.md

A Claude Code skill for executing Jupiter API operations on Solana. Includes scripts for fetching quotes, signing transactions, and executing swaps.

## Prerequisites

- Node.js 18+
- pnpm (recommended) or npm
- Jupiter API key from [portal.jup.ag](https://portal.jup.ag)
- Solana wallet (for signing transactions)

## Installation

```bash
# Clone the repo
cd /path/to/jup-skill

# Install dependencies
pnpm install
```

## Setup

### 1. Get API Key

1. Visit [portal.jup.ag](https://portal.jup.ag)
2. Create an account
3. Generate an API key

### 2. Configure Environment

```bash
# Set Jupiter API key
export JUP_API_KEY=your_api_key_here

# Optional: Set custom RPC (for Metis swaps)
export SOLANA_RPC_URL=https://your-rpc.com
```

`JUP_API_KEY` is required for all Jupiter API calls. `SOLANA_RPC_URL` is optional and only used by `send-transaction`.

### 3. Wallet Setup

You'll need a Solana wallet file to sign transactions.

> **SECURITY NOTE**: This tool only accepts wallet files, not private keys via command line arguments. This prevents exposure in shell history and process listings.
>
> Wallet files contain private key material. Do not use a high-value wallet with this workflow. Prefer a dedicated low-balance wallet, use ephemeral keys for testing, and use hardware signing where possible.

```bash
# Generate new wallet
solana-keygen new -o ~/.config/solana/id.json

# Or use existing wallet - the --wallet flag is required
pnpm wallet-sign -t "TX" --wallet ~/.config/solana/id.json

# Tilde expansion is supported
pnpm wallet-sign -t "TX" --wallet ~/my-wallets/trading.json
```

## Usage

Before running any script command below, install dependencies:

```bash
pnpm install
```

### Quick Examples

```bash
# Search for tokens
pnpm fetch-api -e /ultra/v1/search -p '{"query":"SOL"}'

# Get swap order
pnpm fetch-api -e /ultra/v1/order -p '{
  "inputMint": "So11111111111111111111111111111111111111112",
  "outputMint": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
  "amount": "1000000",
  "taker": "YOUR_WALLET_ADDRESS"
}'

# Sign a transaction (--wallet flag is required)
pnpm wallet-sign -t "BASE64_UNSIGNED_TX" --wallet ~/.config/solana/id.json

# Execute Ultra order
pnpm execute-ultra -r "REQUEST_ID" -t "BASE64_SIGNED_TX"

# Send transaction to RPC (for Metis)
# Note: Default public RPC is rate-limited. Use a dedicated RPC for production.
pnpm send-transaction -t "BASE64_SIGNED_TX"
```

### Complete Ultra Swap Flow

```bash
# 1. Get order
ORDER=$(pnpm fetch-api -e /ultra/v1/order -p '{
  "inputMint": "So11111111111111111111111111111111111111112",
  "outputMint": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
  "amount": "1000000",
  "taker": "YOUR_WALLET_ADDRESS"
}')

# 2. Extract and sign (--wallet flag is required)
UNSIGNED_TX=$(echo "$ORDER" | jq -r '.transaction')
SIGNED_TX=$(pnpm wallet-sign -t "$UNSIGNED_TX" --wallet ~/.config/solana/id.json)

# 3. Execute
REQUEST_ID=$(echo "$ORDER" | jq -r '.requestId')
pnpm execute-ultra -r "$REQUEST_ID" -t "$SIGNED_TX"
```

## Scripts

| Script | Purpose |
|--------|---------|
| `fetch-api.ts` | Fetch from any Jupiter API endpoint |
| `wallet-sign.ts` | Sign transactions with local wallet file |
| `execute-ultra.ts` | Execute Ultra orders |
| `send-transaction.ts` | Send signed transactions to RPC |

## Claude Code Skill

This repo includes a `SKILL.md` file that can be used as a Claude Code skill. The skill provides:

- Quick reference for all scripts
- Complete workflows for Ultra and Metis swaps
- API endpoint reference
- Caveats and error handling guidance

### Installing as a Skill

Add to your Claude Code skills directory:

```bash
# Link or copy to skills directory
ln -s /path/to/jup-skill ~/.claude/skills/jup-skill
```

## Troubleshooting

### "API key required" error

Set the `JUP_API_KEY` environment variable or pass `--api-key` flag.

### "Rate limited (429)" error

- Free tier: 60 requests/minute
- Consider upgrading at [portal.jup.ag](https://portal.jup.ag)
- Ultra rate limits scale with swap volume

### "Transaction expired" error

Blockhash expired. Request a fresh order/quote and try again.

### "Insufficient funds" error

Check that your wallet has enough SOL for fees and the input token. Note: Even "gasless" Ultra swaps require SOL for account rent (creating token accounts).

## Resources

Freshness note: this repo documents the Jupiter API flow, but the API can change. After each new run/session, check the latest docs at [dev.jup.ag](https://dev.jup.ag) before executing.

### Docs URLs for Claude Sync

Check these first on each run/session:

- `https://dev.jup.ag/llms.txt`
- `https://dev.jup.ag/llms-full.txt`

Then verify workflow-specific pages:

- `https://dev.jup.ag/get-started/index.md`
- `https://dev.jup.ag/portal/setup.md`
- `https://dev.jup.ag/portal/rate-limit.md`
- `https://dev.jup.ag/portal/responses.md`
- `https://dev.jup.ag/docs/ultra/index.md`
- `https://dev.jup.ag/docs/ultra/get-started.md`
- `https://dev.jup.ag/docs/ultra/get-order.md`
- `https://dev.jup.ag/docs/ultra/execute-order.md`
- `https://dev.jup.ag/docs/ultra/response.md`
- `https://dev.jup.ag/docs/ultra/rate-limit.md`
- `https://dev.jup.ag/docs/ultra/search-token.md`
- `https://dev.jup.ag/docs/swap/index.md`
- `https://dev.jup.ag/docs/swap/get-quote.md`
- `https://dev.jup.ag/docs/swap/build-swap-transaction.md`
- `https://dev.jup.ag/docs/swap/send-swap-transaction.md`
- `https://dev.jup.ag/docs/swap/common-errors.md`
- `https://dev.jup.ag/updates/index.md`

Any Jupiter docs page can also be fetched as markdown by appending `.md` to the path.

- [Jupiter Portal](https://portal.jup.ag) - API key management
- [Jupiter Docs](https://dev.jup.ag) - Full documentation
- [Status Page](https://status.jup.ag) - API status
- [Solscan](https://solscan.io) - Transaction explorer

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lifeofpavs",
  "slug": "jup-skill",
  "displayName": "Jupiter Skill for OpenClaw",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771179003891,
    "commit": "https://github.com/openclaw/skills/commit/900453bf1bd5232fe7b4c64d4844275f978a09c7"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771162678267,
      "commit": "https://github.com/openclaw/skills/commit/ec7f1500686a8c5a8df1c7347bb6faf4b61c740c"
    }
  ]
}
```

### package.json

```json
{
  "name": "jup-skill",
  "version": "1.0.0",
  "description": "Jupiter API skill for Claude - fetch, sign, and execute Solana transactions",
  "type": "module",
  "main": "dist/index.js",
  "scripts": {
    "build": "tsc",
    "fetch-api": "tsx scripts/fetch-api.ts",
    "execute-ultra": "tsx scripts/execute-ultra.ts",
    "wallet-sign": "tsx scripts/wallet-sign.ts",
    "send-transaction": "tsx scripts/send-transaction.ts"
  },
  "keywords": [
    "jupiter",
    "solana",
    "swap",
    "defi",
    "claude",
    "skill"
  ],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "@solana/web3.js": "^1.95.0",
    "bs58": "^6.0.0",
    "commander": "^12.1.0"
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "tsx": "^4.19.0",
    "typescript": "^5.6.0"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### scripts/execute-ultra.ts

```typescript
#!/usr/bin/env tsx
/**
 * execute-ultra.ts - Execute Ultra orders on Jupiter
 *
 * Usage:
 *   pnpm execute-ultra --request-id "UUID" --signed-tx "BASE64_SIGNED_TX"
 *
 * This script:
 *   1. Takes the requestId from /ultra/v1/order response
 *   2. Takes the signed transaction (sign with wallet-sign.ts first)
 *   3. POSTs to /ultra/v1/execute
 *   4. Returns execution result
 */

import { Command } from "commander";
import { getApiKey, printApiKeyError, isValidBase64, isValidUUID } from "./utils.js";

const EXECUTE_URL = "https://api.jup.ag/ultra/v1/execute";
const REQUEST_TIMEOUT_MS = 30000;

interface ExecuteOptions {
  requestId: string;
  signedTx: string;
  apiKey?: string;
}

interface ExecuteResponse {
  status: "Success" | "Failed";
  signature?: string;
  error?: string;
  code?: string;
  slot?: number;
  inputAmountResult?: string;
  outputAmountResult?: string;
}

async function executeOrder(options: ExecuteOptions): Promise<void> {
  const apiKey = getApiKey(options.apiKey);

  if (!apiKey) {
    printApiKeyError();
    process.exit(1);
  }

  // Validate inputs
  if (!options.requestId) {
    console.error("Error: --request-id is required");
    console.error("Get the requestId from the /ultra/v1/order response");
    process.exit(1);
  }

  if (!isValidUUID(options.requestId)) {
    console.error("Error: Invalid request ID format. Expected UUID format.");
    process.exit(1);
  }

  if (!options.signedTx) {
    console.error("Error: --signed-tx is required");
    console.error("Sign the transaction first using: pnpm wallet-sign --unsigned-tx ...");
    process.exit(1);
  }

  // Validate base64 format
  if (!isValidBase64(options.signedTx)) {
    console.error("Error: Invalid base64 format for signed transaction");
    process.exit(1);
  }

  const body = {
    requestId: options.requestId,
    signedTransaction: options.signedTx,
  };

  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), REQUEST_TIMEOUT_MS);

  try {
    const response = await fetch(EXECUTE_URL, {
      method: "POST",
      headers: {
        "x-api-key": apiKey,
        "Content-Type": "application/json",
      },
      body: JSON.stringify(body),
      signal: controller.signal,
    });

    // Check for rate limiting
    if (response.status === 429) {
      const retryAfter = response.headers.get("Retry-After");
      console.error("Error: Rate limited by Jupiter API");
      if (retryAfter) {
        console.error(`Retry after: ${retryAfter} seconds`);
      }
      console.error("\nUltra rate limits scale with your executed swap volume.");
      console.error("See: https://dev.jup.ag/docs/ultra/rate-limit.md");
      process.exit(1);
    }

    let data: ExecuteResponse;
    try {
      data = (await response.json()) as ExecuteResponse;
    } catch (e) {
      console.error("Error: API returned non-JSON response");
      console.error(`Status: ${response.status}`);
      const text = await response.text().catch(() => "Unable to read response");
      console.error(`Body: ${text.slice(0, 500)}`);
      process.exit(1);
    }

    if (!response.ok) {
      console.error(`Error: API returned status ${response.status}`);
      console.error(JSON.stringify(data, null, 2));
      process.exit(1);
    }

    // Output result
    console.log(JSON.stringify(data, null, 2));

    // Additional info to stderr
    if (data.status === "Success" && data.signature) {
      console.error(`\nTransaction successful!`);
      console.error(`Signature: ${data.signature}`);
      console.error(`Explorer: https://solscan.io/tx/${data.signature}`);
    } else if (data.status === "Failed") {
      console.error(`\nTransaction failed!`);
      if (data.error) {
        console.error(`Error: ${data.error}`);
      }
      if (data.code) {
        console.error(`Code: ${data.code}`);
      }
      process.exit(1);
    }
  } catch (error) {
    if (error instanceof Error) {
      if (error.name === "AbortError") {
        console.error(`Error: Request timed out after ${REQUEST_TIMEOUT_MS / 1000} seconds`);
      } else {
        console.error(`Network error: ${error.message}`);
      }
    } else {
      console.error("Unknown error occurred");
    }
    process.exit(1);
  } finally {
    clearTimeout(timeoutId);
  }
}

// CLI setup
const program = new Command();

program
  .name("execute-ultra")
  .description("Execute Ultra orders on Jupiter")
  .requiredOption(
    "-r, --request-id <id>",
    "Request ID from /ultra/v1/order response"
  )
  .requiredOption(
    "-t, --signed-tx <base64>",
    "Base64-encoded signed transaction"
  )
  .option("-k, --api-key <key>", "Jupiter API key (or use JUP_API_KEY env var)")
  .action(executeOrder);

program.parse();
```

### scripts/fetch-api.ts

```typescript
#!/usr/bin/env tsx
/**
 * fetch-api.ts - Fetch data from any Jupiter API endpoint
 *
 * Usage:
 *   pnpm fetch-api --endpoint /ultra/v1/search --params '{"query":"SOL"}'
 *   pnpm fetch-api --endpoint /ultra/v1/order --params '{"inputMint":"So11...","outputMint":"EPjF...","amount":"1000000","taker":"YOUR_WALLET"}'
 *   pnpm fetch-api --endpoint /swap/v1/swap --method POST --body '{"quoteResponse":{...},"userPublicKey":"..."}'
 */

import { Command } from "commander";
import { getApiKey, printApiKeyError } from "./utils.js";

const BASE_URL = "https://api.jup.ag";
const REQUEST_TIMEOUT_MS = 30000;

interface FetchOptions {
  endpoint: string;
  params?: string;
  body?: string;
  method: string;
  apiKey?: string;
}

async function fetchApi(options: FetchOptions): Promise<void> {
  const apiKey = getApiKey(options.apiKey);

  if (!apiKey) {
    printApiKeyError();
    process.exit(1);
  }

  // Build URL with query params for GET requests
  let url = `${BASE_URL}${options.endpoint}`;

  const headers: Record<string, string> = {
    "x-api-key": apiKey,
    "Content-Type": "application/json",
  };

  const fetchOptions: RequestInit = {
    method: options.method.toUpperCase(),
    headers,
  };

  // Handle params for GET or body for POST
  if (options.method.toUpperCase() === "GET" && options.params) {
    try {
      const params = JSON.parse(options.params);
      const searchParams = new URLSearchParams();
      for (const [key, value] of Object.entries(params)) {
        searchParams.append(key, String(value));
      }
      url += `?${searchParams.toString()}`;
    } catch (e) {
      console.error("Error: Invalid JSON in --params");
      console.error("Expected format: '{\"key\":\"value\"}'");
      process.exit(1);
    }
  } else if (options.method.toUpperCase() === "POST") {
    if (options.body) {
      try {
        // Validate JSON
        JSON.parse(options.body);
        fetchOptions.body = options.body;
      } catch (e) {
        console.error("Error: Invalid JSON in --body");
        process.exit(1);
      }
    } else if (options.params) {
      // Allow --params for POST body as well
      try {
        JSON.parse(options.params);
        fetchOptions.body = options.params;
      } catch (e) {
        console.error("Error: Invalid JSON in --params");
        process.exit(1);
      }
    }
  }

  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), REQUEST_TIMEOUT_MS);

  try {
    const response = await fetch(url, { ...fetchOptions, signal: controller.signal });

    // Check for rate limiting
    if (response.status === 429) {
      const retryAfter = response.headers.get("Retry-After");
      console.error("Error: Rate limited by Jupiter API");
      if (retryAfter) {
        console.error(`Retry after: ${retryAfter} seconds`);
      }
      console.error("\nConsider upgrading your API tier at https://portal.jup.ag");
      process.exit(1);
    }

    let data;
    try {
      data = await response.json();
    } catch (e) {
      console.error("Error: API returned non-JSON response");
      console.error(`Status: ${response.status}`);
      const text = await response.text().catch(() => "Unable to read response");
      console.error(`Body: ${text.slice(0, 500)}`);
      process.exit(1);
    }

    if (!response.ok) {
      console.error(`Error: API returned status ${response.status}`);
      console.error(JSON.stringify(data, null, 2));
      process.exit(1);
    }

    // Output JSON to stdout for piping to other tools
    console.log(JSON.stringify(data, null, 2));
  } catch (error) {
    if (error instanceof Error) {
      if (error.name === "AbortError") {
        console.error(`Error: Request timed out after ${REQUEST_TIMEOUT_MS / 1000} seconds`);
      } else {
        console.error(`Network error: ${error.message}`);
      }
    } else {
      console.error("Unknown error occurred");
    }
    process.exit(1);
  } finally {
    clearTimeout(timeoutId);
  }
}

// CLI setup
const program = new Command();

program
  .name("fetch-api")
  .description("Fetch data from any Jupiter API endpoint")
  .requiredOption("-e, --endpoint <path>", "API endpoint path (e.g., /ultra/v1/order)")
  .option("-p, --params <json>", "Query parameters as JSON string (for GET) or body (for POST)")
  .option("-b, --body <json>", "Request body as JSON string (for POST)")
  .option("-m, --method <method>", "HTTP method (GET or POST)", "GET")
  .option("-k, --api-key <key>", "Jupiter API key (or use JUP_API_KEY env var)")
  .action(fetchApi);

program.parse();
```

### scripts/send-transaction.ts

```typescript
#!/usr/bin/env tsx
/**
 * send-transaction.ts - Send signed transactions to Solana RPC
 *
 * Usage:
 *   pnpm send-transaction --signed-tx "BASE64_SIGNED_TX"
 *   pnpm send-transaction --signed-tx "BASE64_SIGNED_TX" --rpc-url "https://your-rpc.com"
 *
 * This script:
 *   1. Takes a signed transaction (base64)
 *   2. Sends it to the specified RPC endpoint
 *   3. Waits for confirmation
 *   4. Returns the transaction signature
 *
 * Use this for Metis swaps or any transaction that needs manual RPC submission.
 * For Ultra swaps, use execute-ultra.ts instead (Jupiter handles RPC internally).
 */

import { Command } from "commander";
import {
  Connection,
  VersionedTransaction,
  SendTransactionError,
} from "@solana/web3.js";

const DEFAULT_RPC_URL = "https://api.mainnet-beta.solana.com";

interface SendOptions {
  signedTx: string;
  rpcUrl?: string;
  skipPreflight?: boolean;
  maxRetries?: string;
}

function getRpcUrl(providedUrl?: string): string {
  if (providedUrl) return providedUrl;
  if (process.env.SOLANA_RPC_URL) return process.env.SOLANA_RPC_URL;
  return DEFAULT_RPC_URL;
}

async function sendTransaction(options: SendOptions): Promise<void> {
  const rpcUrl = getRpcUrl(options.rpcUrl);

  console.error(`Using RPC: ${rpcUrl}`);

  if (rpcUrl === DEFAULT_RPC_URL) {
    console.error("Warning: Using public Solana RPC which is rate-limited.");
    console.error("For production, set SOLANA_RPC_URL to your own RPC endpoint.");
  }

  // Deserialize the transaction
  let transaction: VersionedTransaction;
  try {
    const txBuffer = Buffer.from(options.signedTx, "base64");
    transaction = VersionedTransaction.deserialize(txBuffer);
  } catch (error) {
    console.error("Error: Failed to deserialize transaction");
    console.error("Ensure the transaction is a valid base64-encoded signed VersionedTransaction");
    process.exit(1);
  }

  // Check if transaction is signed
  if (transaction.signatures.length === 0) {
    console.error("Error: Transaction has no signatures");
    console.error("Sign the transaction first using: pnpm wallet-sign --unsigned-tx ...");
    process.exit(1);
  }
  
  // Create connection
  const connection = new Connection(rpcUrl, "confirmed");

  // Send transaction
  try {
    console.error("Sending transaction...");

    const maxRetries = options.maxRetries ? parseInt(options.maxRetries, 10) : 3;
    if (isNaN(maxRetries) || maxRetries < 0) {
      console.error("Error: --max-retries must be a non-negative integer");
      process.exit(1);
    }

    const signature = await connection.sendTransaction(transaction, {
      skipPreflight: options.skipPreflight ?? false,
      maxRetries,
    });

    console.error("Transaction sent, waiting for confirmation...");

    // Wait for confirmation using non-deprecated API
    const latestBlockhash = await connection.getLatestBlockhash();
    const confirmation = await connection.confirmTransaction({
      signature,
      blockhash: latestBlockhash.blockhash,
      lastValidBlockHeight: latestBlockhash.lastValidBlockHeight,
    }, "confirmed");

    if (confirmation.value.err) {
      console.error("Error: Transaction failed on-chain");
      console.error(JSON.stringify(confirmation.value.err, null, 2));
      process.exit(1);
    }

    // Output signature to stdout
    console.log(signature);

    // Additional info to stderr
    console.error(`\nTransaction confirmed!`);
    console.error(`Signature: ${signature}`);
    console.error(`Explorer: https://solscan.io/tx/${signature}`);
  } catch (error) {
    if (error instanceof SendTransactionError) {
      console.error("Error: Failed to send transaction");
      console.error(`Message: ${error.message}`);

      // Try to get more details
      const logs = error.logs;
      if (logs && logs.length > 0) {
        console.error("\nTransaction logs:");
        logs.forEach((log) => console.error(`  ${log}`));
      }
    } else if (error instanceof Error) {
      console.error(`Error: ${error.message}`);

      // Common error hints
      if (error.message.includes("blockhash")) {
        console.error("\nHint: The transaction's blockhash may have expired.");
        console.error("Request a fresh transaction and try again.");
      } else if (error.message.includes("insufficient")) {
        console.error("\nHint: The wallet may have insufficient SOL for fees.");
      } else if (error.message.includes("429") || error.message.includes("rate")) {
        console.error("\nHint: RPC rate limited. Try a different RPC endpoint.");
        console.error("You can specify one with: --rpc-url <url>");
      }
    } else {
      console.error("Unknown error occurred");
    }
    process.exit(1);
  }
}

// CLI setup
const program = new Command();

program
  .name("send-transaction")
  .description("Send signed transactions to Solana RPC")
  .requiredOption("-t, --signed-tx <base64>", "Base64-encoded signed transaction")
  .option(
    "-r, --rpc-url <url>",
    `RPC endpoint URL (default: ${DEFAULT_RPC_URL}, or SOLANA_RPC_URL env var)`
  )
  .option(
    "--skip-preflight",
    "Skip preflight transaction checks (faster but less safe)"
  )
  .option("--max-retries <number>", "Maximum send retries (default: 3)")
  .action(sendTransaction);

program.parse();
```

### scripts/utils.ts

```typescript
/**
 * utils.ts - Shared utility functions for Jupiter API scripts
 */

/**
 * Gets the Jupiter API key from provided value or environment variable
 */
export function getApiKey(providedKey?: string): string | null {
  if (providedKey) return providedKey;
  if (process.env.JUP_API_KEY) return process.env.JUP_API_KEY;
  return null;
}

/**
 * Prints an error message about missing API key with instructions
 */
export function printApiKeyError(): void {
  console.error(`
Error: Jupiter API key is required.

To get an API key:
  1. Visit https://portal.jup.ag
  2. Create an account and generate an API key
  3. Use it via:
     - --api-key flag: pnpm fetch-api --api-key YOUR_KEY ...
     - Environment variable: export JUP_API_KEY=YOUR_KEY

Rate limits:
  - Free tier: 60 requests/minute
  - Pro tier: Up to 30,000 requests/minute
  - Ultra tier: Dynamic scaling with swap volume
`);
}

/**
 * Validates if a string is valid base64
 */
export function isValidBase64(str: string): boolean {
  if (!str || str.length === 0) return false;

  // Base64 regex: allows A-Z, a-z, 0-9, +, /, and = for padding
  const base64Regex = /^[A-Za-z0-9+/]*={0,2}$/;

  // Check regex and length (must be multiple of 4)
  if (!base64Regex.test(str) || str.length % 4 !== 0) {
    return false;
  }

  // Try to decode to verify
  try {
    Buffer.from(str, "base64");
    return true;
  } catch {
    return false;
  }
}

/**
 * Validates if a string is a valid UUID format
 * Accepts any version of UUID (1-5), not just v4
 */
export function isValidUUID(str: string): boolean {
  if (!str) return false;

  // General UUID format: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
  const uuidRegex = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
  return uuidRegex.test(str);
}
```

### scripts/wallet-sign.ts

```typescript
#!/usr/bin/env tsx
/**
 * wallet-sign.ts - Sign Solana transactions using a local wallet
 *
 * Usage:
 *   pnpm wallet-sign --unsigned-tx "BASE64_TX" --wallet ~/.config/solana/id.json
 *   pnpm wallet-sign --unsigned-tx "BASE64_TX" --wallet /path/to/wallet.json
 *
 * Supports:
 *   - Solana CLI JSON wallet format (array of 64 bytes)
 *
 * SECURITY NOTE: The --wallet flag is required. This script does not accept
 * private keys via command line arguments to prevent exposure in shell history
 * and process listings.
 */

import { Command } from "commander";
import { Keypair, VersionedTransaction } from "@solana/web3.js";
import { readFileSync, existsSync } from "fs";
import { homedir } from "os";
import { join } from "path";

interface SignOptions {
  unsignedTx: string;
  wallet?: string;
}

/**
 * Expand tilde (~) in file paths to the user's home directory
 */
function expandTilde(filePath: string): string {
  if (filePath.startsWith("~")) {
    return join(homedir(), filePath.slice(1));
  }
  return filePath;
}

function loadKeypairFromJson(filePath: string): Keypair {
  const expandedPath = expandTilde(filePath);

  if (!existsSync(expandedPath)) {
    throw new Error(`Wallet file not found: ${expandedPath}`);
  }

  try {
    const fileContent = readFileSync(expandedPath, "utf-8");
    const secretKey = JSON.parse(fileContent);

    if (!Array.isArray(secretKey) || secretKey.length !== 64) {
      throw new Error(
        "Invalid wallet format. Expected JSON array of 64 bytes (Solana CLI format)"
      );
    }

    return Keypair.fromSecretKey(Uint8Array.from(secretKey));
  } catch (error) {
    if (error instanceof SyntaxError) {
      throw new Error(`Invalid JSON in wallet file: ${expandedPath}`);
    }
    throw error;
  }
}

function getKeypair(options: SignOptions): Keypair {
  if (!options.wallet) {
    throw new Error(`
No wallet provided. The --wallet flag is required.

Usage:
  pnpm wallet-sign --unsigned-tx "BASE64_TX" --wallet ~/.config/solana/id.json
  pnpm wallet-sign --unsigned-tx "BASE64_TX" --wallet /path/to/wallet.json

To create a new wallet:
  solana-keygen new -o ~/.config/solana/id.json

SECURITY NOTE: Private keys cannot be passed via command line arguments
to prevent exposure in shell history and process listings.
`);
  }

  return loadKeypairFromJson(options.wallet);
}

async function signTransaction(options: SignOptions): Promise<void> {
  // Load keypair
  let keypair: Keypair;
  try {
    keypair = getKeypair(options);
  } catch (error) {
    if (error instanceof Error) {
      console.error(`Error: ${error.message}`);
    }
    process.exit(1);
  }

  // Decode the unsigned transaction
  let transaction: VersionedTransaction;
  try {
    const txBuffer = Buffer.from(options.unsignedTx, "base64");
    transaction = VersionedTransaction.deserialize(txBuffer);
  } catch (error) {
    console.error("Error: Failed to deserialize transaction");
    console.error("Ensure the transaction is a valid base64-encoded VersionedTransaction");
    process.exit(1);
  }

  // Sign the transaction
  try {
    transaction.sign([keypair]);
  } catch (error) {
    console.error("Error: Failed to sign transaction");
    if (error instanceof Error) {
      console.error(error.message);
    }
    process.exit(1);
  }

  // Serialize and output the signed transaction
  const signedTxBuffer = transaction.serialize();
  const signedTxBase64 = Buffer.from(signedTxBuffer).toString("base64");

  // Output to stdout for piping
  console.log(signedTxBase64);

  // Log signer info to stderr (so it doesn't interfere with piped output)
  console.error(`\nSigned by: ${keypair.publicKey.toBase58()}`);
}

// CLI setup
const program = new Command();

program
  .name("wallet-sign")
  .description(
    "Sign Solana transactions using a local wallet file.\n\n" +
      "SECURITY: Private keys must be stored in wallet files, not passed via\n" +
      "command line arguments (which appear in shell history and process listings)."
  )
  .requiredOption("-t, --unsigned-tx <base64>", "Base64-encoded unsigned transaction")
  .requiredOption(
    "-w, --wallet <path>",
    "Path to Solana CLI JSON wallet file (array of 64 bytes). Supports ~ for home directory."
  )
  .action(signTransaction);

program.parse();
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "esModuleInterop": true,
    "strict": true,
    "skipLibCheck": true,
    "outDir": "dist",
    "rootDir": ".",
    "declaration": true,
    "resolveJsonModule": true,
    "allowSyntheticDefaultImports": true
  },
  "include": ["scripts/**/*.ts"],
  "exclude": ["node_modules", "dist"]
}
```

