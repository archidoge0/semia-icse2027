---
name: nofx-ai500-report
description: Generate periodic crypto market intelligence reports from the NOFX AI500 system. Monitors coin selections, analyzes OI (Open Interest), institutional fund flows, K-line technicals, delta, long-short ratios, and funding rates. Use when setting up automated crypto market reports, AI500 signal monitoring, new coin alerts, or periodic trading signal summaries via Telegram/messaging.
license: MIT
---

# NOFX AI500 Report Skill

Generate comprehensive crypto market intelligence reports from the NOFX AI500 scoring system with automated monitoring and delivery.

## Prerequisites

- NOFX API access: base URL + auth key (provided by user)
- Telegram or messaging channel for delivery
- Python 3 with `ssl`, `json`, `urllib` (standard library)

## Setup

Ask the user for:
1. **NOFX API base URL** (e.g. `https://nofxos.ai`)
2. **API auth key** (e.g. `cm_xxxx`)
3. **Delivery target** — Telegram chat ID or channel

Then create two cron jobs using the OpenClaw cron tool:

### Job 1: New Coin Monitor (every 15 min)

Run `scripts/monitor.sh` via exec. Pass API base and key as env vars.
- Output `NEW:` → send alert + detailed analysis
- Output `REMOVED:` → send removal notice  
- Output `NO_CHANGE` → silent

See `references/monitor-job.md` for full cron payload template.

### Job 2: Periodic Report (every 30 min)

Fetch data from multiple NOFX API endpoints and Binance public API, compile into formatted report.

See `references/report-job.md` for full cron payload template.

## API Endpoints

All NOFX endpoints require `?auth=KEY` parameter.

| Endpoint | Purpose | Params |
|----------|---------|--------|
| `/api/ai500/list` | Current AI500 selections | — |
| `/api/oi/top-ranking` | OI increase rankings | `duration` |
| `/api/oi/low-ranking` | OI decrease rankings | `duration` |
| `/api/netflow/top-ranking` | Fund inflow rankings | `type=institution&trade=future&duration` |
| `/api/netflow/low-ranking` | Fund outflow rankings | same |
| `/api/delta/list` | Delta data | `symbol` |
| `/api/long-short-ratio/list` | Long/short ratio | `symbol` |
| `/api/funding-rate/top-ranking` | Funding rate high | — |
| `/api/funding-rate/low-ranking` | Funding rate low | — |

Duration values: `5m`, `15m`, `30m`, `1h`, `4h`, `8h`, `24h`

Binance K-line (public, no auth):
```
https://fapi.binance.com/fapi/v1/klines?symbol=XXXUSDT&interval=15m&limit=10
```
Intervals: `15m`, `1h`, `4h`

**SSL note**: On some systems, Python needs:
```python
import ssl
ctx = ssl._create_unverified_context()
```

## Report Format

Use Unicode box-drawing in code blocks for Telegram compatibility. Each coin section includes:

1. **AI500 score** + cumulative return since selection
2. **OI changes** across 7 timeframes (5m→24h) with percentage AND dollar value (from `oi_delta_value`)  
3. **Institutional fund flows** across timeframes, with ranking when in TOP/LOW 20
4. **K-line analysis** (15m/1h/4h): trend direction, bull/bear candle ratio, MA3 vs MA7, volume change, support/resistance
5. **Funding rate** with warning if >0.03%

After individual coins, include:
- OI ranking tables (TOP8 increase + TOP8 decrease) for 1h/4h/24h
- Institutional flow ranking tables (TOP8 in + TOP8 out)
- Summary with actionable trading suggestions per coin

## K-line Analysis Method

For each timeframe (15m/1h/4h), fetch 10 candles and compute:
- **Trend**: 3 consecutive candles direction → 📈Bullish/📉Bearish/↔️Sideways
- **Bull/bear ratio**: count of green vs red candles out of 10
- **MA alignment**: MA3 vs MA7 → Bullish alignment/Bearish alignment
- **Volume change**: avg volume of last 3 candles vs previous 3 → percentage
- **Support**: lowest low of 10 candles
- **Resistance**: highest high of 10 candles

## Video Report (Optional)

For video generation from report data, see `references/video-pipeline.md`.

## [Additional Markdown]

### references/monitor-job.md

# Monitor Job — Cron Payload Template

Create with `cron add`:

```json
{
  "name": "NOFX AI500 15-minute Monitor",
  "schedule": { "kind": "every", "everyMs": 900000 },
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "Run monitoring script:\n1. Execute `bash <skill-dir>/scripts/monitor.sh`\n2. If output starts with NEW:, means new coin joined AI500:\n   a. Use message tool to send Telegram notification:\n      🚨🚨🚨 AI500 New Coin Selected!\n      🆕 Coin name\n      ⭐ Score: xx\n      💰 Entry price: $xx\n   b. Perform complete analysis for new coin (OI, institutional fund flow, K-line) and send\n3. If output REMOVED:xxx → send: ⚠️ AI500 Coin Removed: xxx\n4. If output NO_CHANGE → end silently\n\nAPI Base: <BASE>  Key: <KEY>\nAuth: ?auth=KEY",
    "timeoutSeconds": 180
  },
  "delivery": { "mode": "none" }
}
```

Replace `<skill-dir>`, `<BASE>`, `<KEY>` with actual values.

## Alert Format

New coin alert (send via message tool to Telegram):

```
🚨🚨🚨 AI500 New Coin Selected!
🆕 XXXUSDT
⭐ Score: 75.3
💰 Entry price: $1.234
⏰ Just selected
```

Follow up with a detailed analysis code block including OI, fund flows, K-line for all timeframes.

### references/report-job.md

# Report Job — Cron Payload Template

Create with `cron add`:

```json
{
  "name": "NOFX AI500 30-minute Report",
  "schedule": { "kind": "every", "everyMs": 1800000 },
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "Generate NOFX AI500 periodic report.\n\nSteps:\n1. Call <BASE>/api/ai500/list?auth=<KEY> to get current selected coins\n2. For each coin, fetch the following data:\n   - OI: /api/oi/top-ranking and /api/oi/low-ranking (duration=5m,15m,30m,1h,4h,8h,24h)\n   - Institutional fund flow: /api/netflow/top-ranking and /api/netflow/low-ranking (type=institution, trade=future, same durations)\n   - Delta: /api/delta/list?symbol=XXX\n   - Long-short ratio: /api/long-short-ratio/list?symbol=XXX\n   - Funding rate: /api/funding-rate/top-ranking and /api/funding-rate/low-ranking\n3. K-line analysis: Use Binance public API to get K-line data for each coin\n   - https://fapi.binance.com/fapi/v1/klines?symbol=XXX&interval=15m&limit=10\n   - interval: 15m, 1h, 4h\n   Analysis: trend direction, bullish/bearish candle ratio, MA3 vs MA7, volume change, support/resistance\n4. Report format using box-drawing characters in code block\n5. Each coin includes: AI500 score, OI changes (multi-timeframe), institutional fund flow (multi-timeframe), K-line analysis\n6. OI and fund flow rankings show TOP8/LOW8 each\n7. Finally provide summary and trading suggestions\n\nUse message tool to send to telegram, target: <CHAT_ID>",
    "timeoutSeconds": 300
  },
  "delivery": { "mode": "announce" }
}
```

Replace `<BASE>`, `<KEY>`, `<CHAT_ID>` with actual values.

## Report Structure

```
╔══════════════════════════════════════╗
║   NOFX AI500 Intelligence Report     ║
║   <date> (<timezone>)                ║
║   Selected: N coins                  ║
╚══════════════════════════════════════╝

┌──────────────────────────────────────┐
│ 🪙 COINNAME  Score:XX.X  High:XX.X   │
│ Price:X.XXX Entry:X.XXX Gain:XX.X%   │
│ Funding:0.00X%                       │
├─ OI Changes ─────────────────────────┤
│ 5m:±X.XX% │ 15m:±X.XX% │ ...        │
├─ Institutional Flow ─────────────────┤
│ 1h:±$X.XM │ 4h:±$X.XM │ 24h:±$X.XM │
├─ K-line ─────────────────────────────┤
│ 15m: 📈/📉/↔️ │ MA Bull/Bear │ Vol±XX%│
│      Support:X.XX Resistance:X.XX    │
│ 1h:  ... │ 4h: ...                   │
└──────────────────────────────────────┘

(repeat per coin)

╔══════════════════════════════════════╗
║  OI Increase TOP8 / OI Decrease TOP8 ║
║  Inst. Inflow TOP8 / Outflow TOP8    ║
╚══════════════════════════════════════╝

╔══════════════════════════════════════╗
║  📋 Summary & Trading Suggestions     ║
║  • COIN1: Suggest...                 ║
║  • COIN2: Suggest...                 ║
╚══════════════════════════════════════╝
```

### references/video-pipeline.md

# Video Report Pipeline

Generate animated video reports from AI500 data using Remotion or Playwright screencast.

## Option A: Remotion (React-based)

Best for high-quality, consistent output with animated charts and transitions.

1. Build React components for each report section (title, coin detail, OI chart, flow chart, summary)
2. Use `@remotion/google-fonts` for Inter font family
3. Scene durations matched to TTS narration length + 1.5s buffer
4. Render: `npx remotion render CompositionId output.mp4`

## Option B: Playwright Screencast (HTML-based)

Best for rapid iteration. Build report as multi-page HTML with CSS animations.

**Critical**: Do NOT use auto-play opacity transitions — they cause flickering in Playwright screencast. Instead:
- Record each page separately via `showPage(n)` function
- Each page uses CSS `@keyframes` for element animations (fadeUp, slideIn, etc.)
- Combine segments with ffmpeg

### Per-Page Recording Script Pattern

```javascript
const { chromium } = require('playwright');
for (let page = 1; page <= totalPages; page++) {
  await browserPage.evaluate(n => showPage(n), page);
  // Start screencast, wait for animation duration, stop
}
```

## TTS Narration

Use MiniMax TTS API (`speech-02-hd` model, `cute_girl` voice):

```python
payload = {
    "model": "speech-02-hd",
    "text": narration_text,
    "stream": False,
    "voice_setting": {"voice_id": "cute_girl", "speed": 1.0, "vol": 1.0, "pitch": 0},
    "audio_setting": {"sample_rate": 32000, "bitrate": 128000, "format": "mp3"}
}
# POST to https://api.minimax.chat/v1/t2a_v2
# Response: data.data.audio (hex-encoded MP3)
```

## Assembly with ffmpeg

```bash
# Combine video segment + narration per page
ffmpeg -y -i segment_p1.webm -i narr1.mp3 -c:v libx264 -c:a aac -t <duration> page1.mp4

# Concat all pages
ffmpeg -y -f concat -i filelist.txt -c copy merged.mp4

# Add BGM (volume 0.10-0.12)
ffmpeg -y -i merged.mp4 -i bgm.mp3 \
  -filter_complex "[1:a]volume=0.12,afade=t=in:d=2,afade=t=out:st=<fade_start>:d=5[bgm];[0:a][bgm]amix=inputs=2:duration=first[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac final.mp4
```

## Design System

- Background: #080810 or #0C0C18
- Accent: Purple #7060F4/#8172FF
- Green: #00E096 (positive), Red: #FF405F (negative), Blue: #1F8BFF
- Cards: glassmorphism (rgba white background, blur, subtle border)
- Font: Inter (Google Fonts)
- Footer: VergeX branding bar


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tinkle-community",
  "slug": "nofx-ai500-report",
  "displayName": "NOFX AI500 Report",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1771356492592,
    "commit": "https://github.com/openclaw/skills/commit/1dbb7c83a4de2acb021d0d25053b495a352966f1"
  },
  "history": [
    {
      "version": "1.1.1",
      "publishedAt": 1771210127899,
      "commit": "https://github.com/openclaw/skills/commit/d7137f32eb65053a8ffbac99ee1514e3ad39fc8c"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1771090159227,
      "commit": "https://github.com/openclaw/skills/commit/de79cbbe082bb21a44318df7d56a006a54b254f9"
    }
  ]
}
```

### references/ai500-report.py

```python
#!/usr/bin/env python3
"""NOFX AI500 Report Generator - fetches real data via curl, outputs formatted report sections."""
import json, subprocess, sys
from datetime import datetime

BASE = "https://nofxos.ai"
KEY = "cm_568c67eae410d912c54c"
DURATIONS = ["5m", "15m", "30m", "1h", "4h", "8h", "24h"]

def curl_json(url):
    try:
        r = subprocess.run(["curl", "-s", "-f", url], capture_output=True, text=True, timeout=15)
        if r.returncode != 0:
            return None
        return json.loads(r.stdout)
    except:
        return None

def nofx(endpoint, params=""):
    url = f"{BASE}{endpoint}?auth={KEY}"
    if params:
        url += f"&{params}"
    return curl_json(url)

def binance_klines(symbol, interval, limit=10):
    return curl_json(f"https://fapi.binance.com/fapi/v1/klines?symbol={symbol}&interval={interval}&limit={limit}")

def analyze_klines(klines):
    if not klines or len(klines) < 7:
        return None
    closes = [float(k[4]) for k in klines]
    opens = [float(k[1]) for k in klines]
    highs = [float(k[2]) for k in klines]
    lows = [float(k[3]) for k in klines]
    volumes = [float(k[5]) for k in klines]
    
    last3 = closes[-3:]
    if last3[0] < last3[1] < last3[2]:
        trend = "📈Bullish"
    elif last3[0] > last3[1] > last3[2]:
        trend = "📉Bearish"
    else:
        trend = "↔️Sideways"
    
    bulls = sum(1 for i in range(len(klines)) if closes[i] >= opens[i])
    bears = len(klines) - bulls
    ma3 = sum(closes[-3:]) / 3
    ma7 = sum(closes[-7:]) / 7
    ma_align = "Bullish" if ma3 > ma7 else "Bearish"
    
    vol_recent = sum(volumes[-3:]) / 3
    vol_prev = sum(volumes[-6:-3]) / 3
    vol_chg = ((vol_recent - vol_prev) / vol_prev * 100) if vol_prev > 0 else 0
    
    return {
        "trend": trend, "bulls": bulls, "bears": bears,
        "ma_align": ma_align, "vol_chg": vol_chg,
        "support": min(lows), "resistance": max(highs),
        "price": closes[-1]
    }

def fmt_num(n):
    if n is None: return "N/A"
    n = float(n)
    sign = "+" if n >= 0 else ""
    an = abs(n)
    if an >= 1e9: return f"{sign}${n/1e9:.2f}B"
    elif an >= 1e6: return f"{sign}${n/1e6:.2f}M"
    elif an >= 1e3: return f"{sign}${n/1e3:.1f}K"
    else: return f"{sign}${n:.0f}"

def find_in_list(items, symbol_key, symbol):
    """Find symbol in a list of dicts."""
    sym = symbol.upper()
    for item in items:
        if isinstance(item, dict):
            s = item.get(symbol_key, "").upper()
            if sym in s or s in sym + "USDT":
                return item
    return None

def main():
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    # 1. AI500 list
    ai500 = nofx("/api/ai500/list")
    if not ai500 or not ai500.get("success"):
        print("ERROR: Failed to fetch AI500 list")
        sys.exit(1)
    
    coins = ai500["data"]["coins"]
    count = len(coins)
    sections = []
    
    # Header
    sections.append(f"""```
╔══════════════════════════════════════╗
║   NOFX AI500 Intelligence Report            ║
║   {now}                     ║
║   Active selections: {count} coins                   ║
╚══════════════════════════════════════╝
```""")
    
    # 2. Fetch all OI/netflow rankings
    oi_top = {}; oi_low = {}; nf_top = {}; nf_low = {}
    for d in DURATIONS:
        oi_top[d] = nofx("/api/oi/top-ranking", f"duration={d}")
        oi_low[d] = nofx("/api/oi/low-ranking", f"duration={d}")
        nf_top[d] = nofx("/api/netflow/top-ranking", f"type=institution&trade=future&duration={d}")
        nf_low[d] = nofx("/api/netflow/low-ranking", f"type=institution&trade=future&duration={d}")
    
    # Funding rate
    fr_top = nofx("/api/funding-rate/top-ranking")
    
    # 3. Per-coin detail
    for coin in coins:
        pair = coin["pair"]
        symbol = pair.replace("USDT", "")
        score = coin["score"]
        max_score = coin["max_score"]
        start_price = coin["start_price"]
        increase = coin["increase_percent"]
        
        # Find OI for this coin across durations
        oi_vals = {}
        oi_val_usd = {}
        for d in DURATIONS:
            val = None
            val_usd = None
            for src in [oi_top[d], oi_low[d]]:
                if src and src.get("success"):
                    positions = src.get("data", {}).get("positions", [])
                    found = find_in_list(positions, "symbol", pair)
                    if found:
                        val = found.get("oi_delta_percent")
                        val_usd = found.get("oi_delta_value")
                        break
            oi_vals[d] = val
            oi_val_usd[d] = val_usd
        
        # Find netflow for this coin
        nf_vals = {}
        for d in DURATIONS:
            val = None
            for src in [nf_top[d], nf_low[d]]:
                if src and src.get("success"):
                    netflows = src.get("data", {}).get("netflows", [])
                    found = find_in_list(netflows, "symbol", pair)
                    if found:
                        val = found.get("amount")
                        break
            nf_vals[d] = val
        
        # Funding rate - search in top data
        fr_val = None
        if fr_top and fr_top.get("success"):
            fr_data = fr_top.get("data", {})
            # Could be a single item or list
            if isinstance(fr_data, dict) and fr_data.get("symbol"):
                if pair.upper() in fr_data["symbol"].upper():
                    fr_val = fr_data.get("funding_rate")
        
        # K-line
        kline_analysis = {}
        for interval in ["15m", "1h", "4h"]:
            klines = binance_klines(pair, interval)
            if klines:
                kline_analysis[interval] = analyze_klines(klines)
        
        current_price = kline_analysis.get("15m", {}).get("price") if kline_analysis.get("15m") else None
        
        fr_str = f"{float(fr_val)*100:.4f}%" if fr_val else "N/A"
        price_str = f"${current_price}" if current_price else "N/A"
        
        # Format OI lines as table
        oi_lines = []
        for d in DURATIONS:
            v = oi_vals[d]
            usd = oi_val_usd[d]
            if v is not None:
                vf = float(v)
                icon = "🟢" if vf >= 0 else "🔴"
                pct_str = f"{icon}{vf:+.2f}%"
                if usd is not None:
                    usd_signed = abs(float(usd)) if vf >= 0 else -abs(float(usd))
                    usd_str = fmt_num(usd_signed)
                else:
                    usd_str = "—"
                oi_lines.append((d, pct_str, usd_str))
            else:
                oi_lines.append((d, "—", "—"))
        
        # Format netflow line
        nf_parts = []
        for d in ["1h", "4h", "8h", "24h"]:
            v = nf_vals[d]
            if v is not None:
                nf_parts.append(f"{d}:{fmt_num(v)}")
            else:
                nf_parts.append(f"{d}:—")
        
        # Build OI table rows
        oi_table = ""
        for d, pct, usd in oi_lines:
            oi_table += f"\n│ {d:>4}  │ {pct:<14} │ {usd:>10} │"
        
        s = f"""```
┌──────────────────────────────────────┐
│ 🪙 {symbol:<8} Score:{score:.1f}  Peak:{max_score:.1f}
│ Price:{price_str}  Entry:${start_price}
│ Return:{increase:.1f}%  FR:{fr_str}
├─ OI Changes ──────────────────────────────┤
│ Period│ Change         │    Value     │{oi_table}
├─ Inst. Flows ──────────────────────────┤
│ {' │ '.join(nf_parts)}
├─ K-line ──────────────────────────────────┤"""
        
        for interval in ["15m", "1h", "4h"]:
            ka = kline_analysis.get(interval)
            if ka:
                s += f"\n│ {interval}: {ka['trend']} Bull/Bear:{ka['bulls']}/{ka['bears']} {ka['ma_align']}"
                s += f"\n│     Vol:{ka['vol_chg']:+.1f}% Sup:{ka['support']} Res:{ka['resistance']}"
        
        s += "\n└──────────────────────────────────────┘\n```"
        sections.append(s)
    
    # 4. OI Rankings
    for d in ["1h", "4h", "24h"]:
        lines = [f"╔═ OI Rank {d} ══════════════════════════╗"]
        
        lines.append("║ 📈 Top 8 Increase:")
        top = oi_top[d]
        if top and top.get("success"):
            for item in top["data"].get("positions", [])[:8]:
                sym = item.get("symbol", "?").replace("USDT", "")
                pct = item.get("oi_delta_percent", 0)
                usd = item.get("oi_delta_value")
                usd_str = fmt_num(usd) if usd is not None else ""
                lines.append(f"║  {item.get('rank','-')}. {sym:<10} {float(pct):+.2f}%  {usd_str}")
        
        lines.append("║ 📉 Top 8 Decrease:")
        low = oi_low[d]
        if low and low.get("success"):
            for item in low["data"].get("positions", [])[:8]:
                sym = item.get("symbol", "?").replace("USDT", "")
                pct = item.get("oi_delta_percent", 0)
                usd = item.get("oi_delta_value")
                usd_str = fmt_num(usd) if usd is not None else ""
                lines.append(f"║  {item.get('rank','-')}. {sym:<10} {float(pct):+.2f}%  {usd_str}")
        
        lines.append("╚══════════════════════════════════════╝")
        sections.append("```\n" + "\n".join(lines) + "\n```")
    
    # 5. Netflow Rankings
    for d in ["1h", "4h", "24h"]:
        lines = [f"╔═ Inst. Flow {d} ════════════════════════╗"]
        
        lines.append("║ 💰 Top 8 Inflow:")
        top = nf_top[d]
        if top and top.get("success"):
            for item in top["data"].get("netflows", [])[:8]:
                sym = item.get("symbol", "?").replace("USDT", "")
                amt = item.get("amount", 0)
                lines.append(f"║  {item.get('rank','-')}. {sym:<10} {fmt_num(amt)}")
        
        lines.append("║ 💸 Top 8 Outflow:")
        low = nf_low[d]
        if low and low.get("success"):
            for item in low["data"].get("netflows", [])[:8]:
                sym = item.get("symbol", "?").replace("USDT", "")
                amt = item.get("amount", 0)
                lines.append(f"║  {item.get('rank','-')}. {sym:<10} {fmt_num(amt)}")
        
        lines.append("╚══════════════════════════════════════╝")
        sections.append("```\n" + "\n".join(lines) + "\n```")
    
    # 6. Summary
    summary_lines = ["╔══════════════════════════════════════╗",
                      "║  📋 Summary & Signals                    ║",
                      "╠══════════════════════════════════════╣"]
    for coin in coins:
        symbol = coin["pair"].replace("USDT", "")
        score = coin["score"]
        increase = coin["increase_percent"]
        # Check if coin has positive OI on 1h
        oi_1h = None
        if oi_top.get("1h") and oi_top["1h"].get("success"):
            found = find_in_list(oi_top["1h"]["data"].get("positions", []), "symbol", coin["pair"])
            if found:
                oi_1h = found.get("oi_delta_percent", 0)
        
        if oi_1h and float(oi_1h) > 1:
            signal = "📈 Strong OI increase, watch for long"
        elif oi_1h and float(oi_1h) < -1:
            signal = "📉 OI declining, watch for risk"
        else:
            signal = "↔️ OI stable, wait and see"
        
        summary_lines.append(f"║ • {symbol}: Score:{score:.1f} Return:{increase:.1f}%")
        summary_lines.append(f"║   {signal}")
    
    summary_lines.append("╚══════════════════════════════════════╝")
    sections.append("```\n" + "\n".join(summary_lines) + "\n```")
    
    # Output with separator
    print("===SECTION===".join(sections))

if __name__ == "__main__":
    main()
```

### scripts/monitor.sh

```shell
#!/bin/bash
# NOFX AI500 New Coin Monitor
# Compares API coin list against local known list
# Output: NEW:<json> | REMOVED:<coins> | NO_CHANGE

KEY="${NOFX_KEY:-cm_568c67eae410d912c54c}"
BASE="${NOFX_BASE:-https://nofxos.ai}"
KNOWN_FILE="${NOFX_KNOWN_FILE:-$HOME/.openclaw/workspace/nofx-ai500-known.json}"

RESPONSE=$(curl -s "${BASE}/api/ai500/list?auth=${KEY}")

CURRENT=$(echo "$RESPONSE" | python3 -c "
import sys, json
d = json.load(sys.stdin)
if d.get('success'):
    for c in d['data']['coins']:
        print(c['pair'])
")

if [ -f "$KNOWN_FILE" ]; then
    KNOWN=$(python3 -c "import json; print('\n'.join(json.load(open('$KNOWN_FILE'))))")
else
    KNOWN=""
fi

NEW_COINS=""
for coin in $CURRENT; do
    if ! echo "$KNOWN" | grep -q "^${coin}$"; then
        NEW_COINS="${NEW_COINS} ${coin}"
    fi
done

if [ -n "$NEW_COINS" ]; then
    NEW_JSON=$(echo "$RESPONSE" | python3 -c "
import sys, json
d = json.load(sys.stdin)
try:
    known = set(json.load(open('$KNOWN_FILE')))
except:
    known = set()
new_coins = [c for c in d['data']['coins'] if c['pair'] not in known]
json.dump(new_coins, sys.stdout, indent=2)
")
    # Update known list
    echo "$RESPONSE" | python3 -c "
import sys, json
d = json.load(sys.stdin)
pairs = [c['pair'] for c in d['data']['coins']]
try:
    old = json.load(open('$KNOWN_FILE'))
except:
    old = []
json.dump(list(set(old + pairs)), open('$KNOWN_FILE', 'w'))
"
    echo "NEW:${NEW_JSON}"
else
    REMOVED=""
    for coin in $KNOWN; do
        [ -n "$coin" ] && ! echo "$CURRENT" | grep -q "^${coin}$" && REMOVED="${REMOVED} ${coin}"
    done
    if [ -n "$REMOVED" ]; then
        echo "REMOVED:${REMOVED}"
        echo "$RESPONSE" | python3 -c "
import sys, json
d = json.load(sys.stdin)
json.dump([c['pair'] for c in d['data']['coins']], open('$KNOWN_FILE', 'w'))
"
    else
        echo "NO_CHANGE"
    fi
fi
```

