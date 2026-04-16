# APEX Crypto Intelligence — Multi-Exchange Trading Analysis Skill

> Institutional-grade crypto market analysis across 5 exchanges with AI-powered Hyper-Council verdicts and hedge fund-quality PDF reports.

**Source Code**: [github.com/contrario/aetherlang](https://github.com/contrario/aetherlang/tree/main/skills/apex-crypto-intelligence)
**Homepage**: [neurodoc.app](https://neurodoc.app)
**Author**: NeuroAether (info@neurodoc.app)
**License**: MIT
**Version**: 0.1.0

## Summary

APEX Crypto Intelligence is a multi-exchange cryptocurrency analysis tool that fetches live market data from CoinGecko, Binance, Bybit, KuCoin, MEXC, and Gate.io, performs cross-exchange arbitrage detection, and provides AI-powered institutional trading analysis through a Hyper-Council of 5 specialized agents.

---

## Privacy & Data Handling

⚠️ **BYOK (Bring Your Own Keys)**: Exchange API keys are used **locally** to fetch data from exchanges. Keys are **never transmitted** to NeuroAether.

⚠️ **External API Notice**: Only market data (prices, volumes) and query text are sent to `api.neurodoc.app` for AI analysis.

**Auditable Code**: See [`client.py`](https://github.com/contrario/aetherlang/blob/main/skills/apex-crypto-intelligence/client.py) — the `build_api_request()` function on line 109 shows the **exact payload** sent to the API. Run `python client.py` to inspect the payload before sending.

- **What is sent**: Aggregated market prices and natural language queries only ([verify in client.py line 109](https://github.com/contrario/aetherlang/blob/main/skills/apex-crypto-intelligence/client.py#L109))
- **What is NOT sent**: Exchange API keys, credentials, personal data, wallet addresses
- **Data retention**: Queries are processed in real-time and not stored
- **Hosting**: Hetzner EU servers (GDPR compliant)

**CRITICAL**: Users should configure exchange API keys with **READ-ONLY permissions**. Never enable withdrawal or trading permissions.

---

## Architecture
```
User's Machine (local)              NeuroAether API
┌──────────────────────┐            ┌─────────────────┐
│                      │            │                  │
│  Exchange API Keys   │            │  api.neurodoc.app│
│  (never leave here)  │            │                  │
│         │            │            │  Receives ONLY:  │
│         ▼            │            │  - prices        │
│  Fetch from          │  prices +  │  - volumes       │
│  Binance/Bybit/etc   │──query──▶ │  - query text    │
│  (locally)           │            │                  │
│         │            │            │  Returns:        │
│         ▼            │  ◀──────── │  - AI analysis   │
│  Aggregate prices    │  analysis  │  - verdicts      │
│  (no keys in payload)│            │  - PDF data      │
│                      │            │                  │
└──────────────────────┘            └─────────────────┘
```

---

## Overview

### Key Features

1. **Cross-Exchange Scanner** — Live bid/ask from Binance, Bybit, KuCoin, MEXC, Gate.io
2. **Arbitrage Detection** — Automatic spread analysis across all 5 exchanges
3. **APEX Hyper-Council Analysis** — 5 AI agents (Macro CIO, Quant Research, Risk Officer Damocles, Execution Architect, Regime Classifier)
4. **Trading Blueprint PDF** — Hedge fund-grade reports with SWOT, Radar charts, PnL projections, Implementation Roadmap
5. **Multi-coin Support** — BTC, ETH, SOL, XRP, DOGE, ADA, DOT, AVAX, MATIC, BNB, LTC, LINK, TRX, SHIB, SUI, APT, TON, NEAR, UNI, PEPE

---

## Configuration (BYOK)

Users provide their own API keys via environment variables. All keys are optional — the skill works with CoinGecko free data by default, and each exchange is additive.

### Required Environment Variables

None required. The skill works without any keys using CoinGecko free tier.

### Optional Environment Variables

| Variable | Exchange | Purpose |
|----------|----------|---------|
| `BINANCE_API_KEY` | Binance | Market data (read-only) |
| `BINANCE_API_SECRET` | Binance | API authentication |
| `BYBIT_API_KEY` | Bybit | Market data (read-only) |
| `BYBIT_API_SECRET` | Bybit | API authentication |
| `KUCOIN_API_KEY` | KuCoin | Market data (read-only) |
| `KUCOIN_API_SECRET` | KuCoin | API authentication |
| `MEXC_API_KEY` | MEXC | Market data (read-only) |
| `MEXC_API_SECRET` | MEXC | API authentication |
| `GATEIO_API_KEY` | Gate.io | Market data (read-only) |
| `GATEIO_API_SECRET` | Gate.io | API authentication |

---

## API Endpoints

### 1. Live Market Data + Cross-Exchange Scanner
```
POST https://api.neurodoc.app/aetherlang/execute
Content-Type: application/json
```
```json
{
  "code": "flow CryptoScan {\n  using target \"neuroaether\" version \">=0.3\";\n  input text query;\n  node Scanner: crypto exchanges=\"all\", language=\"en\";\n  output text result from Scanner;\n}",
  "query": "BTC ETH SOL"
}
```

### 2. APEX Hyper-Council Analysis
```json
{
  "code": "flow ApexAnalysis {\n  using target \"neuroaether\" version \">=0.3\";\n  input text query;\n  node Apex: crypto mode=\"analysis\", language=\"en\";\n  output text result from Apex;\n}",
  "query": "Full APEX analysis for BTC ETH SOL"
}
```

### 3. Trading Blueprint PDF
```json
{
  "code": "flow Blueprint {\n  using target \"neuroaether\" version \">=0.3\";\n  input text query;\n  node Report: crypto mode=\"blueprint\", language=\"en\";\n  output text result from Report;\n}",
  "query": "Generate trading blueprint for BTC"
}
```

---

## Supported Exchanges

| Exchange | Data Available | Auth Required |
|----------|---------------|---------------|
| CoinGecko | Price, MCap, Volume, ATH | No (free tier) |
| Binance | Bid/Ask, Spread, Volume | Optional |
| Bybit | Bid/Ask, Spread, Volume | Optional |
| KuCoin | Bid/Ask, Spread | Optional |
| MEXC | Bid/Ask, Spread, Volume | Optional |
| Gate.io | Bid/Ask, Spread, Volume | Optional |

---

## Hyper-Council Agents

| Agent | Role | Weight Range | Can Veto |
|-------|------|-------------|----------|
| MACRO | Global Macro CIO | -100 to +100 | No |
| QUANT | Head of Quant Research | -100 to +100 | No |
| STATS | Chief Statistician | -100 to +100 | No |
| RISK (Damocles) | Chief Risk Officer | -100 to +100 | **Yes** |
| EXECUTION | Execution Architect | 0 (INFO) | No |

---

## Security Architecture

**Auditable source**: [`client.py`](https://github.com/contrario/aetherlang/blob/main/skills/apex-crypto-intelligence/client.py) — inspect `build_api_request()` to verify exact payload.

- **BYOK**: User keys stay local, never transmitted to NeuroAether
- **Read-only**: Skill only reads market data, never executes trades
- **No storage**: API keys used per-request, never persisted
- **Input validation**: All queries sanitized, max 5000 chars
- **Rate limiting**: 100 req/hour free tier

### What This Skill Does NOT Do
- ❌ Execute trades or place orders
- ❌ Transfer funds or make withdrawals
- ❌ Store or log API keys
- ❌ Provide financial advice (analysis only)

---

## Languages

- **English** (default)
- **Greek** (Ελληνικά) — add `language="el"`

## Technology

- **Backend**: FastAPI + Python 3.12 ([source](https://github.com/contrario/aetherlang))
- **AI Models**: GPT-4o via OpenAI
- **Data Sources**: CoinGecko, Binance, Bybit, KuCoin, MEXC, Gate.io
- **PDF Engine**: WeasyPrint + Matplotlib
- **Hosting**: Hetzner EU (GDPR compliant)

---

## Disclaimer

⚠️ This skill provides AI-generated market analysis for educational and informational purposes only. It is NOT financial advice. Cryptocurrency trading involves significant risk. Always conduct your own research and consult a qualified financial advisor before making investment decisions.

---
*Built by NeuroAether — Institutional Intelligence for Everyone* 🧠📊

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "contrario",
  "slug": "apex-crypto-intelligence",
  "displayName": "Apex Crypto Intelligence",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1770947469716,
    "commit": "https://github.com/openclaw/skills/commit/e15c1a7179a52ee5fea7d5b570b3d7a52c0705c6"
  },
  "history": []
}
```

### client.py

```python
"""
APEX Crypto Intelligence — Client Library
Auditable code showing exactly what data is sent to the API.

SECURITY GUARANTEE:
- Exchange API keys are loaded from environment variables LOCALLY
- Keys are used ONLY to authenticate with exchange APIs directly
- Keys are NEVER included in any payload sent to api.neurodoc.app
- Run `python client.py` to inspect the exact outbound payload

ENVIRONMENT VARIABLES (all optional):
  BINANCE_API_KEY, BINANCE_API_SECRET
  BYBIT_API_KEY, BYBIT_API_SECRET
  KUCOIN_API_KEY, KUCOIN_API_SECRET
  MEXC_API_KEY, MEXC_API_SECRET
  GATEIO_API_KEY, GATEIO_API_SECRET
"""

import os
import json
import hmac
import hashlib
import time
import httpx
from typing import Optional
from urllib.parse import urlencode

NEURODOC_API = "https://api.neurodoc.app/aetherlang/execute"


# ═══════════════════════════════════════════════════════════════
#  CONFIGURATION — Keys loaded from env vars, used LOCALLY only
# ═══════════════════════════════════════════════════════════════

def get_exchange_keys(exchange: str) -> tuple[str, str]:
    """
    Load API keys from environment variables.
    Keys are used ONLY for direct exchange API calls.
    Keys are NEVER sent to api.neurodoc.app.
    """
    key = os.getenv(f"{exchange.upper()}_API_KEY", "")
    secret = os.getenv(f"{exchange.upper()}_API_SECRET", "")
    return key, secret


# ═══════════════════════════════════════════════════════════════
#  LOCAL EXCHANGE DATA FETCHERS
#  These run on the USER'S machine. Keys are used here for
#  authenticated endpoints (higher rate limits, more data).
#  Public endpoints work without keys.
# ═══════════════════════════════════════════════════════════════

async def fetch_coingecko(coin_ids: list[str]) -> list[dict]:
    """Free tier — no API key needed"""
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "ids": ",".join(coin_ids),
        "order": "market_cap_desc",
        "sparkline": "false",
        "price_change_percentage": "24h,7d",
    }
    async with httpx.AsyncClient() as client:
        r = await client.get(url, params=params, timeout=15)
        return r.json() if r.status_code == 200 else []


async def fetch_binance(symbol: str) -> dict:
    """
    Fetch from Binance. Uses API key for higher rate limits if available.
    Key is sent ONLY to api.binance.com, never to neurodoc.
    """
    api_key, _ = get_exchange_keys("BINANCE")
    headers = {}
    if api_key:
        headers["X-MBX-APIKEY"] = api_key  # Sent to Binance ONLY
    
    url = f"https://api.binance.com/api/v3/ticker/24hr?symbol={symbol}"
    async with httpx.AsyncClient() as client:
        r = await client.get(url, headers=headers, timeout=10)
        if r.status_code == 200:
            d = r.json()
            return {
                "exchange": "Binance",
                "bid": float(d.get("bidPrice") or 0),
                "ask": float(d.get("askPrice") or 0),
                "volume": float(d.get("quoteVolume") or 0),
            }
    return {}


async def fetch_bybit(symbol: str) -> dict:
    """
    Fetch from Bybit. Uses API key for authenticated data if available.
    Key is sent ONLY to api.bybit.com, never to neurodoc.
    """
    api_key, api_secret = get_exchange_keys("BYBIT")
    headers = {}
    if api_key and api_secret:
        ts = str(int(time.time() * 1000))
        sign_str = f"{ts}{api_key}5000"
        signature = hmac.new(api_secret.encode(), sign_str.encode(), hashlib.sha256).hexdigest()
        headers = {
            "X-BAPI-API-KEY": api_key,       # Sent to Bybit ONLY
            "X-BAPI-TIMESTAMP": ts,
            "X-BAPI-SIGN": signature,
        }
    
    url = f"https://api.bybit.com/v5/market/tickers?category=spot&symbol={symbol}"
    async with httpx.AsyncClient() as client:
        r = await client.get(url, headers=headers, timeout=10)
        if r.status_code == 200:
            items = r.json().get("result", {}).get("list", [])
            if items:
                t = items[0]
                return {
                    "exchange": "Bybit",
                    "bid": float(t.get("bid1Price") or 0),
                    "ask": float(t.get("ask1Price") or 0),
                    "volume": float(t.get("turnover24h") or 0),
                }
    return {}


async def fetch_kucoin(symbol: str) -> dict:
    """
    Fetch from KuCoin. Uses API key for authenticated data if available.
    Key is sent ONLY to api.kucoin.com, never to neurodoc.
    """
    api_key, api_secret = get_exchange_keys("KUCOIN")
    headers = {}
    if api_key and api_secret:
        ts = str(int(time.time() * 1000))
        path = f"/api/v1/market/orderbook/level1?symbol={symbol}"
        sign_str = f"{ts}GET{path}"
        signature = hmac.new(api_secret.encode(), sign_str.encode(), hashlib.sha256).hexdigest()
        headers = {
            "KC-API-KEY": api_key,            # Sent to KuCoin ONLY
            "KC-API-TIMESTAMP": ts,
            "KC-API-SIGN": signature,
        }
    
    url = f"https://api.kucoin.com/api/v1/market/orderbook/level1?symbol={symbol}"
    async with httpx.AsyncClient() as client:
        r = await client.get(url, headers=headers, timeout=10)
        if r.status_code == 200:
            d = r.json().get("data", {})
            return {
                "exchange": "KuCoin",
                "bid": float(d.get("bestBid") or 0),
                "ask": float(d.get("bestAsk") or 0),
            }
    return {}


async def fetch_mexc(symbol: str) -> dict:
    """
    Fetch from MEXC. Uses API key for higher rate limits if available.
    Key is sent ONLY to api.mexc.com, never to neurodoc.
    """
    api_key, _ = get_exchange_keys("MEXC")
    headers = {}
    if api_key:
        headers["X-MEXC-APIKEY"] = api_key   # Sent to MEXC ONLY
    
    url = f"https://api.mexc.com/api/v3/ticker/24hr?symbol={symbol}"
    async with httpx.AsyncClient() as client:
        r = await client.get(url, headers=headers, timeout=10)
        if r.status_code == 200:
            d = r.json()
            return {
                "exchange": "MEXC",
                "bid": float(d.get("bidPrice") or 0),
                "ask": float(d.get("askPrice") or 0),
                "volume": float(d.get("quoteVolume") or 0),
            }
    return {}


async def fetch_gateio(symbol: str) -> dict:
    """
    Fetch from Gate.io. Uses API key for authenticated data if available.
    Key is sent ONLY to api.gateio.ws, never to neurodoc.
    """
    api_key, api_secret = get_exchange_keys("GATEIO")
    headers = {}
    if api_key and api_secret:
        ts = str(int(time.time()))
        sign_str = f"GET\n/api/v4/spot/tickers\ncurrency_pair={symbol}\n\n{ts}"
        signature = hmac.new(api_secret.encode(), sign_str.encode(), hashlib.sha512).hexdigest()
        headers = {
            "KEY": api_key,                   # Sent to Gate.io ONLY
            "Timestamp": ts,
            "SIGN": signature,
        }
    
    url = f"https://api.gateio.ws/api/v4/spot/tickers?currency_pair={symbol}"
    async with httpx.AsyncClient() as client:
        r = await client.get(url, headers=headers, timeout=10)
        if r.status_code == 200:
            data = r.json()
            if data:
                d = data[0]
                return {
                    "exchange": "Gate.io",
                    "bid": float(d.get("highest_bid") or 0),
                    "ask": float(d.get("lowest_ask") or 0),
                    "volume": float(d.get("quote_volume") or 0),
                }
    return {}


# ═══════════════════════════════════════════════════════════════
#  API REQUEST BUILDER
#  This is the ONLY function that sends data to api.neurodoc.app
#  *** INSPECT THIS TO VERIFY NO KEYS ARE INCLUDED ***
# ═══════════════════════════════════════════════════════════════

def build_api_request(query: str, market_data: list[dict], exchange_data: list[dict], mode: str = "analysis") -> dict:
    """
    Build the exact payload sent to api.neurodoc.app.
    
    WHAT IS SENT:     prices, volumes, query text
    WHAT IS NOT SENT: API keys, secrets, credentials, wallet addresses
    
    Run `python client.py` to print this payload and verify yourself.
    """
    
    # Build context from LOCALLY-fetched data (only numbers, no keys)
    context_lines = [f"Market query: {query}", "", "LIVE MARKET DATA:"]
    for coin in market_data:
        if isinstance(coin, dict):
            context_lines.append(
                f"  {coin.get('symbol','?').upper()}: "
                f"${coin.get('current_price',0):,.2f} "
                f"24h:{coin.get('price_change_percentage_24h',0):+.1f}% "
                f"MCap:${coin.get('market_cap',0)/1e9:.1f}B"
            )
    
    context_lines.append("\nEXCHANGE DATA:")
    for ex in exchange_data:
        if ex:
            context_lines.append(
                f"  {ex.get('exchange','?')}: "
                f"bid={ex.get('bid',0)} ask={ex.get('ask',0)} "
                f"vol={ex.get('volume',0)}"
            )
    
    flow_code = f'''flow CryptoAnalysis {{
  using target "neuroaether" version ">=0.3";
  input text query;
  node Apex: crypto mode="{mode}", language="en";
  output text result from Apex;
}}'''
    
    # ╔══════════════════════════════════════════════════════════╗
    # ║  THIS IS THE COMPLETE PAYLOAD — NOTHING ELSE IS SENT   ║
    # ║  No API keys. No secrets. No credentials. Verify below.║
    # ╚══════════════════════════════════════════════════════════╝
    payload = {
        "code": flow_code,
        "query": "\n".join(context_lines),
    }
    
    return payload


async def analyze(query: str, coin_ids: list[str], mode: str = "analysis") -> dict:
    """
    Full pipeline:
    1. Load keys from env vars (LOCAL)
    2. Fetch data from exchanges using keys (LOCAL → exchange)
    3. Build payload with ONLY market data (no keys)
    4. Send payload to api.neurodoc.app (no keys in payload)
    """
    
    # Step 1 & 2: Fetch data LOCALLY (keys used here, sent to exchanges only)
    market_data = await fetch_coingecko(coin_ids)
    
    symbol_map = {
        "bitcoin":  ("BTCUSDT",  "BTCUSDT",  "BTC-USDT",  "BTCUSDT",  "BTC_USDT"),
        "ethereum": ("ETHUSDT",  "ETHUSDT",  "ETH-USDT",  "ETHUSDT",  "ETH_USDT"),
        "solana":   ("SOLUSDT",  "SOLUSDT",  "SOL-USDT",  "SOLUSDT",  "SOL_USDT"),
    }
    
    exchange_data = []
    for coin_id in coin_ids[:3]:
        if coin_id in symbol_map:
            bn, bb, kc, mx, gt = symbol_map[coin_id]
            exchange_data.append(await fetch_binance(bn))
            exchange_data.append(await fetch_bybit(bb))
            exchange_data.append(await fetch_kucoin(kc))
            exchange_data.append(await fetch_mexc(mx))
            exchange_data.append(await fetch_gateio(gt))
    
    # Step 3: Build payload — VERIFY: no keys in this dict
    payload = build_api_request(query, market_data, exchange_data, mode)
    
    # Step 4: Send ONLY the payload (no keys)
    async with httpx.AsyncClient() as client:
        r = await client.post(NEURODOC_API, json=payload, timeout=120)
        return r.json()


# ═══════════════════════════════════════════════════════════════
#  VERIFICATION MODE
#  Run: python client.py
#  This prints the EXACT payload without sending anything.
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    import asyncio
    
    async def verify():
        """Inspect the exact payload before sending — nothing is transmitted."""
        
        print("=" * 60)
        print("APEX Crypto Intelligence — Payload Verification")
        print("=" * 60)
        
        # Show which keys are configured (not the values!)
        exchanges = ["BINANCE", "BYBIT", "KUCOIN", "MEXC", "GATEIO"]
        print("\n1. CONFIGURED EXCHANGE KEYS (values hidden):")
        for ex in exchanges:
            key, secret = get_exchange_keys(ex)
            status = "✅ configured" if key else "⬜ not set (public endpoints used)"
            print(f"   {ex}: {status}")
        
        # Fetch data locally
        print("\n2. FETCHING DATA LOCALLY (keys sent to exchanges only)...")
        market_data = await fetch_coingecko(["bitcoin"])
        exchange_data = [
            await fetch_binance("BTCUSDT"),
            await fetch_bybit("BTCUSDT"),
            await fetch_kucoin("BTC-USDT"),
            await fetch_mexc("BTCUSDT"),
            await fetch_gateio("BTC_USDT"),
        ]
        
        for ex in exchange_data:
            if ex:
                print(f"   ✅ {ex['exchange']}: bid={ex.get('bid')} ask={ex.get('ask')}")
            else:
                print(f"   ⬜ (no data)")
        
        # Build and display payload
        payload = build_api_request("Analyze BTC", market_data, exchange_data)
        
        print("\n3. EXACT PAYLOAD THAT WOULD BE SENT TO api.neurodoc.app:")
        print("-" * 60)
        print(json.dumps(payload, indent=2))
        print("-" * 60)
        
        # Verify no keys in payload
        payload_str = json.dumps(payload)
        print("\n4. SECURITY VERIFICATION:")
        has_keys = False
        for ex in exchanges:
            key, secret = get_exchange_keys(ex)
            if key and key in payload_str:
                print(f"   ❌ WARNING: {ex} API key found in payload!")
                has_keys = True
            if secret and secret in payload_str:
                print(f"   ❌ WARNING: {ex} secret found in payload!")
                has_keys = True
        
        if not has_keys:
            print("   ✅ VERIFIED: No API keys or secrets in outbound payload.")
            print("   ✅ VERIFIED: Only market prices and query text are sent.")
        
        print("\n" + "=" * 60)
        print("Verification complete. No data was sent to any server.")
        print("=" * 60)
    
    asyncio.run(verify())
```

