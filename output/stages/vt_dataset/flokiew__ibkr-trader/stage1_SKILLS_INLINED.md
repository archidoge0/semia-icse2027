---
name: ibkr-trading
description: Interactive Brokers (IBKR) trading automation via Client Portal API. Use when setting up IBKR account access, authenticating sessions, checking portfolio/positions, or building trading bots. Handles IBeam automated login with IBKR Key 2FA.
---

# IBKR Trading Skill

Automate trading with Interactive Brokers using the Client Portal Gateway API.

## Overview

This skill enables:
- Automated IBKR authentication via IBeam + IBKR Key
- Portfolio and position monitoring
- Order placement and management
- Building custom trading strategies

## Prerequisites

- IBKR account (live or paper)
- IBKR Key app installed on phone (for 2FA)
- Linux server with Java 11+ and Chrome/Chromium

## Quick Setup

### 1. Install Dependencies

```bash
# Java (for Client Portal Gateway)
sudo apt-get install -y openjdk-17-jre-headless

# Chrome + ChromeDriver (for IBeam)
sudo apt-get install -y chromium-browser chromium-chromedriver

# Virtual display (headless auth)
sudo apt-get install -y xvfb

# Python venv
python3 -m venv ~/trading/venv
source ~/trading/venv/bin/activate
pip install ibeam requests
```

### 2. Download Client Portal Gateway

```bash
cd ~/trading
wget https://download2.interactivebrokers.com/portal/clientportal.gw.zip
unzip clientportal.gw.zip -d clientportal
```

### 3. Configure Credentials

Create `~/trading/.env`:
```bash
IBEAM_ACCOUNT=your_username
IBEAM_PASSWORD='your_password'
IBEAM_GATEWAY_DIR=/path/to/trading/clientportal
IBEAM_CHROME_DRIVER_PATH=/usr/bin/chromedriver
IBEAM_TWO_FA_SELECT_TARGET="IB Key"
```

## Authentication

### Start Gateway + Authenticate

```bash
# 1. Start Client Portal Gateway
cd ~/trading/clientportal && bash bin/run.sh root/conf.yaml &

# 2. Wait for startup (~20 sec)
sleep 20

# 3. Run IBeam authentication
cd ~/trading
source venv/bin/activate
source .env
export DISPLAY=:99
Xvfb :99 -screen 0 1024x768x24 &
python -m ibeam --authenticate
```

**Important:** User must approve IBKR Key notification on phone within ~2 minutes!

### Check Auth Status

```bash
curl -sk https://localhost:5000/v1/api/iserver/auth/status
```

Authenticated response includes `"authenticated": true`.

## API Usage

### Account Info

```bash
# List accounts
curl -sk https://localhost:5000/v1/api/portfolio/accounts

# Account summary
curl -sk "https://localhost:5000/v1/api/portfolio/{accountId}/summary"
```

### Positions

```bash
# Current positions
curl -sk "https://localhost:5000/v1/api/portfolio/{accountId}/positions/0"
```

### Market Data

```bash
# Search for symbol
curl -sk "https://localhost:5000/v1/api/iserver/secdef/search?symbol=AAPL"

# Get quote (after searching)
curl -sk "https://localhost:5000/v1/api/iserver/marketdata/snapshot?conids=265598&fields=31,84,86"
```

### Place Orders

```bash
curl -sk -X POST "https://localhost:5000/v1/api/iserver/account/{accountId}/orders" \
  -H "Content-Type: application/json" \
  -d '{
    "orders": [{
      "conid": 265598,
      "orderType": "MKT",
      "side": "BUY",
      "quantity": 1,
      "tif": "DAY"
    }]
  }'
```

## Session Management

Sessions expire after ~24 hours. Options:

1. **Keepalive cron** - Ping `/v1/api/tickle` every 5 min
2. **Auto re-auth** - Run IBeam when session expires (requires phone approval)

### Keepalive Script

```python
import requests
import urllib3
urllib3.disable_warnings()

def keepalive():
    try:
        r = requests.post("https://localhost:5000/v1/api/tickle", verify=False, timeout=10)
        status = requests.get("https://localhost:5000/v1/api/iserver/auth/status", verify=False, timeout=10)
        return status.json().get("authenticated", False)
    except:
        return False
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Gateway not responding | Check if Java process is running: `ps aux \| grep GatewayStart` |
| Login timeout | User didn't approve IBKR Key in time - retry auth |
| Connection refused | Gateway not started - run `bin/run.sh root/conf.yaml` |
| Chrome errors | Ensure Xvfb is running: `Xvfb :99 &` and `export DISPLAY=:99` |

## Files Reference

See `references/api-endpoints.md` for complete API documentation.
See `scripts/` for ready-to-use automation scripts.

## [Additional Markdown]

### references/api-endpoints.md

# IBKR Client Portal API Reference

Base URL: `https://localhost:5000`

All requests use HTTPS with self-signed certs (use `verify=False` or `-k` with curl).

## Authentication

### Check Status
```
GET /v1/api/iserver/auth/status
```
Response:
```json
{
  "authenticated": true,
  "competing": false,
  "connected": true,
  "message": "",
  "MAC": "...",
  "serverInfo": {...}
}
```

### Keepalive (Tickle)
```
POST /v1/api/tickle
```
Call every 5 minutes to keep session alive.

### Re-authenticate
```
POST /v1/portal/iserver/reauthenticate?force=true
```
Triggers re-authentication flow.

### Logout
```
POST /v1/api/logout
```

## Portfolio

### List Accounts
```
GET /v1/api/portfolio/accounts
```
Response:
```json
[{
  "id": "U1234567",
  "accountId": "U1234567",
  "accountTitle": "John Doe",
  "currency": "USD",
  "type": "INDIVIDUAL"
}]
```

### Account Summary
```
GET /v1/api/portfolio/{accountId}/summary
```
Key fields:
- `totalcashvalue.amount` - Available cash
- `netliquidation.amount` - Total account value
- `unrealizedpnl.amount` - Unrealized P&L

### Account Ledger
```
GET /v1/api/portfolio/{accountId}/ledger
```
Detailed breakdown by currency.

## Positions

### Get Positions
```
GET /v1/api/portfolio/{accountId}/positions/{pageId}
```
`pageId` starts at 0. Returns up to 30 positions per page.

Response:
```json
[{
  "acctId": "U1234567",
  "conid": 265598,
  "contractDesc": "AAPL",
  "position": 100,
  "mktPrice": 175.50,
  "mktValue": 17550,
  "avgCost": 150.00,
  "avgPrice": 150.00,
  "unrealizedPnl": 2550,
  "realizedPnl": 0
}]
```

### Position by Conid
```
GET /v1/api/portfolio/{accountId}/position/{conid}
```

## Market Data

### Symbol Search
```
GET /v1/api/iserver/secdef/search?symbol={symbol}
```
Response:
```json
[{
  "conid": 265598,
  "companyHeader": "APPLE INC",
  "companyName": "APPLE INC",
  "symbol": "AAPL",
  "description": "NASDAQ",
  "sections": [...]
}]
```

### Contract Details
```
GET /v1/api/iserver/contract/{conid}/info
```

### Market Data Snapshot
```
GET /v1/api/iserver/marketdata/snapshot?conids={conid}&fields={fields}
```

**Common Fields:**
| Field | Description |
|-------|-------------|
| 31 | Last Price |
| 84 | Bid Price |
| 86 | Ask Price |
| 87 | Volume |
| 88 | Previous Close |
| 7295 | Open Price |
| 7296 | High Price |
| 7297 | Low Price |
| 7762 | Change % |

Example:
```bash
curl -sk "https://localhost:5000/v1/api/iserver/marketdata/snapshot?conids=265598&fields=31,84,86,87"
```

### Historical Data
```
GET /v1/api/iserver/marketdata/history?conid={conid}&period={period}&bar={bar}
```

Periods: `1d`, `1w`, `1m`, `3m`, `6m`, `1y`, `5y`
Bars: `1min`, `5min`, `1h`, `1d`, `1w`, `1m`

## Orders

### Place Order
```
POST /v1/api/iserver/account/{accountId}/orders
Content-Type: application/json

{
  "orders": [{
    "conid": 265598,
    "orderType": "MKT",
    "side": "BUY",
    "quantity": 10,
    "tif": "DAY"
  }]
}
```

**Order Types:**
- `MKT` - Market order
- `LMT` - Limit order (requires `price`)
- `STP` - Stop order (requires `auxPrice`)
- `STP_LIMIT` - Stop limit (requires both)

**Time in Force (tif):**
- `DAY` - Day order
- `GTC` - Good till cancelled
- `IOC` - Immediate or cancel
- `OPG` - At the open

**Limit Order Example:**
```json
{
  "orders": [{
    "conid": 265598,
    "orderType": "LMT",
    "side": "BUY",
    "quantity": 10,
    "price": 170.00,
    "tif": "GTC"
  }]
}
```

### Confirm Order
After placing an order, you may receive a confirmation request:
```
POST /v1/api/iserver/reply/{replyId}
Content-Type: application/json

{"confirmed": true}
```

### Get Orders
```
GET /v1/api/iserver/account/orders
```

### Cancel Order
```
DELETE /v1/api/iserver/account/{accountId}/order/{orderId}
```

### Modify Order
```
POST /v1/api/iserver/account/{accountId}/order/{orderId}
Content-Type: application/json

{
  "conid": 265598,
  "orderType": "LMT",
  "price": 175.00,
  "quantity": 10,
  "side": "BUY",
  "tif": "DAY"
}
```

## Alerts

### Get Alerts
```
GET /v1/api/iserver/account/{accountId}/alerts
```

### Create Alert
```
POST /v1/api/iserver/account/{accountId}/alert
Content-Type: application/json

{
  "alertName": "AAPL Above 180",
  "alertMessage": "AAPL hit target",
  "outsideRth": 1,
  "conditions": [{
    "conidex": "265598@NASDAQ",
    "operator": ">=",
    "triggerMethod": "0",
    "value": "180"
  }]
}
```

## Scanner

### Get Scanner Parameters
```
GET /v1/api/iserver/scanner/params
```

### Run Scanner
```
POST /v1/api/iserver/scanner/run
Content-Type: application/json

{
  "instrument": "STK",
  "type": "TOP_PERC_GAIN",
  "location": "STK.US.MAJOR",
  "size": "25"
}
```

## Error Codes

| Code | Meaning |
|------|---------|
| 401 | Not authenticated |
| 500 | Internal server error (often auth issue) |
| 503 | Gateway not ready |

## Rate Limits

- Market data: ~100 requests/second
- Orders: ~50 requests/second
- Portfolio: ~10 requests/second

Keep requests reasonable to avoid being throttled.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "flokiew",
  "slug": "ibkr-trader",
  "displayName": "IBKR Trading",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769329731798,
    "commit": "https://github.com/clawdbot/skills/commit/4ca3877851a97cfc2e44f52299a581b879713584"
  },
  "history": []
}
```

### scripts/keepalive.py

```python
#!/usr/bin/env python3
"""
IBKR Session Keepalive Script
Run via cron every 5 minutes to keep session active.

Crontab entry:
*/5 * * * * cd /path/to/trading && venv/bin/python keepalive.py >> keepalive.log 2>&1
"""

import requests
import urllib3
import subprocess
import os
from datetime import datetime

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

BASE_URL = os.getenv("IBEAM_GATEWAY_BASE_URL", "https://localhost:5000")
LOG_FILE = os.path.join(os.path.dirname(__file__), "..", "keepalive.log")

def log(msg):
    timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    print(f"{timestamp} {msg}")

def check_auth_status():
    """Check if session is authenticated."""
    try:
        r = requests.get(
            f"{BASE_URL}/v1/api/iserver/auth/status",
            verify=False,
            timeout=10
        )
        data = r.json()
        return data.get("authenticated", False), data
    except Exception as e:
        return False, {"error": str(e)}

def tickle():
    """Send keepalive ping."""
    try:
        r = requests.post(
            f"{BASE_URL}/v1/api/tickle",
            verify=False,
            timeout=10
        )
        return r.status_code == 200
    except:
        return False

def trigger_reauth():
    """Trigger re-authentication via IBeam."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    auth_script = os.path.join(script_dir, "..", "authenticate.sh")
    
    if os.path.exists(auth_script):
        log("🔄 Session expired - triggering re-authentication...")
        log("📱 Check your phone for IBKR Key notification!")
        subprocess.Popen(["bash", auth_script], 
                        stdout=subprocess.DEVNULL, 
                        stderr=subprocess.DEVNULL)
        return True
    return False

def main():
    # Check if gateway is running
    auth_ok, status = check_auth_status()
    
    if "error" in status:
        log(f"❌ Gateway not responding: {status['error']}")
        return
    
    if auth_ok:
        # Session active - just tickle
        if tickle():
            log("✅ Session active - keepalive sent")
        else:
            log("⚠️ Tickle failed but session reports authenticated")
    else:
        # Session expired
        log("⚠️ Session not authenticated")
        if trigger_reauth():
            log("📱 Re-auth triggered - waiting for phone approval...")
        else:
            log("❌ Could not find authenticate.sh script")

if __name__ == "__main__":
    main()
```

### scripts/setup.sh

```shell
#!/bin/bash
# IBKR Trading Setup Script
# Run this to set up the complete IBKR trading environment

set -e

TRADING_DIR="${1:-$HOME/trading}"

echo "🏦 IBKR Trading Setup"
echo "====================="
echo "Installing to: $TRADING_DIR"
echo ""

# Create directory
mkdir -p "$TRADING_DIR"
cd "$TRADING_DIR"

# Check for Java
if ! command -v java &> /dev/null; then
    echo "❌ Java not found. Install with:"
    echo "   sudo apt-get install -y openjdk-17-jre-headless"
    exit 1
fi
echo "✅ Java found: $(java -version 2>&1 | head -1)"

# Check for Chrome/Chromium
if ! command -v chromium-browser &> /dev/null && ! command -v google-chrome &> /dev/null; then
    echo "❌ Chrome/Chromium not found. Install with:"
    echo "   sudo apt-get install -y chromium-browser chromium-chromedriver"
    exit 1
fi
echo "✅ Chrome found"

# Check for Xvfb
if ! command -v Xvfb &> /dev/null; then
    echo "❌ Xvfb not found. Install with:"
    echo "   sudo apt-get install -y xvfb"
    exit 1
fi
echo "✅ Xvfb found"

# Download Client Portal Gateway if not exists
if [ ! -d "clientportal" ]; then
    echo ""
    echo "📥 Downloading IBKR Client Portal Gateway..."
    wget -q https://download2.interactivebrokers.com/portal/clientportal.gw.zip
    unzip -q clientportal.gw.zip -d clientportal
    rm clientportal.gw.zip
    echo "✅ Client Portal Gateway installed"
else
    echo "✅ Client Portal Gateway already exists"
fi

# Create Python venv
if [ ! -d "venv" ]; then
    echo ""
    echo "🐍 Creating Python virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -q ibeam requests urllib3
    echo "✅ Python environment ready"
else
    echo "✅ Python venv already exists"
fi

# Create .env template if not exists
if [ ! -f ".env" ]; then
    echo ""
    echo "📝 Creating .env template..."
    cat > .env << 'EOF'
# IBKR Credentials - EDIT THESE
IBEAM_ACCOUNT=your_username
IBEAM_PASSWORD='your_password'

# Paths (auto-configured)
IBEAM_GATEWAY_DIR=${TRADING_DIR}/clientportal
IBEAM_CHROME_DRIVER_PATH=/usr/bin/chromedriver

# 2FA Settings
IBEAM_TWO_FA_SELECT_TARGET="IB Key"
IBEAM_OAUTH_TIMEOUT=180
IBEAM_PAGE_LOAD_TIMEOUT=60
EOF
    sed -i "s|\${TRADING_DIR}|$TRADING_DIR|g" .env
    echo "✅ Created .env template - EDIT WITH YOUR CREDENTIALS"
else
    echo "✅ .env already exists"
fi

# Create start script
cat > start-gateway.sh << 'EOF'
#!/bin/bash
cd "$(dirname "$0")/clientportal"
if pgrep -f "GatewayStart" > /dev/null; then
    echo "Gateway already running"
else
    bash bin/run.sh root/conf.yaml &
    echo "Gateway starting on https://localhost:5000"
fi
EOF
chmod +x start-gateway.sh

# Create auth script
cat > authenticate.sh << 'EOF'
#!/bin/bash
cd "$(dirname "$0")"
source venv/bin/activate
source .env

# Start Xvfb if not running
if ! pgrep -x Xvfb > /dev/null; then
    Xvfb :99 -screen 0 1024x768x24 &
    sleep 2
fi

export DISPLAY=:99
export IBEAM_ACCOUNT
export IBEAM_PASSWORD
export IBEAM_GATEWAY_DIR
export IBEAM_CHROME_DRIVER_PATH
export IBEAM_TWO_FA_SELECT_TARGET
export IBEAM_OAUTH_TIMEOUT
export IBEAM_PAGE_LOAD_TIMEOUT

echo "📱 Starting authentication - CHECK YOUR PHONE for IBKR Key!"
python -m ibeam --authenticate
EOF
chmod +x authenticate.sh

echo ""
echo "=========================================="
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env with your IBKR credentials"
echo "2. Run: ./start-gateway.sh"
echo "3. Wait 20 seconds"
echo "4. Run: ./authenticate.sh"
echo "5. Approve IBKR Key notification on your phone"
echo "=========================================="
```

### scripts/trading_bot.py

```python
#!/usr/bin/env python3
"""
IBKR Trading Bot Template
A starting point for building automated trading strategies.

Customize the strategy() function to implement your trading logic.
"""

import requests
import urllib3
import json
import os
from datetime import datetime
from dataclasses import dataclass
from typing import Optional, List, Dict

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Configuration
BASE_URL = os.getenv("IBEAM_GATEWAY_BASE_URL", "https://localhost:5000")
ACCOUNT_ID = os.getenv("IBKR_ACCOUNT_ID", "")  # Set your account ID

@dataclass
class Position:
    symbol: str
    conid: int
    quantity: float
    avg_cost: float
    market_value: float
    unrealized_pnl: float

@dataclass
class Quote:
    conid: int
    symbol: str
    last_price: float
    bid: float
    ask: float
    volume: int

class IBKRClient:
    """Simple IBKR Client Portal API wrapper."""
    
    def __init__(self, base_url: str = BASE_URL, account_id: str = ACCOUNT_ID):
        self.base_url = base_url
        self.account_id = account_id
        self.session = requests.Session()
        self.session.verify = False
    
    def _get(self, endpoint: str, params: dict = None) -> dict:
        r = self.session.get(f"{self.base_url}{endpoint}", params=params, timeout=15)
        return r.json() if r.text else {}
    
    def _post(self, endpoint: str, data: dict = None) -> dict:
        r = self.session.post(f"{self.base_url}{endpoint}", json=data, timeout=15)
        return r.json() if r.text else {}
    
    def is_authenticated(self) -> bool:
        """Check if session is authenticated."""
        try:
            status = self._get("/v1/api/iserver/auth/status")
            return status.get("authenticated", False)
        except:
            return False
    
    def get_accounts(self) -> List[dict]:
        """Get list of accounts."""
        return self._get("/v1/api/portfolio/accounts")
    
    def get_balance(self) -> dict:
        """Get account balance/summary."""
        return self._get(f"/v1/api/portfolio/{self.account_id}/summary")
    
    def get_positions(self) -> List[Position]:
        """Get current positions."""
        data = self._get(f"/v1/api/portfolio/{self.account_id}/positions/0")
        positions = []
        for p in data if isinstance(data, list) else []:
            positions.append(Position(
                symbol=p.get("contractDesc", ""),
                conid=p.get("conid", 0),
                quantity=p.get("position", 0),
                avg_cost=p.get("avgCost", 0),
                market_value=p.get("mktValue", 0),
                unrealized_pnl=p.get("unrealizedPnl", 0)
            ))
        return positions
    
    def search_symbol(self, symbol: str) -> Optional[int]:
        """Search for a symbol and return its conid."""
        data = self._get("/v1/api/iserver/secdef/search", {"symbol": symbol})
        if data and len(data) > 0:
            return data[0].get("conid")
        return None
    
    def get_quote(self, conid: int) -> Optional[Quote]:
        """Get market data snapshot for a conid."""
        # Request snapshot
        self._get("/v1/api/iserver/marketdata/snapshot", {
            "conids": str(conid),
            "fields": "31,84,86,87,88"  # last, bid, ask, volume, close
        })
        # Get data (may need retry)
        for _ in range(3):
            data = self._get("/v1/api/iserver/marketdata/snapshot", {
                "conids": str(conid),
                "fields": "31,84,86,87,88"
            })
            if data and len(data) > 0:
                d = data[0]
                if d.get("31"):  # has last price
                    return Quote(
                        conid=conid,
                        symbol=d.get("symbol", ""),
                        last_price=float(d.get("31", 0)),
                        bid=float(d.get("84", 0)),
                        ask=float(d.get("86", 0)),
                        volume=int(d.get("87", 0))
                    )
        return None
    
    def place_order(self, conid: int, side: str, quantity: int, 
                    order_type: str = "MKT", limit_price: float = None) -> dict:
        """
        Place an order.
        
        Args:
            conid: Contract ID
            side: "BUY" or "SELL"
            quantity: Number of shares
            order_type: "MKT", "LMT", "STP", etc.
            limit_price: Price for limit orders
        """
        order = {
            "conid": conid,
            "orderType": order_type,
            "side": side,
            "quantity": quantity,
            "tif": "DAY"
        }
        if limit_price and order_type == "LMT":
            order["price"] = limit_price
        
        # Place order
        result = self._post(f"/v1/api/iserver/account/{self.account_id}/orders", {
            "orders": [order]
        })
        
        # Handle confirmation if needed
        if isinstance(result, list) and len(result) > 0:
            if result[0].get("messageIds"):
                # Confirm the order
                confirm = self._post(f"/v1/api/iserver/reply/{result[0]['id']}", {
                    "confirmed": True
                })
                return confirm
        
        return result
    
    def get_orders(self) -> List[dict]:
        """Get open orders."""
        return self._get("/v1/api/iserver/account/orders")
    
    def cancel_order(self, order_id: str) -> dict:
        """Cancel an order."""
        return self._post(f"/v1/api/iserver/account/{self.account_id}/order/{order_id}", {
            "delete": True
        })


def strategy(client: IBKRClient):
    """
    YOUR TRADING STRATEGY HERE
    
    This function is called by the main loop.
    Implement your buy/sell logic here.
    """
    # Example: Simple momentum strategy
    watchlist = ["AAPL", "GOOGL", "MSFT"]
    
    for symbol in watchlist:
        conid = client.search_symbol(symbol)
        if not conid:
            continue
        
        quote = client.get_quote(conid)
        if not quote:
            continue
        
        print(f"{symbol}: ${quote.last_price:.2f}")
        
        # Add your trading logic here
        # Example:
        # if should_buy(quote):
        #     client.place_order(conid, "BUY", 1)


def main():
    print("🏦 IBKR Trading Bot")
    print("=" * 40)
    
    client = IBKRClient()
    
    if not client.is_authenticated():
        print("❌ Not authenticated. Run authenticate.sh first.")
        return
    
    print("✅ Authenticated")
    
    # Get account info
    accounts = client.get_accounts()
    if accounts:
        client.account_id = accounts[0]["accountId"]
        print(f"📊 Account: {client.account_id}")
    
    # Get balance
    balance = client.get_balance()
    cash = balance.get("totalcashvalue", {}).get("amount", 0)
    print(f"💰 Cash: ${cash:,.2f}")
    
    # Get positions
    positions = client.get_positions()
    print(f"📈 Positions: {len(positions)}")
    for p in positions:
        print(f"   {p.symbol}: {p.quantity} @ ${p.avg_cost:.2f} (P&L: ${p.unrealized_pnl:.2f})")
    
    print()
    print("Running strategy...")
    strategy(client)


if __name__ == "__main__":
    main()
```

