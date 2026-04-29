---
name: crypto-arb-cn
description: "加密货币套利监控 | Cryptocurrency Arbitrage Monitor. 支持币安、OKX、Gate.io、火币 | Supports Binance, OKX, Gate.io, Huobi. 实时价格监控、利润计算、Telegram通知 | Real-time price monitoring, profit calculation, Telegram alerts. 触发词：套利、arbitrage、加密货币、crypto、价格差. Find arbitrage opportunities across Chinese-accessible exchanges."
---

# Crypto Arbitrage CN

Monitor cryptocurrency prices across Chinese-accessible exchanges and find arbitrage opportunities.

## Quick Start

```bash
# Single check for opportunities
python scripts/arbitrage_monitor.py --once

# Continuous monitoring (every 30 seconds)
python scripts/arbitrage_monitor.py
```

## Supported Exchanges

| Exchange | Fee | API |
|----------|-----|-----|
| Binance | 0.1% | ✅ |
| OKX | 0.08% | ✅ |
| Gate.io | 0.2% | ✅ |
| Huobi | 0.2% | ✅ |

## Configuration

Edit these variables in `scripts/arbitrage_monitor.py`:

```python
# Trading pairs to monitor
SYMBOLS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "DOGEUSDT"]

# Minimum profit threshold (after fees)
MIN_PROFIT_PERCENT = 0.5  # 0.5%

# Check interval (for continuous mode)
INTERVAL = 30  # seconds
```

## Output Format

When opportunities are found:

```
💰 BTCUSDT | 币安 → OKX | 利润: 0.65%
   买入: ¥485,230 (币安)
   卖出: ¥488,380 (OKX)
   预计利润: ¥3,150 (每 BTC)
```

## Usage Examples

**Check once:**
```
用户: 帮我看看现在有没有套利机会
→ Run: python scripts/arbitrage_monitor.py --once
```

**Start monitoring:**
```
用户: 开始监控套利机会
→ Run: python scripts/arbitrage_monitor.py
```

**Add Telegram notification:**
```
用户: 有机会发 Telegram 给我
→ Set up TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID
```

## Important Notes

1. **Fees matter**: Always calculate profit after trading fees (0.1-0.2% per trade)
2. **Transfer time**: Cross-exchange arbitrage requires crypto transfer (10-60 min)
3. **Price volatility**: Prices change fast, opportunities may disappear
4. **Risk warning**: Arbitrage involves risk, user discretion advised

## References

- See [references/exchanges.md](references/exchanges.md) for detailed exchange API documentation

## [Additional Markdown]

### references/exchanges.md

# Exchange API Reference

## Binance

**API Base URL**: `https://api.binance.com`

**Price Endpoint**: `/api/v3/ticker/price?symbol=BTCUSDT`

**Response**:
```json
{
  "symbol": "BTCUSDT",
  "price": "68477.45000000"
}
```

**Trading Fee**: 0.1% (VIP levels available)

**Rate Limits**: 1200 requests/minute

---

## OKX

**API Base URL**: `https://www.okx.com`

**Price Endpoint**: `/api/v5/market/ticker?instId=BTC-USDT`

**Symbol Format**: `BTC-USDT` (with hyphen)

**Response**:
```json
{
  "code": "0",
  "data": [{
    "instId": "BTC-USDT",
    "last": "68481.3",
    "askPx": "68481.3",
    "bidPx": "68481.2"
  }]
}
```

**Trading Fee**: 0.08% (VIP levels available)

**Rate Limits**: 20 requests/2 seconds

---

## Gate.io

**API Base URL**: `https://api.gateio.ws`

**Price Endpoint**: `/api/v4/spot/tickers?currency_pair=BTC_USDT`

**Symbol Format**: `BTC_USDT` (with underscore)

**Response**:
```json
[{
  "currency_pair": "BTC_USDT",
  "last": "68482.9",
  "lowest_ask": "68483",
  "highest_bid": "68482.9"
}]
```

**Trading Fee**: 0.2%

**Rate Limits**: 900 requests/minute

---

## Huobi (火币)

**API Base URL**: `https://api.huobi.pro`

**Price Endpoint**: `/market/detail/merged?symbol=btcusdt`

**Symbol Format**: `btcusdt` (lowercase, no separator)

**Response**:
```json
{
  "tick": {
    "close": "68480.5",
    "open": "68650.3",
    "high": "70118",
    "low": "67288"
  }
}
```

**Trading Fee**: 0.2%

**Rate Limits**: 100 requests/10 seconds

---

## Fee Calculation

Total cost for cross-exchange arbitrage:

```
Total Fee = Buy Fee + Sell Fee + Withdrawal Fee

Example (BTCUSDT):
- Buy on Binance (0.1%)
- Sell on OKX (0.08%)
- Withdrawal: ~0.0005 BTC

Profit = (Sell Price - Buy Price) / Buy Price - Total Fee
```

## Tips

1. **Use stablecoins**: USDT/USDC have lower withdrawal fees than BTC/ETH
2. **Check withdrawal status**: Some exchanges pause withdrawals during maintenance
3. **Account for slippage**: Large orders may move the price
4. **Verify deposits**: Ensure destination exchange supports the token


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "guohongbin-git",
  "slug": "crypto-arb-cn",
  "displayName": "Crypto Arbitrage CN | 加密货币套利监控",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771314038968,
    "commit": "https://github.com/openclaw/skills/commit/771b595157db8ae7142550a9070b789851c5f8f4"
  },
  "history": []
}
```

### scripts/arbitrage_monitor.py

```python
#!/usr/bin/env python3
"""
Cryptocurrency Arbitrage Monitor for Chinese-accessible Exchanges
Supports: Binance, OKX, Gate.io, Huobi

Usage:
    python arbitrage_monitor.py --once    # Single check
    python arbitrage_monitor.py           # Continuous monitoring
"""

import asyncio
import aiohttp
import json
import os
import sys
from datetime import datetime
from typing import Dict, List, Optional

# ============== Configuration ==============

# Trading pairs to monitor
SYMBOLS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "DOGEUSDT"]

# Exchanges configuration
EXCHANGES = {
    "binance": {
        "name": "币安",
        "url": "https://api.binance.com/api/v3/ticker/price?symbol={}",
        "fee": 0.001,  # 0.1%
    },
    "okx": {
        "name": "OKX",
        "url": "https://www.okx.com/api/v5/market/ticker?instId={}",
        "fee": 0.0008,  # 0.08%
    },
    "gate": {
        "name": "Gate.io",
        "url": "https://api.gateio.ws/api/v4/spot/tickers?currency_pair={}",
        "fee": 0.002,  # 0.2%
    },
    "huobi": {
        "name": "火币",
        "url": "https://api.huobi.pro/market/detail/merged?symbol={}",
        "fee": 0.002,  # 0.2%
    },
}

# Minimum profit threshold (after fees)
MIN_PROFIT_PERCENT = 0.5

# Telegram notification (optional)
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")

# ============== Core Logic ==============

class ArbitrageMonitor:
    def __init__(self):
        self.prices: Dict[str, Dict[str, float]] = {}
        self.opportunities: List[dict] = []

    async def fetch_price(self, session: aiohttp.ClientSession, exchange: str, symbol: str) -> Optional[float]:
        """Fetch price from exchange"""
        config = EXCHANGES[exchange]
        
        try:
            # Format symbol for each exchange
            if exchange == "okx":
                formatted = symbol.replace("USDT", "-USDT")
            elif exchange == "huobi":
                formatted = symbol.replace("USDT", "usdt").lower()
            elif exchange == "gate":
                formatted = symbol.replace("USDT", "_USDT")
            else:
                formatted = symbol

            async with session.get(config["url"].format(formatted), timeout=10) as resp:
                if resp.status != 200:
                    return None
                data = await resp.json()

                # Parse response for each exchange
                if exchange == "binance":
                    return float(data.get("price", 0))
                elif exchange == "okx":
                    return float(data.get("data", [{}])[0].get("last", 0))
                elif exchange == "gate":
                    if isinstance(data, list) and len(data) > 0:
                        return float(data[0].get("last", 0))
                    return None
                elif exchange == "huobi":
                    tick = data.get("tick", {})
                    return float(tick.get("close", 0))
        except Exception as e:
            print(f"[ERROR] {exchange} {symbol}: {e}")
            return None

    async def update_prices(self):
        """Update all prices"""
        async with aiohttp.ClientSession() as session:
            tasks = []
            for symbol in SYMBOLS:
                for exchange in EXCHANGES:
                    tasks.append(self.fetch_price(session, exchange, symbol))

            results = await asyncio.gather(*tasks)

            idx = 0
            for symbol in SYMBOLS:
                self.prices[symbol] = {}
                for exchange in EXCHANGES:
                    price = results[idx]
                    if price and price > 0:
                        self.prices[symbol][exchange] = price
                    idx += 1

    def find_opportunities(self) -> List[dict]:
        """Find arbitrage opportunities"""
        opportunities = []

        for symbol in SYMBOLS:
            prices = self.prices.get(symbol, {})
            if len(prices) < 2:
                continue

            exchanges = list(prices.keys())
            for i, buy_ex in enumerate(exchanges):
                for sell_ex in exchanges[i+1:]:
                    buy_price = prices[buy_ex]
                    sell_price = prices[sell_ex]

                    # Calculate profit (after fees)
                    total_fee = EXCHANGES[buy_ex]["fee"] + EXCHANGES[sell_ex]["fee"]
                    
                    if buy_price < sell_price:
                        profit_percent = ((sell_price - buy_price) / buy_price - total_fee) * 100
                        direction = f"{EXCHANGES[buy_ex]['name']} → {EXCHANGES[sell_ex]['name']}"
                        buy_exchange = buy_ex
                        sell_exchange = sell_ex
                    else:
                        profit_percent = ((buy_price - sell_price) / sell_price - total_fee) * 100
                        direction = f"{EXCHANGES[sell_ex]['name']} → {EXCHANGES[buy_ex]['name']}"
                        buy_exchange = sell_ex
                        sell_exchange = buy_ex

                    if profit_percent >= MIN_PROFIT_PERCENT:
                        opportunities.append({
                            "symbol": symbol,
                            "direction": direction,
                            "buy_exchange": EXCHANGES[buy_exchange]["name"],
                            "sell_exchange": EXCHANGES[sell_exchange]["name"],
                            "buy_price": min(buy_price, sell_price),
                            "sell_price": max(buy_price, sell_price),
                            "profit_percent": round(profit_percent, 3),
                            "timestamp": datetime.now().isoformat(),
                        })

        opportunities.sort(key=lambda x: x["profit_percent"], reverse=True)
        return opportunities

    async def send_telegram(self, opp: dict):
        """Send notification to Telegram"""
        if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
            return

        message = f"""💰 发现套利机会！

交易对: {opp['symbol']}
方向: {opp['direction']}
利润: {opp['profit_percent']}%

买入: {opp['buy_price']:.2f} ({opp['buy_exchange']})
卖出: {opp['sell_price']:.2f} ({opp['sell_exchange']})

时间: {datetime.now().strftime('%H:%M:%S')}
"""
        
        try:
            async with aiohttp.ClientSession() as session:
                url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
                await session.post(url, json={
                    "chat_id": TELEGRAM_CHAT_ID,
                    "text": message,
                })
        except Exception as e:
            print(f"[ERROR] Telegram: {e}")

    def print_prices(self):
        """Print current prices"""
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] 价格更新:")
        for symbol, prices in self.prices.items():
            if prices:
                price_str = " | ".join([f"{EXCHANGES[ex]['name']}:{prices[ex]:.2f}" for ex in prices])
                print(f"  {symbol}: {price_str}")

    def print_opportunities(self, opportunities: List[dict]):
        """Print opportunities"""
        if opportunities:
            print(f"\n💰 发现 {len(opportunities)} 个套利机会:")
            for opp in opportunities[:5]:
                print(f"  {opp['symbol']} | {opp['direction']} | 利润: {opp['profit_percent']}%")
        else:
            print(f"  暂无套利机会（需要 > {MIN_PROFIT_PERCENT}% 利润）")

    async def run_once(self) -> List[dict]:
        """Single check"""
        await self.update_prices()
        self.print_prices()
        opportunities = self.find_opportunities()
        self.print_opportunities(opportunities)
        return opportunities

    async def run(self, interval: int = 30):
        """Continuous monitoring"""
        print(f"🔍 套利监控器启动")
        print(f"   交易对: {', '.join(SYMBOLS)}")
        print(f"   最小利润阈值: {MIN_PROFIT_PERCENT}%")
        print(f"   检查间隔: {interval}秒")
        if TELEGRAM_BOT_TOKEN:
            print(f"   Telegram 通知: ✅ 已启用")
        print("-" * 50)

        while True:
            try:
                opportunities = await self.run_once()
                
                # Send Telegram notifications
                for opp in opportunities[:3]:
                    await self.send_telegram(opp)

                await asyncio.sleep(interval)

            except KeyboardInterrupt:
                print("\n监控停止")
                break
            except Exception as e:
                print(f"[ERROR] {e}")
                await asyncio.sleep(10)


def main():
    monitor = ArbitrageMonitor()
    
    if len(sys.argv) > 1 and sys.argv[1] == "--once":
        # Single check mode
        opportunities = asyncio.run(monitor.run_once())
        if opportunities:
            print("\n" + json.dumps(opportunities, ensure_ascii=False, indent=2))
    else:
        # Continuous monitoring mode
        asyncio.run(monitor.run())


if __name__ == "__main__":
    main()
```

