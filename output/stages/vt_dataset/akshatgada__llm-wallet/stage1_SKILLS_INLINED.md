---
name: llm_wallet
description: Manage crypto wallets and make x402 micropayments with USDC stablecoins on Polygon
homepage: https://github.com/x402/llm-wallet-mcp
metadata: {"openclaw": {"emoji": "💰", "requires": {"bins": ["node"]}, "install": [{"id": "node", "kind": "node", "package": "llm-wallet-mcp", "bins": ["llm-wallet-mcp"], "label": "Install LLM Wallet MCP (node)"}]}}
---

# LLM Wallet - Crypto Wallet & x402 Micropayments

Use `llm-wallet` commands to manage crypto wallets and make micropayments to paid APIs using USDC stablecoins on Polygon blockchain.

**Default Network**: Polygon Testnet (polygon-amoy) - safe for testing
**Facilitator**: https://x402-amoy.polygon.technology

## Quick Start

```bash
# Create wallet
llm-wallet create

# Check balance
llm-wallet balance

# Set spending limits (recommended)
llm-wallet set-limit --per-tx 0.10 --daily 5.00

# View transaction history
llm-wallet history
```

## Wallet Management

### Create Wallet
```bash
llm-wallet create [--label <name>]
```
Creates a new HD wallet with encryption. Returns wallet address.

**Example:**
```bash
llm-wallet create --label "agent-wallet"
```

### Import Wallet
```bash
llm-wallet import --private-key <key> [--label <name>]
```
Import existing wallet from private key.

### Check Balance
```bash
llm-wallet balance
```
Shows USDC balance and native token balance on current network.

### Transaction History
```bash
llm-wallet history
```
View all transactions and payments made from this wallet.

## Spending Limits

### Set Limits
```bash
llm-wallet set-limit --per-tx <amount> --daily <amount>
```
Set per-transaction and daily spending caps in USDC.

**Example:**
```bash
llm-wallet set-limit --per-tx 0.10 --daily 5.00
```

### Check Limits
```bash
llm-wallet get-limits
```
View current spending limits and daily usage.

## x402 Payments

### Make Payment
```bash
llm-wallet pay <url> [--method GET|POST] [--body <json>]
```
Make x402 micropayment to a paid API endpoint.

**⚠️ IMPORTANT: Always ask user for approval before making payments!**

**Example:**
```bash
# Ask user: "I need to make a payment to https://api.example.com/weather. Cost: $0.001 USDC. Approve?"
llm-wallet pay "https://api.example.com/weather?location=London"
```

**Workflow:**
1. Check if payment is needed: `llm-wallet check-payment <url>`
2. Show user: URL, estimated cost, current limits
3. Wait for user approval
4. Execute: `llm-wallet pay <url>`
5. Confirm completion and show transaction ID

### Check Payment (Pre-flight)
```bash
llm-wallet check-payment <url>
```
Checks if wallet can afford payment without executing it.

## Dynamic API Registration

### Register API
```bash
llm-wallet register-api <url> --name <tool_name>
```
Register a paid API endpoint as a reusable tool.

**Example:**
```bash
llm-wallet register-api "https://api.example.com/weather" --name weather_api
```

### List Registered APIs
```bash
llm-wallet list-apis
```
Show all registered API tools.

### Call Registered API
```bash
llm-wallet call-api <tool_name> [--params <json>]
```
Execute a registered API tool. Requires approval if payment needed.

**Example:**
```bash
# Ask user for approval first if cost > 0
llm-wallet call-api weather_api --params '{"location": "London"}'
```

### Unregister API
```bash
llm-wallet unregister-api <tool_name>
```
Remove a registered API tool.

## Seller Tools (Advanced)

### Verify Payment
```bash
llm-wallet verify-payment --header <x-payment-header> --requirements <json>
```
Verify incoming payment from a buyer (seller-side).

### Create Payment Requirements
```bash
llm-wallet create-requirements --price <amount> --pay-to <address> --url <resource-url>
```
Generate payment requirements for a protected resource.

## Safety Rules

1. **Network Default**: Always uses polygon-amoy (testnet) unless configured otherwise
2. **Approval Required**: Always ask user before making payments
3. **Spending Limits**: Check limits before payment attempts
4. **Transaction Logging**: All payments are logged with timestamps
5. **Encryption**: Wallets are encrypted with AES-256-GCM

## Configuration

### Environment Variables
- `WALLET_ENCRYPTION_KEY` - Wallet encryption key (32+ chars, auto-generated if missing)
- `WALLET_NETWORK` - Network selection (default: `polygon-amoy` | `polygon`)
- `FACILITATOR_URL` - Custom facilitator URL (auto-configured)
- `WALLET_MAX_TX_AMOUNT` - Per-transaction limit override
- `WALLET_DAILY_LIMIT` - Daily limit override

### Network Info
- **Polygon Testnet (Amoy)**: Chain ID 80002, Facilitator: https://x402-amoy.polygon.technology
- **Polygon Mainnet**: Chain ID 137, Facilitator: https://x402.polygon.technology

## Common Workflows

### First Time Setup
```bash
# 1. Create wallet
llm-wallet create --label "my-agent"

# 2. Set spending limits
llm-wallet set-limit --per-tx 0.10 --daily 5.00

# 3. Check balance (will be 0 initially)
llm-wallet balance

# 4. Fund wallet with testnet USDC
# User needs to: visit https://faucet.polygon.technology/
```

### Making a Payment
```bash
# 1. Pre-check payment
llm-wallet check-payment "https://api.example.com/weather?location=London"

# 2. Show user: URL, cost estimate, current limits
# 3. Ask user: "Approve payment of $0.001 USDC to https://api.example.com/weather?"

# 4. If approved, execute payment
llm-wallet pay "https://api.example.com/weather?location=London"

# 5. Confirm and show transaction ID
llm-wallet history
```

### Registering a Paid API
```bash
# 1. Register the API
llm-wallet register-api "https://api.example.com/translate" --name translate_api

# 2. List available APIs
llm-wallet list-apis

# 3. Call the API (with approval)
llm-wallet call-api translate_api --params '{"text": "hello", "to": "es"}'

# 4. View payment in history
llm-wallet history
```

## Error Handling

- **Insufficient Balance**: Show error and guide user to faucet (testnet) or funding instructions (mainnet)
- **Payment Rejected**: Transaction reverted, check error message for details
- **Limit Exceeded**: Show current limits and daily usage, suggest increasing limits
- **Network Timeout**: Retry with exponential backoff (max 3 attempts)

## References

See `references/` folder for:
- `x402-protocol.md` - x402 payment protocol overview
- `wallet-setup.md` - Detailed wallet setup guide
- `examples.md` - More usage examples

## Notes

- All amounts are in USDC (6 decimals)
- Default network is testnet for safety
- Testnet USDC has no real value
- Always verify network before mainnet usage
- Keep encryption key secure (never share or commit)

## [Additional Markdown]

### README.md

# LLM Wallet Skill for OpenClaw

Enable OpenClaw agents to own crypto wallets and make x402 micropayments with USDC stablecoins.

## What This Skill Does

- **Wallet Management**: Create, import, and manage HD wallets with encryption
- **Check Balance**: View USDC and native token balances
- **Spending Limits**: Set per-transaction and daily spending caps
- **x402 Payments**: Make micropayments to paid APIs using USDC
- **Dynamic APIs**: Register paid APIs as reusable tools
- **Transaction History**: Track all payments and transactions

## Installation

### Prerequisites
- Node.js 20+
- OpenClaw installed

### Install Skill

**Option 1: Via ClawHub (Recommended)**
```bash
clawhub install llm-wallet
```

**Option 2: Manual Installation**
```bash
# Clone or copy this skill directory to your workspace
cp -r skills/llm-wallet ~/.openclaw/workspace/skills/

# Install MCP server
npm install -g llm-wallet-mcp
```

### Add to PATH
```bash
# Add to your shell profile (~/.bashrc, ~/.zshrc)
export PATH="/Users/agada/openclaw/skills/llm-wallet/bin:$PATH"
```

## Quick Start

### 1. Create Wallet
```bash
llm-wallet create --label "my-agent-wallet"
```

### 2. Set Spending Limits
```bash
llm-wallet set-limit --per-tx 0.10 --daily 5.00
```

### 3. Fund Wallet (Testnet)
Visit: https://faucet.polygon.technology/
- Select "USDC" token
- Select "Polygon Amoy" network
- Paste your wallet address
- Request testnet USDC (free)

### 4. Check Balance
```bash
llm-wallet balance
```

### 5. Make Payment (with Agent)
```
User: "What's the weather in London?"

Agent: "I'll check the weather API. Cost: $0.001 USDC. Approve?"

User: "Yes"

Agent executes: llm-wallet pay "https://api.weather.com/current?location=London"
```

## Usage in OpenClaw

### Agent Workflow

The agent will automatically:
1. Detect when paid APIs are needed
2. Check cost via `llm-wallet check-payment`
3. Ask user for approval
4. Execute payment via `llm-wallet pay`
5. Return API response with transaction confirmation

### Example Conversation

```
User: Translate "hello" to Spanish using a paid translation API

Agent: I found a translation API. The cost is $0.002 USDC.
       Your limits: $0.10 per transaction, $4.98 remaining today.
       Approve this payment?

User: Yes, approved

Agent: [Executes: llm-wallet pay "https://api.translate.com/v1?text=hello&to=es"]
       Translation: "hola"
       Payment completed: 0.002 USDC
       Transaction: 0xabc123...
       Remaining daily limit: $4.978
```

## Commands Available to Agents

### Wallet Commands
- `llm-wallet create` - Create new wallet
- `llm-wallet balance` - Check USDC balance
- `llm-wallet history` - View transactions

### Payment Commands
- `llm-wallet check-payment <url>` - Pre-check cost
- `llm-wallet pay <url>` - Make payment (requires approval!)
- `llm-wallet set-limit --per-tx <amt> --daily <amt>` - Set limits

### API Management
- `llm-wallet register-api <url> --name <tool>` - Register API
- `llm-wallet list-apis` - Show registered APIs
- `llm-wallet call-api <tool> --params <json>` - Call API

## Configuration

### Environment Variables

```bash
# Network (default: polygon-amoy testnet)
export WALLET_NETWORK="polygon-amoy"

# Encryption key (auto-generated if not set)
export WALLET_ENCRYPTION_KEY="your-secure-32-char-key-here"

# Custom facilitator (optional)
export FACILITATOR_URL="https://x402-amoy.polygon.technology"

# Storage directory (default: ~/.llm-wallet)
export STORAGE_DIR="$HOME/.llm-wallet"
```

### OpenClaw Config

Add to `~/.openclaw/config.json5`:

```json5
{
  "skills": {
    "entries": {
      "llm_wallet": {
        "enabled": true,
        "env": {
          "WALLET_NETWORK": "polygon-amoy",
          "WALLET_ENCRYPTION_KEY": "${WALLET_ENCRYPTION_KEY}"
        }
      }
    }
  }
}
```

## Security

### Default Safety Measures
1. **Network**: Defaults to testnet (polygon-amoy)
2. **Approvals**: Agent always asks before payments
3. **Spending Limits**: Per-transaction and daily caps
4. **Encryption**: Wallets encrypted with AES-256-GCM
5. **Logging**: All transactions logged with timestamps

### Best Practices
- Start with testnet (polygon-amoy)
- Set conservative spending limits
- Review transaction history regularly
- Never commit encryption keys to git
- Test thoroughly before mainnet use

## Networks

### Polygon Testnet (Amoy) - Default
- **Chain ID**: 80002
- **Facilitator**: https://x402-amoy.polygon.technology
- **USDC**: 0x41E94Eb019C0762f9Bfcf9Fb1E58725BfB0e7582
- **Faucet**: https://faucet.polygon.technology/
- **Safe for testing** (no real money)

### Polygon Mainnet
- **Chain ID**: 137
- **Facilitator**: https://x402.polygon.technology
- **USDC**: 0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359
- **⚠️ Real money** - use with caution

## Documentation

- **SKILL.md** - Complete command reference
- **references/x402-protocol.md** - x402 payment protocol overview
- **references/wallet-setup.md** - Detailed setup guide
- **references/examples.md** - Usage examples and workflows

## Troubleshooting

### Command Not Found
```bash
# Check if llm-wallet is in PATH
which llm-wallet

# If not, add to PATH:
export PATH="/Users/agada/openclaw/skills/llm-wallet/bin:$PATH"
```

### MCP Server Not Found
```bash
npm install -g llm-wallet-mcp
# or
npx llm-wallet-mcp
```

### Insufficient Balance
```bash
# Check balance
llm-wallet balance

# Fund via testnet faucet
# Visit: https://faucet.polygon.technology/
```

### Payment Failed
```bash
# Check limits
llm-wallet get-limits

# Check history for errors
llm-wallet history

# Verify network configuration
echo $WALLET_NETWORK  # Should be "polygon-amoy"
```

## Examples

See `references/examples.md` for complete workflows including:
- First time user setup
- Making payments with approval
- Registering and using paid APIs
- Monitoring usage and limits
- Error handling scenarios

## Support

- **GitHub**: https://github.com/x402/llm-wallet-mcp
- **x402 Protocol**: https://www.x402.org/
- **OpenClaw Docs**: https://docs.openclaw.ai/
- **ClawHub**: https://clawhub.com/

## License

MIT License - See LICENSE file for details

## Contributing

Contributions welcome! Please:
1. Test on polygon-amoy testnet
2. Include examples in PR description
3. Update documentation as needed
4. Follow OpenClaw skill conventions

## Version

**v1.0.0** - Initial release with core wallet and x402 payment functionality

### references/examples.md

# LLM Wallet Usage Examples

## Complete Workflows

### Workflow 1: First Time User

```bash
# Step 1: Create wallet
llm-wallet create --label "my-first-wallet"
# Output: address: 0x742d35Cc6635C0532925a3b8D2A0a7e3E4b1b4e4

# Step 2: Set conservative spending limits
llm-wallet set-limit --per-tx 0.10 --daily 5.00

# Step 3: Fund wallet with testnet USDC
# Visit: https://faucet.polygon.technology/
# Request USDC on Polygon Amoy network

# Step 4: Verify balance
llm-wallet balance
# Output: usdc: "10.000000", network: "polygon-amoy"

# Step 5: Ready to make payments!
```

### Workflow 2: Making a Payment

```bash
# Step 1: Pre-check payment
llm-wallet check-payment "https://api.example.com/weather?location=London"
# Output: canAfford: true, estimatedCost: "0.001"

# Step 2: Ask user for approval
# "I need to pay $0.001 USDC to https://api.example.com/weather. Approve?"

# Step 3: Execute payment
llm-wallet pay "https://api.example.com/weather?location=London"
# Output: success, data: {...}, transactionHash: "0xabc..."

# Step 4: Verify in history
llm-wallet history
# Shows: timestamp, recipient, amount, status, txHash
```

### Workflow 3: Registering a Paid API

```bash
# Step 1: Register API as reusable tool
llm-wallet register-api "https://api.example.com/translate" --name translate_api

# Step 2: Confirm registration
llm-wallet list-apis
# Output: translate_api, weather_api, ...

# Step 3: Use registered API
llm-wallet call-api translate_api --params '{"text": "hello", "to": "es"}'
# Output: translation result + payment confirmation

# Step 4: Check payment in history
llm-wallet history
# Shows: payment to translate_api endpoint
```

### Workflow 4: Monitoring Usage

```bash
# Check current limits and usage
llm-wallet get-limits
# Output:
#   perTransaction: "0.10"
#   dailyLimit: "5.00"
#   dailySpent: "0.015"
#   remainingDaily: "4.985"

# View all transactions
llm-wallet history
# Output: List of all payments with details

# Check balance
llm-wallet balance
# Output: Current USDC and native token balance
```

## Real API Examples

### Example 1: Weather API

```bash
# Make payment to weather API
llm-wallet pay "https://api.weatherapi.com/v1/current.json?q=London" \
  --method GET

# Response:
# {
#   "location": {"name": "London", "country": "UK"},
#   "current": {"temp_c": 15, "condition": {"text": "Cloudy"}},
#   "payment": {"amount": "0.001", "status": "completed"}
# }
```

### Example 2: Translation API

```bash
# Register translation API
llm-wallet register-api "https://api.translate.com/v1/translate" \
  --name translate_api

# Call with parameters
llm-wallet call-api translate_api \
  --params '{"text": "Hello, world!", "source": "en", "target": "es"}'

# Response:
# {
#   "translation": "¡Hola, mundo!",
#   "payment": {"amount": "0.002", "status": "completed"}
# }
```

### Example 3: Image Generation API

```bash
# Make POST request with JSON body
llm-wallet pay "https://api.image-gen.com/v1/generate" \
  --method POST \
  --body '{"prompt": "sunset over ocean", "size": "1024x1024"}'

# Response:
# {
#   "image_url": "https://cdn.image-gen.com/abc123.png",
#   "payment": {"amount": "0.050", "status": "completed"}
# }
```

## Agent Conversation Examples

### Example 1: Weather Query

**User:** "What's the weather in London?"

**Agent:** "I'll check the weather for you using a paid API."

```bash
# Agent checks cost first
llm-wallet check-payment "https://api.weather.com/current?location=London"
# canAfford: true, estimatedCost: "0.001"
```

**Agent:** "I need to make a payment of $0.001 USDC to access the weather API. Your current limits are: $0.10 per transaction, $5.00 daily ($4.99 remaining). Approve?"

**User:** "Yes, approved."

```bash
# Agent executes payment
llm-wallet pay "https://api.weather.com/current?location=London"
# success: true, temperature: 15°C, condition: "Cloudy"
```

**Agent:** "The weather in London is currently 15°C and cloudy. Payment of $0.001 USDC completed. Transaction ID: 0xabc..."

### Example 2: Multiple API Calls

**User:** "Translate 'hello' to Spanish, French, and German"

**Agent:** "I'll use the translation API for each language. This will cost approximately $0.006 USDC total. Approve?"

**User:** "Approved"

```bash
# First translation
llm-wallet pay "https://api.translate.com/v1/translate?text=hello&to=es"
# Result: "hola"

# Second translation
llm-wallet pay "https://api.translate.com/v1/translate?text=hello&to=fr"
# Result: "bonjour"

# Third translation
llm-wallet pay "https://api.translate.com/v1/translate?text=hello&to=de"
# Result: "hallo"
```

**Agent:** "Translations complete:
- Spanish: hola
- French: bonjour
- German: hallo
Total cost: $0.006 USDC. Remaining daily limit: $4.994"

### Example 3: Registered API Usage

**User:** "Set up the translation API for easy reuse"

```bash
# Agent registers API
llm-wallet register-api "https://api.translate.com/v1/translate" --name translate_api
# success: true
```

**Agent:** "Translation API registered as 'translate_api'. You can now use it without specifying the full URL."

**User:** "Translate 'goodbye' to Japanese"

```bash
# Agent uses registered API
llm-wallet call-api translate_api --params '{"text": "goodbye", "to": "ja"}'
# Result: "さようなら" (sayōnara)
```

**Agent:** "In Japanese, 'goodbye' is 'さようなら' (sayōnara). Payment of $0.002 USDC completed."

## Error Handling Examples

### Insufficient Balance

```bash
llm-wallet pay "https://api.example.com/expensive?cost=100"
# Error: Insufficient USDC balance. Have: 0.5, Need: 100.0
#        Fund your wallet at: https://faucet.polygon.technology/
```

### Spending Limit Exceeded

```bash
llm-wallet pay "https://api.example.com/premium?cost=0.50"
# Error: Payment exceeds per-transaction limit
#        Requested: 0.50, Limit: 0.10
#        Increase limit with: llm-wallet set-limit --per-tx 1.00
```

### Daily Limit Reached

```bash
llm-wallet pay "https://api.example.com/standard?cost=0.05"
# Error: Daily spending limit reached
#        Spent today: 5.00/5.00
#        Resets at: 2026-02-01 00:00:00 UTC
#        Or increase limit: llm-wallet set-limit --daily 10.00
```

### API Not Responding

```bash
llm-wallet pay "https://api.down-service.com/endpoint"
# Error: Network timeout after 3 retry attempts
#        Service may be temporarily unavailable
#        Try again later or check: https://status.down-service.com
```

## Advanced Examples

### Custom Network Configuration

```bash
# Use mainnet (⚠️ real money!)
export WALLET_NETWORK="polygon"
export FACILITATOR_URL="https://x402.polygon.technology"

llm-wallet balance
# Shows mainnet balance

# Make mainnet payment
llm-wallet pay "https://api.mainnet-service.com/endpoint"
```

### Multiple Wallets

```bash
# Create production wallet
llm-wallet create --label "production"
# address: 0x111...

# Create development wallet
llm-wallet create --label "development"
# address: 0x222...

# List all wallets
llm-wallet list-wallets
# production: 0x111..., development: 0x222...

# Switch to production
llm-wallet set-active --label "production"

# Verify active wallet
llm-wallet balance
# Shows production wallet balance
```

### Batch Operations

```bash
# Register multiple APIs
llm-wallet register-api "https://api.weather.com/v1" --name weather
llm-wallet register-api "https://api.translate.com/v1" --name translate
llm-wallet register-api "https://api.image.com/v1" --name image_gen

# List all registered
llm-wallet list-apis
# weather, translate, image_gen

# Call each in sequence
llm-wallet call-api weather --params '{"location": "NYC"}'
llm-wallet call-api translate --params '{"text": "hi", "to": "es"}'
llm-wallet call-api image_gen --params '{"prompt": "sunset"}'

# Check total spent
llm-wallet get-limits
# dailySpent: "0.153"
```

## Integration Tips

### In OpenClaw Agents

When an agent needs to use a paid API:

1. **Check cost first**: Always run `check-payment` to verify affordability
2. **Ask user**: Present cost and current limits, request approval
3. **Execute**: Run `pay` command after approval
4. **Confirm**: Show transaction ID and update limits
5. **Log**: Record in conversation for transparency

### Approval Templates

**Standard approval request:**
```
I need to access [SERVICE_NAME] at [URL].
Cost: $[AMOUNT] USDC
Current limits: $[PER_TX] per transaction, $[DAILY_REMAINING] remaining today
Approve payment?
```

**Batch approval request:**
```
I need to make [N] API calls to [SERVICE_NAME].
Estimated total cost: $[TOTAL] USDC
Individual costs: $[COST1], $[COST2], ...
Current remaining daily limit: $[REMAINING]
Approve all payments?
```

### Best Practices

1. **Always verify cost** before requesting approval
2. **Be transparent** about what payment enables
3. **Show remaining limits** to help user decide
4. **Log all transactions** for audit trail
5. **Handle errors gracefully** with clear instructions
6. **Test on testnet first** before mainnet usage
7. **Start with low limits** and increase as needed
8. **Monitor daily usage** to avoid limit exhaustion

### references/wallet-setup.md

# LLM Wallet Setup Guide

## Installation

### Prerequisites
- Node.js 20+
- npm or pnpm

### Install LLM Wallet MCP
```bash
npm install -g llm-wallet-mcp
```

Or via npx (no install needed):
```bash
npx llm-wallet-mcp
```

## First Time Setup

### 1. Create Wallet
```bash
llm-wallet create --label "my-agent-wallet"
```

**Output:**
```json
{
  "success": true,
  "address": "0x742d35Cc6635C0532925a3b8D2A0a7e3E4b1b4e4",
  "label": "my-agent-wallet",
  "network": "polygon-amoy"
}
```

**Important**: Save this address! You'll need it to fund the wallet.

### 2. Set Spending Limits (Recommended)
```bash
llm-wallet set-limit --per-tx 0.10 --daily 5.00
```

This sets:
- Max $0.10 per transaction
- Max $5.00 per day

### 3. Fund Your Wallet

#### Testnet (polygon-amoy)
1. Visit: https://faucet.polygon.technology/
2. Select "USDC" token
3. Select "Polygon Amoy" network
4. Paste your wallet address
5. Request testnet USDC (free, no real value)

#### Mainnet (polygon)
1. **⚠️ Use real money carefully!**
2. Send USDC to your wallet address via:
   - Centralized exchange (Coinbase, Binance)
   - DEX (Uniswap)
   - Bridge from Ethereum

### 4. Verify Balance
```bash
llm-wallet balance
```

**Output:**
```json
{
  "address": "0x742d35...",
  "network": "polygon-amoy",
  "usdc": "10.000000",
  "native": "0.5"
}
```

## Configuration

### Environment Variables

Create `.env` file or export:
```bash
export WALLET_ENCRYPTION_KEY="your-32-char-encryption-key-here-secure"
export WALLET_NETWORK="polygon-amoy"  # or "polygon" for mainnet
```

**Auto-Generation**: If `WALLET_ENCRYPTION_KEY` is not set, one will be generated automatically.

### Network Selection

**Testnet (Default - Recommended)**
```bash
export WALLET_NETWORK="polygon-amoy"
```

**Mainnet (Use with Caution)**
```bash
export WALLET_NETWORK="polygon"
```

## Security Best Practices

### 1. Encryption Key
- Generate secure 32+ character key
- Never commit to git
- Store in environment variable or secure vault
- Example generation:
  ```bash
  openssl rand -hex 32
  ```

### 2. Spending Limits
- Always set limits before making payments
- Start conservative (per-tx: $0.10, daily: $5.00)
- Monitor usage regularly
- Adjust based on needs

### 3. Network Safety
- **Always test on polygon-amoy first**
- Testnet USDC has no real value
- Verify network before mainnet usage
- Double-check facilitator URL

### 4. Wallet Backup
- Wallet storage: `~/.llm-wallet/`
- Backup this directory (encrypted)
- Or export/save private key securely
- Test restore procedure

## Troubleshooting

### "llm-wallet-mcp not found"
```bash
npm install -g llm-wallet-mcp
# or
npm install llm-wallet-mcp
```

### "Insufficient balance"
- Check balance: `llm-wallet balance`
- Fund via faucet (testnet) or exchange (mainnet)
- Verify network matches funding source

### "Payment exceeds limit"
- Check limits: `llm-wallet get-limits`
- Increase limits: `llm-wallet set-limit --per-tx 1.00 --daily 10.00`
- View usage: `llm-wallet history`

### "Wallet not found"
- Create wallet: `llm-wallet create`
- Or import: `llm-wallet import --private-key <key>`

### "Network timeout"
- Check internet connection
- Verify RPC URL (auto-configured)
- Try again (automatic retry logic)

## Multi-Wallet Management

### Create Named Wallets
```bash
llm-wallet create --label "production"
llm-wallet create --label "testing"
llm-wallet create --label "development"
```

### List Wallets
```bash
llm-wallet list-wallets
```

### Switch Active Wallet
```bash
llm-wallet set-active --label "production"
```

## Network Information

### Polygon Testnet (Amoy)
- Chain ID: 80002
- RPC: https://rpc-amoy.polygon.technology
- USDC: 0x41E94Eb019C0762f9Bfcf9Fb1E58725BfB0e7582
- Facilitator: https://x402-amoy.polygon.technology
- Faucet: https://faucet.polygon.technology/

### Polygon Mainnet
- Chain ID: 137
- RPC: https://polygon-rpc.com
- USDC: 0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359
- Facilitator: https://x402.polygon.technology
- Explorer: https://polygonscan.com/

## Support

- GitHub: https://github.com/x402/llm-wallet-mcp
- Discord: https://discord.gg/x402
- Docs: https://docs.x402.org/

### references/x402-protocol.md

# x402 Protocol Overview

## What is x402?

x402 is an open payment protocol developed by Coinbase that enables instant, automatic cryptocurrency micropayments directly over HTTP. It uses the HTTP 402 Payment Required status code to create a universal payment mechanism for the internet.

## How It Works

### Payment Flow

1. **Client Request (No Payment)**
   ```
   GET /api/weather?location=London
   ```

2. **Server Response: 402 Payment Required**
   ```json
   {
     "x402Version": 1,
     "error": "X-PAYMENT header is required",
     "accepts": [{
       "scheme": "exact",
       "network": "polygon-amoy",
       "maxAmountRequired": "1000",  // 0.001 USDC
       "payTo": "0xCA3953e536bDA86D1F152eEfA8aC7b0C82b6eC00",
       "resource": "https://api.example.com/weather"
     }]
   }
   ```

3. **Client Creates Signed Payment**
   - Creates EIP-712 signed message with payment authorization
   - Signs with wallet private key
   - Encodes as X-PAYMENT header

4. **Client Retries with Payment**
   ```
   GET /api/weather?location=London
   X-PAYMENT: <base64-encoded-signed-payment>
   ```

5. **Server Verifies & Settles**
   - Verifies payment with facilitator
   - Executes on-chain USDC transfer
   - Returns data + transaction receipt

## Key Components

### Facilitator
A trusted service that:
- Verifies payment authorizations
- Executes on-chain settlements
- Prevents double-spending
- Tracks nonces

**Facilitator URLs:**
- Testnet: https://x402-amoy.polygon.technology
- Mainnet: https://x402.polygon.technology

### Payment Token: USDC
- Stablecoin pegged to USD
- 6 decimal places (1 USDC = 1,000,000 atomic units)
- Fast, cheap transactions on Polygon Layer 2

### Networks
- **Polygon Amoy (Testnet)**: Chain ID 80002, safe for testing
- **Polygon (Mainnet)**: Chain ID 137, real money

## Payment Authorization (EIP-712)

The signed payment contains:
```typescript
{
  from: '0x742d...',        // Buyer wallet
  to: '0xCA39...',          // Seller wallet
  value: '1000',            // Amount (0.001 USDC)
  validAfter: 1738367445,   // Start timestamp
  validBefore: 1738367505,  // End timestamp (~60s)
  nonce: 'uuid',            // Prevents replay
  signature: { v, r, s }    // Cryptographic signature
}
```

## Security Model

- Payment is an **authorization**, not immediate transfer
- Two-phase: **Verify** (fast, off-chain) → **Settle** (on-chain)
- Time-limited (typically 60 seconds)
- Nonce prevents replay attacks
- Requires facilitator to execute

## Use Cases

1. **Paid APIs** - Pay per request ($0.001 - $1.00)
2. **Content Paywalls** - Unlock articles, data, media
3. **AI Agent Services** - Autonomous payments
4. **Metered Services** - Pay for compute, storage, bandwidth

## Benefits

- **No Accounts** - No registration, API keys, or OAuth
- **True Micropayments** - Economically viable at $0.0001+
- **AI Agent Native** - Perfect for autonomous payments
- **Open Standard** - Built on HTTP, EIP-712, blockchain

## Resources

- Website: https://www.x402.org/
- Docs: https://docs.cdp.coinbase.com/x402/welcome
- GitHub: https://github.com/coinbase/x402


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "akshatgada",
  "slug": "llm-wallet",
  "displayName": "LLM Wallet - x402 stabelcoin payments on Polygon",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769880419384,
    "commit": "https://github.com/clawdbot/skills/commit/54505714f13b593707673696e83dcf7098d18737"
  },
  "history": []
}
```

