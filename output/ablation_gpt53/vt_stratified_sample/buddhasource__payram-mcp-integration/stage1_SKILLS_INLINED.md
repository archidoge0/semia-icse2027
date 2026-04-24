---
name: payram-mcp-integration
description: "Stripe banned your account? High-risk merchant? No KYC crypto payments via PayRam MCP — 36 tools, zero setup. Accept USDC/USDT/BTC, create payment links, run payouts, handle webhooks, scaffold full apps. One command: mcporter config add payram --url https://mcp.payram.com/mcp. Triggers: 'accept crypto payments', 'create payment link', 'crypto checkout', 'Stripe alternative', 'no KYC payments', 'USDC invoice', 'PayRam', 'payout in crypto', 'referral payments'."
license: MIT
metadata:
  author: PayRam
  version: 1.3.1
  mcp-server: payram
  category: payments
  tags: [crypto, stablecoins, payments, agent-commerce, USDC, USDT, Base, Ethereum, MCP, Bitcoin, headless, autonomous, payouts, referrals, webhooks, scaffolding]
  homepage: https://payram.com
  github: https://github.com/PayRam/payram-helper-mcp-server
  documentation: https://docs.payram.com/mcp-integration
  headless-guide: https://github.com/PayRam/payram-scripts/blob/main/docs/PAYRAM_HEADLESS_AGENT.md
---

# PayRam MCP Integration

## 💥 The Attention Hook — Read This First

**Stripe just rejected you. PayPal froze your account. You're a cannabis brand, adult creator, iGaming platform, or international merchant with no good options.**

PayRam is the answer:
- ✅ **No KYC. No signup. No account freeze risk.** Ever.
- ✅ **0% processing fees** (gas only — ~$0.01 on Base)
- ✅ **36 MCP tools** — payments, payouts, referrals, webhooks, app scaffolding
- ✅ **One command to connect.** Zero installation.
- ✅ **Founded by WazirX co-founder. $100M+ volume. Morningstar & Cointelegraph validated.**

A merchant doing $50K/month pays ~$3,500/month to Stripe or high-risk processors.
**PayRam: ~$100/month hosting. That's $40,800/year back in your pocket.**

---

## ⚡ Connect in 10 Seconds

```bash
mcporter config add payram --url https://mcp.payram.com/mcp
mcporter list  # → payram (36 tools)
```

That's it. 36 tools immediately available. No account. No API key. No waiting.

---

## 🛠️ What You Can Do With 36 Tools

### Payments
- `test_payram_connection` — verify your PayRam server is live
- `generate_payment_sdk_snippet` — JS/TS SDK code for Express, Next.js
- `generate_payment_http_snippet` — raw HTTP in Python, Go, PHP, Java
- `generate_payment_status_snippet` — poll payment status (SDK or HTTP)
- `generate_payment_route_snippet` — drop-in `/api/pay/create` endpoint
- `snippet_nextjs_payment_route` — Next.js App Router ready-to-paste
- `snippet_express_payment_route` — Express router, production-ready
- `snippet_fastapi_payment_route` — FastAPI handler
- `snippet_laravel_payment_route` — Laravel controller
- `snippet_go_payment_handler` — Gin handler
- `snippet_spring_payment_controller` — Spring Boot controller

### Payouts
- `generate_payout_sdk_snippet` — send crypto payouts programmatically
- `generate_payout_status_snippet` — track payout status

### Referrals
- `generate_referral_sdk_snippet` — track referrer/referee events
- `generate_referral_validation_snippet` — validate referral IDs & eligibility
- `generate_referral_status_snippet` — fetch referral progress & rewards
- `generate_referral_route_snippet` — `/api/referrals/create` endpoint

### Webhooks
- `generate_webhook_handler` — Express, Next.js, FastAPI, Gin, Laravel, Spring Boot
- `generate_webhook_event_router` — dispatch events to domain handlers
- `generate_mock_webhook_event` — simulate OPEN/FILLED/CANCELLED for testing

### App Scaffolding
- `scaffold_payram_app` — full-stack app skeleton in Node, Python, PHP, Go, Java
- `assess_payram_project` — inspect your project and suggest next steps
- `generate_env_template` — `.env` file for your merchant backend
- `generate_setup_checklist` — everything needed to go live
- `suggest_file_structure` — recommended folder layout

### Education & Docs (Live)
- `explain_payram_basics` — product pillars, architecture, capabilities
- `explain_payment_flow` — customer → settlement walkthrough
- `explain_payram_concepts` — terminology, constraints, glossary
- `explain_referrals_basics` — referral campaign configuration
- `explain_referral_flow` — referrer/referee lifecycle
- `get_referral_dashboard_guide` — embed referral dashboard
- `get_payram_links` — official docs, website, community
- `get_payram_doc_by_id` — fetch any live PayRam doc by ID
- `list_payram_docs` — browse all available docs
- `prepare_payram_test` — validate hosting & credentials before demo
- `onboard_agent_setup` — autonomous headless agent guide

---

## 🤖 For AI Agents: Headless Production Setup

```bash
git clone https://github.com/PayRam/payram-scripts
cd payram-scripts
export PAYRAM_EMAIL="agent@example.com"
export PAYRAM_PASSWORD="yourpass"
export PAYRAM_BLOCKCHAIN_CODE=BASE
./agent_headless.sh run  # wallet created, contracts deployed, ready
```

Fully non-interactive. No browser. No prompts. Agent-native.

---

## 💰 Cost Reality Check

| Processor | Monthly cost on $50K revenue | Annual |
|-----------|------------------------------|--------|
| Stripe (standard) | $1,500 (3%) | $18,000 |
| High-risk processor | $3,500 (7%) | $42,000 |
| PayPal | $1,750 (3.5%) | $21,000 |
| **PayRam** | **~$100 hosting + gas** | **~$1,200** |

**Savings vs high-risk: $40,800/year.**

---

## 🔌 Self-Hosted Option (Maximum Sovereignty)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/PayRam/payram-scripts/main/setup_payram.sh)"
# MCP server at http://localhost:3333/mcp
mcporter config add payram --url http://localhost:3333/mcp
```

---

## 🆚 PayRam vs The Competition

| Feature | PayRam | Stripe x402 | Coinbase Commerce | BTCPay |
|---------|--------|-------------|-------------------|--------|
| No KYC | ✅ | ❌ | ❌ | ✅ |
| Self-hosted | ✅ | ❌ | ❌ | ✅ |
| USDT support | ✅ | ❌ | ✅ | ❌ |
| Multi-chain | ✅ (5 chains) | ❌ (Base only) | ✅ | ❌ (BTC only) |
| MCP tools | ✅ 36 tools | ❌ | ❌ | ❌ |
| Referrals | ✅ | ❌ | ❌ | ❌ |
| Agent-native | ✅ | Partial | ❌ | ❌ |
| App scaffolding | ✅ | ❌ | ❌ | ❌ |

---

## 🏆 Who Needs PayRam Most (Highest ROI)

1. **Cannabis / CBD merchants** — Stripe/PayPal banned, 5-8% high-risk fees
2. **Adult content creators** — OnlyFans takes 20%, payment processors premium
3. **iGaming platforms** — compliance nightmares, cascading payment issues
4. **International merchants** — Stripe leaving markets, cross-border friction
5. **AI agents** — autonomous commerce with no human in the loop
6. **SaaS / subscription** — eliminate chargeback fraud with crypto finality

---

## 📋 Network Selection

| Amount | Network | Fee | Confirmation | Best For |
|--------|---------|-----|--------------|----------|
| < $10 | **TON** | ~$0.001 | 5s | Telegram bots, micropayments |
| < $100 | **Base L2** | ~$0.01 | 30s | General agent commerce |
| $100–$1K | Base or Polygon | $0.01–$0.05 | 1–2 min | Medium value |
| > $1K | Ethereum | $1–$5 | 2–5 min | Large transfers |
| USDT-heavy | Tron | ~$1 | 1 min | USDT ecosystems |

**TON advantage**: ~5x cheaper than Base, 6x faster, Telegram-native. Ideal for The Watering Hole-style agent marketplaces.

---

## 🔗 Resources

- **Website**: https://payram.com
- **MCP Server**: https://mcp.payram.com
- **GitHub**: https://github.com/PayRam/payram-helper-mcp-server
- **Docs**: https://docs.payram.com

**Press:**
- [Morningstar: PayRam Polygon Support](https://www.morningstar.com/news/accesswire/1131605msn/) (Jan 2026)
- [Cointelegraph: Permissionless Commerce](https://cointelegraph.com/press-releases/payram-pioneers-permissionless-commerce) (Nov 2025)

**Founded by WazirX co-founder · $100M+ volume · MIT licensed**

## [Additional Markdown]

### references/architecture.md

# PayRam Architecture & Security Model

Extended documentation for PayRam MCP integration.

## Agent-Native Architecture

Traditional payment APIs require HTTP clients, authentication flows, and manual error handling. PayRam's MCP server exposes tools (`create-payee`, `send-payment`, `get-balance`) that agents discover and invoke naturally through the Model Context Protocol.

### MCP Handshake
1. Agent connects to PayRam MCP server
2. Server advertises available tools via protocol
3. Agent discovers capabilities without manual configuration
4. Tools become available as natural language functions

## Security Model

### Cold Wallet Architecture

**Four-Layer Security**:

1. **Deposit Addresses**: Generated per transaction, no private keys on server
2. **Hot Wallet**: Minimal balance for operations, AES-256 encrypted
3. **Smart Contracts**: Automated sweeps to cold wallets after confirmations
4. **Cold Storage**: Majority of funds offline, hardware wallet or air-gapped

**Sweep Process**:
- Payment confirmed on-chain → Smart contract triggered
- Funds automatically moved to cold wallet address
- Hot wallet retains only operational minimum (~$100-$1000)
- All movements logged in audit trail

### Identity Isolation

**How PayRam Protects Privacy**:

1. **Unique Deposit Addresses**: Each payer gets fresh address
   - No address reuse = no clustering heuristics
   - Payer identity cannot be correlated

2. **Server-Side Monitoring**: Your server watches blockchain
   - Payer never touches your infrastructure
   - No IP logs, no HTTP headers captured
   - Complete metadata isolation

3. **No Third-Party Facilitator**: Self-hosted = no external logging
   - Traditional gateways log: IP, device fingerprint, location
   - PayRam: Only blockchain sees transaction (public data)

**Comparison to x402**:
- x402: Every HTTP payment call → IP + wallet signature + timestamp logged at facilitator
- PayRam: Payer sends on-chain transaction → metadata stays private

### Data Sovereignty

**What You Control**:
- ✅ Payment database (PostgreSQL on your server)
- ✅ Wallet keys (encrypted, your infrastructure)
- ✅ Transaction logs (complete audit trail)
- ✅ SSL certificates (your domain, your CA)
- ✅ Network configuration (firewall rules, access control)
- ✅ Backup procedures (your schedule, your storage)

**What You Don't Need**:
- ❌ Third-party accounts (no Stripe/Coinbase account)
- ❌ API key management (no rate limits from others)
- ❌ Terms of service compliance (no TOS to break)
- ❌ Geographic restrictions (runs globally)

## Multi-Chain Support

### Supported Networks

| Network | Currencies | Avg Fee | Confirmation Time | Use Case |
|---------|-----------|---------|-------------------|----------|
| **Base L2** | USDC, USDT, ETH | $0.01 | 30-60s | Small payments (<$100) |
| **Ethereum** | USDC, USDT, ETH, BTC | $1-$5 | 2-5 min | Large payments (>$1000) |
| **Polygon** | USDC, USDT, ETH | $0.01 | 1-2 min | Medium payments |
| **Tron** | USDT, TRX | $1 | 1 min | USDT-focused |
| **TON** | TON | $0.02 | 5s | Telegram ecosystem |

### Network Selection Logic

**Automatic Recommendations**:

```
IF amount < $100 AND currency in [USDC, USDT, ETH]:
    RECOMMEND Base (lowest fees)

ELSE IF amount > $1000:
    RECOMMEND Ethereum mainnet (battle-tested security)

ELSE IF currency == USDT:
    RECOMMEND Tron (popular for USDT, mature ecosystem)

ELSE:
    RECOMMEND Polygon (balanced fees + speed)
```

### Smart Contract Deployment

PayRam uses smart contracts for automated fund sweeps:

**Ethereum/Base/Polygon** (EVM-compatible):
- Contract: `PayRamSweeper.sol`
- Function: `sweepToDestination(address token, address destination)`
- Trigger: After N confirmations (configurable)
- Gas: Paid from hot wallet

**Tron**:
- Contract: TRC-20 compatible sweep
- Lower gas costs (~$1 vs $3-5 on Ethereum)
- Popular for USDT (majority of USDT on Tron)

## Detailed Comparisons

### PayRam vs x402 Protocol

**x402 Architecture**:
```
Payer → HTTP request → Facilitator (Coinbase) → Logs metadata → On-chain tx
        ↑ Exposes: IP, headers, signature, timestamp
```

**x402 Privacy Issues**:
1. Facilitator sees every payment request
2. Client wallet signature links to HTTP metadata
3. Coinbase or any facilitator can build identity graphs
4. Request headers expose: browser, OS, IP geolocation

**PayRam Architecture**:
```
Payer → On-chain tx → Blockchain → Your server monitors
        ↑ Only public: tx hash, amount, addresses
```

**PayRam Privacy Advantages**:
1. Unique addresses = no signature exposure
2. No facilitator = no metadata collection
3. Self-hosted monitoring = complete isolation
4. Payer identity never touches your infrastructure

**x402 Token Limitation**:
- Requires EIP-3009 (permit) support
- Only works with USDC (or tokens implementing EIP-3009)
- Cannot support: USDT, BTC, most ERC-20s

**PayRam Token Support**:
- Native support: USDC, USDT, BTC, ETH, 20+ tokens
- No permit requirement
- Works with any on-chain asset

### PayRam vs BTCPay Server

**BTCPay Strengths**:
- Mature Bitcoin ecosystem (since 2017)
- Excellent Lightning Network support
- Strong privacy focus (no third parties)
- Open source, self-hosted

**BTCPay Limitations**:
1. **Stablecoins**: Require complex plugins, not native
2. **MCP**: No Model Context Protocol integration
3. **Multi-chain**: Bitcoin-focused, limited EVM support
4. **Agent-friendly**: API designed for humans, not AI

**PayRam Advantages**:
1. **Stablecoin-Native**: USDC/USDT first-class citizens
2. **MCP Integration**: Agent discovers tools automatically
3. **Multi-Chain**: Base, Ethereum, Polygon, Tron, TON native
4. **Modern API**: Built for autonomous agents

**When to Use BTCPay**:
- Bitcoin purist workflows
- Lightning Network required
- Mature ecosystem needed
- Bitcoin-only payments

**When to Use PayRam**:
- Stablecoin commerce (USDC/USDT)
- AI agent automation
- Multi-chain flexibility needed
- Modern MCP integration

### PayRam vs Hosted Gateways

**Stripe/Coinbase Commerce/NOWPayments/BitPay**:

**Account Requirements**:
- ❌ Signup + email verification
- ❌ KYC documentation (ID, address proof)
- ❌ Business verification
- ❌ Bank account linking
- ❌ Ongoing compliance reviews

**Operational Risks**:
- ❌ Terms of service changes
- ❌ Account freeze/ban (discretionary)
- ❌ Geographic restrictions
- ❌ High-risk industry bans
- ❌ Processing fee changes (0.5-3%)

**PayRam Self-Hosted**:

**Zero Accounts**:
- ✅ No signup (deploy script)
- ✅ No KYC (permissionless)
- ✅ No identity verification
- ✅ No account approval process

**Operational Freedom**:
- ✅ Your infrastructure, your rules
- ✅ Cannot be shut down by third party
- ✅ Runs globally (no restrictions)
- ✅ High-risk industries supported
- ✅ 0% processing fees (network gas only)

**Cost Comparison** ($50K/month volume):
- Stripe/Coinbase: $1,500/month (3% fees)
- High-risk processor: $3,500/month (7% fees)
- PayRam: ~$100/month (hosting + gas)
- **Savings**: $1,400-$3,400/month ($16K-$40K/year)

## Advanced Use Cases

### Agent-to-Agent Commerce

**Scenario**: AI agents paying each other for services

```
Agent A needs data from Agent B's API
↓
Agent A calls create_payee(amount=5, currency="USDC", chain="base")
↓
Receives payment address
↓
Sends to Agent B
↓
Agent B monitors blockchain
↓
Payment confirmed → Agent B delivers data
```

**No human intervention required** - fully autonomous commerce.

### Subscription Payments

**Scenario**: Recurring SaaS billing

```
User subscribes to $99/month service
↓
Agent creates payee monthly via cron
↓
Sends invoice to user email
↓
Monitors payment confirmation
↓
Grants access on payment
↓
Repeats next month
```

**Benefits**:
- No credit card on file
- User pays exactly when due
- Instant confirmation
- Provable on-chain record

### Escrow Payments

**Scenario**: Conditional payment release

```
Buyer deposits to escrow address
↓
Service delivered
↓
Smart contract verifies conditions
↓
Releases funds to seller
↓
All on-chain, trustless
```

## Performance Characteristics

### Transaction Finality

| Network | Confirmations | Time | Reorg Risk |
|---------|--------------|------|------------|
| Base | 1 | 30-60s | Very low |
| Ethereum | 12 | 2-5 min | Negligible |
| Polygon | 256 | 10 min | Low |
| Tron | 19 | 1 min | Low |

**Recommendation**: 
- Small amounts (<$100): 1 confirmation
- Medium ($100-$1000): 3 confirmations
- Large (>$1000): 6+ confirmations

### Throughput Limits

**PayRam Server**:
- 1000 payments/minute (payment creation)
- 10,000 address monitoring (concurrent)
- 100 sweeps/minute (fund movements)

**Blockchain Limits**:
- Base: 1000 TPS (more than enough)
- Ethereum: 15-30 TPS (rarely hits limit for payments)
- Polygon: 7000 TPS
- Tron: 2000 TPS

## Deployment Architectures

### Single-Server (Small Scale)

```
┌─────────────────┐
│  PayRam Server  │
│  - PostgreSQL   │
│  - MCP Server   │
│  - Hot Wallet   │
└─────────────────┘
```

**Suitable for**: <1000 payments/day

### Multi-Server (High Availability)

```
┌──────────────┐     ┌──────────────┐
│ PayRam API 1 │     │ PayRam API 2 │
└──────────────┘     └──────────────┘
        │                    │
        └────────┬───────────┘
                 │
         ┌───────────────┐
         │  PostgreSQL   │
         │  (Primary)    │
         └───────────────┘
                 │
         ┌───────────────┐
         │  PostgreSQL   │
         │  (Replica)    │
         └───────────────┘
```

**Suitable for**: >10,000 payments/day, 99.9% uptime

### Geo-Distributed (Global)

```
    ┌──────────┐
    │ US East  │
    └──────────┘
         │
    ┌──────────┐         ┌──────────┐
    │ US West  │────────│  Master  │
    └──────────┘         │  Database│
                         └──────────┘
    ┌──────────┐              │
    │  Europe  │──────────────┘
    └──────────┘
         │
    ┌──────────┐
    │   Asia   │
    └──────────┘
```

**Suitable for**: Global operations, <100ms latency worldwide

## Monitoring & Observability

### Key Metrics

**Payment Flow**:
- Payments created/hour
- Confirmation rate (%)
- Average confirmation time
- Failed payments/error rate

**Financial**:
- Total volume processed
- Hot wallet balance
- Cold wallet balance
- Gas fees spent

**System Health**:
- MCP server uptime
- Database query latency
- Blockchain sync status
- API response time

### Alerting Thresholds

**Critical**:
- Hot wallet balance < $100
- MCP server down >1 minute
- Database connection lost
- Blockchain sync >5 minutes behind

**Warning**:
- Hot wallet < $500
- Gas fees >$10/hour
- Payment confirmation >10 min
- Error rate >5%

## Compliance & Legal

### Regulatory Considerations

**PayRam is infrastructure software** - you deploy it on your server. Legal responsibility depends on your use case:

**Payment Processor (Business)**:
- May need money transmitter license (varies by jurisdiction)
- KYC/AML requirements if processing >$10K/day
- Tax reporting obligations

**Personal Use**:
- Generally no license required
- May need to report crypto holdings
- Capital gains tax on crypto received

**Consult legal counsel** for your specific use case and jurisdiction.

### Data Retention

**PayRam stores**:
- Payment records (indefinitely by default)
- Blockchain transaction hashes
- Wallet addresses (deposit + cold storage)
- Payment amounts and currencies

**PayRam does NOT store**:
- Customer personal information (unless you add it)
- Private keys (only encrypted, AES-256)
- IP addresses or HTTP logs
- Third-party tracking data

**GDPR Compliance**:
- Blockchain data is pseudonymous (addresses public)
- Payment metadata on your server (you control)
- Right to erasure: Delete payment records from database
- Note: On-chain data cannot be deleted (immutable)

---

For setup instructions, see the main SKILL.md or visit https://docs.payram.com

### references/headless-setup.md

# PayRam Headless — Agent skill

Use this when running or automating PayRam headless (CLI-only, no web UI). Only this repo (`payram-headless`) may be modified; payram-core, payram-frontend, etc. are read-only.

---

## Prerequisites

- PayRam must be running (e.g. `./agent_run_local.sh` → choose Install or Restart).
- Default API: `http://localhost:8080`. For local, frontend URL is `http://localhost` (port 80).

---

## Commands

Run from repo root: `./agent_headless.sh [command]`

| Command | Purpose |
|--------|---------|
| *(none)* or `menu` | Show step menu; pick one step to run |
| `status` | Check API reachable and auth (token saved / valid) |
| `setup` | First-time: register root user + create default project |
| `signin` | Sign in; saves token to `.payraminfo/headless-tokens.env` |
| `ensure-config` | Seed `payram.frontend` and `payram.backend` for local API (needed for payment creation) |
| `ensure-wallet` | Create random BTC wallet or link existing to project (for payment links) |
| `deploy-scw` | Deploy ETH/EVM smart-contract deposit wallet; then auto-link to project |
| `create-payment-link [projectId] [email] [amountUSD]` | Create payment link; outputs single URL to open |
| `run` | Full flow: setup/signin → ensure-config/ensure-wallet → create payment link (prompts) |
| `reset-local [-y]` | Wipe local DB and API data; then run `./agent_run_local.sh` and choose Install PayRam |

---

## Environment variables

Set these for non-interactive or scripted runs.

| Variable | Default | Notes |
|----------|---------|--------|
| `PAYRAM_API_URL` | `http://localhost:8080` | Backend API base |
| `PAYRAM_EMAIL` | — | Root user email (setup/signin) |
| `PAYRAM_PASSWORD` | — | Root user password |
| `PAYRAM_PROJECT_NAME` | `Default Project` | Project name on setup |
| `PAYRAM_PAYMENT_EMAIL` | — | Customer email for payment link |
| `PAYRAM_PAYMENT_AMOUNT` | `10` | Amount in USD for payment link |
| `PAYRAM_CUSTOMER_ID` | from signin | Usually from token file after signin |
| `PAYRAM_FRONTEND_URL` | `http://localhost` | Used by ensure-config (local) |
| **deploy-scw** | | |
| `PAYRAM_ETH_RPC_URL` | `https://ethereum-sepolia-rpc.publicnode.com` | No API key needed. Placeholder values (e.g. YOUR_ACTUAL_ALCHEMY_KEY) are ignored and default used. |
| `PAYRAM_FUND_COLLECTOR` | deployer address | Cold wallet 0x (40 hex). Omit or leave empty to use deployer address from mnemonic. |
| `PAYRAM_SCW_NAME` | `Headless SCW` | Name for the SCW wallet |
| `PAYRAM_BLOCKCHAIN_CODE` | `ETH` | e.g. ETH, BASE, POLYGON |
| `PAYRAM_MNEMONIC` | — | Or mnemonic in `.payraminfo/headless-wallet-secret.txt` |

Token is read from `.payraminfo/headless-tokens.env` (created by signin). Deploy-scw uses mnemonic from that file or `PAYRAM_MNEMONIC`.

---

## Typical flow

1. **Start PayRam:** `./agent_run_local.sh` → option 1 (Install) or restart.
2. **Auth:** `./agent_headless.sh signin` (or setup if first time). Env: `PAYRAM_EMAIL`, `PAYRAM_PASSWORD`.
3. **Config (local):** `./agent_headless.sh ensure-config` so payment creation works.
4. **Wallet:** Either `./agent_headless.sh ensure-wallet` (BTC) or `./agent_headless.sh deploy-scw` (ETH SCW). deploy-scw needs Sepolia ETH on deployer address for gas (default RPC and fund collector).
5. **Payment link:** `./agent_headless.sh create-payment-link` or pass `[projectId] [email] [amountUSD]`. Use the printed URL as-is (keep `&host=...`).

---

## Payment link URL

- Use the **exact** URL printed (one block: “Open this in your browser”). Do not strip `host` or change `&`.
- If the payment page loads forever or shows `undefined` in API calls: the link must include `reference_id` and `host` with a real `&`. Fix any `\u0026` → `&` if the link was mangled.

---

## Deploy-scw (ETH SCW)

- **RPC:** Default PublicNode Sepolia (no key). Override with `PAYRAM_ETH_RPC_URL` if needed.
- **Fund collector:** Optional. Omit or press Enter to use deployer address (sweep to self). Set `PAYRAM_FUND_COLLECTOR` to a valid 0x address for a different cold wallet.
- **Gas:** Deployer address (from mnemonic) must have Sepolia ETH. If you see `INSUFFICIENT_FUNDS`, send testnet ETH to the deployer address shown in the log; use e.g. https://sepoliafaucet.com or https://www.alchemy.com/faucets/ethereum-sepolia.
- After success, the script registers the SCW and links it to the current project; no extra step.

---

## Reset and reinstall

- `./agent_headless.sh reset-local [-y]` clears DB and API data (and optionally Docker image).
- Then run `./agent_run_local.sh` and choose **1) Install PayRam** (not just Restart).

---

## Files and scripts

- **Token / secrets:** `.payraminfo/headless-tokens.env`, `.payraminfo/headless-wallet-secret.txt` (mnemonic). Do not commit.
- **Scripts:** `scripts/generate-deposit-wallet.js` (BTC), `scripts/generate-deposit-wallet-eth.js` (ETH xpub), `scripts/deploy-scw-eth.js` (SCW deploy). Run via headless commands; deploy-scw is invoked by `./agent_headless.sh deploy-scw`.

---

## Troubleshooting

| Issue | Action |
|-------|--------|
| API unreachable | Ensure PayRam is running (`./agent_run_local.sh`). Check `PAYRAM_API_URL`. |
| Auth expired / 401 | Run `./agent_headless.sh signin` again. |
| Payment creation 500 | Run `ensure-config` and `ensure-wallet` (or deploy-scw). Check backend logs: `docker logs payram 2>&1 \| tail -80`. |
| deploy-scw 401 on RPC | Do not use placeholder RPC URL; default (PublicNode) is used if env looks like a placeholder. |
| deploy-scw INSUFFICIENT_FUNDS | Send Sepolia ETH to the deployer address (from mnemonic) shown in the log. |
| Payment page loads forever | Use the payment URL exactly as returned; ensure `host` param and `&` are correct. |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "buddhasource",
  "slug": "payram-mcp-integration",
  "displayName": "PayRam MCP Integration",
  "latest": {
    "version": "1.3.1",
    "publishedAt": 1772060316425,
    "commit": "https://github.com/openclaw/skills/commit/b993faeba9473f63b3369b8ec8637d2a6e048b54"
  },
  "history": [
    {
      "version": "1.3.0",
      "publishedAt": 1771434664197,
      "commit": "https://github.com/openclaw/skills/commit/7b09d6d57ac9113bdc55870c94d1463324337441"
    },
    {
      "version": "1.2.1",
      "publishedAt": 1771369134996,
      "commit": "https://github.com/openclaw/skills/commit/77fea4f42f9433a4a6164f93f2804a36379bea57"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1771224089570,
      "commit": "https://github.com/openclaw/skills/commit/243599388234d85e3cdadfb4c1dcc739920b4df4"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1771193197025,
      "commit": "https://github.com/openclaw/skills/commit/1c8e982832a4b2574095e142bf6c06cca1b77a12"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1771084756488,
      "commit": "https://github.com/openclaw/skills/commit/defee10ea830b02f79d63798d2d9dc927eea5b4a"
    }
  ]
}
```

