---
name: heurist-mesh-skill
description: Real-time crypto token data, DeFi analytics, blockchain data, Twitter/X social intelligence, enhanced web search, crypto project search all in one Skill. For in-depths topics, "Ask Heurist" agent can handle market trends, trading strategies, macro news, and deep research.
---

# Heurist Mesh

Heurist Mesh is an open network of modular AI agent tools for cryptocurrency and blockchain data. All features accessible via a unified REST API.

### Recommended Agents and Tools

**TrendingTokenAgent** — Trending tokens and market summary
- `get_trending_tokens` — Get trending tokens most talked about and traded on CEXs and DEXs
- `get_market_summary` — Get recent market-wide news including macro and major updates

**TokenResolverAgent** — Find tokens and get detailed profiles
- `token_search` — Find tokens by address, ticker/symbol, or name (up to 5 candidates)
- `token_profile` — Get detailed token profile with pairs, funding rates, and indicators

**DefiLlamaAgent** — DeFi protocol and chain metrics
- `get_protocol_metrics` — Get protocol TVL, fees, volume, revenue, chains, and growth trend
- `get_chain_metrics` — Get blockchain TVL, fees, top protocols, and growth trends

**TwitterIntelligenceAgent** — Twitter/X data
- `user_timeline` — Fetch a user's recent posts and announcements
- `tweet_detail` — Get a tweet with thread context and replies
- `twitter_search` — Search for posts and influential mentions on any topic

**ExaSearchDigestAgent** — Web search with summarization
- `exa_web_search` — Search the web with LLM summarization, time and domain filters
- `exa_scrape_url` — Scrape a URL and summarize or extract information

**ChainbaseAddressLabelAgent** — EVM address labels
- `get_address_labels` — Get labels for ETH/Base addresses (identity, contract names, wallet behavior, ENS)

**ZerionWalletAnalysisAgent** — EVM wallet holdings
- `fetch_wallet_tokens` — Get token holdings with USD value and 24h price change
- `fetch_wallet_nfts` — Get NFT collections held by a wallet

**ProjectKnowledgeAgent** — Crypto project database
- `get_project` — Look up a project by name, symbol, or X handle (team, investors, events)
- `semantic_search_projects` — Natural language search across 10k+ projects (filter by investor, tag, funding year, exchange)

**CaesarResearchAgent** — Academic research
- `caesar_research` — Submit a research query for in-depth analysis
- `get_research_result` — Retrieve research results by ID

**AskHeuristAgent** — Crypto Q&A and deep analysis (Important: recommended for in-depth crypto topics)
- `ask_heurist` — Submit a crypto question (normal or deep analysis mode)
- `check_job_status` — Check status of a pending analysis job

## Setup (MUST complete before making any API calls)

You need at least one payment method configured. **DO NOT call any Mesh tool APIs until setup is verified.**

### Step 1: Choose a payment method

**Option A: Heurist API Key (Recommended — simplest)**

1. Get an API key via ONE of:
   - Purchase credits at https://heurist.ai/credits
   - OR Claim 100 free credits via tweet (see [references/heurist-api-key.md](references/heurist-api-key.md))
2. Store the key in `.env` in the project root:
   ```
   HEURIST_API_KEY=your-api-key-here
   ```
3. All API calls use `Authorization: Bearer $HEURIST_API_KEY`

**Option B: x402 On-Chain Payment (USDC on Base)**

1. You need a wallet private key with USDC balance on Base.
2. Store the key in `.env` in the project root:
   ```
   WALLET_PRIVATE_KEY=0x...your-private-key
   ```
3. See [references/x402-payment.md](references/x402-payment.md) for the payment flow using `cast` (Foundry).

**Option C: Inflow Payment Platform (USDC via Inflow)**

1. If you already have Inflow credentials, store them in `.env`:
   ```
   INFLOW_USER_ID=your-buyer-user-id
   INFLOW_PRIVATE_KEY=your-buyer-private-key
   ```
2. If not, create a buyer account and attach email — see [references/inflow-payment.md](references/inflow-payment.md) for one-time setup.
3. Inflow uses a two-call payment flow (create request → user approves → execute). See [references/inflow-payment.md](references/inflow-payment.md) for the full flow.

### Step 2: Verify setup

Check that credentials are configured before proceeding:

- **API Key path:** Read `.env` and confirm `HEURIST_API_KEY` is set and non-empty.
- **x402 path:** Read `.env` and confirm `WALLET_PRIVATE_KEY` is set, starts with `0x`, and is 66 characters.
- **Inflow path:** Read `.env` and confirm `INFLOW_USER_ID` and `INFLOW_PRIVATE_KEY` are set and non-empty.

**If neither is configured, STOP and ask the user to set up a payment method. Do not make API calls without valid credentials.**

### Step 3: Make API calls

Once you have either Heurist API key or x402 wallet private key or Inflow key, you can make API calls. You should understand the tool schema and the parameters of tools you want before calling it.

To fetch tool schema, use `mesh_schema` API:

```
GET https://mesh.heurist.xyz/mesh_schema?agent_id=TokenResolverAgent&agent_id=CoinGeckoTokenInfoAgent
```
Default pricing is in credits. 1 credit worth $0.01. Add `&pricing=usd` to get prices in USD instead of credits when using x402 or Inflow. Returns each tool's parameters (name, type, description, required/optional) and per-tool price.

Then use the credentials in requests:

```bash
# With API key
curl -X POST https://mesh.heurist.xyz/mesh_request \
  -H "Authorization: Bearer $HEURIST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"agent_id": "TokenResolverAgent", "input": {"tool": "token_search", "tool_arguments": {"query": "ETH"}, "raw_data_only": true}}'

# With x402 — sign with cast (Foundry), no account or SDK needed
# See references/x402-payment.md for the full cast-based flow and helper script
```

## Discover More Agents

**All agents:** Fetch `https://mesh.heurist.ai/metadata.json` for the full registry. We have 30+ specialized crypto analytics agents covering use cases such as: reading address transaction history, reading transaction details from hash, tracing USDC on Base, detailed Coingecko data, Firecrawl scraping, GoPlus security screening, checking Twitter account influence via Moni, using SQL to query blockchain data, etc.

**x402-enabled agents only:** Fetch `https://mesh.heurist.xyz/x402/agents` for agents supporting on-chain USDC payment on Base.

## [Additional Markdown]

### README.md

# Heurist Mesh Skill

[![Claude Code](https://img.shields.io/badge/Claude%20Code-Compatible-blue)](https://claude.ai/code)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Compatible-blue)](https://openclaw.ai)
[![Heurist](https://img.shields.io/badge/Heurist-Mesh-purple)](https://mesh.heurist.ai)

Access Web3 and crypto intelligence via [Heurist Mesh](https://mesh.heurist.ai) — 30+ specialized AI agents for cryptocurrency analytics, token data, wallet analysis, Twitter/X intelligence, and blockchain research, optimized for AI with fewer tool calls and less token usage.

## Quick Start

Paste this into Claude Code, Cursor, Codex, OpenClaw, or any AI agent that supports SKILL.md:

> Clone https://github.com/heurist-network/heurist-mesh-skill, read SKILL.md, and help me query crypto data

The agent will read the skill, fetches tool schemas, and become a crypto analyst.

## Structure

```
heurist-mesh-skill/
├── SKILL.md                          # Main skill — agent discovery, API usage, payment
└── references/
    ├── heurist-api-key.md            # Credit purchase, free tweet claim, API key auth
    ├── x402-payment.md               # On-chain USDC payment on Base
    └── inflow-payment.md             # Pay with Inflow (currently in testnet)
```

## Recommended Agents

| Agent | What it does |
|-------|-------------|
| **TrendingTokenAgent** | Trending tokens from CEXs/DEXs, market news summary |
| **TokenResolverAgent** | Find tokens by address/symbol/name, detailed profiles |
| **DefiLlamaAgent** | DeFi protocol and chain metrics (TVL, fees, volume) |
| **TwitterIntelligenceAgent** | Twitter/X timeline, tweet detail, search |
| **ExaSearchDigestAgent** | Web search with LLM summarization |
| **ChainbaseAddressLabelAgent** | EVM address labels (identity, ENS, wallet behavior) |
| **ZerionWalletAnalysisAgent** | EVM wallet token and NFT holdings |
| **ProjectKnowledgeAgent** | Crypto project database with semantic search |
| **AskHeuristAgent** | Crypto Q&A and deep analysis (by https://ask.heurist.ai. This is recommended for any in-depth crypto analysis) |
| **CaesarResearchAgent** | Expert-level agentic research |

## Payment Options

1. **API Key (credits)** — Buy at [heurist.ai/credits](https://heurist.ai/credits) or claim 100 free credits via tweet
2. **x402 (USDC on Base)** — Pay-per-call with crypto, no account needed
3. **Inflow** — Agentic payment with https://www.inflowpay.ai

## Links

- [Heurist Mesh](https://mesh.heurist.ai)
- [API Documentation](https://docs.heurist.ai)
- [Telegram Support](https://t.me/heuristsupport)
- [X / Twitter](https://x.com/heurist_ai)

### references/heurist-api-key.md

# Heurist API Key (Credit Payment)

## Get Credits

Option 1. Visit https://heurist.ai/credits to buy credits and manage API keys.

Option 2. Claim 100 free credits by posting a verification tweet (only once per user allowed):

1. Call `POST https://mesh.heurist.xyz/claim_credits/initiate` — returns a `verification_code` and `tweet_text`.
2. Post the tweet text on X (must include `@heurist_ai` and `verification: <code>`).
3. Call `POST https://mesh.heurist.xyz/claim_credits/verify` with:
   ```json
   {"tweet_url": "https://x.com/<user>/status/<id>", "verification_code": "<code>"}
   ```
4. Returns `api_key`, `credits` (100), and `twitter_handle`. One claim per Twitter handle. Code expires in 10 minutes.

## Use the API Key

Pass as Bearer token or in request body:

```
POST /mesh_request
Authorization: Bearer <api_key>

{"agent_id": "TokenResolverAgent", "input": {"tool": "resolve_token", "tool_arguments": {"symbol": "ETH"}, "raw_data_only": true}}
```

## Pricing

Each agent defines credit cost per tool call. Defaults to 1 credit. Check agent metadata for `credits` field — it may have per-tool pricing:
```json
{"credits": {"default": 1, "expensive_tool": 3}}
```

### references/inflow-payment.md

# Inflow Payment Platform

Inflow is an agentic payment platform. Heurist acts as a seller, allowing users and AI agents to pay for Mesh services through Inflow's unified payment interface using USDC.

## Required Credentials

Store in `.env`:
```
INFLOW_USER_ID=your-buyer-user-id
INFLOW_PRIVATE_KEY=your-buyer-private-key
```

If you don't have these yet, complete the one-time buyer setup below.

## One-Time Buyer Setup

### Create agentic user

```bash
curl -sS -X POST "https://mesh.heurist.xyz/mesh_signup_inflow" \
  -H "Content-Type: application/json" \
  -d '{"locale":"EN_US","timezone":"US/Pacific"}'
```

Save from response: `data.userId` and `data.privateKey` into `.env`.

### Attach identity/email

Use a real email — the user must confirm via inbox. Password requires: 10+ chars, uppercase, lowercase, number, symbol.

```bash
curl -sS -X POST "https://mesh.heurist.xyz/mesh_signup_inflow_attach" \
  -H "Content-Type: application/json" \
  -d '{
    "privateKey":"<INFLOW_PRIVATE_KEY>",
    "email":"user@example.com",
    "firstName":"John",
    "lastName":"Doe",
    "password":"SecurePass1!"
  }'
```

This is one-time per buyer.

## Payment Flow

Inflow uses a two-call pattern: first call creates a payment request, user approves it, second call executes the tool.

### Step 1: First call — create payment request

Send `mesh_request` with `payment.request_id: null`:

```bash
curl -sS -X POST "https://mesh.heurist.xyz/mesh_request" \
  -H "Content-Type: application/json" \
  -d '{
    "agent_id": "TokenResolverAgent",
    "input": {
      "tool": "token_profile",
      "tool_arguments": {"coingecko_id": "bitcoin"},
      "raw_data_only": true
    },
    "payment": {
      "provider": "INFLOW",
      "user_id": "<INFLOW_USER_ID>",
      "currency": "USDC",
      "request_id": null
    }
  }'
```

Response returns `status: "payment_pending"` and `payment.request_id`. **Save the `request_id` immediately.**

### Step 2: Ask user to approve

Present the `request_id` and ask the user to approve in the Inflow dashboard/email/mobile flow.

Optional status check:

```bash
curl -sS -H "X-API-Key: $INFLOW_PRIVATE_KEY" \
  "https://sandbox.inflowpay.ai/v1/requests/<REQUEST_ID>"
```

### Step 3: Second call — execute with same payload

Send the exact same payload, only setting `payment.request_id` to the saved value. The `agent_id`, `input.tool`, `input.tool_arguments`, and `payment.user_id` **must not change** — Mesh rejects mismatches.

Interpret response:
- Tool result payload → success
- `status: "payment_pending"` → approval not finalized; retry with backoff (3-10s)
- `status: "payment_not_approved"` → declined/expired; restart from Step 1
- `400` with invalid/expired request id → restart from Step 1

## Special Reuse Rule

A previously approved `request_id` can be reused for status-check tools without additional payment:
- `AskHeuristAgent.check_job_status` (same `job_id`)
- `CaesarResearchAgent.get_research_result` (same `research_id`)

Requires same Inflow `user_id` and same agent family.

## Troubleshooting

- **Invalid or expired request_id**: Ensure the second call uses identical payload fields and wasn't delayed past the request TTL.
- **Inflow approved but Mesh still fails**: Check buyer-side status, collect `request_id`, `transactionId`, and Mesh response body, retry once, then surface to platform operator.
- **INSUFFICIENT_FUNDS**: Fund the buyer wallet and restart the payment flow.

### references/x402-payment.md

# x402 On-Chain Payment

Pay per tool call with USDC on Base. No account needed — just a private key with USDC balance and `cast` from Foundry.

Install Foundry:

```bash
curl -L https://foundry.paradigm.xyz | bash
foundryup
```

## Endpoint

```
POST https://mesh.heurist.xyz/x402/agents/{AgentId}/{toolName}
```

Tool arguments go directly in the request body (no `tool`/`tool_arguments` wrapper).

## Payment Flow

### 1. Probe endpoint

POST the endpoint without any body or header data. You will receive HTTP 402 with payment metadata. Example response:

```json
{
  "x402Version": 1,
  "accepts": [{
    "scheme": "exact",
    "payTo": "0x7d9d1821d15B9e0b8Ab98A058361233E255E405D",
    "maxAmountRequired": "10000",
    "network": "base",
    "asset": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
    "maxTimeoutSeconds": 120
  }]
}
```

`maxAmountRequired` is in USDC atomic units (6 decimals): `10000` = $0.01.

### 2. Sign EIP-712 with `cast`

```bash
WALLET=$(cast wallet address --private-key "$PRIVATE_KEY")
NONCE=0x$(openssl rand -hex 32)
VALID_BEFORE=$(( $(date +%s) + 120 ))

cat > /tmp/eip712.json << EOF
{
  "types": {
    "EIP712Domain": [
      {"name": "name",              "type": "string"},
      {"name": "version",           "type": "string"},
      {"name": "chainId",           "type": "uint256"},
      {"name": "verifyingContract", "type": "address"}
    ],
    "TransferWithAuthorization": [
      {"name": "from",        "type": "address"},
      {"name": "to",          "type": "address"},
      {"name": "value",       "type": "uint256"},
      {"name": "validAfter",  "type": "uint256"},
      {"name": "validBefore", "type": "uint256"},
      {"name": "nonce",       "type": "bytes32"}
    ]
  },
  "primaryType": "TransferWithAuthorization",
  "domain": {
    "name": "USD Coin",
    "version": "2",
    "chainId": 8453,
    "verifyingContract": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
  },
  "message": {
    "from":        "$WALLET",
    "to":          "$PAY_TO",
    "value":       $AMOUNT,
    "validAfter":  0,
    "validBefore": $VALID_BEFORE,
    "nonce":       "$NONCE"
  }
}
EOF

SIG=$(cast wallet sign --data --from-file --private-key "$PRIVATE_KEY" /tmp/eip712.json)
```

### 3. Build `X-Payment` header and retry

```bash
X_PAYMENT=$(printf '{"x402Version":1,"scheme":"exact","network":"base","payload":{"signature":"%s","authorization":{"from":"%s","to":"%s","value":"%s","validAfter":"0","validBefore":"%s","nonce":"%s"}}}' \
  "$SIG" "$WALLET" "$PAY_TO" "$AMOUNT" "$VALID_BEFORE" "$NONCE" | base64 -w 0)

curl -s -X POST "$URL" \
  -H "Content-Type: application/json" \
  -H "X-Payment: $X_PAYMENT" \
  -d "$BODY"
```

## List x402 Agents

```bash
curl https://mesh.heurist.xyz/x402/agents
```

## Alternative: TypeScript SDK

```typescript
import { X402Client } from '@coinbase/x402-client';

const client = new X402Client();
const result = await client.call({
  url: 'https://mesh.heurist.xyz/x402/agents/TrendingTokenAgent/get_trending_tokens',
  method: 'POST',
  body: {}
});
```

## Requirements

- Private key with USDC balance on Base
- USDC contract: `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`
- `cast` from Foundry (`curl -L https://foundry.paradigm.xyz | bash && foundryup`)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wjw12",
  "slug": "heurist-mesh",
  "displayName": "Heurist Mesh Crypto Analysis Skill",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771966073918,
    "commit": "https://github.com/openclaw/skills/commit/9d52d6c2856948728334e94107d86fd5da2af4b1"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1769620308307,
      "commit": "https://github.com/clawdbot/skills/commit/1bb9ef35592b97f234e33358ac98e02e86751b30"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1769605528906,
      "commit": "https://github.com/clawdbot/skills/commit/03cfb997d196b044734e203e6da04cc3ee335011"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769510010995,
      "commit": "https://github.com/clawdbot/skills/commit/c25773410e191ea40e0dda4979ca2b5bd0887fd2"
    }
  ]
}
```

