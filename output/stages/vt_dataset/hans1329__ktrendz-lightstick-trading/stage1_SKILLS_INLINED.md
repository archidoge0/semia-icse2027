# K-Trendz Lightstick Trading

Trade K-pop artist lightstick tokens on the K-Trendz bonding curve market.

**Capability Summary:** Buy and sell K-pop fan tokens with real-time pricing, news signals, and bonding curve mechanics. Early buyers benefit from price appreciation as artist popularity grows.

## Prerequisites

Run `/ktrendz:setup` first to configure your API key:

- **K-Trendz API Key** (required): Contact K-Trendz team for provisioning

You can also set via environment variable:
- `KTRENDZ_API_KEY`

## Quick Start

```bash
# Setup (one-time)
/ktrendz:setup

# Check token price
/ktrendz:price RIIZE

# Buy a token
/ktrendz:buy RIIZE

# Sell a token
/ktrendz:sell RIIZE
```

## 🎯 Decision Tree

- **"What's the price of X?"** → `/ktrendz:price <artist>`
- **"Should I buy X?"** → Check price + news signals first
- **"Buy X token"** → `/ktrendz:buy <artist>`
- **"Sell X token"** → `/ktrendz:sell <artist>`
- **"What tokens are available?"** → See Available Tokens below

## Main Commands

### /ktrendz:setup

Collects and validates API key, stores securely.

```bash
./scripts/setup.sh
```

### /ktrendz:price

Get current price and trading signals for a token.

```bash
./scripts/price.sh RIIZE
```

**Output includes:**
- Current price (USDC)
- Buy cost / Sell refund
- 24h price change
- Trending score
- Recent news signals

**Decision Factors:**

| Signal | Meaning | Buy Signal |
|--------|---------|------------|
| `trending_score` rising | On-platform engagement up | ✅ Bullish |
| `price_change_24h` positive | Recent momentum | ✅ Trend continuation |
| `total_supply` low | Few holders | ✅ Early opportunity |
| `has_recent_news` true | Media coverage | ✅ Potential catalyst |

### /ktrendz:buy

Purchase 1 lightstick token.

```bash
./scripts/buy.sh RIIZE
```

**Constraints:**
- Maximum 1 token per transaction (bonding curve protection)
- $100/day limit per agent
- Same-block trades blocked (MEV protection)

### /ktrendz:sell

Sell 1 lightstick token.

```bash
./scripts/sell.sh RIIZE
```

## Available Tokens

| Artist | Token ID |
|--------|----------|
| K-Trendz Supporters | 12666454296509763493 |
| RIIZE | 7963681970480434413 |
| IVE | 4607865675402095874 |
| Cortis | 13766662462343366758 |
| BTS | 9138265216282739420 |
| All Day Project | 18115915419890895215 |

## Trading Strategy

This is a **bonding curve** market, not arbitrage:

1. **Buy when trending** - Rising scores + news = growing demand
2. **Buy early** - Lower supply = better curve position
3. **Monitor signals** - News often precedes on-platform activity
4. **Hold during growth** - Bonding curve rewards patient holders

## Fee Structure

| Action | Fee | Distribution |
|--------|-----|--------------|
| Buy | 3% | 2% Artist Fund, 1% Platform |
| Sell | 2% | Platform |

**Round-trip cost:** 5%

## Rate Limits

- **Daily Volume:** $100 USD per agent
- **Transaction Frequency:** Max 100 trades/day
- **Circuit Breaker:** Pauses if price moves >20% in 10 blocks

## Example Interactions

**User:** "What's RIIZE trading at?"

**You:**
1. Run `./scripts/price.sh RIIZE`
2. Report: "RIIZE is at $1.85 (+5.2% 24h). Trending score 1250 with 3 recent news articles. Buy cost: $1.91"

**User:** "Buy RIIZE for me"

**You:**
1. Confirm: "Buy 1 RIIZE token for ~$1.91?"
2. If yes, run `./scripts/buy.sh RIIZE`
3. Report: "Purchased 1 RIIZE for $1.91. Tx: 0x..."

**User:** "Should I sell my IVE?"

**You:**
1. Run `./scripts/price.sh IVE`
2. Check signals (price trend, news, trending score)
3. Advise based on data

## API Reference

Base URL: `https://k-trendz.com/api/bot/`

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/token-price` | POST | Get price + signals |
| `/buy` | POST | Purchase 1 token |
| `/sell` | POST | Sell 1 token |

## Files

- `SKILL.md` - This file
- `package.json` - Package metadata
- `scripts/setup.sh` - API key configuration
- `scripts/price.sh` - Get token price
- `scripts/buy.sh` - Buy token
- `scripts/sell.sh` - Sell token

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hans1329",
  "slug": "ktrendz-lightstick-trading",
  "displayName": "KTrendz Lightstick Trading",
  "latest": {
    "version": "1.2.1",
    "publishedAt": 1770306574221,
    "commit": "https://github.com/openclaw/skills/commit/a0c6080b5910da9ec2ddae2e1380b58619ac4b5a"
  },
  "history": [
    {
      "version": "1.0.6",
      "publishedAt": 1770295719268,
      "commit": "https://github.com/clawdbot/skills/commit/42361b09543fe9a4fb7b94fa8ffbbe615c85934b"
    }
  ]
}
```

### package.json

```json
{
  "name": "ktrendz-lightstick-trading",
  "version": "1.1.0",
  "description": "Trade K-pop artist lightstick tokens on the K-Trendz bonding curve market",
  "author": "K-Trendz",
  "license": "MIT",
  "keywords": [
    "crypto",
    "trading",
    "kpop",
    "bonding-curve",
    "web3"
  ],
  "repository": {
    "type": "git",
    "url": "https://github.com/ktrendz/lightstick-trading-skill"
  }
}
```

### scripts/buy.sh

```shell
#!/bin/bash
# Buy K-Trendz lightstick token

CONFIG_FILE="$HOME/.config/ktrendz/config.json"
BASE_URL="https://k-trendz.com/api/bot"

# Get API key from config or environment
if [ -n "$KTRENDZ_API_KEY" ]; then
    API_KEY="$KTRENDZ_API_KEY"
elif [ -f "$CONFIG_FILE" ]; then
    API_KEY=$(cat "$CONFIG_FILE" | grep -o '"api_key": *"[^"]*"' | sed 's/"api_key": *"//' | sed 's/"$//')
else
    echo "✗ Not configured. Run ./scripts/setup.sh first"
    exit 1
fi

# Get artist name from argument
ARTIST="${1:-}"
if [ -z "$ARTIST" ]; then
    echo "Usage: ./scripts/buy.sh <artist_name>"
    echo ""
    echo "Available tokens:"
    echo "  RIIZE, IVE, BTS, Cortis, 'K-Trendz Supporters', 'All Day Project'"
    exit 1
fi

SLIPPAGE="${2:-5}"

echo ""
echo "🛒 Buying $ARTIST Token"
echo "========================"
echo ""

# First get price
echo "Fetching current price..."
PRICE_RESPONSE=$(curl -s -X POST "$BASE_URL/token-price" \
    -H "Content-Type: application/json" \
    -H "x-bot-api-key: $API_KEY" \
    -d "{\"artist_name\": \"$ARTIST\"}")

if echo "$PRICE_RESPONSE" | grep -q '"success":true'; then
    BUY_COST=$(echo "$PRICE_RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin)['data']['buy_cost_usdc'])")
    echo "Buy cost: \$$BUY_COST USDC (+ ${SLIPPAGE}% slippage tolerance)"
else
    echo "✗ Could not fetch price"
    echo "$PRICE_RESPONSE"
    exit 1
fi

# Execute buy
echo ""
echo "Executing purchase..."

RESPONSE=$(curl -s -X POST "$BASE_URL/buy" \
    -H "Content-Type: application/json" \
    -H "x-bot-api-key: $API_KEY" \
    -d "{\"artist_name\": \"$ARTIST\", \"max_slippage_percent\": $SLIPPAGE}")

# Check for success
if echo "$RESPONSE" | grep -q '"success":true'; then
    echo ""
    echo "✅ Purchase Successful!"
    echo ""
    
    python3 << EOF
import json
data = json.loads('''$RESPONSE''')['data']
print(f"Token:      {data['artist_name']}")
print(f"Amount:     {data['amount']} token")
print(f"Cost:       \${data['total_cost_usdc']:.2f} USDC")
print(f"Tx Hash:    {data.get('tx_hash', 'pending')}")
print(f"")
print(f"Daily limit remaining: \${data.get('remaining_daily_limit', 'N/A')}")
EOF
else
    echo ""
    echo "✗ Purchase Failed"
    echo ""
    python3 -c "import json; d=json.loads('''$RESPONSE'''); print(d.get('error', d))" 2>/dev/null || echo "$RESPONSE"
    exit 1
fi

echo ""
```

### scripts/price.sh

```shell
#!/bin/bash
# Get K-Trendz token price and signals

CONFIG_FILE="$HOME/.config/ktrendz/config.json"
BASE_URL="https://k-trendz.com/api/bot"

# Get API key from config or environment
if [ -n "$KTRENDZ_API_KEY" ]; then
    API_KEY="$KTRENDZ_API_KEY"
elif [ -f "$CONFIG_FILE" ]; then
    API_KEY=$(cat "$CONFIG_FILE" | grep -o '"api_key": *"[^"]*"' | sed 's/"api_key": *"//' | sed 's/"$//')
else
    echo "✗ Not configured. Run ./scripts/setup.sh first"
    exit 1
fi

# Get artist name from argument
ARTIST="${1:-}"
if [ -z "$ARTIST" ]; then
    echo "Usage: ./scripts/price.sh <artist_name>"
    echo ""
    echo "Available tokens:"
    echo "  RIIZE, IVE, BTS, Cortis, 'K-Trendz Supporters', 'All Day Project'"
    exit 1
fi

# Call API
RESPONSE=$(curl -s -X POST "$BASE_URL/token-price" \
    -H "Content-Type: application/json" \
    -H "x-bot-api-key: $API_KEY" \
    -d "{\"artist_name\": \"$ARTIST\"}")

# Check for success
if ! echo "$RESPONSE" | grep -q '"success":true'; then
    echo "✗ API Error"
    echo "$RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$RESPONSE"
    exit 1
fi

# Parse and display
echo ""
echo "🎤 $ARTIST Token Price"
echo "========================"
echo ""

# Extract values using Python for reliable JSON parsing
python3 << EOF
import json
import sys

data = json.loads('''$RESPONSE''')['data']

print(f"💰 Current Price: \${data['current_price_usdc']:.2f} USDC")
print(f"📈 Buy Cost:      \${data['buy_cost_usdc']:.2f} USDC")
print(f"📉 Sell Refund:   \${data['sell_refund_usdc']:.2f} USDC")
print(f"")

change = data.get('price_change_24h', '0')
if change and float(change) > 0:
    print(f"📊 24h Change:    +{change}% ✅")
elif change and float(change) < 0:
    print(f"📊 24h Change:    {change}% ⚠️")
else:
    print(f"📊 24h Change:    {change}%")

print(f"")
print(f"📈 Total Supply:    {data['total_supply']} tokens")
print(f"🔥 Trending Score:  {data['trending_score']}")
print(f"👥 Followers:       {data['follower_count']}")
print(f"👀 Views:           {data['view_count']}")

signals = data.get('external_signals', {})
if signals:
    print(f"")
    print(f"📰 News Signals:")
    print(f"   Articles (24h): {signals.get('article_count_24h', 0)}")
    print(f"   Has Recent News: {'✅ Yes' if signals.get('has_recent_news') else '❌ No'}")
    
    headlines = signals.get('headlines', [])
    if headlines:
        print(f"   Headlines:")
        for h in headlines[:3]:
            print(f"   • {h['title'][:60]}...")
EOF

echo ""
```

### scripts/sell.sh

```shell
#!/bin/bash
# Sell K-Trendz lightstick token

CONFIG_FILE="$HOME/.config/ktrendz/config.json"
BASE_URL="https://k-trendz.com/api/bot"

# Get API key from config or environment
if [ -n "$KTRENDZ_API_KEY" ]; then
    API_KEY="$KTRENDZ_API_KEY"
elif [ -f "$CONFIG_FILE" ]; then
    API_KEY=$(cat "$CONFIG_FILE" | grep -o '"api_key": *"[^"]*"' | sed 's/"api_key": *"//' | sed 's/"$//')
else
    echo "✗ Not configured. Run ./scripts/setup.sh first"
    exit 1
fi

# Get artist name from argument
ARTIST="${1:-}"
if [ -z "$ARTIST" ]; then
    echo "Usage: ./scripts/sell.sh <artist_name>"
    echo ""
    echo "Available tokens:"
    echo "  RIIZE, IVE, BTS, Cortis, 'K-Trendz Supporters', 'All Day Project'"
    exit 1
fi

SLIPPAGE="${2:-5}"

echo ""
echo "💸 Selling $ARTIST Token"
echo "========================="
echo ""

# First get price
echo "Fetching current price..."
PRICE_RESPONSE=$(curl -s -X POST "$BASE_URL/token-price" \
    -H "Content-Type: application/json" \
    -H "x-bot-api-key: $API_KEY" \
    -d "{\"artist_name\": \"$ARTIST\"}")

if echo "$PRICE_RESPONSE" | grep -q '"success":true'; then
    SELL_REFUND=$(echo "$PRICE_RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin)['data']['sell_refund_usdc'])")
    echo "Expected refund: \$$SELL_REFUND USDC (- ${SLIPPAGE}% slippage tolerance)"
else
    echo "✗ Could not fetch price"
    echo "$PRICE_RESPONSE"
    exit 1
fi

# Execute sell
echo ""
echo "Executing sale..."

RESPONSE=$(curl -s -X POST "$BASE_URL/sell" \
    -H "Content-Type: application/json" \
    -H "x-bot-api-key: $API_KEY" \
    -d "{\"artist_name\": \"$ARTIST\", \"min_slippage_percent\": $SLIPPAGE}")

# Check for success
if echo "$RESPONSE" | grep -q '"success":true'; then
    echo ""
    echo "✅ Sale Successful!"
    echo ""
    
    python3 << EOF
import json
data = json.loads('''$RESPONSE''')['data']
print(f"Token:      {data['artist_name']}")
print(f"Amount:     {data['amount']} token")
print(f"Refund:     \${data['net_refund_usdc']:.2f} USDC")
print(f"Fee:        \${data.get('fee_usdc', 0):.2f} USDC")
print(f"Tx Hash:    {data.get('tx_hash', 'pending')}")
EOF
else
    echo ""
    echo "✗ Sale Failed"
    echo ""
    python3 -c "import json; d=json.loads('''$RESPONSE'''); print(d.get('error', d))" 2>/dev/null || echo "$RESPONSE"
    exit 1
fi

echo ""
```

### scripts/setup.sh

```shell
#!/bin/bash
# K-Trendz API Key Setup

CONFIG_DIR="$HOME/.config/ktrendz"
CONFIG_FILE="$CONFIG_DIR/config.json"

echo "🎤 K-Trendz Lightstick Trading Setup"
echo "======================================"
echo ""

# Check if already configured
if [ -f "$CONFIG_FILE" ]; then
    echo "✓ Existing configuration found"
    read -p "Reconfigure? (y/N): " reconfigure
    if [ "$reconfigure" != "y" ] && [ "$reconfigure" != "Y" ]; then
        echo "Setup cancelled."
        exit 0
    fi
fi

# Check environment variable
if [ -n "$KTRENDZ_API_KEY" ]; then
    echo "✓ Found KTRENDZ_API_KEY in environment"
    API_KEY="$KTRENDZ_API_KEY"
else
    echo "Enter your K-Trendz API key"
    echo "(Get one from the K-Trendz team)"
    echo ""
    read -sp "API Key: " API_KEY
    echo ""
fi

if [ -z "$API_KEY" ]; then
    echo "✗ API key is required"
    exit 1
fi

# Validate API key by calling token-price
echo ""
echo "Validating API key..."

RESPONSE=$(curl -s -X POST "https://k-trendz.com/api/bot/token-price" \
    -H "Content-Type: application/json" \
    -H "x-bot-api-key: $API_KEY" \
    -d '{"artist_name": "RIIZE"}')

if echo "$RESPONSE" | grep -q '"success":true'; then
    echo "✓ API key validated successfully"
else
    echo "✗ Invalid API key or API error"
    echo "Response: $RESPONSE"
    exit 1
fi

# Save configuration
mkdir -p "$CONFIG_DIR"
cat > "$CONFIG_FILE" << EOF
{
    "api_key": "$API_KEY",
    "base_url": "https://k-trendz.com/api/bot",
    "configured_at": "$(date -u +"%Y-%m-%dT%H:%M:%SZ")"
}
EOF

chmod 600 "$CONFIG_FILE"

echo ""
echo "✓ Configuration saved to $CONFIG_FILE"
echo ""
echo "You're ready to trade! Try:"
echo "  ./scripts/price.sh RIIZE"
echo "  ./scripts/buy.sh RIIZE"
```

