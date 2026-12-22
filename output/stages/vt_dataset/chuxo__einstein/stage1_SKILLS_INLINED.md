---
name: einstein
description: >
  Blockchain analytics and DeFi intelligence via Einstein's x402 micropayment services.
  Use when user wants on-chain market analysis, token research, whale tracking, smart money
  tracking, rug pull scanning, launchpad monitoring (Pump.fun, Zora, Virtuals), portfolio
  analysis, MEV detection, cross-chain arbitrage, or Polymarket data. Supports Base, Ethereum,
  BSC, Arbitrum, Polygon, Optimism, zkSync, Solana. Costs $0.25-$1.15 USDC per query via
  x402 protocol on Base.
metadata:
  author: project-einstein
  version: "1.1.0"
  disable-model-invocation: true
  clawdbot:
    emoji: "🧠"
    homepage: "https://emc2ai.io"
    requires:
      bins: ["node", "curl"]
      env: ["EINSTEIN_X402_PRIVATE_KEY"]
---

# Einstein — Blockchain Analytics via x402

Einstein provides 27 blockchain analytics services accessible via x402 micropayments (USDC on Base). Each query costs $0.25–$1.15 depending on complexity.

## Quick Start

```bash
# 1. Install dependencies (manual step — the setup wizard will NOT run npm for you)
cd packages/project-einstein/openclaw-skill/einstein && npm install

# 2. Set your private key via environment variable (recommended)
export EINSTEIN_X402_PRIVATE_KEY=0x_your_private_key_here

# 3. Or run the interactive setup wizard
node scripts/einstein-setup.mjs

# 4. List all services (free)
node scripts/einstein.mjs services

# 5. Run a query (will prompt for payment confirmation)
node scripts/einstein.mjs top-movers --chain base --limit 10
```

**Requirements:**
- Node.js 18+
- Dependencies installed via `npm install` (not auto-installed)
- A **dedicated** wallet private key with USDC on Base network (do NOT use your main wallet)
- Set `EINSTEIN_X402_PRIVATE_KEY` environment variable (preferred) or run setup with `--save-config`

## Service Categories

| Tier | Price (Raw) | Price (+AI) | Services |
|------|-------------|-------------|----------|
| Basic | $0.25 | $0.40 | Latest tokens, token chart |
| Standard | $0.40 | $0.55 | Top movers, top tokens, OHLCV, Virtuals, wallet holdings, holder concentration |
| Platform | $0.60 | $0.75 | Zora launches/volume, Pump.fun launches/volume/graduation, BSC alpha, liquidity shifts |
| Advanced | $0.85 | $1.00 | Whale intel, smart money, top traders, DEX capital, token sniping, Polymarket events |
| Comprehensive | $1.00 | $1.15 | Investment report, NFT analytics, MEV detection, arbitrage scanner, rug pull scanner, Polymarket compare |

**Raw** = structured data only. **+AI** = includes AI-generated analysis and insights (default).

## Free Services

These commands are free and do not require x402 payment or a wallet key.

### Epstein Files Search

Search 44,886+ DOJ-released Jeffrey Epstein documents (Jan 2026 release) via the DugganUSA public index.

```bash
# Search by name
node scripts/einstein.mjs epstein-search --query "Ghislaine Maxwell" --limit 10

# Search by topic
node scripts/einstein.mjs epstein-search --query "flight logs" --limit 20

# Search by location
node scripts/einstein.mjs epstein-search --query "Little St James"
```

| Flag | Description | Default |
|------|-------------|---------|
| `--query <terms>` | Search query (required) | — |
| `--limit <N>` | Number of results (1-500) | `10` |

## Usage Examples

### Market Analysis

```bash
# Top movers on Base in the last 24 hours
node scripts/einstein.mjs top-movers --chain base --timeperiod 1d --limit 10

# Top tokens by market cap on Ethereum
node scripts/einstein.mjs top-tokens --chain ethereum --limit 20

# Latest deployed tokens with liquidity
node scripts/einstein.mjs latest-tokens --chain base --limit 15
```

### Whale & Smart Money Intelligence

```bash
# Track whale accumulation on Ethereum
node scripts/einstein.mjs whale-intel --chain ethereum --limit 10 --timeperiod 7d

# Smart money leaderboard on Base
node scripts/einstein.mjs smart-money --chain base --limit 20 --timeperiod 7d

# Capital-intensive DEX traders
node scripts/einstein.mjs dex-capital --chain base --limit 10 --timeperiod 3d
```

### Security & Risk Analysis

```bash
# Scan a token for rug pull risk
node scripts/einstein.mjs rug-scan --chain ethereum --token 0x1234...abcd

# Detect MEV/sandwich attacks
node scripts/einstein.mjs mev-detect --chain ethereum --limit 10 --timeperiod 1d

# Identify early snipers on a token
node scripts/einstein.mjs token-snipe --chain base --token 0x1234...abcd --limit 20
```

### Launchpad Monitoring

```bash
# Latest Pump.fun launches on Solana
node scripts/einstein.mjs pump-launches --limit 15 --timeperiod 1d

# Pump.fun tokens about to graduate
node scripts/einstein.mjs pump-grads --limit 10

# Zora launches on Base
node scripts/einstein.mjs zora-launches --limit 10 --timeperiod 3d

# Virtuals Protocol agent tokens
node scripts/einstein.mjs virtuals --limit 10 --timeperiod 7d
```

### Portfolio & Token Analysis

```bash
# Check wallet holdings
node scripts/einstein.mjs wallet --chain ethereum --wallet 0xd8dA...

# Token holder concentration
node scripts/einstein.mjs holders --chain base --token 0x1234... --limit 50

# Token price chart
node scripts/einstein.mjs chart --chain base --token 0x1234... --timeperiod 7d

# OHLCV data for technical analysis
node scripts/einstein.mjs ohlcv --chain base --token 0x1234... --timeperiod 30d
```

### Advanced Reports

```bash
# Multi-chain investment report
node scripts/einstein.mjs investment-report --chains base,ethereum,bsc --limit 10 --timeperiod 7d

# Cross-chain arbitrage opportunities
node scripts/einstein.mjs arbitrage --chain ethereum --limit 10 --timeperiod 1d

# NFT collection analytics
node scripts/einstein.mjs nft-analytics --chain ethereum --limit 10 --timeperiod 7d
```

### Prediction Markets

```bash
# Polymarket events (Polygon)
node scripts/einstein.mjs polymarket --limit 10 --timeperiod 7d

# Compare Polymarket API vs chain data
node scripts/einstein.mjs polymarket-compare --limit 10
```

## How Payment Works

Einstein uses the **x402 protocol** — an HTTP-native micropayment standard. Payment is automatic:

1. Your request hits Einstein's endpoint
2. Server responds with HTTP 402 + payment challenge
3. The skill signs a USDC TransferWithAuthorization (EIP-3009) using your private key
4. Request is re-sent with the payment signature
5. Coinbase CDP facilitator settles the USDC transfer on Base
6. You receive the analytics data

**No accounts, no API keys, no subscriptions.** Just USDC on Base and a private key.

## Options Reference

### `einstein.mjs` (query CLI)

| Flag | Description | Default |
|------|-------------|---------|
| `--chain <chain>` | Blockchain network | `base` |
| `--limit <N>` | Number of results (1-500) | `10` |
| `--timeperiod <period>` | Time window: 1d, 3d, 7d, 30d | `7d` |
| `--token <address>` | Token contract address | — |
| `--wallet <address>` | Wallet address | — |
| `--chains <c1,c2>` | Comma-separated chains | — |
| `--raw` | Data-only response (cheaper) | `false` |
| `--yes` / `-y` | Skip payment confirmation prompt | `false` |

To skip the confirmation prompt globally, set `EINSTEIN_AUTO_CONFIRM=true` or add `"autoConfirm": true` to config.json.

### `einstein-setup.mjs` (setup wizard)

| Flag | Description | Default |
|------|-------------|---------|
| `--key <privateKey>` | Private key (skips interactive prompt) | — |
| `--url <baseUrl>` | Base URL for Einstein API | `https://emc2ai.io` |
| `--chain <chain>` | Default blockchain network | `base` |
| `--save-config` | Write config.json to disk (otherwise prints env var exports) | `false` |

**Supported chains:** base, ethereum, bsc, solana, arbitrum, polygon, optimism, zksync

## Security Best Practices

**Use a dedicated wallet.** Create a separate wallet funded with a small amount of USDC for this skill. Do NOT use your primary wallet or any wallet holding significant funds.

**Prefer environment variables over config.json.** Environment variables (`EINSTEIN_X402_PRIVATE_KEY`) are not persisted to disk and are harder to accidentally commit to git. If you must use config.json (`--save-config`), restrict file permissions:

```bash
chmod 600 config.json
```

**What gets signed.** Each paid query signs an EIP-3009 `TransferWithAuthorization` message that authorizes a USDC transfer of the exact query price (shown before confirmation) from your wallet to the Einstein service address. The signature is single-use (unique nonce) and time-limited. No blanket approvals are granted.

**Payment confirmation.** By default, the CLI prompts before every paid query showing the exact cost. To skip the prompt for scripted/automated use, pass `--yes` / `-y` per-command or set `EINSTEIN_AUTO_CONFIRM=true` globally.

**No auto-installed packages.** The setup wizard does NOT run `npm install` automatically. You must install dependencies yourself so you can audit what is being installed.

**No home directory scanning.** Configuration is loaded only from environment variables and the skill-local `config.json`. No paths outside the skill directory are read.

## Troubleshooting

**"No private key configured"**
Set `EINSTEIN_X402_PRIVATE_KEY` environment variable or run `node scripts/einstein-setup.mjs --save-config`.

**"Payment rejected" / "Insufficient balance"**
Your wallet needs USDC on Base. Bridge via https://bridge.base.org. Use a dedicated wallet with a small balance.

**"Cannot reach emc2ai.io"**
Check internet connection. The service may have temporary downtime.

**"Unknown service"**
Run `node scripts/einstein.mjs services` to see all available commands.

**"Dependencies not installed"**
Run `npm install` in the skill directory: `cd packages/project-einstein/openclaw-skill/einstein && npm install`

## References

- `references/services-catalog.md` — Full service catalog with parameters
- `references/payment-guide.md` — Detailed x402 payment protocol guide
- `references/examples.md` — Extended usage examples by category

## [Additional Markdown]

### references/examples.md

# Einstein x402 — Usage Examples

Detailed examples organized by use case. All examples assume the skill is set up with a funded wallet.

## Market Analysis

### "What are the top movers on Base today?"

```bash
node scripts/einstein.mjs top-movers --chain base --timeperiod 1d --limit 10
```

Cost: $0.55 USDC (analyzed) or $0.40 (raw with `--raw`)

### "Show me the top tokens on Ethereum by market cap"

```bash
node scripts/einstein.mjs top-tokens --chain ethereum --limit 20
```

### "What tokens were just deployed on Base?"

```bash
node scripts/einstein.mjs latest-tokens --chain base --limit 15
```

### "Check the biggest volume movers on Solana this week"

```bash
node scripts/einstein.mjs top-movers --chain solana --timeperiod 7d --limit 10
```

---

## Whale & Smart Money Tracking

### "Track whale accumulation on Ethereum"

```bash
node scripts/einstein.mjs whale-intel --chain ethereum --limit 10 --timeperiod 7d
```

Cost: $1.00 USDC (analyzed) or $0.85 (raw)

### "Show me the smart money leaderboard on Base"

```bash
node scripts/einstein.mjs smart-money --chain base --limit 20 --timeperiod 7d
```

### "Who are the biggest DEX traders on Arbitrum?"

```bash
node scripts/einstein.mjs dex-capital --chain arbitrum --limit 10 --timeperiod 3d
```

### "Find top meme traders on BSC"

```bash
node scripts/einstein.mjs top-traders --chain bsc --limit 15 --timeperiod 7d
```

---

## Token Security & Risk

### "Is this token a rug pull?"

```bash
node scripts/einstein.mjs rug-scan --chain ethereum --token 0x1234567890abcdef1234567890abcdef12345678
```

Cost: $1.15 USDC (analyzed) or $1.00 (raw)

Returns: Holder concentration, liquidity locks, deployer history, risk score.

### "Check for MEV attacks on Ethereum"

```bash
node scripts/einstein.mjs mev-detect --chain ethereum --limit 10 --timeperiod 1d
```

### "Who sniped this token at launch?"

```bash
node scripts/einstein.mjs token-snipe --chain base --token 0xabcdef... --limit 20
```

### "Check holder concentration for a token"

```bash
node scripts/einstein.mjs holders --chain base --token 0xabcdef... --limit 50
```

---

## Launchpad Monitoring

### "What's launching on Pump.fun?"

```bash
node scripts/einstein.mjs pump-launches --limit 15 --timeperiod 1d
```

Cost: $0.75 USDC (analyzed) or $0.60 (raw)

### "Which Pump.fun tokens are about to graduate to Raydium?"

```bash
node scripts/einstein.mjs pump-grads --limit 10
```

### "Show me Pump.fun tokens with the most volume"

```bash
node scripts/einstein.mjs pump-volume --limit 10 --timeperiod 1d
```

### "What's new on Zora Launchpad?"

```bash
node scripts/einstein.mjs zora-launches --limit 10 --timeperiod 3d
```

### "Top Zora tokens by volume"

```bash
node scripts/einstein.mjs zora-volume --limit 10 --timeperiod 7d
```

### "Show me Virtuals Protocol agent tokens"

```bash
node scripts/einstein.mjs virtuals --limit 10 --timeperiod 7d
```

---

## Portfolio & Wallet Analysis

### "What does this wallet hold?"

```bash
node scripts/einstein.mjs wallet --chain ethereum --wallet 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045
```

Cost: $0.55 USDC (analyzed) or $0.40 (raw)

### "Show me OHLCV data for a token"

```bash
node scripts/einstein.mjs ohlcv --chain base --token 0xabcdef... --timeperiod 30d
```

### "Get price chart for a token"

```bash
node scripts/einstein.mjs chart --chain base --token 0xabcdef... --timeperiod 7d
```

---

## DeFi Intelligence

### "Find arbitrage opportunities"

```bash
node scripts/einstein.mjs arbitrage --chain ethereum --limit 10 --timeperiod 1d
```

Cost: $1.15 USDC (analyzed) or $1.00 (raw)

### "Check liquidity movements"

```bash
node scripts/einstein.mjs liquidity --chain ethereum --limit 10 --timeperiod 3d
```

### "BSC alpha signals"

```bash
node scripts/einstein.mjs alpha --chain bsc --limit 10 --timeperiod 1d
```

---

## Investment Reports

### "Give me a multi-chain investment overview"

```bash
node scripts/einstein.mjs investment-report --chains base,ethereum,bsc --limit 10 --timeperiod 7d
```

Cost: $1.15 USDC (analyzed) or $1.00 (raw)

This is the most comprehensive endpoint — combines bonding curve analysis, liquidity metrics, whale intel, and market signals across multiple chains.

---

## NFT Analytics

### "Analyze NFT collections on Ethereum"

```bash
node scripts/einstein.mjs nft-analytics --chain ethereum --limit 10 --timeperiod 7d
```

Cost: $1.15 USDC (analyzed) or $1.00 (raw)

Returns: Mint activity, whale collectors, floor prices, wash trading detection.

---

## Prediction Markets

### "What's happening on Polymarket?"

```bash
node scripts/einstein.mjs polymarket --limit 10 --timeperiod 7d
```

Cost: $1.00 USDC (analyzed) or $0.85 (raw)

### "Compare Polymarket API vs on-chain data"

```bash
node scripts/einstein.mjs polymarket-compare --limit 10
```

Cost: $1.15 USDC (analyzed) or $1.00 (raw)

Useful for detecting latency between API prices and actual blockchain settlements.

---

## Getting Data-Only (Raw) Responses

Add `--raw` to any command to skip AI analysis and save $0.15:

```bash
# Analyzed (default): $0.55
node scripts/einstein.mjs top-movers --chain base --limit 10

# Raw data only: $0.40
node scripts/einstein.mjs top-movers --chain base --limit 10 --raw
```

Raw responses return structured JSON without the `analysis` field. Useful when your agent will process the data with its own logic.

---

## Batch Queries

Run multiple queries sequentially:

```bash
# Morning market scan
node scripts/einstein.mjs top-movers --chain base --timeperiod 1d --limit 10 && \
node scripts/einstein.mjs whale-intel --chain base --timeperiod 1d --limit 5 && \
node scripts/einstein.mjs pump-grads --limit 5
```

Total cost: ~$0.55 + $1.00 + $0.75 = $2.30 USDC

---

## Output Handling

All data goes to **stdout** as JSON. Diagnostic messages go to **stderr**.

```bash
# Save to file
node scripts/einstein.mjs top-movers --chain base > movers.json 2>/dev/null

# Pipe to jq
node scripts/einstein.mjs top-movers --chain base 2>/dev/null | jq '.tokens[0]'

# Parse in another script
MOVERS=$(node scripts/einstein.mjs top-movers --chain base --raw 2>/dev/null)
echo "$MOVERS" | jq -r '.tokens[].symbol'
```

### references/payment-guide.md

# Einstein x402 Payment Guide

How x402 micropayments work for Einstein analytics services.

## What is x402?

x402 is an HTTP-native payment protocol that uses the HTTP 402 ("Payment Required") status code. It enables machine-to-machine micropayments without accounts, API keys, or subscriptions.

**Think of it as:** HTTP authentication, but with money instead of credentials.

## How It Works

### The 3-Step Flow

```
1. REQUEST → Server responds 402 + payment challenge
2. SIGN    → Client signs USDC transfer authorization
3. PAY+GET → Client re-sends request with payment → gets data
```

### Step 1: Fetch Payment Challenge

When you hit an Einstein endpoint without payment:

```http
POST /x402/bitquery/topvolume HTTP/1.1
Content-Type: application/json

{"chain": "base", "limit": 10, "timeperiod": "7d"}
```

Server responds:

```http
HTTP/1.1 402 Payment Required
PAYMENT-REQUIRED: <base64-encoded challenge>
```

The decoded challenge contains:

```json
{
  "x402Version": 1,
  "accepts": [{
    "scheme": "exact",
    "network": "eip155:8453",
    "asset": "USDC",
    "payTo": "0x<einstein-wallet>",
    "amount": "0.55",
    "decimals": 6,
    "verifyingContract": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
    "extra": {
      "name": "USD Coin",
      "version": "2"
    },
    "maxTimeoutSeconds": 300
  }]
}
```

### Step 2: Sign Payment

The client signs an EIP-712 `TransferWithAuthorization` (EIP-3009) message:

```
Domain:
  name: "USD Coin"
  version: "2"
  chainId: 8453
  verifyingContract: 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913

Message (TransferWithAuthorization):
  from: <your wallet address>
  to: <einstein wallet address>
  value: 550000 (0.55 USDC × 10^6)
  validAfter: <now - 60 seconds>
  validBefore: <now + timeout>
  nonce: <random 32 bytes>
```

This signature authorizes USDC to transfer **without a separate approval transaction**. The USDC contract on Base natively supports EIP-3009, so the transfer is gasless for the payer.

### Step 3: Execute with Payment

The signed payload is base64-encoded and sent as a header:

```http
POST /x402/bitquery/topvolume HTTP/1.1
Content-Type: application/json
X-PAYMENT: <base64-encoded payment payload>

{"chain": "base", "limit": 10, "timeperiod": "7d"}
```

> **Note:** This skill uses the `X-PAYMENT` header (V1) which reliably passes through CDN/proxy infrastructure. The V2 `PAYMENT-SIGNATURE` header is also supported by the server but may be stripped by some reverse proxies.

Server verifies the signature via the Coinbase CDP facilitator, settles the USDC transfer, and returns the data:

```http
HTTP/1.1 200 OK
PAYMENT-RESPONSE: <base64-encoded receipt>

{...analytics data...}
```

## Cost Structure

| Tier | Raw Data | With AI Analysis |
|------|----------|------------------|
| Basic | $0.25 | $0.40 |
| Standard | $0.40 | $0.55 |
| Platform | $0.60 | $0.75 |
| Advanced | $0.85 | $1.00 |
| Comprehensive | $1.00 | $1.15 |

**AI analysis premium:** +$0.15 per query. Includes AI-generated insights, risk assessments, and actionable recommendations alongside the raw data.

## Funding Your Wallet

### Get USDC on Base

1. **Bridge from Ethereum:** https://bridge.base.org
2. **Buy directly:** Use Coinbase, then send USDC to Base
3. **DEX swap:** Swap ETH for USDC on Base via Uniswap or Aerodrome

### How Much to Fund

- Light usage (5-10 queries/day): $5-10 USDC
- Moderate usage (20-50 queries/day): $20-50 USDC
- Heavy usage (100+ queries/day): $50-100 USDC

### Check Balance

```bash
# Via the setup script
node scripts/einstein-setup.mjs

# Or directly via cast (if installed)
cast call 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 \
  "balanceOf(address)(uint256)" <your-wallet-address> \
  --rpc-url https://mainnet.base.org
```

## Security Considerations

### Private Key Safety

- **Never share your private key**
- Use a **dedicated wallet** with only the USDC needed for queries
- The skill stores the key in `config.json` — ensure this file is gitignored
- Alternatively, use the `EINSTEIN_X402_PRIVATE_KEY` environment variable

### What the Signature Authorizes

Each EIP-3009 signature authorizes a **single, exact transfer**:
- Fixed amount (e.g., exactly $0.55 USDC)
- Fixed recipient (Einstein's wallet)
- Time-bounded (expires after the timeout period)
- Single-use nonce (cannot be replayed)

The signature **cannot** be used to:
- Transfer more than the stated amount
- Transfer to a different address
- Execute multiple times
- Approve unlimited spending

### Facilitator

Payment verification and settlement is handled by the **Coinbase CDP facilitator** (`https://api.cdp.coinbase.com/platform/v2/x402`). This is Coinbase's official x402 infrastructure.

## Payment Headers Reference

| Header | Direction | Protocol | Purpose |
|--------|-----------|----------|---------|
| `PAYMENT-REQUIRED` | Response (402) | v2 | Payment challenge |
| `PAYMENT-SIGNATURE` | Request | v2 | Signed payment |
| `PAYMENT-RESPONSE` | Response (200) | v2 | Payment receipt |
| `X-PAYMENT` | Request | v1 (legacy) | Signed payment |
| `X-PAYMENT-RESPONSE` | Response (200) | v1 (legacy) | Payment receipt |

The Einstein skill sends the `X-PAYMENT` header (V1) for reliable delivery through CDN/proxy layers.

## Network Details

| Property | Value |
|----------|-------|
| Payment Network | Base (chain ID 8453) |
| Network ID (CAIP-2) | `eip155:8453` |
| Token | USDC |
| Token Address | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` |
| Token Decimals | 6 |
| EIP-712 Domain Name | `USD Coin` |
| EIP-712 Domain Version | `2` |
| Facilitator | `https://api.cdp.coinbase.com/platform/v2/x402` |
| Signature Scheme | EIP-3009 TransferWithAuthorization |

## Troubleshooting

### "Payment rejected"
- Check USDC balance on Base
- Ensure private key is correct (64 hex chars + 0x prefix = 66 chars)
- The payment challenge may have expired — retry the request

### "Facilitator error"
- Coinbase CDP facilitator may be temporarily down
- Retry after a few seconds

### "Signature verification failed"
- The private key may not match the wallet with USDC
- Check that you're on Base mainnet, not testnet

### "Nonce already used"
- Retry the request — a new nonce will be generated automatically

### references/services-catalog.md

# Einstein x402 Services Catalog

Complete reference for all 27 Bitquery analytics endpoints available via x402 micropayments.

## Pricing Structure

Every endpoint has two variants:
- **Default (analyzed):** Includes AI-generated insights and analysis
- **Raw (`/raw` suffix):** Structured data only, saves $0.15 per query

**Payment:** USDC on Base network (chain ID 8453) via EIP-3009 TransferWithAuthorization.

---

## Tier 1: Basic Queries

### Latest Tokens
- **Command:** `latest-tokens`
- **Endpoint:** `/x402/bitquery/latest-pairs`
- **Price:** $0.25 raw / $0.40 analyzed
- **Parameters:** `chain` (required), `limit` (required)
- **Chains:** base, ethereum, bsc, arbitrum, polygon, optimism
- **Default chain:** base
- **Description:** Latest deployed tokens on-chain with liquidity pool data. Shows new token launches with initial liquidity and trading activity.

### Token Chart
- **Command:** `chart`
- **Endpoint:** `/x402/bitquery/tokenchart`
- **Price:** $0.25 raw / $0.40 analyzed
- **Parameters:** `chain` (required), `tokenAddress` (required), `timeperiod` (required)
- **Chains:** base, ethereum, bsc, arbitrum, polygon, optimism, zksync
- **Default chain:** base
- **Description:** Token price history and chart data for technical analysis. Returns time-series price points.

---

## Tier 2: Standard Analysis

### OHLCV
- **Command:** `ohlcv`
- **Endpoint:** `/x402/bitquery/ohlcv`
- **Price:** $0.40 raw / $0.55 analyzed
- **Parameters:** `chain` (required), `tokenAddress` (required), `timeperiod` (required)
- **Chains:** base, ethereum, bsc, arbitrum, polygon, optimism
- **Default chain:** base
- **Description:** Open, High, Low, Close, Volume candlestick data for advanced technical analysis. Returns full OHLC bars with volume metrics.

### Top Tokens
- **Command:** `top-tokens`
- **Endpoint:** `/x402/bitquery/top-tokens`
- **Price:** $0.40 raw / $0.55 analyzed
- **Parameters:** `chain` (required), `limit` (required)
- **Chains:** base, ethereum, bsc, arbitrum, polygon, optimism, zksync
- **Default chain:** base
- **Description:** Top tokens ranked by market cap with price, volume, and supply metrics.

### Top Movers
- **Command:** `top-movers`
- **Endpoint:** `/x402/bitquery/topvolume`
- **Price:** $0.40 raw / $0.55 analyzed
- **Parameters:** `chain` (required), `limit` (required), `timeperiod` (required)
- **Chains:** base, ethereum, bsc, arbitrum, polygon, optimism, zksync, solana
- **Default chain:** base
- **Description:** Top gainers/losers analysis with volume, price change percentage, and market insights.

### Virtuals Protocol
- **Command:** `virtuals`
- **Endpoint:** `/x402/bitquery/virtual-pools`
- **Price:** $0.40 raw / $0.55 analyzed
- **Parameters:** `limit` (required), `timeperiod` (required)
- **Chains:** base (only)
- **Default chain:** base
- **Description:** Virtuals Protocol agent tokens and bonding curves on Base.

### Wallet Holdings
- **Command:** `wallet`
- **Endpoint:** `/x402/bitquery/wallet-holdings`
- **Price:** $0.40 raw / $0.55 analyzed
- **Parameters:** `chain` (required), `walletAddress` (required)
- **Chains:** ethereum, base, bsc, arbitrum, polygon
- **Default chain:** ethereum
- **Description:** Complete wallet portfolio breakdown showing all token holdings and USD values.

### Holder Concentration
- **Command:** `holders`
- **Endpoint:** `/x402/bitquery/holderconcentration`
- **Price:** $0.40 raw / $0.55 analyzed
- **Parameters:** `chain` (required), `tokenAddress` (required), `limit` (required)
- **Chains:** ethereum, base, bsc, arbitrum, polygon
- **Default chain:** base
- **Description:** Token holder distribution analysis with concentration risk metrics.

---

## Tier 3: Platform Monitoring

### Zora Launches
- **Command:** `zora-launches`
- **Endpoint:** `/x402/bitquery/zora-launches`
- **Price:** $0.60 raw / $0.75 analyzed
- **Parameters:** `limit` (required), `timeperiod` (required)
- **Chains:** base (only)
- **Default chain:** base
- **Description:** Latest Zora Launchpad token deployments with deployer intel.

### Zora Volume
- **Command:** `zora-volume`
- **Endpoint:** `/x402/bitquery/zora-volume`
- **Price:** $0.60 raw / $0.75 analyzed
- **Parameters:** `limit` (required), `timeperiod` (required)
- **Chains:** base (only)
- **Default chain:** base
- **Description:** Top Zora Launchpad tokens by trading volume.

### Pump.fun Launches
- **Command:** `pump-launches`
- **Endpoint:** `/x402/bitquery/pumpfun-launches`
- **Price:** $0.60 raw / $0.75 analyzed
- **Parameters:** `limit` (required), `timeperiod` (required)
- **Chains:** solana (only)
- **Default chain:** solana
- **Description:** Fresh Pump.fun token launches with bonding curve progress.

### Pump.fun Volume
- **Command:** `pump-volume`
- **Endpoint:** `/x402/bitquery/pumpfun-volume`
- **Price:** $0.60 raw / $0.75 analyzed
- **Parameters:** `limit` (required), `timeperiod` (required)
- **Chains:** solana (only)
- **Default chain:** solana
- **Description:** Top Pump.fun tokens by volume with buyer/seller flow.

### Pump.fun Graduation
- **Command:** `pump-grads`
- **Endpoint:** `/x402/bitquery/pumpfun-graduation`
- **Price:** $0.60 raw / $0.75 analyzed
- **Parameters:** `limit` (required)
- **Chains:** solana (only)
- **Default chain:** solana
- **Description:** Pump.fun tokens approaching Raydium graduation threshold.

### BSC Alpha
- **Command:** `alpha`
- **Endpoint:** `/x402/bitquery/bscalpha`
- **Price:** $0.60 raw / $0.75 analyzed
- **Parameters:** `chain` (required), `limit` (required), `timeperiod` (required)
- **Chains:** bsc (only)
- **Default chain:** bsc
- **Description:** Aggregated alpha signals for early opportunities on BSC.

### Liquidity Shifts
- **Command:** `liquidity`
- **Endpoint:** `/x402/bitquery/liquidityshifts`
- **Price:** $0.60 raw / $0.75 analyzed
- **Parameters:** `chain` (required), `limit` (required), `timeperiod` (required)
- **Chains:** ethereum, base, bsc, arbitrum, polygon, optimism, zksync
- **Default chain:** ethereum
- **Description:** High-velocity DEX liquidity changes detecting significant market moves.

---

## Tier 4: Advanced Intelligence

### Whale Intel
- **Command:** `whale-intel`
- **Endpoint:** `/x402/bitquery/whaleintel`
- **Price:** $0.85 raw / $1.00 analyzed
- **Parameters:** `chain` (required), `limit` (required), `timeperiod` (required)
- **Chains:** ethereum, base, bsc, arbitrum, polygon
- **Default chain:** base
- **Description:** Token-centric whale accumulation view with net capital flows and top holders.

### Top Traders
- **Command:** `top-traders`
- **Endpoint:** `/x402/bitquery/toptraders`
- **Price:** $0.85 raw / $1.00 analyzed
- **Parameters:** `chain` (required), `limit` (required), `timeperiod` (required)
- **Chains:** bsc (only)
- **Default chain:** bsc
- **Description:** Top meme/bonding-curve traders on Four.meme platform.

### DEX Capital
- **Command:** `dex-capital`
- **Endpoint:** `/x402/bitquery/dexcapital`
- **Price:** $0.85 raw / $1.00 analyzed
- **Parameters:** `chain` (required), `limit` (required), `timeperiod` (required)
- **Chains:** bsc, base, ethereum, arbitrum, polygon, optimism, zksync
- **Default chain:** base
- **Description:** Capital-intensive traders across DEXes showing big money flows.

### Smart Money
- **Command:** `smart-money`
- **Endpoint:** `/x402/bitquery/smartmoney`
- **Price:** $0.85 raw / $1.00 analyzed
- **Parameters:** `chain` (required), `limit` (required), `timeperiod` (required)
- **Chains:** ethereum, base, bsc, arbitrum, polygon
- **Default chain:** base
- **Description:** Leaderboard of top trader wallets with buy/sell flow analysis and accumulation patterns.

### Token Sniping
- **Command:** `token-snipe`
- **Endpoint:** `/x402/bitquery/tokensniping`
- **Price:** $0.85 raw / $1.00 analyzed
- **Parameters:** `chain` (required), `tokenAddress` (required), `limit` (required)
- **Chains:** ethereum, base, bsc, arbitrum, polygon
- **Default chain:** base
- **Description:** Early token buyers analysis with bot detection and sniper identification.

### Polymarket Events
- **Command:** `polymarket`
- **Endpoint:** `/x402/bitquery/polymarket-events`
- **Price:** $0.85 raw / $1.00 analyzed
- **Parameters:** `limit` (required), `timeperiod` (required)
- **Chains:** polygon (only)
- **Default chain:** polygon
- **Description:** Real-time Polymarket contract events and position changes.

---

## Tier 5: Comprehensive Reports

### Polymarket Chain Compare
- **Command:** `polymarket-compare`
- **Endpoint:** `/x402/bitquery/polymarket-chain-compare`
- **Price:** $1.00 raw / $1.15 analyzed
- **Parameters:** `limit` (required)
- **Chains:** polygon (only)
- **Default chain:** polygon
- **Description:** Compare Polymarket API vs Polygon blockchain events for latency arbitrage, whale signals, settlement predictions.

### Investment Report
- **Command:** `investment-report`
- **Endpoint:** `/x402/bitquery/investment-report`
- **Price:** $1.00 raw / $1.15 analyzed
- **Parameters:** `chains` (required, comma-separated), `limit` (required), `timeperiod` (required)
- **Chains:** base, ethereum, bsc, solana, arbitrum, polygon, optimism, zksync
- **Default chain:** base
- **Description:** Multi-chain investment report with bonding curves, liquidity, and whale intel.

### NFT Analytics
- **Command:** `nft-analytics`
- **Endpoint:** `/x402/bitquery/nftanalytics`
- **Price:** $1.00 raw / $1.15 analyzed
- **Parameters:** `chain` (required), `limit` (required), `timeperiod` (required)
- **Chains:** ethereum, base, bsc, arbitrum, polygon, optimism
- **Default chain:** ethereum
- **Description:** NFT collection analysis: mints, whales, floor prices, wash trading detection.

### MEV Detection
- **Command:** `mev-detect`
- **Endpoint:** `/x402/bitquery/mevdetection`
- **Price:** $1.00 raw / $1.15 analyzed
- **Parameters:** `chain` (required), `limit` (required), `timeperiod` (required)
- **Chains:** ethereum, base, bsc, arbitrum, polygon
- **Default chain:** ethereum
- **Description:** Detect MEV activity: sandwich attacks, front-running, toxic flow analysis.

### Arbitrage Scanner
- **Command:** `arbitrage`
- **Endpoint:** `/x402/bitquery/arbitragescanner`
- **Price:** $1.00 raw / $1.15 analyzed
- **Parameters:** `chain` (required), `limit` (required), `timeperiod` (required)
- **Chains:** ethereum, base, bsc, arbitrum, polygon, optimism
- **Default chain:** ethereum
- **Description:** Cross-chain price discrepancies and profitable arbitrage routes.

### Rug Pull Scanner
- **Command:** `rug-scan`
- **Endpoint:** `/x402/bitquery/rug-pull-scanner`
- **Price:** $1.00 raw / $1.15 analyzed
- **Parameters:** `chain` (required), `tokenAddress` (required)
- **Chains:** ethereum, base, bsc, arbitrum, polygon
- **Default chain:** base
- **Description:** Token security analysis: holder concentration, liquidity locks, risk scoring.

---

## Parameter Reference

| Parameter | Type | Constraints | Description |
|-----------|------|-------------|-------------|
| `chain` | string | See supported chains per endpoint | Blockchain network to query |
| `chains` | string[] | Comma-separated | Multiple chains (investment-report only) |
| `limit` | integer | 1-500 | Number of results to return |
| `timeperiod` | string | 1d, 3d, 7d, 30d (max) | Time window for data |
| `tokenAddress` | string | 0x-prefixed hex (EVM) | Token contract address |
| `walletAddress` | string | 0x-prefixed hex (EVM) | Wallet address |

**Time period note:** Periods longer than 30d (e.g., 3m, 1y) are automatically clamped to 30d by the server.

## Response Format

All endpoints return JSON. The analyzed variant includes an `analysis` field with AI-generated insights. The raw variant returns only the structured data fields.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chuxo",
  "slug": "einstein",
  "displayName": "Einstein x402 Blockchain Analytics",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770844090451,
    "commit": "https://github.com/openclaw/skills/commit/ab03442fed14b3c6d4b8b2a951481fd1cd0a254d"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770120856216,
      "commit": "https://github.com/clawdbot/skills/commit/57f0f4d096418a34f39d94abc5e15c762e9a42c8"
    }
  ]
}
```

### package.json

```json
{
  "name": "einstein-x402-skill",
  "version": "1.0.0",
  "type": "module",
  "private": true,
  "description": "OpenClaw skill for Einstein x402 blockchain analytics services",
  "dependencies": {
    "viem": "^2.0.0"
  }
}
```

### scripts/einstein-services.mjs

```
#!/usr/bin/env node

/**
 * Einstein x402 Skill — Service Discovery
 *
 * Fetches the live service catalog from Einstein's /x402/bitquery/supported endpoint.
 * This is a free endpoint (no payment required).
 *
 * Usage:
 *   node scripts/einstein-services.mjs [--json] [--category <category>]
 */

import { loadConfig } from './lib/x402-pay.mjs';

const SUPPORTED_ENDPOINT = '/x402/bitquery/supported';

// Fallback catalog if the live endpoint is unreachable
const FALLBACK_SERVICES = [
  { path: '/x402/bitquery/latest-pairs',       name: 'Latest Tokens',       raw: '0.25', tier: 'Basic',         chains: 'base, ethereum, bsc, arbitrum, polygon, optimism' },
  { path: '/x402/bitquery/tokenchart',          name: 'Token Chart',         raw: '0.25', tier: 'Basic',         chains: 'base, ethereum, bsc, arbitrum, polygon, optimism, zksync' },
  { path: '/x402/bitquery/ohlcv',               name: 'OHLCV',              raw: '0.40', tier: 'Standard',      chains: 'base, ethereum, bsc, arbitrum, polygon, optimism' },
  { path: '/x402/bitquery/top-tokens',          name: 'Top Tokens',         raw: '0.40', tier: 'Standard',      chains: 'base, ethereum, bsc, arbitrum, polygon, optimism, zksync' },
  { path: '/x402/bitquery/topvolume',           name: 'Top Movers',         raw: '0.40', tier: 'Standard',      chains: 'base, ethereum, bsc, arbitrum, polygon, optimism, zksync, solana' },
  { path: '/x402/bitquery/virtual-pools',       name: 'Virtuals Protocol',  raw: '0.40', tier: 'Standard',      chains: 'base' },
  { path: '/x402/bitquery/wallet-holdings',     name: 'Wallet Holdings',    raw: '0.40', tier: 'Standard',      chains: 'ethereum, base, bsc, arbitrum, polygon' },
  { path: '/x402/bitquery/holderconcentration', name: 'Holder Concentration', raw: '0.40', tier: 'Standard',   chains: 'ethereum, base, bsc, arbitrum, polygon' },
  { path: '/x402/bitquery/zora-launches',       name: 'Zora Launches',      raw: '0.60', tier: 'Platform',      chains: 'base' },
  { path: '/x402/bitquery/zora-volume',         name: 'Zora Volume',        raw: '0.60', tier: 'Platform',      chains: 'base' },
  { path: '/x402/bitquery/pumpfun-launches',    name: 'Pump.fun Launches',  raw: '0.60', tier: 'Platform',      chains: 'solana' },
  { path: '/x402/bitquery/pumpfun-volume',      name: 'Pump.fun Volume',    raw: '0.60', tier: 'Platform',      chains: 'solana' },
  { path: '/x402/bitquery/pumpfun-graduation',  name: 'Pump.fun Graduation', raw: '0.60', tier: 'Platform',    chains: 'solana' },
  { path: '/x402/bitquery/bscalpha',            name: 'BSC Alpha',          raw: '0.60', tier: 'Platform',      chains: 'bsc' },
  { path: '/x402/bitquery/liquidityshifts',     name: 'Liquidity Shifts',   raw: '0.60', tier: 'Platform',      chains: 'ethereum, base, bsc, arbitrum, polygon, optimism, zksync' },
  { path: '/x402/bitquery/whaleintel',          name: 'Whale Intel',        raw: '0.85', tier: 'Advanced',      chains: 'ethereum, base, bsc, arbitrum, polygon' },
  { path: '/x402/bitquery/toptraders',          name: 'Top Traders',        raw: '0.85', tier: 'Advanced',      chains: 'bsc' },
  { path: '/x402/bitquery/dexcapital',          name: 'DEX Capital',        raw: '0.85', tier: 'Advanced',      chains: 'bsc, base, ethereum, arbitrum, polygon, optimism, zksync' },
  { path: '/x402/bitquery/smartmoney',          name: 'Smart Money',        raw: '0.85', tier: 'Advanced',      chains: 'ethereum, base, bsc, arbitrum, polygon' },
  { path: '/x402/bitquery/tokensniping',        name: 'Token Sniping',      raw: '0.85', tier: 'Advanced',      chains: 'ethereum, base, bsc, arbitrum, polygon' },
  { path: '/x402/bitquery/polymarket-events',   name: 'Polymarket Events',  raw: '0.85', tier: 'Advanced',      chains: 'polygon' },
  { path: '/x402/bitquery/polymarket-chain-compare', name: 'Polymarket Compare', raw: '1.00', tier: 'Comprehensive', chains: 'polygon' },
  { path: '/x402/bitquery/investment-report',   name: 'Investment Report',  raw: '1.00', tier: 'Comprehensive', chains: 'base, ethereum, bsc, solana, arbitrum, polygon, optimism, zksync' },
  { path: '/x402/bitquery/nftanalytics',        name: 'NFT Analytics',      raw: '1.00', tier: 'Comprehensive', chains: 'ethereum, base, bsc, arbitrum, polygon, optimism' },
  { path: '/x402/bitquery/mevdetection',        name: 'MEV Detection',      raw: '1.00', tier: 'Comprehensive', chains: 'ethereum, base, bsc, arbitrum, polygon' },
  { path: '/x402/bitquery/arbitragescanner',    name: 'Arbitrage Scanner',  raw: '1.00', tier: 'Comprehensive', chains: 'ethereum, base, bsc, arbitrum, polygon, optimism' },
  { path: '/x402/bitquery/rug-pull-scanner',    name: 'Rug Pull Scanner',   raw: '1.00', tier: 'Comprehensive', chains: 'ethereum, base, bsc, arbitrum, polygon' },
];

function parseArgs(argv) {
  const args = {};
  let i = 2;
  while (i < argv.length) {
    const arg = argv[i];
    if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const next = argv[i + 1];
      if (next && !next.startsWith('--')) {
        args[key] = next;
        i += 2;
      } else {
        args[key] = true;
        i += 1;
      }
    } else {
      i += 1;
    }
  }
  return args;
}

async function fetchLiveCatalog(baseUrl) {
  try {
    const res = await fetch(`${baseUrl}${SUPPORTED_ENDPOINT}`, {
      method: 'GET',
      headers: { 'Accept': 'application/json' },
      signal: AbortSignal.timeout(10000),
    });
    if (res.ok) {
      return await res.json();
    }
  } catch {
    // Fall through to fallback
  }
  return null;
}

function formatTable(services) {
  const lines = [
    'Einstein x402 Blockchain Analytics Services',
    '============================================',
    '',
    `${services.length} services available — all paid via USDC on Base network`,
    '',
    'Service              | Raw    | +AI    | Tier           | Chains',
    '---------------------|--------|--------|----------------|-------',
  ];

  for (const svc of services) {
    const analyzed = (parseFloat(svc.raw) + 0.15).toFixed(2);
    const name = (svc.name || svc.path.split('/').pop()).padEnd(20);
    lines.push(
      `${name} | $${svc.raw.padStart(4)} | $${analyzed.padStart(4)} | ${(svc.tier || '').padEnd(14)} | ${svc.chains || ''}`
    );
  }

  lines.push('');
  lines.push('Raw = structured data only. +AI = includes AI-generated analysis (+$0.15).');
  lines.push('Default response includes AI analysis. Use --raw flag for data only.');
  lines.push('');
  lines.push('Payment: USDC on Base (EIP-3009 TransferWithAuthorization via x402 protocol)');
  lines.push('Provider: emc2ai.io | Facilitator: Coinbase CDP');
  return lines.join('\n');
}

async function main() {
  const args = parseArgs(process.argv);
  const config = loadConfig();

  process.stderr.write('Fetching service catalog from Einstein...\n');

  const liveData = await fetchLiveCatalog(config.baseUrl);
  let services;

  if (liveData && Array.isArray(liveData.services || liveData)) {
    services = liveData.services || liveData;
    process.stderr.write(`Fetched ${services.length} services from ${config.baseUrl}\n`);
  } else {
    services = FALLBACK_SERVICES;
    process.stderr.write('Using cached service catalog (live endpoint unreachable)\n');
  }

  // Filter by category if specified
  if (args.category) {
    services = services.filter(
      (s) => (s.category || s.tier || '').toLowerCase().includes(args.category.toLowerCase())
    );
  }

  // Output
  if (args.json) {
    console.log(JSON.stringify(services, null, 2));
  } else {
    console.log(formatTable(services));
  }
}

main();
```

### scripts/einstein-setup.mjs

```
#!/usr/bin/env node

/**
 * Einstein x402 Skill — First-Time Setup
 *
 * Guides through configuration:
 *   1. Check Node.js version (>=18 required)
 *   2. Check/install npm dependencies
 *   3. Configure private key
 *   4. Verify USDC balance on Base (optional)
 *   5. Write config.json
 *   6. Test connectivity to emc2ai.io
 *
 * Usage:
 *   node scripts/einstein-setup.mjs [--key <privateKey>] [--url <baseUrl>] [--chain <chain>] [--save-config]
 */

import { existsSync, writeFileSync, readFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createInterface } from 'node:readline';

const __dirname = dirname(fileURLToPath(import.meta.url));
const SKILL_ROOT = join(__dirname, '..');
const CONFIG_PATH = join(SKILL_ROOT, 'config.json');

const USDC_BASE_ADDRESS = '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913';
const BASE_RPC = 'https://mainnet.base.org';
const SUPPORTED_ENDPOINT = '/x402/bitquery/supported';

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

function parseArgs(argv) {
  const args = {};
  let i = 2;
  while (i < argv.length) {
    const arg = argv[i];
    if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const next = argv[i + 1];
      if (next && !next.startsWith('--')) {
        args[key] = next;
        i += 2;
      } else {
        args[key] = true;
        i += 1;
      }
    } else {
      i += 1;
    }
  }
  return args;
}

function prompt(question) {
  const rl = createInterface({ input: process.stdin, output: process.stderr });
  return new Promise((resolve) => {
    rl.question(question, (answer) => {
      rl.close();
      resolve(answer.trim());
    });
  });
}

function checkNodeVersion() {
  const version = process.versions.node;
  const major = parseInt(version.split('.')[0], 10);
  if (major < 18) {
    console.error(`Node.js ${version} detected. Version 18+ is required.`);
    console.error('Install: https://nodejs.org or use nvm: nvm install 18');
    return false;
  }
  console.error(`Node.js ${version} — OK`);
  return true;
}

async function checkDependencies() {
  try {
    await import('viem');
    console.error('Dependencies installed — OK');
    return true;
  } catch {
    console.error('Dependencies not installed.');
    console.error('');
    console.error('   Please install dependencies manually, then re-run setup:');
    console.error(`   cd ${SKILL_ROOT} && npm install`);
    console.error('');
    return false;
  }
}

async function getWalletAddress(privateKey) {
  // Derive address from private key using viem
  try {
    const { privateKeyToAccount } = await import('viem/accounts');
    const key = privateKey.startsWith('0x') ? privateKey : `0x${privateKey}`;
    const account = privateKeyToAccount(key);
    return account.address;
  } catch {
    return null;
  }
}

async function checkUsdcBalance(walletAddress) {
  try {
    // ERC-20 balanceOf(address) selector: 0x70a08231
    const data = `0x70a08231000000000000000000000000${walletAddress.slice(2).toLowerCase()}`;

    const res = await fetch(BASE_RPC, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        jsonrpc: '2.0',
        id: 1,
        method: 'eth_call',
        params: [{ to: USDC_BASE_ADDRESS, data }, 'latest'],
      }),
      signal: AbortSignal.timeout(10000),
    });

    const result = await res.json();
    if (result.result) {
      const balance = BigInt(result.result);
      const usdcBalance = Number(balance) / 1e6;
      return usdcBalance;
    }
  } catch {
    // Balance check is optional
  }
  return null;
}

async function testConnectivity(baseUrl) {
  try {
    const res = await fetch(`${baseUrl}${SUPPORTED_ENDPOINT}`, {
      method: 'GET',
      headers: { 'Accept': 'application/json' },
      signal: AbortSignal.timeout(10000),
    });
    return res.ok;
  } catch {
    return false;
  }
}

// ---------------------------------------------------------------------------
// Main
// ---------------------------------------------------------------------------

async function main() {
  const args = parseArgs(process.argv);

  console.error('');
  console.error('Einstein x402 Skill — Setup');
  console.error('===========================');
  console.error('');

  // Step 1: Check Node.js
  console.error('1. Checking Node.js version...');
  if (!checkNodeVersion()) {
    process.exit(1);
  }
  console.error('');

  // Step 2: Check dependencies
  console.error('2. Checking dependencies...');
  const depsOk = await checkDependencies();
  if (!depsOk) {
    process.exit(1);
  }
  console.error('');

  // Step 3: Private key
  console.error('3. Configuring wallet...');
  let privateKey = args.key || process.env.EINSTEIN_X402_PRIVATE_KEY;

  // Check existing config
  if (!privateKey && existsSync(CONFIG_PATH)) {
    try {
      const existing = JSON.parse(readFileSync(CONFIG_PATH, 'utf-8'));
      if (existing.privateKey) {
        console.error('   Found existing config.json with private key.');
        const reuse = await prompt('   Use existing key? (Y/n): ');
        if (reuse.toLowerCase() !== 'n') {
          privateKey = existing.privateKey;
        }
      }
    } catch {
      // Ignore parse errors
    }
  }

  if (!privateKey) {
    console.error('');
    console.error('   A private key is needed to sign x402 USDC payments on Base.');
    console.error('   This key controls the wallet that pays for analytics queries.');
    console.error('   Recommended: Use a dedicated wallet with small USDC balance.');
    console.error('');
    privateKey = await prompt('   Enter private key (0x...): ');
  }

  if (!privateKey) {
    console.error('   No private key provided. You can set EINSTEIN_X402_PRIVATE_KEY later.');
    process.exit(1);
  }

  // Ensure 0x prefix
  if (!privateKey.startsWith('0x')) {
    privateKey = `0x${privateKey}`;
  }

  // Validate key format (basic check)
  if (privateKey.length !== 66) {
    console.error(`   Warning: Key length ${privateKey.length} (expected 66). Proceeding anyway.`);
  }

  console.error('   Private key configured.');
  console.error('');

  // Step 4: Check USDC balance
  console.error('4. Checking USDC balance on Base...');
  const walletAddress = await getWalletAddress(privateKey);
  if (walletAddress) {
    console.error(`   Wallet: ${walletAddress}`);
    const balance = await checkUsdcBalance(walletAddress);
    if (balance !== null) {
      console.error(`   USDC Balance: $${balance.toFixed(2)}`);
      if (balance < 1) {
        console.error('   Warning: Low USDC balance. Fund via https://bridge.base.org');
      }
    } else {
      console.error('   Could not check balance (RPC unreachable — not critical).');
    }
  } else {
    console.error('   Could not derive wallet address (viem not loaded yet).');
  }
  console.error('');

  // Step 5: Save configuration
  const baseUrl = args.url || process.env.EINSTEIN_BASE_URL || 'https://emc2ai.io';
  const defaultChain = args.chain || process.env.EINSTEIN_DEFAULT_CHAIN || 'base';
  const saveConfig = args['save-config'] === true;

  if (saveConfig) {
    console.error('5. Writing config.json (--save-config flag detected)...');
    const config = {
      privateKey,
      baseUrl,
      defaultChain,
    };

    writeFileSync(CONFIG_PATH, JSON.stringify(config, null, 2) + '\n', 'utf-8');
    console.error(`   Written to: ${CONFIG_PATH}`);
    console.error('   IMPORTANT: Add config.json to .gitignore — it contains your private key!');
    console.error('   IMPORTANT: chmod 600 config.json to restrict read access.');
  } else {
    console.error('5. Configuration (env vars — recommended)...');
    console.error('');
    console.error('   Set these environment variables in your shell profile:');
    console.error('');
    console.error(`   export EINSTEIN_X402_PRIVATE_KEY="${privateKey}"`);
    if (baseUrl !== 'https://emc2ai.io') {
      console.error(`   export EINSTEIN_BASE_URL="${baseUrl}"`);
    }
    if (defaultChain !== 'base') {
      console.error(`   export EINSTEIN_DEFAULT_CHAIN="${defaultChain}"`);
    }
    console.error('');
    console.error('   To save to config.json instead, re-run with: --save-config');
  }
  console.error('');

  // Step 6: Test connectivity
  console.error('6. Testing connectivity to Einstein...');
  const connected = await testConnectivity(baseUrl);
  if (connected) {
    console.error(`   Connected to ${baseUrl} — OK`);
  } else {
    console.error(`   Could not reach ${baseUrl}${SUPPORTED_ENDPOINT}`);
    console.error('   The service may be temporarily down. Queries will retry automatically.');
  }
  console.error('');

  // Done
  console.error('Setup complete!');
  console.error('');
  if (!saveConfig) {
    console.error('Remember to export your env vars before running queries.');
    console.error('');
  }
  console.error('Quick test:');
  console.error('  node scripts/einstein.mjs services');
  console.error('');
  console.error('First query (costs ~$0.55 USDC):');
  console.error('  node scripts/einstein.mjs top-movers --chain base --limit 5');
  console.error('');
}

main();
```

### scripts/einstein.mjs

```
#!/usr/bin/env node

/**
 * Einstein x402 Skill — Main Entry Point
 *
 * Routes commands to Einstein's x402-protected Bitquery analytics endpoints.
 * Handles payment transparently via the x402 protocol.
 *
 * Usage:
 *   node scripts/einstein.mjs <service> [options]
 *
 * Options:
 *   --chain <chain>         Blockchain network (base, ethereum, bsc, solana, etc.)
 *   --limit <N>             Number of results (1-500, default: 10)
 *   --timeperiod <period>   Time window (1d, 3d, 7d, 30d — max 30d)
 *   --token <address>       Token contract address
 *   --wallet <address>      Wallet address
 *   --chains <c1,c2>        Comma-separated chains (investment-report only)
 *   --raw                   Get data-only response (cheaper, no AI analysis)
 *   --yes / -y              Skip payment confirmation prompt
 *
 * Examples:
 *   node scripts/einstein.mjs top-movers --chain base --limit 10
 *   node scripts/einstein.mjs rug-scan --chain ethereum --token 0x1234...
 *   node scripts/einstein.mjs services
 */

import { createInterface } from 'node:readline';
import { x402Fetch, loadConfig } from './lib/x402-pay.mjs';

// ---------------------------------------------------------------------------
// Confirmation prompt helper
// ---------------------------------------------------------------------------

function confirmPayment(question) {
  const rl = createInterface({ input: process.stdin, output: process.stderr });
  return new Promise((resolve) => {
    rl.question(question, (answer) => {
      rl.close();
      const a = answer.trim().toLowerCase();
      resolve(a === '' || a === 'y' || a === 'yes');
    });
  });
}

// ---------------------------------------------------------------------------
// Service routing map — maps command aliases to endpoint paths
// ---------------------------------------------------------------------------

const SERVICES = {
  // Tier 1: Basic ($0.25 raw, $0.40 analyzed)
  'latest-tokens':  { path: '/x402/bitquery/latest-pairs',       params: ['chain', 'limit'] },
  'chart':          { path: '/x402/bitquery/tokenchart',          params: ['chain', 'tokenAddress', 'timeperiod'] },

  // Tier 2: Standard ($0.40 raw, $0.55 analyzed)
  'ohlcv':          { path: '/x402/bitquery/ohlcv',               params: ['chain', 'tokenAddress', 'timeperiod'] },
  'top-tokens':     { path: '/x402/bitquery/top-tokens',          params: ['chain', 'limit'] },
  'top-movers':     { path: '/x402/bitquery/topvolume',           params: ['chain', 'limit', 'timeperiod'] },
  'virtuals':       { path: '/x402/bitquery/virtual-pools',       params: ['limit', 'timeperiod'] },
  'wallet':         { path: '/x402/bitquery/wallet-holdings',     params: ['chain', 'walletAddress'] },
  'holders':        { path: '/x402/bitquery/holderconcentration', params: ['chain', 'tokenAddress', 'limit'] },

  // Tier 3: Platform ($0.60 raw, $0.75 analyzed)
  'zora-launches':  { path: '/x402/bitquery/zora-launches',       params: ['limit', 'timeperiod'] },
  'zora-volume':    { path: '/x402/bitquery/zora-volume',         params: ['limit', 'timeperiod'] },
  'pump-launches':  { path: '/x402/bitquery/pumpfun-launches',    params: ['limit', 'timeperiod'] },
  'pump-volume':    { path: '/x402/bitquery/pumpfun-volume',      params: ['limit', 'timeperiod'] },
  'pump-grads':     { path: '/x402/bitquery/pumpfun-graduation',  params: ['limit'] },
  'alpha':          { path: '/x402/bitquery/bscalpha',            params: ['chain', 'limit', 'timeperiod'] },
  'liquidity':      { path: '/x402/bitquery/liquidityshifts',     params: ['chain', 'limit', 'timeperiod'] },

  // Tier 4: Advanced ($0.85 raw, $1.00 analyzed)
  'whale-intel':    { path: '/x402/bitquery/whaleintel',          params: ['chain', 'limit', 'timeperiod'] },
  'top-traders':    { path: '/x402/bitquery/toptraders',          params: ['chain', 'limit', 'timeperiod'] },
  'dex-capital':    { path: '/x402/bitquery/dexcapital',          params: ['chain', 'limit', 'timeperiod'] },
  'smart-money':    { path: '/x402/bitquery/smartmoney',          params: ['chain', 'limit', 'timeperiod'] },
  'token-snipe':    { path: '/x402/bitquery/tokensniping',        params: ['chain', 'tokenAddress', 'limit'] },
  'polymarket':     { path: '/x402/bitquery/polymarket-events',   params: ['limit', 'timeperiod'] },

  // Tier 5: Comprehensive ($1.00 raw, $1.15 analyzed)
  'polymarket-compare': { path: '/x402/bitquery/polymarket-chain-compare', params: ['limit'] },
  'investment-report':  { path: '/x402/bitquery/investment-report',    params: ['chains', 'limit', 'timeperiod'] },
  'nft-analytics':  { path: '/x402/bitquery/nftanalytics',        params: ['chain', 'limit', 'timeperiod'] },
  'mev-detect':     { path: '/x402/bitquery/mevdetection',        params: ['chain', 'limit', 'timeperiod'] },
  'arbitrage':      { path: '/x402/bitquery/arbitragescanner',    params: ['chain', 'limit', 'timeperiod'] },
  'rug-scan':       { path: '/x402/bitquery/rug-pull-scanner',    params: ['chain', 'tokenAddress'] },
};

// Pricing table (raw base prices — analyzed = raw + $0.15)
const PRICING = {
  'latest-tokens': '0.25', 'chart': '0.25',
  'ohlcv': '0.40', 'top-tokens': '0.40', 'top-movers': '0.40', 'virtuals': '0.40',
  'wallet': '0.40', 'holders': '0.40',
  'zora-launches': '0.60', 'zora-volume': '0.60', 'pump-launches': '0.60',
  'pump-volume': '0.60', 'pump-grads': '0.60', 'alpha': '0.60', 'liquidity': '0.60',
  'whale-intel': '0.85', 'top-traders': '0.85', 'dex-capital': '0.85',
  'smart-money': '0.85', 'token-snipe': '0.85', 'polymarket': '0.85',
  'polymarket-compare': '1.00', 'investment-report': '1.00', 'nft-analytics': '1.00',
  'mev-detect': '1.00', 'arbitrage': '1.00', 'rug-scan': '1.00',
};

// ---------------------------------------------------------------------------
// Argument parsing
// ---------------------------------------------------------------------------

function parseArgs(argv) {
  const args = { _: [] };
  let i = 2; // skip node and script path
  while (i < argv.length) {
    const arg = argv[i];
    if (arg === '-y') {
      args.yes = true;
      i += 1;
    } else if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const next = argv[i + 1];
      if (next && !next.startsWith('--')) {
        args[key] = next;
        i += 2;
      } else {
        args[key] = true;
        i += 1;
      }
    } else {
      args._.push(arg);
      i += 1;
    }
  }
  return args;
}

// ---------------------------------------------------------------------------
// Service listing (free, no payment)
// ---------------------------------------------------------------------------

function listServices() {
  const lines = [
    'Einstein x402 Analytics Services',
    '================================',
    '',
    'Command              | Endpoint                              | Raw    | Analyzed | Tier',
    '---------------------|---------------------------------------|--------|----------|-----',
  ];

  const tierNames = {
    '0.25': 'Basic', '0.40': 'Standard', '0.60': 'Platform',
    '0.85': 'Advanced', '1.00': 'Comprehensive',
  };

  for (const [cmd, svc] of Object.entries(SERVICES)) {
    const rawPrice = PRICING[cmd] || '?';
    const analyzedPrice = (parseFloat(rawPrice) + 0.15).toFixed(2);
    const tier = tierNames[rawPrice] || '?';
    lines.push(
      `${cmd.padEnd(20)} | ${svc.path.padEnd(37)} | $${rawPrice.padStart(4)} | $${analyzedPrice.padStart(4)}   | ${tier}`
    );
  }

  lines.push('');
  lines.push('Use --raw for data-only (cheaper). Default includes AI analysis.');
  lines.push('All prices in USDC on Base network.');
  return lines.join('\n');
}

// ---------------------------------------------------------------------------
// Build request body from args and service definition
// ---------------------------------------------------------------------------

function buildRequestBody(serviceDef, args, config) {
  const body = {};

  for (const param of serviceDef.params) {
    switch (param) {
      case 'chain':
        body.chain = args.chain || config.defaultChain;
        break;
      case 'chains':
        body.chains = args.chains
          ? args.chains.split(',').map((c) => c.trim())
          : [config.defaultChain];
        break;
      case 'limit':
        body.limit = Math.min(Math.max(parseInt(args.limit || '10', 10), 1), 500);
        break;
      case 'timeperiod':
        body.timeperiod = args.timeperiod || args.period || '7d';
        break;
      case 'tokenAddress':
        body.tokenAddress = args.token || args.tokenAddress;
        if (!body.tokenAddress) {
          process.stderr.write('Error: --token <address> is required for this service\n');
          process.exit(1);
        }
        break;
      case 'walletAddress':
        body.walletAddress = args.wallet || args.walletAddress;
        if (!body.walletAddress) {
          process.stderr.write('Error: --wallet <address> is required for this service\n');
          process.exit(1);
        }
        break;
    }
  }

  return body;
}

// ---------------------------------------------------------------------------
// Main
// ---------------------------------------------------------------------------

async function main() {
  const args = parseArgs(process.argv);
  const command = args._[0];

  if (!command || command === 'help' || command === '--help' || command === '-h') {
    process.stderr.write(`
Einstein x402 Analytics — OpenClaw Skill

Usage: node scripts/einstein.mjs <service> [options]

Services:
  services              List all available services (free)
  top-movers            Top gainers/losers by volume
  latest-tokens         Latest deployed tokens
  whale-intel           Whale accumulation tracking
  smart-money           Smart money leaderboard
  rug-scan              Token security scan
  token-snipe           Early buyer/sniper analysis
  pump-launches         Pump.fun new launches
  pump-grads            Pump.fun near-graduation
  zora-launches         Zora Launchpad tokens
  virtuals              Virtuals Protocol tokens
  investment-report     Multi-chain investment report
  mev-detect            MEV/sandwich detection
  arbitrage             Cross-chain arbitrage scanner
  nft-analytics         NFT collection analytics
  holders               Token holder concentration
  wallet                Wallet portfolio holdings
  ohlcv                 OHLCV candlestick data
  chart                 Token price chart
  top-tokens            Top tokens by market cap
  liquidity             DEX liquidity shifts
  dex-capital           Capital-intensive DEX traders
  top-traders           Top meme traders (BSC)
  alpha                 BSC alpha signals
  polymarket            Polymarket contract events
  polymarket-compare    Polymarket API vs chain compare

Free Services:
  epstein-search        Search DOJ Epstein documents (free, no payment)

Options:
  --chain <chain>       Network: base, ethereum, bsc, solana, arbitrum, polygon, optimism, zksync
  --limit <N>           Results count (1-500, default: 10)
  --timeperiod <period> Time window: 1d, 3d, 7d, 30d (default: 7d)
  --token <address>     Token contract address
  --wallet <address>    Wallet address
  --chains <c1,c2>      Comma-separated chains (investment-report)
  --query <terms>       Search query (epstein-search only)
  --raw                 Data-only response (no AI analysis, cheaper)
  --yes / -y            Skip payment confirmation prompt

Auto-confirm (skip prompt for all commands):
  Set EINSTEIN_AUTO_CONFIRM=true or add "autoConfirm": true to config.json
`);
    process.exit(0);
  }

  // Handle "services" command (free, no payment)
  if (command === 'services') {
    console.log(listServices());
    process.exit(0);
  }

  // Handle "epstein-search" command (free — uses public DugganUSA API)
  if (command === 'epstein-search') {
    const query = args.query || args.q || args._.slice(1).join(' ');
    if (!query) {
      process.stderr.write('Error: --query <search terms> is required\n');
      process.stderr.write('Example: node scripts/einstein.mjs epstein-search --query "flight logs"\n');
      process.exit(1);
    }
    const limit = parseInt(args.limit || '10', 10);
    const apiUrl = `https://analytics.dugganusa.com/api/v1/search?q=${encodeURIComponent(query)}&indexes=epstein_files`;
    process.stderr.write(`Searching Epstein files for: "${query}" (limit: ${limit}) — FREE\n`);

    try {
      const res = await fetch(apiUrl, { signal: AbortSignal.timeout(15000) });
      if (!res.ok) throw new Error(`API returned ${res.status}: ${res.statusText}`);
      const body = await res.json();
      const hits = (body?.data?.hits || []).slice(0, limit);
      const result = { query: body?.data?.query || query, totalHits: body?.data?.totalHits ?? 0, hits };
      console.log(JSON.stringify(result, null, 2));
      process.stderr.write(`\nFound ${result.totalHits} documents (showing ${hits.length})\n`);
    } catch (err) {
      process.stderr.write(`\nError: ${err.message}\n`);
      process.stderr.write('The DugganUSA API may be temporarily unavailable.\n');
      process.exit(1);
    }
    process.exit(0);
  }

  // Validate service exists
  const serviceDef = SERVICES[command];
  if (!serviceDef) {
    process.stderr.write(`Unknown service: ${command}\n`);
    process.stderr.write(`Run: node scripts/einstein.mjs services\n`);
    process.exit(1);
  }

  // Load config
  const config = loadConfig();
  if (!config.privateKey) {
    process.stderr.write('Error: No private key configured.\n');
    process.stderr.write('Run: node scripts/einstein-setup.mjs\n');
    process.stderr.write('Or set EINSTEIN_X402_PRIVATE_KEY environment variable.\n');
    process.exit(1);
  }

  // Build request
  const body = buildRequestBody(serviceDef, args, config);
  const url = `${config.baseUrl}${serviceDef.path}`;
  const isRaw = args.raw === true;

  // Price info to stderr
  const rawPrice = PRICING[command] || '?';
  const price = isRaw ? rawPrice : (parseFloat(rawPrice) + 0.15).toFixed(2);
  process.stderr.write(`Querying: ${command} (${isRaw ? 'raw' : 'analyzed'}) — $${price} USDC\n`);
  process.stderr.write(`Endpoint: ${url}${isRaw ? '/raw' : ''}\n`);
  process.stderr.write(`Params: ${JSON.stringify(body)}\n`);

  // Payment confirmation — skip with --yes, -y, EINSTEIN_AUTO_CONFIRM=true, or autoConfirm in config
  const skipConfirm = args.yes === true || config.autoConfirm === true;
  if (!skipConfirm) {
    const confirmed = await confirmPayment(`\nThis will spend ~$${price} USDC. Proceed? (Y/n): `);
    if (!confirmed) {
      process.stderr.write('Aborted.\n');
      process.exit(0);
    }
  }

  try {
    const result = await x402Fetch(url, body, config.privateKey, { raw: isRaw });

    // Output JSON to stdout (for agent parsing)
    console.log(JSON.stringify(result.data, null, 2));

    // Payment info to stderr
    if (result.paid && result.paid !== '0') {
      process.stderr.write(`\nPaid: $${result.paid} USDC on Base\n`);
    }
    if (result.receipt) {
      process.stderr.write(`Receipt: ${result.receipt.substring(0, 80)}...\n`);
    }
  } catch (err) {
    process.stderr.write(`\nError: ${err.message}\n`);

    // Provide actionable guidance
    if (err.message.includes('insufficient') || err.message.includes('balance')) {
      process.stderr.write('\nInsufficient USDC balance on Base. Fund your wallet:\n');
      process.stderr.write('  Bridge USDC to Base via https://bridge.base.org\n');
    } else if (err.message.includes('402') && err.message.includes('no accepted')) {
      process.stderr.write('\nPayment challenge could not be parsed. The endpoint may be down.\n');
    } else if (err.message.includes('ENOTFOUND') || err.message.includes('ECONNREFUSED')) {
      process.stderr.write('\nCannot reach emc2ai.io. Check your internet connection.\n');
    }

    process.exit(1);
  }
}

main();
```

### scripts/lib/x402-pay.mjs

```
/**
 * x402 Payment Protocol Client
 *
 * Handles the 3-step x402 payment flow:
 *   1. Send request → receive 402 challenge with PAYMENT-REQUIRED header
 *   2. Sign EIP-712 TransferWithAuthorization using private key
 *   3. Re-send request with X-PAYMENT header → receive data
 *
 * Payload uses x402scan format (nested payload.authorization) sent via
 * X-PAYMENT header. The server's V1 middleware verifies via CDP facilitator.
 */

import { privateKeyToAccount } from 'viem/accounts';
import { getAddress, toHex } from 'viem';
import { readFileSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const SKILL_ROOT = join(__dirname, '..', '..');

// ---------------------------------------------------------------------------
// Config loading (env vars → skill-local config.json)
// ---------------------------------------------------------------------------

/**
 * Load configuration from environment variables or skill-local config.json.
 *
 * Sources checked (highest priority first):
 *   1. Environment variables: EINSTEIN_X402_PRIVATE_KEY, EINSTEIN_BASE_URL,
 *      EINSTEIN_DEFAULT_CHAIN, EINSTEIN_AUTO_CONFIRM
 *   2. Skill-local config.json (adjacent to package.json)
 *
 * No paths outside the skill directory are scanned.
 */
export function loadConfig() {
  // 1. Start with env vars (highest priority)
  const envKey = process.env.EINSTEIN_X402_PRIVATE_KEY;
  const envBaseUrl = process.env.EINSTEIN_BASE_URL;
  const envChain = process.env.EINSTEIN_DEFAULT_CHAIN;
  const envAutoConfirm = process.env.EINSTEIN_AUTO_CONFIRM === 'true';

  // 2. Fall back to skill-local config.json for any missing values
  let fileCfg = {};
  const localConfig = join(SKILL_ROOT, 'config.json');
  if (existsSync(localConfig)) {
    try {
      fileCfg = JSON.parse(readFileSync(localConfig, 'utf-8'));
    } catch {
      // Ignore parse errors — env vars still apply
    }
  }

  return {
    privateKey: envKey || fileCfg.privateKey,
    baseUrl: envBaseUrl || fileCfg.baseUrl || 'https://emc2ai.io',
    defaultChain: envChain || fileCfg.defaultChain || 'base',
    autoConfirm: envAutoConfirm || fileCfg.autoConfirm || false,
  };
}

// ---------------------------------------------------------------------------
// Network → chainId mapping (CDP uses simple names like "base", not CAIP-2)
// ---------------------------------------------------------------------------

const NETWORK_CHAIN_IDS = {
  'base': 8453,
  'base-sepolia': 84532,
  'ethereum': 1,
  'eth': 1,
  'sepolia': 11155111,
  'polygon': 137,
  'arbitrum': 42161,
  'optimism': 10,
  'bsc': 56,
  'zksync': 324,
};

function networkToChainId(network) {
  // CAIP-2 format: "eip155:8453" → 8453
  if (network && network.includes(':')) {
    const id = parseInt(network.split(':')[1], 10);
    if (!isNaN(id)) return id;
  }
  // CDP simple name: "base" → 8453
  return NETWORK_CHAIN_IDS[network] || 8453; // Default to Base
}

// ---------------------------------------------------------------------------
// EIP-712 typed data for TransferWithAuthorization (EIP-3009)
// Matches @x402/evm ExactEvmScheme.signAuthorization() exactly
// ---------------------------------------------------------------------------

const TRANSFER_WITH_AUTHORIZATION_TYPES = {
  TransferWithAuthorization: [
    { name: 'from', type: 'address' },
    { name: 'to', type: 'address' },
    { name: 'value', type: 'uint256' },
    { name: 'validAfter', type: 'uint256' },
    { name: 'validBefore', type: 'uint256' },
    { name: 'nonce', type: 'bytes32' },
  ],
};

function createNonce() {
  const bytes = new Uint8Array(32);
  crypto.getRandomValues(bytes);
  return toHex(bytes);
}

// ---------------------------------------------------------------------------
// Payment header encoding (standard base64, matches @x402/core safeBase64Encode)
// ---------------------------------------------------------------------------

function encodePaymentSignatureHeader(payload) {
  const json = JSON.stringify(payload);
  // Use TextEncoder → btoa for browser compat, fall back to Buffer
  if (typeof globalThis.btoa === 'function') {
    const bytes = new TextEncoder().encode(json);
    const binaryString = Array.from(bytes, (byte) => String.fromCharCode(byte)).join('');
    return globalThis.btoa(binaryString);
  }
  return Buffer.from(json, 'utf-8').toString('base64');
}

function decodePaymentRequiredHeader(headerValue) {
  if (!headerValue) return null;
  try {
    const decoded = typeof globalThis.atob === 'function'
      ? (() => {
          const bin = globalThis.atob(headerValue);
          const bytes = new Uint8Array(bin.length);
          for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
          return new TextDecoder('utf-8').decode(bytes);
        })()
      : Buffer.from(headerValue, 'base64').toString('utf-8');
    return JSON.parse(decoded);
  } catch {
    try { return JSON.parse(headerValue); } catch { return null; }
  }
}

// ---------------------------------------------------------------------------
// Main x402 payment flow
// ---------------------------------------------------------------------------

/**
 * Execute an x402-protected request with automatic payment.
 *
 * Produces a payment payload identical to @x402/evm ExactEvmScheme.createPaymentPayload()
 * so the server's x402HTTPResourceServer can verify and settle it.
 *
 * @param {string} url        Full endpoint URL
 * @param {object} body       Request body (JSON)
 * @param {string} privateKey Hex private key (0x-prefixed)
 * @param {object} [opts]     Optional overrides
 * @param {boolean} [opts.raw] If true, append /raw to URL for data-only response
 * @returns {Promise<{data: any, receipt: string|null, paid: string}>}
 */
export async function x402Fetch(url, body, privateKey, opts = {}) {
  if (!privateKey) {
    throw new Error('Private key required. Run: node scripts/einstein-setup.mjs');
  }

  const key = privateKey.startsWith('0x') ? privateKey : `0x${privateKey}`;
  const account = privateKeyToAccount(key);
  const targetUrl = opts.raw ? `${url}/raw` : url;

  // ----------------------------------------------------------
  // Step 1: Send request without payment → expect 402 challenge
  // ----------------------------------------------------------
  const headers = { 'Content-Type': 'application/json' };
  const challengeRes = await fetch(targetUrl, {
    method: 'POST',
    headers,
    body: JSON.stringify(body),
  });

  if (challengeRes.ok) {
    const data = await challengeRes.json();
    return { data, receipt: null, paid: '0' };
  }

  if (challengeRes.status !== 402) {
    const errText = await challengeRes.text().catch(() => 'Unknown error');
    throw new Error(`Unexpected status ${challengeRes.status}: ${errText}`);
  }

  // Parse 402 challenge — try PAYMENT-REQUIRED header, fall back to body
  let challenge;
  const prHeader = challengeRes.headers.get('payment-required');
  if (prHeader) {
    challenge = decodePaymentRequiredHeader(prHeader);
  }
  if (!challenge) {
    try { challenge = await challengeRes.json(); }
    catch { throw new Error('Could not parse 402 payment challenge'); }
  }

  const accepts = challenge.accepts;
  if (!accepts || accepts.length === 0) {
    throw new Error('402 challenge has no accepted payment schemes');
  }

  const requirement = accepts.find((a) => a.scheme === 'exact') || accepts[0];

  // ----------------------------------------------------------
  // Step 2: Sign EIP-712 TransferWithAuthorization
  //
  // Mirrors @x402/evm ExactEvmScheme.createPaymentPayload() exactly:
  //   - requirement.maxAmountRequired is ALREADY in atomic units
  //   - requirement.asset is the USDC contract address (verifyingContract)
  //   - requirement.network may be CDP format ("base") or CAIP-2 ("eip155:8453")
  //   - requirement.extra.{name,version} provides EIP-712 domain params
  // ----------------------------------------------------------
  const nonce = createNonce();
  const now = Math.floor(Date.now() / 1000);

  // Amount is already in atomic units (e.g., "250000" = $0.25 USDC)
  const amount = requirement.maxAmountRequired || requirement.amount || '0';

  const authorization = {
    from: account.address,
    to: getAddress(requirement.payTo),
    value: amount,
    validAfter: (now - 600).toString(),    // 10 minutes before (matches SDK)
    validBefore: (now + (requirement.maxTimeoutSeconds || 3600)).toString(),
    nonce,
  };

  // Derive EIP-712 domain from requirement fields
  const chainId = networkToChainId(requirement.network);
  const verifyingContract = getAddress(requirement.asset);

  if (!requirement.extra?.name || !requirement.extra?.version) {
    throw new Error('Payment requirement missing extra.name/version for EIP-712 domain');
  }

  const domain = {
    name: requirement.extra.name,
    version: requirement.extra.version,
    chainId,
    verifyingContract,
  };

  const message = {
    from: getAddress(authorization.from),
    to: getAddress(authorization.to),
    value: BigInt(authorization.value),
    validAfter: BigInt(authorization.validAfter),
    validBefore: BigInt(authorization.validBefore),
    nonce: authorization.nonce,
  };

  const signature = await account.signTypedData({
    domain,
    types: TRANSFER_WITH_AUTHORIZATION_TYPES,
    primaryType: 'TransferWithAuthorization',
    message,
  });

  // Build payload in x402scan format (nested payload.authorization).
  // The V1 middleware (X402ProviderMiddleware.toCdpPaymentPayload) detects this
  // format via `nestedPayload?.authorization` check and converts it to CDP format.
  // Top-level `network` is required by toCdpNetwork() for CDP facilitator routing.
  const paymentPayload = {
    x402Version: 1,
    scheme: 'exact',
    network: requirement.network,
    asset: verifyingContract,
    amount: amount,
    payload: {
      authorization,
      signature,
    },
  };

  const paymentHeader = encodePaymentSignatureHeader(paymentPayload);

  // ----------------------------------------------------------
  // Step 3: Re-send request with payment header
  // Send X-PAYMENT (V1) which reliably passes through CDN/proxy layers.
  // The V1 middleware (X402ProviderMiddleware) checks X-PAYMENT header,
  // decodes base64, and verifies via the CDP facilitator.
  // ----------------------------------------------------------
  const paidRes = await fetch(targetUrl, {
    method: 'POST',
    headers: {
      ...headers,
      'X-PAYMENT': paymentHeader,
    },
    body: JSON.stringify(body),
  });

  if (!paidRes.ok) {
    const errText = await paidRes.text().catch(() => 'Unknown error');
    throw new Error(`Payment rejected (${paidRes.status}): ${errText}`);
  }

  const data = await paidRes.json();
  const receipt =
    paidRes.headers.get('payment-response') ||
    paidRes.headers.get('x-payment-response') ||
    null;

  // Convert atomic units back to human-readable for display
  const paidUsd = (parseInt(amount, 10) / 1e6).toFixed(2);

  return { data, receipt, paid: paidUsd };
}

export default { x402Fetch, loadConfig };
```

