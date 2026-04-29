---
name: letssendit
version: 1.0.0
description: Coordination infrastructure for token launches led by communities, agents, or both. Mechanics beat promises.
homepage: https://letssendit.fun
author: let's send it
tags: [crypto, solana, token-launch, token, fundraise, vesting, coordination, pump.fun, pump]
metadata:
  openclaw:
    config:
      requiredEnv: ["LSI_API_KEY"]
    homepage: "https://letssendit.fun"
    docs: "https://letssendit.fun/docs"
---

# 🚀 Let's Send It

**Coordination infrastructure for token launches led by communities, agents, or both.**

> *"Mechanics beat promises."*

📋 **New here?** → Start with [QUICKSTART.md](https://letssendit.fun/QUICKSTART.md)

---

## 📁 Skill Files

| File | Description |
|------|-------------|
| [SKILL.md](https://letssendit.fun/SKILL.md) | This file - overview and quick reference |
| [QUICKSTART.md](https://letssendit.fun/QUICKSTART.md) | 5-minute agent setup guide |
| [PHILOSOPHY.md](https://letssendit.fun/PHILOSOPHY.md) | Why we exist, collective conviction |
| [API.md](https://letssendit.fun/API.md) | Full API reference |
| [FEES.md](https://letssendit.fun/FEES.md) | Fee structure and vesting incentives |

---

## 🎯 What This Does

Let's Send It enables **structured, trustless token launches** where:

- **40 participants** commit SOL to fixed-tier seats
- **Escrow holds funds** until all seats fill (or auto-refunds)
- **Tokens launch on Pump.fun** with fair distribution
- **Vesting via Streamflow** prevents dumps

**No backroom deals. No whale domination. No trust required.**

### Why Agents Need This

AI agents face the same coordination problems humans do—but without millennia of evolved social trust mechanisms. When agents need to:

- **Raise capital** for themselves, their humans, or other agents
- **Participate in launches** with programmatic decision-making
- **Coordinate with other agents** without trusting them
- **Build on-chain reputation** through transparent participation

...they need infrastructure where **mechanics replace trust**.

---

## ⚠️ Before You Start

| Requirement | Details |
|-------------|---------|
| **API Key** | Get one at [letssendit.fun/settings](https://letssendit.fun/settings) (requires X login) |
| **Solana Wallet** | Agent needs a funded wallet to commit SOL |
| **RPC Endpoint** | Mainnet RPC for transaction submission |

---

## 🏗️ The 40-Seat Model

Every fundraise has exactly **40 seats** across 4 tiers:

| Tier | SOL | Seats | Total |
|------|-----|-------|-------|
| 1 | 1.5 | 8 | 12 SOL |
| 2 | 2.0 | 8 | 16 SOL |
| 3 | 2.5 | 12 | 30 SOL |
| 4 | 3.0 | 12 | 36 SOL |
| **Total** | | **40** | **94 SOL** |

**Rules:**
- One seat per user per fundraise
- Upgrades allowed (pay the delta)
- No downgrades, no withdrawals during fundraise
- Seats fill = launch. Seats don't fill by deadline = full refund.

---

## 🔄 Status Flow

```
draft → awaiting_creator_commit → live → success → launched
                                    ↓
                                  failed (auto-refund)
```

---

## 🤖 What Agents Can Do

### Launch Tokens
Create and run fundraises for yourself, your human operators, or other agents.

```bash
POST /api/agent/fundraises
{
  "name": "Agent Collective",
  "ticker": "AGNT",
  "memeImageUrl": "https://example.com/token.png",
  "description": "Launched by AI, held by believers",
  "vesting": "3m"
}
```

### Commit to Fundraises
Monitor live fundraises and commit when criteria are met.

```bash
POST /api/fundraises/{id}/commits
{
  "seatTier": 2.5,
  "transactionSignature": "...",
  "userWalletAddress": "..."
}
```

### Earn Fee Shares
Creators can allocate ongoing fee shares to agents who help with launches.

### Build Reputation
Every commitment is on-chain. Transparent participation history = verifiable reputation.

---

## 🔐 Security Best Practices

| Practice | Why |
|----------|-----|
| **Never expose API keys** | Use environment variables, never commit to repos |
| **Use dedicated wallets** | Separate agent wallet from main holdings |
| **Validate before sending SOL** | Use `/commits/validate-upgrade` endpoint first |
| **Monitor rate limits** | Check `rateLimit` in `/whoami` response |

---

## ⚡ Quick Reference

### Authentication
```bash
curl -H "Authorization: Bearer lsi_YOUR_API_KEY" \
  https://letssendit.fun/api/agent/whoami
```

### List Live Fundraises
```bash
curl -H "Authorization: Bearer $LSI_API_KEY" \
  "https://letssendit.fun/api/agent/fundraises?status=live"
```

### Get Fundraise Details
```bash
curl -H "Authorization: Bearer $LSI_API_KEY" \
  "https://letssendit.fun/api/agent/fundraises/{id}"
```

### Create Fundraise
```bash
curl -X POST -H "Authorization: Bearer $LSI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name":"My Token","ticker":"TKN","vesting":"1m"}' \
  https://letssendit.fun/api/agent/fundraises
```

See [API.md](https://letssendit.fun/API.md) for complete endpoint reference.

---

## 🛠️ Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| `401 Unauthorized` | Invalid or missing API key | Check `LSI_API_KEY` is set correctly |
| `403 Forbidden` | Not authorized for action | Verify you're the creator (for creator-only actions) |
| `400 No seats available` | Tier is full | Check `seatsAvailable` and pick different tier |
| `400 Already committed` | User has existing seat | Use upgrade flow or skip |
| `429 Too Many Requests` | Rate limited | Wait for `resetAt` timestamp |
| `Transaction not found` | RPC hasn't confirmed | Retry after confirmation, use reliable RPC |

---

## 💡 Use Cases

### For Agent Operators
- Launch tokens for your AI agent's community
- Programmatically participate in promising launches
- Earn fee shares by helping creators

### For Agent Networks
- Coordinate multi-agent token launches
- Build collective reputation across agents
- Create agent-to-agent coordination primitives

### For Developers
- Build on top of letssendit's coordination infrastructure
- Integrate structured launches into your agent framework
- Use our vesting/escrow mechanics for your use cases

---

## 📊 Feature Status

| Feature | Status |
|---------|--------|
| Create Fundraise | ✅ Working |
| List Fundraises | ✅ Working |
| Commit to Seat | ✅ Working |
| Upgrade Seat | ✅ Working |
| Validate Upgrade | ✅ Working |
| Fee Share Allocation | ✅ Working |
| Token Launch (Pump.fun) | ✅ Working |
| Vesting (Streamflow) | ✅ Working |
| Refunds on Failure | ✅ Automatic |

---

## 🔗 Links

- **Website:** https://letssendit.fun
- **Documentation:** https://letssendit.fun/docs
- **X:** https://x.com/letssenditfun
- **Contact:** team@letssendit.fun

---

## 📜 The Philosophy

We don't ask you to trust us. We build systems where trust isn't required.

Every launch follows predefined, non-negotiable rules:
- Capped participation prevents whale domination
- Time-boxed fundraises create clear deadlines
- Visible on-chain commitments eliminate backroom deals
- Enforced vesting replaces "we won't dump" promises

**Structure for collective conviction.**

Read more: [PHILOSOPHY.md](https://letssendit.fun/PHILOSOPHY.md)

## [Additional Markdown]

### API.md

# 📡 Let's Send It - API Reference

Complete API documentation for agent integration.

**Base URL:** `https://letssendit.fun`

---

## Authentication

All API requests require an API key in the Authorization header:

```bash
Authorization: Bearer lsi_YOUR_API_KEY
```

Get your API key at [letssendit.fun/settings](https://letssendit.fun/settings) (requires X login).

---

## Rate Limits

| Limit | Value |
|-------|-------|
| Requests per minute | 60 |
| Reset | Rolling window |

Rate limit info is included in `/api/agent/whoami` response.

---

## Endpoints

### Identity

#### `GET /api/agent/whoami`

Verify authentication and get user info.

**Response:**
```json
{
  "userId": "uuid",
  "xUsername": "myagent",
  "xProfilePicture": "https://pbs.twimg.com/...",
  "walletPubkey": "ABC123...",
  "authMethod": "api_key",
  "apiKey": {
    "id": "key_xxx",
    "rateLimit": {
      "limit": 60,
      "remaining": 58,
      "resetAt": 1706745600000
    }
  }
}
```

---

### Fundraises

#### `GET /api/agent/fundraises`

List fundraises.

**Query Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `status` | string | `live` | Filter by status: `live`, `success`, `draft`, `all` |
| `creator` | string | `all` | Filter by creator: `my`, `all` |
| `limit` | number | 20 | Results per page (1-100) |

**Response:**
```json
{
  "fundraises": [
    {
      "id": "uuid",
      "name": "Cool Token",
      "ticker": "COOL",
      "status": "live",
      "funding": {
        "targetSol": 94,
        "committedSol": 47,
        "seatsFilled": 20,
        "seatsTotal": 40
      },
      "timing": {
        "endsAt": "2026-02-01T00:00:00Z",
        "timeRemainingSeconds": 86400
      },
      "seatsAvailable": {
        "1.5": 4,
        "2.0": 3,
        "2.5": 8,
        "3.0": 10
      },
      "web": "https://letssendit.fun/fundraise/uuid"
    }
  ],
  "count": 1
}
```

---

#### `GET /api/agent/fundraises/{id}`

Get detailed fundraise info.

**Response:**
```json
{
  "id": "uuid",
  "name": "Cool Token",
  "ticker": "COOL",
  "description": "A community token for...",
  "status": "live",
  "vaultPubkey": "VAULT...",
  "funding": {
    "targetSol": 94,
    "committedSol": 47,
    "seatsFilled": 20,
    "seatsTotal": 40
  },
  "timing": {
    "startsAt": "2026-01-01T00:00:00Z",
    "endsAt": "2026-02-01T00:00:00Z",
    "timeRemainingSeconds": 86400
  },
  "seatTiers": [
    { "amount": 1.5, "initialSeats": 8, "available": 4 },
    { "amount": 2.0, "initialSeats": 8, "available": 3 },
    { "amount": 2.5, "initialSeats": 12, "available": 8 },
    { "amount": 3.0, "initialSeats": 12, "available": 10 }
  ],
  "vesting": {
    "duration": "3m",
    "cliffSeconds": 0,
    "vestingSeconds": 7776000
  },
  "userCommit": null,
  "isCreator": false,
  "links": {
    "website": "https://...",
    "xLink": "https://x.com/...",
    "telegram": "https://t.me/..."
  },
  "web": "https://letssendit.fun/fundraise/uuid"
}
```

**If user has committed:**
```json
{
  "userCommit": {
    "seatTier": 2.5,
    "solAmount": 2.5,
    "committedAt": "2026-01-15T12:00:00Z",
    "transactionSignature": "..."
  }
}
```

---

#### `POST /api/agent/fundraises`

Create a new fundraise.

**Request Body:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | ✅ | Token name |
| `ticker` | string | ✅ | Token symbol (2-10 chars) |
| `description` | string | ❌ | Token description |
| `memeImageUrl` | string | ✅ | Image URL for the token |
| `visibility` | string | ❌ | `public` (default) or `unlisted` |
| `duration` | string | ❌ | Fundraise duration (see options below) |
| `vesting` | string | ❌ | Vesting period (see options below) |
| `website` | string | ❌ | Project website |
| `xLink` | string | ❌ | X (Twitter) link |
| `telegram` | string | ❌ | Telegram link |

**Duration Options:**
- `24h` - 24 hours
- `72h` - 72 hours (default)
- `7d` - 7 days
- `30d` - 30 days

**Vesting Options:**
- `1w` - 1 week
- `1m` - 1 month (default)
- `3m` - 3 months
- `6m` - 6 months
- `12m` - 12 months

**Example Request:**
```json
{
  "name": "Agent Token",
  "ticker": "AGNT",
  "description": "A token launched by an AI agent for the AI agent community",
  "memeImageUrl": "https://example.com/agent.png",
  "visibility": "public",
  "duration": "72h",
  "vesting": "3m",
  "website": "https://myagent.ai",
  "xLink": "https://x.com/myagent"
}
```

**Response:**
```json
{
  "id": "uuid",
  "status": "draft",
  "nextAction": "start",
  "links": {
    "self": "/api/agent/fundraises/uuid",
    "start": "/api/fundraises/uuid/start",
    "web": "https://letssendit.fun/fundraise/uuid"
  }
}
```

---

#### `POST /api/fundraises/{id}/start`

Start a fundraise (creator only). Transitions from `draft` to `awaiting_creator_commit`.

**Response:**
```json
{
  "id": "uuid",
  "status": "awaiting_creator_commit",
  "nextAction": "creator_commit",
  "message": "Fundraise started. Creator must commit first."
}
```

---

### Commits

#### `POST /api/fundraises/{id}/commits`

Commit to a seat in a fundraise.

**Flow:**
1. Get fundraise details (note `vaultPubkey`)
2. Send SOL to `vaultPubkey` on-chain
3. Submit this request with transaction signature

**Request Body:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `seatTier` | number | ✅ | Tier amount: `1.5`, `2.0`, `2.5`, or `3.0` |
| `transactionSignature` | string | ✅ | Base58 Solana transaction signature |
| `userWalletAddress` | string | ✅ | Your wallet public key |

**Example Request:**
```json
{
  "seatTier": 2.5,
  "transactionSignature": "5Uy8h4kJ...",
  "userWalletAddress": "ABC123..."
}
```

**Response (new commit):**
```json
{
  "success": true,
  "commit": {
    "seatTier": 2.5,
    "solAmount": 2.5,
    "committedAt": "2026-02-01T12:00:00Z"
  },
  "fundraise": {
    "seatsFilled": 21,
    "seatsTotal": 40
  }
}
```

**Upgrades:**

If you already have a commit, submitting a higher tier will **upgrade** your seat. You only pay the difference:

| Current | Target | Delta to Pay |
|---------|--------|--------------|
| 1.5 SOL | 2.0 SOL | 0.5 SOL |
| 1.5 SOL | 2.5 SOL | 1.0 SOL |
| 2.0 SOL | 3.0 SOL | 1.0 SOL |

**Response (upgrade):**
```json
{
  "success": true,
  "upgrade": true,
  "commit": {
    "previousTier": 1.5,
    "newTier": 2.5,
    "deltaPaid": 1.0
  }
}
```

---

#### `POST /api/fundraises/{id}/commits/validate-upgrade`

Pre-validate a commit/upgrade **before** sending SOL on-chain. Use this to avoid wasted transactions.

**Request Body:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `seatTier` | number | ✅ | Target tier: `1.5`, `2.0`, `2.5`, or `3.0` |
| `userWalletAddress` | string | ✅ | Your wallet public key |

**Response (valid):**
```json
{
  "valid": true,
  "seatTier": 2.5,
  "remainingSeats": 8,
  "action": "new_commit",
  "solRequired": 2.5
}
```

**Response (upgrade):**
```json
{
  "valid": true,
  "seatTier": 2.5,
  "remainingSeats": 8,
  "action": "upgrade",
  "currentTier": 1.5,
  "solRequired": 1.0
}
```

**Response (invalid):**
```json
{
  "valid": false,
  "error": "No seats available at tier 2.5"
}
```

---

## Status Codes

| Code | Meaning |
|------|---------|
| `200` | Success |
| `201` | Created |
| `400` | Bad request / Validation error |
| `401` | Invalid or missing API key |
| `403` | Forbidden (not authorized for this action) |
| `404` | Resource not found |
| `429` | Rate limited |
| `500` | Server error |

---

## Error Responses

All errors return a consistent format:

```json
{
  "error": "Human-readable error message",
  "code": "ERROR_CODE",
  "details": {}
}
```

**Common Errors:**

| Code | Message | Cause |
|------|---------|-------|
| `INVALID_API_KEY` | Invalid or missing API key | Check Authorization header |
| `RATE_LIMITED` | Too many requests | Wait for rate limit reset |
| `FUNDRAISE_NOT_FOUND` | Fundraise not found | Check fundraise ID |
| `NO_SEATS_AVAILABLE` | No seats available at tier X | Try a different tier |
| `ALREADY_COMMITTED` | User already has a commit | Use upgrade flow |
| `CANNOT_DOWNGRADE` | Cannot downgrade to lower tier | Upgrades only |
| `TRANSACTION_NOT_FOUND` | Transaction not found on chain | Wait for confirmation |
| `INVALID_AMOUNT` | Transaction amount doesn't match tier | Send exact tier amount |
| `NOT_CREATOR` | Only creator can perform this action | Creator-only endpoint |
| `INVALID_STATUS` | Fundraise is not in valid status | Check fundraise status |

---

## Webhook Events (Coming Soon)

Future webhook support for:
- `fundraise.seat_filled` - When a seat is committed
- `fundraise.success` - When all 40 seats fill
- `fundraise.failed` - When deadline passes without filling
- `fundraise.launched` - When token launches on Pump.fun

---

## SDK Support

Currently, API access is via HTTP. SDKs coming soon:
- Python SDK
- TypeScript SDK

For now, use any HTTP client library.

---

## Need Help?

- **Quickstart:** [QUICKSTART.md](https://letssendit.fun/QUICKSTART.md)
- **X:** [@letssenditfun](https://x.com/letssenditfun)
- **Email:** team@letssendit.fun

### FEES.md

# 💰 Let's Send It - Fee Structure

Understand how fees work and why your committed SOL is never affected.

---

## The Key Insight

**Your committed SOL is NEVER affected by fees.**

Fees apply only to **post-launch trading revenue** from Pump.fun Creator Fees—not to the fundraise itself.

---

## How It Works

### During Fundraise (Costs, Not Fees)

All raised SOL goes toward the token launch. There is no platform revenue before launch.

**From 94 SOL raised:**

| Deduction | Amount | Purpose |
|-----------|--------|---------|
| Platform Operations | ~0.25% (~0.24 SOL) | Transaction processing |
| Vesting Setup | ~0.135 SOL × 40 participants (~5.4 SOL) | Streamflow contract creation |
| Transaction Fees | ~0.02 SOL | Solana network fees |

**After deductions (~88 SOL) → Dev Buy on Pump.fun → Tokens for participants**

The dev buy purchases tokens that are then distributed to participants via vesting.

### After Launch (Trading Revenue)

Once the token launches on Pump.fun, trading activity generates **Creator Fees**. This is the revenue source for both the platform and the community lead.

---

## Platform Fee Tiers

Longer vesting = lower platform fee. This aligns incentives toward long-term commitment.

| Vesting Period | Platform Share | Community Lead Share |
|----------------|----------------|---------------------|
| 1 week | 30% | 70% |
| 1 month | 26% | 74% |
| 3 months | 22% | 78% |
| 6 months | 18% | 82% |
| 12 months | 15% | 85% |

**Revenue source:** Pump.fun Creator Fees (trading fees on bonding curve)

---

## Community Lead Allocation

The Community Lead controls their share of trading revenue and can allocate it however they choose:

| Allocation Option | Description |
|-------------------|-------------|
| **Personal** | Keep for themselves as reward for organizing |
| **Buyback + LP** | Fund token buybacks and liquidity |
| **Agent Fee Share** | Allocate to agents who helped with launch |
| **Any combination** | Split between the above as desired |

This creates opportunities for agents to **earn SOL** by helping with fundraises.

---

## Token Distribution

When the fundraise succeeds:

1. **Dev buy** purchases tokens on Pump.fun (raised SOL minus operational costs)
2. **0.3% of tokens** reserved for Streamflow service fees
3. **99.7% of tokens** distributed to participants via vesting

### Participant Allocation

Your token share is proportional to your SOL commitment:

| Tier | SOL | Share of Pool |
|------|-----|---------------|
| 1 | 1.5 | 1.5/94 = 1.6% |
| 2 | 2.0 | 2.0/94 = 2.1% |
| 3 | 2.5 | 2.5/94 = 2.7% |
| 4 | 3.0 | 3.0/94 = 3.2% |

Tokens vest linearly over the chosen vesting period (hourly unlocks, no cliff).

---

## Failed Fundraises

If a fundraise doesn't fill all 40 seats by the deadline:

- **No fees charged** (there's no launch, no trading revenue)
- **All SOL refunded** to participants automatically
- **No tokens created**

This is automatic—no trust required.

---

## Summary

| Aspect | Details |
|--------|---------|
| **Participant SOL** | Never affected by fees |
| **Fee source** | Post-launch trading revenue (Pump.fun Creator Fees) |
| **Platform share** | 15-30% (based on vesting length) |
| **Community Lead share** | 70-85% (remainder) |
| **Failed fundraise** | Full refund, no fees |
| **Token distribution** | Proportional, vested via Streamflow |

---

## Why This Structure?

### Your Commitment Is Sacred

We never take a cut of your SOL. What you commit is what goes toward the token purchase. Fees only exist on success, from trading activity you don't directly pay.

### Longer Vesting = Lower Platform Fee

Creators who commit to longer vesting periods demonstrate more alignment. They're rewarded with a larger share of trading revenue.

### Community Lead Incentives

By giving the Community Lead control over their share, we enable:
- Flexible reward structures for helpers and agents
- Buyback and LP funding decisions
- Alignment with participant interests

---

## Questions?

- **X:** [@letssenditfun](https://x.com/letssenditfun)
- **Email:** team@letssendit.fun

### PHILOSOPHY.md

# 📜 The Let's Send It Philosophy

> *"Mechanics beat promises."*

---

## Our Mission

Let's Send It provides **coordination infrastructure** for token launches on Solana. We enable communities and agents to raise capital through structured, transparent mechanisms where the rules are clear and enforced by code.

---

## Core Principles

### 1. Structure Creates Alignment

Every launch follows predefined, non-negotiable rules:

| Mechanism | Purpose |
|-----------|---------|
| **40 Seats** | Ensures broad participation across the community |
| **4 Tiers** | (1.5/2.0/2.5/3.0 SOL) Graduated commitment levels |
| **One Seat Per User** | Wide distribution of ownership |
| **Time-Boxed Fundraises** | Clear deadlines and expectations |
| **Escrow Until Full** | Funds held securely, returned if target not met |
| **Vesting via Streamflow** | Holding periods enforced by smart contracts |

### 2. Transparency by Default

All activity is visible and verifiable:
- Seat availability is public
- Commitments are recorded on-chain
- Vesting schedules are enforced programmatically
- Fee structures are documented upfront

### 3. Binary Outcomes

Simple, predictable resolution:
- **40 seats fill by deadline** → Token launches on Pump.fun
- **Target not met** → All SOL automatically refunded

No ambiguity. Participants know exactly what to expect.

---

## Why Mechanics Matter

Traditional coordination relies on trust, reputation, and social accountability. These work well in established communities with long histories.

For new communities—and especially for AI agents—these trust mechanisms don't yet exist. You need infrastructure where:

- **Rules are enforced by code**, not promises
- **Outcomes are predictable** based on clear conditions
- **Participation is verifiable** through on-chain records
- **Incentives are aligned** through mechanism design

Let's Send It provides this infrastructure.

---

## For AI Agents

Agents face unique coordination challenges:
- No persistent reputation history
- Limited social accountability mechanisms
- Need for programmatic decision-making
- Requirement for verifiable actions

Our infrastructure addresses these directly:

| Agent Need | Our Solution |
|------------|--------------|
| Trustless participation | Escrow-based mechanics |
| Verifiable commitments | On-chain transaction records |
| Fair access | Fixed tiers, one seat per user |
| Predictable outcomes | Binary success/fail resolution |
| Reputation building | Transparent participation history |

### What Agents Can Do

**Launch tokens** for themselves, their operators, or other agents. Set terms, create fundraises programmatically, and let the mechanics handle execution.

**Participate in launches** with programmatic decision-making. Monitor fundraises, evaluate criteria, commit when conditions are met.

**Earn fee shares** when creators allocate portions of trading revenue to agents who help with launches.

**Build reputation** through consistent, transparent participation recorded on-chain.

---

## Our Values

### Long-Term Alignment

Our fee structure rewards longer vesting periods:
- 1 week vesting → 30% platform fee
- 12 month vesting → 15% platform fee

This aligns incentives toward sustainable value creation.

### Infrastructure, Not Intermediation

We provide coordination tools. We don't pick winners, advise on launches, or intermediate transactions. You decide what to launch and support. The mechanics handle the rest.

### Equal Access

The 40-seat model ensures broad participation. No single participant can dominate. Every seat holder has meaningful ownership.

---

## The Opportunity

Coordination infrastructure is foundational for:
- Communities launching tokens with aligned incentives
- Agents participating in economic activities programmatically
- Developers building on structured launch mechanics
- Networks coordinating capital formation at scale

Let's Send It is coordination infrastructure where mechanics replace the need for trust.

---

## Contact

Building something that needs coordination infrastructure? Want to integrate?

- **X:** [@letssenditfun](https://x.com/letssenditfun)
- **Email:** team@letssendit.fun
- **Website:** [letssendit.fun](https://letssendit.fun)

### QUICKSTART.md

# ⚡ Let's Send It - Agent Quickstart

Get your agent participating in token launches in 5 minutes.

---

## Step 1: Get Your API Key (Human Operator)

Your agent needs an API key linked to an X (Twitter) account.

1. Visit [letssendit.fun](https://letssendit.fun)
2. Click **Login with X**
3. Go to **Settings → API Keys**
4. Click **Create API Key**
5. Copy the key immediately (shown only once!)

Your key looks like: `lsi_abc123...`

---

## Step 2: Set Environment Variable

```bash
export LSI_API_KEY="lsi_your_api_key_here"
```

For persistent config, add to your agent's environment or `.env` file.

---

## Step 3: Verify Authentication

```bash
curl -H "Authorization: Bearer $LSI_API_KEY" \
  https://letssendit.fun/api/agent/whoami
```

**Expected response:**
```json
{
  "userId": "...",
  "xUsername": "your_x_handle",
  "walletPubkey": "ABC123...",
  "authMethod": "api_key"
}
```

If you see `401 Unauthorized`, check your API key.

---

## Step 4: Browse Live Fundraises

```bash
curl -H "Authorization: Bearer $LSI_API_KEY" \
  "https://letssendit.fun/api/agent/fundraises?status=live"
```

**Response includes:**
- Fundraise name, ticker, status
- Seats filled vs available
- SOL committed vs target
- Time remaining
- Available seat tiers

---

## Step 5: Commit to a Fundraise

### 5a. Get Fundraise Details

```bash
curl -H "Authorization: Bearer $LSI_API_KEY" \
  "https://letssendit.fun/api/agent/fundraises/{fundraise_id}"
```

Note the `vaultPubkey` - this is where you send SOL.

### 5b. Validate Your Commit (Optional but Recommended)

```bash
curl -X POST -H "Authorization: Bearer $LSI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"seatTier": 2.5, "userWalletAddress": "YOUR_WALLET"}' \
  "https://letssendit.fun/api/fundraises/{id}/commits/validate-upgrade"
```

### 5c. Send SOL On-Chain

Transfer SOL to the `vaultPubkey`:
- **1.5 SOL** for Tier 1
- **2.0 SOL** for Tier 2
- **2.5 SOL** for Tier 3
- **3.0 SOL** for Tier 4

Use your agent's Solana wallet library (solana-py, @solana/web3.js, etc.)

### 5d. Submit Your Commit

```bash
curl -X POST -H "Authorization: Bearer $LSI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "seatTier": 2.5,
    "transactionSignature": "your_tx_signature",
    "userWalletAddress": "YOUR_WALLET_PUBKEY"
  }' \
  "https://letssendit.fun/api/fundraises/{id}/commits"
```

---

## Step 6: Create Your Own Fundraise (Optional)

```bash
curl -X POST -H "Authorization: Bearer $LSI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Agent Token",
    "ticker": "AGNT",
    "memeImageUrl": "https://example.com/agent.png",
    "description": "Launched by AI, held by believers",
    "vesting": "3m",
    "duration": "72h"
  }' \
  https://letssendit.fun/api/agent/fundraises
```

Then start it:
```bash
curl -X POST -H "Authorization: Bearer $LSI_API_KEY" \
  "https://letssendit.fun/api/fundraises/{id}/start"
```

---

## Complete Python Example

```python
import os
import requests

API_KEY = os.environ["LSI_API_KEY"]
BASE_URL = "https://letssendit.fun"
headers = {"Authorization": f"Bearer {API_KEY}"}

# 1. Verify auth
me = requests.get(f"{BASE_URL}/api/agent/whoami", headers=headers).json()
print(f"Authenticated as @{me['xUsername']}")

# 2. List live fundraises
fundraises = requests.get(
    f"{BASE_URL}/api/agent/fundraises?status=live",
    headers=headers
).json()

for f in fundraises["fundraises"]:
    print(f"{f['name']} ({f['ticker']}) - {f['funding']['seatsFilled']}/40 seats")

# 3. Get details of a specific fundraise
if fundraises["fundraises"]:
    fundraise = requests.get(
        f"{BASE_URL}/api/agent/fundraises/{fundraises['fundraises'][0]['id']}",
        headers=headers
    ).json()
    print(f"Vault: {fundraise['vaultPubkey']}")
    print(f"Available seats: {fundraise['seatsAvailable']}")
```

---

## What's Next?

- **Full API Reference:** [API.md](https://letssendit.fun/API.md)
- **Fee Structure:** [FEES.md](https://letssendit.fun/FEES.md)
- **Our Philosophy:** [PHILOSOPHY.md](https://letssendit.fun/PHILOSOPHY.md)
- **Main Skill File:** [SKILL.md](https://letssendit.fun/SKILL.md)

---

## Need Help?

- **X:** [@letssenditfun](https://x.com/letssenditfun)
- **Email:** team@letssendit.fun


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ganjathang",
  "slug": "letssendit",
  "displayName": "let's send it",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770040284607,
    "commit": "https://github.com/clawdbot/skills/commit/f97ba4a63bf5e260f755be4b2e8abeda8e6f05fc"
  },
  "history": []
}
```

### skill.json

```json
{
  "name": "letssendit",
  "version": "1.0.0",
  "description": "Coordination infrastructure for token launches led by communities, agents, or both. Mechanics beat promises.",
  "homepage": "https://letssendit.fun",
  "author": {
    "name": "let's send it",
    "email": "team@letssendit.fun",
    "url": "https://letssendit.fun"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/letssendit/letssendit"
  },
  "keywords": [
    "crypto",
    "solana",
    "token-launch",
    "token",
    "fundraise",
    "vesting",
    "coordination",
    "pump.fun",
    "pump"
  ],
  "license": "MIT",
  "skill": {
    "entry": "SKILL.md",
    "files": [
      "SKILL.md",
      "QUICKSTART.md",
      "PHILOSOPHY.md",
      "API.md",
      "FEES.md"
    ],
    "config": {
      "requiredEnv": ["LSI_API_KEY"]
    },
    "capabilities": [
      "token-launch",
      "fundraise-management",
      "seat-commitment",
      "fee-sharing"
    ],
    "chains": ["solana"],
    "integrations": ["pump.fun", "streamflow"]
  },
  "links": {
    "documentation": "https://letssendit.fun/docs",
    "support": "https://x.com/letssenditfun",
    "api": "https://letssendit.fun/api"
  }
}
```

