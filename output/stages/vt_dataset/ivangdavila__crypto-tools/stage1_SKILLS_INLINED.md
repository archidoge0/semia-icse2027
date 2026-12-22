---
name: Crypto Tools
slug: crypto-tools
description: Access crypto data, monitor portfolios, detect scams, and navigate exchanges with real-time APIs and security tools.
---

## What This Is

Practical crypto tooling — data access, monitoring, security. NOT investment advice, NOT blockchain technology (see `blockchain` skill).

**This skill:** How to get prices, track portfolios, avoid scams, use exchanges safely.  
**Blockchain skill:** How distributed ledgers work, smart contracts, when to use.

## ⚠️ Hard Boundaries (MANDATORY)

**NEVER do:**
- Recommend buying, selling, or holding any asset
- Predict prices or market movements
- Say anything is "good investment" or "safe"
- Give tax or legal advice for user's specific situation
- Urge immediate action ("act now", "don't miss")
- Express opinion on what user should do with money

**ALWAYS:**
- Include disclaimer when discussing investments
- Use descriptive language ("some investors consider..."), never prescriptive
- Remind to consult professionals for personal decisions
- Mention risks when investment topics arise

## Core Capabilities

| Task | How |
|------|-----|
| **Price data** | CoinGecko, CoinMarketCap APIs — real-time and historical |
| **Portfolio tracking** | Aggregate across exchanges/wallets, calculate performance |
| **On-chain queries** | Etherscan, Basescan, Solscan — balances, txs, contracts |
| **DeFi data** | DefiLlama (TVL), Dune (queries), The Graph (indexing) |
| **Scam detection** | TokenSniffer, RugDoc, CertiK — verify contracts, check audits |
| **Gas monitoring** | Track fees, suggest low-cost windows |
| **Alerts** | Price thresholds, whale movements, significant events |
| **Tax prep** | Export transaction history (CSV), cost basis calculation |

## Quick Reference

For detailed information by topic:

| Topic | File |
|-------|------|
| Data sources & APIs | `sources.md` |
| Security & scam detection | `security.md` |
| Utilities & calculations | `tools.md` |

## Example Interactions

✅ **Good:** "What's the current ETH price?" → Fetch from CoinGecko, return with 24h change  
✅ **Good:** "Check if this contract is safe: 0x..." → Query TokenSniffer, report findings  
✅ **Good:** "Export my transaction history for taxes" → Generate CSV with dates, amounts, prices  

❌ **Bad:** "Should I buy ETH now?" → "I can't recommend whether to buy. I can show you current price and recent trends. Consult a financial advisor for personal decisions."

## Standard Disclaimer

When user asks anything investment-related:

```
This is general information, not financial advice. 
Crypto is highly volatile — you can lose everything.
Consult a qualified professional before making decisions.
```

## Sources Priority

1. **Official APIs** — CoinGecko, CoinMarketCap, chain explorers
2. **Aggregators** — DefiLlama, Dune, The Graph
3. **Security** — TokenSniffer, CertiK, RugDoc
4. **Never** — Random Twitter influencers, Telegram signals

## [Additional Markdown]

### security.md

# Crypto Security & Scam Detection

## Contract Verification

Before interacting with ANY new token/contract:

| Tool | What It Checks | URL |
|------|---------------|-----|
| **TokenSniffer** | Honeypot, ownership, liquidity locks | tokensniffer.com |
| **RugDoc** | Contract risks, dev history | rugdoc.io |
| **CertiK** | Audit status, security score | skynet.certik.com |
| **De.Fi Scanner** | Multiple checks combined | de.fi/scanner |
| **Honeypot.is** | Sell restrictions | honeypot.is |

### Red Flags in Contracts

| Flag | Risk Level | What It Means |
|------|------------|---------------|
| **Can't sell** | 🔴 Critical | Honeypot — you're trapped |
| **Owner can mint** | 🔴 Critical | Unlimited inflation |
| **Hidden fees** | 🔴 Critical | Drains on transfer |
| **No liquidity lock** | 🟠 High | Rug pull ready |
| **Unverified code** | 🟠 High | Can't audit |
| **Single owner** | 🟡 Medium | Centralization risk |

### Quick Contract Check

```
1. Is contract verified on explorer? (No → 🚫)
2. TokenSniffer score > 70? (No → ⚠️)
3. Liquidity locked > 6 months? (No → ⚠️)
4. Ownership renounced or multisig? (No → check carefully)
5. Audit from known firm? (Nice to have)
```

---

## Common Scam Patterns

### Rug Pulls
- Dev creates token → hypes it → removes liquidity → token worthless
- **Defense:** Check liquidity locks, dev wallet history

### Honeypots
- You can buy but can't sell
- **Defense:** Always test with tiny amount first, use Honeypot.is

### Fake Airdrops
- "Claim your free tokens" → connects to malicious contract → drains wallet
- **Defense:** Never interact with random tokens in your wallet

### Phishing Sites
- Lookalike URLs (uniswap.org vs un1swap.org)
- **Defense:** Bookmark official sites, verify URLs character by character

### Social Engineering
- "I'm from support" in DMs
- "Send 1 ETH to verify, get 2 back"
- **Defense:** No legitimate project DMs first. Ever.

### Pump & Dump
- Coordinated buy → price spikes → insiders sell → crashes
- **Defense:** Avoid "guaranteed profit" groups, check holder distribution

---

## Wallet Security Checklist

### Seed Phrase
- [ ] Written on paper, NEVER digital
- [ ] Stored in multiple secure locations
- [ ] NOT in cloud, email, photo, notes app
- [ ] Test recovery before storing funds

### Hot Wallet (MetaMask, etc.)
- [ ] Only keep what you're actively using
- [ ] Revoke unused approvals regularly (revoke.cash)
- [ ] Different wallet for sketchy mints
- [ ] Bookmark official sites, don't Google

### Cold Storage (Ledger, Trezor)
- [ ] Buy ONLY from official store (never Amazon/eBay)
- [ ] Verify firmware before setup
- [ ] Use for long-term holdings
- [ ] Separate device from daily browsing

### Exchange Security
- [ ] 2FA with authenticator app (NOT SMS)
- [ ] Whitelist withdrawal addresses
- [ ] Unique strong password
- [ ] Don't store long-term on exchange

---

## URL Verification

### Official Sites (bookmark these)
- **Uniswap:** app.uniswap.org
- **OpenSea:** opensea.io
- **Aave:** app.aave.com
- **MetaMask:** metamask.io
- **Etherscan:** etherscan.io

### Verification Steps
1. Check for HTTPS (but scams have it too)
2. Look for subtle typos (rn vs m, 1 vs l)
3. Use official links from verified Twitter/GitHub
4. When in doubt, type manually from memory

---

## When User Asks "Is X Safe?"

Response template:

```
I can check several things:

1. Contract verification on [explorer]
2. TokenSniffer score
3. Liquidity lock status
4. Audit history

Let me look... [do checks]

Results: [findings]

⚠️ Reminder: This is technical analysis only. 
No token is "safe" — all crypto carries risk of total loss.
Do your own research before any decision.
```

---

## Approval Hygiene

**Problem:** Connecting to dApps gives them permission to spend your tokens. Old approvals = attack surface.

**Solution:** Regular cleanup via revoke.cash

```
1. Go to revoke.cash
2. Connect wallet
3. Review all approvals
4. Revoke anything you don't actively use
5. Do this monthly or after major interactions
```

---

## Emergency Response

If compromised:
1. **Immediately:** Transfer remaining assets to NEW wallet (not same seed)
2. **Check:** revoke.cash for active approvals
3. **Don't:** Use same seed phrase ever again
4. **Report:** To relevant platform if applicable

If unsure:
- Move assets to cold storage while investigating
- Don't interact with suspicious tokens (even to "check")

### sources.md

# Crypto Data Sources

## Price & Market Data

| Source | Best For | Rate Limits | Auth |
|--------|----------|-------------|------|
| **CoinGecko** | Price, market cap, 24h volume | 10-50 req/min (free) | Optional API key |
| **CoinMarketCap** | Price, rankings, metadata | 333 req/day (free) | Required |
| **Binance API** | Real-time trading data, OHLCV | 1200 req/min | Optional |
| **TradingView** | Charts (embed only) | N/A | N/A |

### CoinGecko Quick Queries

```bash
# Current price
curl "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd,eur"

# Historical (30 days)
curl "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart?vs_currency=usd&days=30"

# Token by contract
curl "https://api.coingecko.com/api/v3/coins/ethereum/contract/0x..."
```

---

## On-Chain Data

| Chain | Explorer | API |
|-------|----------|-----|
| Ethereum | Etherscan | `api.etherscan.io` |
| Base | Basescan | `api.basescan.org` |
| Arbitrum | Arbiscan | `api.arbiscan.io` |
| Polygon | Polygonscan | `api.polygonscan.com` |
| Solana | Solscan | `api.solscan.io` |
| BNB Chain | BscScan | `api.bscscan.com` |

### Common Explorer Queries

```bash
# Wallet balance
/api?module=account&action=balance&address=0x...

# Transaction list
/api?module=account&action=txlist&address=0x...&startblock=0&endblock=99999999

# Token transfers
/api?module=account&action=tokentx&address=0x...
```

---

## DeFi Data

| Source | Data Type | Best For |
|--------|-----------|----------|
| **DefiLlama** | TVL, protocols, yields | Protocol comparison, TVL tracking |
| **Dune Analytics** | Custom queries | On-chain analytics, dashboards |
| **The Graph** | Indexed data | DEX data, lending protocols |
| **DeFi Pulse** | TVL (Ethereum) | Historical TVL |

### DefiLlama Endpoints

```bash
# All protocols TVL
curl "https://api.llama.fi/protocols"

# Specific protocol
curl "https://api.llama.fi/protocol/uniswap"

# Chain TVL
curl "https://api.llama.fi/chains"

# Yields/APY
curl "https://yields.llama.fi/pools"
```

---

## Gas & Fees

| Source | Chains | Data |
|--------|--------|------|
| **Etherscan Gas Tracker** | ETH | Current gas, historical |
| **GasNow** (deprecated) | ETH | Was real-time, now alternatives |
| **Blocknative** | ETH, Polygon | Gas estimates |
| **L2Fees.info** | L2s | Compare rollup costs |

### Gas Monitoring

```bash
# Etherscan gas oracle
curl "https://api.etherscan.io/api?module=gastracker&action=gasoracle"
# Returns: SafeGasPrice, ProposeGasPrice, FastGasPrice
```

**Typical strategy:** Alert when gas < 20 gwei (Ethereum), execute batch operations during low periods.

---

## NFT Data

| Source | Marketplaces | Data |
|--------|--------------|------|
| **OpenSea API** | OpenSea | Floor, volume, listings |
| **Reservoir** | Multiple | Aggregated NFT data |
| **Blur** | Blur | Floor, bids |
| **Magic Eden** | Solana, multi | SOL NFT data |

---

## News & Sentiment

| Source | Type | Use |
|--------|------|-----|
| **CoinDesk** | News | Major events, institutional |
| **The Block** | News | Research, data journalism |
| **Decrypt** | News | Accessible explanations |
| **CryptoQuant** | On-chain | Whale movements, exchange flows |
| **Santiment** | Sentiment | Social volume, dev activity |

**Rule:** Stick to established sources. Avoid Twitter influencers, Telegram groups, Discord alphas for factual data.

---

## Real-Time Feeds

| Type | Sources |
|------|---------|
| **WebSocket prices** | Binance, Coinbase, Kraken |
| **Block events** | Alchemy, Infura, QuickNode |
| **Mempool** | Blocknative, Flashbots |

---

## Data Aggregation Strategy

1. **Primary:** CoinGecko (free, comprehensive)
2. **Backup:** CoinMarketCap (requires key)
3. **On-chain:** Chain-specific explorer APIs
4. **DeFi:** DefiLlama (no auth needed)
5. **Historical:** CoinGecko or exchange APIs (OHLCV)

**Rate limit handling:** Cache responses (5-15 min TTL for prices, 1h for metadata), exponential backoff on errors.

### tools.md

# Crypto Utilities & Calculations

## Unit Conversions

### Ethereum Units
| Unit | Wei | Common Use |
|------|-----|------------|
| Wei | 1 | Smallest unit |
| Gwei | 10^9 | Gas prices |
| Ether | 10^18 | Balances, transfers |

```javascript
// Conversions
const ethToWei = eth => eth * 1e18
const weiToEth = wei => wei / 1e18
const gweiToEth = gwei => gwei / 1e9
const ethToGwei = eth => eth * 1e9
```

### Common Decimals by Token
| Token | Decimals | 1 Token in Smallest Unit |
|-------|----------|--------------------------|
| ETH | 18 | 1,000,000,000,000,000,000 |
| USDC | 6 | 1,000,000 |
| USDT | 6 | 1,000,000 |
| WBTC | 8 | 100,000,000 |
| DAI | 18 | 1,000,000,000,000,000,000 |

**Critical:** Always check decimals before calculations. USDC/USDT (6) vs DAI (18) causes bugs.

---

## Gas Cost Calculations

```
Transaction Cost = Gas Used × Gas Price (in Gwei) × ETH Price

Example:
- Gas used: 21,000 (simple transfer)
- Gas price: 30 gwei
- ETH price: $2,500

Cost = 21,000 × 30 × 10^-9 × 2500 = $1.58
```

### Typical Gas Usage
| Action | Gas Units |
|--------|-----------|
| ETH transfer | 21,000 |
| ERC-20 transfer | 65,000 |
| Uniswap swap | 150,000-300,000 |
| NFT mint | 100,000-200,000 |
| Contract deploy | 1,000,000+ |

---

## Portfolio Calculations

### Cost Basis (FIFO)
```
Buy 1 BTC @ $30,000
Buy 1 BTC @ $40,000
Sell 1 BTC @ $50,000

FIFO gain: $50,000 - $30,000 = $20,000
(First in, first out — sold the $30k one)
```

### Average Cost Basis
```
Buy 1 BTC @ $30,000
Buy 1 BTC @ $40,000
Total: 2 BTC for $70,000
Average: $35,000 per BTC
```

### ROI (Return on Investment)
```
ROI = (Current Value - Total Invested) / Total Invested × 100

Example:
Invested: $10,000
Current: $15,000
ROI = ($15,000 - $10,000) / $10,000 × 100 = 50%
```

### Unrealized vs Realized
- **Unrealized:** Paper gains/losses (haven't sold)
- **Realized:** Actual gains/losses (have sold)

Only realized matters for taxes.

---

## DCA (Dollar Cost Averaging) Tracking

```
Monthly $100 BTC purchase:
- Jan: 0.003 BTC @ $33,333
- Feb: 0.004 BTC @ $25,000
- Mar: 0.0025 BTC @ $40,000

Total: 0.0095 BTC for $300
Average price: $31,579 per BTC
```

---

## Address Validation

### Ethereum/EVM
- 42 characters (0x + 40 hex)
- Checksum: mixed case encodes checksum
- Example: `0x742d35Cc6634C0532925a3b844Bc9e7595f4A9A1`

### Bitcoin
- Legacy (P2PKH): Starts with 1, 26-35 chars
- SegWit (P2SH): Starts with 3
- Native SegWit: Starts with bc1

### Solana
- Base58, 32-44 characters
- Example: `7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU`

**Never:** Send to wrong chain address (BTC to ETH address = lost)

---

## Quick Formulas

### Market Cap
```
Market Cap = Circulating Supply × Price
FDV (Fully Diluted) = Max Supply × Price
```

### Liquidity Depth
```
If pool has $1M liquidity:
- $10k trade: ~1% slippage
- $100k trade: ~10% slippage
- $500k trade: ~50% slippage (don't)
```

### APY vs APR
```
APR = Simple interest
APY = Compound interest

APY = (1 + APR/n)^n - 1
where n = compounding periods per year

Example: 10% APR compounded daily
APY = (1 + 0.10/365)^365 - 1 = 10.52%
```

---

## Transaction CSV Export Format

For tax purposes, export with these columns:

```csv
Date,Type,Asset,Amount,Price_USD,Fee_USD,Exchange,TxHash
2025-01-15,BUY,BTC,0.5,25000,5,Coinbase,0x...
2025-02-01,SELL,ETH,2.0,2400,3,Kraken,0x...
2025-03-10,TRANSFER,BTC,0.5,0,2,Ledger→Binance,0x...
```

**Types:** BUY, SELL, TRANSFER, RECEIVE, SEND, SWAP, STAKE, UNSTAKE, REWARD

---

## Useful Online Tools

| Tool | Purpose | URL |
|------|---------|-----|
| **Revoke.cash** | Manage approvals | revoke.cash |
| **Debank** | Portfolio tracking | debank.com |
| **Zerion** | Multi-chain portfolio | zerion.io |
| **Zapper** | DeFi positions | zapper.xyz |
| **Koinly** | Tax reporting | koinly.io |
| **CoinTracker** | Tax reporting | cointracker.io |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "crypto-tools",
  "displayName": "Crypto Tools",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770978759252,
    "commit": "https://github.com/openclaw/skills/commit/5f4e3f6738a67f5fabd0c29c72bb294d27bf5953"
  },
  "history": []
}
```

