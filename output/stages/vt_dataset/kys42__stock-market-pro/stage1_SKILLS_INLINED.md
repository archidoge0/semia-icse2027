---
name: stock-market-pro
description: >-
  Yahoo Finance (yfinance) powered stock analysis skill: quotes, fundamentals,
  ASCII trends, high-resolution charts (RSI/MACD/BB/VWAP/ATR), plus optional
  web add-ons (news + browser-first options/flow).
---

# Stock Market Pro

**Stock Market Pro** is a fast, local-first market research toolkit.
Get clean price + fundamentals, generate publication-ready charts with indicator panels (RSI/MACD/BB/VWAP/ATR), and run a one-shot report that outputs both a summary and a high-res PNG.
Optional add-ons: quick news link sweep (DDG) + browser-first options/flow (Unusual Whales).

## What you can do
- Get **real-time quotes** (price + change)
- Summarize **fundamentals** (Market Cap, Forward PE, EPS, ROE)
- Print **ASCII trends** (terminal-friendly)
- Generate **high-resolution PNG charts** with overlays/panels:
  - RSI / MACD / Bollinger Bands / VWAP / ATR
- Run a **one-shot report** that prints a compact summary and emits a chart path
- Search **news links** via DuckDuckGo (ddgs)
- Open **options / flow pages** (browser-first, Unusual Whales)

---

## Commands (Local)

> This skill uses `uv run --script` for dependency handling.
> If you don't have `uv`: install from https://github.com/astral-sh/uv

### 1) Quotes
```bash
uv run --script scripts/yf.py price TSLA
# shorthand
uv run --script scripts/yf.py TSLA
```

### 2) Fundamentals
```bash
uv run --script scripts/yf.py fundamentals NVDA
```

### 3) ASCII trend
```bash
uv run --script scripts/yf.py history AAPL 6mo
```

### 4) Pro chart (PNG)
```bash
# candlestick (default)
uv run --script scripts/yf.py pro 000660.KS 6mo

# line chart
uv run --script scripts/yf.py pro 000660.KS 6mo line
```

#### Indicators (optional)
```bash
uv run --script scripts/yf.py pro TSLA 6mo --rsi --macd --bb
uv run --script scripts/yf.py pro TSLA 6mo --vwap --atr
```

- `--rsi` : RSI(14)
- `--macd`: MACD(12,26,9)
- `--bb`  : Bollinger Bands(20,2)
- `--vwap`: VWAP (cumulative over the selected range)
- `--atr` : ATR(14)

### 5) One-shot report
Prints a compact text summary and generates a chart PNG.

```bash
uv run --script scripts/yf.py report 000660.KS 6mo
# output includes: CHART_PATH:/tmp/<...>.png
```

> Optional web add-ons (news/options) can be appended by the agent workflow.

---

## Web Add-ons (Optional)

### A) News search (DuckDuckGo via `ddgs`)
This skill vendors a helper script (`scripts/ddg_search.py`).

Dependency:
```bash
pip3 install -U ddgs
```

Run:
```bash
python3 scripts/news.py NVDA --max 8
# or
python3 scripts/ddg_search.py "NVDA earnings guidance" --kind news --max 8 --out md
```

### B) Options / Flow (browser-first)
Unusual Whales frequently blocks scraping/headless access.
So the recommended approach is: **open the pages in a browser and summarize what you can see**.

Quick link helper:
```bash
python3 scripts/options_links.py NVDA
```

Common URLs:
- `https://unusualwhales.com/stock/{TICKER}/overview`
- `https://unusualwhales.com/live-options-flow?ticker_symbol={TICKER}`
- `https://unusualwhales.com/stock/{TICKER}/options-flow-history`

---

## Subcommands (yf.py)
`yf.py` supports:
- `price`
- `fundamentals`
- `history`
- `pro`
- `chart` (alias)
- `report`
- `option` (best-effort; browser fallback recommended)

Check:
```bash
python3 scripts/yf.py --help
```

## Ticker examples
- US: `AAPL`, `NVDA`, `TSLA`
- KR: `005930.KS`, `000660.KS`
- Crypto: `BTC-USD`, `ETH-KRW`
- FX: `USDKRW=X`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kys42",
  "slug": "stock-market-pro",
  "displayName": "Stock Market Pro",
  "latest": {
    "version": "1.2.12",
    "publishedAt": 1771174597458,
    "commit": "https://github.com/openclaw/skills/commit/aeec01b229a11546ce62e3f92480dca0404a2be4"
  },
  "history": [
    {
      "version": "1.2.11",
      "publishedAt": 1771174316303,
      "commit": "https://github.com/openclaw/skills/commit/6696780bdd1a5edf3f0945d5fa979b77f16fda2c"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1769671465508,
      "commit": "https://github.com/clawdbot/skills/commit/b4a079cf878e1a9937b92bf7e30151cbaa907ba1"
    }
  ]
}
```

### scripts/ddg_search.py

```python
#!/usr/bin/env python3
"""DuckDuckGo search helper (ddgs).

This is vendored into the skill so the published package is self-contained.

Dependency
- pip install -U ddgs

Usage examples
- python3 scripts/ddg_search.py "NVDA latest news" --kind news --max 8 --out md
- python3 scripts/ddg_search.py "Tesla stock ticker" --kind text --max 5 --out md
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any, Iterable, List


def _load_ddgs():
    try:
        from ddgs import DDGS  # type: ignore

        return DDGS
    except Exception:
        # Back-compat fallback (older name)
        try:
            from duckduckgo_search import DDGS  # type: ignore

            return DDGS
        except Exception as e:
            raise RuntimeError("Missing dependency. Install with: pip3 install -U ddgs") from e


def _iter_results(ddgs: Any, kind: str, query: str, **kwargs) -> Iterable[dict]:
    if kind == "text":
        return ddgs.text(query, **kwargs)
    if kind == "news":
        return ddgs.news(query, **kwargs)
    if kind == "images":
        return ddgs.images(query, **kwargs)
    if kind == "videos":
        return ddgs.videos(query, **kwargs)
    if kind == "books":
        return ddgs.books(query, **kwargs)
    raise ValueError(f"Unknown kind: {kind}")


def main(argv: List[str]) -> int:
    p = argparse.ArgumentParser(description="DuckDuckGo search helper (ddgs)")
    p.add_argument("query", help="Search query")
    p.add_argument(
        "--kind",
        choices=["text", "news", "images", "videos", "books"],
        default="text",
        help="Search type",
    )
    p.add_argument("--max", type=int, default=8, dest="max_results")
    p.add_argument("--region", default="kr-kr")
    p.add_argument("--safesearch", default="moderate", choices=["on", "moderate", "off"])
    p.add_argument("--timelimit", default=None, help="d|w|m|y (optional)")
    p.add_argument(
        "--backend",
        default="auto",
        help='ddgs backend (text/news). e.g. "duckduckgo" or "auto"',
    )
    p.add_argument(
        "--proxy",
        default=None,
        help='Proxy URL (http/https/socks5). For Tor Browser: "tb" (socks5://127.0.0.1:9150) if supported by ddgs.',
    )
    p.add_argument("--timeout", type=int, default=10)
    p.add_argument("--verify", default="true", choices=["true", "false"], help="TLS verify")
    p.add_argument(
        "--out",
        choices=["json", "jsonl", "md"],
        default="json",
        help="Output format",
    )

    args = p.parse_args(argv)

    DDGS = _load_ddgs()

    verify: Any = args.verify == "true"

    ddgs = DDGS(proxy=args.proxy, timeout=args.timeout, verify=verify)

    kwargs: dict[str, Any] = {
        "region": args.region,
        "safesearch": args.safesearch,
        "timelimit": args.timelimit,
        "max_results": args.max_results,
    }

    if args.kind in ("text", "news"):
        kwargs["backend"] = args.backend

    results = list(_iter_results(ddgs, args.kind, args.query, **kwargs))

    if args.out == "json":
        sys.stdout.write(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
        return 0

    if args.out == "jsonl":
        for r in results:
            sys.stdout.write(json.dumps(r, ensure_ascii=False) + "\n")
        return 0

    # md
    for i, r in enumerate(results, 1):
        title = r.get("title") or r.get("name") or "(no title)"
        href = r.get("href") or r.get("url") or ""
        body = r.get("body") or r.get("snippet") or ""
        sys.stdout.write(f"{i}. [{title}]({href})\n")
        if body:
            sys.stdout.write(f"   - {body.strip()}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```

### scripts/news.py

```python
#!/usr/bin/env python3
"""News search shortcut for this skill.

Uses DuckDuckGo via ddgs. This is intentionally simple: it prints a small list
of links + snippets in Markdown.

Dependency:
- pip install -U ddgs

Example:
- python3 scripts/news.py NVDA --max 8
- python3 scripts/news.py "Tesla earnings" --max 8
"""

from __future__ import annotations

import argparse
import subprocess
import sys


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description="News search (DDG via ddgs)")
    p.add_argument("query", help="Ticker or free-form query")
    p.add_argument("--max", type=int, default=8)
    p.add_argument("--region", default="us-en")
    p.add_argument("--timelimit", default="w", help="d|w|m|y")
    args = p.parse_args(argv)

    # Delegate to the vendored ddg_search helper.
    cmd = [
        sys.executable,
        "scripts/ddg_search.py",
        f"{args.query} latest news earnings guidance",
        "--kind",
        "news",
        "--max",
        str(args.max),
        "--region",
        args.region,
        "--timelimit",
        args.timelimit,
        "--out",
        "md",
    ]
    return subprocess.call(cmd)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```

### scripts/options_links.py

```python
#!/usr/bin/env python3
"""Print Unusual Whales links for a ticker.

This skill keeps options/flow analysis browser-first. This helper just prints
URLs so the agent/user can open them quickly.

Example:
- python3 scripts/options_links.py NVDA
"""

from __future__ import annotations

import argparse


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description="Unusual Whales links")
    p.add_argument("ticker", help="Ticker (e.g., NVDA, 000660.KS)")
    args = p.parse_args(argv)

    t = args.ticker
    print("Overview:")
    print(f"https://unusualwhales.com/stock/{t}/overview")
    print("Live options flow (ticker filter):")
    print(f"https://unusualwhales.com/live-options-flow?ticker_symbol={t}")
    print("Options flow history:")
    print(f"https://unusualwhales.com/stock/{t}/options-flow-history")
    return 0


if __name__ == "__main__":
    import sys

    raise SystemExit(main(sys.argv[1:]))
```

### scripts/uw.py

```python
#!/usr/bin/env python3
# /// script
# dependencies = [
#   "playwright",
#   "rich",
#   "pandas"
# ]
# ///

import sys
import asyncio
import re
import signal
from playwright.async_api import async_playwright
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.live import Live

console = Console()

def parse_val(val_str):
    """Parses strings like '$1.31b', '$512.30m', '1,258,024' into numbers."""
    if not val_str or val_str == "-": return 0
    val_str = val_str.replace('$', '').replace(',', '').lower()
    multiplier = 1
    if 'b' in val_str:
        multiplier = 1_000_000_000
        val_str = val_str.replace('b', '')
    elif 'm' in val_str:
        multiplier = 1_000_000
        val_str = val_str.replace('m', '')
    elif 'k' in val_str:
        multiplier = 1_000
        val_str = val_str.replace('k', '')
    try:
        return float(val_str) * multiplier
    except:
        return 0

async def fetch_advanced_options(ticker):
    """Scrape UW option stats + (when available) a small sample of live flow.

    Hard constraints:
    - Must never hang indefinitely (timeouts + outer guard).
    - Free tier only has detailed live flow for: JPM, INTC, IWM, XSP.

    NOTE: In some environments Playwright can stall at launch/navigation.
    We wrap launch/navigation calls with asyncio.wait_for AND a process-level alarm.
    """

    url = f"https://unusualwhales.com/stock/{ticker}/overview"

    async with async_playwright() as p:
        # Browser launch can occasionally hang → hard cap
        browser = await asyncio.wait_for(
            p.chromium.launch(
                headless=True,
                args=["--disable-gpu", "--no-sandbox"],
            ),
            timeout=10,
        )
        context = await asyncio.wait_for(
            browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            ),
            timeout=5,
        )
        page = await asyncio.wait_for(context.new_page(), timeout=5)

        # Default timeouts (ms) to avoid indefinite waits
        page.set_default_timeout(8_000)
        page.set_default_navigation_timeout(12_000)

        overview = {}
        detailed_flow = []

        try:
            # 1. Overview Page Data (always attempt this)
            await page.goto(url, wait_until="domcontentloaded")
            await page.wait_for_timeout(800)  # allow client-rendered stats
            await page.wait_for_selector("text=Put Call Ratio", timeout=20_000)
            
            async def get_val(label):
                try:
                    element = page.locator(f"text='{label}' >> xpath=..").locator("div,span,p").last
                    return await element.inner_text()
                except: return "N/A"

            overview = {
                "pc_ratio": await get_val("Put Call Ratio"),
                "put_vol": await get_val("Put Volume"),
                "call_vol": await get_val("Call Volume"),
                "put_prem": await get_val("Put Premium"),
                "call_prem": await get_val("Call Premium"),
                "sentiment": "N/A" # Default, will try to get from element
            }
            
            sent_elem = page.locator("div:has-text('🐂'), div:has-text('🐻')").filter(has_text="%").first
            if await sent_elem.count() > 0:
                overview["sentiment"] = await sent_elem.inner_text()
            else: # Fallback if specific emoji not found, try a more general sentiment text
                general_sentiment_match = await page.locator("text=/\d+% (Bullish|Bearish|Neutral)/").first.inner_text()
                if general_sentiment_match:
                    overview["sentiment"] = general_sentiment_match


            # 2. Live Flow Data (conditional, only for free tickers)
            FREE_FLOW_TICKERS = ["JPM", "INTC", "IWM", "XSP"] # Per Unusual Whales free tier
            
            if ticker.upper() in FREE_FLOW_TICKERS:
                flow_url = f"https://unusualwhales.com/live-options-flow?ticker_symbol={ticker}"
                await page.goto(flow_url, wait_until="domcontentloaded")
                await page.wait_for_timeout(1200)  # allow table render
                
                # Check for the actual data table, not just a message saying "no data"
                # This selector is robust to empty tables vs. "no data" messages
                data_rows = await page.locator("table tr:has-not(th)").all()
                
                for row in data_rows[:30]: # Limit to first 30 rows for efficiency and relevance
                    cols = await row.locator("td").all()
                    if len(cols) >= 20: # Ensure enough columns for parsing
                        try:
                            # Adjusted column indices based on my previous manual observation and robustness
                            # Need to be careful with exact index as site might change, prioritizing common ones
                            # Time (cols[0]), Side (cols[3]), Contract (cols[4]), Type (cols[5]), DTE (cols[6])
                            # Stock (cols[7]), Bid-Ask (cols[8]), Spot (cols[9]), Size (cols[10]), Premium (cols[11])
                            # Volume (cols[12]), OI (cols[13]), Chain Bid/Ask (cols[14]), Legs (cols[15]), Code (cols[16])
                            # Flags (cols[17]), Tags (cols[18]), Sentiment (cols[19])
                            
                            contract_text = await cols[4].inner_text()
                            strike_match = re.findall(r'\d+\.?\d*', contract_text)
                            strike = strike_match[0] if strike_match else "N/A"
                            
                            # Using the observed column indices again, if they've shifted from prev attempt
                            # Let's assume most relevant ones for deep dive are Premium, Vol, OI, Sentiment
                            prem_val = parse_val(await cols[11].inner_text()) # Premium often col 11 or 12
                            vol_val = parse_val(await cols[12].inner_text())  # Volume often col 12 or 13
                            oi_val = parse_val(await cols[13].inner_text())    # OI often col 13 or 14
                            sent_val = await cols[19].inner_text() # Sentiment should be consistent
                            
                            detailed_flow.append({
                                "strike": strike,
                                "premium": prem_val,
                                "volume": vol_val,
                                "oi": oi_val,
                                "vol_gt_oi": vol_val > oi_val and oi_val > 0,
                                "sentiment": sent_val
                            })
                        except Exception as parse_e:
                            # print(f"Warning: Could not parse flow row: {parse_e}") # For debugging
                            continue # Skip malformed rows
            
        except Exception as e:
            # Handle potential timeout or navigation errors for either page
            return f"Error during scraping for {ticker}: {str(e)}"
        finally:
            await browser.close()
        
        return {"overview": overview, "flow": detailed_flow}

def print_advanced_report(ticker, data):
    if isinstance(data, str):
        console.print(f"[red]{data}[/red]")
        return

    ov = data.get('overview', {})
    flow = data.get('flow', [])

    # 1. Overview Panel
    ov_table = Table.grid(expand=True)
    ov_table.add_column(style="cyan", justify="left")
    ov_table.add_column(style="magenta", justify="right")
    
    # Check if overview data is actually populated
    if ov:
        ov_table.add_row("Put/Call Ratio", ov.get('pc_ratio', 'N/A'))
        ov_table.add_row("Call Premium", ov.get('call_prem', 'N/A'))
        ov_table.add_row("Put Premium", ov.get('put_prem', 'N/A'))
        
        sent_text = ov.get('sentiment', 'N/A')
        sent_color = "green" if "🐂" in sent_text or "Bullish" in sent_text else "red" if "🐻" in sent_text or "Bearish" in sent_text else "yellow"
        
        console.print(Panel(ov_table, title=f"🐳 {ticker} Option Overview", border_style="bright_blue"))
        console.print(Panel(f"Market Sentiment: [{sent_color}]{sent_text}[/{sent_color}]", box=None, justify="center"))
    else:
        console.print(Panel(f"[red]Could not retrieve overview data for {ticker}.[/red]", border_style="red"))


    # 2. Advanced Insights (only if flow data is available)
    if flow:
        whales = [f for f in flow if f['premium'] >= 100000] # $100k+ premium
        unusual_vol_gt_oi = [f for f in flow if f['vol_gt_oi']]
        
        # Target Strike Estimation (simple mode: most frequent strike)
        strikes = [f['strike'] for f in flow if f['strike'] != "N/A"]
        target_strike = max(set(strikes), key=strikes.count) if strikes else "N/A"

        # Calculate sentiment breakdown from flow for the last few trades
        flow_bull_count = sum(1 for f in flow if "bullish" in f['sentiment'].lower())
        flow_bear_count = sum(1 for f in flow if "bearish" in f['sentiment'].lower())
        total_flow_sentiment_trades = flow_bull_count + flow_bear_count
        
        flow_sentiment_display = "N/A"
        if total_flow_sentiment_trades > 0:
            flow_bull_pct = (flow_bull_count / total_flow_sentiment_trades) * 100
            flow_bear_pct = (flow_bear_count / total_flow_sentiment_trades) * 100
            flow_sentiment_display = f"[green]{flow_bull_pct:.1f}% Bullish[/green] | [red]{flow_bear_pct:.1f}% Bearish[/red]"

        insight_text = f"🎯 [bold]Most Active Strike:[/bold] ${target_strike}\n"
        insight_text += f"📊 [bold]Recent Flow Sentiment:[/bold] {flow_sentiment_display}\n"
        insight_text += f"🐋 [bold]Large Whale Trades (>$100k):[/bold] {len(whales)} detected\n"
        insight_text += f"⚠️ [bold]Unusual Entries (Volume > OI):[/bold] {len(unusual_vol_gt_oi)} detected (potential new positions)"
        
        console.print(Panel(insight_text, title="🔍 Deep Insights from Live Flow", border_style="yellow"))
        
        if whales:
            w_table = Table(title="Top Whale Bets (>$100k Premium)", box=None)
            w_table.add_column("Strike", style="cyan")
            w_table.add_column("Premium", style="green")
            w_table.add_column("Sentiment", style="bold")
            for w in whales[:5]: # Show top 5 whale trades
                w_color = "green" if "bullish" in w['sentiment'].lower() else "red"
                w_table.add_row(f"${w['strike']}", f"${w['premium']:,.0f}", f"[{w_color}]{w['sentiment']}[/{w_color}]")
            console.print(w_table)
    else:
        console.print(Panel("[dim]Detailed live option flow data is not available for this ticker (free tier limitation or no recent trades).[/dim]", border_style="dim"))


class _AlarmTimeout(Exception):
    pass


def _alarm_handler(signum, frame):
    raise _AlarmTimeout()


async def _run_with_timeout(ticker: str, total_timeout_s: int = 20):
    """Global timeout guard.

    Why both?
    - asyncio.wait_for covers awaited coroutines
    - signal alarm covers rare stalls where the event loop doesn't progress
    """
    try:
        signal.signal(signal.SIGALRM, _alarm_handler)
        signal.alarm(total_timeout_s)
        return await asyncio.wait_for(fetch_advanced_options(ticker), timeout=total_timeout_s)
    except asyncio.TimeoutError:
        return f"Error during scraping for {ticker}: TIMEOUT after {total_timeout_s}s"
    except _AlarmTimeout:
        return f"Error during scraping for {ticker}: ALARM TIMEOUT after {total_timeout_s}s"
    finally:
        try:
            signal.alarm(0)
        except Exception:
            pass


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python uw.py TICKER")
        sys.exit(1)

    ticker = sys.argv[1].upper()
    total_timeout_s = 25

    with console.status(f"[bold green]Scraping Option Data for {ticker} (UW, timeout {total_timeout_s}s)..."):
        data = asyncio.run(_run_with_timeout(ticker, total_timeout_s=total_timeout_s))

    print_advanced_report(ticker, data)
```

### scripts/yf.py

```python
#!/usr/bin/env python3
# /// script
# dependencies = [
#   "yfinance",
#   "rich",
#   "pandas",
#   "plotille",
#   "matplotlib",
#   "mplfinance"
# ]
# ///

import sys
import yfinance as yf
import pandas as pd
import plotille
import matplotlib.pyplot as plt
import mplfinance as mpf
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import print as rprint
import os
import subprocess

console = Console()

def _has_data(s: pd.Series) -> bool:
    """Return True if a Series-like has at least one non-NaN value."""
    try:
        return s is not None and hasattr(s, "dropna") and not s.dropna().empty
    except Exception:
        return False

# --- Technical Indicators ---

def calc_rsi(close: pd.Series, window: int = 14) -> pd.Series:
    delta = close.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.ewm(alpha=1/window, adjust=False, min_periods=window).mean()
    avg_loss = loss.ewm(alpha=1/window, adjust=False, min_periods=window).mean()
    rs = avg_gain / avg_loss.replace(0, pd.NA)
    rsi = 100 - (100 / (1 + rs))
    return rsi


def calc_macd(close: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9):
    ema_fast = close.ewm(span=fast, adjust=False, min_periods=fast).mean()
    ema_slow = close.ewm(span=slow, adjust=False, min_periods=slow).mean()
    macd = ema_fast - ema_slow
    sig = macd.ewm(span=signal, adjust=False, min_periods=signal).mean()
    hist = macd - sig
    return macd, sig, hist


def calc_bbands(close: pd.Series, window: int = 20, n_std: float = 2.0):
    ma = close.rolling(window=window, min_periods=window).mean()
    std = close.rolling(window=window, min_periods=window).std(ddof=0)
    upper = ma + n_std * std
    lower = ma - n_std * std
    return upper, ma, lower


def calc_vwap(df: pd.DataFrame) -> pd.Series:
    # VWAP over the provided window (cumulative over the selected period)
    typical_price = (df['High'] + df['Low'] + df['Close']) / 3
    vol = df['Volume'].fillna(0)
    tpv = (typical_price * vol).cumsum()
    vwap = tpv / vol.cumsum().replace(0, pd.NA)
    return vwap


def calc_atr(df: pd.DataFrame, window: int = 14) -> pd.Series:
    high = df['High']
    low = df['Low']
    close = df['Close']
    prev_close = close.shift(1)
    tr = pd.concat([
        (high - low),
        (high - prev_close).abs(),
        (low - prev_close).abs(),
    ], axis=1).max(axis=1)
    atr = tr.ewm(alpha=1/window, adjust=False, min_periods=window).mean()
    return atr

def get_ticker_info(symbol):
    ticker = yf.Ticker(symbol)
    try:
        info = ticker.info
        if not info or ('regularMarketPrice' not in info and 'currentPrice' not in info):
            if not info.get('symbol'): return None, None
        return ticker, info
    except:
        return None, None

def show_price(symbol, ticker, info):
    current = info.get('regularMarketPrice') or info.get('currentPrice')
    prev_close = info.get('regularMarketPreviousClose') or info.get('previousClose')
    if current is None: return
    change = current - prev_close
    pct_change = (change / prev_close) * 100
    color = "green" if change >= 0 else "red"
    sign = "+" if change >= 0 else ""
    table = Table(title=f"Price: {info.get('longName', symbol)}")
    table.add_column("Property", style="cyan")
    table.add_column("Value", style="magenta")
    table.add_row("Symbol", symbol)
    table.add_row("Current Price", f"{current:,.2f} {info.get('currency', '')}")
    table.add_row("Change", f"[{color}]{sign}{change:,.2f} ({sign}{pct_change:.2f}%)[/{color}]")
    console.print(table)

def show_fundamentals(symbol, ticker, info):
    table = Table(title=f"Fundamentals: {info.get('longName', symbol)}")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="magenta")
    metrics = [
        ("Market Cap", info.get('marketCap')),
        ("PE Ratio", info.get('forwardPE')),
        ("EPS", info.get('trailingEps')),
        ("ROE", info.get('returnOnEquity')),
    ]
    for name, val in metrics:
        table.add_row(name, str(val))
    console.print(table)

def show_history(symbol, ticker, period="1mo"):
    hist = ticker.history(period=period)
    chart = plotille.plot(hist.index, hist['Close'], height=15, width=60)
    console.print(Panel(chart, title=f"Chart: {symbol}", border_style="green"))

def save_pro_chart(symbol, ticker, period="3mo", chart_type='candle', indicators=None):
    indicators = indicators or {}
    hist = ticker.history(period=period)
    if hist.empty:
        return None

    # Normalize index/name for mplfinance
    hist = hist.copy()
    if not isinstance(hist.index, pd.DatetimeIndex):
        hist.index = pd.to_datetime(hist.index)

    path = f"/tmp/{symbol}_pro.png"
    mc = mpf.make_marketcolors(up='red', down='blue', inherit=True)
    s  = mpf.make_mpf_style(marketcolors=mc, gridstyle='--', y_on_right=True)

    addplots = []
    panel_ratios = [6, 2]  # main + volume
    next_panel = 2  # reserve panel 1 for volume

    close = hist['Close']

    # Overlays on main panel (0)
    if indicators.get('bb'):
        upper, mid, lower = calc_bbands(close)
        if _has_data(upper):
            addplots.append(mpf.make_addplot(upper, color='gray', width=0.8, panel=0))
            addplots.append(mpf.make_addplot(mid,   color='dimgray', width=0.8, panel=0))
            addplots.append(mpf.make_addplot(lower, color='gray', width=0.8, panel=0))

    if indicators.get('vwap'):
        vwap = calc_vwap(hist)
        if _has_data(vwap):
            addplots.append(mpf.make_addplot(vwap, color='purple', width=1.0, panel=0))

    # RSI panel
    if indicators.get('rsi'):
        rsi = calc_rsi(close)
        if _has_data(rsi):
            rsi_panel = next_panel
            next_panel += 1
            panel_ratios.append(2)
            addplots.append(mpf.make_addplot(rsi, panel=rsi_panel, color='orange', width=1.0, ylabel='RSI'))
            addplots.append(mpf.make_addplot(pd.Series(70, index=hist.index), panel=rsi_panel, color='gray', linestyle='--', width=0.7))
            addplots.append(mpf.make_addplot(pd.Series(30, index=hist.index), panel=rsi_panel, color='gray', linestyle='--', width=0.7))

    # MACD panel
    if indicators.get('macd'):
        macd, sig, histo = calc_macd(close)
        if _has_data(macd):
            macd_panel = next_panel
            next_panel += 1
            panel_ratios.append(2)
            addplots.append(mpf.make_addplot(macd, panel=macd_panel, color='blue', width=1.0, ylabel='MACD'))
            addplots.append(mpf.make_addplot(sig, panel=macd_panel, color='red', width=1.0))
            bar_colors = histo.apply(lambda x: 'green' if x >= 0 else 'red').tolist()
            addplots.append(mpf.make_addplot(histo, panel=macd_panel, type='bar', color=bar_colors, alpha=0.35))

    # ATR panel
    if indicators.get('atr'):
        atr = calc_atr(hist)
        if _has_data(atr):
            atr_panel = next_panel
            next_panel += 1
            panel_ratios.append(2)
            addplots.append(mpf.make_addplot(atr, panel=atr_panel, color='teal', width=1.0, ylabel='ATR'))

    # Assemble plot
    plot_kwargs = dict(
        type=chart_type,
        volume=True,
        volume_panel=1,
        title=f"\n{symbol} Analysis ({period})",
        style=s,
        mav=(5, 20, 60),
        savefig=path,
    )

    if addplots:
        plot_kwargs['addplot'] = addplots
        plot_kwargs['panel_ratios'] = tuple(panel_ratios)

    mpf.plot(hist, **plot_kwargs)
    return path

def show_report(symbol, ticker, info, period="6mo"):
    # 1. Price & Change Summary
    current = info.get('regularMarketPrice') or info.get('currentPrice')
    prev_close = info.get('regularMarketPreviousClose') or info.get('previousClose')
    change = current - prev_close if current and prev_close else 0
    pct_change = (change / prev_close) * 100 if prev_close else 0
    
    # 2. Fundamentals Summary
    mcap = info.get('marketCap', 0)
    pe = info.get('forwardPE', 'N/A')
    
    # 3. Technical Indicators (latest)
    hist = ticker.history(period=period)
    if hist.empty:
        rprint("[red]No history data for report[/red]")
        return
    
    close = hist['Close']
    
    rsi_series = calc_rsi(close)
    rsi_val = rsi_series.iloc[-1] if _has_data(rsi_series) else "N/A"
    rsi_label = ""
    if isinstance(rsi_val, (int, float)):
        rsi_label = f" ({'Overbought' if rsi_val > 70 else 'Oversold' if rsi_val < 30 else 'Neutral'})"
    
    upper, mid, lower = calc_bbands(close)
    bb_display = "N/A"
    if _has_data(upper) and _has_data(lower) and (upper.iloc[-1] != lower.iloc[-1]):
        bb_pos = (close.iloc[-1] - lower.iloc[-1]) / (upper.iloc[-1] - lower.iloc[-1]) * 100
        bb_label = f" ({'Upper' if bb_pos > 80 else 'Lower' if bb_pos < 20 else 'Middle'})"
        bb_display = f"{bb_pos:.1f}%{bb_label}"
        
    macd, sig, histo = calc_macd(close)
    macd_val = macd.iloc[-1] if _has_data(macd) else "N/A"
    macd_sig = sig.iloc[-1] if _has_data(sig) else "N/A"
    macd_label = ""
    if isinstance(macd_val, (int, float)) and isinstance(macd_sig, (int, float)):
        macd_label = f" ({'Bullish' if macd_val > macd_sig else 'Bearish'})"
    
    # 4. Generate Chart (with main indicators)
    indicators = {'rsi': True, 'macd': True, 'bb': True}
    chart_path = save_pro_chart(symbol, ticker, period=period, indicators=indicators)
    
    # 5. Build Rich Report
    color = "green" if change >= 0 else "red"
    sign = "+" if change >= 0 else ""
    
    rsi_val_str = f"{rsi_val:.1f}" if isinstance(rsi_val, (int, float)) else "N/A"
    macd_val_str = f"{macd_val:.2f}" if isinstance(macd_val, (int, float)) else "N/A"
    macd_sig_str = f"{macd_sig:.2f}" if isinstance(macd_sig, (int, float)) else "N/A"
    
    report_title = f"🚀 [bold]{info.get('longName', symbol)}[/bold] Analysis Report"
    content = f"""
[bold cyan]● Market Quote[/bold cyan]
  Price: [bold]{current:,.2f} {info.get('currency', '')}[/bold]
  Change: [{color}]{sign}{change:,.2f} ({sign}{pct_change:.2f}%)[/{color}]

[bold cyan]● Fundamentals[/bold cyan]
  Market Cap: {mcap/1e9:,.1f}B | Forward PE: {pe}

[bold cyan]● Technical Signals (Latest)[/bold cyan]
  RSI(14): {rsi_val_str}{rsi_label}
  BB Position: {bb_display}
  MACD: {macd_val_str} | Signal: {macd_sig_str}{macd_label}
"""
    rprint(Panel(content.strip(), title=report_title, border_style="bright_blue"))
    if chart_path:
        print(f"CHART_PATH:{chart_path}")

def main():
    if len(sys.argv) < 2: sys.exit(1)
    
    import argparse
    parser = argparse.ArgumentParser(description="Stock Info Explorer")
    parser.add_argument("cmd", choices=["price", "fundamentals", "history", "pro", "chart", "report", "option"], nargs='?', default="price")
    parser.add_argument("symbol", help="Stock ticker symbol")
    parser.add_argument("period", nargs='?', default="3mo")
    parser.add_argument("chart_type", nargs='?', default="candle")
    parser.add_argument("--rsi", action="store_true")
    parser.add_argument("--macd", action="store_true")
    parser.add_argument("--bb", action="store_true")
    parser.add_argument("--vwap", action="store_true")
    parser.add_argument("--atr", action="store_true")
    
    # Backward compatibility for positional args or simple 'yf.py TSLA'
    args_list = sys.argv[1:]
    if len(args_list) > 0 and args_list[0] not in ["price", "fundamentals", "history", "pro", "chart", "report", "option"]:
        args_list.insert(0, "price")
    
    args = parser.parse_args(args_list)
    
    cmd = args.cmd
    symbol = args.symbol
    period = args.period
    chart_type = args.chart_type
    
    indicators = {
        'rsi': args.rsi,
        'macd': args.macd,
        'bb': args.bb,
        'vwap': args.vwap,
        'atr': args.atr
    }

    # option command does not require yfinance lookup
    if cmd == "option":
        uw_path = f"{os.path.dirname(__file__)}/uw.py"
        try:
            cp = subprocess.run(
                ["python3", uw_path, symbol],
                capture_output=True,
                text=True,
                timeout=25,
            )
            out = (cp.stdout or "").strip()
            err = (cp.stderr or "").strip()
            if out:
                print(out)
            if cp.returncode != 0:
                print(f"[option] exit_code={cp.returncode}")
                if err:
                    print(err)
        except subprocess.TimeoutExpired:
            print("[option] TIMEOUT: option scrape exceeded 25s and was safely aborted.")
            print("[option] tip: free tier detailed flow is limited (JPM/INTC/IWM/XSP).")
        return

    ticker, info = get_ticker_info(symbol)
    if not ticker: sys.exit(1)

    if cmd == "price": show_price(symbol, ticker, info)
    elif cmd == "fundamentals": show_fundamentals(symbol, ticker, info)
    elif cmd == "history": show_history(symbol, ticker, period=period)
    elif cmd == "report": show_report(symbol, ticker, info, period=period)
    elif cmd == "option":
        uw_path = f"{os.path.dirname(__file__)}/uw.py"
        try:
            cp = subprocess.run(
                ["python3", uw_path, symbol],
                capture_output=True,
                text=True,
                timeout=25,
            )
            out = (cp.stdout or "").strip()
            err = (cp.stderr or "").strip()
            if out:
                print(out)
            if cp.returncode != 0:
                print(f"[option] exit_code={cp.returncode}")
                if err:
                    print(err)
        except subprocess.TimeoutExpired:
            print("[option] TIMEOUT: option scrape exceeded 25s and was safely aborted.")
            print("[option] tip: free tier detailed flow is limited (JPM/INTC/IWM/XSP).")
    elif cmd == "pro":
        path = save_pro_chart(symbol, ticker, period=period, chart_type=chart_type, indicators=indicators)
        if path: print(f"CHART_PATH:{path}")
        
        # Summary for indicators
        hist = ticker.history(period=period)
        if not hist.empty:
            close = hist['Close']
            summary_parts = []
            if args.rsi:
                rsi_val = calc_rsi(close).iloc[-1]
                summary_parts.append(f"RSI: {rsi_val:.1f}")
            if args.bb:
                upper, mid, lower = calc_bbands(close)
                bb_pos = (close.iloc[-1] - lower.iloc[-1]) / (upper.iloc[-1] - lower.iloc[-1]) * 100
                summary_parts.append(f"BB Pos: {bb_pos:.1f}%")
            if summary_parts:
                rprint(f"[cyan]Indicator Summary:[/cyan] {' | '.join(summary_parts)}")

    elif cmd == "chart":
        hist = ticker.history(period=period)
        plt.figure(figsize=(10,6))
        plt.plot(hist.index, hist['Close'])
        path = f"/tmp/{symbol}_simple.png"
        plt.savefig(path)
        plt.close()
        print(f"CHART_PATH:{path}")
    else:
        show_price(symbol, ticker, info)

if __name__ == "__main__":
    main()
```

