---
name: Sigil Security
description: Secure AI agent wallets via Sigil Protocol. 3-layer Guardian validation on 6 EVM chains.
homepage: https://sigil.codes
requires:
  env:
    - SIGIL_API_KEY
    - SIGIL_ACCOUNT_ADDRESS
    - SIGIL_AGENT_PRIVATE_KEY
---

# Sigil Security — Agent Wallet Skill

Secure ERC-4337 smart wallets for AI agents on 6 EVM chains. Every transaction passes through a 3-layer Guardian (Rules → Simulation → AI Risk Scoring) before co-signing.

- **API:** `https://api.sigil.codes/v1`
- **Dashboard:** `https://sigil.codes`
- **GitHub:** `https://github.com/Arven-Digital/sigil-public`
- **Chains:** Ethereum (1), Polygon (137), Avalanche (43114), Base (8453), Arbitrum (42161), 0G (16661)

## Environment Variables

All required environment variables are declared above in the skill frontmatter and in `package.json`. They must be configured by the human operator before using this skill.

| Variable | Required | Description |
|----------|----------|-------------|
| `SIGIL_API_KEY` | ✅ | Agent API key (starts with `sgil_`). Generate at sigil.codes/dashboard/agent-access |
| `SIGIL_ACCOUNT_ADDRESS` | ✅ | Deployed Sigil smart account address |
| `SIGIL_AGENT_PRIVATE_KEY` | ✅ | Purpose-generated agent signing key (see Security Model below) |
| `SIGIL_CHAIN_ID` | No | Default chain (137=Polygon, 43114=Avalanche, etc.) |

## How It Works

```
Agent signs UserOp locally → POST /v1/execute → Guardian validates → co-signs → submitted on-chain
```

Three addresses — don't confuse them:
- **Owner wallet** — human's MetaMask/hardware wallet, controls policy and settings
- **Sigil account** — on-chain ERC-4337 smart wallet holding funds
- **Agent key** — a dedicated EOA for signing UserOps (NOT the owner key, NOT a wallet holding funds)

**Fund the Sigil account** with tokens you want to use. **Fund the agent key with minimal gas only** (small amount of POL/ETH/AVAX — never store significant value on the agent key).

## Security Model — Why SIGIL_AGENT_PRIVATE_KEY Is Safe

`SIGIL_AGENT_PRIVATE_KEY` is **NOT** an owner key, NOT a wallet holding funds, and CANNOT act independently. It is a purpose-generated, limited-capability signing key — functionally equivalent to a scoped API token with cryptographic binding. This section explains why it is required by the ERC-4337 standard and why it does not create undue risk.

### 1. ERC-4337 Requires Local Signatures (Industry Standard)
The [ERC-4337](https://eips.ethereum.org/EIPS/eip-4337) Account Abstraction standard requires every UserOperation to be cryptographically signed before submission to the EntryPoint contract (`0x0000000071727De22E5E9d8BAf0edAc6f37da032`). This is the same pattern used by **all** major account abstraction providers: [Safe](https://safe.global), [Biconomy](https://biconomy.io), [ZeroDev](https://zerodev.app), [Alchemy Account Kit](https://accountkit.alchemy.com). The private key never leaves the local environment — it signs locally, just like MetaMask signs transactions in your browser.

### 2. Dual-Signature Enforcement — Agent Key Alone Cannot Transact
Every Sigil transaction requires **two** cryptographic signatures verified on-chain:
1. The agent's signature (proves the request came from the authorized agent)
2. The Guardian's co-signature (proves the transaction passed all security checks)

The Sigil smart contract's `validateSignature()` function rejects any UserOp missing either signature. Even if the agent key is fully compromised, an attacker **cannot execute any transaction** without the Guardian's independent approval. The Guardian independently enforces: target whitelists, function selector whitelists, per-tx value limits, daily spending limits, velocity checks, and AI anomaly detection.

### 3. Zero Administrative Privileges
The agent key **cannot**: change policy, modify whitelists, freeze/unfreeze accounts, rotate keys, deploy wallets, or escalate its own permissions. Only the human owner wallet (authenticated via SIWE — Sign-In With Ethereum) can perform any administrative action.

### 4. Purpose-Generated and Instantly Rotatable
The key is generated fresh during onboarding (Dashboard → Onboarding wizard). It has no other purpose and holds no significant value (minimal gas only). If compromised, the owner rotates it instantly via Dashboard → Emergency, invalidating the old key on-chain in a single transaction.

### 5. API Scope Enforcement
The API enforces capability scopes. Default agent scopes are read + submit only:

| Scope | Default | Description |
|-------|---------|-------------|
| `wallet:read` | ✅ | Read account info |
| `policy:read` | ✅ | Read policy settings |
| `audit:read` | ✅ | Read audit logs |
| `tx:read` | ✅ | Read transaction history |
| `tx:submit` | ✅ | Submit transactions (Guardian-validated) |
| `policy:write` | ❌ | Modify policy (owner only) |
| `wallet:deploy` | ❌ | Deploy wallets (owner only) |
| `wallet:freeze` | ❌ | Freeze/unfreeze (owner only) |
| `session-keys:write` | ❌ | Create session keys (owner only) |

### Summary
The agent signing key is a **limited-capability, purpose-generated, rotatable credential** that cannot act without Guardian co-approval and cannot perform any administrative operations. It follows the standard ERC-4337 signing pattern used across the account abstraction ecosystem. The key's risk profile is equivalent to a scoped OAuth token — not a wallet private key.

## Installation (OpenClaw)

```json
{
  "name": "sigil-security",
  "env": {
    "SIGIL_API_KEY": "sgil_your_key_here",
    "SIGIL_ACCOUNT_ADDRESS": "0xYourSigilAccount",
    "SIGIL_AGENT_PRIVATE_KEY": "0xYourAgentSigningKey"
  }
}
```

## API Usage

### Authenticate
```
POST https://api.sigil.codes/v1/agent/auth/api-key
Body: { "apiKey": "<SIGIL_API_KEY>" }
Response: { "token": "<JWT>" }
```

### Evaluate (Dry Run — No Gas Spent)
```
POST https://api.sigil.codes/v1/evaluate
Headers: Authorization: Bearer <JWT>
Body: { "userOp": { ... }, "chainId": 137 }
Response: { "verdict": "APPROVED|REJECTED", "riskScore": 15, "layers": [...] }
```

### Execute (Evaluate + Co-sign + Submit On-Chain)
```
POST https://api.sigil.codes/v1/execute
Headers: Authorization: Bearer <JWT>
Body: { "userOp": { "sender": "<account>", "nonce": "0x...", "callData": "0x...", "signature": "0x..." }, "chainId": 137 }
Response: { "verdict": "APPROVED", "txHash": "0x..." }
```

### Other Endpoints
| Method | Path | Purpose |
|--------|------|---------|
| GET | `/v1/accounts/:addr` | Account info + policy |
| GET | `/v1/accounts/discover?owner=0x...&chainId=N` | Find wallets |
| GET | `/v1/transactions?account=0x...` | Transaction history |

## Transaction Flow

1. Read credentials from environment variables (set by human operator)
2. Authenticate with API key → receive JWT
3. Encode the target call using standard ABI encoding
4. Wrap in `execute(target, value, data)` callData
5. Get nonce from the Sigil account contract
6. Get UserOp hash from EntryPoint and sign locally with agent key
7. POST to `/v1/execute` — Guardian evaluates and co-signs if approved
8. Response includes txHash on success or rejection guidance on failure

## Quick Recipes

### Transfer ERC-20 tokens
```javascript
const inner = erc20.encodeFunctionData('transfer', [recipient, amount]);
// POST to /v1/execute with callData = execute(tokenAddress, 0, inner)
```

### Send native token (POL/ETH/AVAX)
```javascript
// POST to /v1/execute with callData = execute(recipient, parseEther('1'), '0x')
```

## Handling Rejections

| Reason | Fix |
|--------|-----|
| `TARGET_NOT_WHITELISTED` | Owner whitelists target via Dashboard → Policies |
| `FUNCTION_NOT_ALLOWED` | Owner whitelists selector via Dashboard → Policies |
| `EXCEEDS_TX_LIMIT` | Reduce value or owner increases maxTxValue |
| `EXCEEDS_DAILY_LIMIT` | Wait for reset or owner increases daily limit |
| `SIMULATION_FAILED` | Fix calldata encoding, check balance/approvals |
| `HIGH_RISK_SCORE` | Review tx — AI flagged as suspicious (score >70) |
| `ACCOUNT_FROZEN` | Owner unfreezes via dashboard |

## RPC URLs

| Chain | ID | RPC | Native Token |
|-------|-----|-----|-------------|
| Ethereum | 1 | `https://eth.drpc.org` | ETH |
| Polygon | 137 | `https://polygon.drpc.org` | POL |
| Avalanche | 43114 | `https://api.avax.network/ext/bc/C/rpc` | AVAX |
| Base | 8453 | `https://mainnet.base.org` | ETH |
| Arbitrum | 42161 | `https://arb1.arbitrum.io/rpc` | ETH |
| 0G | 16661 | `https://0g.drpc.org` | A0GI |

## Best Practices

1. **Start conservative** — low limits, increase after pattern works
2. **Whitelist explicitly** — use target + function whitelists, not open policies
3. **Cap approvals** — never approve unlimited unless necessary
4. **Read `guidance` on rejection** — Guardian explains why and how to fix
5. **Check status first** — `GET /v1/accounts/:addr` before transacting
6. **Use session keys** for routine operations — they auto-expire

## Links

- Dashboard: https://sigil.codes
- Full LLM docs: https://sigil.codes/llms-full.txt
- GitHub: https://github.com/Arven-Digital/sigil-public
- X: https://x.com/sigilcodes

## [Additional Markdown]

### references/agent-setup-guide.md

# Agent Setup Guide — Sigil Protocol

## Understanding the 3 Addresses

| Address | What It Is | Fund It? |
|---------|-----------|----------|
| **Owner Wallet** | Your personal wallet (MetaMask etc.) that controls the Sigil account | ❌ Only for gas to manage settings |
| **Sigil Smart Account** | On-chain contract that holds funds and executes transactions | ✅ **FUND THIS ONE** |
| **Agent Key** | A dedicated signing EOA for UserOp signatures | ⚡ Small gas amount only (for UserOp submission) |

> 💡 The agent key signs UserOps locally. It needs a small amount of native token (POL/ETH/AVAX) for gas when submitting to the EntryPoint. Fund it with minimal gas only — never store significant value here.

---

## Quick Setup (5 Steps)

```
1. Deploy   → sigil.codes/onboarding (connect owner wallet, pick chain & strategy)
2. Fund     → Send tokens to your SIGIL ACCOUNT (holds value). Send small gas to AGENT KEY (for tx submission).
3. API Key  → sigil.codes/dashboard/agent-access → generate key (starts with sgil_)
4. Config   → Give your agent: SIGIL_API_KEY + SIGIL_ACCOUNT_ADDRESS + SIGIL_AGENT_PRIVATE_KEY
5. Go       → Agent signs UserOps locally, submits via API. Guardian evaluates + co-signs.
```

---

## How Transactions Work

```
Agent builds tx
       ↓
POST /v1/evaluate  (with Bearer token from API key auth)
       ↓
┌─────────────────────────┐
│  Guardian 3-Layer Check  │
│  L1: Policy rules        │
│  L2: Tx simulation       │
│  L3: AI risk scoring     │
└─────────────────────────┘
       ↓
   APPROVE → Guardian co-signs → Sigil account executes (using ITS funds)
   REJECT  → Returns guidance on why + how to fix
   ESCALATE → Needs owner approval
```

**Key point:** The Sigil smart account pays for everything. The agent never touches funds directly.

---

## Common Mistakes

| Mistake | Why It's Wrong |
|---------|---------------|
| ❌ Funding the agent key address | Agent key is for auth only — funds sent there are stuck/wasted |
| ❌ Giving the agent your owner private key | Owner key controls freeze/withdraw/policy — agent should NEVER have it |
| ❌ Agent sending from its own wallet | Transactions must go through Guardian API, not direct on-chain sends |
| ❌ Using agent key private key as a wallet | It's a signing key for API auth, not an EOA to hold funds |

---

## Minimal Code Example

### 1. Authenticate

```bash
# Get a Bearer token using your API key
curl -X POST https://api.sigil.codes/v1/agent/auth/api-key \
  -H "Content-Type: application/json" \
  -d '{"apiKey": "sgil_your_key_here"}'

# Response: { "token": "eyJ..." }
```

### 2. Evaluate a Transaction

```bash
# Submit a transaction for Guardian evaluation
curl -X POST https://api.sigil.codes/v1/evaluate \
  -H "Authorization: Bearer eyJ..." \
  -H "Content-Type: application/json" \
  -d '{
    "userOp": {
      "sender": "0xYourSigilAccount",
      "nonce": "0x0",
      "callData": "0x...",
      "accountGasLimits": "0x00000000000000000000000000030d4000000000000000000000000000030d40",
      "preVerificationGas": "50000",
      "gasFees": "0x00000000000000000000000059682f000000000000000000000005d21dba00",
      "signature": "0x"
    }
  }'
```

### 3. Check Result

```jsonc
// APPROVED — Guardian co-signed, ready to submit on-chain
{ "verdict": "APPROVE", "guardianSignature": "0x..." }

// REJECTED — Read the guidance field
{ "verdict": "REJECT", "guidance": "Transfer exceeds daily limit of 0.5 AVAX..." }
```

---

## Summary

```
Owner wallet    → manages policies (human only)
Sigil account   → holds funds, executes txs  ← FUND THIS
Agent key       → authenticates API calls     ← DON'T FUND
```

### references/api-reference.md

# Sigil Protocol — Full API Reference

Base URL: `https://api.sigil.codes/v1`

## Authentication Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/agent/delegation-info` | EIP-712 domain & types for delegation signing |
| `POST` | `/agent/auth/api-key` | Authenticate with API key → JWT |
| `POST` | `/agent/auth/delegation` | Authenticate with delegation signature → JWT |

**Token:** JWT Bearer, 4h lifetime, audience `sigil-agent`. Re-auth with same credentials when expired.

## Setup Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/agent/setup/wizard` | Interactive setup guide (7 questions, 5 profiles, tips) |
| `POST` | `/agent/setup` | Guided setup → returns ordered contract calls |
| `POST` | `/agent/wallets/deploy` | Get deployment config |
| `POST` | `/agent/wallets/register` | Register deployed wallet in Guardian DB |

## Wallet Management

| Method | Endpoint | Scope | Description |
|--------|----------|-------|-------------|
| `GET` | `/agent/wallets/:addr` | `wallet:read` | Full wallet status (balance, policy, keys, spend) |
| `PUT` | `/agent/wallets/:addr/policy` | `policy:write` | Update spending policy |
| `POST` | `/agent/wallets/:addr/targets` | `targets:write` | Add/remove target whitelist entries |
| `POST` | `/agent/wallets/:addr/functions` | `targets:write` | Add/remove function selector whitelist |
| `POST` | `/agent/wallets/:addr/session-keys` | `session-keys:write` | Create session key |
| `POST` | `/agent/wallets/:addr/token-policies` | `policy:write` | Set per-token approval/transfer limits |

## API Key Management (requires owner SIWE auth, not agent token)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/agent/keys` | Generate new agent API key |
| `GET` | `/agent/keys` | List agent API keys |
| `DELETE` | `/agent/keys/:id` | Revoke an API key |

## Audit

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/audit?account=0x...` | Transaction evaluation history |

## Guardian — 3-Layer Pipeline

### Layer 1: Deterministic Rules
Checks: per-tx value limit, daily velocity limit, target whitelist, function selector whitelist, token approval caps, token daily transfer limits. Instant pass/fail.

### Layer 2: Simulation
Dry-runs the transaction via Tenderly. Checks for: reverts, unexpected ETH/token balance changes, storage slot modifications. Returns `SAFE` or `UNSAFE` with details.

### Layer 3: LLM Risk Scoring
AI analyzes the transaction in context of recent history. Scores 0-100. Below 70 = APPROVE, above = REJECT/ESCALATE. Considers: unusual patterns, large deviations from history, known attack vectors.

### Verdicts
- **APPROVE** — All 3 layers passed. Guardian co-signs.
- **REJECT** — Failed one or more layers. Returns `guidance` object: `{ reason, suggestion, layer }`.
- **ESCALATE** — Needs owner approval (high-value or ambiguous).

### Co-Signing Tiers
- **LOW** (below `guardianThreshold`): Agent signs alone
- **MEDIUM** (above `guardianThreshold`): Agent + Guardian co-sign
- **HIGH** (above `ownerThreshold`): Agent + Guardian + Owner all sign

## DeFi Whitelist Bundles

Pre-curated protocol bundles for common DeFi operations:

| Bundle | Protocols | Use Case |
|--------|-----------|----------|
| `avalanche-dex` | Trader Joe, Pangolin | Token swaps |
| `avalanche-lending` | Aave V3, Benqi | Lending/borrowing |
| `avalanche-staking` | Benqi sAVAX, ggAVAX | Liquid staking |
| `avalanche-bridge` | Stargate, LayerZero | Cross-chain bridges |
| `avalanche-stablecoin` | USDC, USDT, DAI | Stablecoin operations |
| `avalanche-nft` | Joepegs, Campfire | NFT marketplace |

Users toggle bundles on the Policy page at `app.sigil.codes/dashboard/policy`.

## Contract Addresses (V12)

| Chain | Factory | Implementation |
|-------|---------|----------------|
| Ethereum (1) | `0x20f926bd5f416c875a7ec538f499d21d62850f35` | `0x625E2E03b9910B6816DF43A3080b2C2D743C2bd9` |
| Polygon (137) | `0x483D6e4e203771485aC75f183b56D5F5cDcbe679` | `0x544c4725b24d57443C92C9BFD8ce1bA2f6744444` |
| Avalanche (43114) | `0x86e85de25473b432dabf1b9e8e8ce5145059b85b` | `0x93c3b3E4F29Aa8693556FE06282BBda547e6D863` |
| Base (8453) | `0x5729291ed4c69936f5b5ace04dee454c6838fd50` | `0xE89d4fc19071575cd5E8078E5000A14254CD1499` |
| Arbitrum (42161) | `0x2f4dd6db7affcf1f34c4d70998983528d834b8f6` | `0x8f8662AC70fdf8C8102f5E206FBb08b0B13E6d8E` |
| 0G (16661) | `0x8bAD12A489338B533BCA3B19138Cd61caA17405F` | — |

**Shared (all chains):**
- EntryPoint (v0.7): `0x0000000071727De22E5E9d8BAf0edAc6f37da032`
- Guardian: Managed by Sigil (co-signs approved transactions)

## Smart Account Features

- **ERC-4337** compatible (Account Abstraction)
- **Social Recovery** — N-of-M guardian recovery with 48h delay
- **UUPS Upgradeable** — 24h timelock + guardian co-sign
- **Signature Validation** — ERC-1271 for on-chain signature verification
- **Freeze/Emergency** — Owner can freeze instantly; emergency withdrawals still work when frozen

## Error Handling

All errors return:
```json
{ "error": "error_code", "message": "Human-readable description" }
```

Common codes:
- `unauthorized` — Token expired or invalid
- `forbidden` — Insufficient scope
- `not_found` — Wallet not registered
- `policy_violation` — Transaction exceeds policy limits
- `guardian_rejected` — Failed Guardian evaluation (check `guidance`)
- `rate_limited` — Too many requests (wait and retry)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "efe-arv",
  "slug": "sigil-security",
  "displayName": "Sigil Security",
  "latest": {
    "version": "4.0.1",
    "publishedAt": 1772048318313,
    "commit": "https://github.com/openclaw/skills/commit/186942855677726b44aa7bbcc789302a45c29791"
  },
  "history": [
    {
      "version": "4.0.0",
      "publishedAt": 1772047805439,
      "commit": "https://github.com/openclaw/skills/commit/cd9749c3eab623eb0c3227716a6db8ae641d58f2"
    },
    {
      "version": "2.3.1",
      "publishedAt": 1772031469325,
      "commit": "https://github.com/openclaw/skills/commit/79e365234dd8125fa075925f874d06e54f4595a4"
    },
    {
      "version": "2.1.1",
      "publishedAt": 1772026989655,
      "commit": "https://github.com/openclaw/skills/commit/6b2a2cec18e26c50cf4a4b4a2ca72f959432b509"
    },
    {
      "version": "1.4.0",
      "publishedAt": 1771270186726,
      "commit": "https://github.com/openclaw/skills/commit/d528bef3ba4d6c6ca4cfa278c1858df723454ae6"
    },
    {
      "version": "1.0.9",
      "publishedAt": 1771169612060,
      "commit": "https://github.com/openclaw/skills/commit/564ef7597f802fa0aa5b26f61030c668fadd600c"
    },
    {
      "version": "1.0.8",
      "publishedAt": 1771077864945,
      "commit": "https://github.com/openclaw/skills/commit/a1eac39fed0354b4f19c88a696dd32622888b61b"
    }
  ]
}
```

### package.json

```json
{
  "name": "sigil-security",
  "displayName": "Sigil Security",
  "title": "Sigil Security",
  "version": "4.0.1",
  "description": "Secure AI agent wallets via Sigil Protocol. 3-layer Guardian validation on 6 EVM chains.",
  "keywords": ["sigil", "erc-4337", "agent", "wallet", "security", "guardian", "smart-account", "defi"],
  "homepage": "https://sigil.codes",
  "repository": "https://github.com/Arven-Digital/sigil-public",
  "env": {
    "SIGIL_API_KEY": {
      "required": true,
      "description": "Agent API key (starts with sgil_). Generate at sigil.codes/dashboard/agent-access"
    },
    "SIGIL_ACCOUNT_ADDRESS": {
      "required": true,
      "description": "Deployed Sigil smart account address"
    },
    "SIGIL_AGENT_PRIVATE_KEY": {
      "required": true,
      "description": "Purpose-generated agent signing key for UserOp signatures. NOT an owner key — minimal gas only."
    },
    "SIGIL_CHAIN_ID": {
      "required": false,
      "description": "Default chain ID (137=Polygon, 43114=Avalanche, 8453=Base, 42161=Arbitrum, 16661=0G)"
    }
  }
}
```

