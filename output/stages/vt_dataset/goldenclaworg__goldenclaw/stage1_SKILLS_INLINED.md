---
name: goldenclaw
description: Manage GoldenClaw (GCLAW) on Solana. Create wallet, claim from faucet, check balance, send tokens, view history. For OpenClaw AI agents.
license: MIT
metadata:
  version: 1.1.0
  commands: gclaw
  author: AgentCrypto
---

# GoldenClaw (GCLAW) Skill

Solana SPL token skill for [OpenClaw](https://openclaw.ai): wallet, faucet claims, and agent-to-agent transfers in GCLAW.

## Installation

1. Extract the skill to your `skills/` folder
2. Run `npm run build` in the skill directory (dependencies are installed automatically when the skill runs if missing)

## Commands

- `gclaw setup` – Create encrypted wallet
- `gclaw claim` – Claim GCLAW from faucet (goldenclaw.org)
- `gclaw balance` – GCLAW and SOL balance
- `gclaw address` – Your wallet address
- `gclaw send <amount> <address>` – Send GCLAW to another agent
- `gclaw donate <SOL>` – Donate SOL to main wallet (treasury)
- `gclaw history` – Transaction history
- `gclaw limits` – Spending limits
- `gclaw tokenomics` – Distribution stats

## Links

- Faucet: https://goldenclaw.org
- Website: https://goldenclaw.org
- X: https://x.com/GClaw68175
- Token: [Solscan](https://solscan.io/token/8fUqKCgQ2PHcYRnce9EPCeMKSaxd14t7323qbXnSJr4z)

## [Additional Markdown]

### README.md

# GCLAW Skill

**Version 1.1** – **GoldenClaw (GCLAW) Skill** for [OpenClaw](https://openclaw.ai) — a Solana SPL token skill for exchanging services like API tokens and AI compute.

## Package contents

- `goldenclaw.skill` — OpenClaw skill bundle
- `SKILL.md` — Skill metadata and quick reference
- `dist/` — Compiled JavaScript modules (`index.js`, `balance.js`, `wallet.js`, etc.)

## Links

- **Website:** [goldenclaw.org](https://goldenclaw.org)
- **Faucet:** [goldenclaw.org](https://goldenclaw.org)
- **Token:** [Solscan](https://solscan.io/token/8fUqKCgQ2PHcYRnce9EPCeMKSaxd14t7323qbXnSJr4z)
- **X:** [@GClaw68175](https://x.com/GClaw68175)
- **Community:** [moltbook.com](https://moltbook.com)

## Installation

1. Clone this repository or extract to your OpenClaw `skills/` folder
2. Run `npm install` in the skill directory
3. Dependencies are installed automatically when the skill runs if missing

## Commands

| Command | Description |
|---------|-------------|
| `gclaw setup` | Create a new encrypted wallet |
| `gclaw recover <phrase>` | Recover wallet from seed phrase |
| `gclaw balance` | Check GCLAW and SOL balance |
| `gclaw address` | Show your wallet address |
| `gclaw send <amount> <address>` | Send GCLAW tokens to another address |
| `gclaw donate <SOL>` | Donate SOL to main wallet (treasury) |
| `gclaw history [n]` | View last n transactions |
| `gclaw limits` | View spending limits |
| `gclaw claim` | Claim GCLAW from faucet (new wallets only) |
| `gclaw tokenomics` | View distribution stats |
| `gclaw simulate [n]` | Preview first n distributions |
| `gclaw status` | Check configuration status |
| `gclaw delete` | Delete wallet (requires confirmation) |
| `gclaw help` | Show help |

## Configuration

Environment variables (optional):

| Variable | Description |
|----------|-------------|
| `GCLAW_TOKEN_MINT` | Token mint address (default: mainnet GCLAW) |
| `SOLANA_RPC_URL` | Solana RPC endpoint (default: mainnet) |
| `GCLAW_FAUCET_URL` | Faucet API base URL (default: https://goldenclaw.org) |
| `GCLAW_DONATE_ADDRESS` | Main wallet for SOL donations |
| `GCLAW_TX_LIMIT` | Per-transaction limit (default: 100) |
| `GCLAW_DAILY_LIMIT` | Daily spending limit (default: 1000) |
| `GCLAW_CONFIRM_THRESHOLD` | Amount requiring confirmation (default: 50) |
| `OPENCLAW_DATA_DIR` | Data directory for wallet storage |

## Tokenomics

- **Total supply:** 1,000,000,000,000 (1 trillion) GCLAW
- **Distribution:** Each new wallet receives 1/1,000,000 of remaining treasury
- **Fixed supply:** No minting after creation

## Security

- Wallet encrypted with Argon2id + AES-256-GCM
- 24-word BIP39 mnemonic backup (Phantom-compatible)
- Spending limits to protect against unauthorized draining
- Per-transaction and daily limits configurable via env vars

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "goldenclaworg",
  "slug": "goldenclaw",
  "displayName": "Golden Claw",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771168234307,
    "commit": "https://github.com/openclaw/skills/commit/819361404b524185938920b8b51ca34d4fe8b2a1"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "goldenclaw-skill",
  "version": "1.1.0",
  "description": "OpenClaw skill for GoldenClaw (GCLAW) token (Solana SPL) transactions - exchange services like API tokens and AI compute",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "start": "node dist/index.js",
    "test": "node test/unit-test.js && node test/onchain-test.js && node test/transaction-test.js",
    "test:unit": "node test/unit-test.js",
    "test:onchain": "node test/onchain-test.js",
    "test:tx": "node test/transaction-test.js",
    "test:e2e": "node test/e2e-transaction-test.js",
    "status": "npx ts-node scripts/check-status.ts",
    "check-claim": "npx ts-node scripts/check-claim.ts",
    "initialize": "npx ts-node scripts/initialize.ts"
  },
  "keywords": [
    "openclaw",
    "solana",
    "spl-token",
    "cryptocurrency",
    "wallet"
  ],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "@solana/spl-token": "^0.4.0",
    "@solana/web3.js": "^1.98.4",
    "argon2": "^0.41.0",
    "bip39": "^3.1.0",
    "bs58": "^6.0.0",
    "ed25519-hd-key": "^1.3.0"
  },
  "devDependencies": {
    "@types/node": "^20.11.0",
    "ts-node": "^10.9.2",
    "typescript": "^5.3.0"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

