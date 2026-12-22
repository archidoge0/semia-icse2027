---
name: mootdx-china-stock-data
description: Fetch China A-share stock market data (bars, realtime quotes, tick-by-tick transactions) via mootdx/TDX protocol. Use when working with Chinese stock data, mootdx library, TDX quotes, intraday minute bars, transaction history, or real-time A-share market data.
---

# Mootdx China A-Share Stock Data Client

A wrapper around the `mootdx` library (TDX protocol) for fetching China A-share market data including K-line bars, real-time quotes, and tick-by-tick transaction records.

## Installation

```bash
pip install mootdx
```

> `mootdx` depends on `tdxpy` internally. Both are installed together.

### Verify & Demo

```bash
python scripts/setup_and_verify.py           # Install + verify + connectivity test
python scripts/setup_and_verify.py --check   # Verify only (skip install)
python scripts/setup_and_verify.py --demo    # Full API demo with real output
```

The `--demo` mode exercises every major API and prints real data — useful as a runnable reference for correct calling patterns.

## Critical: Time & Timezone Considerations

### Trading Hours (Beijing Time, UTC+8)

| Session | Time |
|---------|------|
| Morning | 09:30 - 11:30 (120 min) |
| Lunch break | 11:30 - 13:00 |
| Afternoon | 13:00 - 15:00 (120 min) |
| **Total** | **240 trading minutes/day** |

### Trading Time Bypass Patch

**Problem**: `mootdx` / `tdxpy` has a built-in `time_frame()` check that blocks API calls outside trading hours. On servers with non-Beijing timezone, this breaks even during valid trading hours.

**Solution**: Monkey-patch `tdxpy.hq.time_frame` to always return `True`:

```python
import tdxpy.hq
tdxpy.hq.time_frame = lambda: True
```

This patch is applied automatically during `MootdxClient.__init__()`. Without it, `transactions()` and `transaction()` calls will silently return empty results outside detected trading hours.

### Trading Calendar

When querying historical data, always check if a date is a trading day. Non-trading days (weekends, holidays) have no data. The client uses `TradingCalendarStrategy.is_trading_day(date_str)` for this — you must have a trading calendar service available.

### Date/Time Parameter Formats

| Parameter | Format | Example |
|-----------|--------|---------|
| `date` | `YYYYMMDD` | `"20250210"` |
| `time` | `HH:MM:SS` or `HH:MM` | `"10:30:00"` or `"10:30"` |

## Stock Code Format

mootdx uses **pure numeric codes** (TDX format). Convert from standard format:

| Standard Format | TDX Format | Market |
|----------------|------------|--------|
| `000001.SZ` | `000001` | Shenzhen |
| `600300.SH` | `600300` | Shanghai |
| `300750.SZ` | `300750` | Shenzhen (ChiNext) |
| `688001.SH` | `688001` | Shanghai (STAR) |

**Conversion**: Strip the `.SH` / `.SZ` / `.BJ` suffix.

> **Important**: mootdx does NOT support Beijing Stock Exchange (`.BJ`) stocks. Filter them out before calling.

## API Reference

### 1. Initialize Client

```python
from mootdx.quotes import Quotes
client = Quotes.factory(market='std')
```

### 2. `get_bars()` — K-Line / Candlestick Data

Fetch historical or real-time K-line bars.

```python
await client.get_bars(
    stock_code="000001.SZ",   # Standard format (auto-converted)
    frequency=7,               # K-line period (see table below)
    offset=240,                # Number of bars to fetch
    date="20250210",           # Optional: specific date (YYYYMMDD)
    time="10:30:00",           # Optional: specific time (HH:MM:SS)
    filter_by_time=True        # Filter to closest bar matching time
)
```

**Frequency codes:**

| Code | Period |
|------|--------|
| 7 | 1-minute bars |
| 8 | 1-minute bars (alternative) |
| 4 | Daily bars |
| 9 | Daily bars (alternative) |

**Return format** (list of dicts):

```python
{
    "stock_code": "000001.SZ",
    "datetime": "2025-02-10 10:30:00",
    "open": 12.50,
    "high": 12.65,
    "low": 12.45,
    "close": 12.60,
    "vol": 150000.0,
    "amount": 1890000.0
}
```

**Start position calculation**: For historical dates, the `start` parameter is calculated as the number of trading minutes (for 1-min bars) or trading days (for daily bars) between now and the target datetime. This accounts for:
- Whether today is a trading day
- Current trading session status (pre-market / in-session / post-market)
- Lunch break gap (11:30-13:00)

### 3. `get_realtime_quote()` — Single Stock Real-Time Quote

```python
await client.get_realtime_quote(stock_code="000001.SZ")
```

**Returns** (dict): Price, OHLC, volume, amount, and full Level-2 order book (5-level bid/ask):

```python
{
    "stock_code": "000001.SZ",
    "price": 12.60,
    "last_close": 12.50,
    "open": 12.45, "high": 12.65, "low": 12.40,
    "volume": 5000000, "amount": 63000000,
    "bid1": 12.59, "bid2": 12.58, ..., "bid5": 12.55,
    "ask1": 12.60, "ask2": 12.61, ..., "ask5": 12.65,
    "bid_vol1": 500, ..., "ask_vol5": 300,
    "pct_chg": 0.8
}
```

### 4. `get_realtime_quotes()` — Batch Real-Time Quotes

Native batch interface — much faster than looping `get_realtime_quote()`.

```python
await client.get_realtime_quotes(["000001.SZ", "600300.SH", "300750.SZ"])
```

**Returns** (list of dicts):

```python
{
    "stock_code": "000001.SZ",
    "trade_date": "2025-02-10",
    "open": 12.45, "high": 12.65, "low": 12.40, "close": 12.60,
    "pre_close": 12.50,
    "change": 0.15,
    "pct_chg": 1.2048,
    "vol": 5000000.0,
    "amount": 63000000.0,
    "is_realtime": true
}
```

> `pct_chg` is calculated from **today's open price**, not previous close.

### 5. `get_batch_bars()` — Batch K-Line Data

Parallel fetch K-line bars for multiple stocks with concurrency control.

```python
await client.get_batch_bars(
    stock_codes=["000001.SZ", "600300.SH"],
    date="20250210",
    time="10:30:00",
    max_concurrent=10
)
```

**Returns**: `Dict[str, List[Dict]]` — `{stock_code: [bar_data, ...]}`

### 6. `get_transactions_history()` — Historical Tick Data

Tick-by-tick transaction records for a specific historical date.

```python
await client.get_transactions_history(
    stock_code="000001.SZ",
    date="20250210",         # Required: YYYYMMDD
    start=0,
    offset=1000
)
```

**Returns** (list of dicts):

```python
{
    "stock_code": "000001.SZ",
    "time": "09:30:05",
    "price": 12.50,
    "vol": 100,
    "buyorsell": 0,          # 0=buy, 1=sell, 2=neutral
    "num": 5,                # Number of trades in this tick
    "volume": 100
}
```

### 7. `get_transactions_realtime()` — Real-Time Tick Data

Today's live tick-by-tick transaction stream.

```python
await client.get_transactions_realtime(
    stock_code="000001.SZ",
    start=0,
    offset=1000
)
```

Same return format as `get_transactions_history()`.

### 8. `get_transactions_with_fallback()` — Tick Data with Fallback

Tries real-time first, falls back to today's historical data if empty.

```python
await client.get_transactions_with_fallback(
    stock_code="000001.SZ",
    start=0, offset=1000,
    use_history_fallback=True
)
```

## Raw mootdx API (Low-Level)

If using `mootdx` directly without the wrapper:

```python
from mootdx.quotes import Quotes

client = Quotes.factory(market='std')

# K-line bars
df = client.bars(symbol="000001", frequency=7, start=0, offset=240)

# Real-time quotes (supports list of symbols for batch)
df = client.quotes(symbol="000001")
df = client.quotes(symbol=["000001", "600300"])

# Historical transactions
df = client.transactions(symbol="000001", start=0, offset=1000, date="20250210")

# Real-time transactions
df = client.transaction(symbol="000001", start=0, offset=1000)
```

> All raw APIs return **pandas DataFrames**.

## Common Pitfalls

1. **Empty results outside trading hours**: Apply the `time_frame` patch (see above)
2. **Beijing Exchange stocks**: `.BJ` codes are NOT supported — always filter them out
3. **Rate limiting**: Default rate limit is 0.005s between calls; adjust if connection drops
4. **Weekend/holiday queries**: Always validate against trading calendar before querying
5. **1-min bar offset calculation**: Must account for 240 trading minutes/day with lunch gap

## Additional Resources

- For detailed method signatures and time calculation logic, see [api-reference.md](api-reference.md)

## [Additional Markdown]

### api-reference.md

# Mootdx API Reference — Detailed

## Time Calculation Logic

### 1-Minute Bar Start Position Calculation

When fetching 1-minute bars for a **specific historical datetime**, the `start` parameter must be calculated as the total number of trading minutes between "now" and the target datetime.

#### Algorithm

```
total_offset = today_minutes + middle_trading_days * 240 + target_day_minutes
```

Where:
- **today_minutes**: Trading minutes elapsed today
  - If today is NOT a trading day: `0`
  - If before 09:30: `0`
  - If between 09:30-11:30: `current_time - 09:30` (in minutes)
  - If between 11:30-13:00: `120` (full morning session)
  - If between 13:00-15:00: `120 + (current_time - 13:00)`
  - If after 15:00: `240` (full day)

- **middle_trading_days**: Number of complete trading days between target date and today (exclusive of both endpoints)

- **target_day_minutes**: Minutes from target time to 15:00 close on the target date
  - Calculated using `_calculate_minutes_to_market_close(target_time)`
  - Accounts for morning session (09:30-11:30) and afternoon session (13:00-15:00) separately
  - Lunch break (11:30-13:00) is excluded from the count

#### Intraday Minute Calculation

To calculate trading minutes between two times on the same day:

```python
def calculate_intraday_minutes(start_time, end_time):
    """
    Trading sessions:
      Morning:   09:30 - 11:30
      Afternoon: 13:00 - 15:00
    Lunch break (11:30-13:00) is excluded.
    """
    total = 0
    # Morning overlap
    morning_start = max(start_time, time(9, 30))
    morning_end = min(end_time, time(11, 30))
    if morning_end > morning_start:
        total += (morning_end - morning_start) in minutes

    # Afternoon overlap
    afternoon_start = max(start_time, time(13, 0))
    afternoon_end = min(end_time, time(15, 0))
    if afternoon_end > afternoon_start:
        total += (afternoon_end - afternoon_start) in minutes

    return total
```

### Daily Bar Start Position Calculation

For daily bars, `start` is the index in the most-recent-first list of trading days:
- Today → `start = 0`
- Previous trading day → `start = 1`
- N trading days ago → `start = N`

Uses the trading calendar to skip weekends/holidays.

### Time Filtering Behavior

When both `date` and `time` are provided to `get_bars()`:

1. **Trading day + valid time** → Filter to the bar closest to the specified time
2. **Non-trading day** → Return the closing bar (15:00) of the nearest prior trading day
3. **Future date** → Return the closing bar of the most recent trading day
4. **Today + before market open** → Return latest available data (start=0)

The `filter_by_time` parameter controls whether time filtering is applied:
- `True` (default): Returns the single bar closest to the specified time
- `False`: Returns all fetched bars without filtering (useful for batch operations)

---

## Complete Method Signatures

### `get_bars()`

```python
async def get_bars(
    stock_code: str,           # "000001.SZ" format
    frequency: int = 7,        # 4=daily, 7=1min, 8=1min, 9=daily
    offset: int = 240,         # Number of bars
    date: Optional[str] = None,     # "YYYYMMDD" or None for latest
    time: Optional[str] = None,     # "HH:MM:SS" or "HH:MM" or None
    filter_by_time: bool = True     # Filter results to nearest bar
) -> List[Dict[str, Any]]
```

### `get_realtime_quote()`

```python
async def get_realtime_quote(
    stock_code: str            # "000001.SZ" — SH/SZ only, no BJ
) -> Dict[str, Any]
```

Returns empty dict `{}` for unsupported exchanges (BJ) or errors.

### `get_realtime_quotes()`

```python
async def get_realtime_quotes(
    stock_codes: List[str]     # ["000001.SZ", "600300.SH"]
) -> List[Dict[str, Any]]
```

Uses native mootdx batch capability. BJ stocks are silently skipped.

### `get_batch_bars()`

```python
async def get_batch_bars(
    stock_codes: List[str],
    date: Optional[str] = None,
    time: Optional[str] = None,
    max_concurrent: int = 10   # Concurrency limit via asyncio.Semaphore
) -> Dict[str, List[Dict[str, Any]]]
```

Internally calls `get_bars()` per stock with `filter_by_time=False`.

### `get_batch_realtime_quotes()`

```python
async def get_batch_realtime_quotes(
    stock_codes: List[str],
    max_concurrent: int = 20   # Deprecated, kept for compatibility
) -> Dict[str, Dict[str, Any]]
```

Delegates to `get_realtime_quotes()`. Returns `{stock_code: quote_data}`.

### `get_transactions_history()`

```python
async def get_transactions_history(
    stock_code: str,
    date: str,                 # Required: "YYYYMMDD"
    start: int = 0,
    offset: int = 1000
) -> List[Dict[str, Any]]
```

### `get_transactions_realtime()`

```python
async def get_transactions_realtime(
    stock_code: str,
    start: int = 0,
    offset: int = 1000
) -> List[Dict[str, Any]]
```

### `get_transactions_with_fallback()`

```python
async def get_transactions_with_fallback(
    stock_code: str,
    start: int = 0,
    offset: int = 1000,
    use_history_fallback: bool = True   # Try history if realtime is empty
) -> List[Dict[str, Any]]
```

---

## Market Detection

Stock codes are auto-detected to their exchange:

| Prefix | Exchange |
|--------|----------|
| `000`, `001`, `002`, `003`, `300` | Shenzhen (SZ) |
| `600`, `601`, `603`, `605`, `688` | Shanghai (SH) |
| Other | Default to Shenzhen |

---

## Rate Limiting

Default rate limit: **0.005 seconds** between API calls (200 calls/sec theoretical max).

The `BaseDataSource` parent class provides `_rate_limit_wait()` for automatic throttling. Some methods (like `get_bars`) have rate limiting commented out for performance — re-enable if experiencing connection drops.

---

## Error Handling

All methods follow the pattern:
1. Try the operation
2. On failure, call `_handle_error(exception, context_message)` which logs and returns empty results (`[]` or `{}`)
3. Never raise exceptions to callers — always return empty data on failure

This design ensures batch operations continue even if individual stock queries fail.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wangdinglu",
  "slug": "free-a-share-real-time-data",
  "displayName": "Free A Share Real Time Data",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770646239742,
    "commit": "https://github.com/openclaw/skills/commit/52f2b8328446a5f3ec035bcb3cfb98a7eda10665"
  },
  "history": []
}
```

### scripts/setup_and_verify.py

```python
"""
Mootdx Setup & Verification Script

Usage:
    python setup_and_verify.py              # Install + verify + connectivity test
    python setup_and_verify.py --check      # Verify only (no install)
    python setup_and_verify.py --demo       # Run a full API demo after verification
"""

import subprocess
import sys
import argparse


# ── Install ──────────────────────────────────────────────────────────────────

def install():
    """Install mootdx via pip."""
    print("Installing mootdx...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "mootdx"])
    print()


# ── Verify ───────────────────────────────────────────────────────────────────

def verify() -> bool:
    """Check that all required packages are importable."""
    ok = True
    for pkg, label in [("mootdx", "mootdx"), ("tdxpy", "tdxpy (internal dep)"), ("pandas", "pandas")]:
        try:
            mod = __import__(pkg)
            ver = getattr(mod, "__version__", "OK")
            print(f"  [OK] {label} — {ver}")
        except ImportError:
            print(f"  [FAIL] {label} — not installed")
            ok = False
    return ok


# ── Time-frame Patch ─────────────────────────────────────────────────────────

def apply_time_frame_patch():
    """
    Bypass tdxpy's trading-hour check.
    Without this, transaction() / transactions() silently return empty
    results when the server timezone != Asia/Shanghai.
    """
    import tdxpy.hq
    tdxpy.hq.time_frame = lambda: True
    print("  [OK] time_frame patch applied (trading-hour bypass)")


# ── Connectivity Test ────────────────────────────────────────────────────────

def test_connectivity() -> bool:
    """Quick TDX server connection test using daily bars."""
    from mootdx.quotes import Quotes

    print("\nTesting TDX server connectivity...")
    try:
        client = Quotes.factory(market='std')
        df = client.bars(symbol='000001', frequency=9, start=0, offset=1)
        if not df.empty:
            row = df.iloc[0]
            print(f"  [OK] Received data — 000001 (Ping An Bank)")
            print(f"       datetime={row.get('datetime')}, close={row.get('close')}")
            return True
        else:
            print("  [WARN] Connected but received empty data (may be outside trading hours)")
            return True  # connection itself worked
    except Exception as e:
        print(f"  [FAIL] Connection failed: {e}")
        return False


# ── Full API Demo ────────────────────────────────────────────────────────────

def run_demo():
    """
    Demonstrate all major mootdx APIs.
    This is the most useful part for a model — it shows correct calling
    patterns with real output, so the model can copy/adapt them.
    """
    from mootdx.quotes import Quotes
    import tdxpy.hq

    # Always apply patch first
    tdxpy.hq.time_frame = lambda: True

    client = Quotes.factory(market='std')
    symbol = '000001'  # Ping An Bank

    print("\n" + "=" * 60)
    print("MOOTDX API DEMO — All raw APIs return pandas DataFrames")
    print("=" * 60)

    # 1. Daily bars
    print("\n── 1. Daily K-line bars (frequency=9, last 5 days) ──")
    df = client.bars(symbol=symbol, frequency=9, start=0, offset=5)
    print(df.to_string(index=False))

    # 2. 1-minute bars
    print("\n── 2. 1-Minute K-line bars (frequency=7, last 10 bars) ──")
    df = client.bars(symbol=symbol, frequency=7, start=0, offset=10)
    print(df.to_string(index=False))

    # 3. Real-time quote (single)
    print("\n── 3. Real-time quote (single stock) ──")
    df = client.quotes(symbol=symbol)
    if not df.empty:
        cols = ['code', 'price', 'open', 'high', 'low', 'vol', 'bid1', 'ask1']
        available_cols = [c for c in cols if c in df.columns]
        print(df[available_cols].to_string(index=False))
    else:
        print("  (empty — market may be closed)")

    # 4. Real-time quotes (batch)
    print("\n── 4. Real-time quotes (batch — native multi-symbol) ──")
    df = client.quotes(symbol=['000001', '600519', '300750'])
    if not df.empty:
        cols = ['code', 'price', 'open', 'high', 'low', 'vol']
        available_cols = [c for c in cols if c in df.columns]
        print(df[available_cols].to_string(index=False))
    else:
        print("  (empty — market may be closed)")

    # 5. Real-time tick transactions
    print("\n── 5. Real-time tick transactions (last 10) ──")
    df = client.transaction(symbol=symbol, start=0, offset=10)
    if df is not None and not df.empty:
        print(df.to_string(index=False))
    else:
        print("  (empty — market may be closed)")

    # 6. Historical tick transactions
    print("\n── 6. Historical tick transactions ──")
    # Use a recent trading day
    from datetime import datetime, timedelta
    # Try last 5 weekdays to find a trading day
    for i in range(1, 6):
        d = datetime.now() - timedelta(days=i)
        if d.weekday() < 5:  # skip weekends
            date_str = d.strftime('%Y%m%d')
            df = client.transactions(symbol=symbol, start=0, offset=10, date=date_str)
            if df is not None and not df.empty:
                print(f"  Date: {date_str}")
                print(df.to_string(index=False))
                break
    else:
        print("  (no recent trading day data found)")

    print("\n" + "=" * 60)
    print("DEMO COMPLETE")
    print("=" * 60)


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Mootdx setup & verification")
    parser.add_argument("--check", action="store_true", help="Verify only, skip install")
    parser.add_argument("--demo", action="store_true", help="Run full API demo after verification")
    args = parser.parse_args()

    if not args.check:
        install()

    print("Verifying packages...")
    if not verify():
        print("\nSome packages are missing. Run without --check to install.")
        sys.exit(1)

    apply_time_frame_patch()

    if not test_connectivity():
        print("\nConnectivity test failed. Check network or TDX server status.")
        sys.exit(1)

    if args.demo:
        run_demo()

    print("\nAll good. mootdx is ready to use.")


if __name__ == "__main__":
    main()
```

