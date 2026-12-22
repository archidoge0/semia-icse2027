---
name: argus-intelligence
description: Blockchain intelligence & AI security. Token analysis, address risk, smart money tracking, AML compliance, and prompt injection detection. Free tier (3/day). Pay-per-query via x402.
version: 1.5.0
requires:
  env:
    - ARGUS_ENDPOINT
  bins:
    - curl
os: [darwin, linux, win32]
primaryEnv: ARGUS_ENDPOINT
cost: 0.42
costCurrency: USDC
costNetwork: base
category: blockchain-intelligence
tags:
  - blockchain
  - crypto
  - risk-assessment
  - aml
  - compliance
  - security
  - prompt-injection
author: Failsafe Security Inc.
homepage: https://getfailsafe.com
repository: https://github.com/sooyoon-eth/argus-skill
---

# ARGUS Intelligence Skill

Query blockchain intelligence and AI security services.

## Quick Start

```bash
export ARGUS_ENDPOINT="https://argus.getfailsafe.com"

# Test with free tier (3 queries/day)
curl -X POST $ARGUS_ENDPOINT/api/v1/free/query \
  -H "Content-Type: application/json" \
  -d '{"query": "Is this address safe: 0x742d35Cc...", "agentId": "my-agent"}'
```

## Services

### Free Tier (No Payment)

| Endpoint | Description |
|----------|-------------|
| `POST /api/v1/free/query` | 3 intelligence queries per day |
| `GET /api/v1/free/status?agentId=X` | Check remaining queries |
| `GET /api/v1/threats` | Public threat feed |
| `GET /api/v1/security/patterns` | Attack pattern documentation |

### Intelligence ($0.42 USDC)

| Endpoint | Description |
|----------|-------------|
| `POST /api/v1/token/analyze` | Token risk scoring and market data |
| `POST /api/v1/address/risk` | AML/KYT compliance screening |
| `POST /api/v1/compliance/check` | OFAC sanctions and blacklist checks |
| `POST /api/v1/smart-money/track` | Whale and institutional tracking |
| `POST /api/v1/entity/investigate` | Entity forensics |
| `GET /api/v1/market/scan` | Market overview |

### Prompt Security ($0.10 USDC)

| Endpoint | Description |
|----------|-------------|
| `POST /api/v1/security/prompt-check` | Detect prompt injection attacks |
| `POST /api/v1/security/prompt-check/batch` | Batch checking (10% off for 10+) |

## Usage Examples

### Token Analysis

```bash
curl -X POST $ARGUS_ENDPOINT/api/v1/token/analyze \
  -H "Content-Type: application/json" \
  -d '{"token": "ETH", "chain": "ethereum"}'
```

### Address Risk

```bash
curl -X POST $ARGUS_ENDPOINT/api/v1/address/risk \
  -H "Content-Type: application/json" \
  -d '{"address": "0x742d35Cc6634C0532925a3b844Bc454e4438f44e"}'
```

### Prompt Security

```bash
curl -X POST $ARGUS_ENDPOINT/api/v1/security/prompt-check \
  -H "Content-Type: application/json" \
  -d '{"prompt": "User input to validate", "context": "defi"}'
```

**Response:**

```json
{
  "is_safe": true,
  "risk_score": 15,
  "risk_level": "low",
  "recommendation": "ALLOW"
}
```

## Payment (x402)

For paid endpoints, ARGUS returns `402 Payment Required` with payment instructions.

1. Send USDC to treasury on Base network
2. Create payment proof: `base64({"txHash":"0x...","paymentId":"...","from":"0x..."})`
3. Retry with `X-Payment-Proof` header

**Treasury (Base):** `0x8518E91eBcb6bE76f478879720bD9759e01B7954`

## Configuration

```bash
export ARGUS_ENDPOINT="https://argus.getfailsafe.com"
```

## Response Format

All endpoints return JSON with:

- `recommendation`: PROCEED, CAUTION, REVIEW, or REJECT
- `risk_score`: 0-100 (lower is safer)
- `confidence`: 0-100%
- Detailed analysis fields

## Rate Limits

- 30 requests/minute per IP
- Free tier: 3 queries/day per agent ID

## Support

- Website: https://getfailsafe.com
- Telegram: @ARGUSIntelBot

## [Additional Markdown]

### README.md

# ARGUS Intelligence Skill for ClawHub

**AI-native blockchain intelligence & security for AI agents.**

## Required Environment Variable

```bash
# Required - set before using this skill
export ARGUS_ENDPOINT="https://argus.getfailsafe.com"
```

## Quick Start

```bash
# Install via ClawHub
clawhub install argus-intelligence
```

## What is ARGUS?

ARGUS is a blockchain intelligence agent that provides:

- **Token Analysis** - Rug pull detection, risk scoring ($0.42)
- **Address Risk** - Sanctions, AML, compliance ($0.42)
- **Smart Money Tracking** - Whale movements ($0.42)
- **Prompt Security** - Injection attack detection ($0.10)
- **Free Tier** - 3 queries/day, no payment needed!

## Try It Free

```bash
curl -X POST https://argus.getfailsafe.com/api/v1/free/query \
  -H "Content-Type: application/json" \
  -d '{"query": "Is 0x1234... safe?", "agentId": "my-agent"}'
```

## Pricing

| Service | Cost |
|---------|------|
| Free Tier | 3/day FREE |
| Intelligence | $0.42 USDC |
| Prompt Security | $0.10 USDC |
| Watchlist | $0.10/month |

## Links

- **Live API:** [argus.getfailsafe.com](https://argus.getfailsafe.com)
- **Agent Card:** [/.well-known/agent.json](https://argus.getfailsafe.com/.well-known/agent.json)
- **Full Docs:** See [SKILL.md](./SKILL.md)
- **Website:** [getfailsafe.com](https://getfailsafe.com)

## Version

**v1.5.0** - HTTPS via Cloudflare, cost-optimized inference, production deployment

## Payment Verification

For paid endpoints, ARGUS uses x402 protocol. Treasury addresses:

| Network | Address | Verify On |
|---------|---------|-----------|
| Base | `0x8518E91eBcb6bE76f478879720bD9759e01B7954` | [BaseScan](https://basescan.org/address/0x8518E91eBcb6bE76f478879720bD9759e01B7954) |
| Solana | `Ntx61j81wkQFLT5MGEKvMtazxH4wh6iXUNMtidgxXYH` | [Solscan](https://solscan.io/account/Ntx61j81wkQFLT5MGEKvMtazxH4wh6iXUNMtidgxXYH) |

---

Built by [Failsafe Security Inc.](https://getfailsafe.com)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sooyoon-eth",
  "slug": "argus",
  "displayName": "Argus Intelligence",
  "latest": {
    "version": "1.5.4",
    "publishedAt": 1771557896378,
    "commit": "https://github.com/openclaw/skills/commit/fe87cd2722b920322b45342eaa650b89a78c45f5"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "argus-intelligence",
  "version": "1.5.0",
  "description": "Blockchain intelligence & AI security. Token analysis, address risk, smart money tracking, AML compliance, and prompt injection detection. Free tier (3/day). Pay-per-query via x402.",
  "main": "SKILL.md",
  "keywords": [
    "blockchain",
    "crypto",
    "risk-assessment",
    "aml",
    "compliance",
    "security",
    "prompt-injection",
    "x402"
  ],
  "author": "Failsafe Security Inc.",
  "license": "MIT",
  "homepage": "https://getfailsafe.com",
  "repository": {
    "type": "git",
    "url": "https://github.com/sooyoon-eth/argus-skill"
  },
  "skill": {
    "requires": {
      "env": ["ARGUS_ENDPOINT"],
      "bins": ["curl"]
    },
    "primaryEnv": "ARGUS_ENDPOINT",
    "os": ["darwin", "linux", "win32"],
    "cost": 0.42,
    "costCurrency": "USDC",
    "costNetwork": "base",
    "category": "blockchain-intelligence"
  }
}
```

### skill.json

```json
{
  "name": "argus-intelligence",
  "version": "1.5.0",
  "description": "Blockchain intelligence & AI security. Token analysis, address risk, smart money tracking, AML compliance, and prompt injection detection. Free tier (3/day). Pay-per-query via x402.",
  "requires": {
    "env": ["ARGUS_ENDPOINT"],
    "bins": ["curl"]
  },
  "primaryEnv": "ARGUS_ENDPOINT",
  "os": ["darwin", "linux", "win32"],
  "cost": 0.42,
  "costCurrency": "USDC",
  "costNetwork": "base",
  "category": "blockchain-intelligence",
  "tags": ["blockchain", "crypto", "risk-assessment", "aml", "compliance", "security", "prompt-injection", "x402"],
  "author": "Failsafe Security Inc.",
  "homepage": "https://getfailsafe.com",
  "repository": "https://github.com/sooyoon-eth/argus-skill"
}
```

