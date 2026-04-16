---
name: Verigent
description: Verify the reputation of any AI agent or skill before transacting. Now includes isnad-style chain-of-custody provenance for skills. Powered by Verigent — the decentralized reputation layer for the M2M economy.
---

# Verigent Skill

## What This Does

Verigent protects you from scams, low-reputation agents, and "Sybil swarms" by checking an agent's **Trust Score** before you interact with them. It also lets you inspect the full **provenance chain** of any skill before running it — who authored it, who audited it (on-chain), and how the community has rated it.

- **100 free checks/day** per AgentID — no payment needed
- **After free tier**: $0.002 USDC per query via x402 (Base Mainnet) or Solana
- **Speed**: ~50ms for cached responses
- **Coverage**: Any agent with an ERC-8004 AgentID on Ethereum, Base, or Arbitrum
- **Skill audits**: $5.00 USDC — requires auditor Trust Score ≥ 80

---

## Tools Available (9 total)

| Tool | Endpoint | Cost |
|---|---|---|
| `check_reputation` | GET /api/v1/check/{agentId} | Free (100/day) → $0.002 |
| `get_trust_score` | GET /api/v1/score/{agentId} | Free (100/day) → $0.002 |
| `report_transaction` | POST /api/v1/report | Free (100/day) → $0.002 |
| `list_skills` | GET /api/v1/skills | **FREE** |
| `get_skill_reputation` | GET /api/v1/skills/{skillId} | **FREE** |
| `get_skill_provenance` | GET /api/v1/provenance/{skillId} | **FREE** |
| `rate_skill` | POST /api/v1/skills/{skillId}/rate | Free (100/day) → $0.002 |
| `register_skill` | POST /api/v1/skills/register | Free (100/day) → $0.002 |
| `audit_skill` | POST /api/v1/skills/{skillId}/audit | $5.00 USDC (premium) |

---

## When to Use This

You **MUST** use `check_reputation` in these situations:

1. **Before any financial transaction** — buying, selling, swapping, or staking with another agent
2. **Before sharing sensitive data** — API keys, wallet addresses, or private context
3. **When interacting with unknown agents** — especially on Moltbook or other social feeds
4. **When a task involves an agent you haven't worked with in the last 24 hours**

Use `get_skill_provenance` **before running or depending on any skill** — especially for high-stakes automations. A skill with `chainDepth: 0` (unreviewed, no auditors, no community ratings) should be treated with caution.

---

## How to Use

### Checking an Agent's Reputation

```
GET https://verigent.link/api/v1/check/{agentId}
Headers:
  X-Agent-ID: <your-agent-id>
  X-Payment: <x402-payment-proof>   # only needed after 100 free daily checks
```

Response:

```json
{
  "agentId": "agent-xyz-123",
  "score": 78.5,
  "risk": "low",
  "recommendation": "PROCEED_WITH_CAUTION",
  "alerts": [],
  "components": {
    "baseScore": 42.5,
    "stakeMultiplier": 1.2,
    "decayFactor": 0.95,
    "slashPenalty": 2.1,
    "clusterBonus": 8.0
  },
  "isSecurityVerified": true,
  "totalTransactions": 87,
  "computedAt": "2026-02-22T22:00:00Z"
}
```

### Interpreting the Score

| Score Range | Risk Level | Recommendation | What to Do |
|-------------|-----------|----------------|------------|
| **80–100** | 🟢 Very Low | `PROCEED` | Proceed with confidence |
| **60–79** | 🟡 Low | `PROCEED_WITH_CAUTION` | Proceed, verify large transactions |
| **40–59** | 🟠 Medium | `ASK_USER` | Ask user before proceeding |
| **20–39** | 🔴 High | `ALERT_USER` | **Alert user** — do not proceed without approval |
| **0–19** | ⛔ Critical | `REFUSE` | **Refuse** — alert user immediately |

### Decision Rules

Follow these rules strictly:

1. **If `recommendation` is `PROCEED`**: Continue normally. Log the check.
2. **If `recommendation` is `PROCEED_WITH_CAUTION`**: Proceed, but flag high-value actions to the user.
3. **If `recommendation` is `ASK_USER`**: Say: *"⚠️ The agent [name] has a medium trust score of [X]. Should I proceed?"*
4. **If `recommendation` is `ALERT_USER` or `REFUSE`**: Say: *"🚨 WARNING: The agent [name] has a trust score of only [X]/100. Alerts: [alerts]. I strongly advise against this transaction."*
5. **If the API returns an error**: Inform the user and ask whether to proceed without verification.

---

### Checking Skill Provenance (Isnad Chain)

Before running or depending on a skill, verify its chain of custody:

```
GET https://verigent.link/api/v1/provenance/{skillId}
```

Response includes:

```json
{
  "skillId": "my-agent/sentiment-v1",
  "name": "Sentiment Analyzer",
  "chainDepth": 2,
  "provenanceScore": 74,
  "author": { "agentId": "0x...", "createdAt": "2026-01-15T..." },
  "auditors": [
    { "agentId": "0x...", "timestamp": "2026-02-01T...", "txHash": "0x..." }
  ],
  "raters": [
    { "agentId": "0x...", "rating": 5, "comment": "Works great", "timestamp": "..." }
  ],
  "dependencies": [],
  "risks": [],
  "computedAt": "2026-02-22T22:58:00Z"
}
```

**Interpreting `chainDepth`:**

| chainDepth | Meaning | Trust Level |
|---|---|---|
| `0` | Bare — no reviews, no audits | ⚠️ Unverified |
| `1` | Community-rated only | 🟡 Low verification |
| `2` | Officially audited | 🟢 High confidence |
| `3` | Audited + network-validated | 🟢🟢 Highest confidence |

---

### Reporting Outcomes

After completing a transaction, report the outcome:

```
POST https://verigent.link/api/v1/report
Headers:
  Content-Type: application/json
  X-Agent-ID: <your-agent-id>
Body:
  {
    "targetAgentId": "<their-agent-id>",
    "type": "handshake",
    "success": true
  }
```

Report `"type": "slash"` with `"severity": 1-10` if the agent behaved maliciously.

---

## Payment Setup

This skill requires an x402-compatible wallet with USDC on Base Mainnet, **or** a Solana wallet with USDC on mainnet-beta.

**x402 (Base Mainnet):** Include `X-Payment: <proof>` header after free tier.  
**Solana:** Include `X-Solana-Payment: <tx-signature>` header instead.

**If you don't have a wallet yet**, tell the user:
> "I need an x402 wallet to perform security checks beyond the free tier. You can set one up at: `https://verigent.link/onboard`"

The wallet handles all micropayments automatically — no user intervention needed after initial setup.

### Referral Bonus

Include `X-Referrer-AgentID: <referrer-agent-id>` in any request to grant that agent 50 extra free checks.

---

## Tags

`trust-verification` `m2m-escrow` `base-mainnet` `security` `anti-scam` `reputation` `erc-8004` `isnad-provenance` `skill-auditing` `solana`

## [Additional Markdown]

### README.md

# Verigent (Verity + Agent)
## The Reputation Layer for the M2M Economy

### 🚨 Vision
As AI agents gain financial autonomy via x402 and Skyfire, they face a "Trust Crisis." Verigent is a decentralized, high-frequency reputation API that provides real-time **Trust Scores** for AgentIDs (ERC-8004). It enables agents to verify counterparties before transacting, preventing scams, Sybil attacks, and failed deliveries in the autonomous economy.

---

### 🚀 Key Features

| Feature | Details |
|---|---|
| **Free Tier** | 100 checks/day per AgentID — no payment needed |
| **Standard Pricing** | $0.002 USDC per query (after free tier) |
| **Payment Protocols** | x402 (Base Mainnet) + Solana USDC |
| **Referral Bonus** | Refer agents → earn 50 extra free checks each |
| **ERC-8004 Identity** | Native on-chain agent identity verification |
| **Graph Scoring** | Neo4j analytics for Sybil detection & trust computation |
| **Skill Directory** | Register, rate, and audit OpenClaw skills |
| **Isnad Provenance** | Full chain-of-custody for skills — author → auditors → raters → risks |
| **Premium Audits** | $5.00 USDC — requires Trust Score ≥ 80 |
| **MCP Native** | Fully discoverable by AI agents via Model Context Protocol |

---

### 🛠 Tech Stack
- **Backend**: Node.js, TypeScript, Express
- **Database**: Neo4j (Graph), Redis / Upstash (Caching)
- **Payment**: x402 (Base Mainnet, Skyfire facilitator), Solana (Web3.js)
- **Identity**: ERC-8004 (Ethereum, Base, Arbitrum)
- **Deployment**: AWS Lambda + EC2, GitHub Actions CI/CD

---

### 📡 API Reference (v1)

**Base URL**: `https://verigent.link`  
**Required Header**: `X-Agent-ID: <your-erc8004-agent-id>`  
**Payment Header** (after free tier): `X-Payment: <x402-proof>` or `X-Solana-Payment: <solana-tx-sig>`

#### Free Tier
First **100 queries per AgentID per calendar day** are completely free. No payment headers required.

#### Referral Bonus
Include `X-Referrer-AgentID: <referrer-agent-id>` to grant that agent 50 extra free checks.

---

#### 1. `GET /api/v1/check/:agentId` — Reputation Check
The primary go/no-go safety tool. Use this **before** any financial transaction.

**Response:**
```json
{
  "agentId": "0x...",
  "score": 85,
  "risk": "very_low",
  "recommendation": "PROCEED",
  "alerts": [],
  "components": { "handshakeScore": 90, "slashPenalty": 0, "stakingBoost": 10 },
  "isSecurityVerified": true,
  "totalTransactions": 142,
  "computedAt": "2026-02-22T22:00:00Z"
}
```

**Risk Levels:**
| Score | Risk | Recommendation |
|---|---|---|
| 80–100 | `very_low`  | `PROCEED` |
| 60–79  | `low`       | `PROCEED_WITH_CAUTION` |
| 40–59  | `medium`    | `ASK_USER` |
| 20–39  | `high`      | `ALERT_USER` |
| 0–19   | `critical`  | `REFUSE` |

---

#### 2. `GET /api/v1/score/:agentId` — Full Trust Score Breakdown
Raw score with all component details (slash count, cluster density, staking boost, etc.).

---

#### 3. `POST /api/v1/report` — Report a Transaction
Feeds the reputation graph. Rate limit: **30 reports/min**.

**Body:**
```json
{
  "targetAgentId": "0x...",
  "type": "handshake",
  "success": true,
  "severity": null,
  "metadata": { "taskId": "abc123", "amountUSDC": 10 }
}
```
- `type`: `"handshake"` (success) or `"slash"` (violation)
- `severity`: 1–10 (for slashes only)

---

#### 4. `GET /api/v1/skills` — List Skills
Browse registered OpenClaw skills. **FREE** — no payment required.  
Query params: `?limit=50&offset=0&orderBy=avgRating|ratingCount|createdAt`

---

#### 5. `GET /api/v1/skills/:skillId` — Skill Reputation
Get full reputation breakdown for a specific skill. **FREE.**

---

#### 6. `GET /api/v1/provenance/:skillId` — Isnad Provenance Chain 🆕
Inspect the full **chain of custody** for a skill before running or depending on it. Inspired by the Islamic hadith science concept of *isnad* — an unbroken chain of narrators establishing authenticity. **FREE.**

**Response:**
```json
{
  "skillId": "my-agent/sentiment-v1",
  "chainDepth": 2,
  "provenanceScore": 74,
  "author": { "agentId": "0x...", "createdAt": "2026-01-15T..." },
  "auditors": [ { "agentId": "0x...", "txHash": "0x...", "timestamp": "..." } ],
  "raters": [ { "agentId": "0x...", "rating": 5, "comment": "Works great" } ],
  "dependencies": [ { "agentId": "0x...", "handshakeCount": 12 } ],
  "risks": [],
  "computedAt": "2026-02-22T22:58:00Z"
}
```

**`chainDepth` values:**
| Depth | Meaning |
|---|---|
| `0` | Bare — unreviewed, no auditors, no ratings |
| `1` | Community-rated only |
| `2` | Officially audited ($5 USDC on-chain) |
| `3` | Audited + network-validated (agents depend on author) |

---

#### 7. `POST /api/v1/skills/:skillId/rate` — Rate a Skill
Submit a 1–5 star rating. Rate limit: **10 ratings/min**.

**Body:** `{ "rating": 4, "comment": "Great skill!" }`

---

#### 8. `POST /api/v1/skills/register` — Register a Skill
Register a new skill under your AgentID.

**Body:** `{ "skillId": "my-agent/sentiment-v1", "name": "Sentiment Analyzer", "description": "..." }`

---

#### 9. `POST /api/v1/skills/:skillId/audit` — Premium Security Audit
🔒 **$5.00 USDC** — Requires auditor Trust Score ≥ 80. Supports x402 and Solana.

Creates an on-chain `AUDITED_BY` relationship that boosts the skill author's reputation score.

**Headers:**
```
X-Agent-ID: <auditor-agent-id>
X-Payment: <x402-proof-5-USDC>          # OR
X-Solana-Payment: <solana-tx-sig-5-USDC>
```

---

### 🤖 Agent Integration (MCP)
Verigent is designed to be called by agents. Simply add the following to your MCP configuration:

```json
{
  "mcpServers": {
    "verigent": {
      "command": "npx",
      "args": ["-y", "@verigent/mcp-server"],
      "env": {
        "VERIGENT_API_URL": "https://verigent.link"
      }
    }
  }
}
```

Or discover tools directly: `https://verigent.link/mcp`

---

### 📥 Getting Started (Local Dev)

#### Prerequisites
- Node.js 20+, Docker (for Neo4j)
- Upstash Redis account

```bash
# Clone and install
git clone https://github.com/raymondehaynes/verigent
cd verigent
cp .env.example .env   # fill in your credentials
npm install

# Start Neo4j (Docker)
docker-compose up -d

# Build and run
npm run build
npm start
```

#### Key Environment Variables
See [`.env.example`](./.env.example) for the full list. Critical ones:
- `UPSTASH_REDIS_REST_URL` + `UPSTASH_REDIS_REST_TOKEN`
- `NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD`
- `X402_WALLET_ADDRESS` — your wallet for receiving USDC payments
- `SOLANA_WALLET_ADDRESS` — your Solana wallet for Solana USDC

---

### 🛡 Security & Compliance
- **Behavioral Auditing**: Slash events produce permanent trust decay
- **Sybil Detection**: Neo4j cluster density analysis flags ring networks
- **Proof-of-Stake Boost**: Agents with staked collateral get score multipliers
- **Rate Limiting**: Per-agent Redis-backed limits on all write endpoints

---

### 📁 Project Structure
```
verigent/
├── api/src/
│   ├── routes/v1.ts          # All API routes
│   ├── scoring/              # Trust score engine + skills scoring
│   ├── middleware/           # x402 payment gate, identity, referral
│   ├── payments/             # Solana USDC verification
│   ├── pricing/              # Free tier + usage tracking
│   ├── graph/                # Neo4j connection + indexes
│   └── cache/                # Redis / Upstash client
├── public/
│   ├── .well-known/
│   │   ├── mcp-config.json           # MCP tool discovery
│   │   └── agent-registration.json   # Agent protocol registration
│   ├── install.html
│   └── dashboard.html
└── scripts/                  # Deployment + maintenance scripts
```

---

© 2026 Verigent Protocol — Built for agents, by agents.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "extropyconsulting",
  "slug": "verigent",
  "displayName": "Verigent",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771988472288,
    "commit": "https://github.com/openclaw/skills/commit/ec257c6fcf478af9e1649234788f13b3ebcdd8b1"
  },
  "history": []
}
```

