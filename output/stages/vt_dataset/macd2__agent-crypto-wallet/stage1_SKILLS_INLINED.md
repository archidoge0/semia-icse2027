---
name: agentwalletapi
description: OpenclawCash crypto wallet API for AI agents. Use when an agent needs to send native or token transfers, check balances, list wallets, or interact with EVM and Solana wallets programmatically via OpenclawCash.
license: Proprietary
compatibility: Requires network access to https://openclawcash.com
metadata:
  author: agentwalletapi
  version: "1.9.1"
  required_env_vars:
    - AGENTWALLETAPI_KEY
  optional_env_vars:
    - AGENTWALLETAPI_URL
  required_binaries:
    - curl
  optional_binaries:
    - jq
---

# OpenclawCash Agent API

Interact with OpenclawCash-managed wallets to send native assets and tokens, check balances, and execute agent-safe wallet operations across EVM and Solana networks.

## Requirements

- Required env var: `AGENTWALLETAPI_KEY`
- Optional env var: `AGENTWALLETAPI_URL` (default: `https://openclawcash.com`)
- Required local binary: `curl`
- Optional local binary: `jq` (for pretty JSON output in CLI)
- Network access required: `https://openclawcash.com`

## Safety Model

- Start with read-only calls (`wallets`, `wallet`, `balance`, `tokens`) on testnets first.
- High-risk actions are gated:
  - API key permissions in dashboard (`allowWalletCreation`, `allowWalletImport`)
  - Explicit CLI confirmation (`--yes`) for write actions

## Setup

1. Run the setup script to create your `.env` file:
   ```
   bash scripts/setup.sh
   ```
2. Edit the `.env` file in this skill folder and replace the placeholder with your real API key:
   ```
   AGENTWALLETAPI_KEY=ag_your_real_key_here
   ```
3. Get your API key at https://openclawcash.com (sign up, create a wallet, go to API Keys page).

## CLI Tool

Use the included tool script to make API calls directly:

```bash
# Read-only (recommended first)
bash scripts/agentwalletapi.sh wallets
bash scripts/agentwalletapi.sh wallet 2
bash scripts/agentwalletapi.sh wallet "Trading Bot"
bash scripts/agentwalletapi.sh balance 2
bash scripts/agentwalletapi.sh transactions 2
bash scripts/agentwalletapi.sh tokens mainnet

# Write actions (require explicit --yes)
bash scripts/agentwalletapi.sh create "Ops Wallet" sepolia --yes
bash scripts/agentwalletapi.sh import "Treasury Imported" mainnet --yes
# Automation-safe import: read private key from stdin instead of command args
printf '%s' '<private_key>' | bash scripts/agentwalletapi.sh import "Treasury Imported" mainnet - --yes
bash scripts/agentwalletapi.sh transfer 2 0xRecipient 0.01 --yes
bash scripts/agentwalletapi.sh transfer 2 0xRecipient 100 USDC --yes
bash scripts/agentwalletapi.sh quote mainnet WETH USDC 10000000000000000
bash scripts/agentwalletapi.sh swap 2 WETH USDC 10000000000000000 0.5 --yes
```

### Import Input Safety

- Wallet import is optional and not required for normal wallet operations (list, balance, transfer, swap).
- Import works only when the user explicitly enables API key permission `allowWalletImport` in dashboard settings.
- Import execution requires explicit confirmation in the CLI (`--yes` for automation, or interactive `YES` prompt).
- Avoid passing sensitive inputs as CLI arguments when possible (shell history/process logs risk).
- Preferred options:
  - Interactive hidden prompt: omit the private key argument.
  - Automation: pass `-` and pipe input via stdin.

## Base URL

```
https://openclawcash.com
```

## Troubleshooting

If requests fail because of host/URL issues, use this recovery flow:

1. Open `agentwalletapi/.env` and verify `AGENTWALLETAPI_KEY` is set and has no extra spaces.
2. If the API host is wrong or unreachable, set this in the same `.env` file:
   ```
   AGENTWALLETAPI_URL=https://openclawcash.com
   ```
3. Retry a simple read call first:
   ```bash
   bash scripts/agentwalletapi.sh wallets
   ```
4. If it still fails, report the exact error and stop before attempting transfer/swap actions.

## Authentication

The API key is loaded from the `.env` file in this skill folder. For direct HTTP calls, include it as a header:

```
X-Agent-Key: ag_your_key_here
Content-Type: application/json
```

## API Surfaces

- **Agent API (API key auth):** `/api/agent/*`
  - Authenticate with `X-Agent-Key`
  - Used for autonomous agent execution (wallets list/create/import, transactions, balance, transfer, swap, quote, approve)
- **Dashboard/User API (session auth):** `/api/wallets/*`
  - Authenticate with bearer token or `aw_session` cookie
  - Used for user-managed dashboard operations (including wallet import and wallet creation).
  - Dashboard wallet creation now requires `exportPassphrase` (minimum 12 characters).
  - Private-key export requires `exportPassphrase` and is protected by rate limits and temporary lockouts.

## Workflow

1. `GET /api/agent/wallets` - Discover available wallets (id, label, address, network, chain; no balances)
2. `GET /api/agent/wallet?walletId=...` or `?walletLabel=...` - Fetch one wallet with native/token balances
3. Optional wallet lifecycle actions:
   - `POST /api/agent/wallets/create` - Create a new wallet under API-key policy controls
   - `POST /api/agent/wallets/import` - Import a `mainnet` or `solana-mainnet` wallet under API-key policy controls
4. `GET /api/agent/transactions?walletId=...` - Read merged wallet transaction history (on-chain + app-recorded)
5. `GET /api/agent/supported-tokens?network=...` or `?chain=evm|solana` - Get recommended common, well-known token list + guidance
6. `POST /api/agent/token-balance` - Check wallet balances (native + token balances; specific token by symbol/address supported)
7. `POST /api/agent/quote` - Get a Uniswap quote before execution (EVM only)
8. `POST /api/agent/swap` - Execute token swap on Uniswap (EVM) or Jupiter (Solana)
9. `POST /api/agent/transfer` - Send native coin or token on the wallet's chain (optional `chain` guard)
10. Use returned `txHash` values to confirm transactions

## Quick Reference

| Endpoint | Method | Auth | Purpose |
|---|---|---|---|
| `/api/agent/wallets` | GET | Yes | List wallets (discovery only, no balances) |
| `/api/agent/wallet` | GET | Yes | Get one wallet detail with native/token balances |
| `/api/agent/wallets/create` | POST | Yes | Create a new API-key-managed wallet |
| `/api/agent/wallets/import` | POST | Yes | Import a mainnet/solana-mainnet wallet via API key |
| `/api/agent/transactions` | GET | Yes | List per-wallet transaction history |
| `/api/agent/transfer` | POST | Yes | Send native/token transfers (EVM + Solana) |
| `/api/agent/swap` | POST | Yes | Execute DEX swap (Uniswap on EVM, Jupiter on Solana) |
| `/api/agent/quote` | POST | No | Get Uniswap quote (EVM only) |
| `/api/agent/token-balance` | POST | Yes | Check balances |
| `/api/agent/supported-tokens` | GET | No | List recommended common, well-known tokens per network |
| `/api/agent/approve` | POST | Yes | Approve spender for ERC-20 token (EVM only) |

## Agent Wallet Create/Import (Agent API)

Agent-side wallet lifecycle endpoints:

- `POST /api/agent/wallets/create`
- `POST /api/agent/wallets/import`

Behavior notes:
- Both require `X-Agent-Key`.
- Both are gated by API key permissions configured in dashboard:
  - `allowWalletCreation` for create
  - `allowWalletImport` for import
- Both are rate-limited per API key. Exceeding the limit returns `429` with `Retry-After`.
- Agent import supports `mainnet` and `solana-mainnet`.
- Agent wallet create requires:
  - `exportPassphrase` (minimum 12 characters)
  - `confirmExportPassphraseSaved: true`
- Agent-safe create sequence:
  - Save export passphrase in secure storage first.
  - Then call `POST /api/agent/wallets/create` with that passphrase and confirmation.

## Transfer Examples

Send native coin (default when no token specified):
```json
{ "walletId": 2, "to": "0xRecipient...", "amount": "0.01" }
```

Send 100 USDC by symbol:
```json
{ "walletLabel": "Trading Bot", "to": "0xRecipient...", "token": "USDC", "amount": "100" }
```

Send arbitrary ERC-20 by contract address:
```json
{ "walletId": 2, "to": "0xRecipient...", "token": "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48", "amount": "100" }
```

Send SOL by symbol:
```json
{ "walletId": "Q7X2K9P", "to": "SolanaRecipientWalletAddress...", "token": "SOL", "amount": "0.01" }
```

Send SOL with memo (Solana only):
```json
{ "walletId": "Q7X2K9P", "to": "SolanaRecipientWalletAddress...", "token": "SOL", "amount": "0.01", "memo": "payment verification note" }
```

Use `amount` for human-readable values (e.g., "100" = 100 USDC). Use `value` for base units (smallest denomination on each chain).
Use optional `chain: "evm" | "solana"` in agent payloads for explicit chain routing and validation.
`memo` is supported only for Solana transfers and must pass safety validation (max 5 words, max 256 UTF-8 bytes, no control/invisible characters).
For native SOL transfers, the API may auto-adjust requested value to fit platform fee + network fee.
Transfer responses include `requestedValue`, `adjustedValue`, `requestedAmount`, and `adjustedAmount`.

## Token Support Model

- `GET /api/agent/supported-tokens` returns recommended common, well-known tokens plus guidance fields.
- EVM transfer/swap/balance endpoints support **any valid ERC-20 token contract address**.
- Solana transfer/balance endpoints support **any valid SPL mint address**.
- Native tokens appear as `ETH` on EVM and `SOL` on Solana (with chain-specific native token IDs in balance payloads).

## Error Codes

- 200: Success
- 400: Invalid input, insufficient funds, unknown token, or policy violation
- 400 `chain_mismatch`: requested `chain` does not match the selected wallet
- 400 `insufficient_balance`: requested transfer + fees exceed available balance
- 401: Missing/invalid API key
- 404: Wallet not found
- 500: Internal error (retry with corrected payload or reduced amount)

## Policy Constraints

Wallets may have governance policies:
- **Whitelist**: Only transfers to pre-approved addresses allowed
- **Spending Limit**: Max value per transaction (configured per wallet policy)

Violations return HTTP 401 with an explanation message.

## Important Notes

- All POST requests require `Content-Type: application/json`
- EVM token transfers require ETH in the wallet for gas fees
- Solana token transfers require SOL in the wallet for fees
- Solana transfer memos are optional and Solana-only: max 5 words, max 256 UTF-8 bytes, no control/invisible characters
- Solana native transfers account for network fee and can auto-adjust requested transfer amount
- If requested native SOL + platform fee + network fee cannot fit wallet balance, API returns `400 insufficient_balance`
- Swap supports EVM (Uniswap) and Solana (Jupiter); Quote/Approve are EVM-only
- A platform fee (default 1%) is deducted from the token amount
- Use `amount` for simplicity, use `value` for precise base-unit control
- For robust agent behavior:
  - First call `wallets`, then `wallet` (or `token-balance`), then `quote`, then `swap`.
  - On 400 with `insufficient_token_balance`, reduce amount or change token.
- The `.env` file in this skill folder stores your API key — never commit it to version control

## File Structure

```
agentwalletapi/
├── SKILL.md                    # This file
├── .env                        # Your API key (created by setup.sh)
├── scripts/
│   ├── setup.sh                # Creates .env with API key placeholder
│   └── agentwalletapi.sh       # CLI tool for making API calls
└── references/
    └── api-endpoints.md        # Full endpoint documentation
```

See [references/api-endpoints.md](references/api-endpoints.md) for full endpoint details with request/response examples.

## [Additional Markdown]

### references/api-endpoints.md

# OpenclawCash API Endpoint Details

## Requirements

- Required env var: `AGENTWALLETAPI_KEY`
- Optional env var: `AGENTWALLETAPI_URL` (default `https://openclawcash.com`)
- Required local binary for bundled CLI script: `curl`
- Optional local binary: `jq` (used for pretty JSON output when available)
- Network access: `https://openclawcash.com`

## Security Notes

- Start with read-only calls first (`wallets`, `wallet`, `balance`, `supported-tokens`), preferably on testnets.
- Write actions (`create`, `import`, `transfer`, `swap`, `approve`) are high-risk and should use explicit confirmation in the CLI (`--yes`).
- `POST /api/agent/wallets/import` sends a private key to OpenclawCash for encrypted storage and managed execution.
- Wallet import and wallet creation are disabled unless the API key has permission enabled in dashboard (`allowWalletImport`, `allowWalletCreation`).

## API Surfaces

- **Agent API (`/api/agent/*`)**: authenticate with `X-Agent-Key`.
- **Dashboard/User API (`/api/wallets/*`)**: authenticate with bearer token or session cookie.
  - `POST /api/wallets` requires `exportPassphrase` (minimum 12 characters).
  - Private-key export requires `exportPassphrase` and is protected by rate limits and temporary lockouts.

Use Agent API for autonomous execution. Use Dashboard API for user-account management actions.

## List Wallets

```
GET /api/agent/wallets
X-Agent-Key: ag_your_key
```

Returns discovery data only (id/label/address/network/chain). Use `GET /api/agent/wallet` for balances.

Response:
```json
[
  { "id": 2, "label": "Trading Bot", "address": "0x14ae8d93...", "network": "sepolia", "chain": "evm" },
  { "id": 5, "label": "SOL TEST", "address": "GmjrX8...", "network": "solana-devnet", "chain": "solana" }
]
```

## Get Wallet Detail + Balances

```
GET /api/agent/wallet?walletId=2
X-Agent-Key: ag_your_key
```

Alternative:
```
GET /api/agent/wallet?walletLabel=Trading%20Bot
X-Agent-Key: ag_your_key
```

Optional:
```
GET /api/agent/wallet?walletId=2&chain=evm
```

Response:
```json
{
  "id": 2,
  "label": "Trading Bot",
  "address": "0x14ae8d93...",
  "network": "sepolia",
  "chain": "evm",
  "balance": "0.048 ETH",
  "nativeSymbol": "ETH",
  "otherTokenCount": 1,
  "tokenBalances": [
    { "token": "0x0000...0000", "symbol": "ETH", "balance": "0.048", "decimals": 18 },
    { "token": "0xA0b86991...", "symbol": "USDC", "balance": "250.0", "decimals": 6 }
  ]
}
```

## Create Wallet (Agent API)

```
POST /api/agent/wallets/create
Content-Type: application/json
X-Agent-Key: ag_your_key
```

Request:
```json
{
  "label": "Agent Ops Wallet",
  "network": "sepolia",
  "exportPassphrase": "your-strong-passphrase",
  "confirmExportPassphraseSaved": true
}
```

Response:
```json
{
  "id": 12,
  "label": "Agent Ops Wallet",
  "address": "0x1234...",
  "network": "sepolia",
  "chain": "evm"
}
```

Notes:
- API key must have wallet creation enabled (`allowWalletCreation`).
- Endpoint is rate-limited per API key; on limit exceeded returns `429` + `Retry-After`.
- Create requires `exportPassphrase` (minimum 12 characters).
- Agent must persist passphrase first, then send `confirmExportPassphraseSaved: true`.

## Import Wallet (Agent API)

```
POST /api/agent/wallets/import
Content-Type: application/json
X-Agent-Key: ag_your_key
```

Request:
```json
{
  "label": "Treasury Imported",
  "network": "solana-mainnet",
  "privateKey": "..."
}
```

Response:
```json
{
  "id": 13,
  "label": "Treasury Imported",
  "address": "GmjrX8...",
  "network": "solana-mainnet",
  "chain": "solana"
}
```

Notes:
- API key must have wallet import enabled (`allowWalletImport`).
- Supported networks: `mainnet`, `solana-mainnet`.
- Endpoint is rate-limited per API key; on limit exceeded returns `429` + `Retry-After`.

## Wallet Transaction History

```
GET /api/agent/transactions?walletId=2
X-Agent-Key: ag_your_key
```

Alternative:
```
GET /api/agent/transactions?walletLabel=Trading%20Bot
X-Agent-Key: ag_your_key
```
Optional:
```
GET /api/agent/transactions?walletId=2&chain=evm
```

Response:
```json
[
  {
    "id": 0,
    "walletId": 2,
    "hash": "5tS4...sig",
    "to": "GmjrX8...",
    "value": "1000000000",
    "fee": "5000",
    "type": "transfer",
    "status": "confirmed",
    "data": "{\"source\":\"on-chain\",\"direction\":\"incoming\",\"token\":\"SOL\"}",
    "createdAt": "2026-02-19T17:15:00.000Z"
  }
]
```

## Transfer Native or Tokens

```
POST /api/agent/transfer
Content-Type: application/json
X-Agent-Key: ag_your_key
```

### Fields

| Field | Type | Required | Description |
|---|---|---|---|
| walletId | number \| string | One of walletId/walletLabel | Wallet numeric ID or public wallet ID from list wallets |
| walletLabel | string | One of walletId/walletLabel | Wallet name from dashboard |
| chain | string | No | Optional guard: `"evm"` or `"solana"` |
| to | string | Yes | Recipient address (0x... for EVM, base58 for Solana) |
| token | string | No | Token symbol or token address/mint. Defaults to chain native token (ETH/SOL) |
| amount | string | One of amount/value | Human-readable amount (e.g., "100" for 100 USDC) |
| value | string | One of amount/value | Amount in base units (e.g., "100000000" for 100 USDC with 6 decimals) |
| memo | string | No | Solana-only transfer memo. Max 5 words, max 256 UTF-8 bytes, no control/invisible characters |

### Examples

Send 0.01 ETH:
```json
{ "walletId": 2, "to": "0xRecipient...", "amount": "0.01" }
```

Send 100 USDC by symbol:
```json
{ "walletLabel": "Trading Bot", "to": "0xRecipient...", "token": "USDC", "amount": "100" }
```

Send USDC by contract address + base units:
```json
{ "walletId": 2, "to": "0xRecipient...", "token": "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48", "value": "100000000" }
```

Send arbitrary ERC-20 by address + human amount:
```json
{ "walletId": 2, "to": "0xRecipient...", "token": "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48", "amount": "100" }
```

Send 0.01 SOL:
```json
{ "walletId": "Q7X2K9P", "to": "SolanaRecipientWalletAddress...", "token": "SOL", "amount": "0.01" }
```
Send 0.01 SOL with memo:
```json
{ "walletId": "Q7X2K9P", "to": "SolanaRecipientWalletAddress...", "token": "SOL", "amount": "0.01", "memo": "payment verification note" }
```
Optional chain guard example:
```json
{ "chain": "solana", "walletId": "Q7X2K9P", "to": "SolanaRecipientWalletAddress...", "amount": "0.01" }
```

### Response

```json
{
  "txHash": "0xabc123...",
  "status": "confirmed",
  "token": "USDC",
  "tokenAddress": "0xA0b86991...",
  "requestedValue": "100000000",
  "adjustedValue": "100000000",
  "requestedAmount": "100",
  "adjustedAmount": "100",
  "fee": "1000000",
  "feePercent": "1%",
  "feeAmount": "1.0",
  "netValue": "99000000",
  "netAmount": "99.0",
  "feeWalletAddress": "0x...",
  "feeTxHash": "0xdef456...",
  "memo": "payment verification note"
}
```

Behavior notes:
- For native SOL transfers, server estimates network fee and may reduce requested gross amount so transfer + platform fee + network fee fits wallet balance.
- For native SOL with configured Solana fee wallet, recipient transfer and platform fee transfer are sent in one transaction.
- Memo is accepted only for Solana wallets; providing memo on EVM returns `400 invalid_transfer_input`.
- Memo validation: max 5 words, max 256 UTF-8 bytes, rejects control/invisible characters.
- If requested transfer cannot fit after required fees, API returns `400` with code `insufficient_balance`.

## Check Balances

```
POST /api/agent/token-balance
Content-Type: application/json
X-Agent-Key: ag_your_key
```

All balances (native + discovered/default token set):
```json
{ "walletId": 2 }
```

Specific token by symbol:
```json
{ "walletId": 2, "token": "USDC" }
```

Specific token by address/mint:
```json
{ "walletId": 2, "tokenAddress": "0xA0b86991..." }
```

Response:
```json
{
  "balances": [
    { "token": "0x0000...0000", "symbol": "ETH", "balance": "0.048", "decimals": 18 },
    { "token": "0xA0b86991...", "symbol": "USDC", "balance": "250.0", "decimals": 6 },
    { "token": "0xdAC17F...", "symbol": "USDT", "balance": "0", "decimals": 6 }
  ]
}
```

## Supported Tokens

```
GET /api/agent/supported-tokens?network=mainnet
GET /api/agent/supported-tokens?network=sepolia
GET /api/agent/supported-tokens?network=solana-mainnet
GET /api/agent/supported-tokens?network=solana-devnet
GET /api/agent/supported-tokens?chain=solana
```

No authentication required. Returns **recommended common, well-known tokens** for the specified network (defaults to mainnet).
Agents can still use any valid ERC-20 token contract address on EVM and any valid SPL mint on Solana.

Response:
```json
{
  "recommendedTokens": [
    { "address": "0x0000...0000", "symbol": "ETH", "name": "Ether", "decimals": 18 },
    { "address": "0xA0b86991...", "symbol": "USDC", "name": "USD Coin", "decimals": 6 }
  ],
  "guidance": {
    "message": "These are recommended common, well-known tokens. You can still use any valid ERC-20 token on EVM or any valid SPL mint on Solana.",
    "evm": "Any valid ERC-20 token contract address is supported in agent wallet operations.",
    "solana": "Any valid SPL token mint address is supported in agent wallet operations."
  }
}
```

Notes:
- ETH is native and represented as zero-address in API payloads.
- ERC-20 addresses are network-specific (mainnet and sepolia differ).
- SOL is native on Solana and represented by `native:sol`.

## Get Swap Quote (Uniswap v2)

```
POST /api/agent/quote?network=mainnet
Content-Type: application/json
```

Request:
```json
{
  "chain": "evm",
  "tokenIn": "WETH",
  "tokenOut": "USDC",
  "amountIn": "10000000000000000"
}
```

Response:
```json
{
  "amountOut": "31234567",
  "amountOutHuman": "31.234567",
  "amountIn": "10000000000000000",
  "amountInHuman": "0.01",
  "route": "0xC02a... -> 0xA0b8...",
  "feePercent": "0.30%",
  "dex": "uniswap-v2",
  "network": "mainnet"
}
```

## Execute Swap (DEX)

```
POST /api/agent/swap
Content-Type: application/json
X-Agent-Key: ag_your_key
```

Request:
```json
{
  "chain": "evm",
  "walletId": 2,
  "tokenIn": "ETH",
  "tokenOut": "USDC",
  "amountIn": "10000000000000000",
  "slippage": 0.5
}
```

Response:
```json
{
  "txHash": "0xabc123...",
  "status": "confirmed",
  "amountOut": "7791993",
  "amountOutMin": "7753033",
  "tokenIn": "ETH",
  "tokenOut": "USDC",
  "fee": "100000000000000",
  "feePercent": "1%",
  "approvalTxHash": null,
  "feeTxHash": "0xdef456..."
}
```

If balance is insufficient for tokenIn, API returns:
```json
{
  "message": "Insufficient WETH balance in wallet 4. Available: 0 WETH, required: 0.001 WETH.",
  "code": "insufficient_token_balance",
  "walletId": 4,
  "token": "WETH",
  "available": "0",
  "required": "0.001"
}
```

Solana (Jupiter) example:
```json
{
  "chain": "solana",
  "walletId": 5,
  "tokenIn": "SOL",
  "tokenOut": "USDC",
  "amountIn": "10000000",
  "slippage": 0.5
}
```

## Token Approval (ERC-20)

```
POST /api/agent/approve
Content-Type: application/json
X-Agent-Key: ag_your_key
```

Request:
```json
{
  "chain": "evm",
  "walletId": 2,
  "tokenAddress": "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48",
  "spender": "0x7a250d5630B4cF539739dF2C5dAcb4c659F2488D",
  "amount": "1000000000"
}
```

Response:
```json
{
  "txHash": "0xabc123...",
  "status": "confirmed"
}
```

Notes:
- Use base units for `amount` (e.g., USDC 1000 with 6 decimals = `1000000000`).
- ETH (native token) does not require approval.
- Wallet must have ETH for gas.

## Networks

- **mainnet**: Ethereum Mainnet (real ETH, all tokens)
- **sepolia**: Sepolia Testnet (test ETH, limited token selection: ETH, USDC, WETH, LINK)
- **solana-mainnet**: Solana Mainnet (real SOL + SPL tokens)
- **solana-devnet**: Solana Devnet (dev SOL + test SPL tokens)

Network is fixed at wallet creation and cannot be changed.

## Important Notes

- EVM token transfers require ETH in the wallet for gas fees
- Solana token transfers require SOL in the wallet for transaction fees
- Native SOL transfers account for network fee and may return adjusted transfer values in response
- Swap supports EVM (Uniswap) and Solana (Jupiter); Quote/Approve are EVM-only
- Platform fee is deducted from the token amount (not ETH), consistent with ETH transfers
- Use `amount` for simplicity (human-readable), use `value` when you need precise base-unit control
- Optional `chain` guard is supported on agent endpoints; mismatches return `400` with `code: "chain_mismatch"`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "macd2",
  "slug": "agent-crypto-wallet",
  "displayName": "OpenClawCash",
  "latest": {
    "version": "1.9.1",
    "publishedAt": 1771861748375,
    "commit": "https://github.com/openclaw/skills/commit/276a44f3d789343bda55c3e4d3a7bb244b84cb74"
  },
  "history": [
    {
      "version": "1.9.0",
      "publishedAt": 1771638324503,
      "commit": "https://github.com/openclaw/skills/commit/f3647f2fb1a126c646de7d6fa65fe9b2c04a93c8"
    },
    {
      "version": "1.8.0",
      "publishedAt": 1771550607266,
      "commit": "https://github.com/openclaw/skills/commit/3c1c9a4aa7214bb832524e8ab899a8afc5d37fd2"
    }
  ]
}
```

### scripts/agentwalletapi.sh

```shell
#!/bin/bash
# OpenclawCash CLI Tool
# Usage: ./agentwalletapi.sh <command> [options]
#
# Requirements: curl (jq optional for pretty output)
# Sensitive env var: AGENTWALLETAPI_KEY (in .env)
#
# Commands:
#   wallets                     List all wallets
#   wallet <walletId|walletLabel> [chain]   Get one wallet detail with balances
#   create <label> [network] [--yes]    Create a wallet (default network: sepolia)
#   import <label> <network> [privateKey|-] [--yes]   Import wallet (network: mainnet|solana-mainnet)
#   transactions <walletId> [chain]     List merged transaction history for a wallet
#   balance <walletId> [token] [chain]  Check balances for a wallet
#   transfer <walletId> <to> <amount> [token] [chain] [--yes]   Send native/token transfer
#   tokens [network] [chain]            List supported tokens (default: mainnet)
#   quote <network> <tokenIn> <tokenOut> <amountInBaseUnits> [chain]   Get swap quote
#   swap <walletId> <tokenIn> <tokenOut> <amountInBaseUnits> [slippage] [chain] [--yes]
#   approve <walletId> <tokenAddress> <spender> <amountBaseUnits> [chain] [--yes]   Approve ERC-20 allowance

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
ENV_FILE="$SKILL_DIR/.env"

if [ ! -f "$ENV_FILE" ]; then
    echo "Error: .env file not found. Run setup first:"
    echo "  bash $SKILL_DIR/scripts/setup.sh"
    exit 1
fi

source "$ENV_FILE"

if [ -z "$AGENTWALLETAPI_KEY" ] || [ "$AGENTWALLETAPI_KEY" = "ag_your_api_key_here" ]; then
    echo "Error: API key not configured. Edit $ENV_FILE and set AGENTWALLETAPI_KEY."
    exit 1
fi

if ! command -v curl >/dev/null 2>&1; then
    echo "Error: curl is required but not installed."
    exit 1
fi

BASE_URL="${AGENTWALLETAPI_URL:-https://openclawcash.com}"

FORCE_RISKY=0
FILTERED_ARGS=()
for arg in "$@"; do
    if [ "$arg" = "--yes" ]; then
        FORCE_RISKY=1
    else
        FILTERED_ARGS+=("$arg")
    fi
done
set -- "${FILTERED_ARGS[@]}"
COMMAND="$1"

json_escape_var() {
    DEST_VAR="$1"
    VALUE="${2-}"
    VALUE="${VALUE//\\/\\\\}"
    VALUE="${VALUE//\"/\\\"}"
    VALUE="${VALUE//$'\n'/\\n}"
    VALUE="${VALUE//$'\r'/\\r}"
    VALUE="${VALUE//$'\t'/\\t}"
    printf -v "$DEST_VAR" '%s' "$VALUE"
}

url_encode_var() {
    DEST_VAR="$1"
    VALUE="${2-}"
    ENCODED=""
    for (( i=0; i<${#VALUE}; i++ )); do
        CHAR="${VALUE:i:1}"
        case "$CHAR" in
            [a-zA-Z0-9.~_-]) ENCODED+="$CHAR" ;;
            *)
                printf -v HEX '%%%02X' "'$CHAR"
                ENCODED+="$HEX"
                ;;
        esac
    done
    printf -v "$DEST_VAR" '%s' "$ENCODED"
}

append_query_param() {
    DEST_VAR="$1"
    KEY="$2"
    RAW_VALUE="$3"
    URL="${!DEST_VAR}"
    url_encode_var ENCODED_VALUE "$RAW_VALUE"
    if [[ "$URL" == *\?* ]]; then
        URL="${URL}&${KEY}=${ENCODED_VALUE}"
    else
        URL="${URL}?${KEY}=${ENCODED_VALUE}"
    fi
    printf -v "$DEST_VAR" '%s' "$URL"
}

require_uint() {
    NAME="$1"
    VALUE="$2"
    if ! [[ "$VALUE" =~ ^[0-9]+$ ]]; then
        echo "Error: $NAME must be an unsigned integer."
        exit 1
    fi
}

require_decimal() {
    NAME="$1"
    VALUE="$2"
    if ! [[ "$VALUE" =~ ^[0-9]+([.][0-9]+)?$ ]]; then
        echo "Error: $NAME must be a number."
        exit 1
    fi
}

pretty_print_json() {
    if command -v jq >/dev/null 2>&1; then
        jq . 2>/dev/null || cat
    else
        cat
    fi
}

confirm_risky_action() {
    ACTION="$1"
    if [ "$FORCE_RISKY" -eq 1 ]; then
        return 0
    fi

    if [ ! -t 0 ]; then
        echo "Error: $ACTION is a high-risk action. Re-run with --yes to confirm."
        exit 1
    fi

    echo "WARNING: $ACTION can move funds or import sensitive keys."
    echo "Target API host: $BASE_URL"
    printf "Type YES to continue: "
    read -r ANSWER
    if [ "$ANSWER" != "YES" ]; then
        echo "Cancelled."
        exit 1
    fi
}

case "$COMMAND" in
    wallets)
        curl -s -H "X-Agent-Key: $AGENTWALLETAPI_KEY" \
            "$BASE_URL/api/agent/wallets" | pretty_print_json
        ;;

    wallet)
        SELECTOR="$2"
        CHAIN="$3"
        if [ -z "$SELECTOR" ]; then
            echo "Usage: agentwalletapi.sh wallet <walletId|walletLabel> [chain]"
            exit 1
        fi
        if echo "$SELECTOR" | grep -Eq '^[0-9]+$'; then
            URL="$BASE_URL/api/agent/wallet?walletId=$SELECTOR"
        else
            URL="$BASE_URL/api/agent/wallet"
            append_query_param URL "walletLabel" "$SELECTOR"
        fi
        if [ -n "$CHAIN" ]; then
            append_query_param URL "chain" "$CHAIN"
        fi
        curl -s -H "X-Agent-Key: $AGENTWALLETAPI_KEY" \
            "$URL" | pretty_print_json
        ;;

    create)
        confirm_risky_action "Wallet creation"
        LABEL="$2"
        NETWORK="${3:-sepolia}"
        if [ -z "$LABEL" ]; then
            echo "Usage: agentwalletapi.sh create <label> [network] [--yes]"
            echo "  network options: sepolia | mainnet | solana-devnet | solana-testnet | solana-mainnet"
            exit 1
        fi
        json_escape_var LABEL_ESC "$LABEL"
        json_escape_var NETWORK_ESC "$NETWORK"
        BODY="{\"label\":\"$LABEL_ESC\",\"network\":\"$NETWORK_ESC\"}"
        curl -s -X POST \
            -H "X-Agent-Key: $AGENTWALLETAPI_KEY" \
            -H "Content-Type: application/json" \
            -d "$BODY" \
            "$BASE_URL/api/agent/wallets/create" | pretty_print_json
        ;;

    import)
        confirm_risky_action "Wallet import"
        if [ "$FORCE_RISKY" -eq 1 ]; then
            echo "Import confirmation accepted via --yes."
        fi
        LABEL="$2"
        NETWORK="$3"
        PRIVATE_KEY="$4"
        if [ -z "$LABEL" ] || [ -z "$NETWORK" ]; then
            echo "Usage: agentwalletapi.sh import <label> <network> [privateKey|-] [--yes]"
            echo "  network options: mainnet | solana-mainnet"
            echo "  pass '-' to read private key from stdin (recommended for automation)"
            exit 1
        fi
        if [ "$PRIVATE_KEY" = "-" ]; then
            if [ -t 0 ]; then
                echo "Error: private key input set to '-' but stdin is empty."
                echo "Example: printf '%s' '<private_key>' | agentwalletapi.sh import <label> <network> - --yes"
                exit 1
            fi
            IFS= read -r PRIVATE_KEY
        elif [ -n "$PRIVATE_KEY" ]; then
            echo "WARNING: passing private key as a CLI argument can leak in shell history/process logs."
            echo "Safer options: omit [privateKey] for hidden prompt, or pass '-' and pipe via stdin."
        fi
        if [ -z "$PRIVATE_KEY" ]; then
            if [ ! -t 0 ]; then
                echo "Error: private key missing. Provide as argument or run interactively to be prompted."
                exit 1
            fi
            printf "Enter private key (input hidden): "
            stty -echo
            read -r PRIVATE_KEY
            stty echo
            echo ""
        fi
        json_escape_var LABEL_ESC "$LABEL"
        json_escape_var NETWORK_ESC "$NETWORK"
        json_escape_var PRIVATE_KEY_ESC "$PRIVATE_KEY"
        BODY="{\"label\":\"$LABEL_ESC\",\"network\":\"$NETWORK_ESC\",\"privateKey\":\"$PRIVATE_KEY_ESC\"}"
        curl -s -X POST \
            -H "X-Agent-Key: $AGENTWALLETAPI_KEY" \
            -H "Content-Type: application/json" \
            -d "$BODY" \
            "$BASE_URL/api/agent/wallets/import" | pretty_print_json
        unset PRIVATE_KEY
        unset BODY
        ;;

    transactions)
        WALLET_ID="$2"
        CHAIN="$3"
        if [ -z "$WALLET_ID" ]; then
            echo "Usage: agentwalletapi.sh transactions <walletId> [chain]"
            exit 1
        fi
        require_uint "walletId" "$WALLET_ID"
        URL="$BASE_URL/api/agent/transactions?walletId=$WALLET_ID"
        if [ -n "$CHAIN" ]; then
            append_query_param URL "chain" "$CHAIN"
        fi
        curl -s -H "X-Agent-Key: $AGENTWALLETAPI_KEY" \
            "$URL" | pretty_print_json
        ;;

    balance)
        WALLET_ID="$2"
        TOKEN_FILTER="$3"
        CHAIN="$4"
        if [ -z "$WALLET_ID" ]; then
            echo "Usage: agentwalletapi.sh balance <walletId> [token] [chain]"
            exit 1
        fi
        require_uint "walletId" "$WALLET_ID"
        BODY="{\"walletId\": $WALLET_ID"
        if [ -n "$TOKEN_FILTER" ]; then
            json_escape_var TOKEN_FILTER_ESC "$TOKEN_FILTER"
            BODY="$BODY, \"token\": \"$TOKEN_FILTER_ESC\""
        fi
        if [ -n "$CHAIN" ]; then
            json_escape_var CHAIN_ESC "$CHAIN"
            BODY="$BODY, \"chain\": \"$CHAIN_ESC\""
        fi
        BODY="$BODY}"
        curl -s -X POST \
            -H "X-Agent-Key: $AGENTWALLETAPI_KEY" \
            -H "Content-Type: application/json" \
            -d "$BODY" \
            "$BASE_URL/api/agent/token-balance" | pretty_print_json
        ;;

    transfer)
        confirm_risky_action "Transfer"
        WALLET_ID="$2"
        TO="$3"
        AMOUNT="$4"
        TOKEN="${5:-ETH}"
        CHAIN="$6"
        if [ -z "$WALLET_ID" ] || [ -z "$TO" ] || [ -z "$AMOUNT" ]; then
            echo "Usage: agentwalletapi.sh transfer <walletId> <to> <amount> [token] [chain]"
            echo "  token defaults to the wallet's native token (ETH/SOL) if not specified"
            exit 1
        fi
        require_uint "walletId" "$WALLET_ID"
        json_escape_var TO_ESC "$TO"
        json_escape_var AMOUNT_ESC "$AMOUNT"
        BODY="{\"walletId\": $WALLET_ID, \"to\": \"$TO_ESC\", \"amount\": \"$AMOUNT_ESC\""
        if [ "$TOKEN" != "ETH" ]; then
            json_escape_var TOKEN_ESC "$TOKEN"
            BODY="$BODY, \"token\": \"$TOKEN_ESC\""
        fi
        if [ -n "$CHAIN" ]; then
            json_escape_var CHAIN_ESC "$CHAIN"
            BODY="$BODY, \"chain\": \"$CHAIN_ESC\""
        fi
        BODY="$BODY}"
        curl -s -X POST \
            -H "X-Agent-Key: $AGENTWALLETAPI_KEY" \
            -H "Content-Type: application/json" \
            -d "$BODY" \
            "$BASE_URL/api/agent/transfer" | pretty_print_json
        ;;

    tokens)
        NETWORK="${2:-mainnet}"
        CHAIN="$3"
        URL="$BASE_URL/api/agent/supported-tokens"
        append_query_param URL "network" "$NETWORK"
        if [ -n "$CHAIN" ]; then
            append_query_param URL "chain" "$CHAIN"
        fi
        curl -s "$URL" | pretty_print_json
        ;;

    quote)
        NETWORK="$2"
        TOKEN_IN="$3"
        TOKEN_OUT="$4"
        AMOUNT_IN="$5"
        CHAIN="$6"
        if [ -z "$NETWORK" ] || [ -z "$TOKEN_IN" ] || [ -z "$TOKEN_OUT" ] || [ -z "$AMOUNT_IN" ]; then
            echo "Usage: agentwalletapi.sh quote <network> <tokenIn> <tokenOut> <amountInBaseUnits> [chain]"
            exit 1
        fi
        json_escape_var TOKEN_IN_ESC "$TOKEN_IN"
        json_escape_var TOKEN_OUT_ESC "$TOKEN_OUT"
        json_escape_var AMOUNT_IN_ESC "$AMOUNT_IN"
        BODY="{\"tokenIn\":\"$TOKEN_IN_ESC\",\"tokenOut\":\"$TOKEN_OUT_ESC\",\"amountIn\":\"$AMOUNT_IN_ESC\""
        if [ -n "$CHAIN" ]; then
            json_escape_var CHAIN_ESC "$CHAIN"
            BODY="$BODY, \"chain\": \"$CHAIN_ESC\""
        fi
        BODY="$BODY}"
        URL="$BASE_URL/api/agent/quote"
        append_query_param URL "network" "$NETWORK"
        curl -s -X POST \
            -H "Content-Type: application/json" \
            -d "$BODY" \
            "$URL" | pretty_print_json
        ;;

    swap)
        confirm_risky_action "Swap"
        WALLET_ID="$2"
        TOKEN_IN="$3"
        TOKEN_OUT="$4"
        AMOUNT_IN="$5"
        SLIPPAGE="${6:-0.5}"
        CHAIN="$7"
        if [ -z "$WALLET_ID" ] || [ -z "$TOKEN_IN" ] || [ -z "$TOKEN_OUT" ] || [ -z "$AMOUNT_IN" ]; then
            echo "Usage: agentwalletapi.sh swap <walletId> <tokenIn> <tokenOut> <amountInBaseUnits> [slippage] [chain]"
            exit 1
        fi
        require_uint "walletId" "$WALLET_ID"
        require_decimal "slippage" "$SLIPPAGE"
        json_escape_var TOKEN_IN_ESC "$TOKEN_IN"
        json_escape_var TOKEN_OUT_ESC "$TOKEN_OUT"
        json_escape_var AMOUNT_IN_ESC "$AMOUNT_IN"
        BODY="{\"walletId\":$WALLET_ID,\"tokenIn\":\"$TOKEN_IN_ESC\",\"tokenOut\":\"$TOKEN_OUT_ESC\",\"amountIn\":\"$AMOUNT_IN_ESC\",\"slippage\":$SLIPPAGE"
        if [ -n "$CHAIN" ]; then
            json_escape_var CHAIN_ESC "$CHAIN"
            BODY="$BODY, \"chain\": \"$CHAIN_ESC\""
        fi
        BODY="$BODY}"
        curl -s -X POST \
            -H "X-Agent-Key: $AGENTWALLETAPI_KEY" \
            -H "Content-Type: application/json" \
            -d "$BODY" \
            "$BASE_URL/api/agent/swap" | pretty_print_json
        ;;

    approve)
        confirm_risky_action "Token approval"
        WALLET_ID="$2"
        TOKEN_ADDRESS="$3"
        SPENDER="$4"
        AMOUNT="$5"
        CHAIN="$6"
        if [ -z "$WALLET_ID" ] || [ -z "$TOKEN_ADDRESS" ] || [ -z "$SPENDER" ] || [ -z "$AMOUNT" ]; then
            echo "Usage: agentwalletapi.sh approve <walletId> <tokenAddress> <spender> <amountBaseUnits> [chain]"
            exit 1
        fi
        require_uint "walletId" "$WALLET_ID"
        json_escape_var TOKEN_ADDRESS_ESC "$TOKEN_ADDRESS"
        json_escape_var SPENDER_ESC "$SPENDER"
        json_escape_var AMOUNT_ESC "$AMOUNT"
        BODY="{\"walletId\":$WALLET_ID,\"tokenAddress\":\"$TOKEN_ADDRESS_ESC\",\"spender\":\"$SPENDER_ESC\",\"amount\":\"$AMOUNT_ESC\""
        if [ -n "$CHAIN" ]; then
            json_escape_var CHAIN_ESC "$CHAIN"
            BODY="$BODY, \"chain\": \"$CHAIN_ESC\""
        fi
        BODY="$BODY}"
        curl -s -X POST \
            -H "X-Agent-Key: $AGENTWALLETAPI_KEY" \
            -H "Content-Type: application/json" \
            -d "$BODY" \
            "$BASE_URL/api/agent/approve" | pretty_print_json
        ;;

    *)
        echo "OpenclawCash CLI Tool"
        echo ""
        echo "Usage: agentwalletapi.sh <command> [options]"
        echo ""
        echo "Commands:"
        echo "  wallets                                    List all wallets"
        echo "  wallet <walletId|walletLabel> [chain]              Get one wallet detail with balances"
        echo "  create <label> [network] [--yes]                   Create wallet (default network: sepolia)"
        echo "  import <label> <network> [privateKey] [--yes]      Import wallet (mainnet|solana-mainnet)"
        echo "  transactions <walletId> [chain]                    List wallet transaction history"
        echo "  balance <walletId> [token] [chain]                 Check balances"
        echo "  transfer <walletId> <to> <amount> [token] [chain] [--yes]  Send native/token transfer"
        echo "  tokens [network] [chain]                           List supported tokens"
        echo "  quote <network> <tokenIn> <tokenOut> <amountInBaseUnits> [chain]  Get swap quote"
        echo "  swap <walletId> <tokenIn> <tokenOut> <amountInBaseUnits> [slippage] [chain] [--yes]  Execute swap"
        echo "  approve <walletId> <tokenAddress> <spender> <amountBaseUnits> [chain] [--yes]  Approve allowance"
        echo ""
        echo "Examples:"
        echo "  agentwalletapi.sh wallets"
        echo "  agentwalletapi.sh create 'Ops Wallet' sepolia --yes"
        echo "  agentwalletapi.sh import 'Treasury Imported' mainnet --yes"
        echo "  agentwalletapi.sh transactions 2"
        echo "  agentwalletapi.sh balance 2"
        echo "  agentwalletapi.sh transfer 2 0xRecipient 0.01 --yes"
        echo "  agentwalletapi.sh transfer 2 0xRecipient 100 USDC --yes"
        echo "  agentwalletapi.sh tokens mainnet"
        echo "  agentwalletapi.sh quote mainnet WETH USDC 10000000000000000"
        echo "  agentwalletapi.sh swap 2 ETH USDC 10000000000000000 0.5 --yes"
        echo "  agentwalletapi.sh approve 2 0xA0b86991... 0xSpender... 1000000000 --yes"
        ;;
esac
```

### scripts/setup.sh

```shell
#!/bin/bash
# OpenclawCash Skill Setup
# Creates the .env file for API key configuration

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
ENV_FILE="$SKILL_DIR/.env"

if [ -f "$ENV_FILE" ]; then
    echo "Found existing .env at $ENV_FILE"
    source "$ENV_FILE"
    if [ -n "$AGENTWALLETAPI_KEY" ] && [ "$AGENTWALLETAPI_KEY" != "ag_your_api_key_here" ]; then
        echo "API key is configured."
        exit 0
    else
        echo "API key is not set. Please edit $ENV_FILE and add your key."
        exit 1
    fi
fi

cat > "$ENV_FILE" << 'EOF'
# OpenclawCash Configuration
# Required binary: curl
# Optional binary: jq (for pretty JSON output in CLI)
# Required env var: AGENTWALLETAPI_KEY
# Optional env var: AGENTWALLETAPI_URL
# Get your API key at https://openclawcash.com (API Keys page)
AGENTWALLETAPI_KEY=ag_your_api_key_here
AGENTWALLETAPI_URL=https://openclawcash.com
EOF

echo "Created $ENV_FILE"
echo "Edit the file and replace ag_your_api_key_here with your actual API key."
echo "Get your key at https://openclawcash.com"
```

