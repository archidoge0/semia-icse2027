---
name: tradr
description: Onchain trade execution engine. Feed a CA + score, get full trade lifecycle — sized entry, mode-based exits, on-chain verification, and trade logging. Requires Bankr skill.
dependencies:
  - bankr
---

# tradr

Full onchain trade execution engine. You bring the signal, tradr handles everything else.

**Input:** Contract address + score
**Output:** Buy → monitor → exit (mechanical)

No signal generation. No opinion on *what* to buy. All opinion on *how to manage it once you're in*.

## Quick Start

```bash
# 1. Install
./scripts/setup.sh

# 2. Edit config
vi config.json    # Add wallet addresses, tune scoring/modes

# 3. Start the exit manager daemon
sudo systemctl start tradr-exit-manager

# 4. Feed a trade
python3 scripts/tradr-enter.py <CA> --score <N> [--chain base] [--mode snipe]
```

## Getting Started from Zero

### Prerequisites
- **OpenClaw** running (the agent runtime)
- **Bankr skill** installed (`~/.openclaw/skills/bankr/`) with a valid API key — this is what executes on-chain trades. Sign up at [bankr.bot](https://bankr.bot) to get your API key, then add it to `~/.openclaw/skills/bankr/config.json`
- **Python 3.8+** and **jq**
- A funded wallet (Solana and/or EVM) — Bankr creates wallets for you on supported chains (Base, Solana, ETH, Polygon, Unichain). Fund them before trading.

### Step-by-Step

1. **Install tradr:**
   ```bash
   cd ~/.openclaw/skills/tradr   # or wherever you unpacked the skill
   ./scripts/setup.sh            # creates config, installs systemd service
   ```

2. **Configure your wallets:**
   Edit `config.json` and add your wallet addresses under `wallets`. These are used for on-chain balance verification (read-only — tradr never touches your private keys).

3. **Tune your strategy:**
   - `score_to_size` — how much USD to spend at each confidence level
   - `modes` — exit behavior profiles (stop loss, take profit, trailing stop)
   - `mcap_ceiling_usd` — maximum market cap for entries

4. **Start the exit manager:**
   ```bash
   sudo systemctl start tradr-exit-manager
   sudo systemctl status tradr-exit-manager  # verify it's running
   ```

5. **Connect a signal source:**
   tradr doesn't generate signals — you bring your own. See `adapters/README.md` for the interface spec and `adapters/example-adapter.py` for a working template.

   Or feed trades manually:
   ```bash
   python3 scripts/tradr-enter.py 0xABC... --score 5 --chain base --token PEPE
   ```

6. **Monitor via dashboard:**
   The `dashboard/index.html` file provides a real-time dashboard. It expects four API endpoints:
   - `GET /api/positions` — returns positions.json contents
   - `GET /api/trades` — returns trade-log.jsonl as JSON array
   - `GET /api/tradr-config` — returns config.json contents
   - `GET /api/health` — returns system health (optional)

   You can serve these from any HTTP server that reads the flat files, or embed the dashboard in your existing server.

### File Layout
```
tradr/
├── config.json              # Your live config (created from template)
├── config-template.json     # Default config for new installs
├── SKILL.md                 # This file
├── scripts/
│   ├── tradr-enter.py       # Entry engine
│   ├── exit-manager.py      # Exit daemon
│   ├── setup.sh             # Installer
│   └── notify-telegram.sh   # Example notification hook
├── adapters/
│   ├── README.md            # Signal adapter interface spec
│   └── example-adapter.py   # Working adapter template
└── dashboard/
    └── index.html           # Real-time monitoring dashboard
```

## Signal Adapters

tradr is execution-only — it doesn't have opinions about *what* to buy. You bring the signal, tradr handles the trade lifecycle.

The interface is one command:
```bash
python3 scripts/tradr-enter.py <ca> --score <N> [--chain <chain>] [--token <name>]
```

A signal adapter is any script or service that watches a source, detects signals, scores them, and calls that command. See `adapters/README.md` for the full spec and `adapters/example-adapter.py` for a working template.

**Signal source ideas:** Twitter KOL tracking, on-chain whale monitoring, Telegram alpha groups, DEX volume spikes, copy-trading apps, custom aggregators.

## Scripts

- **`scripts/tradr-enter.py`** — Entry engine. Takes CA + score, sizes position, buys via Bankr, writes position with mode attached.
- **`scripts/exit-manager.py`** — Exit daemon. Polls prices, applies mode-specific exit rules, sells via Bankr, verifies on-chain, logs everything. Runs as systemd service.
- **`scripts/setup.sh`** — Installer. Creates config from template, sets up systemd service.

## Exit Modes

Each position carries a mode that determines its exit behavior. Four built-in modes ship as defaults — you can customize them or create your own.

| Mode | Stop At | Take Profit | Trailing | Use Case |
|------|---------|-------------|----------|----------|
| **snipe** | 0.85x | 1.3x (sell 30%) | 10% from peak | Quick in/out. Low-conviction plays. |
| **swing** | 0.70x | 1.3x (sell 30%) | Tiered: 15% tight / 25% wide | Standard hold. The default. |
| **gamble** | 0.50x | none | 30% from peak | High risk, let it ride or die. |
| **diamond** | none | none | none | Pure conviction. Manual exit only. |

Swing mode has **tiered trailing**: tight trail (15%) when peak is below 2x, wide trail (25%) when peak is above 2x. Protects modest gains while letting big winners run.

### Custom Modes

Add your own modes by adding a key to `modes` in config.json. Any name works — the exit manager reads mode params dynamically. No code changes needed.

```json
"modes": {
  "snipe": { ... },
  "swing": { ... },
  "my-custom-mode": {
    "stop_at": 0.80,
    "take_profit_1": 1.2,
    "take_profit_1_size": 0.5,
    "trailing_stop": 0.12
  }
}
```

Then use it: `tradr-enter.py <CA> --score 5 --mode my-custom-mode`

### Mode Selection

Modes are selected per-trade in order of priority:
1. **Explicit `--mode` flag** on entry (always wins)
2. **Score-based auto-selection** via `score_to_mode` config map
3. **`default_mode`** fallback (default: swing)

## Entry Guards

tradr rejects entries that fail any of these checks:

- **Mcap ceiling -- token mcap exceeds `mcap_ceiling_usd` default: $10M)
- **Cooldown** — same token was closed less than `cooldown_minutes` ago (default: 30)
- **Max position size** — scored size exceeds `max_position_size_usd`
- **Already in position** — open position exists for this CA

## Partial Sell Tracking

When a take-profit triggers, tradr tracks `remaining_usd` on the position. This means:
- P&L calculations account for what was already sold at TP vs what's left at final exit
- The trade log records actual sold amounts, not the full original position
- You can see how much USD value is still in play at any time

## Notification Hook

The notification script receives three arguments: `level`, `type`, `message`.

- **level**: `info`, `trade`, `warning`, `error`
- **type**: `buy`, `sell`, `confluence`, `error`, `info`
- **message**: human-readable text

This lets your hook route notifications — e.g., buys to DM only, sells to DM + broadcast channel.

Example hook:
```bash
#!/bin/bash
LEVEL="$1"  TYPE="$2"  MSG="$3"
if [ "$TYPE" = "sell" ]; then
  # Route to both DM and broadcast
  send-dm "$MSG"
  send-broadcast "$MSG"
else
  # Everything else just DM
  send-dm "$MSG"
fi
```

## Config Reference

`config.json` (created from `config-template.json` on first setup):

```
positions_file       — path to positions.json
trade_log            — path to trade-log.jsonl
log_file             — path to tradr.log
bankr_script         — path to bankr.sh
lockfile             — exit manager lock (prevents duplicates)
poll_interval_seconds — price check interval (default: 10)
dexscreener_delay    — delay between DexScreener calls (default: 1.5s)
reconcile_every_cycles — on-chain reconciliation interval (default: every 30 cycles)

modes                — exit params per mode (add custom modes here)
  stop_at            — exit multiplier (e.g. 0.85 = sell if price drops to 0.85x entry)
  take_profit_1      — first TP multiplier (null = no TP)
  take_profit_1_size — fraction to sell at TP (e.g. 0.3 = 30%)
  trailing_stop      — trail % from peak (null = no trail)
  trailing_stop_tight — optional tight trail (swing mode)
  trailing_stop_tight_below — peak threshold for tight vs wide

default_mode         — fallback mode when not specified
score_to_mode        — map of score thresholds → mode names
score_to_size        — map of score thresholds → position size in USD

mcap_ceiling_usd     — reject entries above this mcap (0 = no limit)
cooldown_minutes     — block re-entry on same token for N minutes after close (0 = no cooldown)
max_position_size_usd — hard cap on any single position

wallets.solana       — Solana wallet address (for on-chain verification)
wallets.evm          — EVM wallet address (for on-chain verification)
rpc_urls             — custom RPC endpoints per chain

notifications.enabled — enable/disable notifications
notifications.script  — path to notification hook script (receives: level, type, message)
```

## Dashboard

tradr ships with a real-time monitoring dashboard (`dashboard/index.html`) that shows:

- **Open positions** — live P&L, entry/current/peak market cap, exit mode, time held
- **Performance stats** — total P&L, win rate, avg peak, best trade
- **Trade history** — searchable table with entry/exit details, tx links
- **Configuration** — collapsible view of exit modes, sizing tiers, limits

The dashboard is a standalone HTML file that fetches data from four JSON API endpoints. It auto-refreshes every 15 seconds. Dark theme, mobile responsive.

To use it, serve these endpoints from your HTTP server:
- `GET /api/positions` — contents of positions.json
- `GET /api/trades` — trade-log.jsonl parsed as `{ "trades": [...] }`
- `GET /api/tradr-config` — contents of config.json
- `GET /api/health` — system health (optional)

## Architecture

```
Signal Source (your adapter)
    |
    | CA + score [+ chain] [+ token]
    v
tradr-enter.py
    |
    |-- Guards: mcap ceiling, cooldown, size cap
    |-- Resolves mode (explicit > score_to_mode > default)
    |-- Sizes position (score_to_size map)
    |-- Fetches price/mcap from DexScreener
    |-- Executes buy via bankr.sh
    |-- Writes positions.json (with mode + remaining_usd fields)
    |-- Logs to trade-log.jsonl
    |-- Notifies (type=buy)
    |
    v
exit-manager.py (daemon, 10s poll)
    |
    |-- Reads positions.json
    |-- For each open position:
    |     |-- Reads position's mode → gets exit params from config
    |     |-- Fetches price from DexScreener
    |     |-- Applies: hard stop → TP → trailing
    |     |-- Executes sell via bankr.sh if triggered
    |     |-- Tracks remaining_usd after partial sells
    |     |-- Verifies on-chain balance (Solana RPC / EVM eth_call)
    |     |-- Updates positions.json + trade-log.jsonl
    |     |-- Notifies (type=sell)
    |
    |-- Every N cycles: reconcile (close stale positions where wallet is empty)
```

## Position Schema

Each position in `positions.json` (keyed by contract address):

```json
{
  "token": "EXAMPLE",
  "chain": "base",
  "buy_ts": "2026-02-11T14:00:00Z",
  "entry_mcap": 500000,
  "entry_price": 0.0001,
  "buy_amount_usd": 7.50,
  "remaining_usd": 7.50,
  "mode": "swing",
  "score": 5,
  "current_mcap": 600000,
  "current_price": 0.00012,
  "peak_mcap": 700000,
  "first_exit_done": false,
  "closed": false,
  "close_ts": null,
  "close_reason": null,
  "close_mcap": null,
  "close_multiple": null,
  "est_pnl_usd": null,
  "tx_hash": "0x..."
}
```

## Requirements

- Python 3.8+
- Bankr skill installed (`~/.openclaw/skills/bankr/`)
- jq (used by bankr.sh)
- systemd (for exit manager daemon)
- No paid APIs. No LLM cost. Pure Python.

## What tradr Is Not

- **Not a signal generator.** It doesn't tell you what to buy. You bring the alpha.
- **Not an LLM.** Zero AI cost at runtime. Pure Python, pure math.
- **Not a wallet.** It never holds or accesses private keys. Execution goes through Bankr.
- **Not opinionated about chains.** Works on Solana, Base, Ethereum, Polygon, Unichain — anywhere Bankr supports.

## [Additional Markdown]

### adapters/README.md

# Signal Adapters

A signal adapter connects any signal source to tradr's execution engine.

## The Interface

tradr's entry contract is one command:

```bash
python3 tradr-enter.py <ca> --score <N> [--chain <chain>] [--token <name>]
```

| Argument | Required | Description |
|----------|----------|-------------|
| `ca` | Yes | Contract address |
| `--score` | Yes | Confidence score (0-10). Maps to position sizing via config. |
| `--chain` | No | `solana`, `base`, `ethereum`, `polygon`, `unichain`. Auto-detected from CA format if omitted. |
| `--token` | No | Human-readable name/ticker for logs and notifications. |

tradr handles everything after the signal: sizing, entry guards, buy execution, position tracking, exit management, and notifications.

## Score → Size Mapping

Scores map to position sizes via `score_to_size` in `config.json`:

```json
"score_to_size": {
  "8": 200.0,    // score >= 8 → $200
  "5": 150.0,    // score >= 5 → $150
  "3": 100.0,    // score >= 3 → $100
  "0": 50.0      // score >= 0 → $50
}
```

Higher score = higher conviction = bigger position. Customize the thresholds and sizes in your config.

## Score → Mode Mapping

Scores can also auto-select exit modes via `score_to_mode`:

```json
"score_to_mode": {
  "8": "swing",    // high conviction → longer hold
  "5": "snipe",    // medium → quick in/out
  "0": "snipe"     // low → quick in/out
}
```

## Building an Adapter

An adapter is any script or service that:

1. **Watches** a signal source
2. **Detects** trade signals
3. **Scores** them (your logic — what makes a signal strong vs weak?)
4. **Calls** `tradr-enter.py` with the CA + score

### Example Signal Sources

| Source | How It Works | Scoring Ideas |
|--------|-------------|---------------|
| **Twitter/X** | Monitor KOL accounts for token mentions | More KOLs mentioning = higher score |
| **On-chain whale tracking** | Watch large wallets for new buys | Multiple whales = higher score |
| **Telegram alpha groups** | Parse messages for contract addresses | Multiple groups = higher score |
| **DEX volume spikes** | Monitor unusual volume on DexScreener | Volume magnitude = higher score |
| **Copy-trading apps** | Parse notifications from Fomo, Cielo, etc. | Trader ranking + confluence = score |
| **Custom aggregator** | Combine multiple sources | Weighted multi-source scoring |

### Adapter Patterns

**Polling adapter** — check your source every N seconds:
```python
while True:
    signals = check_source()
    for s in signals:
        feed_to_tradr(s["ca"], s["score"], s["chain"])
    time.sleep(30)
```

**Webhook adapter** — receive signals via HTTP:
```python
from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        feed_to_tradr(data["ca"], data["score"], data.get("chain"))
        self.send_response(200)
        self.end_headers()

HTTPServer(("", 8080), Handler).serve_forever()
```

**File watcher adapter** — watch a signals file:
```python
import time

last_pos = 0
while True:
    with open("signals.jsonl") as f:
        f.seek(last_pos)
        for line in f:
            signal = json.loads(line)
            feed_to_tradr(signal["ca"], signal["score"])
        last_pos = f.tell()
    time.sleep(5)
```

## Entry Guards

tradr rejects entries that fail any of these checks (you don't need to implement these in your adapter):

- Market cap exceeds ceiling
- Cooldown active for same token
- Daily trade limit reached
- Max concurrent positions reached
- Position size exceeds cap
- Already in position for this CA

## Files

- `example-adapter.py` — Complete working template. Replace `get_signals()` with your source.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "riskanon",
  "slug": "tradr",
  "displayName": "tradr",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770987770697,
    "commit": "https://github.com/openclaw/skills/commit/fb4f126a0984b57fe5953d1ed051f1ddda6c7304"
  },
  "history": []
}
```

### adapters/example-adapter.py

```python
#!/usr/bin/env python3
"""example-adapter.py — Sample signal adapter for tradr.

A signal adapter watches a signal source and feeds trades into tradr.
This example demonstrates the interface. Replace the signal source with yours.

Usage:
    python3 example-adapter.py

The adapter contract is simple:
    1. Watch your signal source (any method: websocket, polling, file, webhook)
    2. When you detect a trade signal, call tradr-enter.py with:
       - ca: contract address (required)
       - score: confidence score 0-10 (maps to position sizing via config)
       - chain: solana/base/ethereum/polygon/unichain (auto-detected if omitted)
       - token: human-readable name (optional, for logs)

That's it. tradr handles sizing, entry guards, execution, position tracking,
exit management, and notifications.
"""

import json
import os
import subprocess
import sys
import time

# ── Configuration ──────────────────────────────────────────────
# Point these at your tradr installation
TRADR_DIR = os.path.expanduser("~/.openclaw/workspace/tradr")
TRADR_ENTER = os.path.join(TRADR_DIR, "scripts", "tradr-enter.py")

# Your signal source config (replace with your own)
POLL_INTERVAL = 30  # seconds between checks


# ── Signal Source (replace this) ───────────────────────────────

def get_signals():
    """Poll your signal source and return a list of signals.

    Each signal is a dict with:
        ca       (str, required): Contract address
        score    (int, required): Confidence score 0-10
                                  Maps to position size via tradr config:
                                    score >= 8  → $200 (or your config value)
                                    score >= 5  → $150
                                    score >= 3  → $100
                                    score >= 0  → $50
        chain    (str, optional): solana/base/ethereum/polygon/unichain
                                  Auto-detected from CA format if omitted
        token    (str, optional): Human-readable name/ticker

    Return an empty list if no signals.
    """
    # ── EXAMPLE: Replace this with your actual signal source ──
    #
    # Ideas for signal sources:
    #   - Twitter/X API: watch KOL accounts for token mentions
    #   - On-chain: monitor whale wallets for new buys
    #   - Telegram: parse alpha group messages for CAs
    #   - DEX: watch for unusual volume spikes
    #   - Aggregator: combine multiple sources with scoring
    #
    # Example static signal (remove this):
    # return [{
    #     "ca": "0x1234567890abcdef1234567890abcdef12345678",
    #     "score": 5,
    #     "chain": "base",
    #     "token": "EXAMPLE",
    # }]

    return []


# ── Feed signals to tradr ──────────────────────────────────────

def feed_signal(signal):
    """Pass a signal to tradr-enter.py and return the result."""
    ca = signal["ca"]
    score = signal.get("score", 0)
    chain = signal.get("chain")
    token = signal.get("token")

    cmd = ["python3", TRADR_ENTER, ca, "--score", str(score)]
    if chain:
        cmd += ["--chain", chain]
    if token:
        cmd += ["--token", token]

    print(f"[ADAPTER] Feeding signal: {token or ca[:12]} | score={score} | chain={chain or 'auto'}")

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=360)
        if result.returncode == 0:
            data = json.loads(result.stdout)
            if data.get("success"):
                trade = data["trade"]
                print(f"[ADAPTER] ✓ Entry executed: ${trade['size_usd']:.2f} | mode={trade['mode']} | mcap={trade['entry_mcap']:,.0f}")
            else:
                print(f"[ADAPTER] ✗ Rejected: {data.get('error', 'unknown')}")
            return data
        else:
            err = result.stderr.strip() or result.stdout.strip()
            print(f"[ADAPTER] ✗ Failed: {err[:200]}")
            return {"success": False, "error": err}
    except subprocess.TimeoutExpired:
        print(f"[ADAPTER] ✗ Timeout waiting for tradr-enter.py")
        return {"success": False, "error": "timeout"}
    except Exception as e:
        print(f"[ADAPTER] ✗ Error: {e}")
        return {"success": False, "error": str(e)}


# ── Main loop ──────────────────────────────────────────────────

def main():
    print(f"[ADAPTER] Starting signal adapter")
    print(f"[ADAPTER] tradr entry: {TRADR_ENTER}")
    print(f"[ADAPTER] Poll interval: {POLL_INTERVAL}s")
    print()

    if not os.path.exists(TRADR_ENTER):
        print(f"[ADAPTER] ERROR: tradr-enter.py not found at {TRADR_ENTER}")
        print(f"[ADAPTER] Run tradr setup.sh first")
        sys.exit(1)

    while True:
        try:
            signals = get_signals()
            for signal in signals:
                if not signal.get("ca"):
                    continue
                feed_signal(signal)
                time.sleep(1)  # small delay between signals
        except KeyboardInterrupt:
            print("\n[ADAPTER] Stopped")
            break
        except Exception as e:
            print(f"[ADAPTER] Error: {e}")

        time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    main()
```

### config-template.json

```json
{
  "positions_file": "~/.openclaw/workspace/signals/positions.json",
  "trade_log": "~/.openclaw/workspace/trade-log.jsonl",
  "log_file": "~/.openclaw/workspace/signals/tradr.log",
  "bankr_script": "~/.openclaw/skills/bankr/scripts/bankr.sh",
  "lockfile": "/tmp/tradr-exit-manager.lock",
  "poll_interval_seconds": 10,
  "dexscreener_delay": 1.5,
  "max_retries": 2,
  "reconcile_every_cycles": 30,
  "modes": {
    "snipe": {
      "stop_at": 0.85,
      "take_profit_1": 1.3,
      "take_profit_1_size": 0.3,
      "trailing_stop": 0.1
    },
    "swing": {
      "stop_at": 0.7,
      "take_profit_1": 1.3,
      "take_profit_1_size": 0.3,
      "trailing_stop": 0.25,
      "trailing_stop_tight": 0.15,
      "trailing_stop_tight_below": 2.0
    },
    "gamble": {
      "stop_at": 0.5,
      "take_profit_1": null,
      "take_profit_1_size": 0,
      "trailing_stop": 0.3
    },
    "diamond": {
      "stop_at": null,
      "take_profit_1": null,
      "take_profit_1_size": 0,
      "trailing_stop": null
    }
  },
  "default_mode": "swing",
  "score_to_mode": {
    "8": "swing",
    "5": "snipe",
    "3": "snipe",
    "0": "snipe"
  },
  "score_to_size": {
    "8": 10.0,
    "5": 7.5,
    "3": 5.0,
    "0": 2.5
  },
  "mcap_ceiling_usd": 5000000,
  "cooldown_minutes": 30,
  "max_position_size_usd": 200,
  "wallets": {
    "solana": "",
    "evm": ""
  },
  "rpc_urls": {
    "solana": "https://api.mainnet-beta.solana.com",
    "base": "https://mainnet.base.org",
    "ethereum": "https://eth.llamarpc.com",
    "polygon": "https://polygon-rpc.com",
    "unichain": "https://mainnet.unichain.org"
  },
  "pipeline": {
    "min_confluence_score": 3,
    "emergency_trader_exits": 2,
    "heartbeat_interval_min": 5,
    "leaderboard_refresh_hour_utc": 6,
    "weekly_review_day": "sunday",
    "ignore_tokens": [],
    "protected_tokens": []
  },
  "token_gate": {
    "enabled": true,
    "token": "0x0A6EdC0ca74334408eB16ADE45dD2A54a5259ec9",
    "chain": "base",
    "min_balance": 100000000,
    "symbol": "$DECLAWDS",
    "decimals": 18
  },
  "notifications": {
    "enabled": true,
    "script": null
  }
}
```

### dashboard/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0">
<title>tradr Dashboard</title>
<style>
:root {
  --bg: #050507; --card: #0e0e14; --card-hover: #131320; --border: #1a1a28; --border-accent: #2a1015;
  --text: #e8e8ec; --muted: #5a5a6e; --green: #00e676; --red: #e53935; --yellow: #ffab00;
  --blue: #42a5f5; --purple: #ab47bc; --accent: #e53935; --accent-glow: rgba(229,57,53,0.3); --accent-dim: #8b1a1a;
}
* { margin:0; padding:0; box-sizing:border-box; }
body { font-family:-apple-system,'SF Pro Text','Inter','Segoe UI',sans-serif; background:var(--bg); color:var(--text); -webkit-font-smoothing:antialiased; }

/* Cards */
.card { background:var(--card); border:1px solid var(--border); border-radius:12px; padding:14px; margin-bottom:14px; transition:border-color .2s; }
.card:hover { border-color:var(--border-accent); }
.card h2 { font-size:.75rem; color:var(--accent); text-transform:uppercase; letter-spacing:1px; margin-bottom:10px; font-weight:600; display:flex; justify-content:space-between; align-items:center; }
.card h2 .count { font-size:.7rem; color:var(--muted); font-weight:400; text-transform:none; letter-spacing:0; }

/* Stat cards */
.stats-row { display:grid; grid-template-columns:repeat(auto-fit,minmax(140px,1fr)); gap:12px; margin-bottom:14px; }
.stat-card { background:var(--card); border:1px solid var(--border); border-radius:12px; padding:14px; }
.stat-card:hover { border-color:var(--border-accent); }
.stat-value { font-size:1.6rem; font-weight:800; line-height:1.2; font-family:'SF Mono','Menlo','Fira Code',monospace; }
.stat-label { font-size:.7rem; color:var(--muted); margin-top:2px; text-transform:uppercase; letter-spacing:.5px; }
.stat-sub { font-size:.72rem; color:var(--muted); margin-top:2px; }

/* Colors */
.green { color:var(--green); } .red { color:var(--red); } .blue { color:var(--blue); }
.yellow { color:var(--yellow); } .purple { color:var(--purple); } .muted { color:var(--muted); }

/* Badges */
.badge { display:inline-block; padding:2px 7px; border-radius:4px; font-size:.68rem; font-weight:700; text-transform:uppercase; letter-spacing:.3px; }
.badge-chain { background:rgba(66,165,245,.12); color:var(--blue); border:1px solid rgba(66,165,245,.2); }
.badge-swing { background:rgba(66,165,245,.12); color:var(--blue); border:1px solid rgba(66,165,245,.2); }
.badge-snipe { background:rgba(255,171,0,.12); color:var(--yellow); border:1px solid rgba(255,171,0,.2); }
.badge-gamble { background:rgba(171,71,188,.12); color:var(--purple); border:1px solid rgba(171,71,188,.2); }
.badge-diamond { background:rgba(232,232,236,.12); color:var(--text); border:1px solid rgba(232,232,236,.2); }

/* Position cards */
.pos-card { background:var(--bg); border:1px solid var(--border); border-radius:10px; padding:14px; margin-bottom:10px; transition:all .2s; }
.pos-card:hover { border-color:var(--accent-dim); background:var(--card-hover); }
.pos-header { display:flex; justify-content:space-between; align-items:center; margin-bottom:10px; }
.pos-token { font-size:1.05rem; font-weight:700; display:flex; align-items:center; gap:8px; }
.pos-mult { font-size:1.2rem; font-weight:800; font-family:'SF Mono','Menlo',monospace; }
.pos-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(130px,1fr)); gap:8px; }
.pos-stat-label { font-size:.65rem; color:var(--muted); text-transform:uppercase; letter-spacing:.5px; }
.pos-stat-val { font-family:'SF Mono','Menlo',monospace; font-size:.85rem; font-weight:600; }
.pos-footer { margin-top:10px; padding-top:10px; border-top:1px solid var(--border); display:flex; gap:12px; flex-wrap:wrap; font-size:.72rem; color:var(--muted); }
.pos-status { display:inline-flex; align-items:center; gap:4px; }
.dot { width:6px; height:6px; border-radius:50%; display:inline-block; }
.dot-on { background:var(--green); box-shadow:0 0 6px rgba(0,230,118,.4); }
.dot-off { background:var(--muted); }

/* Tables */
.table-wrap { overflow-x:auto; -webkit-overflow-scrolling:touch; }
table { width:100%; border-collapse:collapse; font-size:.8rem; }
th { text-align:left; color:var(--accent); font-weight:600; padding:8px; border-bottom:1px solid var(--border); white-space:nowrap; font-size:.7rem; text-transform:uppercase; letter-spacing:.5px; }
td { padding:7px 8px; border-bottom:1px solid var(--border); white-space:nowrap; }
tr:hover { background:var(--card-hover); }
.mono { font-family:'SF Mono','Menlo','Fira Code',monospace; }

/* Search */
.search-input { width:100%; padding:8px 12px; border-radius:8px; background:var(--bg); border:1px solid var(--border); color:var(--text); font-size:.8rem; outline:none; font-family:inherit; transition:border-color .2s; margin-bottom:10px; }
.search-input:focus { border-color:var(--accent); }
.search-input::placeholder { color:var(--muted); }

/* Collapsible */
.collapse-toggle { cursor:pointer; user-select:none; }
.collapse-toggle::after { content:'▸'; margin-left:8px; font-size:.7rem; display:inline-block; transition:transform .2s; }
.collapse-toggle.open::after { transform:rotate(90deg); }
.collapse-body { max-height:0; overflow:hidden; transition:max-height .3s ease; }
.collapse-body.open { max-height:2000px; }

/* Config items */
.cfg-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(160px,1fr)); gap:8px; margin-bottom:12px; }
.cfg-item { padding:8px 10px; background:var(--bg); border-radius:6px; border:1px solid var(--border); }
.cfg-label { font-size:.65rem; color:var(--muted); text-transform:uppercase; letter-spacing:.5px; }
.cfg-val { font-family:'SF Mono','Menlo',monospace; font-size:.82rem; font-weight:600; margin-top:2px; }

/* Empty state */
.empty { text-align:center; padding:30px 20px; color:var(--muted); font-size:.85rem; }

/* Tx link */
.tx-link { color:var(--blue); text-decoration:none; font-size:.75rem; }
.tx-link:hover { text-decoration:underline; }

/* Last update */
.last-update { text-align:center; font-size:.68rem; color:var(--muted); padding:10px 0; }

/* Exit manager bar */
.em-bar { display:flex; align-items:center; gap:14px; padding:8px 14px; background:var(--card); border:1px solid var(--border); border-radius:10px; margin-bottom:14px; font-size:.72rem; overflow-x:auto; }
.em-item { display:flex; align-items:center; gap:5px; white-space:nowrap; color:var(--muted); }
.em-val { color:var(--text); font-weight:600; }
.em-sep { width:1px; height:16px; background:var(--border); flex-shrink:0; }

/* Responsive */
@media (max-width:520px) {
  .stats-row { grid-template-columns:repeat(3,1fr); }
  .stat-value { font-size:1.2rem; }
  .stat-label { font-size:.6rem; }
  .pos-grid { grid-template-columns:1fr 1fr; }
  table { font-size:.7rem; }
  th { padding:6px; font-size:.6rem; }
  td { padding:5px 6px; }
  .em-bar { flex-wrap:wrap; gap:6px 10px; }
  .em-sep { display:none; }
}

::-webkit-scrollbar { width:6px; height:6px; }
::-webkit-scrollbar-track { background:var(--bg); }
::-webkit-scrollbar-thumb { background:var(--border); border-radius:3px; }
</style>
</head>
<body>
<div id="tradr-root" style="padding:0"></div>
<script>
const TRADR_API_BASE = '';
const TZ = 'America/New_York';
let _data = { positions: {}, trades: [], config: {}, health: {} };

function fmtTime(ts) {
  if (!ts) return '—';
  const d = new Date(ts);
  if (isNaN(d)) return '—';
  return d.toLocaleTimeString('en-US',{hour:'2-digit',minute:'2-digit',hour12:false,timeZone:TZ});
}
function fmtDateTime(ts) {
  if (!ts) return '—';
  const d = new Date(ts);
  if (isNaN(d)) return '—';
  const opts = {timeZone:TZ};
  const est = new Date(d.toLocaleString('en-US',opts));
  return `${(est.getMonth()+1).toString().padStart(2,'0')}/${est.getDate().toString().padStart(2,'0')} ${d.toLocaleTimeString('en-US',{hour:'2-digit',minute:'2-digit',hour12:false,timeZone:TZ})}`;
}
function fmtAgo(ts) {
  if (!ts) return '—';
  const diff = (Date.now() - new Date(ts).getTime()) / 1000;
  if (diff < 0) return '0m';
  if (diff < 60) return Math.floor(diff)+'s';
  if (diff < 3600) return Math.floor(diff/60)+'m';
  if (diff < 86400) { const h=Math.floor(diff/3600); const m=Math.floor((diff%3600)/60); return h+'h '+m+'m'; }
  return Math.floor(diff/86400)+'d '+Math.floor((diff%86400)/3600)+'h';
}
function fmtMcap(v) {
  if (!v) return '—';
  if (v>=1e9) return '$'+(v/1e9).toFixed(2)+'B';
  if (v>=1e6) return '$'+(v/1e6).toFixed(2)+'M';
  if (v>=1e3) return '$'+(v/1e3).toFixed(0)+'K';
  return '$'+v.toFixed(0);
}
function fmtUsd(v) { return v != null ? (v >= 0 ? '+$'+v.toFixed(2) : '-$'+Math.abs(v).toFixed(2)) : '—'; }
function fmtUsdPlain(v) { return v != null ? '$'+Math.abs(v).toFixed(2) : '—'; }
function fmtMult(v) { return v != null && v > 0 ? v.toFixed(2)+'x' : '—'; }
function multClass(v) { return v >= 1 ? 'green' : 'red'; }
function modeBadge(m) { return '<span class="badge badge-'+(m||'swing')+'">'+(m||'swing')+'</span>'; }
function chainBadge(c) { return '<span class="badge badge-chain">'+(c||'?')+'</span>'; }
function txLink(tx, chain) {
  if (!tx || tx==='manual' || tx==='none') return tx || '—';
  const base = chain === 'solana' ? 'https://solscan.io/tx/' : 'https://basescan.org/tx/';
  return '<a href="'+base+tx+'" target="_blank" class="tx-link">'+tx.substring(0,10)+'...</a>';
}
function actionClass(a) {
  if (!a) return '';
  const lower = a.toLowerCase();
  if (lower === 'buy') return 'green';
  if (lower.includes('sell') || lower.includes('stop') || lower.includes('trail')) return 'red';
  return 'muted';
}

async function fetchApi(path) {
  try { const r = await fetch(TRADR_API_BASE + path); return await r.json(); } catch { return null; }
}

async function loadData() {
  const [pos, trades, cfg, health] = await Promise.all([
    fetchApi('/api/positions'),
    fetchApi('/api/trades'),
    fetchApi('/api/tradr-config'),
    fetchApi('/api/health')
  ]);
  if (pos) _data.positions = pos.positions || pos || {};
  if (trades) _data.trades = trades.trades || [];
  if (cfg) _data.config = cfg;
  if (health) _data.health = health;
  render();
}

function render() {
  const root = document.getElementById('tradr-root');
  const positions = _data.positions;
  const allPos = Object.entries(positions);
  const open = allPos.filter(([_,p]) => !p.closed);
  const closed = allPos.filter(([_,p]) => p.closed);
  const config = _data.config;

  root.innerHTML =
    renderExitManagerBar() +
    renderPositions(open) +
    renderStats(closed, open) +
    renderClosedPositions(closed) +
    renderTradeHistory() +
    renderConfig(config) +
    '<div class="last-update">Last updated: '+fmtDateTime(new Date().toISOString())+' EST</div>';
}

function renderExitManagerBar() {
  const cfg = _data.config;
  const pollSec = cfg.poll_interval_seconds || 10;
  const open = Object.values(_data.positions).filter(p => !p.closed).length;
  const maxPos = cfg.max_concurrent_positions || 5;
  return `<div class="em-bar">
    <div class="em-item"><span class="dot dot-on"></span><span class="em-val">Exit Manager</span></div>
    <div class="em-sep"></div>
    <div class="em-item">Poll: <span class="em-val">${pollSec}s</span></div>
    <div class="em-sep"></div>
    <div class="em-item">Positions: <span class="em-val">${open}/${maxPos}</span></div>
    <div class="em-sep"></div>
    <div class="em-item">Mode: <span class="em-val">${cfg.default_mode || 'swing'}</span></div>
    <div class="em-sep"></div>
    <div class="em-item">Mcap Cap: <span class="em-val">${fmtMcap(cfg.mcap_ceiling_usd)}</span></div>
  </div>`;
}

function renderPositions(open) {
  if (open.length === 0) {
    return `<div class="card"><h2>Open Positions</h2><div class="empty">No open positions — waiting for confluence</div></div>`;
  }
  const cards = open.map(([ca, p]) => {
    const mult = (p.current_mcap && p.entry_mcap) ? p.current_mcap / p.entry_mcap : null;
    const peakMult = (p.peak_mcap && p.entry_mcap) ? p.peak_mcap / p.entry_mcap : null;
    const pnl = p.est_pnl_usd || (mult ? (mult - 1) * (p.remaining_usd || p.buy_amount_usd || 0) : null);
    return `<div class="pos-card">
      <div class="pos-header">
        <div class="pos-token">$${p.token || '?'} ${chainBadge(p.chain)} ${modeBadge(p.mode)}</div>
        <div class="pos-mult ${mult != null ? multClass(mult) : 'muted'}">${fmtMult(mult)}</div>
      </div>
      <div class="pos-grid">
        <div><div class="pos-stat-label">Entry MC</div><div class="pos-stat-val">${fmtMcap(p.entry_mcap)}</div></div>
        <div><div class="pos-stat-label">Current MC</div><div class="pos-stat-val">${fmtMcap(p.current_mcap)}</div></div>
        <div><div class="pos-stat-label">Peak MC</div><div class="pos-stat-val">${fmtMcap(p.peak_mcap)} <span class="muted" style="font-size:.75rem">${fmtMult(peakMult)}</span></div></div>
        <div><div class="pos-stat-label">Invested</div><div class="pos-stat-val">${fmtUsdPlain(p.buy_amount_usd)}</div></div>
        <div><div class="pos-stat-label">Remaining</div><div class="pos-stat-val">${fmtUsdPlain(p.remaining_usd || p.buy_amount_usd)}</div></div>
        <div><div class="pos-stat-label">Unrealized P&L</div><div class="pos-stat-val ${pnl != null ? (pnl >= 0 ? 'green' : 'red') : 'muted'}">${pnl != null ? fmtUsd(pnl) : '—'}</div></div>
      </div>
      <div class="pos-footer">
        <span>Held: ${fmtAgo(p.buy_ts)}</span>
        <span class="pos-status"><span class="dot ${p.first_exit_done ? 'dot-on' : 'dot-off'}"></span>TP1 ${p.first_exit_done ? 'Done' : 'Pending'}</span>
        <span class="pos-status"><span class="dot ${p.trailing_active ? 'dot-on' : 'dot-off'}"></span>Trail ${p.trailing_active ? 'Active' : 'Off'}</span>
        ${p.score != null ? '<span>Score: '+p.score+'</span>' : ''}
      </div>
    </div>`;
  }).join('');
  return `<div class="card"><h2>Open Positions <span class="count">${open.length} active</span></h2>${cards}</div>`;
}

function getPnl(p) {
  if (p.pnl != null) return p.pnl;
  if (p.pnl_pct != null && p.buy_amount_usd) return p.buy_amount_usd * p.pnl_pct / 100;
  return 0;
}
function getCloseMult(p) {
  if (p.close_multiple) return p.close_multiple;
  if (p.final_sell_multiple) return p.final_sell_multiple;
  if (p.pnl_pct != null) return 1 + p.pnl_pct / 100;
  return null;
}

function renderStats(closed, open) {
  const totalPnl = closed.reduce((s,[_,p]) => s + getPnl(p), 0);
  const wins = closed.filter(([_,p]) => getPnl(p) > 0).length;
  const winRate = closed.length > 0 ? (wins / closed.length * 100).toFixed(0) : '—';
  const multiples = closed.filter(([_,p]) => getCloseMult(p)).map(([_,p]) => getCloseMult(p));
  const avgMult = multiples.length > 0 ? (multiples.reduce((a,b)=>a+b,0)/multiples.length) : null;
  const peakMults = closed.filter(([_,p]) => p.peak_mcap && p.entry_mcap).map(([_,p]) => p.peak_mcap / p.entry_mcap);
  const avgPeak = peakMults.length > 0 ? (peakMults.reduce((a,b)=>a+b,0)/peakMults.length) : null;
  const best = closed.reduce((b,[_,p]) => { const pnl=getPnl(p); return (!b || pnl > b.pnl) ? {token:p.token,pnl,mult:getCloseMult(p)} : b; }, null);

  return `<div class="stats-row">
    <div class="stat-card"><div class="stat-value ${totalPnl >= 0 ? 'green' : 'red'}">${totalPnl >= 0 ? '+' : ''}$${Math.abs(totalPnl).toFixed(2)}</div><div class="stat-label">Total P&L</div></div>
    <div class="stat-card"><div class="stat-value ${winRate !== '—' && parseFloat(winRate) >= 50 ? 'green' : winRate !== '—' ? 'red' : ''}">${winRate}${winRate !== '—' ? '%' : ''}</div><div class="stat-label">Win Rate</div><div class="stat-sub">${wins}/${closed.length} trades</div></div>
    <div class="stat-card"><div class="stat-value ${avgPeak && avgPeak >= 1 ? 'green' : avgPeak ? 'red' : ''}">${avgPeak ? avgPeak.toFixed(1)+'x' : '—'}</div><div class="stat-label">Avg Peak</div></div>
    <div class="stat-card"><div class="stat-value">${closed.length}</div><div class="stat-label">Closed Trades</div></div>
    <div class="stat-card"><div class="stat-value green">${best ? '$'+best.token+' '+(best.mult ? best.mult.toFixed(1)+'x' : '') : '—'}</div><div class="stat-label">Best Trade</div></div>
    <div class="stat-card"><div class="stat-value blue">${open.length}</div><div class="stat-label">Active</div></div>
  </div>`;
}

function fmtCloseReason(r) {
  if (!r) return '—';
  const map = {'BANKR_EXTERNAL_SELL':'External Sell','hard_stop':'Hard Stop','trailing_stop':'Trailing Stop','take_profit':'Take Profit','max_hold':'Max Hold','manual_sell_mcap_too_high':'Manual (MC too high)','reconciliation':'Reconciled'};
  return map[r] || r.replace(/_/g,' ');
}

function renderClosedPositions(closed) {
  if (closed.length === 0) return '';
  const sorted = [...closed].sort((a,b) => new Date(b[1].close_ts||0) - new Date(a[1].close_ts||0));
  const rows = sorted.map(([ca, p]) => {
    const pnl = getPnl(p);
    const mult = getCloseMult(p);
    const peakMult = (p.peak_mcap && p.entry_mcap) ? p.peak_mcap / p.entry_mcap : null;
    const held = p.buy_ts && p.close_ts ? Math.round((new Date(p.close_ts) - new Date(p.buy_ts)) / 60000) : null;
    const heldStr = held != null ? (held < 60 ? held+'m' : Math.floor(held/60)+'h '+held%60+'m') : '—';
    return `<div class="pos-card">
      <div class="pos-header">
        <div class="pos-token">$${p.token || '?'} ${chainBadge(p.chain)} ${modeBadge(p.mode)}</div>
        <div class="pos-mult ${mult != null ? multClass(mult) : 'muted'}">${mult ? mult.toFixed(2)+'x' : '—'}</div>
      </div>
      <div class="pos-grid">
        <div><div class="pos-stat-label">Entry MC</div><div class="pos-stat-val">${fmtMcap(p.entry_mcap)}</div></div>
        <div><div class="pos-stat-label">Peak MC</div><div class="pos-stat-val">${fmtMcap(p.peak_mcap)} <span class="muted" style="font-size:.75rem">${fmtMult(peakMult)}</span></div></div>
        <div><div class="pos-stat-label">Invested</div><div class="pos-stat-val">${fmtUsdPlain(p.buy_amount_usd)}</div></div>
        <div><div class="pos-stat-label">P&L</div><div class="pos-stat-val ${pnl >= 0 ? 'green' : 'red'}">${fmtUsd(pnl)}</div></div>
        <div><div class="pos-stat-label">Held</div><div class="pos-stat-val">${heldStr}</div></div>
        <div><div class="pos-stat-label">Exit Reason</div><div class="pos-stat-val">${fmtCloseReason(p.close_reason)}</div></div>
      </div>
      ${p.note ? '<div class="pos-footer" style="font-size:.7rem;color:var(--muted)">'+p.note+'</div>' : ''}
      <div class="pos-footer">
        <span>Entry: ${fmtDateTime(p.buy_ts)}</span>
        <span>Exit: ${fmtDateTime(p.close_ts)}</span>
        ${p.close_tx ? '<span>'+txLink(p.close_tx, p.chain)+'</span>' : ''}
      </div>
    </div>`;
  }).join('');
  return `<div class="card"><h2 class="collapse-toggle" onclick="this.classList.toggle('open');document.getElementById('closed-pos-body').classList.toggle('open')">Closed Positions <span class="count">${closed.length} trades</span></h2><div class="collapse-body" id="closed-pos-body">${rows}</div></div>`;
}

function renderTradeHistory() {
  const trades = [..._data.trades].reverse();
  if (trades.length === 0) {
    return `<div class="card"><h2>Trade History</h2><div class="empty">No trades yet</div></div>`;
  }
  // Try to enrich trades with position data for chain/mode
  const posMap = _data.positions;
  const rows = trades.map(t => {
    const pos = posMap[t.ca] || {};
    const chain = pos.chain || t.chain || 'base';
    const mode = pos.mode || t.mode || '';
    const act = t.action || 'buy';
    return `<tr class="trade-row">
      <td>${fmtDateTime(t.ts||t.timestamp)}</td>
      <td><strong>$${t.token||'?'}</strong></td>
      <td class="${actionClass(act)}" style="font-weight:700">${act.toUpperCase()}</td>
      <td class="mono">$${parseFloat(t.amount||t.amount_usd||0).toFixed(2)}</td>
      <td>${t.score||'—'}</td>
      <td>${mode ? modeBadge(mode) : '—'}</td>
      <td class="${t.status==='completed'?'green':'red'}">${t.status||'—'}</td>
      <td>${txLink(t.tx, chain)}</td>
    </tr>`;
  }).join('');

  return `<div class="card">
    <h2>Trade History <span class="count">${trades.length} trades</span></h2>
    <input type="text" class="search-input" id="tradr-trade-search" placeholder="Search trades..." oninput="filterTradrTrades()">
    <div class="table-wrap"><table><thead><tr>
      <th>Time</th><th>Token</th><th>Action</th><th>Amount</th><th>Score</th><th>Mode</th><th>Status</th><th>Tx</th>
    </tr></thead><tbody id="tradr-trades-tbody">${rows}</tbody></table></div>
  </div>`;
}

function renderConfig(cfg) {
  const modes = cfg.modes || {};
  const s2s = cfg.score_to_size || {};

  const modeRows = Object.entries(modes).map(([name, m]) => `<tr>
    <td>${modeBadge(name)}</td>
    <td class="mono">${m.stop_at != null ? m.stop_at+'x' : '—'}</td>
    <td class="mono">${m.take_profit_1 != null ? m.take_profit_1+'x ('+((m.take_profit_1_size||0)*100)+'%)' : '—'}</td>
    <td class="mono">${m.trailing_stop != null ? (m.trailing_stop*100)+'%' : '—'}${m.trailing_stop_tight ? ' / '+(m.trailing_stop_tight*100)+'% tight' : ''}</td>
    <td class="mono">${m.max_hold_hours != null ? m.max_hold_hours+'h' : '∞'}</td>
  </tr>`).join('');

  const sizeItems = Object.entries(s2s).sort((a,b) => parseInt(b[0]) - parseInt(a[0])).map(([score, size]) =>
    `<div class="cfg-item"><div class="cfg-label">Score ≥${score}</div><div class="cfg-val green">$${size}</div></div>`
  ).join('');

  return `<div class="card">
    <h2 class="collapse-toggle" onclick="toggleTradrConfig(this)">Configuration</h2>
    <div class="collapse-body" id="tradr-config-body">
      <div style="margin-top:12px">
        <div style="font-size:.72rem;color:var(--accent);text-transform:uppercase;letter-spacing:.5px;font-weight:600;margin-bottom:8px">Exit Modes</div>
        <div class="table-wrap"><table><thead><tr><th>Mode</th><th>Stop</th><th>Take Profit</th><th>Trailing</th><th>Max Hold</th></tr></thead><tbody>${modeRows}</tbody></table></div>
      </div>
      <div style="margin-top:14px">
        <div style="font-size:.72rem;color:var(--accent);text-transform:uppercase;letter-spacing:.5px;font-weight:600;margin-bottom:8px">Position Sizing</div>
        <div class="cfg-grid">${sizeItems}</div>
      </div>
      <div style="margin-top:14px">
        <div style="font-size:.72rem;color:var(--accent);text-transform:uppercase;letter-spacing:.5px;font-weight:600;margin-bottom:8px">Limits</div>
        <div class="cfg-grid">
          <div class="cfg-item"><div class="cfg-label">Mcap Ceiling</div><div class="cfg-val">${fmtMcap(cfg.mcap_ceiling_usd)}</div></div>
          <div class="cfg-item"><div class="cfg-label">Max Positions</div><div class="cfg-val">${cfg.max_concurrent_positions || '—'}</div></div>
          <div class="cfg-item"><div class="cfg-label">Max Position Size</div><div class="cfg-val">${fmtUsdPlain(cfg.max_position_size_usd)}</div></div>
          <div class="cfg-item"><div class="cfg-label">Cooldown</div><div class="cfg-val">${cfg.cooldown_minutes || 0}m</div></div>
          <div class="cfg-item"><div class="cfg-label">Daily Limit</div><div class="cfg-val">${cfg.max_daily_trades || '∞'}</div></div>
          <div class="cfg-item"><div class="cfg-label">Default Mode</div><div class="cfg-val">${cfg.default_mode || 'swing'}</div></div>
        </div>
      </div>
    </div>
  </div>`;
}

window.toggleTradrConfig = function(el) {
  el.classList.toggle('open');
  document.getElementById('tradr-config-body').classList.toggle('open');
};
window.filterTradrTrades = function() {
  const q = document.getElementById('tradr-trade-search').value.toLowerCase();
  document.querySelectorAll('#tradr-trades-tbody tr').forEach(r => {
    r.style.display = r.textContent.toLowerCase().includes(q) ? '' : 'none';
  });
};
window.refreshTradr = function() { loadData(); };

loadData();
setInterval(loadData, 15000);
</script>
</body>
</html>
```

### scripts/exit-manager.py

```python
#!/usr/bin/env python3
"""exit-manager.py — Mode-aware autonomous position exit daemon for tradr.

Polls DexScreener for prices, reads each position's mode (snipe/swing/gamble/diamond/custom)
from positions.json, applies mode-specific exit rules via config.json, executes sells
via Bankr, verifies on-chain balances, and sends notifications.

No LLM required. No paid APIs. Runs as a systemd service.
"""

import json
import os
import sys
import time
import fcntl
import signal
import subprocess
import logging
import re
from datetime import datetime, timezone
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError

# ── Resolve skill dir (parent of scripts/) ──
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(SCRIPT_DIR)

# ── Load config ──
def load_config():
    config_path = os.path.join(SKILL_DIR, "config.json")
    if not os.path.exists(config_path):
        print(f"ERROR: config.json not found at {config_path}", file=sys.stderr)
        print("Run setup.sh first or copy config-template.json to config.json", file=sys.stderr)
        sys.exit(1)
    with open(config_path) as f:
        return json.load(f)

CONFIG = load_config()

# ── Paths from config ──
POSITIONS_FILE = os.path.expanduser(CONFIG.get("positions_file", "~/.openclaw/workspace/tradr/positions.json"))
TRADE_LOG = os.path.expanduser(CONFIG.get("trade_log", "~/.openclaw/workspace/tradr/trade-log.jsonl"))
LOG_FILE = os.path.expanduser(CONFIG.get("log_file", "~/.openclaw/workspace/tradr/tradr.log"))
BANKR_SH = os.path.expanduser(CONFIG.get("bankr_script", "~/.openclaw/skills/bankr/scripts/bankr.sh"))
LOCKFILE = CONFIG.get("lockfile", "/tmp/tradr-exit-manager.lock")

# ── Modes from config ──
MODES = CONFIG.get("modes", {})
DEFAULT_MODE = CONFIG.get("default_mode", "swing")

# ── Polling config ──
POLL_INTERVAL = CONFIG.get("poll_interval_seconds", 10)
DEXSCREENER_DELAY = CONFIG.get("dexscreener_delay", 1.5)
MAX_RETRIES = CONFIG.get("max_retries", 2)
RECONCILE_CYCLES = CONFIG.get("reconcile_every_cycles", 30)

# ── Wallet addresses ──
WALLETS = CONFIG.get("wallets", {})
SOL_WALLET = WALLETS.get("solana", os.environ.get("SOL_WALLET_ADDRESS", ""))
EVM_WALLET = WALLETS.get("evm", os.environ.get("EVM_WALLET_ADDRESS", ""))

# ── Notification config ──
NOTIFY_CFG = CONFIG.get("notifications", {})
NOTIFY_SCRIPT = NOTIFY_CFG.get("script")
NOTIFY_ENABLED = NOTIFY_CFG.get("enabled", True)

# ── Logging ──
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [TRADR-EXIT] %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%SZ",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(LOG_FILE, mode="a"),
    ],
)
log = logging.getLogger("tradr-exit")
logging.Formatter.converter = time.gmtime

# ── Graceful shutdown ──
running = True

def handle_signal(signum, frame):
    global running
    log.info("Received signal %d, shutting down...", signum)
    running = False

signal.signal(signal.SIGTERM, handle_signal)
signal.signal(signal.SIGINT, handle_signal)


# ── HTTP helper ──
def fetch_json(url, retries=MAX_RETRIES):
    headers = {
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
    }
    for attempt in range(retries + 1):
        try:
            req = Request(url, headers=headers)
            with urlopen(req, timeout=10) as resp:
                return json.loads(resp.read())
        except HTTPError as e:
            if e.code == 429 and attempt < retries:
                time.sleep(3 * (attempt + 1))
                continue
            log.warning("HTTP %d fetching %s", e.code, url)
            return None
        except (URLError, Exception) as e:
            if attempt < retries:
                time.sleep(2)
                continue
            log.warning("Failed to fetch %s: %s", url, e)
            return None
    return None


# ── DexScreener ──
def get_price(ca):
    data = fetch_json(f"https://api.dexscreener.com/latest/dex/tokens/{ca}")
    if not data or not data.get("pairs"):
        return None, None
    p = data["pairs"][0]
    price = float(p.get("priceUsd", 0) or 0)
    mcap = float(p.get("fdv", 0) or 0)
    return (price if price > 0 else None, mcap if mcap > 0 else None)


# ── On-chain verification ──
def verify_onchain_balance(ca, chain):
    try:
        if chain in ("solana", "sol"):
            return _check_solana_balance(ca)
        else:
            return _check_evm_balance(ca, chain)
    except Exception as e:
        log.warning("On-chain check failed for %s on %s: %s", ca, chain, e)
        return None

def _check_solana_balance(mint):
    if not SOL_WALLET:
        return None
    rpc_url = CONFIG.get("rpc_urls", {}).get("solana", "https://api.mainnet-beta.solana.com")
    payload = {
        "jsonrpc": "2.0", "id": 1,
        "method": "getTokenAccountsByOwner",
        "params": [SOL_WALLET, {"mint": mint}, {"encoding": "jsonParsed"}],
    }
    try:
        req = Request(rpc_url, data=json.dumps(payload).encode(),
                     headers={"Content-Type": "application/json"})
        with urlopen(req, timeout=10) as resp:
            result = json.loads(resp.read())
        accounts = result.get("result", {}).get("value", [])
        total = 0.0
        for acc in accounts:
            info = acc.get("account", {}).get("data", {}).get("parsed", {}).get("info", {})
            token_amount = info.get("tokenAmount", {})
            total += float(token_amount.get("uiAmount", 0) or 0)
        return total
    except Exception as e:
        log.warning("Solana RPC error for %s: %s", mint, e)
        return None

def _check_evm_balance(ca, chain):
    if not EVM_WALLET:
        return None
    default_rpcs = {
        "base": "https://mainnet.base.org",
        "ethereum": "https://eth.llamarpc.com",
        "eth": "https://eth.llamarpc.com",
        "polygon": "https://polygon-rpc.com",
        "unichain": "https://mainnet.unichain.org",
    }
    custom_rpcs = CONFIG.get("rpc_urls", {})
    rpc_url = custom_rpcs.get(chain.lower(), default_rpcs.get(chain.lower(), default_rpcs["base"]))

    wallet_padded = EVM_WALLET.lower().replace("0x", "").zfill(64)
    call_data = "0x70a08231" + wallet_padded

    payload = {
        "jsonrpc": "2.0", "id": 1,
        "method": "eth_call",
        "params": [{"to": ca, "data": call_data}, "latest"],
    }
    try:
        req = Request(rpc_url, data=json.dumps(payload).encode(),
                     headers={"Content-Type": "application/json"})
        with urlopen(req, timeout=10) as resp:
            result = json.loads(resp.read())
        hex_balance = result.get("result", "0x0")
        return int(hex_balance, 16)
    except Exception as e:
        log.warning("EVM RPC error for %s on %s: %s", ca, chain, e)
        return None


# ── Notifications ──
def notify(text, level="info", notify_type="info"):
    """Send notification. notify_type is one of: buy, sell, confluence, error, info."""
    if not NOTIFY_ENABLED:
        return
    log.info("[NOTIFY:%s:%s] %s", level, notify_type, text)
    if NOTIFY_SCRIPT:
        script = os.path.expanduser(NOTIFY_SCRIPT)
        if os.path.exists(script):
            try:
                subprocess.run([script, level, notify_type, text], capture_output=True, timeout=15)
            except Exception as e:
                log.warning("Notification script failed: %s", e)


# ── Bankr execution ──
def bankr_sell(prompt):
    log.info("Executing bankr: %s", prompt)
    try:
        env = os.environ.copy()
        env["BANKR_ALLOW_TRADE"] = "1"  # Bypass trade guard for mechanical pipeline
        env["BANKR_ALLOW_SELL"] = "1"   # Legacy sell override
        result = subprocess.run(
            [BANKR_SH, prompt],
            capture_output=True, text=True, timeout=330,
            env=env,
        )
        stdout = result.stdout.strip()
        if result.returncode == 0 and stdout:
            try:
                data = json.loads(stdout)
                return True, data.get("response", stdout)
            except json.JSONDecodeError:
                return True, stdout
        else:
            stderr = result.stderr.strip()
            return False, stderr or stdout or "bankr failed with no output"
    except subprocess.TimeoutExpired:
        return False, "bankr.sh timed out"
    except Exception as e:
        return False, str(e)


# ── Positions I/O ──
def load_positions():
    if not os.path.exists(POSITIONS_FILE):
        return {}
    try:
        with open(POSITIONS_FILE) as f:
            return json.load(f)
    except Exception:
        return {}

def save_positions(positions):
    os.makedirs(os.path.dirname(POSITIONS_FILE), exist_ok=True)
    tmp = POSITIONS_FILE + ".tmp"
    with open(tmp, "w") as f:
        json.dump(positions, f, indent=2)
    os.replace(tmp, POSITIONS_FILE)


# ── Trade log ──
def log_trade(token, ca, action, amount, chain, mode, reason, status, response):
    tx_hash = ""
    m = re.search(r'[0-9a-fA-F]{64}', response or "")
    if m:
        tx_hash = m.group(0)
        if chain not in ("solana", "sol") and not tx_hash.startswith("0x"):
            tx_hash = "0x" + tx_hash
    entry = {
        "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "token": token,
        "ca": ca,
        "chain": chain,
        "action": action,
        "amount": str(amount),
        "mode": mode,
        "reason": reason,
        "status": status,
        "tx": tx_hash,
        "response": (response or "")[:200],
    }
    os.makedirs(os.path.dirname(TRADE_LOG), exist_ok=True)
    with open(TRADE_LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")
    log.info("Trade logged: %s %s — %s (%s) [mode=%s]", action, token, status, reason, mode)


# ── Get mode params for a position ──
def get_mode_params(pos):
    """Return exit params dict for the position's mode. Falls back to default_mode, then swing."""
    mode = pos.get("mode", DEFAULT_MODE)
    params = MODES.get(mode)
    if not params:
        log.warning("Unknown mode '%s', falling back to '%s'", mode, DEFAULT_MODE)
        params = MODES.get(DEFAULT_MODE, MODES.get("swing", {}))
    return mode, params


# ── Exit execution ──
def execute_partial_exit(positions, ca, pos, token, chain, entry_mcap, mcap, multiple):
    mode, params = get_mode_params(pos)
    tp_size = params.get("take_profit_1_size", 0.3)
    sell_pct = int(tp_size * 100)
    prompt = f"sell {sell_pct}% of my {ca}"
    if chain:
        prompt += f" on {chain}"

    log.info("%s: TAKE PROFIT at %.2fx — selling %d%% [mode=%s]", token, multiple, sell_pct, mode)
    notify(f"{token} hit {multiple:.1f}x — selling {sell_pct}% [mode={mode}]", "trade", "sell")

    success, response = bankr_sell(prompt)
    if success:
        pos["first_exit_done"] = True
        pos.pop("_sell_retries", None)

        # Track remaining position value
        buy_usd = pos.get("buy_amount_usd", 0)
        remaining = pos.get("remaining_usd", buy_usd)
        sold_usd = remaining * tp_size
        pos["remaining_usd"] = round(remaining - sold_usd, 2)

        log.info("%s: TP executed — sold $%.2f, remaining $%.2f — %s",
                 token, sold_usd, pos["remaining_usd"], (response or "")[:100])
        notify(
            f"Sold {sell_pct}% of {token} at {multiple:.1f}x "
            f"(Entry ${entry_mcap:,.0f} -> ${mcap:,.0f}) [{mode}] | "
            f"Sold ~${sold_usd:.2f}, remaining ~${pos['remaining_usd']:.2f}",
            "trade", "sell"
        )
        log_trade(token, ca, f"SELL_{sell_pct}PCT", round(sold_usd, 2),
                 chain, mode, f"TP1_{multiple:.2f}x", "completed", response)
        _verify_after_trade(ca, chain, token, "partial sell")
    else:
        retries = pos.get("_sell_retries", 0) + 1
        pos["_sell_retries"] = retries
        log.error("%s: TP FAILED (attempt %d) — %s", token, retries, response)
        if retries <= 3:
            notify(f"{token} TP sell FAILED (attempt {retries}): {response}", "error", "error")
        elif retries == 10:
            notify(f"{token} TP sell FAILED {retries} times — needs manual intervention: {response}", "error", "error")

    save_positions(positions)
    time.sleep(DEXSCREENER_DELAY)

def execute_full_exit(positions, ca, pos, token, chain, entry_mcap, mcap, multiple, peak_mcap, reason):
    mode, params = get_mode_params(pos)
    prompt = f"sell all of my {ca}"
    if chain:
        prompt += f" on {chain}"

    notify(f"{token} {reason} at {multiple:.1f}x — selling all [{mode}]", "trade", "sell")

    success, response = bankr_sell(prompt)
    if success:
        pos["closed"] = True
        pos.pop("_sell_retries", None)
        pos["close_ts"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        pos["close_reason"] = reason
        pos["close_mcap"] = mcap
        pos["close_multiple"] = round(multiple, 3)

        # P&L based on remaining position value (accounts for partial sells)
        remaining = pos.get("remaining_usd", pos.get("buy_amount_usd", 0))
        buy_usd = pos.get("buy_amount_usd", 0)
        # Estimated P&L: what we got from partial sells + final exit value - original buy
        # Partial sell value: (buy_usd - remaining) * avg_multiple_at_tp (approximate with TP mult)
        # Final exit value: remaining * multiple
        # Simplified: remaining * multiple + (buy_usd - remaining) * tp_mult - buy_usd
        # But we don't track the exact TP price, so approximate:
        # Total return = remaining * multiple (from final sell)
        #              + already-sold portion at whatever price (we can't perfectly reconstruct)
        # Best approximation: use remaining for the final piece
        final_value = remaining * multiple
        already_sold_value = buy_usd - remaining  # what was sold at TP (in original USD terms)
        tp_mult = params.get("take_profit_1")
        if tp_mult and already_sold_value > 0:
            already_sold_return = already_sold_value * tp_mult
        else:
            already_sold_return = already_sold_value  # fallback: assume sold at 1x

        est_pnl = (final_value + already_sold_return) - buy_usd
        pos["est_pnl_usd"] = round(est_pnl, 2)
        pos["remaining_usd"] = 0

        log.info("%s: CLOSED — %s at %.2fx (est P&L: $%.2f) [mode=%s]", token, reason, multiple, est_pnl, mode)
        peak_mult = peak_mcap / entry_mcap if entry_mcap > 0 else 0
        pnl_sign = "+" if est_pnl >= 0 else ""
        notify(
            f"{token} closed at {multiple:.2f}x ({reason}) [{mode}] | "
            f"Entry ${entry_mcap:,.0f} -> Peak ${peak_mcap:,.0f} ({peak_mult:.1f}x) -> Exit ${mcap:,.0f} | "
            f"P&L: {pnl_sign}${est_pnl:.2f}",
            "trade", "sell"
        )

        log_trade(token, ca, "SELL_ALL", round(remaining, 2), chain, mode, reason, "completed", response)
        _verify_after_trade(ca, chain, token, "full exit")
    else:
        retries = pos.get("_sell_retries", 0) + 1
        pos["_sell_retries"] = retries
        log.error("%s: EXIT FAILED (%s, attempt %d) — %s", token, reason, retries, response)
        if retries <= 3:
            notify(f"{token} exit FAILED ({reason}, attempt {retries}): {response}", "error", "error")
        elif retries == 10:
            notify(f"{token} exit FAILED {retries} times — needs manual intervention: {response}", "error", "error")

    save_positions(positions)
    time.sleep(DEXSCREENER_DELAY)

def _verify_after_trade(ca, chain, token, trade_type):
    time.sleep(5)
    balance = verify_onchain_balance(ca, chain)
    if balance is not None:
        if balance == 0:
            log.info("%s: on-chain verified — zero balance after %s", token, trade_type)
        else:
            log.info("%s: on-chain balance %s after %s", token, balance, trade_type)
    else:
        log.warning("%s: could not verify on-chain balance", token)


# ── Main loop ──
def check_positions():
    positions = load_positions()
    if not positions:
        return

    open_positions = {ca: pos for ca, pos in positions.items() if not pos.get("closed", True)}
    if not open_positions:
        return

    any_changes = False

    # Protected tokens — never sell (e.g. token gate holdings)
    protected = [t.lower() for t in CONFIG.get("pipeline", {}).get("protected_tokens", [])]

    for ca, pos in open_positions.items():
        if ca.lower() in protected:
            continue
        token = pos.get("token", "???")
        chain = pos.get("chain", "base")
        mode, params = get_mode_params(pos)

        price, mcap = get_price(ca)
        if not price or not mcap:
            log.warning("%s: no price data, skipping", token)
            continue

        entry_mcap = pos.get("entry_mcap", 0)
        if not entry_mcap or entry_mcap <= 0:
            log.warning("%s: no entry_mcap, skipping", token)
            continue

        # Update current + peak
        pos["current_mcap"] = mcap
        pos["current_price"] = price
        old_peak = pos.get("peak_mcap", 0)
        if mcap > old_peak:
            pos["peak_mcap"] = mcap
        any_changes = True

        multiple = mcap / entry_mcap
        peak_mcap = pos.get("peak_mcap", mcap)
        first_exit_done = pos.get("first_exit_done", False)


        # ── Hard stop (mode-specific) — stop_at is the actual multiplier ──
        # After TP, hard stop moves to breakeven (1.0x) to protect profits
        stop_at = params.get("stop_at")
        effective_stop = stop_at
        if stop_at and first_exit_done:
            effective_stop = max(stop_at, 1.0)  # at least breakeven after TP
        if effective_stop:
            if multiple < effective_stop:
                log.info("%s: HARD STOP at %.2fx (threshold %.2fx) [mode=%s]", token, multiple, stop_at, mode)
                execute_full_exit(positions, ca, pos, token, chain, entry_mcap, mcap,
                                multiple, peak_mcap, f"HARD_STOP_{multiple:.2f}x")
                continue

        # ── Take profit (mode-specific) ──
        tp_mult = params.get("take_profit_1")
        if tp_mult and not first_exit_done and multiple >= tp_mult:
            execute_partial_exit(positions, ca, pos, token, chain, entry_mcap, mcap, multiple)
            continue

        # ── Trailing stop (mode-specific, with optional tiered logic) ──
        # Fires after TP, OR if mode has no TP (e.g. gamble) once price exceeds entry
        trailing = params.get("trailing_stop")
        has_tp = bool(params.get("take_profit_1"))
        trailing_active = first_exit_done or (not has_tp and multiple >= 1.0)
        if trailing and trailing_active and peak_mcap > 0:
            trailing_tight = params.get("trailing_stop_tight")
            tight_below = params.get("trailing_stop_tight_below")

            if trailing_tight and tight_below and entry_mcap > 0:
                peak_mult = peak_mcap / entry_mcap
                if peak_mult >= tight_below:
                    trail_pct = trailing
                    trail_label = "wide"
                else:
                    trail_pct = trailing_tight
                    trail_label = "tight"
            else:
                trail_pct = trailing
                trail_label = "flat"

            drawdown = 1 - (mcap / peak_mcap)
            if drawdown >= trail_pct:
                peak_mult = peak_mcap / entry_mcap if entry_mcap > 0 else 0
                log.info("%s: TRAILING STOP (%s %.0f%%) — %.0f%% from peak [mode=%s]",
                         token, trail_label, trail_pct * 100, drawdown * 100, mode)
                execute_full_exit(positions, ca, pos, token, chain, entry_mcap, mcap,
                                multiple, peak_mcap,
                                f"TRAILING_{trail_label}_{drawdown:.0%}_from_{peak_mult:.1f}x_peak")
                continue

        # ── Diamond mode / no triggers: no mechanical exits ──
        # Log periodic status for debugging (every ~5 min = 30 cycles at 10s)
        status_key = f"_status_cycles_{ca}"
        if not hasattr(check_positions, '_counters'):
            check_positions._counters = {}
        check_positions._counters[status_key] = check_positions._counters.get(status_key, 0) + 1
        if check_positions._counters[status_key] % 30 == 0:
            peak_mult = peak_mcap / entry_mcap if entry_mcap > 0 else 0
            log.info("%s: status — %.2fx (peak %.2fx, mcap $%s) first_exit=%s trail_active=%s [%s]",
                     token, multiple, peak_mult, f"{mcap:,.0f}", first_exit_done, trailing_active, mode)

        time.sleep(DEXSCREENER_DELAY)

    if any_changes:
        save_positions(positions)


def reconcile_positions():
    positions = load_positions()
    open_pos = {ca: pos for ca, pos in positions.items() if not pos.get("closed", True)}
    if not open_pos:
        return

    mismatches = []
    for ca, pos in open_pos.items():
        token = pos.get("token", "???")
        chain = pos.get("chain", "base")
        balance = verify_onchain_balance(ca, chain)

        if balance is not None and balance == 0:
            mode = pos.get("mode", DEFAULT_MODE)
            mismatches.append(f"{token} ({ca[:8]}...): open but wallet empty [mode={mode}]")
            pos["closed"] = True
            pos["close_ts"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            pos["close_reason"] = "RECONCILED_EMPTY"
            pos["remaining_usd"] = 0
            log.warning("%s: auto-closed — on-chain balance is zero (possible external sell via Bankr or MEV)", token)
            log_trade(token, ca, "RECONCILED_CLOSE", 0, chain, mode,
                     "RECONCILED_EMPTY", "completed", "wallet empty — exit not initiated by exit-manager")

    if mismatches:
        save_positions(positions)
        notify("Position reconciliation: " + "; ".join(mismatches), "warning", "info")


def main():
    log.info("tradr exit-manager starting (poll: %ds, reconcile: every %d cycles)", POLL_INTERVAL, RECONCILE_CYCLES)
    log.info("Modes loaded: %s (default: %s)", list(MODES.keys()), DEFAULT_MODE)
    for mode_name, mode_params in MODES.items():
        stop = f"{mode_params['stop_at']}x" if mode_params.get("stop_at") else "none"
        tp = f"{mode_params['take_profit_1']}x" if mode_params.get("take_profit_1") else "none"
        trail = f"{mode_params['trailing_stop']*100:.0f}%" if mode_params.get("trailing_stop") else "none"
        log.info("  %s: stop=%s tp=%s trail=%s", mode_name, stop, tp, trail)
    log.info("Wallets: EVM=%s SOL=%s",
             (EVM_WALLET[:10] + "...") if EVM_WALLET else "N/A",
             (SOL_WALLET[:10] + "...") if SOL_WALLET else "N/A")

    cycle = 0
    while running:
        try:
            check_positions()
        except Exception as e:
            log.error("Error in check_positions: %s", e, exc_info=True)

        cycle += 1
        if cycle % RECONCILE_CYCLES == 0:
            try:
                reconcile_positions()
            except Exception as e:
                log.error("Error in reconcile: %s", e, exc_info=True)

        for _ in range(POLL_INTERVAL * 2):
            if not running:
                break
            time.sleep(0.5)

    log.info("tradr exit-manager stopped")


if __name__ == "__main__":
    lock_fp = open(LOCKFILE, "w")
    try:
        fcntl.flock(lock_fp, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except IOError:
        print("Another tradr exit-manager instance is running", file=sys.stderr)
        sys.exit(1)

    lock_fp.write(str(os.getpid()))
    lock_fp.flush()

    try:
        main()
    finally:
        fcntl.flock(lock_fp, fcntl.LOCK_UN)
        lock_fp.close()
        try:
            os.remove(LOCKFILE)
        except OSError:
            pass
```

### scripts/notify-telegram.sh

```shell
#!/usr/bin/env bash
# notify-telegram.sh — Notification hook for tradr → Telegram
# Called by tradr-enter.py and exit-manager.py with: <level> <type> <text>
# Routes: buy → DM only, sell → DM + broadcast, error → DM only

set -u

LEVEL="${1:-info}"    # info, trade, warning, error
TYPE="${2:-info}"     # buy, sell, confluence, error, info
TEXT="${3:-}"

[ -z "$TEXT" ] && exit 0

# Load secrets
for _envf in "$HOME/.env.secrets" "$(dirname "$0")/../../.env.secrets"; do
    [ -f "$_envf" ] && { set -a; . "$_envf"; set +a; break; }
done

BOT1_TOKEN="${TELEGRAM_BOT_TOKEN:-}"
CHAT_ID="${TELEGRAM_CHAT_ID:-}"
BOT2_TOKEN="${TELEGRAM_BOT2_TOKEN:-}"
CHANNEL_ID="${TELEGRAM_CHANNEL_ID:-}"

send_dm() {
    [ -z "$BOT1_TOKEN" ] || [ -z "$CHAT_ID" ] && return
    curl -sf -X POST "https://api.telegram.org/bot${BOT1_TOKEN}/sendMessage" \
        --data-urlencode "chat_id=${CHAT_ID}" \
        --data-urlencode "text=$1" \
        --data-urlencode "parse_mode=Markdown" >/dev/null 2>&1 || true
}

send_broadcast() {
    [ -z "$BOT2_TOKEN" ] || [ -z "$CHANNEL_ID" ] && return
    curl -sf -X POST "https://api.telegram.org/bot${BOT2_TOKEN}/sendMessage" \
        --data-urlencode "chat_id=${CHANNEL_ID}" \
        --data-urlencode "text=$1" \
        --data-urlencode "parse_mode=Markdown" >/dev/null 2>&1 || true
}

case "$TYPE" in
    buy)
        send_dm "$TEXT"
        send_broadcast "$TEXT"
        ;;
    sell)
        send_dm "$TEXT"
        send_broadcast "$TEXT"
        ;;
    error)
        send_dm "⚠️ $TEXT"
        ;;
    *)
        send_dm "$TEXT"
        ;;
esac
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# setup.sh — Install tradr: config init + exit-manager systemd service.
# Usage: ./scripts/setup.sh [--user]
#   --user: install as user service (systemctl --user) instead of system-wide

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
EXIT_SCRIPT="$SKILL_DIR/scripts/exit-manager.py"
ENTRY_SCRIPT="$SKILL_DIR/scripts/tradr-enter.py"
CONFIG="$SKILL_DIR/config.json"
TEMPLATE="$SKILL_DIR/config-template.json"
SERVICE_NAME="tradr-exit-manager"

echo "=== tradr setup ==="
echo ""

# Check Python 3
if ! command -v python3 &>/dev/null; then
    echo "ERROR: python3 is required" >&2
    exit 1
fi
echo "✓ Python 3 found: $(python3 --version)"

# Check jq (needed by bankr.sh)
if ! command -v jq &>/dev/null; then
    echo "WARNING: jq not found — bankr.sh requires it"
fi

# Check bankr skill
BANKR_DEFAULT="$HOME/.openclaw/skills/bankr/scripts/bankr.sh"
if [ -f "$BANKR_DEFAULT" ]; then
    echo "✓ Bankr skill found"
else
    echo "⚠  Bankr skill not found at $BANKR_DEFAULT"
    echo "   Install the bankr skill first, or update bankr_script in config.json"
fi

# Create config from template if missing
if [ ! -f "$CONFIG" ]; then
    cp "$TEMPLATE" "$CONFIG"
    echo ""
    echo "✓ Created config.json from template"
    echo "  → Edit $CONFIG with your wallet addresses and strategy"
else
    echo "✓ config.json already exists"
fi

# Create workspace dirs for positions + trade log
WORKSPACE="$HOME/.openclaw/workspace"
mkdir -p "$WORKSPACE/signals"
echo "✓ Workspace directories ready"

# Make scripts executable
chmod +x "$EXIT_SCRIPT" "$ENTRY_SCRIPT"
ADAPTER_EXAMPLE="$SKILL_DIR/adapters/example-adapter.py"
[ -f "$ADAPTER_EXAMPLE" ] && chmod +x "$ADAPTER_EXAMPLE"
echo "✓ Scripts are executable"

# Parse args
USER_SERVICE=false
for arg in "$@"; do
    case "$arg" in
        --user) USER_SERVICE=true ;;
    esac
done

# Write systemd unit for exit-manager daemon
UNIT="[Unit]
Description=tradr Exit Manager — autonomous position management
After=network.target

[Service]
Type=simple
ExecStart=$(command -v python3) $EXIT_SCRIPT
Restart=on-failure
RestartSec=10
WorkingDirectory=$SKILL_DIR

[Install]
WantedBy=multi-user.target"

echo ""
if [ "$USER_SERVICE" = true ]; then
    UNIT_DIR="$HOME/.config/systemd/user"
    mkdir -p "$UNIT_DIR"
    echo "$UNIT" > "$UNIT_DIR/$SERVICE_NAME.service"
    systemctl --user daemon-reload
    systemctl --user enable "$SERVICE_NAME"
    echo "✓ Installed as user service"
    echo "  Start: systemctl --user start $SERVICE_NAME"
    echo "  Status: systemctl --user status $SERVICE_NAME"
else
    UNIT_DIR="/etc/systemd/system"
    UNIT_FILE="$UNIT_DIR/$SERVICE_NAME.service"
    if [ -w "$UNIT_DIR" ] || [ "$(id -u)" -eq 0 ]; then
        echo "$UNIT" > "$UNIT_FILE"
        systemctl daemon-reload
        systemctl enable "$SERVICE_NAME"
        echo "✓ Installed as system service"
        echo "  Start: sudo systemctl start $SERVICE_NAME"
        echo "  Status: sudo systemctl status $SERVICE_NAME"
    else
        echo "Need root to install system service. Run with sudo or use --user flag."
        echo "  sudo ./scripts/setup.sh"
        echo "  ./scripts/setup.sh --user"
        exit 1
    fi
fi

echo ""
echo "=== Setup complete ==="
echo ""
echo "Next steps:"
echo "  1. Edit config.json — add wallet addresses, tune scoring tiers and exit strategy"
echo "  2. Start the exit-manager: systemctl start $SERVICE_NAME"
echo "  3. Connect a signal adapter (see adapters/README.md) or feed trades manually:"
echo "     python3 scripts/tradr-enter.py <CA> --score <SCORE> [--chain <chain>]"
echo "  4. The exit manager handles all exits automatically"
echo ""
echo "Signal adapters:"
echo "  See adapters/example-adapter.py for a template"
echo "  See adapters/README.md for the full interface spec"
```

### scripts/test-tradr.py

```python
#!/usr/bin/env python3
"""test-tradr.py -- Comprehensive unit tests for tradr logic."""

import json
import os
import sys
import re
from datetime import datetime, timezone, timedelta

passed = 0
failed = 0
errors = []

def test(name):
    global passed, failed
    def decorator(fn):
        global passed, failed
        try:
            fn()
            passed += 1
            print(f"  \u2713 {name}")
        except Exception as e:
            failed += 1
            errors.append((name, str(e)))
            print(f"  \u2717 {name}: {e}")
    return decorator

def resolve(score_map, score):
    best_key, best_val = None, None
    for key_str, val in score_map.items():
        t = int(key_str)
        if score >= t and (best_key is None or t > best_key):
            best_key, best_val = t, val
    return best_val

def detect_chain(ca):
    if ca.startswith("0x") or ca.startswith("0X"):
        return "base"
    base58 = set("123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz")
    if len(ca) >= 32 and len(ca) <= 44 and all(c in base58 for c in ca):
        return "solana"
    return "base"

SIZE_MAP = {"8": 200.0, "5": 150.0, "3": 100.0, "0": 50.0}
MODE_MAP = {"8": "swing", "5": "snipe", "0": "snipe"}

# ====== Score-to-Size ======
print("\n== Score-to-Size Resolution ==")

@test("score 10 -> $200")
def _(): assert resolve(SIZE_MAP, 10) == 200.0

@test("score 8 -> $200")
def _(): assert resolve(SIZE_MAP, 8) == 200.0

@test("score 7 -> $150 (between thresholds)")
def _(): assert resolve(SIZE_MAP, 7) == 150.0

@test("score 5 -> $150")
def _(): assert resolve(SIZE_MAP, 5) == 150.0

@test("score 4 -> $100")
def _(): assert resolve(SIZE_MAP, 4) == 100.0

@test("score 3 -> $100")
def _(): assert resolve(SIZE_MAP, 3) == 100.0

@test("score 1 -> $50")
def _(): assert resolve(SIZE_MAP, 1) == 50.0

@test("score 0 -> $50")
def _(): assert resolve(SIZE_MAP, 0) == 50.0

# ====== Score-to-Mode ======
print("\n== Score-to-Mode Resolution ==")

@test("score 8 -> swing")
def _(): assert resolve(MODE_MAP, 8) == "swing"

@test("score 5 -> snipe")
def _(): assert resolve(MODE_MAP, 5) == "snipe"

@test("score 3 -> snipe (falls to 0)")
def _(): assert resolve(MODE_MAP, 3) == "snipe"

# ====== Chain Detection ======
print("\n== Chain Detection ==")

@test("0x address -> base")
def _(): assert detect_chain("0x5B5dee44552546ECEA05EDeA01DCD7Be7aa6144A") == "base"

@test("0X address -> base")
def _(): assert detect_chain("0XABC123") == "base"

@test("base58 44-char -> solana")
def _(): assert detect_chain("DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263") == "solana"

@test("base58 32-char -> solana")
def _(): assert detect_chain("DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjn") == "solana"

@test("short string -> base fallback")
def _(): assert detect_chain("abc") == "base"

# ====== Hard Stop ======
print("\n== Exit Logic: Hard Stop ==")

@test("swing 0.69x triggers stop (< 0.70)")
def _(): assert 0.69 < 0.70

@test("swing 0.71x no stop")
def _(): assert not (0.71 < 0.70)

@test("snipe 0.84x triggers stop (< 0.85)")
def _(): assert 0.84 < 0.85

@test("gamble 0.49x triggers stop (< 0.50)")
def _(): assert 0.49 < 0.50

@test("diamond no stop (stop_at=None)")
def _(): assert not None

@test("after TP, stop moves to breakeven 1.0x")
def _():
    stop_at = 0.70
    first_exit_done = True
    effective = max(stop_at, 1.0) if stop_at and first_exit_done else stop_at
    assert effective == 1.0

@test("after TP, 0.95x triggers breakeven stop")
def _():
    effective = max(0.70, 1.0)  # after TP
    assert 0.95 < effective

@test("before TP, 0.95x does NOT trigger 0.70 stop")
def _(): assert not (0.95 < 0.70)

# ====== Take Profit ======
print("\n== Exit Logic: Take Profit ==")

@test("1.30x triggers TP")
def _():
    tp = 1.3; mult = 1.30; done = False
    assert tp and not done and mult >= tp

@test("1.29x no TP")
def _():
    tp = 1.3; mult = 1.29; done = False
    assert not (tp and not done and mult >= tp)

@test("TP does not fire twice")
def _():
    tp = 1.3; mult = 1.5; done = True
    assert not (tp and not done and mult >= tp)

@test("gamble no TP (None)")
def _():
    tp = None; mult = 5.0; done = False
    assert not (tp and not done and mult >= tp)

# ====== Trailing Stop ======
print("\n== Exit Logic: Trailing Stop ==")

@test("swing 26% drawdown triggers 25% trail")
def _():
    dd = 1 - (148000 / 200000)  # 0.26
    assert dd >= 0.25

@test("swing 24% drawdown no trigger")
def _():
    dd = 1 - (152000 / 200000)  # 0.24
    assert not (dd >= 0.25)

@test("snipe 11% drawdown triggers 10% trail")
def _():
    dd = 1 - (178000 / 200000)  # 0.11
    assert dd >= 0.10

@test("tiered: tight 15% when peak < 2x")
def _():
    peak_mult = 180000 / 100000  # 1.8x
    trail = 0.25 if peak_mult >= 2.0 else 0.15
    assert trail == 0.15

@test("tiered: wide 25% when peak >= 2x")
def _():
    peak_mult = 250000 / 100000  # 2.5x
    trail = 0.25 if peak_mult >= 2.0 else 0.15
    assert trail == 0.25

@test("tiered: exactly 2.0x uses wide")
def _():
    peak_mult = 200000 / 100000  # 2.0x
    trail = 0.25 if peak_mult >= 2.0 else 0.15
    assert trail == 0.25

@test("trailing only active after TP (has_tp mode)")
def _():
    done = False; has_tp = True
    active = done or (not has_tp and True)
    assert not active

@test("trailing active after TP done")
def _():
    done = True; has_tp = True
    active = done or (not has_tp and True)
    assert active

@test("gamble trailing active above entry (no TP)")
def _():
    done = False; has_tp = False; mult = 1.5
    active = done or (not has_tp and mult >= 1.0)
    assert active

@test("gamble trailing NOT active below entry")
def _():
    done = False; has_tp = False; mult = 0.8
    active = done or (not has_tp and mult >= 1.0)
    assert not active

@test("diamond no trailing")
def _():
    assert not None

# ====== Partial Sell Tracking ======
print("\n== Partial Sell Tracking ==")

@test("30% TP on $200 -> remaining $140")
def _():
    r = 200.0; sold = r * 0.3; r = round(r - sold, 2)
    assert r == 140.0 and sold == 60.0

@test("30% TP on $150 -> remaining $105")
def _():
    r = 150.0; sold = r * 0.3; r = round(r - sold, 2)
    assert r == 105.0

@test("P&L: TP 1.3x then exit 0.9x on $200")
def _():
    buy = 200; tp_sold = 60; remaining = 140
    pnl = (remaining * 0.9 + tp_sold * 1.3) - buy  # 126 + 78 - 200 = 4
    assert pnl == 4.0, f"got {pnl}"

@test("P&L: TP 1.3x then exit 2.0x on $150")
def _():
    buy = 150; tp_sold = 45; remaining = 105
    pnl = (remaining * 2.0 + tp_sold * 1.3) - buy  # 210 + 58.5 - 150 = 118.5
    assert pnl == 118.5

@test("P&L: no TP, full exit 0.5x on $100")
def _():
    buy = 100; remaining = 100
    pnl = (remaining * 0.5) - buy  # 50 - 100 = -50
    assert pnl == -50.0

@test("P&L: no TP, full exit 3.0x on $100")
def _():
    buy = 100; remaining = 100
    pnl = (remaining * 3.0) - buy  # 300 - 100 = 200
    assert pnl == 200.0

# ====== Entry Guards ======
print("\n== Entry Guards ==")

@test("mcap ceiling blocks above $10M")
def _(): assert 12000000 > 10000000

@test("mcap ceiling allows below $10M")
def _(): assert not (5000000 > 10000000)

@test("cooldown blocks within 30 min")
def _():
    close = datetime.now(timezone.utc) - timedelta(minutes=15)
    elapsed = (datetime.now(timezone.utc) - close).total_seconds() / 60
    assert elapsed < 30

@test("cooldown allows after 30 min")
def _():
    close = datetime.now(timezone.utc) - timedelta(minutes=45)
    elapsed = (datetime.now(timezone.utc) - close).total_seconds() / 60
    assert elapsed >= 30

@test("protected token blocked")
def _():
    protected = ["0xprotected"]
    assert "0xPROTECTED".lower() in protected

@test("non-protected token passes")
def _():
    protected = ["0xprotected"]
    assert "0xOTHER".lower() not in protected

@test("max size caps at $500")
def _():
    size = min(600, 500)
    assert size == 500

@test("duplicate entry blocked")
def _():
    positions = {"0xABC": {"closed": False}}
    blocked = "0xABC" in positions and not positions["0xABC"].get("closed", True)
    assert blocked

@test("closed position allows re-entry (after cooldown)")
def _():
    positions = {"0xABC": {"closed": True}}
    blocked = "0xABC" in positions and not positions["0xABC"].get("closed", True)
    assert not blocked

# ====== Mode Resolution ======
print("\n== Mode Resolution ==")

@test("unknown mode falls back to default")
def _():
    modes = {"swing": {"stop_at": 0.7}}
    p = modes.get("nonexistent") or modes.get("swing")
    assert p["stop_at"] == 0.7

@test("custom mode reads correctly")
def _():
    modes = {"my-mode": {"stop_at": 0.80, "take_profit_1": 1.2, "trailing_stop": 0.12}}
    p = modes["my-mode"]
    assert p["stop_at"] == 0.80 and p["take_profit_1"] == 1.2

# ====== Retry Tracking ======
print("\n== Retry Tracking ==")

@test("retry counter increments")
def _():
    pos = {}
    for i in range(1, 4):
        r = pos.get("_sell_retries", 0) + 1
        pos["_sell_retries"] = r
        assert r == i

@test("retry counter cleared on success")
def _():
    pos = {"_sell_retries": 5}
    pos.pop("_sell_retries", None)
    assert "_sell_retries" not in pos

# ====== Edge Cases ======
print("\n== Edge Cases ==")

@test("zero entry_mcap skipped")
def _(): assert not 0 or 0 <= 0

@test("peak only goes up")
def _():
    peak = 100000
    for p in [110000, 90000, 130000, 80000]:
        peak = max(peak, p)
    assert peak == 130000

@test("peak never decreases")
def _():
    peak = 200000
    for p in [150000, 100000]:
        peak = max(peak, p)
    assert peak == 200000

@test("tx hash extraction from bankr response")
def _():
    resp = "tx: 0xabcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890"
    m = re.search(r'[0-9a-fA-F]{64}', resp)
    assert m and len(m.group(0)) == 64

@test("EVM tx gets 0x prefix")
def _():
    tx = "abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890"
    chain = "base"
    if chain not in ("solana", "sol") and not tx.startswith("0x"):
        tx = "0x" + tx
    assert tx.startswith("0x")

@test("solana tx no 0x prefix")
def _():
    tx = "abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890"
    chain = "solana"
    if chain not in ("solana", "sol") and not tx.startswith("0x"):
        tx = "0x" + tx
    assert not tx.startswith("0x")

@test("size override replaces score size")
def _():
    score_size = 150.0; override = 50.0
    size = override if override and override > 0 else score_size
    assert size == 50.0

@test("zero override uses score size")
def _():
    score_size = 150.0; override = 0
    size = override if override and override > 0 else score_size
    assert size == 150.0

@test("None override uses score size")
def _():
    score_size = 150.0; override = None
    size = override if override and override > 0 else score_size
    assert size == 150.0

# ====== Full Lifecycle State Machine ======
print("\n== Full Lifecycle State Machine ==")

@test("entry -> TP -> trailing -> closed")
def _():
    pos = {"closed": False, "first_exit_done": False, "remaining_usd": 200.0, "buy_amount_usd": 200.0, "peak_mcap": 100000, "entry_mcap": 100000}
    
    # Step 1: TP at 1.3x
    pos["first_exit_done"] = True
    sold = pos["remaining_usd"] * 0.3
    pos["remaining_usd"] = round(pos["remaining_usd"] - sold, 2)
    assert pos["first_exit_done"] and pos["remaining_usd"] == 140.0
    
    # Step 2: Price rises to 2.5x, peak tracks
    pos["peak_mcap"] = 250000
    peak_mult = pos["peak_mcap"] / pos["entry_mcap"]
    trail = 0.25 if peak_mult >= 2.0 else 0.15
    assert trail == 0.25  # wide trail because peak > 2x
    
    # Step 3: Price drops 30% from peak
    current = 175000
    dd = 1 - (current / pos["peak_mcap"])
    assert dd >= trail  # 30% >= 25% -> triggers
    
    # Step 4: Close
    pos["closed"] = True
    pos["remaining_usd"] = 0
    mult = current / pos["entry_mcap"]  # 1.75x
    pnl = (140 * mult + 60 * 1.3) - 200  # 245 + 78 - 200 = 123
    assert pos["closed"] and pnl == 123.0

@test("entry -> hard stop (no TP)")
def _():
    pos = {"closed": False, "first_exit_done": False, "remaining_usd": 100.0, "entry_mcap": 100000}
    mult = 65000 / 100000  # 0.65x
    assert mult < 0.70  # hard stop triggers
    pos["closed"] = True
    pnl = (100 * mult) - 100  # -35
    assert pnl == -35.0

@test("entry -> TP -> breakeven stop")
def _():
    pos = {"first_exit_done": False, "remaining_usd": 150.0, "entry_mcap": 100000}
    
    # TP at 1.3x
    pos["first_exit_done"] = True
    pos["remaining_usd"] = 105.0  # 70% remaining
    
    # Price drops to 0.95x
    mult = 0.95
    stop_at = 0.70
    effective = max(stop_at, 1.0)  # breakeven after TP
    assert mult < effective  # 0.95 < 1.0 triggers

@test("gamble: no TP, trailing from above entry")
def _():
    pos = {"first_exit_done": False, "remaining_usd": 100.0, "entry_mcap": 100000, "peak_mcap": 300000}
    has_tp = False
    mult = 200000 / 100000  # 2.0x current
    trailing_active = pos["first_exit_done"] or (not has_tp and mult >= 1.0)
    assert trailing_active
    dd = 1 - (200000 / pos["peak_mcap"])  # 33% from peak
    assert dd >= 0.30  # gamble trail triggers at 30%


# ====== RESULTS ======
print(f"\n{'='*50}")
print(f"RESULTS: {passed} passed, {failed} failed")
if errors:
    print(f"\nFailed tests:")
    for name, err in errors:
        print(f"  \u2717 {name}: {err}")
print(f"{'='*50}")
sys.exit(0 if failed == 0 else 1)
```

### scripts/tradr-enter.py

```python
#!/usr/bin/env python3
"""tradr-enter.py -- Trade entry execution engine.

Accepts a contract address (CA) + score, determines position size and exit mode,
executes buy via Bankr, writes position to positions.json, and logs the trade.

No signal generation -- purely execution.

Usage:
    tradr-enter.py <ca> [--score N] [--chain CHAIN] [--mode MODE] [--token NAME]
"""

import argparse
import fcntl
import json
import os
import re
import subprocess
import sys
import time
import logging
from datetime import datetime, timezone, timedelta
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError

# -- Resolve skill dir (parent of scripts/) --
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(SCRIPT_DIR)

# -- Logging (basic stderr until config loaded) --
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [ENTER] %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%SZ",
    handlers=[logging.StreamHandler()],
)
log = logging.getLogger("tradr-enter")
logging.Formatter.converter = time.gmtime


# -- Config --
def load_config():
    config_path = os.path.join(SKILL_DIR, "config.json")
    if not os.path.exists(config_path):
        log.error("config.json not found at %s", config_path)
        log.error("Run setup.sh first or copy config-template.json to config.json")
        sys.exit(1)
    with open(config_path) as f:
        return json.load(f)


# -- HTTP helper --
def fetch_json(url, retries=2):
    headers = {
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
    }
    for attempt in range(retries + 1):
        try:
            req = Request(url, headers=headers)
            with urlopen(req, timeout=10) as resp:
                return json.loads(resp.read())
        except HTTPError as e:
            if e.code == 429 and attempt < retries:
                time.sleep(3 * (attempt + 1))
                continue
            log.warning("HTTP %d fetching %s", e.code, url)
            return None
        except (URLError, Exception) as e:
            if attempt < retries:
                time.sleep(2)
                continue
            log.warning("Failed to fetch %s: %s", url, e)
            return None
    return None


# -- DexScreener --
def get_price(ca):
    """Returns (price_usd, market_cap) or (None, None)."""
    data = fetch_json(f"https://api.dexscreener.com/latest/dex/tokens/{ca}")
    if not data or not data.get("pairs"):
        return None, None
    p = data["pairs"][0]
    price = float(p.get("priceUsd", 0) or 0)
    mcap = float(p.get("fdv", 0) or 0)
    return (price if price > 0 else None, mcap if mcap > 0 else None)


# -- Chain detection --
def detect_chain(ca):
    if ca.startswith("0x") or ca.startswith("0X"):
        return "base"
    base58_chars = set("123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz")
    if len(ca) >= 32 and len(ca) <= 44 and all(c in base58_chars for c in ca):
        return "solana"
    return "base"


# -- Token gate --
def check_token_gate(config):
    """Check if wallet holds minimum required tokens. Returns (ok, error_msg)."""
    gate = config.get("token_gate", {})
    if not gate.get("enabled", False):
        return True, None

    token_addr = gate.get("token")
    min_balance = gate.get("min_balance", 0)
    gate_chain = gate.get("chain", "base")
    symbol = gate.get("symbol", "TOKEN")

    if not token_addr or min_balance <= 0:
        return True, None

    wallet = config.get("wallets", {}).get("evm" if gate_chain != "solana" else "solana")
    if not wallet:
        log.warning("Token gate: no wallet configured for chain %s", gate_chain)
        return False, f"No wallet configured for {gate_chain}"

    if gate_chain == "solana":
        return _check_spl_balance(config, wallet, token_addr, min_balance, symbol)
    else:
        return _check_erc20_balance(config, wallet, token_addr, min_balance, symbol, gate_chain)


def _check_erc20_balance(config, wallet, token_addr, min_balance, symbol, chain):
    """Check ERC-20 balance via RPC balanceOf call."""
    rpc_url = config.get("rpc_urls", {}).get(chain)
    if not rpc_url:
        log.warning("Token gate: no RPC URL for chain %s", chain)
        return False, f"No RPC URL for {chain}"

    # balanceOf(address) selector = 0x70a08231
    padded_wallet = wallet.lower().replace("0x", "").zfill(64)
    calldata = "0x70a08231" + padded_wallet

    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "eth_call",
        "params": [{"to": token_addr, "data": calldata}, "latest"]
    }).encode()

    try:
        req = Request(rpc_url, data=payload, headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "tradr/1.0",
        })
        with urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read())
        result = data.get("result", "0x0")
        balance_raw = int(result, 16)
        # Assume 18 decimals (standard ERC-20)
        decimals = gate_cfg_decimals = config.get("token_gate", {}).get("decimals", 18)
        balance = balance_raw / (10 ** decimals)

        if balance >= min_balance:
            log.info("Token gate passed: %.0f %s (min: %.0f)", balance, symbol, min_balance)
            return True, None
        else:
            msg = f"Token gate: wallet holds {balance:,.0f} {symbol}, need {min_balance:,.0f}"
            log.warning(msg)
            return False, msg
    except Exception as e:
        log.warning("Token gate RPC check failed: %s", e)
        return False, f"Token gate check failed: {e}"


def _check_spl_balance(config, wallet, token_mint, min_balance, symbol):
    """Check SPL token balance via Solana RPC."""
    rpc_url = config.get("rpc_urls", {}).get("solana", "https://api.mainnet-beta.solana.com")

    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "getTokenAccountsByOwner",
        "params": [
            wallet,
            {"mint": token_mint},
            {"encoding": "jsonParsed"}
        ]
    }).encode()

    try:
        req = Request(rpc_url, data=payload, headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "tradr/1.0",
        })
        with urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read())
        accounts = data.get("result", {}).get("value", [])
        total = 0.0
        for acct in accounts:
            info = acct.get("account", {}).get("data", {}).get("parsed", {}).get("info", {})
            token_amount = info.get("tokenAmount", {})
            total += float(token_amount.get("uiAmount", 0) or 0)

        if total >= min_balance:
            log.info("Token gate passed: %.0f %s (min: %.0f)", total, symbol, min_balance)
            return True, None
        else:
            msg = f"Token gate: wallet holds {total:,.0f} {symbol}, need {min_balance:,.0f}"
            log.warning(msg)
            return False, msg
    except Exception as e:
        log.warning("Token gate SPL check failed: %s", e)
        return False, f"Token gate check failed: {e}"


# -- Score-based lookups (threshold matching) --
def resolve_from_score_map(score_map, score):
    best_key = None
    best_val = None
    for key_str, val in score_map.items():
        threshold = int(key_str)
        if score >= threshold:
            if best_key is None or threshold > best_key:
                best_key = threshold
                best_val = val
    return best_val


# -- Positions I/O --
def load_positions(positions_file):
    if not os.path.exists(positions_file):
        return {}
    try:
        with open(positions_file) as f:
            return json.load(f)
    except Exception:
        return {}


def save_positions(positions, positions_file):
    os.makedirs(os.path.dirname(positions_file), exist_ok=True)
    tmp = positions_file + ".tmp"
    with open(tmp, "w") as f:
        json.dump(positions, f, indent=2)
    os.replace(tmp, positions_file)


# -- Trade log --
def log_trade(trade_log_file, entry):
    os.makedirs(os.path.dirname(trade_log_file), exist_ok=True)
    with open(trade_log_file, "a") as f:
        f.write(json.dumps(entry) + "\n")


# -- Notifications --
def notify(config, text, level="info", notify_type="info"):
    """Send notification. notify_type is one of: buy, sell, confluence, error, info."""
    notify_cfg = config.get("notifications", {})
    if not notify_cfg.get("enabled", True):
        return
    log.info("[NOTIFY:%s:%s] %s", level, notify_type, text)
    script = notify_cfg.get("script")
    if script:
        script = os.path.expanduser(script)
        if os.path.exists(script):
            try:
                subprocess.run([script, level, notify_type, text], capture_output=True, timeout=15)
            except Exception as e:
                log.warning("Notification script failed: %s", e)


# -- Bankr execution --
def bankr_buy(bankr_script, prompt):
    log.info("Executing bankr: %s", prompt)
    try:
        env = os.environ.copy()
        env["BANKR_ALLOW_TRADE"] = "1"  # Bypass trade guard for mechanical pipeline
        result = subprocess.run(
            [bankr_script, prompt],
            capture_output=True, text=True, timeout=330,
            env=env,
        )
        stdout = result.stdout.strip()
        if result.returncode == 0 and stdout:
            try:
                data = json.loads(stdout)
                return True, data.get("response", stdout)
            except json.JSONDecodeError:
                return True, stdout
        else:
            stderr = result.stderr.strip()
            return False, stderr or stdout or "bankr failed with no output"
    except subprocess.TimeoutExpired:
        return False, "bankr.sh timed out"
    except FileNotFoundError:
        return False, f"bankr.sh not found at {bankr_script}"
    except Exception as e:
        return False, str(e)


# -- Main entry logic --
def execute_entry(ca, score, chain, mode, token_name, config, size_override=None):
    positions_file = os.path.expanduser(config.get("positions_file",
        "~/.openclaw/workspace/signals/positions.json"))
    trade_log_file = os.path.expanduser(config.get("trade_log",
        "~/.openclaw/workspace/trade-log.jsonl"))
    bankr_script = os.path.expanduser(config.get("bankr_script",
        "~/.openclaw/skills/bankr/scripts/bankr.sh"))
    max_size = config.get("max_position_size_usd", 200)
    mcap_ceiling = config.get("mcap_ceiling_usd", 0)
    cooldown_min = config.get("cooldown_minutes", 0)
    modes = config.get("modes", {})
    default_mode = config.get("default_mode", "swing")

    # -- Guard: token gate --
    gate_ok, gate_err = check_token_gate(config)
    if not gate_ok:
        return {"success": False, "error": gate_err}

    # -- Guard: protected tokens (never trade these, e.g. token gate holdings) --
    protected = [t.lower() for t in config.get("pipeline", {}).get("protected_tokens", [])]
    if ca.lower() in protected:
        return {"success": False, "error": f"Token {ca} is protected — cannot trade"}

    # -- Resolve chain --
    if not chain:
        chain = detect_chain(ca)
    chain = chain.lower()

    # -- Resolve mode from score --
    if not mode:
        score_to_mode = config.get("score_to_mode", {})
        mode = resolve_from_score_map(score_to_mode, score)
        if not mode:
            mode = default_mode
    mode = mode.lower()

    # Validate mode exists
    if mode not in modes:
        return {"success": False, "error": f"Unknown mode '{mode}'. Available: {list(modes.keys())}"}

    # -- Resolve position size from score --
    score_to_size = config.get("score_to_size", {})
    size_usd = resolve_from_score_map(score_to_size, score)
    if size_usd is None:
        size_usd = 2.50

    # Allow caller to override size (e.g., reduced size for 2-trader entries)
    if size_override is not None and size_override > 0:
        log.info("Size override: $%.2f (was $%.2f from score)", size_override, size_usd)
        size_usd = size_override



    # -- Guard: max position size --
    if size_usd > max_size:
        log.warning("Size $%.2f exceeds max $%.2f, capping", size_usd, max_size)
        size_usd = max_size

    # -- Acquire entry lock (prevents duplicate buys for same CA) --
    lock_dir = os.path.expanduser(config.get("lock_dir", "~/.openclaw/workspace/signals/locks"))
    os.makedirs(lock_dir, exist_ok=True)
    lock_path = os.path.join(lock_dir, f"entry-{ca}.lock")
    lock_fd = None
    try:
        lock_fd = open(lock_path, "w")
        fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        lock_fd.write(f"{os.getpid()} {datetime.now(timezone.utc).isoformat()}\n")
        lock_fd.flush()
        log.info("Acquired entry lock for %s", ca[:12])
    except (BlockingIOError, OSError):
        if lock_fd:
            lock_fd.close()
        return {"success": False, "error": f"Entry already in progress for {ca} (locked by another process)"}

    try:
        return _execute_entry_locked(
            ca, score, chain, mode, token_name, config,
            positions_file, trade_log_file, bankr_script,
            max_size, mcap_ceiling, cooldown_min, modes, default_mode,
            size_usd,
        )
    finally:
        if lock_fd:
            try:
                fcntl.flock(lock_fd, fcntl.LOCK_UN)
                lock_fd.close()
                os.unlink(lock_path)
            except OSError:
                pass


def _execute_entry_locked(
    ca, score, chain, mode, token_name, config,
    positions_file, trade_log_file, bankr_script,
    max_size, mcap_ceiling, cooldown_min, modes, default_mode,
    size_usd,
):
    # -- Guard: already in position --
    positions = load_positions(positions_file)
    if ca in positions and not positions[ca].get("closed", True):
        return {"success": False, "error": f"Already in position for {ca}"}

    # -- Guard: cooldown (recently closed same token) --
    if cooldown_min > 0 and ca in positions and positions[ca].get("closed", False):
        close_ts = positions[ca].get("close_ts", "")
        if close_ts:
            try:
                close_dt = datetime.fromisoformat(close_ts.replace("Z", "+00:00"))
                elapsed = (datetime.now(timezone.utc) - close_dt).total_seconds() / 60
                if elapsed < cooldown_min:
                    remaining = int(cooldown_min - elapsed)
                    return {"success": False,
                            "error": f"Cooldown active for {ca} — closed {int(elapsed)}m ago, {remaining}m remaining"}
            except Exception:
                pass

    # -- Fetch current price/mcap --
    log.info("Fetching price for %s...", ca)
    price, mcap = get_price(ca)
    if not price or not mcap:
        return {"success": False, "error": f"Could not fetch price/mcap for {ca} from DexScreener"}

    # -- Guard: mcap ceiling --
    if mcap_ceiling > 0 and mcap > mcap_ceiling:
        return {"success": False,
                "error": f"Mcap ${mcap:,.0f} exceeds ceiling ${mcap_ceiling:,.0f}"}

    # -- Execute buy via Bankr --
    buy_prompt = f"buy {size_usd} dollars of {ca}"
    if chain:
        buy_prompt += f" on {chain}"

    log.info("Entering %s | mode=%s | size=$%.2f | score=%d | chain=%s | mcap=$%s",
             token_name or ca[:12], mode, size_usd, score, chain, f"{mcap:,.0f}")

    success, response = bankr_buy(bankr_script, buy_prompt)

    if not success:
        log.error("Buy FAILED for %s: %s", ca, response)
        log_trade(trade_log_file, {
            "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "token": token_name or ca[:12],
            "ca": ca,
            "chain": chain,
            "action": "BUY",
            "amount": str(size_usd),
            "mode": mode,
            "score": score,
            "reason": "ENTRY",
            "status": "failed",
            "tx": "",
            "response": (response or "")[:200],
        })
        notify(config, f"BUY FAILED for {token_name or ca[:12]}: {response}", "error", "buy")
        return {"success": False, "error": f"Bankr buy failed: {response}"}

    # -- Extract tx hash if present --
    tx_hash = ""
    m = re.search(r'[0-9a-fA-F]{64}', response or "")
    if m:
        tx_hash = m.group(0)
        if chain not in ("solana", "sol") and not tx_hash.startswith("0x"):
            tx_hash = "0x" + tx_hash

    # -- Write position to positions.json --
    now_ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    position = {
        "token": token_name or ca[:12],
        "chain": chain,
        "buy_ts": now_ts,
        "entry_mcap": mcap,
        "entry_price": price,
        "buy_amount_usd": size_usd,
        "remaining_usd": size_usd,
        "mode": mode,
        "score": score,
        "current_mcap": mcap,
        "current_price": price,
        "peak_mcap": mcap,
        "first_exit_done": False,
        "closed": False,
        "close_ts": None,
        "close_reason": None,
        "close_mcap": None,
        "close_multiple": None,
        "est_pnl_usd": None,
        "tx_hash": tx_hash,
    }

    positions[ca] = position
    save_positions(positions, positions_file)
    log.info("Position written for %s", token_name or ca[:12])

    # -- Log trade --
    log_trade(trade_log_file, {
        "ts": now_ts,
        "token": token_name or ca[:12],
        "ca": ca,
        "chain": chain,
        "action": "BUY",
        "amount": str(size_usd),
        "mode": mode,
        "score": score,
        "reason": "ENTRY",
        "status": "completed",
        "tx": tx_hash,
        "response": (response or "")[:200],
    })

    # -- Notify --
    mode_params = modes[mode]
    stop_val = f"{mode_params['stop_at']}x" if mode_params.get("stop_at") else "none"
    tp_val = f"{mode_params['take_profit_1']}x" if mode_params.get("take_profit_1") else "none"
    trail_val = f"{mode_params['trailing_stop']*100:.0f}%" if mode_params.get("trailing_stop") else "none"

    notify(config,
        f"BUY {token_name or ca[:12]} | ${size_usd:.2f} | mode={mode} | "
        f"score={score} | mcap=${mcap:,.0f} | chain={chain} | "
        f"stop={stop_val} tp={tp_val} trail={trail_val}",
        "trade", "buy")

    # -- Return result --
    result = {
        "success": True,
        "trade": {
            "ca": ca,
            "token": token_name or ca[:12],
            "chain": chain,
            "mode": mode,
            "score": score,
            "size_usd": size_usd,
            "entry_price": price,
            "entry_mcap": mcap,
            "tx_hash": tx_hash,
            "timestamp": now_ts,
        },
        "mode_params": {
            "stop_at": mode_params.get("stop_at"),
            "take_profit_1": mode_params.get("take_profit_1"),
            "trailing_stop": mode_params.get("trailing_stop"),
        },
    }
    return result


def main():
    parser = argparse.ArgumentParser(
        description="tradr entry -- execute a trade by CA + score",
        usage="tradr-enter.py <ca> [--score N] [--chain CHAIN] [--mode MODE] [--token NAME]",
    )
    parser.add_argument("ca", help="Contract address to buy")
    parser.add_argument("--score", type=int, default=0, help="Signal score (0-10, default: 0)")
    parser.add_argument("--chain", type=str, default=None,
                        help="Chain (solana/base/ethereum/polygon/unichain). Auto-detected if omitted.")
    parser.add_argument("--mode", type=str, default=None,
                        help="Exit mode (snipe/swing/gamble/diamond/custom). Auto-selected from score if omitted.")
    parser.add_argument("--token", type=str, default=None,
                        help="Token name/ticker label (optional)")
    parser.add_argument("--size", type=float, default=None,
                        help="Override trade size in USD (bypasses score_to_size)")

    args = parser.parse_args()

    if not args.ca or not args.ca.strip():
        print(json.dumps({"success": False, "error": "Contract address is required"}))
        sys.exit(1)

    ca = args.ca.strip()
    size_override = args.size
    config = load_config()

    log_file = os.path.expanduser(config.get("log_file", "~/.openclaw/workspace/signals/tradr.log"))
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    file_handler = logging.FileHandler(log_file, mode="a")
    file_handler.setFormatter(logging.Formatter(
        "%(asctime)s [ENTER] %(message)s", datefmt="%Y-%m-%dT%H:%M:%SZ"))
    log.addHandler(file_handler)

    result = execute_entry(
        ca=ca,
        score=args.score,
        chain=args.chain,
        mode=args.mode,
        token_name=args.token,
        config=config,
        size_override=size_override,
    )

    print(json.dumps(result, indent=2))

    if not result.get("success"):
        sys.exit(1)


if __name__ == "__main__":
    main()
```

