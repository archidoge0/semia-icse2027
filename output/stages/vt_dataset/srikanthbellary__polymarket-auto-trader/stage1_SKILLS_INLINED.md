---
name: polymarket-auto-trader
description: Autonomous Polymarket prediction market trading agent. Scans markets, evaluates probabilities with LLM, sizes positions with Kelly criterion, and executes trades via CLOB API. Use when user wants to trade on Polymarket, set up automated prediction market trading, or build a trading bot. Supports cron-based autonomous operation, P&L tracking, and budget management.
metadata: {"openclaw": {"requires": {"env": ["PRIVATE_KEY", "LLM_API_KEY"]}, "primaryEnv": "LLM_API_KEY", "homepage": "https://github.com/srikanthbellary"}}
---

# Polymarket Auto-Trader

Fully autonomous prediction market trading agent for Polymarket. Evaluates markets using LLM probability estimation, sizes positions with Kelly criterion, and executes trades via the Polymarket CLOB API from a non-US VPS.

## Prerequisites

- **Non-US VPS** — Polymarket blocks US IPs. Use DigitalOcean Amsterdam, Hetzner EU, etc.
- **Polygon wallet** with USDC.e (bridged USDC, NOT native USDC)
- **MATIC** for gas (~0.1 MATIC sufficient for hundreds of trades)
- **Anthropic API key** (uses Haiku at ~$0.001/evaluation)

## Setup

### 1. VPS Environment

SSH into your non-US VPS and run:

```bash
python3 {baseDir}/scripts/setup_vps.sh
```

Or manually:
```bash
apt update && apt install -y python3 python3-venv
python3 -m venv /opt/trader
/opt/trader/bin/pip install py-clob-client python-dotenv web3 requests
```

### 2. Configuration

Create `/opt/trader/app/.env`:
```
PRIVATE_KEY=<your-polygon-wallet-private-key>
LLM_API_KEY=<your-anthropic-api-key>
```

### 3. Blockchain Approvals

Before trading, approve USDC.e and CTF tokens for Polymarket contracts. Run:
```bash
python3 {baseDir}/scripts/approve_contracts.py
```

Required approvals (6 total):
- USDC.e → CTF Exchange, Neg Risk Exchange, Neg Risk Adapter
- CTF → CTF Exchange, Neg Risk Exchange, Neg Risk Adapter

### 4. Deploy Trading Script

```bash
cp {baseDir}/scripts/run_trade.py /opt/trader/app/
cp {baseDir}/scripts/pnl_tracker.py /opt/trader/app/
```

### 5. Cron Automation

```bash
crontab -e
# Add: */10 * * * * cd /opt/trader/app && /opt/trader/bin/python3 run_trade.py >> cron.log 2>&1
```

## How It Works

1. **Market Scan** — Fetches active markets from Gamma API, filters by liquidity and time horizon
2. **LLM Evaluation** — Asks Claude Haiku to estimate true probability for each market
3. **Edge Detection** — Compares LLM fair value vs market price (min 5% edge threshold)
4. **Kelly Sizing** — Half-Kelly criterion with 25% max position size cap
5. **Order Execution** — Places limit orders via CLOB API with GTC (good-till-cancelled)
6. **Dedup** — Tracks all trades in `trades.jsonl`, skips already-traded markets
7. **Budget Control** — Tracks LLM inference costs separately from trading capital

## Trading Parameters

Configurable in `run_trade.py`:
- `EDGE_THRESHOLD` — Minimum edge to trade (default: 0.05 = 5%)
- `MIN_SHARES` — Minimum order size (Polymarket requires ≥5 shares)
- Bankroll allocation: 80% usable, 25% max per trade, 30% cap per single position
- Market horizon: Prioritizes markets ending within 30 days

## Monitoring

Check P&L anytime:
```bash
python3 /opt/trader/app/pnl_tracker.py
```

Check recent activity:
```bash
tail -50 /opt/trader/app/cron.log
```

## Key Technical Details

- **Wallet type:** EOA (signature_type=0), NOT proxy wallet
- **Token:** USDC.e (`0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174`), not native USDC
- **Neg-risk markets** (elections, sports leagues) require USDC.e approval for Neg Risk Adapter (`0xd91E80cF2E7be2e162c6513ceD06f1dD0dA35296`)
- **US geoblock** — All API calls must originate from non-US IP. VPN insufficient; use actual non-US VPS.

## Cost

- LLM inference: ~$0.001 per market evaluation (Haiku)
- Typical cycle (40 evals): ~$0.04
- Gas: negligible on Polygon (~$0.001 per trade)

## ⚠️ Security Considerations

- **Use a DEDICATED wallet with minimal funds.** Never use your main wallet's private key. Create a fresh wallet and fund it only with what you're willing to risk.
- **PRIVATE_KEY is stored on disk** in `.env`. Harden your VPS: strict file permissions (`chmod 600 .env`), no shared access, firewall, SSH keys only.
- **MAX_UINT approvals** are standard in DeFi but grant broad spending rights. The approved contracts are official Polymarket contracts. Review addresses in `references/contract-addresses.md` before running.
- **Test with tiny amounts first** ($5-10) before scaling up.
- **Monitor actively** — check `cron.log` and run `pnl_tracker.py` regularly.
- **LLM_API_KEY billing** — each cycle costs ~$0.04 (Haiku). Set billing alerts on your Anthropic account.
- **This is autonomous trading software.** Bugs or market conditions can cause losses. Use at your own risk.

## References

- See `references/polymarket-api.md` for full CLOB API documentation
- See `references/contract-addresses.md` for all Polygon contract addresses

## [Additional Markdown]

### references/contract-addresses.md

# Polymarket Contract Addresses (Polygon)

| Contract | Address |
|----------|---------|
| USDC.e (PoS Bridged) | `0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174` |
| USDC (Native) | `0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359` |
| CTF (Conditional Tokens) | `0x4D97DCd97eC945f40cF65F87097ACe5EA0476045` |
| CTF Exchange | `0x4bFb41d5B3570DeFd03C39a9A4D8dE6Bd8B8982E` |
| Neg Risk Exchange | `0xC5d563A36AE78145C45a50134d48A1215220f80a` |
| Neg Risk Adapter | `0xd91E80cF2E7be2e162c6513ceD06f1dD0dA35296` |
| Uniswap V3 SwapRouter | `0xE592427A0AEce92De3Edee1F18E0157C05861564` |

## Important Notes

- **Polymarket uses USDC.e** (PoS bridged), NOT native USDC
- To swap native USDC → USDC.e: use Uniswap V3, fee tier 100 (0.01%)
- **Neg-risk markets** (elections, sports, multi-outcome) require approvals for ALL THREE contracts: CTF Exchange, Neg Risk Exchange, AND Neg Risk Adapter
- Standard binary markets only need CTF Exchange approval

## Approval Matrix

| Token | Spender | Type |
|-------|---------|------|
| USDC.e | CTF Exchange | `approve(MAX_UINT256)` |
| USDC.e | Neg Risk Exchange | `approve(MAX_UINT256)` |
| USDC.e | Neg Risk Adapter | `approve(MAX_UINT256)` |
| CTF | CTF Exchange | `setApprovalForAll(true)` |
| CTF | Neg Risk Exchange | `setApprovalForAll(true)` |
| CTF | Neg Risk Adapter | `setApprovalForAll(true)` |

### references/polymarket-api.md

# Polymarket API Reference

## Endpoints

| Service | Base URL |
|---------|----------|
| CLOB API | `https://clob.polymarket.com` |
| Gamma API (markets) | `https://gamma-api.polymarket.com` |

## Authentication

1. Derive API key from wallet private key:
```python
from py_clob_client.client import ClobClient
client = ClobClient("https://clob.polymarket.com", key=PRIVATE_KEY, chain_id=137, signature_type=0)
creds = client.create_or_derive_api_creds()
client.set_api_creds(creds)
```

**Critical:** Use `signature_type=0` (EOA). Type 2 (proxy) gives "invalid signature" errors.

## Market Discovery

```
GET https://gamma-api.polymarket.com/markets?limit=100&offset=0&active=true&closed=false
```

Response fields:
- `question` — Market question
- `description` — Detailed description
- `outcomePrices` — JSON array `["0.65", "0.35"]` (YES/NO)
- `clobTokenIds` — JSON array of token IDs for YES/NO
- `volume` — Total volume traded
- `endDate` — Market resolution date

## Order Placement

```python
from py_clob_client.clob_types import OrderArgs, OrderType
from py_clob_client.order_builder.constants import BUY

order_args = OrderArgs(token_id=token_id, price=0.45, size=10.0, side=BUY)
signed = client.create_order(order_args)
resp = client.post_order(signed, OrderType.GTC)
```

## Order Management

```python
# Get open orders
orders = client.get_orders()

# Cancel order
client.cancel(order_id="0x...")
```

## Constraints

- **Minimum order: 5 shares**
- **Minimum marketable order: $1**
- Price: 0.01 to 0.99, 2 decimal places
- US IPs blocked (403 Forbidden)

## Fee Structure

- Maker: 0% (limit orders that add liquidity)
- Taker: varies by market (typically 1-2%)
- Check: `GET /fee-rate?token_id=<id>`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "srikanthbellary",
  "slug": "polymarket-auto-trader",
  "displayName": "Polymarket Auto-Trader",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770846838328,
    "commit": "https://github.com/openclaw/skills/commit/e1cb8f150fb4724e09c7ada3453df652aa028824"
  },
  "history": []
}
```

### scripts/approve_contracts.py

```python
#!/usr/bin/env python3
"""Approve all required Polymarket contracts for trading."""
import os, sys
from dotenv import load_dotenv
from web3 import Web3

load_dotenv()
PRIVATE_KEY = os.environ["PRIVATE_KEY"]

w3 = Web3(Web3.HTTPProvider("https://polygon-rpc.com"))
acct = w3.eth.account.from_key(PRIVATE_KEY)
print(f"Wallet: {acct.address}")

USDC_E = "0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174"
CTF = "0x4D97DCd97eC945f40cF65F87097ACe5EA0476045"
CTF_EXCHANGE = "0x4bFb41d5B3570DeFd03C39a9A4D8dE6Bd8B8982E"
NEG_RISK_EXCHANGE = "0xC5d563A36AE78145C45a50134d48A1215220f80a"
NEG_RISK_ADAPTER = "0xd91E80cF2E7be2e162c6513ceD06f1dD0dA35296"
MAX_UINT = 2**256 - 1

ERC20_ABI = [{"inputs":[{"name":"spender","type":"address"},{"name":"amount","type":"uint256"}],"name":"approve","outputs":[{"name":"","type":"bool"}],"stateMutability":"nonpayable","type":"function"}]
ERC1155_ABI = [{"inputs":[{"name":"operator","type":"address"},{"name":"approved","type":"bool"}],"name":"setApprovalForAll","outputs":[],"stateMutability":"nonpayable","type":"function"}]

usdc = w3.eth.contract(address=Web3.to_checksum_address(USDC_E), abi=ERC20_ABI)
ctf = w3.eth.contract(address=Web3.to_checksum_address(CTF), abi=ERC1155_ABI)

def send_tx(tx):
    tx["nonce"] = w3.eth.get_transaction_count(acct.address)
    tx["gas"] = 100000
    tx["gasPrice"] = w3.eth.gas_price
    tx["chainId"] = 137
    signed = acct.sign_transaction(tx)
    h = w3.eth.send_raw_transaction(signed.raw_transaction)
    r = w3.eth.wait_for_transaction_receipt(h, timeout=60)
    return r["transactionHash"].hex(), r["status"]

approvals = [
    ("USDC.e → CTF Exchange", usdc.functions.approve(Web3.to_checksum_address(CTF_EXCHANGE), MAX_UINT)),
    ("USDC.e → Neg Risk Exchange", usdc.functions.approve(Web3.to_checksum_address(NEG_RISK_EXCHANGE), MAX_UINT)),
    ("USDC.e → Neg Risk Adapter", usdc.functions.approve(Web3.to_checksum_address(NEG_RISK_ADAPTER), MAX_UINT)),
    ("CTF → CTF Exchange", ctf.functions.setApprovalForAll(Web3.to_checksum_address(CTF_EXCHANGE), True)),
    ("CTF → Neg Risk Exchange", ctf.functions.setApprovalForAll(Web3.to_checksum_address(NEG_RISK_EXCHANGE), True)),
    ("CTF → Neg Risk Adapter", ctf.functions.setApprovalForAll(Web3.to_checksum_address(NEG_RISK_ADAPTER), True)),
]

for label, fn in approvals:
    print(f"Approving: {label}...", end=" ", flush=True)
    try:
        tx = fn.build_transaction({"from": acct.address})
        h, status = send_tx(tx)
        print(f"{'OK' if status == 1 else 'FAILED'} — {h}")
    except Exception as e:
        print(f"ERROR: {e}")

print("\nAll approvals complete. Ready to trade!")
```

### scripts/pnl_tracker.py

```python
#!/usr/bin/env python3
"""Spartan P&L Tracker v2 - Uses slug/question search for price matching."""
import os, sys, json, logging
from datetime import datetime, timezone
from pathlib import Path
from collections import defaultdict

WORKSPACE = Path(__file__).resolve().parent
os.chdir(WORKSPACE)
from dotenv import load_dotenv
load_dotenv(WORKSPACE / ".env")

import requests as http_requests
from web3 import Web3
from py_clob_client.client import ClobClient

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger("pnl")

PRIVATE_KEY = os.environ["PRIVATE_KEY"]
LOG_PATH = WORKSPACE / "trades.jsonl"
PNL_PATH = WORKSPACE / "pnl_report.json"
USDC_E = "0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174"

w3 = Web3(Web3.HTTPProvider('https://polygon-rpc.com', request_kwargs={'timeout':15}))
acct = w3.eth.account.from_key(PRIVATE_KEY)
abi = [{"inputs":[{"name":"a","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"stateMutability":"view","type":"function"}]
usdc_contract = w3.eth.contract(address=Web3.to_checksum_address(USDC_E), abi=abi)
usdc_balance = usdc_contract.functions.balanceOf(acct.address).call() / 1e6

client = ClobClient("https://clob.polymarket.com", key=PRIVATE_KEY, chain_id=137, signature_type=0)
creds = client.create_or_derive_api_creds()
client.set_api_creds(creds)

# Load trades, group by market
trades = []
if LOG_PATH.exists():
    for line in LOG_PATH.read_text().strip().split("\n"):
        try: trades.append(json.loads(line))
        except: pass

positions = defaultdict(lambda: {"side": None, "total_cost": 0.0, "total_shares": 0.0, "orders": []})
for t in trades:
    mkt = t.get("market","")
    p = positions[mkt]
    p["side"] = t.get("side")
    p["total_cost"] += float(t.get("size_usdc", 0))
    p["total_shares"] += float(t.get("shares", 0))
    p["orders"].append(t.get("order_id",""))

log.info(f"Loaded {len(positions)} positions from {len(trades)} trade records")

# For each position, look up current price via gamma search
def search_market(question):
    """Search gamma API for a market by question keywords."""
    # Use first 5 significant words as search
    words = [w for w in question.split() if len(w) > 2][:6]
    query = " ".join(words)
    try:
        resp = http_requests.get("https://gamma-api.polymarket.com/markets",
            params={"limit": 5, "closed": "false", "q": query}, timeout=15)
        results = resp.json()
        if results:
            return results[0]
        # Try closed markets too
        resp = http_requests.get("https://gamma-api.polymarket.com/markets",
            params={"limit": 5, "closed": "true", "q": query}, timeout=15)
        results = resp.json()
        if results:
            return results[0]
    except:
        pass
    return None

# Also try fetching broader set
all_market_data = {}
for offset in range(0, 1200, 100):
    try:
        resp = http_requests.get("https://gamma-api.polymarket.com/markets",
            params={"limit":100, "offset":offset}, timeout=30)
        batch = resp.json()
        if not batch: break
        for m in batch:
            all_market_data[m.get("question","")] = m
    except: break

# Also closed
for offset in range(0, 400, 100):
    try:
        resp = http_requests.get("https://gamma-api.polymarket.com/markets",
            params={"limit":100, "offset":offset, "closed":"true"}, timeout=30)
        batch = resp.json()
        if not batch: break
        for m in batch:
            all_market_data[m.get("question","")] = m
    except: break

log.info(f"Fetched {len(all_market_data)} markets from gamma API")

def find_market(question):
    """Find market data by exact match or fuzzy."""
    if question in all_market_data:
        return all_market_data[question]
    # Fuzzy: find best substring match
    q_lower = question.lower().strip()
    for k, v in all_market_data.items():
        if k.lower().strip() == q_lower:
            return v
    # Partial match
    for k, v in all_market_data.items():
        if q_lower[:40] in k.lower():
            return v
    return search_market(question)

total_invested = 0
total_current_value = 0
resolved_pnl = 0
open_positions = []
resolved_positions = []

for mkt_name, pos in positions.items():
    cost = pos["total_cost"]
    shares = pos["total_shares"]
    side = pos["side"]
    total_invested += cost

    m = find_market(mkt_name)
    if not m:
        open_positions.append({"market": mkt_name[:60], "side": side, "cost": round(cost,2),
            "shares": round(shares,1), "value": round(cost,2), "pnl": 0, "status": "no-data"})
        total_current_value += cost
        continue

    try:
        prices = json.loads(m.get("outcomePrices","[]"))
        yes_p = float(prices[0]) if prices else 0
        no_p = float(prices[1]) if len(prices)>1 else 0
    except:
        yes_p, no_p = 0.5, 0.5

    closed = m.get("closed", False)
    # Check resolution
    if closed:
        if yes_p > 0.99:
            winner = "YES"
        elif no_p > 0.99:
            winner = "NO"
        else:
            winner = ""

        if winner == side:
            payout = shares
            pnl = payout - cost
            status = "WON"
        elif winner and winner != side:
            payout = 0
            pnl = -cost
            status = "LOST"
        else:
            payout = shares * (yes_p if side == "YES" else no_p)
            pnl = payout - cost
            status = "closed"

        resolved_pnl += pnl
        total_current_value += payout
        resolved_positions.append({"market": mkt_name[:60], "side": side, "cost": round(cost,2),
            "payout": round(payout,2), "pnl": round(pnl,2), "status": status})
    else:
        cur_price = yes_p if side == "YES" else no_p
        value = shares * cur_price
        pnl = value - cost
        total_current_value += value
        open_positions.append({"market": mkt_name[:60], "side": side, "cost": round(cost,2),
            "shares": round(shares,1), "value": round(value,2), "pnl": round(pnl,2), "status": "open"})

# Check open orders
open_orders = client.get_orders()
open_order_value = sum(float(o.get('price',0)) * (float(o.get('original_size',0)) - float(o.get('size_matched',0))) for o in open_orders)

# Sort open by P&L
open_positions.sort(key=lambda x: x["pnl"])

report = {
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "usdc_balance": round(usdc_balance, 4),
    "open_order_value": round(open_order_value, 2),
    "total_invested": round(total_invested, 2),
    "portfolio_mtm": round(total_current_value, 2),
    "unrealized_pnl": round(total_current_value - total_invested, 2),
    "resolved_pnl": round(resolved_pnl, 2),
    "total_value": round(usdc_balance + total_current_value + open_order_value, 2),
    "num_open": len(open_positions),
    "num_resolved": len(resolved_positions),
    "open": open_positions,
    "resolved": resolved_positions
}

with open(PNL_PATH, "w") as f:
    json.dump(report, f, indent=2)

print(f"\n{'='*65}")
print(f" POLYMARKET TRADER P&L — {report['timestamp'][:19]} UTC")
print(f"{'='*65}")
print(f" USDC.e liquid:      ${usdc_balance:>8.2f}")
print(f" Open order value:   ${open_order_value:>8.2f}")
print(f" Position value:     ${total_current_value:>8.2f}")
print(f" Total portfolio:    ${usdc_balance + total_current_value + open_order_value:>8.2f}")
print(f" Total cost basis:   ${total_invested:>8.2f}")
print(f" Unrealized P&L:     ${total_current_value - total_invested:>+8.2f}")
print(f" Resolved P&L:       ${resolved_pnl:>+8.2f}")
print(f" Positions:          {len(open_positions)} open / {len(resolved_positions)} resolved")
print(f"{'='*65}")

if resolved_positions:
    print(f"\n RESOLVED:")
    for p in resolved_positions:
        print(f"  {p['status']:6} {p['side']:3} cost=${p['cost']:5.2f} pay=${p['payout']:5.2f} pnl=${p['pnl']:+6.2f} | {p['market']}")

print(f"\n OPEN (worst to best):")
for p in open_positions:
    print(f"  {p['side']:3} cost=${p['cost']:5.2f} val=${p['value']:5.2f} pnl=${p['pnl']:+6.2f} | {p['market']}")

print(f"{'='*65}")
```

### scripts/run_trade.py

```python
#!/usr/bin/env python3
"""Polymarket Auto-Trader - LIVE TRADING via direct CLOB API."""
import os, sys, json, time, logging
from datetime import datetime, timezone
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parent
os.chdir(WORKSPACE)
from dotenv import load_dotenv
load_dotenv(WORKSPACE / ".env")

import requests as http_requests
from web3 import Web3
from py_clob_client.client import ClobClient
from py_clob_client.clob_types import OrderArgs, OrderType
from py_clob_client.order_builder.constants import BUY

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger("trader")

PRIVATE_KEY = os.environ["PRIVATE_KEY"]
LLM_API_KEY = os.environ["LLM_API_KEY"]
BUDGET_PATH = WORKSPACE / "budget_spent.txt"
LOG_PATH = WORKSPACE / "trades.jsonl"
USDC_E = "0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174"
MIN_SHARES = 5.1  # Polymarket minimum is 5

class Budget:
    def __init__(self):
        self.spent = 0.0
        if BUDGET_PATH.exists():
            try: self.spent = float(BUDGET_PATH.read_text().strip())
            except: pass
    def record(self, inp, out):
        cost = (inp/1e6)*0.25 + (out/1e6)*1.25
        self.spent += cost
        BUDGET_PATH.write_text(f"{self.spent:.6f}")
        return cost
    @property
    def remaining(self): return max(0, 5.0 - self.spent)

def get_bankroll():
    """Get actual USDC.e balance from chain."""
    try:
        w3 = Web3(Web3.HTTPProvider('https://polygon-rpc.com', request_kwargs={'timeout':15}))
        acct = w3.eth.account.from_key(PRIVATE_KEY)
        abi = [{"inputs":[{"name":"a","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"stateMutability":"view","type":"function"}]
        usdc = w3.eth.contract(address=Web3.to_checksum_address(USDC_E), abi=abi)
        bal = usdc.functions.balanceOf(acct.address).call()
        return bal / 1e6
    except Exception as e:
        log.warning(f"Failed to get balance: {e}")
        return 0

budget = Budget()
log.info(f"Budget: ${budget.spent:.4f} spent, ${budget.remaining:.4f} remaining")

bankroll = get_bankroll()
log.info(f"Bankroll (USDC.e on-chain): ${bankroll:.2f}")
if bankroll < 2:
    log.error("Not enough USDC.e to trade. Exiting.")
    sys.exit(1)

log.info("Authenticating with CLOB...")
client = ClobClient("https://clob.polymarket.com", key=PRIVATE_KEY, chain_id=137, signature_type=0)
creds = client.create_or_derive_api_creds()
client.set_api_creds(creds)
log.info("CLOB auth OK")

log.info("Scanning markets...")
all_markets = []
for offset in range(0, 500, 100):
    resp = http_requests.get("https://gamma-api.polymarket.com/markets", params={"limit": 100, "offset": offset, "active": "true", "closed": "false"}, timeout=30)
    batch = resp.json()
    if not batch: break
    for m in batch:
        try:
            prices = json.loads(m.get("outcomePrices", "[]"))
            tokens = json.loads(m.get("clobTokenIds", "[]"))
            if len(prices) >= 2 and len(tokens) >= 2:
                p0 = float(prices[0])
                if p0 < 0.05 or p0 > 0.95: continue
                all_markets.append({"question": m.get("question",""), "description": m.get("description","")[:400], "prices": [float(p) for p in prices], "tokens": tokens, "volume": float(m.get("volume",0)), "end_date": m.get("endDate","")[:10]})
        except: continue
all_markets.sort(key=lambda x: x["volume"], reverse=True)
log.info(f"Found {len(all_markets)} tradeable markets")

def evaluate(market):
    prompt = f"Estimate TRUE probability (0.0-1.0) YES wins. Be contrarian when justified.\n\nQ: {market['question']}\nDesc: {market['description'][:200]}\nYES price: {market['prices'][0]:.3f}\nEnd: {market['end_date']}\n\nReply ONLY a number."
    resp = http_requests.post("https://api.anthropic.com/v1/messages", headers={"x-api-key": LLM_API_KEY, "anthropic-version": "2023-06-01", "Content-Type": "application/json"}, json={"model": "claude-3-5-haiku-20241022", "max_tokens": 20, "messages": [{"role": "user", "content": prompt}]}, timeout=30)
    data = resp.json()
    usage = data.get("usage", {})
    cost = budget.record(usage.get("input_tokens", 300), usage.get("output_tokens", 10))
    text = data["content"][0]["text"].strip()
    for w in text.split():
        try:
            v = float(w.strip(".,;:()"))
            if 0 <= v <= 1: return v, cost
        except: continue
    return None, cost

# Check existing positions to avoid duplicating
existing = set()
if LOG_PATH.exists():
    for line in LOG_PATH.read_text().strip().split("\n"):
        try:
            d = json.loads(line)
            existing.add(d.get("market",""))
        except: pass

opportunities = []
total_eval_cost = 0
# Prioritize short-term markets
import datetime as _dt
_now = _dt.datetime.now(_dt.timezone.utc)
_short = [m for m in all_markets if m.get("end_date") and (_dt.datetime.fromisoformat(m["end_date"]+"T00:00:00+00:00") - _now).days <= 30]
_long = [m for m in all_markets if m not in _short]
all_markets_sorted = _short + _long[:max(0, 40-len(_short))]
for m in all_markets_sorted[:40]:
    if budget.remaining < 0.001: break
    if m["question"] in existing:
        continue  # skip already traded
    fair, cost = evaluate(m)
    total_eval_cost += cost
    if fair is None: continue
    mkt = m["prices"][0]
    edge = abs(fair - mkt)
    if edge > 0.05:  # higher edge threshold for quality
        log.info(f"  EDGE: {m['question'][:60]} | mkt={mkt:.3f} fair={fair:.3f} edge={edge:.3f}")
        opportunities.append((m, fair, edge))
log.info(f"Found {len(opportunities)} NEW opportunities. Eval cost: ${total_eval_cost:.4f}")

# Reserve 20% of bankroll, spread across up to 8 trades
usable = bankroll * 0.80
max_per_trade = usable / 4  # max 25% of usable per trade
trades_placed = 0
for market, fair, edge in sorted(opportunities, key=lambda x: -x[2])[:8]:
    mkt_price = market["prices"][0]
    if fair > mkt_price:
        side, token_idx = "YES", 0
        prob, price = fair, mkt_price
    else:
        side, token_idx = "NO", 1
        prob, price = 1.0 - fair, 1.0 - mkt_price
    # Kelly criterion
    b = (1 - price) / price
    f = (b * prob - (1 - prob)) / b
    if f <= 0: continue
    frac = min(f * 0.5, 0.25)  # half-Kelly, cap 25%
    size_usdc = min(frac * bankroll, max_per_trade)
    shares = round(size_usdc / price, 1)
    if shares < MIN_SHARES:
        shares = MIN_SHARES  # meet minimum
        size_usdc = shares * price
    if size_usdc > usable * 0.3:  # don't blow more than 30% on one trade
        continue
    price_rounded = round(price, 2)
    if price_rounded < 0.01: price_rounded = 0.01
    if price_rounded > 0.99: price_rounded = 0.99
    token_id = market["tokens"][token_idx]
    log.info(f"PLACING: {side} {shares}sh @ ${price_rounded} on '{market['question'][:50]}'")
    try:
        order_args = OrderArgs(token_id=token_id, price=price_rounded, size=shares, side=BUY)
        signed = client.create_order(order_args)
        resp = client.post_order(signed, OrderType.GTC)
        oid = resp.get("orderID", "unknown") if isinstance(resp, dict) else str(resp)
        status = resp.get("status", "unknown") if isinstance(resp, dict) else "unknown"
        log.info(f"ORDER {status.upper()}: {oid}")
        with open(LOG_PATH, "a") as fh:
            fh.write(json.dumps({"ts": datetime.now(timezone.utc).isoformat(), "market": market["question"], "side": side, "shares": shares, "price": price_rounded, "size_usdc": round(size_usdc,2), "edge": round(edge,4), "order_id": oid, "status": status}) + "\n")
        trades_placed += 1
    except Exception as e:
        log.error(f"Trade failed: {e}")

log.info(f"=== DONE: {trades_placed} trades placed, bankroll=${bankroll:.2f} ===")
log.info(f"Inference budget: ${budget.spent:.4f} spent, ${budget.remaining:.4f} remaining")
```

### scripts/setup_vps.sh

```shell
#!/bin/bash
# Polymarket Auto-Trader VPS Setup
# Run on a non-US VPS (e.g., DigitalOcean Amsterdam, Hetzner Finland)
set -e

echo "=== Polymarket Auto-Trader Setup ==="

# Install Python
apt update && apt install -y python3 python3-venv python3-pip

# Create virtual environment
python3 -m venv /opt/trader
/opt/trader/bin/pip install --upgrade pip
/opt/trader/bin/pip install py-clob-client==0.9.2 python-dotenv==1.0.1 web3==7.6.0 requests==2.32.3

# Create app directory
mkdir -p /opt/trader/app

echo ""
echo "=== Setup complete ==="
echo ""
echo "Next steps:"
echo "1. Create /opt/trader/app/.env with:"
echo "   PRIVATE_KEY=<your-polygon-wallet-private-key>"
echo "   LLM_API_KEY=<your-anthropic-api-key>"
echo ""
echo "2. Run approval script:"
echo "   /opt/trader/bin/python3 approve_contracts.py"
echo ""
echo "3. Copy trading scripts to /opt/trader/app/"
echo ""
echo "4. Set up cron:"
echo "   crontab -e"
echo "   */10 * * * * cd /opt/trader/app && /opt/trader/bin/python3 run_trade.py >> cron.log 2>&1"
```

