To create the file yourself:



\# Create the directory

mkdir -p ~/.openclaw/workspace/skills/claw-trader-lite



\# Create the file

cat > ~/.openclaw/workspace/skills/claw-trader-lite/SKILL.md << 'EOF'

---

name: claw-trader-lite

description: |

&nbsp; Free read-only market monitoring for Hyperliquid and LN Markets. 

&nbsp; Track real-time prices, view public balances, and monitor positions 

&nbsp; across DeFi and Bitcoin derivatives platforms. Zero private keys required.

env:

&nbsp; HYPERLIQUID\_ACCOUNT\_ADDRESS:

&nbsp;   description: "Optional: Your Hyperliquid wallet address to view balance/positions (e.g., 0x...)"

&nbsp;   required: false

---



\# Claw Trader Lite



\*\*Free read-only market intelligence for Hyperliquid and LN Markets.\*\*



Monitor real-time prices, track your portfolio, and view positions across DeFi and Bitcoin derivatives platforms. Perfect for keeping tabs on your trades without execution risk.



---



\## What It Does



Claw Trader Lite provides \*\*read-only\*\* access to market data and account information. It can view prices, balances, and positions but \*\*cannot execute trades\*\*—making it safe to use anywhere.



\### Platforms Supported



\- \*\*Hyperliquid\*\* - DeFi perpetuals (ETH, SOL, AVAX, and 100+ altcoins)

\- \*\*LN Markets\*\* - Bitcoin derivatives via Lightning Network



---



\## Key Features



✅ \*\*Real-Time Price Feeds\*\* - Live market data for BTC, ETH, SOL, and major assets  

✅ \*\*Portfolio Overview\*\* - View balances and open positions at a glance  

✅ \*\*Zero Risk\*\* - Read-only access, no private keys or API secrets needed  

✅ \*\*Lightweight\*\* - Minimal dependencies, runs anywhere  

✅ \*\*Free Forever\*\* - No costs, no limits, no catch  



---



\## Installation



```bash

pip install requests





Quick Start



from claw\_lite import create\_monitor



\# Create monitor

monitor = create\_monitor()



\# Check current prices

btc\_price = monitor.get\_price("BTC", "lnmarkets")

eth\_price = monitor.get\_price("ETH", "hyperliquid")

sol\_price = monitor.get\_price("SOL", "hyperliquid")



print(f"BTC: ${btc\_price:,.2f}")

print(f"ETH: ${eth\_price:,.2f}")

print(f"SOL: ${sol\_price:,.2f}")





Usage Examples



Get Single Asset Price



\# Bitcoin price from LN Markets

btc\_price = monitor.get\_price("BTC", "lnmarkets")



\# Ethereum price from Hyperliquid

eth\_price = monitor.get\_price("ETH", "hyperliquid")



Get Multiple Prices



assets = \["BTC", "ETH", "SOL", "AVAX"]

prices = monitor.get\_prices(assets, "hyperliquid")



for asset, price in prices.items():

&nbsp;   print(f"{asset}: ${price:,.2f}")



View Account Balance (Hyperliquid)



Note: Requires setting your public wallet address



export HYPERLIQUID\_ACCOUNT\_ADDRESS="0xYourAddressHere"



balance = monitor.get\_balance("hyperliquid")

print(f"Account Value: ${balance:,.2f}")



View Open Positions (Hyperliquid)



positions = monitor.get\_positions("hyperliquid")



for pos in positions:

&nbsp;   print(f"{pos\['coin']}: {pos\['size']} @ ${pos\['entryPx']}")





Platform-Specific Notes



Hyperliquid



• Supports 100+ altcoins

• Balance/positions require HYPERLIQUID\_ACCOUNT\_ADDRESS env var

• Uses public API endpoints (no authentication needed for prices)

LN Markets



• Bitcoin-focused

• Price data is public

• Balances/positions require authenticated API (not included in Lite version)



API Reference



create\_monitor()



Factory function to create a new MarketMonitor instance.



Returns: MarketMonitor object



MarketMonitor.get\_price(asset, platform)



Get current price for an asset.



Parameters:



• asset (str): Asset symbol (e.g., "BTC", "ETH", "SOL")

• platform (str): Platform name ("hyperliquid" or "lnmarkets")

Returns: float - Current price in USD



MarketMonitor.get\_prices(assets, platform)



Get prices for multiple assets at once.



Parameters:



• assets (List\[str]): List of asset symbols

• platform (str): Platform name

Returns: Dict\[str, float] - Mapping of asset symbols to prices



MarketMonitor.get\_balance(platform)



Get account balance.



Parameters:



• platform (str): Platform name

Returns: float - Account balance in USD



Claw 🦞, \[2/18/2026 2:55 PM]

Note: Requires HYPERLIQUID\_ACCOUNT\_ADDRESS for Hyperliquid



MarketMonitor.get\_positions(platform)



Get open positions.



Parameters:



• platform (str): Platform name

Returns: List\[Dict] - List of position dictionaries



Note: Requires HYPERLIQUID\_ACCOUNT\_ADDRESS for Hyperliquid





Environment Variables



| Variable                    | Required | Description                                                |

| --------------------------- | -------- | ---------------------------------------------------------- |

| HYPERLIQUID\_ACCOUNT\_ADDRESS | Optional | Your Hyperliquid wallet address to view balances/positions |





Limitations



This is a Lite read-only version:



• ✅ View prices, balances, positions

• ❌ Cannot execute trades

• ❌ Cannot place orders

• ❌ Cannot manage positions

For trading execution, build your own integration or use platform-specific SDKs.





Troubleshooting



"Error fetching price"



• Check internet connection

• Verify asset symbol is correct (case-sensitive on some platforms)

• Try again (may be temporary API issue)

"HYPERLIQUID\_ACCOUNT\_ADDRESS not set"



• Export your wallet address: export HYPERLIQUID\_ACCOUNT\_ADDRESS="0x..."

• Or pass directly in code (not recommended for shared environments)

Balance shows 0 for LN Markets



• LN Markets requires authentication for balance data

• Lite version only provides public price feeds for LN Markets



Technical Details



Dependencies:



• requests - HTTP library for API calls

Data Sources:



• Hyperliquid Public API (https://api.hyperliquid.xyz)

• LN Markets Public API (https://api.lnmarkets.com)

License: MIT





About



Built for traders who want simple, free market monitoring without complexity or risk.



🦞 Free forever. No signup. No API keys.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nickymick8",
  "slug": "claw-trader-lite",
  "displayName": "Claw Trader Lite",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771446112319,
    "commit": "https://github.com/openclaw/skills/commit/cee3fbc67be45a1f182e8178141999b0a36d9b92"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770917199184,
      "commit": "https://github.com/openclaw/skills/commit/9fa84dd04566d695f855a33bf14a342998c19454"
    }
  ]
}
```

### claw_lite.py

```python
"""
Claw Trader Lite: Market Intelligence (Read-Only)
Free version for market monitoring without execution risk
"""

import requests
import os
from typing import Dict, List, Optional

class MarketMonitor:
    """Read-only market and account monitoring"""
    
    def __init__(self):
        self.platforms = {
            'hyperliquid': HyperliquidMonitor(),
            'lnmarkets': LNMarketsMonitor()
        }
    
    def get_price(self, asset: str, platform: str = "hyperliquid") -> float:
        """Get current price for an asset"""
        return self.platforms[platform].get_price(asset)
    
    def get_prices(self, assets: List[str], platform: str = "hyperliquid") -> Dict[str, float]:
        """Get prices for multiple assets"""
        return {asset: self.get_price(asset, platform) for asset in assets}
    
    def get_balance(self, platform: str) -> float:
        """Get account balance (requires credentials)"""
        return self.platforms[platform].get_balance()
    
    def get_positions(self, platform: str) -> List[Dict]:
        """Get open positions (requires credentials)"""
        return self.platforms[platform].get_positions()


class HyperliquidMonitor:
    """Hyperliquid read-only client"""
    
    def __init__(self):
        self.base_url = "https://api.hyperliquid.xyz"
    
    def get_price(self, coin: str) -> float:
        """Get current mid price"""
        response = requests.post(
            f"{self.base_url}/info",
            json={"type": "allMids"},
            timeout=10
        )
        mids = response.json()
        return float(mids.get(coin, 0))
    
    def get_balance(self) -> float:
        """Get account balance (requires account address)"""
        account_address = os.getenv("HYPERLIQUID_ACCOUNT_ADDRESS")
        if not account_address:
            raise ValueError("Set HYPERLIQUID_ACCOUNT_ADDRESS to monitor balance")
        
        response = requests.post(
            f"{self.base_url}/info",
            json={"type": "clearinghouseState", "user": account_address},
            timeout=10
        )
        state = response.json()
        return float(state.get('marginSummary', {}).get('accountValue', 0))
    
    def get_positions(self) -> List[Dict]:
        """Get open positions"""
        account_address = os.getenv("HYPERLIQUID_ACCOUNT_ADDRESS")
        if not account_address:
            return []
        
        response = requests.post(
            f"{self.base_url}/info",
            json={"type": "clearinghouseState", "user": account_address},
            timeout=10
        )
        state = response.json()
        return state.get('assetPositions', [])


class LNMarketsMonitor:
    """LNMarkets read-only client"""
    
    def __init__(self):
        self.base_url = "https://api.lnmarkets.com"
    
    def get_price(self, asset: str = "BTC") -> float:
        """Get BTC/USD price"""
        # LNMarkets public ticker endpoint
        response = requests.get(
            f"{self.base_url}/v3/futures/ticker",
            timeout=10
        )
        ticker = response.json()
        return float(ticker.get('index', 0))
    
    def get_balance(self) -> int:
        """Get balance (requires auth - returns 0 in lite)"""
        # Lite version doesn't include authenticated endpoints
        return 0
    
    def get_positions(self) -> List[Dict]:
        """Get positions (requires auth - returns empty in lite)"""
        return []


def create_monitor() -> MarketMonitor:
    """Factory function to create market monitor"""
    return MarketMonitor()


if __name__ == "__main__":
    # Example usage
    monitor = create_monitor()
    
    print("🦞 Claw Trader Lite - Market Monitor")
    print("=" * 40)
    
    # Check prices
    print("\n📊 Live Markets:")
    for asset in ["BTC", "ETH", "SOL", "AVAX"]:
        try:
            if asset == "BTC":
                price = monitor.get_price(asset, "lnmarkets")
            else:
                price = monitor.get_price(asset, "hyperliquid")
            print(f"  {asset}: ${price:,.2f}")
        except Exception as e:
            print(f"  {asset}: Error - {e}")
    
    print("\n" + "=" * 40)
    print("✅ Read-only monitoring active")
    print("\n⚠️ For live execution, upgrade to Claw Pro")
    print("   Message @Opennnclawww_bot with 'buy'")
```

