---
name: kraken
description: "Interact with the Kraken cryptocurrency exchange. Use when: (1) checking crypto prices or market data, (2) viewing account balances or trade history, (3) placing or cancelling orders, (4) building DCA strategies or price alerts, (5) any mention of Kraken, crypto trading, or portfolio management. Requires the tentactl binary."
metadata:
  {
    "openclaw":
      {
        "emoji": "🐙",
        "requires": { "bins": ["tentactl"] },
        "install":
          [
            {
              "id": "cargo",
              "kind": "cargo",
              "package": "tentactl",
              "bins": ["tentactl"],
              "label": "Install tentactl (cargo)",
            },
          ],
      },
  }
---

# Kraken Exchange

CLI tool for the Kraken crypto exchange. Speaks MCP over stdio but use it directly via exec for simplicity.

## Setup

First run only — configure API keys from 1Password or manually:

```bash
# Option A: 1Password (recommended)
scripts/setup-keys.sh

# Option B: Manual .env file
echo "KRAKEN_API_KEY=your-key" > ~/.kraken-mcp.env
echo "KRAKEN_API_SECRET=your-secret" >> ~/.kraken-mcp.env
chmod 600 ~/.kraken-mcp.env
```

## Usage

All commands go through `scripts/kraken.sh` (loads .env, finds binary) or `python3 scripts/kraken.py` directly:

```bash
# Market data (no auth needed)
scripts/kraken.sh get_ticker '{"pair":"XBTUSD"}'
scripts/kraken.sh get_orderbook '{"pair":"ETHUSD","count":5}'
scripts/kraken.sh get_ohlc '{"pair":"SOLUSD","interval":60}'

# Account (needs API keys)
scripts/kraken.sh get_balance
scripts/kraken.sh get_trade_history
scripts/kraken.sh get_open_orders

# Trading (needs API keys) ⚠️ REAL MONEY
scripts/kraken.sh place_order '{"pair":"XBTUSD","direction":"buy","order_type":"market","volume":"0.001","validate":true}'
scripts/kraken.sh cancel_order '{"txid":"TXID-123"}'
```

If binary is already in PATH and env vars are set, use `python3 scripts/kraken.py` directly with the same arguments.

## Tools Reference

See `references/tools.md` for full parameter docs.

## Safety Rules

- **ALWAYS** use `validate: true` first when placing orders
- **ALWAYS** confirm with the user before placing real orders
- **NEVER** place orders without explicit user approval
- Market orders execute IMMEDIATELY — prefer limit orders when possible
- Display the validation result and ask for confirmation before removing `validate`

## Trading Pairs

Kraken uses its own pair format: `XBTUSD` (not BTCUSD), `XETHZUSD`, `SOLUSD`, etc. When unsure, try the pair — the API returns a clear error for invalid pairs.

## Automation Patterns

### DCA (Dollar Cost Average)
Set up via openclaw cron:
```
openclaw cron add --schedule "0 9 * * 1" --task "Buy $50 of BTC on Kraken using the kraken skill. Use validate first, then execute."
```

### Price Alerts
Check in heartbeat or cron, notify if threshold crossed. Store alert config in `memory/kraken-alerts.json`.

## [Additional Markdown]

### references/tools.md

# Kraken Tools Reference

## Market Data (no auth required)

### get_ticker
Get current price info for a trading pair.
- `pair` (required): Trading pair, e.g. `XBTUSD`, `ETHUSD`, `SOLUSD`
- Returns: ask/bid price, last trade, 24h volume, high/low, opening price

### get_orderbook
Get order book depth.
- `pair` (required): Trading pair
- `count` (optional): Max asks/bids per side (1-500, default 10)
- Returns: arrays of `{price, volume, timestamp}` for asks and bids

### get_ohlc
Get OHLC candlestick data.
- `pair` (required): Trading pair
- `interval` (optional): Minutes: 1, 5, 15, 30, 60, 240, 1440, 10080, 21600
- `since` (optional): UNIX timestamp to start from

## Account (requires API keys)

### get_balance
Get all non-zero account balances. No parameters.

### get_trade_history
Get executed trades.
- `offset` (optional): Pagination offset

### get_open_orders
List open orders. No parameters.

## Trading (requires API keys) ⚠️

### place_order
Place a buy or sell order. **REAL MONEY.**
- `pair` (required): Trading pair
- `direction` (required): `buy` or `sell`
- `order_type` (required): `market` or `limit`
- `volume` (required): Amount in base currency (e.g. `0.01` for BTC)
- `price` (optional): Required for limit orders
- `validate` (optional): `true` for dry run — **always use this first**

### cancel_order
Cancel an open order.
- `txid` (required): Transaction ID from place_order


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "askbeka",
  "slug": "tentactl",
  "displayName": "Kraken Exchange",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1772020715666,
    "commit": "https://github.com/openclaw/skills/commit/2b46e9fd851846fc17d2df34675fbac5a08ffa94"
  },
  "history": []
}
```

### scripts/kraken.py

```python
#!/usr/bin/env python3
"""Wrapper for tentactl. Pass tool name and JSON args as argv."""

import subprocess, json, sys, os, time, select

tool = sys.argv[1]
args = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
binary = os.environ.get("KRAKEN_MCP_BINARY") or "tentactl"

init = json.dumps({"jsonrpc":"2.0","id":0,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"openclaw","version":"0.1"}}})
notif = json.dumps({"jsonrpc":"2.0","method":"notifications/initialized"})
call = json.dumps({"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":tool,"arguments":args}})

proc = subprocess.Popen([binary], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
proc.stdin.write(init + "\n" + notif + "\n" + call + "\n")
proc.stdin.flush()

deadline = time.time() + 10
while time.time() < deadline:
    ready, _, _ = select.select([proc.stdout], [], [], 1.0)
    if ready:
        line = proc.stdout.readline()
        if not line:
            break
        try:
            r = json.loads(line.strip())
            if r.get("id") == 1:
                if "error" in r:
                    print("Error:", r["error"].get("message", str(r["error"])))
                    proc.terminate()
                    sys.exit(1)
                content = r.get("result", {}).get("content", [])
                is_error = r.get("result", {}).get("isError", False)
                for c in content:
                    print(c.get("text", ""))
                proc.terminate()
                sys.exit(1 if is_error else 0)
        except json.JSONDecodeError:
            continue

proc.terminate()
print("Error: no response from server")
sys.exit(1)
```

### scripts/kraken.sh

```shell
#!/usr/bin/env bash
# Convenience wrapper. Loads .env and delegates to kraken.py.
# Usage: kraken.sh <tool_name> [json_arguments]

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Load env vars
ENV_FILE="${KRAKEN_ENV_FILE:-$HOME/.kraken-mcp.env}"
[[ -f "$ENV_FILE" ]] && { set -a; source "$ENV_FILE"; set +a; }

# Find binary
export KRAKEN_MCP_BINARY="${KRAKEN_MCP_BINARY:-$(command -v tentactl 2>/dev/null || echo "")}"
[[ -z "$KRAKEN_MCP_BINARY" ]] && { echo "Error: tentactl not found. Install: cargo install tentactl" >&2; exit 1; }

exec python3 "$SCRIPT_DIR/kraken.py" "$@"
```

### scripts/setup-keys.sh

```shell
#!/usr/bin/env bash
# Setup Kraken API keys from 1Password or manual input.
# Stores them in ~/.kraken-mcp.env (chmod 600).

set -euo pipefail

ENV_FILE="$HOME/.kraken-mcp.env"

echo "🐙 Kraken API Key Setup"
echo ""

# Try 1Password first
if command -v op &>/dev/null; then
    echo "1Password CLI detected. Searching for Kraken entries..."
    
    ITEMS=$(OP_BIOMETRIC_UNLOCK_ENABLED=true op item list --format json 2>/dev/null | \
        python3 -c "
import sys, json
items = json.load(sys.stdin)
matches = [{'id': i['id'], 'title': i['title'], 'vault': i.get('vault',{}).get('name','?')} 
           for i in items if 'kraken' in i.get('title','').lower()]
for m in matches:
    print(f\"{m['id']}|{m['title']}|{m['vault']}\")
" 2>/dev/null || true)

    if [[ -n "$ITEMS" ]]; then
        echo ""
        echo "Found Kraken items in 1Password:"
        INDEX=1
        while IFS='|' read -r id title vault; do
            echo "  $INDEX) $title ($vault)"
            INDEX=$((INDEX + 1))
        done <<< "$ITEMS"
        echo ""
        read -p "Select item number (or 's' to skip to manual): " CHOICE

        if [[ "$CHOICE" != "s" ]]; then
            ITEM_ID=$(echo "$ITEMS" | sed -n "${CHOICE}p" | cut -d'|' -f1)
            
            if [[ -n "$ITEM_ID" ]]; then
                echo "Fetching keys from 1Password..."
                
                # Try common field names
                API_KEY=$(OP_BIOMETRIC_UNLOCK_ENABLED=true op item get "$ITEM_ID" --fields label=API-key --reveal 2>/dev/null || \
                          OP_BIOMETRIC_UNLOCK_ENABLED=true op item get "$ITEM_ID" --fields label=api-key --reveal 2>/dev/null || \
                          OP_BIOMETRIC_UNLOCK_ENABLED=true op item get "$ITEM_ID" --fields label=api_key --reveal 2>/dev/null || \
                          echo "")
                
                API_SECRET=$(OP_BIOMETRIC_UNLOCK_ENABLED=true op item get "$ITEM_ID" --fields "label=Private key" --reveal 2>/dev/null || \
                             OP_BIOMETRIC_UNLOCK_ENABLED=true op item get "$ITEM_ID" --fields label=api-secret --reveal 2>/dev/null || \
                             OP_BIOMETRIC_UNLOCK_ENABLED=true op item get "$ITEM_ID" --fields label=api_secret --reveal 2>/dev/null || \
                             echo "")

                if [[ -n "$API_KEY" && -n "$API_SECRET" ]]; then
                    echo "KRAKEN_API_KEY=$API_KEY" > "$ENV_FILE"
                    echo "KRAKEN_API_SECRET=$API_SECRET" >> "$ENV_FILE"
                    chmod 600 "$ENV_FILE"
                    echo "✅ Keys saved to $ENV_FILE"
                    exit 0
                else
                    echo "⚠️  Could not find API key/secret fields. Falling back to manual."
                fi
            fi
        fi
    else
        echo "No Kraken items found in 1Password."
    fi
fi

# Manual entry
echo ""
echo "Enter your Kraken API credentials:"
echo "(Get them from https://www.kraken.com/u/security/api)"
echo ""
read -p "API Key: " API_KEY
read -sp "API Secret: " API_SECRET
echo ""

if [[ -z "$API_KEY" || -z "$API_SECRET" ]]; then
    echo "❌ Both fields are required."
    exit 1
fi

echo "KRAKEN_API_KEY=$API_KEY" > "$ENV_FILE"
echo "KRAKEN_API_SECRET=$API_SECRET" >> "$ENV_FILE"
chmod 600 "$ENV_FILE"
echo "✅ Keys saved to $ENV_FILE"
```

