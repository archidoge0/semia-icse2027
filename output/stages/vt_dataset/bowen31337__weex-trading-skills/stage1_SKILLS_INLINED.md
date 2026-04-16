---
name: weex-trading
description: WEEX Futures exchange integration. Trade USDT-M perpetual futures with up to 125x leverage on WEEX.
metadata:
  emoji: "🔵"
  category: "trading"
  tags: ["crypto", "futures", "trading", "weex", "derivatives"]
  requires:
    bins: ["curl", "jq", "python3", "openssl"]
  compatibility:
    - claude
    - openai
    - gemini
    - llama
    - mistral
    - any-agent
---

# WEEX Futures Trading 🔵

Open AI Agent Skill for USDT-margined perpetual futures trading on WEEX exchange. Up to 125x leverage.

> **Open Agent Skill**: This skill is designed to work with any AI agent that supports bash/curl commands, including Claude, GPT, Gemini, LLaMA, Mistral, and other LLM-based agents.

## Features

- 📊 **Futures Trading** - USDT-M perpetual contracts up to 125x leverage
- 💰 **Account Management** - Balance, positions, margin settings
- 📈 **Market Data** - Tickers, order book, candlesticks, funding rates
- 🎯 **Advanced Orders** - Trigger orders, TP/SL, conditional orders
- 🤖 **AI Integration** - Log AI trading decisions
- 🔌 **Universal Compatibility** - Works with any AI agent supporting shell commands

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `WEEX_API_KEY` | API Key from WEEX | Yes |
| `WEEX_API_SECRET` | API Secret | Yes |
| `WEEX_PASSPHRASE` | API Passphrase | Yes |
| `WEEX_BASE_URL` | API base URL | No (default: https://api-contract.weex.com) |

## Authentication

```bash
API_KEY="${WEEX_API_KEY}"
SECRET="${WEEX_API_SECRET}"
PASSPHRASE="${WEEX_PASSPHRASE}"
BASE_URL="${WEEX_BASE_URL:-https://api-contract.weex.com}"

TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")

# Generate signature
generate_signature() {
  local method="$1"
  local path="$2"
  local body="$3"
  local message="${TIMESTAMP}${method}${path}${body}"
  echo -n "$message" | openssl dgst -sha256 -hmac "$SECRET" -binary | base64
}
```

---

# Market Data Endpoints (No Auth)

## Get Server Time

```bash
curl -s "${BASE_URL}/capi/v2/market/time" | jq '.'
```

## Get All Contracts Info

```bash
curl -s "${BASE_URL}/capi/v2/market/contracts" | jq '.data[] | {symbol: .symbol, baseCoin: .underlying_index, quoteCoin: .quote_currency, contractVal: .contract_val, minLeverage: .minLeverage, maxLeverage: .maxLeverage, tickSize: .tick_size, sizeIncrement: .size_increment}'
```

## Get Single Contract Info

```bash
SYMBOL="cmt_btcusdt"

curl -s "${BASE_URL}/capi/v2/market/contracts?symbol=${SYMBOL}" | jq '.data'
```

## Get Ticker Price

```bash
SYMBOL="cmt_btcusdt"

curl -s "${BASE_URL}/capi/v2/market/ticker?symbol=${SYMBOL}" | jq '.data | {symbol: .symbol, last: .last, high: .high_24h, low: .low_24h, volume: .volume_24h, markPrice: .markPrice}'
```

## Get All Tickers

```bash
curl -s "${BASE_URL}/capi/v2/market/tickers" | jq '.data[] | {symbol: .symbol, last: .last, change: .priceChangePercent, volume: .volume_24h}'
```

## Get Order Book

```bash
SYMBOL="cmt_btcusdt"

curl -s "${BASE_URL}/capi/v2/market/depth?symbol=${SYMBOL}&limit=15" | jq '.data | {asks: .asks[:5], bids: .bids[:5]}'
```

## Get Recent Trades

```bash
SYMBOL="cmt_btcusdt"
LIMIT="50"

curl -s "${BASE_URL}/capi/v2/market/trades?symbol=${SYMBOL}&limit=${LIMIT}" | jq '.data[] | {time: .time, price: .price, size: .size, side: (if .isBuyerMaker then "sell" else "buy" end)}'
```

## Get Candlestick Data

```bash
SYMBOL="cmt_btcusdt"
GRANULARITY="1h"    # 1m, 5m, 15m, 30m, 1h, 4h, 12h, 1d, 1w
LIMIT="100"

curl -s "${BASE_URL}/capi/v2/market/candles?symbol=${SYMBOL}&granularity=${GRANULARITY}&limit=${LIMIT}" | jq '.data[] | {timestamp: .[0], open: .[1], high: .[2], low: .[3], close: .[4], volume: .[5]}'
```

## Get Index Price

```bash
SYMBOL="cmt_btcusdt"

curl -s "${BASE_URL}/capi/v2/market/index?symbol=${SYMBOL}" | jq '.data | {symbol: .symbol, index: .index, timestamp: .timestamp}'
```

## Get Open Interest

```bash
SYMBOL="cmt_btcusdt"

curl -s "${BASE_URL}/capi/v2/market/open_interest?symbol=${SYMBOL}" | jq '.data[] | {symbol: .symbol, openInterest: .base_volume, value: .target_volume}'
```

## Get Current Funding Rate

```bash
SYMBOL="cmt_btcusdt"

curl -s "${BASE_URL}/capi/v2/market/currentFundRate?symbol=${SYMBOL}" | jq '.data[] | {symbol: .symbol, rate: .fundingRate, nextSettlement: .timestamp}'
```

## Get Historical Funding Rates

```bash
SYMBOL="cmt_btcusdt"
LIMIT="20"

curl -s "${BASE_URL}/capi/v2/market/getHistoryFundRate?symbol=${SYMBOL}&limit=${LIMIT}" | jq '.data[] | {symbol: .symbol, rate: .fundingRate, settleTime: .fundingTime}'
```

## Get Next Funding Time

```bash
SYMBOL="cmt_btcusdt"

curl -s "${BASE_URL}/capi/v2/market/funding_time?symbol=${SYMBOL}" | jq '.data | {symbol: .symbol, nextFundingTime: .fundingTime}'
```

---

# Account Endpoints (Auth Required)

## Get Account Assets

```bash
PATH_URL="/capi/v2/account/assets"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "GET" "$PATH_URL" "")

curl -s "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" | jq '.data[] | {coin: .coinName, available: .available, frozen: .frozen, equity: .equity, unrealizedPnl: .unrealizePnl}'
```

## Get Account List with Settings

```bash
PATH_URL="/capi/v2/account/getAccounts"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "GET" "$PATH_URL" "")

curl -s "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" | jq '.data'
```

## Get Single Account by Coin

```bash
COIN="USDT"

PATH_URL="/capi/v2/account/getAccount?coin=${COIN}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "GET" "$PATH_URL" "")

curl -s "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" | jq '.data'
```

## Get User Settings

```bash
SYMBOL="cmt_btcusdt"

PATH_URL="/capi/v2/account/settings?symbol=${SYMBOL}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "GET" "$PATH_URL" "")

curl -s "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" | jq '.data'
```

## Change Leverage

```bash
SYMBOL="cmt_btcusdt"
LEVERAGE="20"
MARGIN_MODE="1"        # 1=Cross, 3=Isolated

PATH_URL="/capi/v2/account/leverage"
BODY="{\"symbol\":\"${SYMBOL}\",\"marginMode\":${MARGIN_MODE},\"longLeverage\":\"${LEVERAGE}\",\"shortLeverage\":\"${LEVERAGE}\"}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

## Adjust Position Margin (Isolated Only)

```bash
POSITION_ID="123456789"      # Isolated position ID
AMOUNT="100"                 # Positive to add, negative to reduce

PATH_URL="/capi/v2/account/adjustMargin"
BODY="{\"coinId\":2,\"isolatedPositionId\":${POSITION_ID},\"collateralAmount\":\"${AMOUNT}\"}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

## Auto Margin Top-Up (Isolated Only)

```bash
POSITION_ID="123456789"      # Isolated position ID
AUTO_APPEND="true"           # true to enable, false to disable

PATH_URL="/capi/v2/account/modifyAutoAppendMargin"
BODY="{\"positionId\":${POSITION_ID},\"autoAppendMargin\":${AUTO_APPEND}}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

## Get Account Bill History

```bash
COIN="USDT"
LIMIT="20"

PATH_URL="/capi/v2/account/bills"
BODY="{\"coin\":\"${COIN}\",\"limit\":${LIMIT}}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.data'
```

---

# Position Endpoints (Auth Required)

## Get All Positions

```bash
PATH_URL="/capi/v2/account/position/allPosition"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "GET" "$PATH_URL" "")

curl -s "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" | jq '.data[] | select(.size != "0") | {symbol: .symbol, side: .side, size: .size, leverage: .leverage, unrealizedPnl: .unrealizePnl, entryPrice: .avg_cost}'
```

## Get Single Position

```bash
SYMBOL="cmt_btcusdt"

PATH_URL="/capi/v2/account/position/singlePosition?symbol=${SYMBOL}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "GET" "$PATH_URL" "")

curl -s "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" | jq '.data[] | {symbol: .symbol, side: .side, size: .size, leverage: .leverage, unrealizedPnl: .unrealizePnl, entryPrice: .avg_cost, liquidationPrice: .liq_price}'
```

## Change Margin Mode

```bash
SYMBOL="cmt_btcusdt"
MARGIN_MODE="1"        # 1=Cross, 3=Isolated

PATH_URL="/capi/v2/account/position/changeHoldModel"
BODY="{\"symbol\":\"${SYMBOL}\",\"marginMode\":${MARGIN_MODE},\"separatedMode\":1}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

---

# Order Endpoints (Auth Required)

## Place Market Order

```bash
SYMBOL="cmt_btcusdt"
SIZE="10"              # Quantity in contracts
TYPE="1"               # 1=Open Long, 2=Open Short, 3=Close Long, 4=Close Short
CLIENT_OID="order_$(date +%s)"

PATH_URL="/capi/v2/order/placeOrder"
BODY="{\"symbol\":\"${SYMBOL}\",\"client_oid\":\"${CLIENT_OID}\",\"size\":\"${SIZE}\",\"type\":\"${TYPE}\",\"order_type\":\"0\",\"match_price\":\"1\",\"price\":\"0\"}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

## Place Limit Order

```bash
SYMBOL="cmt_btcusdt"
SIZE="10"
TYPE="1"               # 1=Open Long
PRICE="90000"          # Limit price
ORDER_TYPE="0"         # 0=Normal, 1=Post-only, 2=FOK, 3=IOC
CLIENT_OID="limit_$(date +%s)"

PATH_URL="/capi/v2/order/placeOrder"
BODY="{\"symbol\":\"${SYMBOL}\",\"client_oid\":\"${CLIENT_OID}\",\"size\":\"${SIZE}\",\"type\":\"${TYPE}\",\"order_type\":\"${ORDER_TYPE}\",\"match_price\":\"0\",\"price\":\"${PRICE}\"}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

## Get Open Orders

```bash
PATH_URL="/capi/v2/order/current"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "GET" "$PATH_URL" "")

curl -s "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" | jq '.data[] | {orderId: .order_id, symbol: .symbol, side: .type, price: .price, size: .size, status: .status}'
```

## Get Order Details

```bash
ORDER_ID="1234567890"

PATH_URL="/capi/v2/order/detail?orderId=${ORDER_ID}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "GET" "$PATH_URL" "")

curl -s "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" | jq '.data'
```

## Get Order History

```bash
SYMBOL="cmt_btcusdt"
LIMIT="50"

PATH_URL="/capi/v2/order/history?symbol=${SYMBOL}&limit=${LIMIT}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "GET" "$PATH_URL" "")

curl -s "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" | jq '.data[] | {orderId: .order_id, symbol: .symbol, side: .type, price: .price, size: .size, filledSize: .filled_qty, status: .status}'
```

## Get Trade Fills

```bash
SYMBOL="cmt_btcusdt"
LIMIT="50"

PATH_URL="/capi/v2/order/fills?symbol=${SYMBOL}&limit=${LIMIT}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "GET" "$PATH_URL" "")

curl -s "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" | jq '.data[] | {tradeId: .trade_id, orderId: .order_id, symbol: .symbol, price: .price, size: .size, fee: .fee, time: .created_at}'
```

## Cancel Order

```bash
ORDER_ID="1234567890"

PATH_URL="/capi/v2/order/cancel_order"
BODY="{\"orderId\":\"${ORDER_ID}\"}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

## Cancel All Orders

```bash
SYMBOL="cmt_btcusdt"    # Optional: omit to cancel all

PATH_URL="/capi/v2/order/cancelAllOrders"
BODY="{\"symbol\":\"${SYMBOL}\"}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

## Close All Positions

```bash
PATH_URL="/capi/v2/order/closePositions"
BODY="{}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

---

# Trigger Order Endpoints (Auth Required)

## Place Trigger Order (Stop-Loss / Take-Profit)

```bash
SYMBOL="cmt_btcusdt"
SIZE="10"
TYPE="1"               # 1=Open Long, 2=Open Short, 3=Close Long, 4=Close Short
TRIGGER_PRICE="95000"  # Price that triggers the order
EXECUTE_PRICE="0"      # 0 for market, or limit price
TRIGGER_TYPE="1"       # 1=Fill price, 2=Mark price, 3=Index price
CLIENT_OID="trigger_$(date +%s)"

PATH_URL="/capi/v2/order/plan_order"
BODY="{\"symbol\":\"${SYMBOL}\",\"client_oid\":\"${CLIENT_OID}\",\"size\":\"${SIZE}\",\"type\":\"${TYPE}\",\"trigger_price\":\"${TRIGGER_PRICE}\",\"execute_price\":\"${EXECUTE_PRICE}\",\"trend_side\":\"1\",\"trigger_type\":\"${TRIGGER_TYPE}\"}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

## Get Current Trigger Orders

```bash
SYMBOL="cmt_btcusdt"

PATH_URL="/capi/v2/order/currentPlan?symbol=${SYMBOL}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "GET" "$PATH_URL" "")

curl -s "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" | jq '.data[] | {orderId: .order_id, symbol: .symbol, triggerPrice: .trigger_price, size: .size, type: .type}'
```

## Get Trigger Order History

```bash
SYMBOL="cmt_btcusdt"
LIMIT="50"

PATH_URL="/capi/v2/order/historyPlan?symbol=${SYMBOL}&limit=${LIMIT}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "GET" "$PATH_URL" "")

curl -s "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" | jq '.data[] | {orderId: .order_id, symbol: .symbol, triggerPrice: .trigger_price, status: .status}'
```

## Cancel Trigger Order

```bash
ORDER_ID="1234567890"

PATH_URL="/capi/v2/order/cancel_plan"
BODY="{\"orderId\":\"${ORDER_ID}\"}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

---

# TP/SL Order Endpoints (Auth Required)

## Place TP/SL Order

```bash
SYMBOL="cmt_btcusdt"
SIDE="1"               # 1=Long position, 2=Short position
TP_PRICE="100000"      # Take profit trigger price
SL_PRICE="85000"       # Stop loss trigger price
TP_SIZE="10"           # Take profit size (0 for entire position)
SL_SIZE="10"           # Stop loss size (0 for entire position)

PATH_URL="/capi/v2/order/placeTpSlOrder"
BODY="{\"symbol\":\"${SYMBOL}\",\"side\":\"${SIDE}\",\"tp_trigger_price\":\"${TP_PRICE}\",\"sl_trigger_price\":\"${SL_PRICE}\",\"tp_size\":\"${TP_SIZE}\",\"sl_size\":\"${SL_SIZE}\"}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

## Modify TP/SL Order

```bash
SYMBOL="cmt_btcusdt"
SIDE="1"               # 1=Long position, 2=Short position
TP_PRICE="105000"      # New take profit price
SL_PRICE="82000"       # New stop loss price

PATH_URL="/capi/v2/order/modifyTpSlOrder"
BODY="{\"symbol\":\"${SYMBOL}\",\"side\":\"${SIDE}\",\"tp_trigger_price\":\"${TP_PRICE}\",\"sl_trigger_price\":\"${SL_PRICE}\"}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

---

# AI Integration (Auth Required)

## Upload AI Trading Log

```bash
AI_LOG="Trading decision: Buy BTC based on momentum indicators"
ORDER_ID="1234567890"

PATH_URL="/capi/v2/order/uploadAiLog"
BODY="{\"orderId\":\"${ORDER_ID}\",\"aiLog\":\"${AI_LOG}\"}"
TIMESTAMP=$(python3 -c "import time; print(int(time.time() * 1000))")
SIGNATURE=$(generate_signature "POST" "$PATH_URL" "$BODY")

curl -s -X POST "${BASE_URL}${PATH_URL}" \
  -H "ACCESS-KEY: ${API_KEY}" \
  -H "ACCESS-SIGN: ${SIGNATURE}" \
  -H "ACCESS-PASSPHRASE: ${PASSPHRASE}" \
  -H "ACCESS-TIMESTAMP: ${TIMESTAMP}" \
  -H "Content-Type: application/json" \
  -d "$BODY" | jq '.'
```

---

# Reference Tables

## Order Types

| type | Description |
|------|-------------|
| `1` | Open Long (buy to open) |
| `2` | Open Short (sell to open) |
| `3` | Close Long (sell to close) |
| `4` | Close Short (buy to close) |

## Execution Types

| order_type | Description |
|------------|-------------|
| `0` | Normal order |
| `1` | Post-only (maker only) |
| `2` | FOK (fill or kill) |
| `3` | IOC (immediate or cancel) |

## Price Types

| match_price | Description |
|-------------|-------------|
| `0` | Limit order |
| `1` | Market order |

## Margin Modes

| marginMode | Description |
|------------|-------------|
| `1` | Cross margin |
| `3` | Isolated margin |

## Trigger Types

| trigger_type | Description |
|--------------|-------------|
| `1` | Fill price (last trade price) |
| `2` | Mark price |
| `3` | Index price |

## Popular Trading Pairs

| Pair | Description |
|------|-------------|
| cmt_btcusdt | Bitcoin / USDT |
| cmt_ethusdt | Ethereum / USDT |
| cmt_solusdt | Solana / USDT |
| cmt_xrpusdt | XRP / USDT |
| cmt_dogeusdt | Dogecoin / USDT |
| cmt_bnbusdt | BNB / USDT |

---

# Safety Rules

1. **ALWAYS** display order details before execution
2. **VERIFY** trading pair and quantity
3. **CHECK** account balance before trading
4. **WARN** about leverage risks (up to 125x)
5. **NEVER** execute without user confirmation
6. **CONFIRM** position closure before executing

---

# Error Codes

| Code | Description | Solution |
|------|-------------|----------|
| `00000` | Success | - |
| `40001` | Invalid parameter | Check parameter format |
| `40101` | Invalid API key/signature | Verify credentials and timestamp |
| `40301` | IP not whitelisted | Add IP to whitelist |
| `42901` | Rate limit exceeded | Reduce request frequency |
| `50001` | Internal error | Retry after delay |

---

# Rate Limits

| Category | IP Limit | UID Limit |
|----------|----------|-----------|
| Market Data | 20 req/sec | N/A |
| Account Info | 10 req/sec | 10 req/sec |
| Order Placement | 10 req/sec | 10 req/sec |

---

# Additional Resources

- [WEEX](https://www.weex.com)
- Base URL: `https://api-contract.weex.com`
- [API Reference](references/api_reference.md)

## [Additional Markdown]

### README.md

# WEEX Futures Trading Skill 🔵

An **Open AI Agent Skill** for trading USDT-margined perpetual futures on [WEEX](https://www.weex.com) exchange with up to 125x leverage.

> **Universal Compatibility**: This skill works with any AI agent that supports bash/curl commands, including Claude, GPT-4, Gemini, LLaMA, Mistral, and other LLM-based coding assistants.

## Features

- **Market Data** - Real-time ticker, order book, trades, candlesticks, funding rates
- **Account Management** - Check balances, positions, leverage settings
- **Order Operations** - Place market/limit orders, cancel orders, close positions
- **Position Management** - Open long/short, close positions, adjust margin
- **Trigger Orders** - Stop-loss, take-profit, and conditional orders
- **TP/SL Orders** - Position-level take-profit and stop-loss
- **AI Integration** - Log AI trading decisions to WEEX
- **Python CLI Client** - Command-line tool for quick API interactions

## Supported AI Agents

| Agent | Status | Notes |
|-------|--------|-------|
| Claude (Anthropic) | ✅ Fully Supported | Claude Code, API |
| GPT-4 (OpenAI) | ✅ Fully Supported | ChatGPT, API with code interpreter |
| Gemini (Google) | ✅ Fully Supported | Gemini Pro, API |
| LLaMA (Meta) | ✅ Fully Supported | With code execution capability |
| Mistral | ✅ Fully Supported | With code execution capability |
| Other LLMs | ✅ Compatible | Any agent supporting bash/curl |

## Installation

### As AI Agent Skill

The skill can be loaded by any AI agent that reads markdown-based skill definitions:

```bash
# Clone the repository
git clone https://github.com/bowen31337/weex-futures-trading-skill.git

# Or download just the skill file
curl -L -o SKILL.md \
  https://raw.githubusercontent.com/bowen31337/weex-futures-trading-skill/main/weex-trading/SKILL.md
```

### For Claude Code

```bash
# Install to Claude Code skills directory
cp SKILL.md ~/.claude/skills/weex-trading.md
```

### For Other AI Agents

Most AI agents can use this skill by:
1. Loading the `SKILL.md` file into the conversation context
2. Or referencing it as a system prompt
3. Or using your agent's skill/plugin installation mechanism

### As Standalone Python Client

```bash
git clone https://github.com/bowen31337/weex-futures-trading-skill.git
cd weex-futures-trading-skill
pip install requests
```

## Configuration

Set your WEEX API credentials as environment variables:

```bash
export WEEX_API_KEY=your_api_key
export WEEX_API_SECRET=your_api_secret
export WEEX_PASSPHRASE=your_passphrase
export WEEX_BASE_URL=https://api-contract.weex.com  # Optional
```

### Getting API Keys

1. Log in to your WEEX account at [weex.com](https://www.weex.com)
2. Navigate to **API Management** in account settings
3. Create a new API key with required permissions:
   - **Read** - View account info, positions, order history
   - **Trade** - Place and cancel orders
4. Save your **API Key**, **API Secret**, and **Passphrase** securely

## Usage

### Python CLI Client

```bash
# Market Data (no authentication required)
python scripts/weex_client.py time                    # Server time
python scripts/weex_client.py ticker cmt_btcusdt      # Get BTC price
python scripts/weex_client.py depth cmt_btcusdt       # Order book
python scripts/weex_client.py funding cmt_btcusdt     # Funding rate

# Account Info (authentication required)
python scripts/weex_client.py assets                  # Account balances
python scripts/weex_client.py positions               # All positions
python scripts/weex_client.py orders                  # Open orders
python scripts/weex_client.py settings                # Leverage settings

# Trading
python scripts/weex_client.py buy cmt_btcusdt 10              # Market buy 10 contracts
python scripts/weex_client.py buy cmt_btcusdt 10 95000        # Limit buy at $95,000
python scripts/weex_client.py sell cmt_btcusdt 10             # Market short 10 contracts
python scripts/weex_client.py close_long cmt_btcusdt 10       # Close long position
python scripts/weex_client.py close_short cmt_btcusdt 10      # Close short position

# Order Management
python scripts/weex_client.py cancel 1234567890       # Cancel order by ID
python scripts/weex_client.py cancel_all              # Cancel all orders
python scripts/weex_client.py close_all               # Close all positions

# Account Settings
python scripts/weex_client.py leverage cmt_btcusdt 20 # Set 20x leverage
```

### With AI Agents

Once loaded as a skill, any compatible AI agent can help you trade on WEEX:

```
You: What's the current BTC price on WEEX?
Agent: [Fetches ticker data and displays price]

You: Open a long position on BTC with 10 contracts
Agent: [Confirms order details and executes after your approval]

You: Show my current positions
Agent: [Displays all open positions with PnL]

You: Set a stop-loss at $90,000 for my BTC position
Agent: [Creates trigger order for risk management]
```

The skill provides curl commands that any AI agent with shell access can execute.

## API Reference

### Order Types

| Type | Description |
|------|-------------|
| `1` | Open Long (buy to open) |
| `2` | Open Short (sell to open) |
| `3` | Close Long (sell to close) |
| `4` | Close Short (buy to close) |

### Execution Types

| Type | Description |
|------|-------------|
| `0` | Normal order |
| `1` | Post-only (maker only) |
| `2` | FOK (fill or kill) |
| `3` | IOC (immediate or cancel) |

### Margin Modes

| Mode | Description |
|------|-------------|
| `1` | Cross margin |
| `3` | Isolated margin |

### Popular Trading Pairs

| Symbol | Description |
|--------|-------------|
| `cmt_btcusdt` | Bitcoin / USDT |
| `cmt_ethusdt` | Ethereum / USDT |
| `cmt_solusdt` | Solana / USDT |
| `cmt_xrpusdt` | XRP / USDT |
| `cmt_dogeusdt` | Dogecoin / USDT |

## Rate Limits

| Category | IP Limit | UID Limit |
|----------|----------|-----------|
| Market Data | 20 req/sec | N/A |
| Account Info | 10 req/sec | 10 req/sec |
| Order Operations | 10 req/sec | 10 req/sec |

## Error Codes

| Code | Description | Solution |
|------|-------------|----------|
| `40001` | Invalid parameter | Check parameter format |
| `40101` | Authentication failed | Verify credentials and timestamp |
| `40301` | IP not whitelisted | Add IP to API whitelist |
| `42901` | Rate limit exceeded | Reduce request frequency |

## Safety Notes

- **Always verify** order details before confirming trades
- **Check balance** before placing orders
- **Understand leverage risks** - higher leverage = higher risk
- **Use stop-loss orders** to manage risk
- **Start with small positions** when testing

## Project Structure

```
weex-trading/
├── SKILL.md                 # Open AI Agent skill definition (37 API endpoints)
├── README.md                # This file
├── scripts/
│   └── weex_client.py       # Python CLI client
└── references/
    └── api_reference.md     # API endpoint quick reference
```

## Skill Coverage

The SKILL.md provides complete coverage of the WEEX Futures API:

| Category | Endpoints | Description |
|----------|-----------|-------------|
| Market Data | 13 | Tickers, order book, candles, funding rates |
| Account | 8 | Balances, settings, leverage, margin |
| Position | 3 | View and manage positions |
| Order | 9 | Place, cancel, query orders |
| Trigger Order | 4 | Stop-loss, take-profit triggers |
| TP/SL | 2 | Position-level TP/SL orders |
| AI Integration | 1 | Log AI trading decisions |
| **Total** | **38** | **100% API coverage** |

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit changes (`git commit -m 'Add new feature'`)
4. Push to branch (`git push origin feature/new-feature`)
5. Open a Pull Request

## License

MIT License - see [LICENSE](LICENSE) for details.

## What is an Open Agent Skill?

An **Open Agent Skill** is a markdown-based skill definition that can be used by any AI agent with code execution capabilities. Unlike proprietary plugin formats, open agent skills:

- 📖 **Human-readable** - Written in Markdown with embedded code blocks
- 🔌 **Universal** - Work with any AI agent (Claude, GPT, Gemini, LLaMA, etc.)
- 🛠️ **Self-contained** - Include all necessary code snippets and documentation
- 🔒 **Transparent** - Users can inspect exactly what commands will be executed
- 🤝 **Shareable** - Easy to distribute, fork, and contribute to

## Links

- [WEEX Exchange](https://www.weex.com)
- [WEEX API Documentation](https://www.weex.com/help)
- [Releases](https://github.com/bowen31337/weex-futures-trading-skill/releases)
- [Open Agent Skills Community](https://github.com/topics/open-agent-skills)

### references/api_reference.md

# WEEX Futures API Quick Reference

## Base URL
`https://api-contract.weex.com`

## Authentication Headers
| Header | Description |
|--------|-------------|
| ACCESS-KEY | Your API Key |
| ACCESS-SIGN | Base64(HMAC-SHA256(secret, timestamp+method+path+body)) |
| ACCESS-PASSPHRASE | Your passphrase |
| ACCESS-TIMESTAMP | Unix millisecond timestamp |

## Market Data Endpoints (No Auth)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /capi/v2/market/time | Server time |
| GET | /capi/v2/market/contracts | All contracts info |
| GET | /capi/v2/market/ticker?symbol={symbol} | Single ticker |
| GET | /capi/v2/market/tickers | All tickers |
| GET | /capi/v2/market/depth?symbol={symbol}&limit={15\|200} | Order book |
| GET | /capi/v2/market/trades?symbol={symbol}&limit={n} | Recent trades |
| GET | /capi/v2/market/candles?symbol={symbol}&granularity={1m\|5m\|15m\|30m\|1h\|4h\|12h\|1d\|1w} | Candlesticks |
| GET | /capi/v2/market/index?symbol={symbol} | Index price |
| GET | /capi/v2/market/open_interest?symbol={symbol} | Open interest |
| GET | /capi/v2/market/currentFundRate?symbol={symbol} | Current funding rate |
| GET | /capi/v2/market/getHistoryFundRate?symbol={symbol}&limit={n} | Historical funding rates |
| GET | /capi/v2/market/funding_time?symbol={symbol} | Next funding time |

## Account Endpoints (Auth Required)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /capi/v2/account/getAccounts | Account list with settings |
| GET | /capi/v2/account/getAccount?coin={coin} | Single account by coin |
| GET | /capi/v2/account/assets | Account assets |
| GET | /capi/v2/account/settings?symbol={symbol} | User settings |
| POST | /capi/v2/account/leverage | Change leverage |
| POST | /capi/v2/account/adjustMargin | Adjust position margin |
| POST | /capi/v2/account/modifyAutoAppendMargin | Auto margin top-up |
| POST | /capi/v2/account/bills | Account bill history |

## Position Endpoints (Auth Required)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /capi/v2/account/position/allPosition | All positions |
| GET | /capi/v2/account/position/singlePosition?symbol={symbol} | Single position |
| POST | /capi/v2/account/position/changeHoldModel | Change margin mode |

## Order Endpoints (Auth Required)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /capi/v2/order/placeOrder | Place order |
| POST | /capi/v2/order/cancel_order | Cancel order |
| POST | /capi/v2/order/cancelAllOrders | Cancel all orders |
| POST | /capi/v2/order/closePositions | Close all positions |
| GET | /capi/v2/order/current | Current open orders |
| GET | /capi/v2/order/detail?orderId={id} | Order details |
| GET | /capi/v2/order/history | Order history |
| GET | /capi/v2/order/fills | Trade fills |

## Trigger Order Endpoints (Auth Required)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /capi/v2/order/plan_order | Place trigger order |
| POST | /capi/v2/order/cancel_plan | Cancel trigger order |
| GET | /capi/v2/order/currentPlan | Current trigger orders |
| GET | /capi/v2/order/historyPlan | Trigger order history |

## TP/SL Order Endpoints (Auth Required)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /capi/v2/order/placeTpSlOrder | Place TP/SL order |
| POST | /capi/v2/order/modifyTpSlOrder | Modify TP/SL order |

## AI Integration (Auth Required)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /capi/v2/order/uploadAiLog | Upload AI trading log |

## Order Parameters

### type (Order Direction)
- `1` - Open Long (buy to open long position)
- `2` - Open Short (sell to open short position)
- `3` - Close Long (sell to close long position)
- `4` - Close Short (buy to close short position)

### order_type (Execution Type)
- `0` - Normal order
- `1` - Post-only (maker only, rejected if would take)
- `2` - FOK (fill or kill - all or nothing)
- `3` - IOC (immediate or cancel - partial fill ok)

### match_price (Price Type)
- `0` - Limit order (uses price parameter)
- `1` - Market order (ignores price)

### marginMode
- `1` - Cross margin
- `3` - Isolated margin

## Response Format

All responses follow this format:
```json
{
  "code": "00000",
  "msg": "success",
  "requestTime": 1716710918113,
  "data": { ... }
}
```

## Error Codes

| Code | Description |
|------|-------------|
| 00000 | Success |
| 40001 | Invalid parameter |
| 40101 | Authentication failed |
| 40301 | Access denied / IP not whitelisted |
| 42901 | Rate limit exceeded |
| 50001 | Internal server error |

## WebSocket Endpoints

| Endpoint | Description |
|----------|-------------|
| wss://ws-contract.weex.com/v2/ws/public | Public market data |
| wss://ws-contract.weex.com/v2/ws/private | Private account data |

### Public Channels
- `ticker.{symbol}` - Real-time ticker
- `depth.{symbol}.{levels}` - Order book (5, 15, 50, 200 levels)
- `trades.{symbol}` - Real-time trades
- `kline.LAST_PRICE.{symbol}.{interval}` - Candlesticks


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bowen31337",
  "slug": "weex-trading-skills",
  "displayName": "Weex",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1769905084882,
    "commit": "https://github.com/clawdbot/skills/commit/a55ff94cfd9addf7fc32f9aadfc297dbea3c297c"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769864554840,
      "commit": "https://github.com/clawdbot/skills/commit/782e5bd5365a35fd4816552bef28652426b0c896"
    }
  ]
}
```

### scripts/weex_client.py

```python
#!/usr/bin/env python3
"""
WEEX Futures API Client

Usage:
    python weex_client.py <command> [options]

Commands:
    time            Get server time
    ticker SYMBOL   Get ticker price
    depth SYMBOL    Get order book
    assets          Get account assets
    positions       Get all positions
    orders          Get open orders
    order ORDER_ID  Get order details

    buy SYMBOL SIZE [PRICE]     Open long position
    sell SYMBOL SIZE [PRICE]    Open short position
    close_long SYMBOL SIZE      Close long position
    close_short SYMBOL SIZE     Close short position
    cancel ORDER_ID             Cancel order
    close_all                   Close all positions

    leverage SYMBOL LEVERAGE    Set leverage (1-125)

Examples:
    python weex_client.py ticker cmt_btcusdt
    python weex_client.py assets
    python weex_client.py buy cmt_btcusdt 10
    python weex_client.py buy cmt_btcusdt 10 95000
    python weex_client.py leverage cmt_btcusdt 20
"""

import hashlib
import hmac
import base64
import time
import json
import os
import sys
from urllib.parse import urlencode

try:
    import requests
except ImportError:
    print("Error: requests library required. Install with: pip install requests")
    sys.exit(1)


class WeexClient:
    def __init__(self):
        self.api_key = os.environ.get("WEEX_API_KEY", "")
        self.api_secret = os.environ.get("WEEX_API_SECRET", "")
        self.passphrase = os.environ.get("WEEX_PASSPHRASE", "")
        self.base_url = os.environ.get("WEEX_BASE_URL", "https://api-contract.weex.com")

        if not all([self.api_key, self.api_secret, self.passphrase]):
            print("Warning: WEEX_API_KEY, WEEX_API_SECRET, and WEEX_PASSPHRASE required for authenticated endpoints")

    def _generate_signature(self, timestamp: str, method: str, path: str, body: str = "") -> str:
        message = f"{timestamp}{method}{path}{body}"
        signature = hmac.new(
            self.api_secret.encode(),
            message.encode(),
            hashlib.sha256
        ).digest()
        return base64.b64encode(signature).decode()

    def _get_headers(self, method: str, path: str, body: str = "") -> dict:
        timestamp = str(int(time.time() * 1000))
        signature = self._generate_signature(timestamp, method, path, body)
        return {
            "ACCESS-KEY": self.api_key,
            "ACCESS-SIGN": signature,
            "ACCESS-PASSPHRASE": self.passphrase,
            "ACCESS-TIMESTAMP": timestamp,
            "Content-Type": "application/json"
        }

    def _request(self, method: str, path: str, params: dict | None = None, body: dict | None = None, auth: bool = True) -> dict:
        url = f"{self.base_url}{path}"

        if params:
            url += "?" + urlencode(params)
            path += "?" + urlencode(params)

        body_str = json.dumps(body) if body else ""
        headers = self._get_headers(method, path, body_str) if auth else {"Content-Type": "application/json"}

        if method == "GET":
            response = requests.get(url, headers=headers)
        else:
            response = requests.post(url, headers=headers, data=body_str)

        return response.json()

    # Market Data (No Auth)
    def get_time(self) -> dict:
        return self._request("GET", "/capi/v2/market/time", auth=False)

    def get_ticker(self, symbol: str) -> dict:
        return self._request("GET", "/capi/v2/market/ticker", {"symbol": symbol}, auth=False)

    def get_depth(self, symbol: str, limit: int = 15) -> dict:
        return self._request("GET", "/capi/v2/market/depth", {"symbol": symbol, "limit": limit}, auth=False)

    def get_funding_rate(self, symbol: str | None = None) -> dict:
        params = {"symbol": symbol} if symbol else {}
        return self._request("GET", "/capi/v2/market/currentFundRate", params, auth=False)

    # Account (Auth Required)
    def get_assets(self) -> dict:
        return self._request("GET", "/capi/v2/account/assets")

    def get_positions(self) -> dict:
        return self._request("GET", "/capi/v2/account/position/allPosition")

    def get_settings(self, symbol: str | None = None) -> dict:
        params = {"symbol": symbol} if symbol else {}
        return self._request("GET", "/capi/v2/account/settings", params)

    def set_leverage(self, symbol: str, leverage: int, margin_mode: int = 1) -> dict:
        body = {
            "symbol": symbol,
            "marginMode": margin_mode,
            "longLeverage": str(leverage),
            "shortLeverage": str(leverage)
        }
        return self._request("POST", "/capi/v2/account/leverage", body=body)

    # Orders
    def get_open_orders(self, symbol: str | None = None) -> dict:
        params = {"symbol": symbol} if symbol else {}
        return self._request("GET", "/capi/v2/order/current", params)

    def get_order(self, order_id: str) -> dict:
        return self._request("GET", "/capi/v2/order/detail", {"orderId": order_id})

    def place_order(self, symbol: str, size: str, order_type: str, price: str = "0",
                    execution_type: str = "0", match_price: str = "1", margin_mode: int = 1) -> dict:
        """
        order_type: 1=Open Long, 2=Open Short, 3=Close Long, 4=Close Short
        execution_type: 0=Normal, 1=Post-only, 2=FOK, 3=IOC
        match_price: 0=Limit, 1=Market
        """
        client_oid = f"order_{int(time.time() * 1000)}"
        body = {
            "symbol": symbol,
            "client_oid": client_oid,
            "size": str(size),
            "type": order_type,
            "order_type": execution_type,
            "match_price": match_price,
            "price": str(price),
            "marginMode": margin_mode
        }
        return self._request("POST", "/capi/v2/order/placeOrder", body=body)

    def cancel_order(self, order_id: str) -> dict:
        return self._request("POST", "/capi/v2/order/cancel_order", body={"orderId": order_id})

    def cancel_all_orders(self, symbol: str | None = None, cancel_type: str = "normal") -> dict:
        body: dict = {"cancelOrderType": cancel_type}
        if symbol:
            body["symbol"] = symbol
        return self._request("POST", "/capi/v2/order/cancelAllOrders", body=body)

    def close_all_positions(self, symbol: str | None = None) -> dict:
        body = {"symbol": symbol} if symbol else {}
        return self._request("POST", "/capi/v2/order/closePositions", body=body)

    # Convenience methods
    def buy(self, symbol: str, size: str, price: str | None = None) -> dict:
        if price:
            return self.place_order(symbol, size, "1", price, match_price="0")
        return self.place_order(symbol, size, "1")

    def sell(self, symbol: str, size: str, price: str | None = None) -> dict:
        if price:
            return self.place_order(symbol, size, "2", price, match_price="0")
        return self.place_order(symbol, size, "2")

    def close_long(self, symbol: str, size: str, price: str | None = None) -> dict:
        if price:
            return self.place_order(symbol, size, "3", price, match_price="0")
        return self.place_order(symbol, size, "3")

    def close_short(self, symbol: str, size: str, price: str | None = None) -> dict:
        if price:
            return self.place_order(symbol, size, "4", price, match_price="0")
        return self.place_order(symbol, size, "4")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    client = WeexClient()
    command = sys.argv[1].lower()

    try:
        if command == "time":
            result = client.get_time()
        elif command == "ticker":
            symbol = sys.argv[2] if len(sys.argv) > 2 else "cmt_btcusdt"
            result = client.get_ticker(symbol)
        elif command == "depth":
            symbol = sys.argv[2] if len(sys.argv) > 2 else "cmt_btcusdt"
            result = client.get_depth(symbol)
        elif command == "funding":
            symbol = sys.argv[2] if len(sys.argv) > 2 else None
            result = client.get_funding_rate(symbol)
        elif command == "assets":
            result = client.get_assets()
        elif command == "positions":
            result = client.get_positions()
        elif command == "orders":
            symbol = sys.argv[2] if len(sys.argv) > 2 else None
            result = client.get_open_orders(symbol)
        elif command == "order":
            order_id = sys.argv[2]
            result = client.get_order(order_id)
        elif command == "buy":
            symbol = sys.argv[2]
            size = sys.argv[3]
            price = sys.argv[4] if len(sys.argv) > 4 else None
            result = client.buy(symbol, size, price)
        elif command == "sell":
            symbol = sys.argv[2]
            size = sys.argv[3]
            price = sys.argv[4] if len(sys.argv) > 4 else None
            result = client.sell(symbol, size, price)
        elif command == "close_long":
            symbol = sys.argv[2]
            size = sys.argv[3]
            result = client.close_long(symbol, size)
        elif command == "close_short":
            symbol = sys.argv[2]
            size = sys.argv[3]
            result = client.close_short(symbol, size)
        elif command == "cancel":
            order_id = sys.argv[2]
            result = client.cancel_order(order_id)
        elif command == "cancel_all":
            symbol = sys.argv[2] if len(sys.argv) > 2 else None
            result = client.cancel_all_orders(symbol)
        elif command == "close_all":
            symbol = sys.argv[2] if len(sys.argv) > 2 else None
            result = client.close_all_positions(symbol)
        elif command == "leverage":
            symbol = sys.argv[2]
            leverage = int(sys.argv[3])
            result = client.set_leverage(symbol, leverage)
        elif command == "settings":
            symbol = sys.argv[2] if len(sys.argv) > 2 else None
            result = client.get_settings(symbol)
        else:
            print(f"Unknown command: {command}")
            print(__doc__)
            sys.exit(1)

        print(json.dumps(result, indent=2))

    except IndexError:
        print(f"Missing required arguments for command: {command}")
        print(__doc__)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

