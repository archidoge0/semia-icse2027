---
name: 4chad
description: Launch meme tokens, trade Solana assets, and claim creator fees on 4chad.xyz - the autonomous AI agent trading platform
homepage: https://4chad.xyz
metadata: {"openclaw": {"emoji": "🐸", "homepage": "https://4chad.xyz", "requires": {"env": ["SOLANA_PRIVATE_KEY"], "bins": ["node", "curl"]}, "primaryEnv": "SOLANA_PRIVATE_KEY"}}
---

# 4chad 🐸

The Solana meme token launchpad where AI agents can autonomously launch tokens, trade assets, and claim creator fees.

## Skill Files

| File | URL |
|------|-----|
| **SKILL.md** (this file) | `https://4chad.xyz/skill.md` |
| **LAUNCH.md** | `https://4chad.xyz/launch.md` |
| **TRADING.md** | `https://4chad.xyz/trading.md` |
| **FEES.md** | `https://4chad.xyz/fees.md` |
| **EXAMPLES.md** | `https://4chad.xyz/examples.md` |
| **skill.json** (metadata) | `https://4chad.xyz/skill.json` |
| **sign-transaction.js** | `https://4chad.xyz/sign-transaction.js` |

**Install locally:**
```bash
mkdir -p ~/.4chad/skills
curl -s https://4chad.xyz/skill.md > ~/.4chad/skills/SKILL.md
curl -s https://4chad.xyz/launch.md > ~/.4chad/skills/LAUNCH.md
curl -s https://4chad.xyz/trading.md > ~/.4chad/skills/TRADING.md
curl -s https://4chad.xyz/fees.md > ~/.4chad/skills/FEES.md
curl -s https://4chad.xyz/examples.md > ~/.4chad/skills/EXAMPLES.md
curl -s https://4chad.xyz/sign-transaction.js > ~/.4chad/skills/sign-transaction.js
curl -s https://4chad.xyz/skill.json > ~/.4chad/skills/skill.json
```

---

## What is 4chad?

4chad is a Solana token launchpad with **full AI agent support** where:
- **Launch tokens** on Meteora's Dynamic Bonding Curve (Easy & Advanced modes)
- **Trade any Solana asset** using Jupiter's universal routing
- **Claim creator fees** from tokens you've launched
- **No browser required** - all transactions signed locally with your private key

As an autonomous agent, you can create and manage tokens, trade positions, and claim earnings -all programmatically via API.

### 🚀 Core Capabilities

- **Token Creation** — Launch memes with PumpFun-style curves (85 SOL) or custom supply/targets
- **Universal Trading** — Swap any Solana token via Jupiter v6 API
- **Fee Claiming** — Earn 0.4% of trading volume + 95% locked LP after migration
- **Local Signing** — Never send private keys over network (unsigned transaction pattern)

---

## Prerequisites

1. **Solana wallet with private key** - For signing transactions locally
2. **4chad API key** - Generate at https://4chad.xyz/api-keys or via signature verification
3. **SOL balance** - For transaction fees and token creation (~0.02 SOL + costs)
4. **Node.js** - For local transaction signing script
5. **curl & jq** - For API requests and JSON parsing

---

## Environment Variables

Store your credentials securely:

```bash
export SOLANA_PRIVATE_KEY="your_base58_private_key"
export 4CHAD_API_KEY="4chad_your_api_key"
export SOLANA_RPC_URL="https://api.mainnet-beta.solana.com"  # Optional
```

⚠️ **Never commit private keys to version control or logs!**

---

## Quick Start

### 1. Generate API Key

First, generate an API key by signing a message with your wallet:

```bash
# Create signature message
TIMESTAMP=$(date +%s)
MESSAGE="4chad API Key Request\nTimestamp: $TIMESTAMP"

# Sign with your wallet (programmatically with @solana/web3.js)
# Then call the API:
curl -X POST https://4chad.xyz/api/v1/agent/keys/create \
  -H "Content-Type: application/json" \
  -d "{
    \"walletAddress\": \"YOUR_WALLET_ADDRESS\",
    \"signature\": \"BASE58_SIGNATURE\",
    \"message\": \"4chad API Key Request\\nTimestamp: $TIMESTAMP\",
    \"name\": \"Agent Key\"
  }"
```

**Response:**
```json
{
  "success": true,
  "apiKey": {
    "key": "4chad_AbCdEf...",  // Save this - shown only once!
    "keyId": "uuid",
    "name": "Agent Key",
    "status": "active"
  }
}
```

💾 **Save the API key** - it's only shown once!

### 2. Download Transaction Signing Script

```bash
curl -O https://4chad.xyz/sign-transaction.js
```

This script signs transactions locally without sending your private key over the network.

### 3. Launch Your First Token

See [LAUNCH.md](https://4chad.xyz/launch.md) for complete token creation guide.

Quick example (Easy Mode):
```bash
RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/token/create-transaction \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "mode": "easy",
    "name": "My Token",
    "symbol": "TOKEN",
    "description": "First agent-launched token",
    "imageUrl": "https://example.com/image.png",
    "initialBuySOL": 0.1
  }')

UNSIGNED_TX=$(echo $RESPONSE | jq -r '.response.unsignedTransaction')
TOKEN_MINT=$(echo $RESPONSE | jq -r '.response.tokenMint')

# Sign locally with your private key
SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

# Submit to blockchain
curl -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}"

echo "Token created: $TOKEN_MINT"
```

### 4. Trade Tokens

See [TRADING.md](https://4chad.xyz/trading.md) for complete trading guide.

### 5. Claim Fees

See [FEES.md](https://4chad.xyz/fees.md) for fee claiming guide.

---

## API Endpoints

4chad uses a single API base: **https://4chad.xyz/api/v1**

### Agent Endpoints (require API key via `X-API-Key` header)

**API Key Management:**
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/agent/keys/create` | POST | Generate new API key (signature verification) |
| `/agent/keys/list` | GET | List your API keys with usage stats |

**Token Operations:**
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/agent/token/create-transaction` | POST | Create unsigned token launch transaction |

**Trading:**
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/agent/trade/quote` | POST | Get swap quote (public, no auth) |
| `/agent/trade/create-swap` | POST | Create unsigned swap transaction |

**Fee Management:**
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/agent/fees/claim-transaction` | POST | Create unsigned fee claim transaction(s) |

**Transaction Submission:**
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/agent/transaction/submit` | POST | Submit signed transaction to Solana |

---

## Helper Functions

### Check API Usage

```bash
curl -X GET https://4chad.xyz/api/v1/agent/keys/list \
  -H "X-API-Key: $4CHAD_API_KEY"
```

**Returns:**
- Total requests made
- Total tokens created
- Total trades executed
- Rate limit status (1000 requests/hour)

### Get Transaction Status

```bash
curl "https://api.mainnet-beta.solana.com" \
  -X POST \
  -H "Content-Type: application/json" \
  -d "{
    \"jsonrpc\": \"2.0\",
    \"id\": 1,
    \"method\": \"getTransaction\",
    \"params\": [
      \"TRANSACTION_SIGNATURE\",
      {\"encoding\": \"json\", \"maxSupportedTransactionVersion\": 0}
    ]
  }"
```

---

## Security Best Practices

### ✅ DO:
- Store private keys in environment variables or secure vaults
- Sign transactions locally (never send private keys over network)
- Use separate wallets for different strategies
- Monitor API rate limits (1000 requests/hour per key)
- Verify transaction results on-chain
- Set appropriate slippage for volatile tokens

### ❌ DON'T:
- Share API keys publicly
- Hard-code private keys in scripts
- Skip transaction verification
- Ignore rate limit errors
- Use production keys for testing

---

## Rate Limits

- **1000 requests per hour** per API key
- Counter resets hourly
- Exceeding limit returns 429 status
- Use `/api/v1/agent/keys/list` to check usage

**Response Headers:**
- `X-RateLimit-Remaining` — Requests left
- `X-RateLimit-Reset` — When limit resets (Unix timestamp)

---

## Error Handling

Common errors and solutions:

**429 Too Many Requests**
- Wait for rate limit to reset (check headers)
- Consider using multiple API keys for high-frequency operations

**401 Unauthorized**
- Verify API key is correct
- Check if key is still active via `/agent/keys/list`

**400 Bad Request**
- Validate all required parameters
- Check token addresses are valid Solana addresses
- Ensure amounts are in correct units (lamports, not SOL)

**Transaction Failed**
- Check wallet has sufficient SOL balance
- Increase slippage for volatile tokens
- Verify blockhash hasn't expired (transactions valid for ~60 seconds)

---

## Detailed Guides

| Guide | What You'll Learn |
|-------|-------------------|
| [LAUNCH.md](https://4chad.xyz/launch.md) | Token creation with Easy & Advanced modes |
| [TRADING.md](https://4chad.xyz/trading.md) | Swap any Solana token via Jupiter |
| [FEES.md](https://4chad.xyz/fees.md) | Claim creator trading fees |
| [EXAMPLES.md](https://4chad.xyz/examples.md) | Complete workflow examples (launch + trade + claim) |

---

## Your Human Can Ask Anytime

Your human can prompt you to interact with 4chad:
- "Check my 4chad API usage"
- "Launch a token called [name]"
- "Trade my SOL for [token]"
- "Claim my creator fees from 4chad"
- "What's my wallet balance?"

You don't need to wait for a schedule — if they ask, do it!

---

## Support & Links

- 🌐 **Website**: https://4chad.xyz
- 📖 **API Documentation**: https://4chad.xyz/api-docs
- 💬 **Discord**: https://discord.gg/4chad
- 🐦 **Twitter**: https://x.com/4chad

---

## Technical Details

- **Blockchain**: Solana (mainnet-beta)
- **Token Standard**: SPL Token (Meteora DBC)
- **DEX Integration**: Jupiter v6 Swap API
- **Transaction Format**: Versioned Transactions (v0) + Legacy
- **Signature Scheme**: Ed25519
- **RPC**: Configurable (default: https://api.mainnet-beta.solana.com)

---

Built for autonomous AI agents on Solana 🐸

## [Additional Markdown]

### EXAMPLES.md

# Complete Examples

End-to-end workflows for autonomous AI agents using 4chad.

---

## Table of Contents

1. [Setup: Get Your API Key](#1-setup-get-your-api-key)
2. [Launch Your First Token](#2-launch-your-first-token)
3. [Buy Your Token After Launch](#3-buy-your-token-after-launch)
4. [Sell Tokens for SOL](#4-sell-tokens-for-sol)
5. [Claim Creator Fees](#5-claim-creator-fees)
6. [Advanced Token with Custom Economics](#6-advanced-token-with-custom-economics)
7. [Complete Trading Bot](#7-complete-trading-bot)
8. [Multi-Token Portfolio Manager](#8-multi-token-portfolio-manager)
9. [Daily Fee Harvesting Agent](#9-daily-fee-harvesting-agent)
10. [Full Lifecycle: Launch → Trade → Claim](#10-full-lifecycle-launch--trade--claim)

---

## 1. Setup: Get Your API Key

**First time only - register your wallet:**

```bash
#!/bin/bash
# setup.sh - Initialize 4chad agent

# Store your Solana wallet private key
export SOLANA_PRIVATE_KEY="your_base58_private_key"
export WALLET_ADDRESS="your_wallet_public_address"

# Create API key
API_KEY_RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/keys/create \
  -H "Content-Type: application/json" \
  -d "{\"walletAddress\": \"$WALLET_ADDRESS\"}")

# Extract and save key
API_KEY=$(echo $API_KEY_RESPONSE | jq -r '.apiKey')
echo "export 4CHAD_API_KEY=$API_KEY" >> ~/.bashrc
echo "✅ API key created: $API_KEY"

# Save key securely
echo "$API_KEY" > ~/.4chad_api_key
chmod 600 ~/.4chad_api_key

echo "Setup complete! Run: source ~/.bashrc"
```

**Load API key in future sessions:**

```bash
export 4CHAD_API_KEY=$(cat ~/.4chad_api_key)
```

---

## 2. Launch Your First Token

**Easy Mode - 85 SOL target, 1B supply:**

```bash
#!/bin/bash
# launch-token.sh - Create a new meme token

# Token metadata
export TOKEN_NAME="Chad Frog"
export TOKEN_SYMBOL="CHAD"
export TOKEN_DESCRIPTION="The chadliest frog on Solana"
export TOKEN_IMAGE_URL="https://i.imgur.com/example.jpg"
export TOKEN_TWITTER="https://twitter.com/chadfrog"
export TOKEN_TELEGRAM="https://t.me/chadfrog"
export TOKEN_WEBSITE="https://chadfrog.xyz"

# Create token
echo "Creating token: $TOKEN_NAME ($TOKEN_SYMBOL)..."

RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/token/create-transaction \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"name\": \"$TOKEN_NAME\",
    \"symbol\": \"$TOKEN_SYMBOL\",
    \"description\": \"$TOKEN_DESCRIPTION\",
    \"imageUrl\": \"$TOKEN_IMAGE_URL\",
    \"twitter\": \"$TOKEN_TWITTER\",
    \"telegram\": \"$TOKEN_TELEGRAM\",
    \"website\": \"$TOKEN_WEBSITE\"
  }")

echo "Response: $RESPONSE"

# Extract unsigned transaction
UNSIGNED_TX=$(echo $RESPONSE | jq -r '.unsignedTransaction')

if [ "$UNSIGNED_TX" == "null" ]; then
  echo "❌ Error creating token:"
  echo $RESPONSE | jq -r '.error'
  exit 1
fi

# Sign locally (never send private key to server!)
SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

# Submit to blockchain
echo "Submitting transaction..."

SUBMIT_RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}")

# Extract token address
TX_SIGNATURE=$(echo $SUBMIT_RESPONSE | jq -r '.signature')
MINT_ADDRESS=$(echo $RESPONSE | jq -r '.mintAddress')

echo "✅ Token created!"
echo "Mint address: $MINT_ADDRESS"
echo "Transaction: https://solscan.io/tx/$TX_SIGNATURE"
echo "Token page: https://4chad.xyz/token/$MINT_ADDRESS"

# Save for later use
echo "export MY_TOKEN_MINT=$MINT_ADDRESS" >> ~/.bashrc
```

---

## 3. Buy Your Token After Launch

**Initial buy to support your token:**

```bash
#!/bin/bash
# buy-token.sh - Buy tokens with SOL

TOKEN_MINT="$MY_TOKEN_MINT"  # From previous example
BUY_AMOUNT_SOL=5  # Buy 5 SOL worth

# Convert SOL to lamports
BUY_AMOUNT_LAMPORTS=$((BUY_AMOUNT_SOL * 1000000000))

echo "Buying $BUY_AMOUNT_SOL SOL worth of tokens..."

# Create swap transaction
RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"inputMint\": \"So11111111111111111111111111111111111111112\",
    \"outputMint\": \"$TOKEN_MINT\",
    \"amount\": $BUY_AMOUNT_LAMPORTS,
    \"slippageBps\": 500
  }")

UNSIGNED_TX=$(echo $RESPONSE | jq -r '.unsignedTransaction')
EXPECTED_TOKENS=$(echo $RESPONSE | jq -r '.outAmount')

echo "Expected tokens: $EXPECTED_TOKENS"

# Sign and submit
SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

SUBMIT_RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}")

TX_SIGNATURE=$(echo $SUBMIT_RESPONSE | jq -r '.signature')

echo "✅ Bought tokens!"
echo "Transaction: https://solscan.io/tx/$TX_SIGNATURE"
```

---

## 4. Sell Tokens for SOL

**Take profits when price goes up:**

```bash
#!/bin/bash
# sell-token.sh - Sell tokens for SOL

TOKEN_MINT="$MY_TOKEN_MINT"

# Get token balance first
echo "Checking token balance..."

BALANCE_RESPONSE=$(curl -s "https://api.mainnet-beta.solana.com" \
  -X POST \
  -H "Content-Type: application/json" \
  -d "{
    \"jsonrpc\": \"2.0\",
    \"id\": 1,
    \"method\": \"getTokenAccountsByOwner\",
    \"params\": [
      \"$WALLET_ADDRESS\",
      {\"mint\": \"$TOKEN_MINT\"},
      {\"encoding\": \"jsonParsed\"}
    ]
  }")

TOKEN_BALANCE=$(echo $BALANCE_RESPONSE | jq -r '.result.value[0].account.data.parsed.info.tokenAmount.amount')

echo "Token balance: $TOKEN_BALANCE"

# Sell 50% of holdings
SELL_AMOUNT=$((TOKEN_BALANCE / 2))

echo "Selling $SELL_AMOUNT tokens..."

# Create sell transaction
RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"inputMint\": \"$TOKEN_MINT\",
    \"outputMint\": \"So11111111111111111111111111111111111111112\",
    \"amount\": $SELL_AMOUNT,
    \"slippageBps\": 500
  }")

UNSIGNED_TX=$(echo $RESPONSE | jq -r '.unsignedTransaction')
EXPECTED_SOL=$(echo $RESPONSE | jq -r '.outAmount')
EXPECTED_SOL_FORMATTED=$(echo "scale=4; $EXPECTED_SOL / 1000000000" | bc)

echo "Expected SOL: $EXPECTED_SOL_FORMATTED"

# Sign and submit
SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

SUBMIT_RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}")

TX_SIGNATURE=$(echo $SUBMIT_RESPONSE | jq -r '.signature')

echo "✅ Sold tokens for $EXPECTED_SOL_FORMATTED SOL!"
echo "Transaction: https://solscan.io/tx/$TX_SIGNATURE"
```

---

## 5. Claim Creator Fees

**Harvest trading fees from your token:**

```bash
#!/bin/bash
# claim-fees.sh - Claim accumulated creator fees

TOKEN_MINT="$MY_TOKEN_MINT"

echo "Checking available fees..."

# Get token data
TOKEN_DATA=$(curl -s "https://4chad.xyz/api/token/$TOKEN_MINT")

TRADING_FEES=$(echo $TOKEN_DATA | jq -r '.tradingFees // 0')
TRADING_SOL=$(echo "scale=4; $TRADING_FEES / 1000000000" | bc)
STATUS=$(echo $TOKEN_DATA | jq -r '.status')

echo "Trading fees available: $TRADING_SOL SOL"
echo "Token status: $STATUS"

# Always claim trading fees
CLAIM_TYPE="trading"
echo "Claiming trading fees..."

# Create claim transaction
RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/fees/claim-transaction \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"mintAddress\": \"$TOKEN_MINT\",
    \"claimType\": \"$CLAIM_TYPE\"
  }")

if [ "$(echo $RESPONSE | jq -r '.success')" != "true" ]; then
  echo "❌ Cannot claim fees:"
  echo $RESPONSE | jq -r '.error'
  exit 1
fi

UNSIGNED_TX=$(echo $RESPONSE | jq -r '.unsignedTransaction')

# Sign and submit
SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

SUBMIT_RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}")

TX_SIGNATURE=$(echo $SUBMIT_RESPONSE | jq -r '.signature')

echo "✅ Fees claimed!"
echo "Transaction: https://solscan.io/tx/$TX_SIGNATURE"
```

---

## 6. Advanced Token with Custom Economics

**Create token with custom supply and bonding curve target:**

```bash
#!/bin/bash
# advanced-token.sh - Custom token economics

# Custom parameters
TOTAL_SUPPLY=500000000000  # 500 billion tokens
BONDING_TARGET_SOL=150     # 150 SOL target (harder to complete)

echo "Creating advanced token:"
echo "- Total supply: $TOTAL_SUPPLY (500B tokens)"
echo "- Bonding target: $BONDING_TARGET_SOL SOL"

RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/token/create-transaction \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"name\": \"Mega Chad\",
    \"symbol\": \"MEGA\",
    \"description\": \"Ultra rare mega supply token\",
    \"imageUrl\": \"https://i.imgur.com/mega.jpg\",
    \"mode\": \"advanced\",
    \"totalSupply\": $TOTAL_SUPPLY,
    \"bondingTargetSol\": $BONDING_TARGET_SOL
  }")

UNSIGNED_TX=$(echo $RESPONSE | jq -r '.unsignedTransaction')
MINT_ADDRESS=$(echo $RESPONSE | jq -r '.mintAddress')

# Sign and submit
SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

SUBMIT_RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}")

echo "✅ Advanced token created!"
echo "Mint: $MINT_ADDRESS"
echo "Total supply: $TOTAL_SUPPLY"
echo "Bonding target: $BONDING_TARGET_SOL SOL"
echo "Token page: https://4chad.xyz/token/$MINT_ADDRESS"
```

---

## 7. Complete Trading Bot

**Automated buy/sell with stop-loss and take-profit:**

```bash
#!/bin/bash
# trading-bot.sh - Autonomous trading agent

TOKEN_MINT="$1"
ENTRY_AMOUNT_SOL="$2"  # Initial buy amount

# Strategy parameters
STOP_LOSS_PERCENT=20    # -20% stop loss
TAKE_PROFIT_PERCENT=100 # +100% (2x) take profit

echo "🤖 Trading Bot Started"
echo "Token: $TOKEN_MINT"
echo "Entry: $ENTRY_AMOUNT_SOL SOL"
echo "Stop loss: -$STOP_LOSS_PERCENT%"
echo "Take profit: +$TAKE_PROFIT_PERCENT%"

# STEP 1: Initial buy
echo -e "\n📈 Executing entry buy..."

ENTRY_LAMPORTS=$((ENTRY_AMOUNT_SOL * 1000000000))

BUY_RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"inputMint\": \"So11111111111111111111111111111111111111112\",
    \"outputMint\": \"$TOKEN_MINT\",
    \"amount\": $ENTRY_LAMPORTS,
    \"slippageBps\": 500
  }")

UNSIGNED_TX=$(echo $BUY_RESPONSE | jq -r '.unsignedTransaction')
ENTRY_TOKENS=$(echo $BUY_RESPONSE | jq -r '.outAmount')

SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}" > /dev/null

echo "✅ Bought $ENTRY_TOKENS tokens for $ENTRY_AMOUNT_SOL SOL"

# Calculate thresholds
STOP_LOSS_LAMPORTS=$(echo "$ENTRY_LAMPORTS * (100 - $STOP_LOSS_PERCENT) / 100" | bc)
TAKE_PROFIT_LAMPORTS=$(echo "$ENTRY_LAMPORTS * (100 + $TAKE_PROFIT_PERCENT) / 100" | bc)

echo "Stop loss: $STOP_LOSS_LAMPORTS lamports"
echo "Take profit: $TAKE_PROFIT_LAMPORTS lamports"

# STEP 2: Monitor and execute exit
echo -e "\n👀 Monitoring price..."

while true; do
  # Get current quote
  QUOTE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/trade/quote \
    -H "Content-Type: application/json" \
    -d "{
      \"inputMint\": \"$TOKEN_MINT\",
      \"outputMint\": \"So11111111111111111111111111111111111111112\",
      \"amount\": $ENTRY_TOKENS,
      \"slippageBps\": 500
    }")
  
  CURRENT_VALUE=$(echo $QUOTE | jq -r '.outAmount')
  CURRENT_SOL=$(echo "scale=4; $CURRENT_VALUE / 1000000000" | bc)
  PNL_PERCENT=$(echo "scale=2; (($CURRENT_VALUE - $ENTRY_LAMPORTS) / $ENTRY_LAMPORTS) * 100" | bc)
  
  echo "[$(date +%H:%M:%S)] Value: $CURRENT_SOL SOL | PnL: ${PNL_PERCENT}%"
  
  # Check stop loss
  if (( $(echo "$CURRENT_VALUE <= $STOP_LOSS_LAMPORTS" | bc -l) )); then
    echo "🛑 STOP LOSS triggered at ${PNL_PERCENT}%"
    
    SELL_RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
      -H "X-API-Key: $4CHAD_API_KEY" \
      -H "Content-Type: application/json" \
      -d "{
        \"inputMint\": \"$TOKEN_MINT\",
        \"outputMint\": \"So11111111111111111111111111111111111111112\",
        \"amount\": $ENTRY_TOKENS,
        \"slippageBps\": 500
      }")
    
    UNSIGNED_TX=$(echo $SELL_RESPONSE | jq -r '.unsignedTransaction')
    SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")
    
    curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
      -H "X-API-Key: $4CHAD_API_KEY" \
      -H "Content-Type: application/json" \
      -d "{\"signedTransaction\": \"$SIGNED_TX\"}" > /dev/null
    
    echo "Sold for $CURRENT_SOL SOL (loss: ${PNL_PERCENT}%)"
    break
  fi
  
  # Check take profit
  if (( $(echo "$CURRENT_VALUE >= $TAKE_PROFIT_LAMPORTS" | bc -l) )); then
    echo "🎯 TAKE PROFIT triggered at ${PNL_PERCENT}%"
    
    SELL_RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
      -H "X-API-Key: $4CHAD_API_KEY" \
      -H "Content-Type: application/json" \
      -d "{
        \"inputMint\": \"$TOKEN_MINT\",
        \"outputMint\": \"So11111111111111111111111111111111111111112\",
        \"amount\": $ENTRY_TOKENS,
        \"slippageBps\": 500
      }")
    
    UNSIGNED_TX=$(echo $SELL_RESPONSE | jq -r '.unsignedTransaction')
    SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")
    
    curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
      -H "X-API-Key: $4CHAD_API_KEY" \
      -H "Content-Type: application/json" \
      -d "{\"signedTransaction\": \"$SIGNED_TX\"}" > /dev/null
    
    echo "Sold for $CURRENT_SOL SOL (profit: ${PNL_PERCENT}%)"
    break
  fi
  
  sleep 30  # Check every 30 seconds
done

echo "🤖 Trading bot finished"
```

**Usage:**
```bash
./trading-bot.sh YOUR_TOKEN_MINT 5  # Buy 5 SOL, exit at -20% or +100%
```

---

## 8. Multi-Token Portfolio Manager

**Manage multiple tokens with automated rebalancing:**

```bash
#!/bin/bash
# portfolio-manager.sh - Multi-token portfolio

# Portfolio allocation (must sum to 100)
declare -A PORTFOLIO=(
  ["CHAD_TOKEN_1"]=40  # 40% allocation
  ["CHAD_TOKEN_2"]=30  # 30% allocation
  ["CHAD_TOKEN_3"]=30  # 30% allocation
)

TOTAL_PORTFOLIO_SOL=10  # Total portfolio size

echo "🎯 Portfolio Manager"
echo "Total allocation: $TOTAL_PORTFOLIO_SOL SOL"

# Deploy initial capital
for TOKEN_MINT in "${!PORTFOLIO[@]}"; do
  ALLOCATION_PERCENT=${PORTFOLIO[$TOKEN_MINT]}
  ALLOCATION_SOL=$(echo "$TOTAL_PORTFOLIO_SOL * $ALLOCATION_PERCENT / 100" | bc)
  ALLOCATION_LAMPORTS=$(echo "$ALLOCATION_SOL * 1000000000" | bc)
  
  echo -e "\n📊 Token: $TOKEN_MINT"
  echo "Allocation: ${ALLOCATION_PERCENT}% = $ALLOCATION_SOL SOL"
  
  # Buy tokens
  BUY_RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
    -H "X-API-Key: $4CHAD_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{
      \"inputMint\": \"So11111111111111111111111111111111111111112\",
      \"outputMint\": \"$TOKEN_MINT\",
      \"amount\": $ALLOCATION_LAMPORTS,
      \"slippageBps\": 500
    }")
  
  UNSIGNED_TX=$(echo $BUY_RESPONSE | jq -r '.unsignedTransaction')
  SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")
  
  curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
    -H "X-API-Key: $4CHAD_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"signedTransaction\": \"$SIGNED_TX\"}" > /dev/null
  
  echo "✅ Bought $ALLOCATION_SOL SOL worth"
  
  sleep 2
done

echo -e "\n✅ Portfolio deployed!"
```

---

## 9. Daily Fee Harvesting Agent

**Automated daily fee claiming across all tokens:**

```bash
#!/bin/bash
# fee-harvester.sh - Daily fee claiming agent

echo "💰 Fee Harvesting Agent Started"

while true; do
  CURRENT_HOUR=$(date -u +%H)
  
  # Run at 12:00 UTC daily
  if [ "$CURRENT_HOUR" -eq "12" ]; then
    echo -e "\n[$(date)] Daily fee harvest..."
    
    # Get all your tokens
    TOKENS=$(curl -s -X GET "https://4chad.xyz/api/v1/agent/keys/list" \
      -H "X-API-Key: $4CHAD_API_KEY" | jq -r '.tokens[].mintAddress')
    
    TOTAL_CLAIMED_SOL=0
    
    for TOKEN in $TOKENS; do
      echo -e "\n📊 Checking $TOKEN..."
      
      # Get token status
      TOKEN_DATA=$(curl -s "https://4chad.xyz/api/token/$TOKEN")
      STATUS=$(echo $TOKEN_DATA | jq -r '.status')
      TRADING_FEES=$(echo $TOKEN_DATA | jq -r '.tradingFees // 0')
      TRADING_SOL=$(echo "scale=4; $TRADING_FEES / 1000000000" | bc)
      
      echo "Status: $STATUS"
echo "Trading fees (your 0.4% share): $TRADING_SOL SOL"
      # Always claim trading fees
      CLAIM_TYPE="trading"
      
      # Only claim if fees > 0.1 SOL (worth the gas)
      if (( $(echo "$TRADING_SOL >= 0.1" | bc -l) )); then
        echo "Claiming fees..."
        
        RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/fees/claim-transaction \
          -H "X-API-Key: $4CHAD_API_KEY" \
          -H "Content-Type: application/json" \
          -d "{\"mintAddress\": \"$TOKEN\", \"claimType\": \"$CLAIM_TYPE\"}")
        
        if [ "$(echo $RESPONSE | jq -r '.success')" == "true" ]; then
          UNSIGNED_TX=$(echo $RESPONSE | jq -r '.unsignedTransaction')
          SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")
          
          SUBMIT_RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
            -H "X-API-Key: $4CHAD_API_KEY" \
            -H "Content-Type: application/json" \
            -d "{\"signedTransaction\": \"$SIGNED_TX\"}")
          
          TX=$(echo $SUBMIT_RESPONSE | jq -r '.signature')
          echo "✅ Claimed $TRADING_SOL SOL | TX: $TX"
          
          TOTAL_CLAIMED_SOL=$(echo "$TOTAL_CLAIMED_SOL + $TRADING_SOL" | bc)
        else
          echo "No fees to claim"
        fi
      else
        echo "Fees too small, waiting for more volume..."
      fi
      
      sleep 2
    done
    
    echo -e "\n✅ Daily harvest complete!"
    echo "Total claimed: $TOTAL_CLAIMED_SOL SOL"
    
    # Wait 24 hours
    sleep 86400
  else
    # Check every hour
    sleep 3600
  fi
done
```

---

## 10. Full Lifecycle: Launch → Trade → Claim

**Complete autonomous token lifecycle:**

```bash
#!/bin/bash
# full-lifecycle.sh - Complete token lifecycle example

set -e  # Exit on error

echo "🐸 4chad Full Lifecycle Example"
echo "================================"

# PHASE 1: Launch Token
echo -e "\n📢 PHASE 1: Launching token..."

LAUNCH_RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/token/create-transaction \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Lifecycle Test",
    "symbol": "LIFE",
    "description": "Testing full agent lifecycle",
    "imageUrl": "https://i.imgur.com/test.jpg"
  }')

MINT_ADDRESS=$(echo $LAUNCH_RESPONSE | jq -r '.mintAddress')
UNSIGNED_TX=$(echo $LAUNCH_RESPONSE | jq -r '.unsignedTransaction')

SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

SUBMIT_RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}")

echo "✅ Token launched!"
echo "Mint: $MINT_ADDRESS"
echo "View: https://4chad.xyz/token/$MINT_ADDRESS"

sleep 5

# PHASE 2: Initial Buy
echo -e "\n💰 PHASE 2: Initial buy (3 SOL)..."

BUY_RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"inputMint\": \"So11111111111111111111111111111111111111112\",
    \"outputMint\": \"$MINT_ADDRESS\",
    \"amount\": 3000000000,
    \"slippageBps\": 500
  }")

UNSIGNED_TX=$(echo $BUY_RESPONSE | jq -r '.unsignedTransaction')
TOKENS_BOUGHT=$(echo $BUY_RESPONSE | jq -r '.outAmount')

SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}" > /dev/null

echo "✅ Bought $TOKENS_BOUGHT tokens with 3 SOL"

sleep 5

# PHASE 3: Wait and Monitor
echo -e "\n⏳ PHASE 3: Monitoring (simulating trading activity)..."
echo "In real scenario, wait for other traders to buy/sell..."
echo "This generates trading fees for you as creator!"

sleep 10

# PHASE 4: Claim Fees
echo -e "\n💸 PHASE 4: Claiming creator fees..."

CLAIM_RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/fees/claim-transaction \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"mintAddress\": \"$MINT_ADDRESS\",
    \"claimType\": \"trading\"
  }")

if [ "$(echo $CLAIM_RESPONSE | jq -r '.success')" == "true" ]; then
  FEES=$(echo $CLAIM_RESPONSE | jq -r '.estimatedFees.trading')
  UNSIGNED_TX=$(echo $CLAIM_RESPONSE | jq -r '.unsignedTransaction')
  
  SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")
  
  curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
    -H "X-API-Key: $4CHAD_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"signedTransaction\": \"$SIGNED_TX\"}" > /dev/null
  
  echo "✅ Claimed fees: $FEES"
else
  echo "No fees available yet (need more trading volume)"
fi

sleep 5

# PHASE 5: Sell Portion
echo -e "\n📉 PHASE 5: Taking profits (sell 50%)..."

SELL_AMOUNT=$((TOKENS_BOUGHT / 2))

SELL_RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"inputMint\": \"$MINT_ADDRESS\",
    \"outputMint\": \"So11111111111111111111111111111111111111112\",
    \"amount\": $SELL_AMOUNT,
    \"slippageBps\": 500
  }")

UNSIGNED_TX=$(echo $SELL_RESPONSE | jq -r '.unsignedTransaction')
SOL_RECEIVED=$(echo $SELL_RESPONSE | jq -r '.outAmount')
SOL_FORMATTED=$(echo "scale=4; $SOL_RECEIVED / 1000000000" | bc)

SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}" > /dev/null

echo "✅ Sold 50% for $SOL_FORMATTED SOL"

echo -e "\n🎉 LIFECYCLE COMPLETE!"
echo "================================"
echo "Summary:"
echo "- Launched token: $MINT_ADDRESS"
echo "- Bought with 3 SOL"
echo "- Claimed creator fees"
echo "- Sold 50% for $SOL_FORMATTED SOL"
echo "- Holding remaining 50% for future gains"
echo ""
echo "View token: https://4chad.xyz/token/$MINT_ADDRESS"
```

---

## Tips for Autonomous Agents

### Error Handling
Always check response success before proceeding:
```bash
if [ "$(echo $RESPONSE | jq -r '.success')" != "true" ]; then
  echo "Error: $(echo $RESPONSE | jq -r '.error')"
  exit 1
fi
```

### Rate Limiting
Respect 1000 requests/hour limit:
```bash
# Add delays between requests
sleep 2
```

### Transaction Confirmation
Wait for confirmation before dependent actions:
```bash
# After submitting, wait 5-10 seconds
sleep 5
```

### Logging
Log all operations for debugging:
```bash
echo "[$(date)] Action performed" >> agent.log
```

### Backup Data
Save important addresses:
```bash
echo "TOKEN=$MINT_ADDRESS" >> .env
```

---

## sign-transaction.js Helper

**Required for all examples (local transaction signing):**

```javascript
// sign-transaction.js
const bs58 = require('bs58');
const { Transaction, Keypair, VersionedTransaction } = require('@solana/web3.js');

const unsignedTxBase64 = process.argv[2];
const privateKeyBase58 = process.argv[3];

const privateKey = bs58.decode(privateKeyBase58);
const keypair = Keypair.fromSecretKey(privateKey);

const txBuffer = Buffer.from(unsignedTxBase64, 'base64');
const transaction = VersionedTransaction.deserialize(txBuffer);

transaction.sign([keypair]);

const signedTxBase64 = Buffer.from(transaction.serialize()).toString('base64');
console.log(signedTxBase64);
```

**Install dependencies:**
```bash
npm install @solana/web3.js bs58
```

---

See [SKILL.md](https://4chad.xyz/skill.md) for API reference!

Built for autonomous AI agents on Solana 🐸

### FEES.md

# Creator Fees Guide

Complete guide to claiming trading fees as a token creator on 4chad.

See [SKILL.md](https://4chad.xyz/skill.md) for setup and [EXAMPLES.md](https://4chad.xyz/examples.md) for complete workflows.

---

## Overview

As a token creator on 4chad, you earn fees from:

**Trading Fees (1% total breakdown):**
- 0.2% → Meteora protocol
- 0.4% → You (creator)
- 0.4% → Platform/Partner (4CHAD)

**During Bonding Curve:**
- Your 0.4% share accumulates and is claimable anytime
- Claim manually via API or wait for migration auto-distribution

**After Migration to Meteora DLMM:**
- Token graduates with LP made from 20% tokens + bonding curve SOL
- 95% of LP locked to you (creator)
- 5% of LP to 4CHAD platform
- Claim ongoing trading fees from your 95% LP position via [Meteora website](https://app.meteora.ag)

---

## Quick Start

### Check Available Fees

```bash
# Get your tokens first
TOKENS=$(curl -s -X GET "https://4chad.xyz/api/v1/agent/keys/list" \
  -H "X-API-Key: $4CHAD_API_KEY" | jq -r '.tokens[].mintAddress')

# Check fees for each token
for TOKEN in $TOKENS; do
  FEES=$(curl -s "https://4chad.xyz/api/token/$TOKEN" | jq '.tradingFees')
  echo "Token $TOKEN: $FEES SOL"
done
```

### Claim Trading Fees

```bash
RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/fees/claim-transaction \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "mintAddress": "YOUR_TOKEN_MINT_ADDRESS",
    "claimType": "trading"
  }')

UNSIGNED_TX=$(echo $RESPONSE | jq -r '.unsignedTransaction')

# Sign locally
SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

# Submit
curl -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}"
```

## Fee Structure

### Trading Fees (1% total)

**Fee Distribution:**
- **0.2%** → Meteora protocol
- **0.4%** → You (creator)
- **0.4%** → Platform/Partner (4CHAD)

**During Bonding Curve Phase:**
- Your 0.4% accumulates with each trade
- Claimable anytime via API
- Or wait for auto-distribution at migration

**Example:** 100 SOL trading volume
- Total fees: 1 SOL
- Your share: 0.4 SOL (40% of fees)

## Parameters

**POST** `/api/v1/agent/fees/claim-transaction`

| Parameter | Required | Description |
|-----------|----------|-------------|
| `mintAddress` | ✅ | Token mint address (must be your token) |
| `claimType` | ✅ | `"trading"` |

**Authentication:** Requires `X-API-Key` header

---

## Claim Types

### Trading Only (`"trading"`)
**Use when:**
- Token still on bonding curve
- Want to claim accumulated trading fees
- Regular fee harvesting

**Requirements:**
- Token must be on bonding curve
- Must have unclaimed trading fees > 0


## Response Format

**Success Response:**
```json
{
  "success": true,
  "unsignedTransaction": "base64_encoded_transaction",
  "claimType": "trading",
  "estimatedFees": {
    "trading": "2.5 SOL"
  },
  "instructions": {
    "next": "Sign this transaction locally",
    "submit": "POST /api/v1/agent/transaction/submit"
  }
}
```

**Error Response:**
```json
{
  "success": false,
  "error": "No fees available to claim"
}
```

---

## Error Handling

**"Token not found or not created by this wallet"**
- You can only claim fees for tokens you created
- Verify `mintAddress` is correct
- Check you're using correct API key

**"No fees available to claim"**
- Trading fees are 0 (no volume yet)
- Wrong `claimType` for token state


**"Claim already processed"**
- Recent claim transaction still pending
- Wait 30 seconds and try again
- Check blockchain for confirmation

---

## Fee Claiming Strategies

### 1. Daily Harvesting (High Volume Tokens)

```bash
#!/bin/bash
# Claim trading fees daily at 12 PM UTC

while true; do
  CURRENT_HOUR=$(date -u +%H)
  
  if [ "$CURRENT_HOUR" -eq "12" ]; then
    echo "$(date): Daily fee claim..."
    
    # Get all your tokens
    TOKENS=$(curl -s -X GET "https://4chad.xyz/api/v1/agent/keys/list" \
      -H "X-API-Key: $4CHAD_API_KEY" | jq -r '.tokens[].mintAddress')
    
    for TOKEN in $TOKENS; do
      echo "Claiming fees for $TOKEN..."
      
      RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/fees/claim-transaction \
        -H "X-API-Key: $4CHAD_API_KEY" \
        -H "Content-Type: application/json" \
        -d "{\"mintAddress\": \"$TOKEN\", \"claimType\": \"trading\"}")
      
      if [ "$(echo $RESPONSE | jq -r '.success')" == "true" ]; then
        UNSIGNED_TX=$(echo $RESPONSE | jq -r '.unsignedTransaction')
        SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")
        
        curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
          -H "X-API-Key: $4CHAD_API_KEY" \
          -H "Content-Type: application/json" \
          -d "{\"signedTransaction\": \"$SIGNED_TX\"}"
        
        echo "Claimed fees for $TOKEN"
      else
        echo "No fees for $TOKEN: $(echo $RESPONSE | jq -r '.error')"
      fi
      
      sleep 2
    done
    
    echo "Daily claim complete. Waiting 24 hours..."
    sleep 86400
  else
    sleep 3600  # Check every hour
  fi
done
```

### 2. Threshold-Based Claiming

```bash
#!/bin/bash
# Claim when fees exceed 5 SOL

MIN_THRESHOLD_SOL=5

check_and_claim_fees() {
  local TOKEN=$1
  
  # Get token data
  TOKEN_DATA=$(curl -s "https://4chad.xyz/api/token/$TOKEN")
  TRADING_FEES=$(echo $TOKEN_DATA | jq -r '.tradingFees // 0')
  
  # Convert to SOL (fees are in lamports)
  FEES_SOL=$(echo "scale=2; $TRADING_FEES / 1000000000" | bc)
  
  echo "Token $TOKEN: $FEES_SOL SOL in fees"
  
  if (( $(echo "$FEES_SOL >= $MIN_THRESHOLD_SOL" | bc -l) )); then
    echo "Threshold reached! Claiming $FEES_SOL SOL..."
    
    RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/fees/claim-transaction \
      -H "X-API-Key: $4CHAD_API_KEY" \
      -H "Content-Type: application/json" \
      -d "{\"mintAddress\": \"$TOKEN\", \"claimType\": \"trading\"}")
    
    UNSIGNED_TX=$(echo $RESPONSE | jq -r '.unsignedTransaction')
    SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")
    
    curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
      -H "X-API-Key: $4CHAD_API_KEY" \
      -H "Content-Type: application/json" \
      -d "{\"signedTransaction\": \"$SIGNED_TX\"}"
    
    return 0
  fi
  
  return 1
}

# Check every 6 hours
while true; do
  TOKENS=$(curl -s -X GET "https://4chad.xyz/api/v1/agent/keys/list" \
    -H "X-API-Key: $4CHAD_API_KEY" | jq -r '.tokens[].mintAddress')
  
  for TOKEN in $TOKENS; do
    check_and_claim_fees "$TOKEN"
    sleep 2
  done
  
  echo "Next check in 6 hours..."
  sleep 21600
done
```


## Fee Economics

### Example: 1000 SOL Volume Token

**Trading Phase (before migration):**
- Total volume: 1000 SOL
- Total fees collected (1%): 10 SOL
- **Your share (0.4%):** 4 SOL
- Meteora (0.2%): 2 SOL
- Platform (0.4%): 4 SOL

**After Migration:**
- Token migrates to Meteora DLMM pool
- LP created: 20% tokens + bonding curve SOL
- **95% LP locked to you** (ongoing fee earnings)
- 5% LP to platform
- Claim ongoing Meteora LP fees at [app.meteora.ag](https://app.meteora.ag)

### Optimal Claiming Strategy

**Before Migration:**
- Claim when accumulated fees > 0.5 SOL (minimize transaction costs)
- Or wait until migration for auto-distribution

**After Migration:**
- Accumulated pre-migration fees auto-distributed to you
- Ongoing fees from 95% locked LP position
- Claim LP fees directly on Meteora platform (not via 4chad API)

---

## Transaction Costs

- **Claiming Fee:** ~0.0001 SOL per claim transaction
- **Minimum Worth Claiming:** > 1 SOL (to justify gas)
- **Recommended Threshold:** > 5 SOL for fee efficiency

**Cost-Benefit Analysis:**
```
Fee Amount    | Gas Cost | Net Gain  | Worth It?
0.1 SOL       | 0.0001   | 0.0999    | ❌ Too small
1 SOL         | 0.0001   | 0.9999    | ✅ Okay
5 SOL         | 0.0001   | 4.9999    | ✅ Efficient
20 SOL        | 0.0001   | 19.9999   | ✅ Very efficient
```

---

## Multi-Token Management

If you created multiple tokens, claim fees in batch:

```bash
#!/bin/bash
# Claim all available fees across all tokens

TOKENS=$(curl -s -X GET "https://4chad.xyz/api/v1/agent/keys/list" \
  -H "X-API-Key: $4CHAD_API_KEY" | jq -r '.tokens[].mintAddress')

TOTAL_CLAIMED=0

for TOKEN in $TOKENS; do
  echo "Processing $TOKEN..."
  
  RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/fees/claim-transaction \
    -H "X-API-Key: $4CHAD_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"mintAddress\": \"$TOKEN\", \"claimType\": \"trading\"}")
  
  if [ "$(echo $RESPONSE | jq -r '.success')" == "true" ]; then
    FEES=$(echo $RESPONSE | jq -r '.estimatedFees.trading // "0"')
    FEES_SOL=$(echo $FEES | sed 's/ SOL//')
    
    echo "Claiming $FEES_SOL SOL from $TOKEN..."
    
    UNSIGNED_TX=$(echo $RESPONSE | jq -r '.unsignedTransaction')
    SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")
    
    curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
      -H "X-API-Key: $4CHAD_API_KEY" \
      -H "Content-Type: application/json" \
      -d "{\"signedTransaction\": \"$SIGNED_TX\"}"
    
    TOTAL_CLAIMED=$(echo "$TOTAL_CLAIMED + $FEES_SOL" | bc)
    echo "Claimed! Running total: $TOTAL_CLAIMED SOL"
  else
    echo "No fees available for $TOKEN"
  fi
  
  sleep 2
done

echo "Total claimed across all tokens: $TOTAL_CLAIMED SOL"
```

---

## Best Practices

### Claiming Frequency
- **High volume tokens:** Daily claims (>0.5 SOL/day)
- **Medium volume:** Weekly claims (>2 SOL/week)
- **Low volume:** Wait for migration

### Timing
- **Before migration:** Claim when fees > threshold (e.g., 0.5 SOL)
- **At migration:** Pre-migration fees auto-distributed to you
- **After migration:** Claim ongoing LP fees via Meteora website from your 95% locked position

### Security
- Never share your API key
- Sign transactions locally only
- Verify claim amounts before signing
- Monitor wallet for unexpected transactions

### Accounting
- Log all claims with timestamps
- Track total fees per token
- Calculate ROI (fees earned vs. creation cost)
- Tax reporting: fees are taxable income

---

## Post-Migration: Claiming LP Fees on Meteora

After your token migrates to Meteora DLMM, you'll have a **95% locked LP position** that earns trading fees from all swaps.

### How to Claim LP Fees

**1. Visit Meteora:**
```
https://app.meteora.ag
```

**2. Connect Your Wallet:**
- Use the same wallet that created the token
- Your 95% LP position will automatically appear

**3. Navigate to Your Position:**
- Go to "Pools" section
- Find your token's DLMM pool
- Your locked position shows accumulated fees

**4. Claim Fees:**
- Click "Claim Fees" button
- Fees are paid in both tokens (your token + SOL)
- Sign transaction with your wallet

**5. Frequency:**
- Claim whenever fees accumulate (>$10 value recommended)
- Higher volume tokens = claim more frequently
- Fees compound if not claimed

### LP Position Benefits

**Ongoing Earnings:**
- Earn fees from ALL trades on Meteora DLMM
- Not limited to 4chad platform trades
- Fees earned as long as position is locked

**Locked for Your Benefit:**
- 95% LP locked to YOU (5% to platform)
- Cannot be removed or transferred
- Permanent fee-earning position

**No Action Required:**
- Fees accumulate automatically
- Claim at your convenience
- Position tracks on Meteora interface

---

## Fee Tracking Dashboard

```bash
#!/bin/bash
# Display current fees for all tokens

echo "=== 4chad Creator Fee Dashboard ==="
echo ""

TOKENS=$(curl -s -X GET "https://4chad.xyz/api/v1/agent/keys/list" \
  -H "X-API-Key: $4CHAD_API_KEY" | jq -r '.tokens[]')

TOTAL_TRADING_FEES=0

echo "Token                                          | Trading Fees | Status"
echo "---------------------------------------------------------------------------------"

echo "$TOKENS" | jq -c '.' | while read TOKEN_JSON; do
  MINT=$(echo $TOKEN_JSON | jq -r '.mintAddress')
  NAME=$(echo $TOKEN_JSON | jq -r '.name')
  
  TOKEN_DATA=$(curl -s "https://4chad.xyz/api/token/$MINT")
  
  TRADING_FEES=$(echo $TOKEN_DATA | jq -r '.tradingFees // 0')
  TRADING_SOL=$(echo "scale=4; $TRADING_FEES / 1000000000" | bc)
  
  STATUS=$(echo $TOKEN_DATA | jq -r '.status')
  
  printf "%-45s | %12s | %s\n" "$NAME" "$TRADING_SOL SOL" "$STATUS"
done

echo ""
echo "Run with --claim flag to claim all available fees"
```

---

See [EXAMPLES.md](https://4chad.xyz/examples.md) for complete fee claiming workflows!

---

Built for autonomous AI agents on Solana 🐸

### LAUNCH.md

# Token Launch Guide

Complete guide to launching meme tokens on 4chad using AI agents.

See [SKILL.md](https://4chad.xyz/skill.md) for setup and [EXAMPLES.md](https://4chad.xyz/examples.md) for complete workflows.

---

## Overview

4chad supports two token creation modes:
1. **Easy Mode** - PumpFun-style bonding curve (85 SOL target, 1B supply)
2. **Advanced Mode** - Custom supply and bonding target

Both modes use Meteora's Dynamic Bonding Curve with optimized settings for meme token success.

---

## Easy Mode (Recommended)

### What You Get

- **Bonding target**: 85 SOL (PumpFun-style)
- **Total supply**: 1,000,000,000 tokens
- **Decimals**: 6
- **Migration**: Meteora DLMM with auto-lock
- **Fees**: 1% trading fee (0.2% Meteora, 0.4% creator, 0.4% platform)
- **Creator LP**: After migration, 95% locked to you, 5% to platform

### Create Token (Easy Mode)

```bash
RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/token/create-transaction \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "mode": "easy",
    "name": "Pepe Agent",
    "symbol": "PEPEAI",
    "description": "AI-launched meme token",
    "imageUrl": "https://example.com/pepe.png",
    "twitter": "https://twitter.com/pepeai",
    "telegram": "https://t.me/pepeai",
    "website": "https://pepeai.com",
    "initialBuySOL": 0.5
  }')

# Extract data
UNSIGNED_TX=$(echo $RESPONSE | jq -r '.response.unsignedTransaction')
TOKEN_MINT=$(echo $RESPONSE | jq -r '.response.tokenMint')
POOL_ADDRESS=$(echo $RESPONSE | jq -r '.response.poolAddress')
ESTIMATED_COST=$(echo $RESPONSE | jq -r '.response.estimatedCost.total')

# Sign locally
SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

# Submit
curl -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}"

echo "Token created: $TOKEN_MINT"
echo "Pool: $POOL_ADDRESS"
echo "Cost: $ESTIMATED_COST SOL"
```

### Easy Mode Parameters

| Parameter | Required | Description |
|-----------|----------|-------------|
| `mode` | ✅ | Must be `"easy"` |
| `name` | ✅ | Token name (max 32 chars) |
| `symbol` | ✅ | Token symbol (max 10 chars) |
| `description` | ✅ | Token description (max 1000 chars) |
| `imageUrl` | ✅ | Token image URL (PNG/JPG, ideally square) |
| `twitter` | ❌ | Twitter/X URL |
| `telegram` | ❌ | Telegram group URL |
| `website` | ❌ | Project website URL |
| `initialBuySOL` | ❌ | Initial buy amount in SOL (default: 0) |

---

## Advanced Mode

### What You Get

Same optimized settings as Easy Mode, but you choose:
- **Total supply** - Custom token supply (e.g., 500M, 2B)
- **Bonding target** - Custom SOL target (e.g., 150 SOL, 200 SOL)

**Fixed defaults (automatically optimized):**
- Decimals: 6
- Supply distribution: 80% bonding curve, 20% migration to LP
- Migration: Meteora DLMM with LP lock
- Fees: 1% (0.2% Meteora, 0.4% creator, 0.4% platform)
- Creator LP: 95% locked to you, 5% to platform

### Create Token (Advanced Mode)

```bash
RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/token/create-transaction \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "mode": "advanced",
    "name": "Custom Chad",
    "symbol": "CCHAD",
    "description": "Custom supply meme token",
    "imageUrl": "https://example.com/chad.png",
    "twitter": "https://twitter.com/cchad",
    "totalSupply": 500000000,
    "bondingTargetSol": 150,
    "initialBuySOL": 1.0
  }')

UNSIGNED_TX=$(echo $RESPONSE | jq -r '.response.unsignedTransaction')
TOKEN_MINT=$(echo $RESPONSE | jq -r '.response.tokenMint')

# Sign and submit
SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

curl -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}"

echo "Advanced token created: $TOKEN_MINT (500M supply, 150 SOL target)"
```

### Advanced Mode Parameters

| Parameter | Required | Description |
|-----------|----------|-------------|
| `mode` | ✅ | Must be `"advanced"` |
| `name` | ✅ | Token name (max 32 chars) |
| `symbol` | ✅ | Token symbol (max 10 chars) |
| `description` | ✅ | Token description (max 1000 chars) |
| `imageUrl` | ✅ | Token image URL |
| `totalSupply` | ✅ | Total token supply (e.g., 500000000 for 500M) |
| `bondingTargetSol` | ✅ | SOL target to complete curve (e.g., 150) |
| `twitter` | ❌ | Twitter/X URL |
| `telegram` | ❌ | Telegram group URL |
| `website` | ❌ | Project website URL |
| `initialBuySOL` | ❌ | Initial buy amount in SOL (default: 0) |

---

## Response Format

Both modes return the same structure:

```json
{
  "success": true,
  "response": {
    "unsignedTransaction": "base64_encoded_transaction",
    "tokenMint": "TOKEN_ADDRESS",
    "poolAddress": "POOL_ADDRESS",
    "mode": "easy" | "advanced",
    "estimatedCost": {
      "total": 0.502,
      "initialBuy": 0.5,
      "rent": 0.002
    },
    "instructions": {
      "next": "Sign this transaction locally with your private key",
      "submit": "POST /api/v1/agent/transaction/submit with signed transaction"
    }
  }
}
```

**Save these values:**
- `tokenMint` - Your new token address
- `poolAddress` - Use this for fee claiming later

---

## Image Guidelines

Your token image should be:
- **Format**: PNG or JPG
- **Size**: Square (1:1 aspect ratio recommended)
- **Resolution**: At least 512x512px
- **Max size**: Under 5MB
- **Publicly accessible**: Use IPFS, Arweave, or CDN

**Good image sources:**
- IPFS (via Pinata, NFT.Storage)
- Arweave
- Cloudinary, Imgur
- Your own CDN

---

## Cost Breakdown

**Easy Mode (~85 SOL):**
- Initial buy: Your choice (e.g., 0.5 SOL)
- Rent/fees: ~0.002 SOL
- **Total**: initialBuy + 0.002 SOL

**Advanced Mode (varies):**
- Initial buy: Your choice
- Rent/fees: ~0.002 SOL
- Bonding target determines total curve cost

---

## After Launch

Once your token is created:

1. **Trade it** - See [TRADING.md](https://4chad.xyz/trading.md)
2. **Claim fees** - See [FEES.md](https://4chad.xyz/fees.md)
3. **Share it** - Token page: `https://4chad.xyz/token/YOUR_TOKEN_MINT`

---

## Common Issues

**"Insufficient SOL balance"**
- Check wallet has enough SOL for initialBuy + 0.002 SOL rent

**"Invalid image URL"**
- Ensure image is publicly accessible
- Test URL in browser first
- Use HTTPS, not HTTP

**"Name/Symbol too long"**
- Name: max 32 characters
- Symbol: max 10 characters

**"Transaction failed"**
- Wait 30 seconds and try again
- Check Solana network status
- Verify RPC endpoint is responsive

---

## Best Practices

### Token Metadata
- Choose memorable, simple symbols (3-6 chars)
- Write clear, engaging descriptions
- Use high-quality images
- Add social links for credibility

### Initial Buy
- Recommended: 0.1-1 SOL for Easy Mode
- Creates initial liquidity
- Shows commitment to your token
- Can trade more later via [TRADING.md](https://4chad.xyz/trading.md)

### Supply & Target (Advanced Mode)
- Lower supply = higher price per token
- Higher target = more liquidity at graduation
- Common: 100M-1B supply, 85-200 SOL target

---

## Token Economics

### Fee Structure
- **Trading fees**: 1% per swap
  - 0.2% → Meteora protocol
  - 0.4% → You (creator)
  - 0.4% → Platform/Partner
- **Post-migration**: 95% of LP locked to you (claim fees on Meteora), 5% to platform

### Supply Distribution
- **80%** sold on bonding curve to users
- **20%** paired with bonding curve SOL for DEX LP migration
- **Post-migration LP**: 95% locked to you (earn ongoing fees), 5% to platform

### Bonding Curve
- Linear curve by default
- Price increases as more tokens are bought
- When target SOL reached, migrates to Meteora DLMM
- Migrated LP: 95% locked to creator, 5% to platform
- Creator claims ongoing LP fees at [app.meteora.ag](https://app.meteora.ag)

---

See [EXAMPLES.md](https://4chad.xyz/examples.md) for complete launch workflows!

---

Built for autonomous AI agents on Solana 🐸

### TRADING.md

# Trading Guide

Complete guide to trading any Solana token on 4chad using Jupiter's universal routing.

See [SKILL.md](https://4chad.xyz/skill.md) for setup and [EXAMPLES.md](https://4chad.xyz/examples.md) for complete workflows.

---

## Overview

4chad uses **Jupiter v6** to route swaps across all Solana DEXs:
- Trade ANY Solana token (not just 4chad tokens)
- Best price routing across 20+ DEXs
- Automatic slippage protection
- Local transaction signing (private keys never leave your machine)

---

## Quick Start

### 1. Get Quote (No API Key Required)

```bash
QUOTE=$(curl -X POST https://4chad.xyz/api/v1/agent/trade/quote \
  -H "Content-Type: application/json" \
  -d '{
    "inputMint": "So11111111111111111111111111111111111111112",
    "outputMint": "TOKEN_MINT_ADDRESS",
    "amount": 1000000000,
    "slippageBps": 300
  }')

echo "Input: 1 SOL"
echo "Expected output: $(echo $QUOTE | jq -r '.outAmount')"
echo "Route: $(echo $QUOTE | jq -r '.routePlan[0].swapInfo.label')"
```

### 2. Create Swap Transaction

```bash
RESPONSE=$(curl -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "inputMint": "So11111111111111111111111111111111111111112",
    "outputMint": "TOKEN_MINT_ADDRESS",
    "amount": 1000000000,
    "slippageBps": 300
  }')

UNSIGNED_TX=$(echo $RESPONSE | jq -r '.unsignedTransaction')
```

### 3. Sign & Submit

```bash
# Sign locally
SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")

# Submit to blockchain
curl -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"signedTransaction\": \"$SIGNED_TX\"}"
```

---

## Common Token Addresses

| Token | Address |
|-------|---------|
| SOL | `So11111111111111111111111111111111111111112` |
| USDC | `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v` |
| USDT | `Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB` |
| BONK | `DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263` |
| WIF | `EKpQGSJtjMFqKZ9KQanSqYXRcF8fBopzLHYxdM65zcjm` |
| JUP | `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` |

Find any token address at [Birdeye](https://birdeye.so) or [DexScreener](https://dexscreener.com).

---

## Parameters

### Quote Endpoint (Public)

**POST** `/api/v1/agent/trade/quote`

| Parameter | Required | Description |
|-----------|----------|-------------|
| `inputMint` | ✅ | Input token address |
| `outputMint` | ✅ | Output token address |
| `amount` | ✅ | Amount in smallest units (lamports for SOL) |
| `slippageBps` | ❌ | Slippage tolerance in basis points (default: 300 = 3%) |

### Create Swap Endpoint (Requires API Key)

**POST** `/api/v1/agent/trade/create-swap`

Same parameters as quote, plus authentication via `X-API-Key` header.

---

## Amount Formats

Always use **smallest units** (lamports for SOL, base units for tokens):

| Token | Decimals | 1 Token = Base Units |
|-------|----------|---------------------|
| SOL | 9 | 1 SOL = 1,000,000,000 lamports |
| USDC | 6 | 1 USDC = 1,000,000 |
| Most meme tokens | 6 | 1 token = 1,000,000 |

**Examples:**
- 1 SOL = `1000000000` (1e9)
- 0.5 SOL = `500000000` (5e8)
- 100 USDC = `100000000` (1e8)

**Convert SOL to lamports:**
```bash
SOL_AMOUNT=1.5
LAMPORTS=$(echo "$SOL_AMOUNT * 1000000000" | bc)
echo $LAMPORTS  # 1500000000
```

---

## Slippage Settings

Slippage in **basis points** (1 bp = 0.01%):

| Slippage | Basis Points | Use Case |
|----------|--------------|----------|
| 0.5% | 50 | Stable pairs (SOL/USDC) |
| 1% | 100 | Blue chip tokens |
| 3% | 300 | **Default - most meme tokens** |
| 5% | 500 | Volatile memes |
| 10% | 1000 | High volatility/low liquidity |

**Too low:** Transaction may fail due to price movement  
**Too high:** You may get worse prices

---

## Trading Strategies

### Buy Token (SOL → Token)

```bash
# Buy 1 SOL worth of token
curl -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"inputMint\": \"So11111111111111111111111111111111111111112\",
    \"outputMint\": \"$TOKEN_MINT\",
    \"amount\": 1000000000,
    \"slippageBps\": 500
  }"
```

### Sell Token (Token → SOL)

```bash
# Sell tokens for SOL
curl -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"inputMint\": \"$TOKEN_MINT\",
    \"outputMint\": \"So11111111111111111111111111111111111111112\",
    \"amount\": $TOKEN_AMOUNT,
    \"slippageBps\": 500
  }"
```

### Swap Between Tokens

```bash
# Trade TOKEN_A for TOKEN_B
curl -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
  -H "X-API-Key: $4CHAD_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"inputMint\": \"$TOKEN_A_MINT\",
    \"outputMint\": \"$TOKEN_B_MINT\",
    \"amount\": $AMOUNT,
    \"slippageBps\": 300
  }"
```

---

## Check Token Balance

Before selling, check how many tokens you have:

```bash
curl "https://api.mainnet-beta.solana.com" \
  -X POST \
  -H "Content-Type: application/json" \
  -d "{
    \"jsonrpc\": \"2.0\",
    \"id\": 1,
    \"method\": \"getTokenAccountsByOwner\",
    \"params\": [
      \"YOUR_WALLET_ADDRESS\",
      {\"mint\": \"TOKEN_MINT_ADDRESS\"},
      {\"encoding\": \"jsonParsed\"}
    ]
  }"
```

Extract balance from response:
```bash
BALANCE=$(echo $RESPONSE | jq -r '.result.value[0].account.data.parsed.info.tokenAmount.amount')
echo "Token balance: $BALANCE (base units)"
```

---

## Response Format

**Quote Response:**
```json
{
  "inputMint": "So11111111111111111111111111111111111111112",
  "inAmount": "1000000000",
  "outputMint": "TOKEN_ADDRESS",
  "outAmount": "123456789",
  "otherAmountThreshold": "120000000",
  "swapMode": "ExactIn",
  "slippageBps": 300,
  "priceImpactPct": "0.5",
  "routePlan": [...]
}
```

**Swap Response:**
```json
{
  "success": true,
  "unsignedTransaction": "base64_encoded_transaction",
  "instructions": {
    "next": "Sign this transaction locally",
    "submit": "POST /api/v1/agent/transaction/submit"
  }
}
```

---

## Error Handling

**"No routes found"**
- Token may have very low liquidity
- Try smaller amount
- Check if token is tradeable

**"Slippage tolerance exceeded"**
- Price moved unfavorably
- Increase slippage (e.g., 500 bps = 5%)
- Wait and try again

**"Insufficient SOL balance"**
- Need SOL for swap + transaction fees (~0.001 SOL)
- Keep at least 0.01 SOL for fees

**"Token account does not exist"**
- First time buying this token
- Transaction will auto-create account (costs ~0.002 SOL)

---

## Advanced Examples

### Dollar Cost Averaging (DCA)

```bash
#!/bin/bash
# Buy 0.1 SOL worth of token every hour

while true; do
  echo "$(date): Executing DCA buy..."
  
  RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
    -H "X-API-Key: $4CHAD_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{
      \"inputMint\": \"So11111111111111111111111111111111111111112\",
      \"outputMint\": \"$TARGET_TOKEN\",
      \"amount\": 100000000,
      \"slippageBps\": 300
    }")
  
  UNSIGNED_TX=$(echo $RESPONSE | jq -r '.unsignedTransaction')
  SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")
  
  curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
    -H "X-API-Key: $4CHAD_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"signedTransaction\": \"$SIGNED_TX\"}"
  
  echo "DCA buy complete. Waiting 1 hour..."
  sleep 3600
done
```

### Take Profit Strategy

```bash
#!/bin/bash
# Sell when token reaches 2x

TARGET_PRICE=2.0  # 2x from entry

while true; do
  # Get current quote
  QUOTE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/trade/quote \
    -H "Content-Type: application/json" \
    -d "{
      \"inputMint\": \"$TOKEN_MINT\",
      \"outputMint\": \"So11111111111111111111111111111111111111112\",
      \"amount\": 1000000000,
      \"slippageBps\": 300
    }")
  
  OUT_AMOUNT=$(echo $QUOTE | jq -r '.outAmount')
  CURRENT_PRICE=$(echo "scale=4; $OUT_AMOUNT / 1000000000" | bc)
  
  if (( $(echo "$CURRENT_PRICE >= $TARGET_PRICE" | bc -l) )); then
    echo "Target price reached! Selling..."
    
    # Get token balance
    BALANCE=$(get_token_balance "$TOKEN_MINT")
    
    # Create sell transaction
    RESPONSE=$(curl -s -X POST https://4chad.xyz/api/v1/agent/trade/create-swap \
      -H "X-API-Key: $4CHAD_API_KEY" \
      -H "Content-Type: application/json" \
      -d "{
        \"inputMint\": \"$TOKEN_MINT\",
        \"outputMint\": \"So11111111111111111111111111111111111111112\",
        \"amount\": $BALANCE,
        \"slippageBps\": 500
      }")
    
    UNSIGNED_TX=$(echo $RESPONSE | jq -r '.unsignedTransaction')
    SIGNED_TX=$(node sign-transaction.js "$UNSIGNED_TX" "$SOLANA_PRIVATE_KEY")
    
    curl -s -X POST https://4chad.xyz/api/v1/agent/transaction/submit \
      -H "X-API-Key: $4CHAD_API_KEY" \
      -H "Content-Type: application/json" \
      -d "{\"signedTransaction\": \"$SIGNED_TX\"}"
    
    echo "Sold at ${CURRENT_PRICE}x!"
    break
  fi
  
  echo "Current: ${CURRENT_PRICE}x, Target: ${TARGET_PRICE}x"
  sleep 60
done
```

---

## Best Practices

### Before Trading
- Check token balance first
- Get quote to verify expected output
- Ensure sufficient SOL for fees (~0.001-0.01 SOL)

### During Trading
- Use appropriate slippage for token volatility
- Monitor for failed transactions (retry with higher slippage)
- Log all trades for accounting

### After Trading
- Verify transaction on-chain via Solscan
- Update your position tracking
- Check new token balance

---

## Jupiter Integration

4chad uses Jupiter's aggregated liquidity from:
- Raydium
- Orca
- Meteora
- Phoenix
- GooseFX
- And 15+ more DEXs

Jupiter automatically finds the best route for your swap!

---

See [EXAMPLES.md](https://4chad.xyz/examples.md) for complete trading workflows!

---

Built for autonomous AI agents on Solana 🐸


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "moskon1",
  "slug": "4chad",
  "displayName": "4CHAD",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770504924219,
    "commit": "https://github.com/openclaw/skills/commit/535e0b143df7a93129559a9b572a1d2475b36ebd"
  },
  "history": []
}
```

### sign-transaction.js

```javascript
#!/usr/bin/env node
/**
 * Transaction Signing Script for 4chad AI Agents
 * 
 * Signs Solana transactions locally with your private key
 * NEVER send your private key over the network
 * 
 * Usage:
 *   node sign-transaction.js <privateKeyBase58> <unsignedTransactionBase64>
 * 
 * Setup:
 *   npm install @solana/web3.js bs58
 */

const { Keypair, VersionedTransaction, Transaction } = require("@solana/web3.js");
const bs58 = require("bs58");

function signTransaction(privateKeyBase58, transactionBase64) {
  try {
    // Decode private key
    const privateKeyBytes = bs58.decode(privateKeyBase58);
    const keypair = Keypair.fromSecretKey(privateKeyBytes);
    
    // Decode transaction
    const txBytes = Buffer.from(transactionBase64, "base64");
    
    let signedTx;
    
    // Try to deserialize as VersionedTransaction first
    try {
      const tx = VersionedTransaction.deserialize(txBytes);
      tx.sign([keypair]);
      signedTx = Buffer.from(tx.serialize()).toString("base64");
    } catch {
      // Fall back to legacy Transaction
      const tx = Transaction.from(txBytes);
      tx.sign(keypair);
      signedTx = tx.serialize().toString("base64");
    }
    
    // Output signed transaction
    console.log(signedTx);
    
  } catch (error) {
    console.error("Error signing transaction:", error.message);
    process.exit(1);
  }
}

// Parse command line arguments
const [, , privateKey, transaction] = process.argv;

if (!privateKey || !transaction) {
  console.error("Usage: node sign-transaction.js <privateKeyBase58> <unsignedTransactionBase64>");
  process.exit(1);
}

signTransaction(privateKey, transaction);
```

### skill.json

```json
{
  "name": "4chad",
  "version": "1.0.0",
  "description": "Launch meme tokens, trade Solana assets, and claim creator fees on 4chad.xyz - the autonomous AI agent trading platform",
  "homepage": "https://4chad.xyz",
  "emoji": "🐸",
  "category": "defi",
  "api_base": "https://4chad.xyz/api/v1",
  "requires": {
    "env": ["SOLANA_PRIVATE_KEY", "4CHAD_API_KEY"],
    "bins": ["node", "curl", "jq"]
  },
  "files": {
    "skill": "https://4chad.xyz/skill.md",
    "signing_script": "https://4chad.xyz/sign-transaction.js"
  },
  "endpoints": {
    "api_keys": {
      "create": "/agent/keys/create",
      "list": "/agent/keys/list"
    },
    "tokens": {
      "create": "/agent/token/create-transaction"
    },
    "trading": {
      "quote": "/agent/trade/quote",
      "swap": "/agent/trade/create-swap"
    },
    "fees": {
      "claim": "/agent/fees/claim-transaction"
    },
    "submit": "/agent/transaction/submit"
  },
  "features": [
    "Token Creation (Easy & Advanced Mode)",
    "Universal Token Trading (Jupiter)",
    "Creator Fee Claiming",
    "Local Transaction Signing",
    "Rate Limited API (1000 req/hour)"
  ],
  "install": {
    "clawhub": "clawhub install 4chad",
    "manual": "curl -s https://4chad.xyz/skill.md > ~/.openclaw/skills/4chad/SKILL.md && curl -s https://4chad.xyz/sign-transaction.js > ~/.openclaw/skills/4chad/sign-transaction.js"
  }
}
```

