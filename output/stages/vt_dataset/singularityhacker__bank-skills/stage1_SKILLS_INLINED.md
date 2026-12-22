---
name: bank-skill
version: 0.1.4
description: Traditional banking via Wise API + on-chain token swaps on Base
homepage: https://github.com/singularityhacker/bank-skills
metadata: {"openclaw":{"emoji":"🏦","requires":{"bins":["python"],"env":["WISE_API_TOKEN"]},"primaryEnv":"WISE_API_TOKEN","optionalEnv":["WISE_PROFILE_ID","CLAWBANK_WALLET_PASSWORD","BASE_RPC_URL"]}}
---

# Bank Skill

## Purpose

Gives AI agents **traditional banking** capabilities (via Wise API) and **on-chain token operations** (via Uniswap on Base). Agents can check balances, send money, retrieve account details, create Ethereum wallets, swap tokens, and send tokens—all through a single skill.

## Prerequisites

**For Banking (Wise API):**
- `WISE_API_TOKEN` environment variable (required)
- Optional: `WISE_PROFILE_ID` (defaults to first available profile)

**For Token Operations (Base Network):**
- Optional: `CLAWBANK_WALLET_PASSWORD` (wallet keystore password, defaults to "clawbank-default")
- Optional: `BASE_RPC_URL` (Base RPC endpoint, defaults to https://mainnet.base.org)

## Operations

### Banking Operations (Wise API)

#### 1. Check Balance

**Purpose:** Query Wise multi-currency balances for the configured profile.

**Inputs:**
- `action`: `"balance"` (required)
- `currency`: Currency code filter, e.g. `"USD"` (optional — returns all if omitted)

**Outputs:**
- JSON array of balance objects, each with `currency`, `amount`, and `reservedAmount`

**Usage:**
```bash
echo '{"action": "balance"}' | ./run.sh
echo '{"action": "balance", "currency": "USD"}' | ./run.sh
```

**Example output:**
```json
{
  "success": true,
  "balances": [
    {"currency": "USD", "amount": 1250.00, "reservedAmount": 0.00},
    {"currency": "EUR", "amount": 500.75, "reservedAmount": 10.00}
  ]
}
```

#### 2. Get Receive Details

**Purpose:** Retrieve account number, routing number, IBAN, and related info so others can send you payments.

**Inputs:**
- `action`: `"receive-details"` (required)
- `currency`: Currency code, e.g. `"USD"` (optional — returns all if omitted)

**Outputs:**
- JSON object with account holder name, account number, routing number (or IBAN/SWIFT for non-USD), and bank name

**Usage:**
```bash
echo '{"action": "receive-details"}' | ./run.sh
echo '{"action": "receive-details", "currency": "USD"}' | ./run.sh
```

**Example output:**
```json
{
  "success": true,
  "details": [
    {
      "currency": "USD",
      "accountHolder": "Your Business Name",
      "accountNumber": "1234567890",
      "routingNumber": "026073150",
      "bankName": "Community Federal Savings Bank"
    }
  ]
}
```

#### 3. Send Money

**Purpose:** Initiate a transfer from your Wise balance to a recipient.

**Inputs:**
- `action`: `"send"` (required)
- `sourceCurrency`: Source currency code, e.g. `"USD"` (required)
- `targetCurrency`: Target currency code, e.g. `"EUR"` (required)
- `amount`: Amount to send as a number (required)
- `recipientName`: Full name of the recipient (required)
- `recipientAccount`: Recipient account number or IBAN (required)

**Additional fields for USD ACH transfers:**
- `recipientRoutingNumber`: 9-digit ABA routing number (required)
- `recipientCountry`: Two-letter country code, e.g. `"US"` (required)
- `recipientAddress`: Street address (required)
- `recipientCity`: City (required)
- `recipientState`: State code, e.g. `"NY"` (required)
- `recipientPostCode`: ZIP/postal code (required)
- `recipientAccountType`: `"CHECKING"` or `"SAVINGS"` (optional, defaults to `"CHECKING"`)

**Outputs:**
- JSON object with transfer ID, status, and confirmation details

**USD ACH Transfer Example:**
```bash
echo '{
  "action": "send",
  "sourceCurrency": "USD",
  "targetCurrency": "USD",
  "amount": 100.00,
  "recipientName": "John Smith",
  "recipientAccount": "123456789",
  "recipientRoutingNumber": "111000025",
  "recipientCountry": "US",
  "recipientAddress": "123 Main St",
  "recipientCity": "New York",
  "recipientState": "NY",
  "recipientPostCode": "10001",
  "recipientAccountType": "CHECKING"
}' | ./run.sh
```

**EUR IBAN Transfer Example (simpler):**
```bash
echo '{
  "action": "send",
  "sourceCurrency": "USD",
  "targetCurrency": "EUR",
  "amount": 100.00,
  "recipientName": "Jane Doe",
  "recipientAccount": "DE89370400440532013000"
}' | ./run.sh
```

**Example output:**
```json
{
  "success": true,
  "transfer": {
    "id": 12345678,
    "status": "processing",
    "sourceAmount": 100.00,
    "sourceCurrency": "USD",
    "targetAmount": 93.50,
    "targetCurrency": "EUR"
  }
}
```

### Token Operations (Base Network)

#### 4. Create Wallet

**Purpose:** Generate a new Ethereum wallet for token operations on Base.

**Inputs:**
- `action`: `"create-wallet"` (required)

**Outputs:**
- Wallet address (keystore saved to `~/.clawbank/wallet.json`)

**Usage:**
```bash
echo '{"action": "create-wallet"}' | ./run.sh
```

#### 5. Get Wallet

**Purpose:** Get current wallet address and ETH balance on Base.

**Inputs:**
- `action`: `"get-wallet"` (required)

**Outputs:**
- Wallet address and ETH balance

**Usage:**
```bash
echo '{"action": "get-wallet"}' | ./run.sh
```

#### 6. Set Target Token

**Purpose:** Set the target token address for swaps.

**Inputs:**
- `action`: `"set-target-token"` (required)
- `tokenAddress`: ERC-20 contract address on Base (required)

**Usage:**
```bash
echo '{"action": "set-target-token", "tokenAddress": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"}' | ./run.sh
```

#### 7. Get Sweep Config

**Purpose:** View current target token and swap history.

**Inputs:**
- `action`: `"get-sweep-config"` (required)

**Usage:**
```bash
echo '{"action": "get-sweep-config"}' | ./run.sh
```

#### 8. Get Token Balance

**Purpose:** Check ERC-20 token balance for the wallet.

**Inputs:**
- `action`: `"get-token-balance"` (required)
- `tokenAddress`: ERC-20 contract address (required)

**Usage:**
```bash
echo '{"action": "get-token-balance", "tokenAddress": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"}' | ./run.sh
```

#### 9. Buy Token

**Purpose:** Swap ETH for any token on Base via Uniswap (universal V3+V4 support).

**Inputs:**
- `action`: `"buy-token"` (required)
- `amountEth`: Amount of ETH to swap (required)

**Outputs:**
- Transaction hash, amount in, amount out, status

**Usage:**
```bash
echo '{"action": "buy-token", "amountEth": 0.001}' | ./run.sh
```

**Supported tokens:** Any ERC-20 with WETH liquidity on Base (USDC, DAI, WBTC, ClawBank, etc.)

#### 10. Send Token

**Purpose:** Send ERC-20 tokens or native ETH from the wallet.

**Inputs:**
- `action`: `"send-token"` (required)
- `tokenAddress`: ERC-20 contract address, or "ETH" for native ETH (required)
- `toAddress`: Recipient wallet address (required)
- `amount`: Amount to send in token units (required)

**Usage:**
```bash
echo '{"action": "send-token", "tokenAddress": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913", "toAddress": "0x...", "amount": 5.0}' | ./run.sh
```

#### 11. Export Private Key

**Purpose:** Export wallet's private key for recovery or import.

**Inputs:**
- `action`: `"export-private-key"` (required)

**Outputs:**
- Private key (hex string) and wallet address

**Usage:**
```bash
echo '{"action": "export-private-key"}' | ./run.sh
```

## Failure Modes

**Banking Operations:**
- **Missing `WISE_API_TOKEN`:** Returns `{"success": false, "error": "WISE_API_TOKEN environment variable is not set"}`. Set the token and retry.
- **Invalid API token:** Returns `{"success": false, "error": "Authentication failed — check your WISE_API_TOKEN"}`.
- **Insufficient funds:** Returns `{"success": false, "error": "Insufficient funds in USD balance"}`. Check balance before retrying.
- **Invalid recipient details:** Returns `{"success": false, "error": "Invalid recipient account details"}`.

**Token Operations:**
- **No wallet:** Returns `{"success": false, "error": "Wallet does not exist. Call create-wallet first"}`.
- **Insufficient ETH:** Returns `{"success": false, "error": "Insufficient balance. Have X ETH, need Y + 0.001 for gas"}`.
- **No target token set:** Returns `{"success": false, "error": "No target token set. Call set-target-token first"}`.
- **No liquidity pool:** Returns `{"success": false, "error": "No liquidity pool found for [token]"}`.
- **Unknown action:** Returns `{"success": false, "error": "Unknown action: <action>"}`. See Operations section for valid actions.

## When to Use

**Banking:** Check balances, send international transfers, share account details for receiving payments

**Token Operations:** Create wallets, swap tokens on Base (any token with Uniswap liquidity), send tokens, track balances

## When Not to Use

- Do not use Wise for crypto on/off-ramps (Wise restricts crypto)
- Do not use with accounts holding significant funds (R&D only)
- Token operations require Base network access and ETH for gas

## Technical Details

**Token Swap Implementation:**
- Hybrid V3+V4 routing (tries V3 first, falls back to V4 for tokens with hooks)
- Supports any token with WETH liquidity on Base
- Automatic fee tier detection (0.05%, 0.3%, 1%)
- Gas costs: ~250k (V3) or ~450k (V4)

**Security:**
- Wallet keystore encrypted with password
- Private keys never logged or exposed
- All transactions signed locally
- No external API calls for token operations (direct blockchain interaction)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the bank-skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.4] - 2026-02-08

### Added
- Self-contained skill with embedded Python source code
- All bankskills modules included in skill directory
- pyproject.toml for dependency management

### Changed
- Made skill fully self-contained for direct GitHub installation
- Skill now works standalone without requiring project root

### Fixed
- Skill now includes all Python code needed to execute
- Fixed missing source code issue in skills.sh installations

## [0.1.3] - 2026-02-08

### Added
- README.md included in npm package
- Complete Python source code in package

## [0.1.2] - 2026-02-08

### Fixed
- Removed example-skill from distribution

## [0.1.1] - 2026-02-08

### Added
- README.md for npm package page
- Security section in documentation

## [0.1.0] - 2026-02-08

### Added
- Initial release
- Check balance operation
- Get receive details operation  
- Send money operation (USD ACH and EUR IBAN)
- MCP Desktop Extension (.mcpb)
- CLI interface
- MCP server interface
- Comprehensive test suite (127 tests)

### Security
- Environment variable-based API key management
- IP whitelisting support via Wise dashboard
- Token redaction in logs and error messages

### README.md

<div align="center">

![Bank Skills Banner](./lobster-bank.png)

# Bank Skills

[![npm version](https://img.shields.io/npm/v/@singularityhacker/bank-skill?color=blue)](https://www.npmjs.com/package/@singularityhacker/bank-skill)
[![MCP Extension](https://img.shields.io/badge/MCP-Download%20.mcpb-purple?logo=anthropic)](https://github.com/singularityhacker/bank-skills/raw/main/dist/bank-skills-0.1.0.mcpb)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Tests](https://img.shields.io/badge/tests-174%20passing-brightgreen.svg)](./tests)
[![GitHub Repo](https://img.shields.io/badge/GitHub-singularityhacker%2Fbank--skills-181717?logo=github)](https://github.com/singularityhacker/bank-skills)

</div>

A comprehensive skill pack that gives AI agents both **traditional banking** (via [Wise API](https://docs.wise.com/api-reference)) and **on-chain token operations** (via Uniswap on Base). Agents can check balances, send money, share account details, create wallets, and swap tokens—all through a standard skill package compatible with CLI and MCP.

- **Skills.sh:** https://skills.sh/singularityhacker/bank-skills/bank-skill 
- **NPM:** https://www.npmjs.com/package/@singularityhacker/bank-skill
- **ClawHub:** https://clawhub.ai/singularityhacker/bank-skills
- **MCP Extension (.mcpb):** [Download for Claude Desktop](https://github.com/singularityhacker/bank-skills/raw/main/dist/bank-skills-0.1.0.mcpb) 

## Features

### Traditional Banking (Wise API)
- **Check balances** — Query multi-currency balances for your Wise profile
- **Send money** — Initiate international transfers (quote → recipient → transfer → fund)
- **Share receive details** — Get account number, routing number, IBAN, and related info for receiving payments

### On-Chain Token Operations (Base Network)
- **Create wallet** — Generate Ethereum wallet for token operations
- **Token swaps** — Buy any token with ETH via Uniswap (V3 + V4 support)
- **Token transfers** — Send ERC-20 tokens or native ETH
- **Balance tracking** — Check ETH and token balances
- **Sweep configuration** — Set target token and view swap history

![ClawBank Sweeper Architecture](./sweeper-dark.png)

*The sweeper workflow: Deposits land in your Wise account, agents detect new balances, fund the on-chain wallet, swap ETH for target tokens via Uniswap, and log all transactions to sweep.config.*

## Prerequisites

1. A [Wise](https://wise.com) personal account
2. A Wise **business** account (required for API access)
3. API token generated from Settings → API tokens (2FA required)

## Setup

Configure credentials via environment variables:

| Variable | Required | Description |
|----------|----------|-------------|
| `WISE_API_TOKEN` | Yes | Personal API token from Wise dashboard |
| `WISE_PROFILE_ID` | No | Profile ID (defaults to first available) |
| `CLAWBANK_WALLET_PASSWORD` | No | Sweeper wallet keystore password (default: clawbank-default) |
| `BASE_RPC_URL` | No | Base chain RPC (default: https://mainnet.base.org) |

The skill reads credentials from the environment at runtime. Do not store tokens in config files that other skills might access.

## Security & API Key Management

### How API Keys Are Stored

This skill follows the standard convention used across the skills ecosystem: **API keys are never stored in the skill code**. Instead, they're read from environment variables at runtime.

**Storage varies by deployment method:**

| Method | Storage Location | Security |
|--------|-----------------|----------|
| **Claude Desktop (.mcpb)** | OS credential manager (Keychain/Windows Credential Manager) | ✅ Encrypted, secure |
| **CLI / Direct Usage** | Shell environment (`export WISE_API_TOKEN='...'`) | ⚠️ User-managed |
| **OpenClaw/ClawdBot** | `~/.openclaw/openclaw.json` under `skills.entries.bank-skill.env` | ⚠️ File permissions |
| **MCP Server** | Shell environment | ⚠️ User-managed |

**The skill's responsibility:** 
- ✅ Read from `WISE_API_TOKEN` environment variable
- ✅ Fail gracefully with clear error if missing
- ✅ Never log or expose the token value
- ✅ Declare requirements in SKILL.md metadata

**Your responsibility:**
- Set the environment variable before running
- Keep your API token secure
- Don't commit tokens to version control

### Wise API Security Features

Wise provides additional security controls for API tokens:

- **IP Address Whitelisting** — Restrict API token usage to specific IP addresses in your Wise dashboard (Settings → API Tokens). This prevents unauthorized access even if your token is compromised.
- **2FA Required** — Token generation requires two-factor authentication
- **Token Scopes** — Business accounts can create tokens with limited permissions
- **Token Rotation** — Generate new tokens and revoke old ones at any time

**Recommended:** Enable IP whitelisting for production use to limit token usage to your server/workstation IP addresses.

## Surfaces

- **MCP Desktop Extension** — .mcpb bundle for Claude Desktop (double-click install)
- **Skill package** — SKILL.md + run.sh for agent discovery and invocation
- **CLI** — Terminal commands for testing and scripting
- **MCP Server** — Standalone server for MCP-compatible frameworks

## Quick Start

### For Claude Desktop Users (MCP Extension)

**Requirements:**
- Claude Desktop 1.1+ with UV runtime support
- Wise Business Account with API access
- macOS, Windows, or Linux (no manual setup needed)

**Installation:**

1. **Download** `dist/bank-skills-0.1.0.mcpb` (120KB)
2. **Install** — Double-click the file OR Settings → Extensions → Install Extension
3. **Configure** — Enter your Wise API token in the settings UI (stored securely in Keychain)
4. **Restart** Claude Desktop
5. **Test** — Ask Claude: "Check my Wise balance" or "Create a wallet for token swaps"

**Getting Your API Token:**

1. Log in to your [Wise Business Account](https://wise.com)
2. Go to Settings → API Tokens
3. Create a new token (requires 2FA)
4. Copy and paste into Claude Desktop extension settings

**Available Tools (11 Total):**

**Banking Tools (3):**
- `check_balance` — Query Wise multi-currency balances
- `get_receive_details` — Get account/routing details for receiving payments
- `send_money` — Initiate international transfers

**Token Tools (8):**
- `create_wallet` — Generate Ethereum wallet on Base (stores encrypted keystore locally)
- `get_wallet` — Get wallet address and ETH balance
- `export_private_key` — Export private key for wallet recovery/import
- `set_target_token` — Set target token for swaps (any ERC-20 on Base)
- `get_sweep_config` — View current target token and swap history
- `get_token_balance` — Check ERC-20 token balance
- `buy_token` — Swap ETH → any token on Base (universal Uniswap support)
- `send_token` — Send ERC-20 tokens or native ETH

**Test Prompts:**

*Banking:*
```
"Check my Wise balance"
"What are my USD account details for receiving money?"
"Send $10 to John Smith at account 123456789, routing 111000025..."
```

*Token Operations:*
```
"Create a wallet for token swaps"
"Set target token to 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"  (USDC)
"Buy 0.001 ETH worth of USDC"
"What's my USDC balance?"
"Send 5 USDC to 0x..."
```

**Troubleshooting:**
- If tools don't appear: restart Claude Desktop completely
- If you get "not configured" error: verify API token is set in Settings → Extensions
- For transfer errors: ensure you provide all required fields (routing number, address, etc. for USD)

### For Developers / CLI Users

```bash
# Install dependencies
uv sync

# Set your API token
export WISE_API_TOKEN='your-api-key-here'

# Check balances
uv run python -m bankskills.cli.bank.main balance

# Get receive details (account/routing info)
uv run python -m bankskills.cli.bank.main receive-details

# Send money (USD ACH example)
uv run python -m bankskills.cli.bank.main send \
  --source-currency USD --target-currency USD \
  --amount 10.00 \
  --recipient-name "John Smith" \
  --recipient-account "123456789" \
  --recipient-routing-number "111000025" \
  --recipient-country US \
  --recipient-address "123 Main St" \
  --recipient-city "New York" \
  --recipient-state NY \
  --recipient-post-code "10001"
```

## CLI Usage

### Check Balances

```bash
# All currencies
uv run python -m bankskills.cli.bank.main balance

# JSON output
uv run python -m bankskills.cli.bank.main balance --json

# Filter by currency
uv run python -m bankskills.cli.bank.main balance --currency USD
```

### Get Receive Details

```bash
# All currencies
uv run python -m bankskills.cli.bank.main receive-details

# Filter by currency
uv run python -m bankskills.cli.bank.main receive-details --currency USD --json
```

### Send Money

**USD ACH Transfer:**

```bash
uv run python -m bankskills.cli.bank.main send \
  --source-currency USD --target-currency USD \
  --amount 10.00 \
  --recipient-name "Recipient Name" \
  --recipient-account "123456789" \
  --recipient-routing-number "111000025" \
  --recipient-country US \
  --recipient-address "123 Main St" \
  --recipient-city "New York" \
  --recipient-state NY \
  --recipient-post-code "10001" \
  --recipient-account-type CHECKING
```

**EUR IBAN Transfer:**

```bash
uv run python -m bankskills.cli.bank.main send \
  --source-currency USD --target-currency EUR \
  --amount 10.00 \
  --recipient-name "Recipient Name" \
  --recipient-account "DE89370400440532013000"
```

## Skill Package Usage

The skill can be invoked via `run.sh` with JSON input:

```bash
# Balance
echo '{"action": "balance"}' | skills/bank-skill/run.sh

# Receive details
echo '{"action": "receive-details", "currency": "USD"}' | skills/bank-skill/run.sh

# Send money
echo '{
  "action": "send",
  "sourceCurrency": "USD",
  "targetCurrency": "USD",
  "amount": 10.0,
  "recipientName": "Recipient Name",
  "recipientAccount": "123456789",
  "recipientRoutingNumber": "111000025",
  "recipientCountry": "US",
  "recipientAddress": "123 Main St",
  "recipientCity": "New York",
  "recipientState": "NY",
  "recipientPostCode": "10001"
}' | skills/bank-skill/run.sh
```

## Token Swaps on Base

The token swap feature supports **any ERC-20 token with WETH liquidity** on Base via Uniswap.

### How It Works

**Hybrid V3+V4 Routing:**
1. **Tries V3 first** — Tests common fee tiers (0.05%, 0.3%, 1%)
2. **Falls back to V4** — For tokens with V4 pools (like ClawBank with hooks)
3. **Automatic detection** — Seamlessly routes to the best available pool

**Supported Tokens:**
- ✅ USDC, DAI, WBTC, and other standard tokens (V3 pools)
- ✅ ClawBank and other V4 tokens with hooks
- ✅ Any token with WETH liquidity on Base
- ✅ Automatically supports new token listings

**Verified Working:**
- **USDC:** V3 swap, 0.001 ETH → 3.91 USDC ([tx](https://basescan.org/tx/006afdeb6aa723a651042ab8640ca18b59e205d0ee1e35f0011f3b46d36d92a9))
- **ClawBank:** V4 swap, 0.002 ETH → 3.6M ClawBank ([tx](https://basescan.org/tx/c8558197b15f2e7e806b90f6c723be9f0fecffd77927014e465f39941489bb12))

### Example Usage

```python
# Via MCP tools in Claude Desktop:
set_target_token("0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913")  # USDC
buy_token(0.001)  # Buys ~$2 of USDC

set_target_token("0x16332535E2c27da578bC2e82bEb09Ce9d3C8EB07")  # ClawBank
buy_token(0.002)  # Buys ~3.6M ClawBank
```

**Gas Costs:**
- V3 swaps: ~250k gas (~$0.01)
- V4 swaps: ~450k gas (~$0.02)

## MCP Server

Start the MCP server:

```bash
export WISE_API_TOKEN='your-api-key-here'
uv run python -m bankskills.mcp.server
```

**All Available Tools (11):**

**Banking Tools:**
- `check_balance` — Query Wise multi-currency balances
- `get_receive_details` — Get account/routing details for receiving payments
- `send_money` — Initiate international transfers

**Token Tools:**
- `create_wallet` — Generate Ethereum wallet on Base
- `get_wallet` — Get wallet address and ETH balance
- `export_private_key` — Export private key for recovery
- `set_target_token` — Set target token for swaps
- `get_sweep_config` — View target token and swap history
- `get_token_balance` — Check ERC-20 token balance
- `buy_token` — Swap ETH → any token (universal Uniswap support)
- `send_token` — Send ERC-20 tokens or native ETH

## Running Tests

```bash
# Run all tests
uv run pytest tests/ -v

# Run specific test suites
uv run pytest tests/test_sweeper.py -v  # Token swap tests
uv run pytest tests/test_17_mcp_bank_tools.py -v  # Banking MCP tests
```

**Test Coverage:** 174 tests passing
- Banking operations (Wise API)
- Token operations (wallet, swaps, transfers)
- MCP tool schemas and availability
- V3/V4 hybrid swap logic
- Error handling and validation

## Development

The project structure:

```
bank-skills/
├── src/bankskills/           # Core implementation (primary source)
│   ├── cli/bank/             # CLI commands
│   ├── core/bank/            # Wise API client & operations
│   ├── mcp/                  # MCP server
│   └── runtime/              # Skill runner
├── skills/bank-skill/        # Packaged skill (self-contained)
│   ├── bankskills/           # Copy of src/bankskills/ (synced)
│   ├── SKILL.md              # Skill documentation
│   └── run.sh                # Skill entry point
├── scripts/                  # Build and sync scripts
│   └── sync-skill-code.sh    # Sync src/ to skills/
├── tests/                    # Test suite
└── publish/                  # Build/bundle scripts
```

### Making Code Changes

After editing code in `src/bankskills/`, sync it to the skill package and MCP extension:

```bash
# Sync to skill package
./scripts/sync-skill-code.sh

# Sync to MCP extension (for sweeper/wallet modules)
cp src/bankskills/sweeper.py mcp-extension/server/sweeper.py
cp src/bankskills/wallet.py mcp-extension/server/wallet.py

# Rebuild MCP extension
./scripts/build-mcpb.sh
```

This ensures consistency across:
- `skills/bank-skill/` (skill package)
- `mcp-extension/` (Claude Desktop extension)
- `dist/bank-skills-0.1.0.mcpb` (distributable bundle)

## Tool Reference

### Banking Tools (Wise API)

#### `check_balance`
Query Wise multi-currency balances for the configured profile.

**Parameters:**
- `currency` (optional) — Filter by currency code (e.g., "USD", "EUR")

**Returns:** List of balances with amounts and currency codes

#### `get_receive_details`
Get account/routing details for receiving payments in various currencies.

**Parameters:**
- `currency` (optional) — Filter by currency code

**Returns:** Account numbers, routing numbers, IBANs, and bank details

#### `send_money`
Initiate international transfer via Wise.

**Parameters:**
- `source_currency` — Source currency (e.g., "USD")
- `target_currency` — Target currency
- `amount` — Amount to send
- `recipient_name` — Full name of recipient
- `recipient_account` — Account number or IBAN
- `recipient_routing_number` — For USD: 9-digit ABA routing number
- `recipient_country` — Two-letter country code (e.g., "US", "DE")
- `recipient_account_type` — For USD: "CHECKING" or "SAVINGS"
- `recipient_address`, `recipient_city`, `recipient_state`, `recipient_post_code` — Required for USD ACH

**Returns:** Transfer ID, status, and amount details

### Token Tools (Base Network)

#### `create_wallet`
Generate a new Ethereum wallet for token operations on Base.

**Parameters:** None

**Returns:** Wallet address (keystore saved to `~/.clawbank/wallet.json`)

#### `get_wallet`
Get the current wallet address and ETH balance on Base.

**Parameters:** None

**Returns:** Wallet address and ETH balance

#### `export_private_key`
Export the wallet's private key for recovery or import into other wallets.

**Parameters:** None

**Returns:** Private key (hex string) and wallet address

**⚠️ Warning:** Keep private keys secure. Anyone with the key has full control of the wallet.

#### `set_target_token`
Set the target token address for swaps.

**Parameters:**
- `token_address` — ERC-20 contract address on Base (e.g., "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913" for USDC)

**Returns:** Token address and symbol

#### `get_sweep_config`
View current target token configuration and recent swap history.

**Parameters:** None

**Returns:** Target token address, symbol, network, and last 10 swaps

#### `get_token_balance`
Check ERC-20 token balance for the wallet.

**Parameters:**
- `token_address` — ERC-20 contract address

**Returns:** Token symbol, balance (human-readable), and raw balance

#### `buy_token`
Swap ETH for any token on Base via Uniswap.

**How it works:**
- Tries Uniswap V3 first (0.05%, 0.3%, 1% fee tiers) — works for 95% of tokens
- Falls back to Uniswap V4 for tokens with custom pools (e.g., ClawBank)
- Automatic routing, no manual configuration needed

**Parameters:**
- `amount_eth` — Amount of ETH to swap (reserves 0.001 ETH for gas)

**Returns:** Transaction hash, amount in, amount out, status

**Supported tokens:** Any ERC-20 with WETH liquidity on Base (USDC, DAI, WBTC, ClawBank, etc.)

**Example:**
```python
set_target_token("0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913")  # USDC
buy_token(0.001)  # Buys ~$2 USDC via V3
```

#### `send_token`
Send ERC-20 tokens or native ETH from the wallet.

**Parameters:**
- `token_address` — ERC-20 contract address, or "ETH"/"native" for ETH
- `to_address` — Recipient wallet address
- `amount` — Amount to send (in token units, decimals handled automatically)

**Returns:** Transaction hash and status

## Disclaimer

Banking is heavily regulated and requires KYC. You must create a business bank account and assume full liability. This project is for **R&D and exploration only**.

- Use at your own risk
- Do not use a personal bank account
- Do not connect an agent to an account holding significant funds
- Wise restricts crypto use; avoid crypto on/off-ramps
- Automation may conflict with Wise's terms of service—review before use


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "singularityhacker",
  "slug": "bank-skills",
  "displayName": "Bank Skills",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771219134235,
    "commit": "https://github.com/openclaw/skills/commit/abe05a85d8266c8497eb26bc0771a7eb660009c6"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770593503346,
      "commit": "https://github.com/openclaw/skills/commit/63b32da6d5b2261f7aea62a8ea6f8738f38cd53d"
    }
  ]
}
```

### bankskills/__init__.py

```python
"""
Skill Shop - A factory system for creating, testing, and publishing AI agent skills.

This package provides the core infrastructure for building skills that can be
distributed across multiple registries (skills.sh, ClawHub, skillsmp.com).
"""

__version__ = "0.1.0"
```

### bankskills/core/__init__.py

```python
"""
Core business logic - pure Python with no UI or MCP dependencies.

This module contains the fundamental functionality that powers skills.
All business logic should live here, separate from presentation layers.
"""
```

### bankskills/core/bank/__init__.py

```python
"""Bank skill core logic — Wise API integration."""
```

### bankskills/core/bank/account_details.py

```python
"""Fetch account/receive details from the Wise API."""

from typing import Any, Dict, List, Optional

from bankskills.core.bank.client import WiseClient
from bankskills.core.bank.profiles import resolve_profile_id


class AccountDetailsError(Exception):
    """Raised when account details fetch fails."""


def fetch_account_details(
    client: WiseClient,
    profile_id: Optional[str] = None,
    currency: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Fetch account/receive details for the given profile.

    Args:
        client: Configured WiseClient.
        profile_id: Profile ID (resolved automatically if None).
        currency: Optional currency filter (e.g. "USD").

    Returns:
        List of account detail dicts per currency with fields like
        accountHolder, accountNumber, routingNumber, iban, bankName, etc.

    Raises:
        AccountDetailsError: on API error.
    """
    pid = resolve_profile_id(client, profile_id or client.credentials.profile_id)

    resp = client.get(f"/v1/profiles/{pid}/account-details")

    if resp.status_code == 401:
        raise AccountDetailsError("Authentication failed — check your WISE_API_TOKEN")
    if resp.status_code == 404:
        raise AccountDetailsError(f"Profile {pid} not found")
    if resp.status_code >= 500:
        raise AccountDetailsError(f"Wise API server error: HTTP {resp.status_code}")
    if resp.status_code != 200:
        raise AccountDetailsError(f"Unexpected API error: HTTP {resp.status_code}")

    raw = resp.json()

    details = []
    for entry in raw:
        # Wise API may return currency as string or as {"code": "USD", "name": "..."}
        raw_currency = entry.get("currency")
        if isinstance(raw_currency, dict):
            currency_code = (raw_currency.get("code") or "").strip() or None
        else:
            currency_code = (raw_currency or "").strip() or None

        detail: Dict[str, Any] = {
            "currency": currency_code,
            "accountHolder": (entry.get("title") or "").strip(),
        }

        # Wise API uses receiveOptions[].details[] with type/body (not key/value)
        for option in entry.get("receiveOptions", []):
            for field in option.get("details", []):
                dtype = (field.get("type") or "").strip().upper()
                body = (field.get("body") or "").strip()
                if not body:
                    continue
                if dtype == "ACCOUNT_HOLDER":
                    detail["accountHolder"] = body or detail.get("accountHolder", "")
                elif dtype == "ACCOUNT_NUMBER":
                    detail["accountNumber"] = body
                elif dtype in ("ROUTING_NUMBER", "SORT_CODE", "BANK_CODE"):
                    detail["routingNumber"] = body
                elif dtype == "IBAN":
                    detail["iban"] = body
                elif dtype in ("SWIFT_CODE", "SWIFT / BIC", "BIC"):
                    detail["swiftBic"] = body
                elif dtype in ("BANK_NAME", "BANK NAME"):
                    detail["bankName"] = body
                elif dtype == "ADDRESS":
                    detail["address"] = body

        details.append(detail)

    if currency:
        currency_upper = currency.upper()
        details = [d for d in details if (d.get("currency") or "").upper() == currency_upper]

    return details
```

### bankskills/core/bank/balances.py

```python
"""Fetch balances from the Wise API."""

from typing import Any, Dict, List, Optional

from bankskills.core.bank.client import WiseClient
from bankskills.core.bank.profiles import resolve_profile_id


class BalanceError(Exception):
    """Raised when balance fetch fails."""


def fetch_balances(
    client: WiseClient,
    profile_id: Optional[str] = None,
    currency: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Fetch balances for the given profile.

    Args:
        client: Configured WiseClient.
        profile_id: Profile ID (resolved automatically if None).
        currency: Optional currency filter (e.g. "USD").

    Returns:
        List of balance dicts with at least currency, amount, reservedAmount.

    Raises:
        BalanceError: on API error.
    """
    pid = resolve_profile_id(client, profile_id or client.credentials.profile_id)

    params = {"types": "STANDARD"}
    resp = client.get(f"/v4/profiles/{pid}/balances", params=params)

    if resp.status_code == 401:
        raise BalanceError("Authentication failed — check your WISE_API_TOKEN")
    if resp.status_code == 404:
        raise BalanceError(f"Profile {pid} not found")
    if resp.status_code >= 500:
        raise BalanceError(f"Wise API server error: HTTP {resp.status_code}")
    if resp.status_code != 200:
        raise BalanceError(f"Unexpected API error: HTTP {resp.status_code}")

    raw_balances = resp.json()

    balances = []
    for b in raw_balances:
        entry = {
            "currency": b.get("currency"),
            "amount": b.get("amount", {}).get("value", 0),
            "reservedAmount": b.get("amount", {}).get("reserved", 0),
        }
        balances.append(entry)

    if currency:
        currency_upper = currency.upper()
        balances = [b for b in balances if b["currency"] == currency_upper]

    return balances
```

### bankskills/core/bank/client.py

```python
"""Wise API client."""

from typing import Any, Dict, Optional

import httpx

from bankskills.core.bank.credentials import WiseCredentials, load_credentials


class WiseClient:
    """HTTP client for the Wise API."""

    def __init__(
        self,
        credentials: Optional[WiseCredentials] = None,
        base_url: Optional[str] = None,
    ):
        self.credentials = credentials or load_credentials()
        self.base_url = base_url or "https://api.wise.com"

    def _headers(self) -> Dict[str, str]:
        return {
            "Authorization": f"Bearer {self.credentials.api_token}",
            "Content-Type": "application/json",
        }

    def get(self, path: str, params: Optional[Dict[str, Any]] = None) -> httpx.Response:
        url = f"{self.base_url}{path}"
        return httpx.get(url, headers=self._headers(), params=params)

    def post(self, path: str, json_body: Optional[Dict[str, Any]] = None) -> httpx.Response:
        url = f"{self.base_url}{path}"
        return httpx.post(url, headers=self._headers(), json=json_body)
```

### bankskills/core/bank/credentials.py

```python
"""Credential handling for the bank skill.

Reads Wise API credentials from environment variables.
Never logs or includes the API token in error messages.
"""

import os
from dataclasses import dataclass
from typing import Optional


class MissingCredentialError(Exception):
    """Raised when a required credential is not set."""


@dataclass
class WiseCredentials:
    api_token: str
    profile_id: Optional[str] = None

    def __repr__(self) -> str:
        return "WiseCredentials(api_token='***', profile_id={!r})".format(self.profile_id)

    def __str__(self) -> str:
        return self.__repr__()


def load_credentials() -> WiseCredentials:
    """Load Wise credentials from environment variables.

    Reads:
        WISE_API_TOKEN (required)
        WISE_PROFILE_ID (optional)

    Returns:
        WiseCredentials instance.

    Raises:
        MissingCredentialError: if WISE_API_TOKEN is missing or empty.
    """
    token = os.environ.get("WISE_API_TOKEN", "").strip()
    if not token:
        raise MissingCredentialError(
            "WISE_API_TOKEN environment variable is not set"
        )

    profile_id = os.environ.get("WISE_PROFILE_ID", "").strip() or None

    return WiseCredentials(api_token=token, profile_id=profile_id)
```

### bankskills/core/bank/handler.py

```python
"""Bank skill handler — entry point for run.sh dispatching.

Reads JSON from stdin, routes to the correct action, and outputs JSON to stdout.
"""

import json
import sys
from typing import Any, Dict

from bankskills.core.bank.credentials import MissingCredentialError, load_credentials
from bankskills.core.bank.client import WiseClient


def handle(input_data: Dict[str, Any]) -> Dict[str, Any]:
    """Route an action to the appropriate core function.

    Args:
        input_data: Parsed JSON input with at least an "action" key.

    Returns:
        JSON-serializable result dict.
    """
    action = input_data.get("action", "").strip()

    if not action:
        return {"success": False, "error": "Missing 'action' field. Use: balance, receive-details, send"}

    try:
        credentials = load_credentials()
    except MissingCredentialError as e:
        return {"success": False, "error": str(e)}

    client = WiseClient(credentials=credentials)

    if action == "balance":
        return _handle_balance(client, input_data)
    elif action == "receive-details":
        return _handle_receive_details(client, input_data)
    elif action == "send":
        return _handle_send(client, input_data)
    else:
        return {"success": False, "error": f"Unknown action: {action}"}


def _handle_balance(client: WiseClient, input_data: Dict[str, Any]) -> Dict[str, Any]:
    from bankskills.core.bank.balances import BalanceError, fetch_balances

    currency = input_data.get("currency")
    try:
        balances = fetch_balances(client, currency=currency)
        return {"success": True, "balances": balances}
    except BalanceError as e:
        return {"success": False, "error": str(e)}


def _handle_receive_details(client: WiseClient, input_data: Dict[str, Any]) -> Dict[str, Any]:
    from bankskills.core.bank.account_details import AccountDetailsError, fetch_account_details

    currency = input_data.get("currency")
    try:
        details = fetch_account_details(client, currency=currency)
        return {"success": True, "details": details}
    except AccountDetailsError as e:
        return {"success": False, "error": str(e)}


def _handle_send(client: WiseClient, input_data: Dict[str, Any]) -> Dict[str, Any]:
    from bankskills.core.bank.transfer import InsufficientFundsError, TransferError, send_money

    required = ["sourceCurrency", "targetCurrency", "amount", "recipientName", "recipientAccount"]
    missing = [f for f in required if f not in input_data]
    if missing:
        return {"success": False, "error": f"Missing required fields: {', '.join(missing)}"}

    try:
        result = send_money(
            client,
            source_currency=input_data["sourceCurrency"],
            target_currency=input_data["targetCurrency"],
            amount=float(input_data["amount"]),
            recipient_name=input_data["recipientName"],
            recipient_account=input_data["recipientAccount"],
            recipient_routing_number=input_data.get("recipientRoutingNumber"),
            recipient_country=input_data.get("recipientCountry"),
            recipient_account_type=input_data.get("recipientAccountType"),
            recipient_address=input_data.get("recipientAddress"),
            recipient_city=input_data.get("recipientCity"),
            recipient_state=input_data.get("recipientState"),
            recipient_post_code=input_data.get("recipientPostCode"),
        )
        return {"success": True, "transfer": result}
    except InsufficientFundsError as e:
        return {"success": False, "error": str(e)}
    except TransferError as e:
        return {"success": False, "error": str(e)}


def main():
    """CLI entry point: read JSON from stdin, dispatch, print JSON to stdout."""
    # Read action from args or stdin
    input_data = {}

    # Check for action as first CLI arg
    args = sys.argv[1:]
    if args:
        input_data["action"] = args[0]

    # Read JSON from stdin if available
    if not sys.stdin.isatty():
        try:
            stdin_text = sys.stdin.read().strip()
            if stdin_text:
                stdin_data = json.loads(stdin_text)
                # stdin overrides / merges with args
                input_data.update(stdin_data)
        except json.JSONDecodeError as e:
            result = {"success": False, "error": f"Invalid JSON input: {e}"}
            json.dump(result, sys.stdout, indent=2)
            print()
            sys.exit(1)

    result = handle(input_data)

    json.dump(result, sys.stdout, indent=2)
    print()

    if not result.get("success", False):
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### bankskills/core/bank/profiles.py

```python
"""Profile resolution for Wise API."""

from typing import Optional

from bankskills.core.bank.client import WiseClient


class ProfileError(Exception):
    """Raised when profile cannot be resolved."""


def resolve_profile_id(client: WiseClient, profile_id: Optional[str] = None) -> str:
    """Resolve the Wise profile ID.

    If *profile_id* is provided, return it directly.
    Otherwise, fetch profiles from the API and return the first one.

    Raises:
        ProfileError: if no profiles are available.
    """
    if profile_id:
        return profile_id

    resp = client.get("/v2/profiles")
    if resp.status_code != 200:
        msg = f"Failed to fetch profiles: HTTP {resp.status_code}"
        if resp.status_code == 401:
            msg += ". Check that WISE_API_TOKEN is valid."
        raise ProfileError(msg)

    profiles = resp.json()
    if not profiles:
        raise ProfileError("No profiles found for this API token")

    return str(profiles[0]["id"])
```

### bankskills/core/bank/transfer.py

```python
"""Send money via the Wise API (quote -> recipient -> transfer -> fund)."""

from typing import Any, Dict, Optional

from bankskills.core.bank.client import WiseClient
from bankskills.core.bank.profiles import resolve_profile_id


class TransferError(Exception):
    """Raised when any step of the transfer flow fails."""


class InsufficientFundsError(TransferError):
    """Raised when the source balance has insufficient funds."""


def send_money(
    client: WiseClient,
    source_currency: str,
    target_currency: str,
    amount: float,
    recipient_name: str,
    recipient_account: str,
    profile_id: Optional[str] = None,
    recipient_routing_number: Optional[str] = None,
    recipient_country: Optional[str] = None,
    recipient_account_type: Optional[str] = None,
    recipient_address: Optional[str] = None,
    recipient_city: Optional[str] = None,
    recipient_state: Optional[str] = None,
    recipient_post_code: Optional[str] = None,
) -> Dict[str, Any]:
    """Execute the full Wise transfer flow.

    Steps:
        1. Create quote
        2. Get account requirements (Wise's dynamic forms)
        3. Create recipient
        4. Create transfer
        5. Fund transfer from balance

    Args:
        client: Configured WiseClient.
        source_currency: e.g. "USD".
        target_currency: e.g. "EUR".
        amount: Amount to send.
        recipient_name: Full name of recipient.
        recipient_account: Account number or IBAN.
        profile_id: Optional profile ID (resolved automatically).
        recipient_routing_number: Required for USD: 9-digit ABA routing number.
        recipient_country: Two-letter country code (e.g. US, DE). Required for USD ACH.
        recipient_account_type: For USD ACH: CHECKING or SAVINGS (default CHECKING).
        recipient_address: For USD ACH: street address (firstLine). Required for USD.
        recipient_city: For USD ACH: city. Required for USD.
        recipient_state: For USD ACH: state code (e.g. OH, NY). Optional.
        recipient_post_code: For USD ACH: post/ZIP code. Required for USD.

    Returns:
        Dict with transfer id, status, and amount details.

    Raises:
        TransferError: on any API failure.
    """
    pid = resolve_profile_id(client, profile_id or client.credentials.profile_id)

    # Step 1: Create quote
    quote = _create_quote(client, pid, source_currency, target_currency, amount)

    # Step 2: Get account requirements (Wise's dynamic forms approach)
    # This tells us exactly what fields Wise needs for this currency pair
    requirements = _get_account_requirements(
        client,
        source_currency=source_currency,
        target_currency=target_currency,
        amount=amount,
    )
    
    # Step 3: Create recipient using the requirements
    recipient = _create_recipient(
        client,
        pid,
        recipient_name,
        recipient_account,
        target_currency,
        recipient_routing_number=recipient_routing_number,
        recipient_country=recipient_country,
        recipient_account_type=recipient_account_type,
        recipient_address=recipient_address,
        recipient_city=recipient_city,
        recipient_state=recipient_state,
        recipient_post_code=recipient_post_code,
        requirements=requirements,
    )

    # Step 4: Create transfer
    transfer = _create_transfer(client, quote["id"], recipient["id"])

    # Step 5: Fund transfer
    _fund_transfer(client, pid, transfer["id"])

    return {
        "id": transfer["id"],
        "status": transfer.get("status", "processing"),
        "sourceAmount": amount,
        "sourceCurrency": source_currency,
        "targetAmount": quote.get("targetAmount", amount),
        "targetCurrency": target_currency,
    }


def _create_quote(
    client: WiseClient,
    profile_id: str,
    source_currency: str,
    target_currency: str,
    amount: float,
) -> Dict[str, Any]:
    resp = client.post(
        "/v3/profiles/{}/quotes".format(profile_id),
        json_body={
            "sourceCurrency": source_currency,
            "targetCurrency": target_currency,
            "sourceAmount": amount,
            "targetAmount": None,
        },
    )
    if resp.status_code == 401:
        raise TransferError("Authentication failed — check your WISE_API_TOKEN")
    if resp.status_code not in (200, 201):
        raise TransferError(f"Failed to create quote: HTTP {resp.status_code}")
    return resp.json()


def _get_account_requirements(
    client: WiseClient,
    source_currency: str,
    target_currency: str,
    amount: float,
) -> Dict[str, Any]:
    """Fetch account requirements from Wise's dynamic forms API."""
    params = {
        "source": source_currency,
        "target": target_currency,
        "sourceAmount": amount,
    }
    resp = client.get("/v1/account-requirements", params=params)
    if resp.status_code not in (200, 201):
        raise TransferError(f"Failed to fetch account requirements: HTTP {resp.status_code}")
    
    requirements = resp.json()
    
    return requirements


def _looks_like_iban(s: str) -> bool:
    """True if s looks like an IBAN (2 letters, 2 digits, then 11–30 alphanumeric)."""
    s = (s or "").strip().upper()
    if len(s) < 15 or len(s) > 34:
        return False
    if len(s) < 4:
        return False
    return s[0].isalpha() and s[1].isalpha() and s[2].isdigit() and s[3].isdigit() and all(c.isalnum() for c in s[4:])


def _create_recipient(
    client: WiseClient,
    profile_id: str,
    name: str,
    account: str,
    currency: str,
    recipient_routing_number: Optional[str] = None,
    recipient_country: Optional[str] = None,
    recipient_account_type: Optional[str] = None,
    recipient_address: Optional[str] = None,
    recipient_city: Optional[str] = None,
    recipient_state: Optional[str] = None,
    recipient_post_code: Optional[str] = None,
    requirements: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    # Per Wise API: USD ACH requires type "aba", details.abartn (not routingNumber), and full address inside details.
    currency_upper = (currency or "").strip().upper()
    account_clean = (account or "").strip()
    country_clean = (recipient_country or "").strip().upper() or None

    if currency_upper == "USD":
        routing = (recipient_routing_number or "").strip()
        if not routing:
            raise TransferError(
                "USD transfers require a recipient bank account: use --recipient-routing-number "
                "(9-digit ABA) and pass the account number as --recipient-account."
            )
        # Wise requires address for USD ACH (compliance/KYC). Embed address directly in recipient payload.
        first_line = (recipient_address or "").strip()
        city = (recipient_city or "").strip()
        state = (recipient_state or "").strip() if recipient_state else None
        post_code = (recipient_post_code or "").strip()
        if not country_clean:
            raise TransferError(
                "USD ACH requires recipient address: use --recipient-country (e.g. US), "
                "--recipient-address, --recipient-city, --recipient-post-code."
            )
        if not first_line or not city or not post_code:
            raise TransferError(
                "USD ACH requires full recipient address: --recipient-address (street), "
                "--recipient-city, --recipient-post-code."
            )
        account_type = (recipient_account_type or "CHECKING").strip().upper()
        if account_type not in ("CHECKING", "SAVINGS"):
            account_type = "CHECKING"
        
        address_payload = {
            "country": country_clean,
            "city": city,
            "firstLine": first_line,
            "postCode": post_code,
        }
        if state:
            address_payload["state"] = state.upper()
        
        # CRITICAL: address goes INSIDE details for USD ACH, not at top level!
        payload = {
            "profile": int(profile_id),
            "accountHolderName": name,
            "currency": currency_upper,
            "type": "aba",
            "details": {
                "legalType": "PRIVATE",
                "accountNumber": account_clean,
                "abartn": routing,
                "accountType": account_type,
                "address": address_payload,
            },
        }
    elif currency_upper == "EUR" or _looks_like_iban(account_clean):
        if not _looks_like_iban(account_clean):
            raise TransferError(
                "EUR (and most non-USD currencies) require an IBAN: "
                "pass IBAN as --recipient-account."
            )
        # Doc uses details.IBAN (capital) for EUR
        payload = {
            "profile": int(profile_id),
            "accountHolderName": name,
            "currency": currency_upper if currency_upper else "EUR",
            "type": "iban",
            "details": {
                "legalType": "PRIVATE",
                "IBAN": account_clean,
            },
        }
        if country_clean:
            payload["country"] = country_clean
    else:
        raise TransferError(
            f"Unsupported currency or recipient type: {currency_upper}. "
            "Use USD with routing number and account number, or EUR/other currencies with IBAN."
        )

    resp = client.post("/v1/accounts", json_body=payload)
    if resp.status_code == 401:
        raise TransferError("Authentication failed — check your WISE_API_TOKEN")
    if resp.status_code not in (200, 201):
        msg = f"Failed to create recipient: HTTP {resp.status_code}"
        try:
            body = resp.json()
            if isinstance(body, dict):
                err = body.get("errors") or body.get("message") or body.get("errorCode") or body
                msg += f" — {err}"
            else:
                msg += f" — {body}"
        except Exception:
            pass
        raise TransferError(msg)
    return resp.json()


def _create_transfer(
    client: WiseClient,
    quote_id: int,
    recipient_id: int,
) -> Dict[str, Any]:
    import uuid

    resp = client.post(
        "/v1/transfers",
        json_body={
            "targetAccount": recipient_id,
            "quoteUuid": str(quote_id),
            "customerTransactionId": str(uuid.uuid4()),
        },
    )
    if resp.status_code == 401:
        raise TransferError("Authentication failed — check your WISE_API_TOKEN")
    if resp.status_code not in (200, 201):
        msg = f"Failed to create transfer: HTTP {resp.status_code}"
        try:
            body = resp.json()
            if isinstance(body, dict):
                err = body.get("errors") or body.get("message") or body.get("errorCode") or body
                msg += f" — {err}"
            else:
                msg += f" — {body}"
        except Exception:
            pass
        raise TransferError(msg)
    return resp.json()


def _fund_transfer(
    client: WiseClient,
    profile_id: str,
    transfer_id: int,
) -> Dict[str, Any]:
    resp = client.post(
        f"/v3/profiles/{profile_id}/transfers/{transfer_id}/payments",
        json_body={"type": "BALANCE"},
    )
    if resp.status_code == 401:
        raise TransferError("Authentication failed — check your WISE_API_TOKEN")
    if resp.status_code not in (200, 201):
        # Check for insufficient funds in the response body
        body = {}
        try:
            body = resp.json()
        except Exception:
            pass
        error_code = body.get("errorCode", "") or body.get("type", "")
        if "insufficient_funds" in str(error_code).lower():
            raise InsufficientFundsError(
                "Insufficient funds in source balance"
            )
        raise TransferError(f"Failed to fund transfer: HTTP {resp.status_code}")
    # Also check the response body for rejected status
    data = resp.json()
    if data.get("status") == "REJECTED":
        error_code = data.get("errorCode", "")
        if "insufficient_funds" in str(error_code).lower():
            raise InsufficientFundsError(
                "Insufficient funds in source balance"
            )
    return data
```

### bankskills/core/base.py

```python
"""
Base classes and utilities for skill core logic.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional


class SkillCore(ABC):
    """
    Base class for skill core logic.
    
    All skills should implement this interface to ensure consistency
    across the skill runtime, CLI, web UI, and MCP server.
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Initialize the skill with optional configuration.
        
        Args:
            config: Optional configuration dictionary
        """
        self.config = config or {}
    
    @abstractmethod
    def execute(self, **kwargs) -> Dict[str, Any]:
        """
        Execute the skill's main functionality.
        
        Args:
            **kwargs: Skill-specific input parameters
            
        Returns:
            Dictionary containing the skill's output
        """
        pass
    
    @abstractmethod
    def validate_input(self, **kwargs) -> bool:
        """
        Validate input parameters before execution.
        
        Args:
            **kwargs: Input parameters to validate
            
        Returns:
            True if inputs are valid, False otherwise
        """
        pass
```

### bankskills/runtime/__init__.py

```python
"""
Skill runtime and execution harness.

This module provides the infrastructure for loading, validating,
and executing skills from the skills/ directory.
"""
```

### bankskills/runtime/registry.py

```python
"""
Skill registry for discovering and loading skills.
"""

import os
from pathlib import Path
from typing import Dict, List, Optional
import yaml
import json


class SkillRegistry:
    """
    Registry for discovering and managing skills.
    
    Scans the skills/ directory and provides access to skill metadata
    and execution capabilities.
    """
    
    def __init__(self, skills_dir: Optional[Path] = None):
        """
        Initialize the skill registry.
        
        Args:
            skills_dir: Path to skills directory. Defaults to project root/skills
        """
        if skills_dir is None:
            # Assume we're in the project root
            project_root = Path(__file__).parent.parent.parent.parent
            skills_dir = project_root / "skills"
        self.skills_dir = Path(skills_dir)
        self._skills_cache: Dict[str, Dict] = {}
    
    def discover_skills(self) -> List[str]:
        """
        Discover all skills in the skills directory.
        
        Returns:
            List of skill names
        """
        if not self.skills_dir.exists():
            return []
        
        skills = []
        for item in self.skills_dir.iterdir():
            if item.is_dir() and (item / "SKILL.md").exists():
                skills.append(item.name)
        
        return sorted(skills)
    
    def load_skill_metadata(self, skill_name: str) -> Dict:
        """
        Load metadata for a specific skill.
        
        Args:
            skill_name: Name of the skill
            
        Returns:
            Dictionary containing skill metadata
        """
        if skill_name in self._skills_cache:
            return self._skills_cache[skill_name]
        
        skill_dir = self.skills_dir / skill_name
        
        if not skill_dir.exists():
            raise ValueError(f"Skill '{skill_name}' not found")
        
        metadata = {
            "name": skill_name,
            "path": str(skill_dir),
        }
        
        # Load SKILL.md frontmatter
        skill_md = skill_dir / "SKILL.md"
        if skill_md.exists():
            content = skill_md.read_text()
            if content.startswith("---"):
                # Extract YAML frontmatter
                parts = content.split("---", 2)
                if len(parts) >= 3:
                    frontmatter = yaml.safe_load(parts[1])
                    metadata.update(frontmatter or {})
        
        # Load skill.json if present
        skill_json = skill_dir / "skill.json"
        if skill_json.exists():
            with open(skill_json) as f:
                metadata.update(json.load(f))
        
        self._skills_cache[skill_name] = metadata
        return metadata
    
    def get_skill_path(self, skill_name: str) -> Path:
        """
        Get the path to a skill's directory.
        
        Args:
            skill_name: Name of the skill
            
        Returns:
            Path to skill directory
        """
        skill_dir = self.skills_dir / skill_name
        if not skill_dir.exists():
            raise ValueError(f"Skill '{skill_name}' not found")
        return skill_dir
```

### bankskills/runtime/runner.py

```python
"""
Skill execution runner.

This module provides the execution harness for running skills.
It's called by the run.sh wrappers in each skill directory.
"""

import sys
import json
import subprocess
from pathlib import Path
from typing import Any, Dict, Optional
from bankskills.runtime.registry import SkillRegistry


class SkillRunner:
    """
    Executes skills from the registry.
    """
    
    def __init__(self, registry: Optional[SkillRegistry] = None):
        """
        Initialize the skill runner.
        
        Args:
            registry: Optional skill registry instance
        """
        self.registry = registry or SkillRegistry()
    
    def run_skill(self, skill_name: str, args: Optional[list] = None, stdin_data: Optional[str] = None) -> Dict[str, Any]:
        """
        Execute a skill.
        
        Args:
            skill_name: Name of the skill to execute
            args: Command-line arguments for the skill
            stdin_data: Optional stdin input (JSON string)
            
        Returns:
            Dictionary containing execution results
        """
        try:
            skill_metadata = self.registry.load_skill_metadata(skill_name)
            skill_path = self.registry.get_skill_path(skill_name)
            
            # Find the run script
            run_script = skill_path / "run.sh"
            if not run_script.exists():
                return {
                    "success": False,
                    "error": f"run.sh not found for skill '{skill_name}'"
                }
            
            # Prepare command
            cmd = [str(run_script)] + (args or [])
            
            # Execute
            result = subprocess.run(
                cmd,
                input=stdin_data.encode() if stdin_data else None,
                capture_output=True,
                text=True,
                cwd=str(skill_path)
            )
            
            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode,
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }


def main():
    """
    CLI entry point for skill runner.
    
    Usage: python -m bankskills.runtime.runner <skill_name> [args...]
    """
    if len(sys.argv) < 2:
        print("Usage: python -m bankskills.runtime.runner <skill_name> [args...]", file=sys.stderr)
        sys.exit(1)
    
    skill_name = sys.argv[1]
    args = sys.argv[2:] if len(sys.argv) > 2 else []
    
    # Read stdin if available (for JSON input)
    stdin_data = None
    if not sys.stdin.isatty():
        stdin_data = sys.stdin.read()
    
    runner = SkillRunner()
    result = runner.run_skill(skill_name, args, stdin_data)
    
    if result["success"]:
        if result.get("stdout"):
            print(result["stdout"], end="")
        sys.exit(0)
    else:
        error_msg = result.get("error", "Unknown error")
        if result.get("stderr"):
            print(result["stderr"], file=sys.stderr)
        print(f"Error: {error_msg}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### bankskills/sweeper.py

```python
"""Sweeper module for ClawBank — on-chain token buyback on Base."""

import os
import re
import time
from datetime import datetime
from typing import Any, Dict, List, Optional

from bankskills.wallet import checksum

SWEEP_CONFIG_DIR = os.path.expanduser("~/.clawbank")
SWEEP_CONFIG_PATH = os.path.join(SWEEP_CONFIG_DIR, "sweep.config")
BASE_RPC_URL_ENV = "BASE_RPC_URL"
DEFAULT_RPC = "https://mainnet.base.org"

# Uniswap Universal Router on Base (V4 router)
UNIVERSAL_ROUTER_ADDRESS = "0x6fF5693b99212Da76ad316178A184AB56D299b43"
WETH_ADDRESS = "0x4200000000000000000000000000000000000006"
GAS_RESERVE_ETH = 0.001
SLIPPAGE_BPS = 100  # 1%
# ClawBank V4 pool parameters (from successful transactions)
# NOTE: These are ClawBank-specific. For other tokens, pool params may differ.
# CLAWBANK_HOOKS is the hook contract for the ClawBank/WETH V4 pool on Base.
CLAWBANK_POOL_FEE = 0x800000  # Dynamic fee
CLAWBANK_TICK_SPACING = 200
CLAWBANK_HOOKS = "0xb429d62f8f3bFFb98CdB9569533eA23bF0Ba28CC"
# Note: hookData is empty (b""), not "unix..." - this is critical!
# Universal Router commands
WRAP_ETH = 0x0B
V4_SWAP = 0x10
# V4 actions (inside V4_SWAP)
SWAP_EXACT_IN = 0x07
SETTLE = 0x0B
TAKE = 0x0E
# Recipient codes
ADDRESS_THIS = "0x0000000000000000000000000000000000000002"  # Router itself

UNIVERSAL_ROUTER_ABI = [
    {
        "inputs": [
            {"name": "commands", "type": "bytes"},
            {"name": "inputs", "type": "bytes[]"},
            {"name": "deadline", "type": "uint256"},
        ],
        "name": "execute",
        "outputs": [],
        "stateMutability": "payable",
        "type": "function",
    }
]

ERC20_ABI = [
    {
        "inputs": [{"name": "account", "type": "address"}],
        "name": "balanceOf",
        "outputs": [{"type": "uint256"}],
        "type": "function",
    },
    {
        "inputs": [],
        "name": "symbol",
        "outputs": [{"type": "string"}],
        "type": "function",
    },
    {
        "inputs": [],
        "name": "decimals",
        "outputs": [{"type": "uint8"}],
        "type": "function",
    },
    {
        "inputs": [
            {"name": "to", "type": "address"},
            {"name": "amount", "type": "uint256"},
        ],
        "name": "transfer",
        "outputs": [{"type": "bool"}],
        "type": "function",
    },
]


class SweeperError(Exception):
    """Raised when sweeper operations fail."""


def _validate_address(addr: str) -> bool:
    """Validate Ethereum address format (0x + 40 hex chars)."""
    return bool(re.match(r"^0x[a-fA-F0-9]{40}$", addr or ""))


def _is_native_eth(addr: str) -> bool:
    """Return True if address represents native ETH (zero address, ETH, or native)."""
    if not addr:
        return False
    a = (addr or "").strip().lower()
    if a in ("eth", "native"):
        return True
    a = a.replace("0x", "").zfill(40)
    return len(a) == 40 and a == "0" * 40


def set_target_token(token_address: str) -> Dict[str, Any]:
    """Set the target token contract address in sweep.config.

    Validates address format and calls symbol() to confirm it's a valid ERC-20.

    Returns:
        Dict with status, token_address, token_symbol.
    """
    if not _validate_address(token_address):
        raise SweeperError(f"Invalid token address: {token_address}")

    addr = token_address if token_address.startswith("0x") else "0x" + token_address
    addr = checksum(addr)

    rpc_url = os.environ.get(BASE_RPC_URL_ENV, DEFAULT_RPC)
    from web3 import Web3

    w3 = Web3(Web3.HTTPProvider(rpc_url))
    token_contract = w3.eth.contract(address=addr, abi=ERC20_ABI)
    try:
        symbol = token_contract.functions.symbol().call()
    except Exception as e:
        raise SweeperError(f"Invalid token at {addr}: {e}") from e

    os.makedirs(SWEEP_CONFIG_DIR, exist_ok=True)
    content = f"target={addr}\nnetwork=base\n"
    with open(SWEEP_CONFIG_PATH, "w") as f:
        f.write(content)

    return {"status": "ok", "token_address": addr, "token_symbol": symbol}


def get_sweep_config() -> Dict[str, Any]:
    """Return the current sweep configuration and recent log entries.

    Returns:
        Dict with target_token, token_symbol, network, recent_sweeps.
    """
    if not os.path.exists(SWEEP_CONFIG_PATH):
        return {
            "target_token": None,
            "token_symbol": None,
            "network": "base",
            "recent_sweeps": [],
        }

    with open(SWEEP_CONFIG_PATH) as f:
        content = f.read()

    target = None
    network = "base"
    recent_sweeps: List[Dict[str, str]] = []

    for line in content.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        # Parse sweep log lines: 2026-02-14 12:03:00 | spent: 0.25 ETH | bought: 4231.7 CLAW | tx: 0xabc...
        m = re.match(
            r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) \| spent: ([^|]+) \| bought: ([^|]+) \| tx: (0x[a-fA-F0-9]+)",
            line,
        )
        if m:
            recent_sweeps.append(
                {
                    "timestamp": m.group(1),
                    "spent": m.group(2).strip(),
                    "bought": m.group(3).strip(),
                    "tx_hash": m.group(4),
                }
            )
            continue
        if "=" in line:
            k, v = line.split("=", 1)
            k, v = k.strip(), v.strip()
            if k == "target":
                target = v
            elif k == "network":
                network = v

    token_symbol = None
    if target:
        target = checksum(target)
        try:
            rpc_url = os.environ.get(BASE_RPC_URL_ENV, DEFAULT_RPC)
            from web3 import Web3

            w3 = Web3(Web3.HTTPProvider(rpc_url))
            token_contract = w3.eth.contract(
                address=target, abi=ERC20_ABI
            )
            token_symbol = token_contract.functions.symbol().call()
        except Exception:
            pass

    return {
        "target_token": target,
        "token_symbol": token_symbol,
        "network": network,
        "recent_sweeps": recent_sweeps[-10:],  # Last 10
    }


def get_token_balance(token_address: str) -> Dict[str, Any]:
    """Return ERC-20 token balance for the ClawBank wallet.

    Args:
        token_address: ERC-20 contract address on Base.

    Returns:
        Dict with token_address, symbol, balance (human-readable), raw_balance.
    """
    from bankskills.wallet import get_wallet

    if not _validate_address(token_address):
        raise SweeperError(f"Invalid token address: {token_address}")

    addr = checksum(
        token_address if token_address.startswith("0x") else "0x" + token_address
    )
    wallet_info = get_wallet()
    address = wallet_info["address"]

    rpc_url = os.environ.get(BASE_RPC_URL_ENV, DEFAULT_RPC)
    from web3 import Web3

    w3 = Web3(Web3.HTTPProvider(rpc_url))
    token = w3.eth.contract(address=addr, abi=ERC20_ABI)

    raw_balance = token.functions.balanceOf(address).call()
    decimals = token.functions.decimals().call()
    symbol = token.functions.symbol().call()
    balance = raw_balance / (10**decimals)

    balance_str = f"{balance:.{min(decimals, 18)}f}".rstrip("0").rstrip(".") or "0"

    return {
        "token_address": addr,
        "symbol": symbol,
        "balance": balance_str,
        "raw_balance": str(raw_balance),
    }


def _buy_token_v4_clawbank(amount_eth: float, target: str, address: str, w3, account, token_out, decimals: int, symbol: str, balance_before: int) -> Dict[str, Any]:
    """V4 swap specifically for ClawBank with its hook parameters.
    
    WORKING CODE - DO NOT MODIFY - Tested: https://basescan.org/tx/d0fa2d73e6fb88feb21fb584fc140f67f70cc215b12330a84a8ea1cd7cc77128
    
    This function is called as fallback when V3 fails for ClawBank.
    """
    from web3 import Web3
    from uniswap_universal_router_decoder import RouterCodec, FunctionRecipient
    
    codec = RouterCodec(w3=w3)
    amount_wei = w3.to_wei(amount_eth, "ether")

    # Build V4 pool key for ClawBank/WETH pool
    pool_key = codec.encode.v4_pool_key(
        Web3.to_checksum_address(target),  # ClawBank (lower address)
        Web3.to_checksum_address(WETH_ADDRESS),  # WETH
        CLAWBANK_POOL_FEE,
        CLAWBANK_TICK_SPACING,
        Web3.to_checksum_address(CLAWBANK_HOOKS),
    )

    # Build transaction using library (handles gas properly)
    trx_params = (
        codec.encode.chain()
        .wrap_eth(FunctionRecipient.ROUTER, amount_wei)
        .v4_swap()
            .swap_exact_in_single(
                pool_key=pool_key,
                zero_for_one=False,  # WETH -> ClawBank
                amount_in=amount_wei,
                amount_out_min=0,  # TODO: Use Quoter for slippage protection
                hook_data=b"",  # Empty hookData
            )
            .settle(Web3.to_checksum_address(WETH_ADDRESS), 0, False)
            .take_all(Web3.to_checksum_address(target), 0)
            .build_v4_swap()
        .build_transaction(
            address,
            value=amount_wei,
            ur_address=UNIVERSAL_ROUTER_ADDRESS
        )
    )

    # Sign and send
    signed = account.sign_transaction(trx_params)
    tx_hash_bytes = w3.eth.send_raw_transaction(signed.raw_transaction)
    tx_hash = tx_hash_bytes.hex()

    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    if receipt["status"] != 1:
        raise SweeperError(f"Transaction failed: {tx_hash}")

    balance_after = token_out.functions.balanceOf(address).call()
    amount_out = balance_after - balance_before
    amount_out_human = amount_out / (10**decimals)

    # Append to sweep log
    os.makedirs(SWEEP_CONFIG_DIR, exist_ok=True)
    log_line = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | spent: {amount_eth} ETH | bought: {amount_out_human} {symbol} | tx: {tx_hash}\n"
    with open(SWEEP_CONFIG_PATH, "a") as f:
        f.write(log_line)

    return {
        "tx_hash": tx_hash,
        "amount_in": f"{amount_eth} ETH",
        "amount_out": f"{amount_out_human} {symbol}",
        "status": "confirmed",
    }


def _try_v3_swap(amount_eth: float, target: str, address: str, w3, account, token_out, decimals: int, symbol: str, balance_before: int) -> Optional[Dict[str, Any]]:
    """Try V3 swap with common fee tiers (works for most tokens).
    
    Returns swap result if successful, None if no V3 pool found.
    """
    from eth_abi import encode as eth_abi_encode
    from web3 import Web3
    
    amount_wei = w3.to_wei(amount_eth, "ether")
    
    # V3 router address on Base
    V3_ROUTER = "0x3fC91A3afd70395Cd496C647d5a6CC9D4B2b7FAD"
    
    # Try common V3 fee tiers in order of likelihood
    fee_tiers = [500, 3000, 10000]  # 0.05%, 0.3%, 1%
    
    weth_addr = Web3.to_checksum_address(WETH_ADDRESS)
    target_addr = Web3.to_checksum_address(target)
    
    for fee in fee_tiers:
        try:
            # Build V3 path: WETH + fee + target
            v3_path = weth_addr.lower().replace('0x', '')
            v3_path += format(fee, '06x')  # fee as 3 bytes
            v3_path += target_addr.lower().replace('0x', '')
            v3_path = bytes.fromhex(v3_path)
            
            # Commands: WRAP_ETH + V3_SWAP_EXACT_IN
            commands = bytes([WRAP_ETH, 0x00])  # 0x00 = V3_SWAP_EXACT_IN
            
            # Input 1: WRAP_ETH(recipient=ADDRESS_THIS, amountMin=amount_wei)
            wrap_input = eth_abi_encode(
                ["address", "uint256"],
                [Web3.to_checksum_address(ADDRESS_THIS), amount_wei]
            )
            
            # Input 2: V3_SWAP_EXACT_IN(recipient, amountIn, amountOutMin, path, payerIsUser)
            swap_input = eth_abi_encode(
                ["address", "uint256", "uint256", "bytes", "bool"],
                [
                    Web3.to_checksum_address(address),  # recipient
                    amount_wei,  # amountIn
                    0,  # amountOutMin
                    v3_path,  # path
                    False  # payerIsUser = False (router pays)
                ]
            )
            
            # Build execute() call
            deadline = int(time.time()) + 300
            calldata = eth_abi_encode(
                ["bytes", "bytes[]", "uint256"],
                [commands, [wrap_input, swap_input], deadline]
            )
            calldata = bytes.fromhex("3593564c") + calldata
            
            # Build transaction
            tx = {
                "from": address,
                "to": Web3.to_checksum_address(V3_ROUTER),
                "value": amount_wei,
                "data": calldata,
                "gas": 300000,
                "chainId": 8453,
                "nonce": w3.eth.get_transaction_count(address),
                "gasPrice": w3.eth.gas_price,
            }
            
            # Check if pool exists with gas estimation
            gas_estimate = w3.eth.estimate_gas(tx)
            
            # Pool exists! Execute the swap
            signed = account.sign_transaction(tx)
            tx_hash_bytes = w3.eth.send_raw_transaction(signed.raw_transaction)
            tx_hash = tx_hash_bytes.hex()
            
            receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
            if receipt["status"] != 1:
                # Swap failed, try next fee tier
                continue
            
            balance_after = token_out.functions.balanceOf(address).call()
            amount_out = balance_after - balance_before
            amount_out_human = amount_out / (10**decimals)
            
            # Append to sweep log
            os.makedirs(SWEEP_CONFIG_DIR, exist_ok=True)
            log_line = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | spent: {amount_eth} ETH | bought: {amount_out_human} {symbol} | tx: {tx_hash}\n"
            with open(SWEEP_CONFIG_PATH, "a") as f:
                f.write(log_line)
            
            return {
                "tx_hash": tx_hash,
                "amount_in": f"{amount_eth} ETH",
                "amount_out": f"{amount_out_human} {symbol}",
                "status": "confirmed",
            }
            
        except Exception:
            # This fee tier didn't work, try next
            continue
    
    # No V3 pool found with any fee tier
    return None


def buy_token(amount_eth: float) -> Dict[str, Any]:
    """Execute a token swap on Base: ETH → target token.
    
    Supports any token with V3 or V4 liquidity on Base:
    - Tries V3 first (works for most tokens: USDC, DAI, WBTC, etc.)
    - Falls back to V4 for ClawBank with its specific hook parameters
    
    Tested:
    - V3: https://basescan.org/tx/... (USDC worked first try)
    - V4: https://basescan.org/tx/d0fa2d73e6fb88feb21fb584fc140f67f70cc215b12330a84a8ea1cd7cc77128 (ClawBank)

    Returns:
        Dict with tx_hash, amount_in, amount_out, status.
    """
    from bankskills.wallet import get_wallet, load_private_key
    from web3 import Web3
    from eth_account import Account

    config = get_sweep_config()
    target = config.get("target_token")
    if not target:
        raise SweeperError("No target token set. Call set_target_token first.")

    target = checksum(target)
    wallet_info = get_wallet()
    address = wallet_info["address"]
    balance_eth = float(wallet_info["eth_balance"])

    if amount_eth <= 0:
        raise SweeperError("Amount must be greater than zero.")

    if amount_eth > balance_eth - GAS_RESERVE_ETH:
        raise SweeperError(
            f"Insufficient balance. Have {balance_eth} ETH, need {amount_eth} + {GAS_RESERVE_ETH} for gas."
        )

    rpc_url = os.environ.get(BASE_RPC_URL_ENV, DEFAULT_RPC)
    w3 = Web3(Web3.HTTPProvider(rpc_url))
    private_key = load_private_key()
    account = Account.from_key(private_key)

    # Get token info
    token_out = w3.eth.contract(
        address=Web3.to_checksum_address(target), abi=ERC20_ABI
    )
    decimals = token_out.functions.decimals().call()
    symbol = token_out.functions.symbol().call()
    balance_before = token_out.functions.balanceOf(address).call()

    # Try V3 first (works for most tokens)
    v3_result = _try_v3_swap(amount_eth, target, address, w3, account, token_out, decimals, symbol, balance_before)
    if v3_result:
        return v3_result
    
    # V3 failed - if target is ClawBank, try V4 with its specific hook params
    CLAWBANK_ADDRESS = "0x16332535E2c27da578bC2e82bEb09Ce9d3C8EB07"
    if target.lower() == CLAWBANK_ADDRESS.lower():
        return _buy_token_v4_clawbank(amount_eth, target, address, w3, account, token_out, decimals, symbol, balance_before)
    
    # No pool found
    raise SweeperError(
        f"No liquidity pool found for {symbol}. "
        f"Tried V3 fee tiers (0.05%, 0.3%, 1%) with no success. "
        f"Token may not have WETH pair on Base or liquidity is insufficient."
    )


def send_token(token_address: str, to_address: str, amount: float) -> Dict[str, Any]:
    """Send ERC-20 tokens or native ETH from the ClawBank wallet.

    Args:
        token_address: ERC-20 contract address on Base, or "ETH"/"native"/0x0 for raw ETH.
        to_address: Recipient wallet address.
        amount: Amount to send (in token units; decimals handled internally).

    Returns:
        Dict with tx_hash and status on success.
    """
    from bankskills.wallet import get_wallet, load_private_key

    if amount <= 0:
        raise SweeperError("Amount must be greater than zero.")

    if not _validate_address(to_address):
        raise SweeperError(f"Invalid recipient address: {to_address}")

    to_address = checksum(to_address)
    wallet_info = get_wallet()
    address = wallet_info["address"]
    balance_eth = float(wallet_info["eth_balance"])

    rpc_url = os.environ.get(BASE_RPC_URL_ENV, DEFAULT_RPC)
    from web3 import Web3
    from eth_account import Account

    w3 = Web3(Web3.HTTPProvider(rpc_url))
    private_key = load_private_key()
    account = Account.from_key(private_key)

    if _is_native_eth(token_address):
        amount_wei = w3.to_wei(amount, "ether")
        gas_limit = 21000  # Fixed for simple ETH transfer
        gas_price = w3.eth.gas_price
        gas_cost = gas_limit * gas_price
        if amount_wei + w3.to_wei(GAS_RESERVE_ETH, "ether") > w3.eth.get_balance(address):
            raise SweeperError(
                f"Insufficient ETH. Need {amount} ETH + {GAS_RESERVE_ETH} for gas. "
                f"Balance: {balance_eth} ETH."
            )
        tx = {
            "from": address,
            "to": to_address,
            "value": amount_wei,
            "chainId": 8453,
            "nonce": w3.eth.get_transaction_count(address),
            "gas": gas_limit,
            "gasPrice": gas_price,
        }
        if w3.eth.get_balance(address) < amount_wei + gas_cost:
            raise SweeperError(
                f"Insufficient ETH for transfer + gas. Need {amount} ETH + gas. "
                f"Balance: {balance_eth} ETH."
            )
    else:
        if not _validate_address(token_address):
            raise SweeperError(f"Invalid token address: {token_address}")

        token_address = checksum(
            token_address if token_address.startswith("0x") else "0x" + token_address
        )
        token_contract = w3.eth.contract(address=token_address, abi=ERC20_ABI)
        decimals = token_contract.functions.decimals().call()
        amount_wei = int(amount * (10**decimals))

        token_balance = token_contract.functions.balanceOf(address).call()
        if amount_wei > token_balance:
            symbol = token_contract.functions.symbol().call()
            balance_human = token_balance / (10**decimals)
            raise SweeperError(
                f"Insufficient {symbol} balance. Have {balance_human}, need {amount}."
            )

        tx = token_contract.functions.transfer(to_address, amount_wei).build_transaction(
            {
                "from": address,
                "chainId": 8453,
                "nonce": w3.eth.get_transaction_count(address),
                "gasPrice": w3.eth.gas_price,
            }
        )
        tx["gas"] = w3.eth.estimate_gas(tx)
        gas_cost = tx["gas"] * tx["gasPrice"]
        if w3.eth.get_balance(address) < gas_cost:
            raise SweeperError(
                f"Insufficient ETH for gas. Need ~{w3.from_wei(gas_cost, 'ether')} ETH. "
                f"Balance: {balance_eth} ETH."
            )

    signed = account.sign_transaction(tx)
    tx_hash_bytes = w3.eth.send_raw_transaction(signed.raw_transaction)
    tx_hash = tx_hash_bytes.hex()

    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    if receipt["status"] != 1:
        raise SweeperError(f"Transaction failed: {tx_hash}")

    return {"tx_hash": tx_hash, "status": "confirmed"}
```

### bankskills/wallet.py

```python
"""Wallet module for ClawBank Sweeper.

Creates and manages an encrypted keystore for on-chain token buyback on Base.
"""

import json
import os
import secrets
from typing import Dict, Any

from web3 import Web3

WALLET_DIR = os.path.expanduser("~/.clawbank")
WALLET_PATH = os.path.join(WALLET_DIR, "wallet.json")
WALLET_PASSWORD_ENV = "CLAWBANK_WALLET_PASSWORD"
BASE_RPC_URL_ENV = "BASE_RPC_URL"
DEFAULT_PASSWORD = "clawbank-default"
DEFAULT_RPC = "https://mainnet.base.org"


class WalletError(Exception):
    """Raised when wallet operations fail."""


def checksum(addr: str) -> str:
    """Normalize address to EIP-55 checksum for web3 compatibility."""
    return Web3.to_checksum_address(addr)


def create_wallet() -> Dict[str, Any]:
    """Create a new Ethereum wallet on first run.

    Saves encrypted keystore to ~/.clawbank/wallet.json.
    No-ops if wallet already exists.

    Returns:
        Dict with "address" key containing the wallet address (0x...).
    """
    if os.path.exists(WALLET_PATH):
        with open(WALLET_PATH) as f:
            keystore = json.load(f)
        return {"address": checksum("0x" + keystore["address"])}

    from eth_account import Account

    os.makedirs(WALLET_DIR, exist_ok=True)
    private_key = "0x" + secrets.token_hex(32)
    acct = Account.from_key(private_key)
    password = os.environ.get(WALLET_PASSWORD_ENV, DEFAULT_PASSWORD)
    keystore = Account.encrypt(private_key, password)

    with open(WALLET_PATH, "w") as f:
        json.dump(keystore, f, indent=2)

    return {"address": checksum("0x" + keystore["address"])}


def get_wallet() -> Dict[str, Any]:
    """Return the wallet address and ETH balance on Base.

    Returns:
        Dict with "address" and "eth_balance" keys.

    Raises:
        WalletError: If wallet does not exist.
    """
    if not os.path.exists(WALLET_PATH):
        raise WalletError("Wallet does not exist. Call create_wallet first.")

    with open(WALLET_PATH) as f:
        keystore = json.load(f)
    address = checksum("0x" + keystore["address"])

    rpc_url = os.environ.get(BASE_RPC_URL_ENV, DEFAULT_RPC)
    w3 = Web3(Web3.HTTPProvider(rpc_url))
    balance_wei = w3.eth.get_balance(address)
    balance_eth = w3.from_wei(balance_wei, "ether")
    eth_balance_str = str(balance_eth)

    return {"address": address, "eth_balance": eth_balance_str}


def export_private_key() -> Dict[str, Any]:
    """Export the wallet private key for manual recovery or import into MetaMask.

    Returns:
        Dict with private_key, address, and security warning.
    """
    private_key = load_private_key()
    pk_hex = private_key if isinstance(private_key, str) and private_key.startswith("0x") else "0x" + private_key
    from eth_account import Account
    acct = Account.from_key(pk_hex)
    address = checksum(acct.address)
    return {
        "private_key": pk_hex,
        "address": address,
        "warning": "Do not share this key. Anyone with this key has full control of the wallet.",
    }


def load_private_key() -> str:
    """Decrypt keystore and return private key for signing.

    Internal use only. Never expose to MCP tool responses.

    Returns:
        Private key as hex string (0x...).

    Raises:
        WalletError: If wallet does not exist or decryption fails.
    """
    if not os.path.exists(WALLET_PATH):
        raise WalletError("Wallet does not exist. Call create_wallet first.")

    from eth_account import Account

    with open(WALLET_PATH) as f:
        keystore = json.load(f)
    password = os.environ.get(WALLET_PASSWORD_ENV, DEFAULT_PASSWORD)
    try:
        private_key = Account.decrypt(keystore, password)
        return private_key.hex() if isinstance(private_key, bytes) else private_key
    except Exception as e:
        raise WalletError(f"Failed to decrypt wallet: {e}") from e
```

### examples/balance-input.json

```json
{
  "action": "balance",
  "currency": "USD"
}
```

### examples/balance-output.json

```json
{
  "success": true,
  "balances": [
    {
      "currency": "USD",
      "amount": 1250.00,
      "reservedAmount": 0.00
    }
  ]
}
```

### examples/receive-details-input.json

```json
{
  "action": "receive-details",
  "currency": "USD"
}
```

### examples/receive-details-output.json

```json
{
  "success": true,
  "details": [
    {
      "currency": "USD",
      "accountHolder": "Your Business Name",
      "accountNumber": "1234567890",
      "routingNumber": "026073150",
      "bankName": "Community Federal Savings Bank"
    }
  ]
}
```

### examples/send-input.json

```json
{
  "action": "send",
  "sourceCurrency": "USD",
  "targetCurrency": "USD",
  "amount": 100.00,
  "recipientName": "John Smith",
  "recipientAccount": "123456789",
  "recipientRoutingNumber": "111000025",
  "recipientCountry": "US",
  "recipientAddress": "123 Main St",
  "recipientCity": "New York",
  "recipientState": "NY",
  "recipientPostCode": "10001",
  "recipientAccountType": "CHECKING"
}
```

### examples/send-output.json

```json
{
  "success": true,
  "transfer": {
    "id": 12345678,
    "status": "processing",
    "sourceAmount": 100.00,
    "sourceCurrency": "USD",
    "targetAmount": 100.00,
    "targetCurrency": "USD"
  }
}
```

### pyproject.toml

```toml
[project]
name = "bank-skill"
version = "0.1.4"
description = "Bank skills: check balances, send money, and get receive details via Wise"
requires-python = ">=3.10"
dependencies = [
    "fastmcp>=0.9.0",
    "httpx>=0.25.0",
    "pydantic>=2.0.0",
    "web3>=6.0.0",
    "eth-account>=0.11.0",
]
```

### run.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Prefer uv if present, fall back to python
if command -v uv >/dev/null 2>&1; then
  uv run python -m bankskills.core.bank.handler "$@"
else
  python -m bankskills.core.bank.handler "$@"
fi
```

### skill.json

```json
{
  "name": "bank-skill",
  "version": "0.1.4",
  "entrypoint": "./run.sh",
  "interfaces": ["cli", "mcp"],
  "inputs": "json-stdin",
  "outputs": "json-stdout"
}
```

