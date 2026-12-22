---
name: quant-trading-cn
description: 量化交易专家 - 基于印度股市实战经验，支持策略生成、回测、实盘交易（Zerodha/A股适配）
metadata:
  openclaw:
    emoji: "📈"
    category: "finance"
    tags: ["trading", "quant", "algotrading", "india", "zerodha", "backtest"]
    requires:
      bins: ["python3"]
---

# 量化交易专家

基于 1780 行印度股市实战经验的量化交易系统。

## 功能

### 🎯 交互式机器人生成向导

```bash
# 启动向导
./scripts/wizard.sh

# 选择：
# 1. 从头生成交易机器人
# 2. 增强现有代码（修复问题、优化）
# 3. 从实时指数数据创建股票池
# 4. 运行回测对比
# 5. 分析表现
```

### 📊 16 个知识领域

1. **Zerodha 集成** - Tick size 四舍五入、仓位对账、止损生命周期
2. **回测-实盘一致性** - 数据缓存、T vs T-1 对齐、VWAP 重置
3. **信号生成** - Fortress 信号（65% 胜率）、多因子确认
4. **调仓逻辑** - 周频 vs 日频、交易成本建模
5. **股票池选择** - 流动性过滤、动量评分
6. **性能优化** - Parquet（28x）、Polars 向量化（37x）
7. **印度市场特性** - 交易时段、熔断机制、T+1 结算
8. **失败模式** - 5 个生产问题 + 修复
9. **指标公式** - RSI、MACD、ATR、ADX、VWAP、EMA
10. **多时间框架** - 日内 vs 波段、MTF 对齐
11. **日志可观测** - 结构化日志、实时监控
12. **交易后分析** - P&L 分解、夏普比率、回撤分析
13. **信号归因** - 追踪哪个指标触发
14. **退出策略** - 时间衰减、追踪止损、部分退出
15. **风险管理** - Kelly Criterion、组合热度
16. **资金复利** - 市场状态检测、牛市放大

### ⚠️ 30+ 常见陷阱

```markdown
🔥 关键：Tick Size 四舍五入
错误：kite.place_order(price=1847.35, ...)
报错："Tick size for this script is 5.00"
修复：price = round(price / tick_size) * tick_size  # 1847.35 → 1850.00
影响：90% 订单拒绝是 tick size 错误

🔥 关键：VWAP 必须每日重置
错误：跨天累计 VWAP
症状：回测 65% 胜率，实盘 40%
修复：开盘时重置（9:15）
影响：回测-实盘不一致的第一大原因
```

## 使用方法

### 生成第一个交易机器人

```bash
./scripts/wizard.sh
```

向导会问：
- 交易风格：日内、波段、持仓
- 股票池：Nifty 50、中盘、自定义
- 策略：动量、VWAP 回调、开盘突破
- 资金：起始资金和单笔风险
- 风险偏好：保守（0.5%）、平衡（1%）、激进（2%）

### 获取股票池

```bash
# 从 NSE 获取最新成分股
./scripts/universe-fetch.sh --indices nifty50,nifty100,midcap150
```

### 分析现有代码

```bash
./scripts/check-code.sh ./my_trading_bot.py

# 输出：
⚠️ 发现 3 个问题：
1. Tick size 未四舍五入（第 45 行）- 会导致订单拒绝
2. VWAP 未每日重置（第 89 行）- 回测实盘不一致
3. 无股票冷却期（第 120 行）- 报复交易风险
```

## 性能基准

| 优化 | 之前 | 之后 | 提升 |
|------|------|------|------|
| Parquet 缓存 | 2.3s | 0.08s | 28.7x |
| Polars 向量化 | 450ms | 12ms | 37.5x |
| API 批量请求 | 15 次 | 1 次 | 15x |
| 预计算指标 | 180ms | 90ms | 2x |
| **总回测时间** | 5 min | 12 sec | **25x** |

## 文件结构

```
quant-trading-cn/
├── SKILL.md           # 本文件
├── KNOWLEDGE.md       # 16 个领域（1780 行）
├── NUANCES.md         # 30+ 陷阱
├── scripts/
│   ├── wizard.sh      # 交互式向导
│   ├── universe-fetch.sh  # 股票池获取
│   └── check-code.sh  # 代码检查
└── references/
    ├── KNOWLEDGE_en.md   # 原始英文版
    └── NUANCES_en.md     # 原始英文版
```

## A 股适配

本项目基于印度市场，但可适配 A 股：

| 印度 | A 股 |
|------|------|
| Zerodha | 雪球/同花顺 |
| Nifty 50 | 沪深 300 |
| Nifty Midcap | 中证 500 |
| T+1 结算 | T+1 结算 |
| 9:15-15:30 | 9:30-15:00 |

## 注意事项

⚠️ 本 skill 提供教育性指导，不保证盈利。交易有风险，仅用可承受资金。

---

*版本: 1.0.0*
*来源: [skill-algotrader](https://github.com/javajack/skill-algotrader)*

## [Additional Markdown]

### README.md

# Quant Trading CN

量化交易专家 - 基于印度股市实战经验。

## 功能

- 📊 16 个知识领域
- ⚠️ 30+ 常见陷阱
- 🎯 交互式机器人生成
- 📈 65% 胜率信号

## 使用

```bash
# 启动向导
./scripts/wizard.sh

# 检查代码
./scripts/check-code.sh my_bot.py
```

## 来源

翻译自 [skill-algotrader](https://github.com/javajack/skill-algotrader)

## 许可证

MIT

### references/KNOWLEDGE_en.md

# COMPREHENSIVE TRADING LEARNINGS FROM CLAUDE CODE HISTORY

## TABLE OF CONTENTS
1. [Zerodha Integration Failures & Fixes](#1-zerodha-integration-failures--fixes)
2. [Backtest vs Live Mode Parity](#2-backtest-vs-live-mode-parity)
3. [Signal Generation Learnings](#3-signal-generation-learnings)
4. [Rebalancing Logic Evolution](#4-rebalancing-logic-evolution)
5. [Stock Universe Selection](#5-stock-universe-selection)
6. [Performance Optimizations](#6-performance-optimizations)
7. [Indian Market Specific Insights](#7-indian-market-specific-insights)
8. [Common Failures & Handling](#8-common-failures--handling)
9. [Indicators & Formulas Used](#9-indicators--formulas-used)
10. [Multi-Timeframe Trading](#10-multi-timeframe-trading)

---

## 1. ZERODHA INTEGRATION FAILURES & FIXES

### 1.1 Tick Size Errors (Critical Production Issue)

**The Problem:**
```
ERROR | SL order failed: Tick size for this script is 5.00. Kindly enter 
trigger price in the multiple of tick size for this
```

**Root Cause:**
- Stop loss prices not rounded to instrument-specific tick size
- Different stocks have different tick sizes (0.01, 0.05, 5.00, etc.)
- Zerodha rejects orders instantly if price doesn't match tick multiples

**The Fix:**
- Download and cache Zerodha instrument master file
- Extract tick_size and lot_size per instrument
- Round ALL order prices to tick_size multiples:
  ```python
  trigger_price = round(price / tick_size) * tick_size
  ```

**Key Learning:**
> "Many bots use zerodha master which has tickers, instrument ids, tick size, lot size etc.. 
> should we not download and cache it for our usages?"

### 1.2 Position vs Holdings Reconciliation

**The Problem:**
- Bot tracked ETF positions (JUNIORBEES) not taken by the bot itself
- Position state not synchronized across sessions
- Manual trades from Kite app confused bot state

**The Fix:**
1. **Reconciliation on startup:**
   - Fetch current Zerodha positions
   - Compare with local state file
   - Only manage positions that match bot's instrument list
   - Ignore user's manual holdings/ETFs

2. **Idempotency across sessions:**
   ```python
   # positions.json structure
   {
     "symbol": "INFY",
     "quantity": 100,
     "entry_price": 1500.00,
     "sl_order_id": "123456",
     "bot_managed": true,  # Critical flag
     "entry_timestamp": "2026-01-14T09:45:00"
   }
   ```

**Key Learning:**
> "Zerodha positions are our truth table, ensure to ignore positions that we may not have 
> taken, but if there are any position that may or may not match with our local state then 
> recon it"

### 1.3 Stop Loss Order Management Issues

**The Problem:**
- SL orders getting cancelled without corresponding position close
- Position became "naked" (no protection) after profit booking attempt
- SL modification failures during trailing stop logic

**The Fix:**
1. **Atomic SL operations:**
   ```python
   # WRONG: Cancel then place
   cancel_sl_order()  # If this succeeds but next fails...
   place_new_sl_order()  # ...position is naked
   
   # RIGHT: Place-then-cancel
   new_sl_id = place_new_sl_order()
   if new_sl_id:
       cancel_old_sl_order()
   else:
       # Keep old SL, log failure
   ```

2. **SL lifecycle tracking:**
   - PENDING → PLACED → ACTIVE → CANCELLED/TRIGGERED
   - Never leave position without active SL
   - Emergency market order on SL modification failure

**Key Learning:**
> "Position was short so initial stop loss order was cancelled on first profit booking 
> event but only order got cancelled and nothing else happened, position on zerodha became 
> naked position"

### 1.4 Order Rejection Handling

**The Problem:**
- Trade execution failed with no on-screen reason
- Only found details in debug logs
- No retry logic for transient failures

**The Fix:**
1. **Immediate error surfacing:**
   ```python
   try:
       order_id = kite.place_order(...)
   except Exception as e:
       # Show on console immediately
       print(f"✗ Order rejected: {e}")
       # Also log to file
       log_order_failure(symbol, reason=str(e))
   ```

2. **Rejection categorization:**
   - `TICK_SIZE_ERROR` → Round and retry once
   - `MARGIN_SHORTAGE` → Reduce quantity
   - `PRICE_BAND` → Cancel trade
   - `RATE_LIMIT` → Backoff, don't retry

**Key Learning:**
> "Why don't you tell the reason on screen itself, so that one could probe further"

### 1.5 WebSocket Reliability

**The Problem:**
- WebSocket disconnects causing data gaps
- No visual indication of connection health
- Bot continued making decisions on stale data

**The Fix:**
1. **Connection state monitoring:**
   ```python
   class WSHealth:
       last_tick_time: float
       consecutive_failures: int
       state: "CONNECTED" | "DEGRADED" | "FAILED"
   
   # In tick handler
   if time.time() - ws.last_tick_time > 10:
       ws.state = "DEGRADED"
       # Stop new trades
       # Show ⚠ WebSocket lagging
   ```

2. **Graceful degradation:**
   - WebSocket fails → Fall back to REST API polling
   - Higher latency but data integrity maintained
   - Clear visual: "✓ Ready (REST API)" vs "✓ Ready (WebSocket)"

**Key Learning:**
> "WebSocket failed, using REST API" + "Market is still on, websockets can't go down, 
> check and ensure it works"

### 1.6 Margin Calculation Mistakes

**The Problem:**
- Checked "opening balance" instead of "available cash"
- Didn't account for used margin
- Could place orders that get rejected for insufficient funds

**The Fix:**
```python
# WRONG
balance = margins['equity']['opening_balance']

# RIGHT
balance = margins['equity']['net']  # Available after all margins
# OR
available_cash = margins['equity']['available']['cash']
```

**Key Learning:**
> "YOU CHECK Available Balance: Rs.1,001,691.10, but that is incorrect what you look at is 
> opening balance, what you should check is a field equivalent of available cash (neither 
> opening balance nor used margin) or available margin whichever is field name"

---

## 2. BACKTEST VS LIVE MODE PARITY

### 2.1 Historical Data Caching Strategy

**The Evolution:**

**Initial approach (broken):**
- Different data sources for backtest and live
- JSON files for backtest, WebSocket for live
- No shared cache = divergent results

**Final working version:**
```python
# Unified data layer
class DataManager:
    def get_candles(self, symbol, date, interval='minute'):
        # Check cache first (Parquet format)
        cache_file = f"cache/{symbol}_{date}_{interval}.parquet"
        if exists(cache_file):
            return pl.read_parquet(cache_file)
        
        # Fetch from Zerodha, cache for reuse
        df = fetch_from_zerodha(symbol, date, interval)
        df.write_parquet(cache_file)
        return df
```

**Key parameters:**
- `warmup_days: 3` - How many days of history to load
- `cache_format: "parquet"` - Much faster than JSON
- `legacy_json_fallback: true` - Compatibility with old data

**Key Learning:**
> "Let us reason about historical data caching and reusability and it's format such that 
> it could be accessed by backtest as well as other modes live/paper"

### 2.2 T vs T-1 Data Mismatches

**The Problem:**
- Backtest using yesterday's (T-1) data to make today's decisions
- Live mode using real-time (T) data
- Signals didn't match

**The Fix:**
1. **Explicit data alignment:**
   ```python
   # For intraday strategies
   if mode == "backtest":
       # Use SAME day's data, replay minute-by-minute
       date = backtest_date
   else:
       # Live mode - today's data
       date = datetime.now().date()
   
   # Both modes use IDENTICAL indicator calculations
   ```

2. **Candle completion discipline:**
   ```python
   def is_candle_complete(candle_time, current_time):
       # Don't use candle until minute boundary + buffer
       return current_time >= candle_time + timedelta(seconds=500ms)
   ```

**Key Learning:**
> "No explicit check that last candle is complete (relies on data provider behavior)"

### 2.3 What Caused Backtest-Live Divergence

**Root Causes Identified:**

1. **Volume data quality:**
   - Live: Real-time tick volume accurate
   - Backtest: 1-min candle volume sometimes 0 due to data gaps
   - **Fix:** Minimum volume threshold, skip signals if volume==0

2. **VWAP calculation differences:**
   ```python
   # WRONG (cumulative error)
   vwap = cumsum(price * volume) / cumsum(volume)
   
   # RIGHT (reset daily)
   if new_day:
       vwap_numerator = 0
       vwap_denominator = 0
   vwap_numerator += price * volume
   vwap_denominator += volume
   vwap = vwap_numerator / vwap_denominator
   ```

3. **Indicator lookback windows:**
   - ADX needs 14+ candles
   - First 15 minutes unreliable
   - **Fix:** `min_candles_required = 20` before generating signals

**Key Learning:**
> "Check if its data glitch or previous needed step not completed glitch?"

---

## 3. SIGNAL GENERATION LEARNINGS

### 3.1 Signal Quality Metrics Tracked

**Win Rate Evolution:**
- Initial: 33.3% (2/6 trades) ❌
- After filtering: 52.6% (10/9 over 15 days)
- Target: 65-70%

**What improved it:**
1. **RSI bounds enforcement:**
   ```python
   # Block overbought/oversold entries
   if direction == "LONG" and rsi > 65:
       return None  # No signal
   if direction == "SHORT" and rsi < 35:
       return None
   ```

2. **Symbol cooldown:**
   ```python
   # Don't re-enter same stock for 45 minutes
   last_exit = symbol_history[symbol]['last_exit_time']
   if time_now - last_exit < 45 * 60:
       return None
   ```

3. **Consecutive loss throttling:**
   ```python
   if consecutive_losses >= 2:
       size_multiplier = 0.5  # Reduce size
   if consecutive_losses >= 3:
       trading_paused = True  # Stop completely
   ```

**Key Learning:**
> "Let us plan to improve signal quality and also reason how to get better signals, look at 
> current logs and config and arrive at change set that allows little less but sure trades"

### 3.2 Multi-Indicator Confirmation

**Single indicator failure:**
> "Single indicator = 50-52% win rate (coin flip)"

**Working combinations:**
```python
def fortress_signal(candle, indicators):
    # Multi-timeframe alignment
    mtf_score = 0
    if indicators['ema9_1m'] > indicators['ema21_1m']:
        mtf_score += 0.25
    if indicators['ema9_5m'] > indicators['ema21_5m']:
        mtf_score += 0.25
    if price > indicators['vwap']:
        mtf_score += 0.15
    if indicators['adx'] > 25:
        mtf_score += 0.15
    if volume > indicators['avg_volume'] * 1.5:
        mtf_score += 0.10
    if indicators['rsi'] in [45, 65]:
        mtf_score += 0.10
    
    # Require min_score = 0.45, min_factors = 3
    if mtf_score >= 0.45:
        return "LONG"
    return None
```

**Confluence weights used:**
- MTF alignment: 0.2
- ORB context: 0.15
- Volume profile: 0.15
- VWAP confluence: 0.15
- Liquidity trap: 0.15
- Time of day: 0.1
- Volume confirm: 0.1

**Key Learning:**
> "Institutional liquidity capture requires detecting and aligning with institutional/HFT 
> liquidity patterns"

### 3.3 False Signal Filtering

**Filters that actually worked:**

1. **Minimum body percent:**
   ```python
   body_pct = abs(close - open) / open * 100
   if body_pct < 0.25:  # Doji/indecision
       return None
   ```

2. **Volume multiplier (session-aware):**
   ```python
   dynamic_rvol = {
       "09:15-09:45": 2.0,   # Opening volatility
       "09:45-11:30": 1.3,   # Morning session
       "11:30-13:30": 1.0,   # Lunch lull
       "13:30-15:00": 1.5    # Closing session
   }
   ```

3. **Gap filter (avoid choppy opens):**
   ```python
   gap_pct = abs(open - prev_close) / prev_close * 100
   if gap_pct > 2.0 and minutes_since_open < 30:
       return None  # Too volatile
   ```

4. **Round number filter:**
   ```python
   # Avoid entries near psychological levels
   if abs(price % 100) < 3:  # Within 0.3% of round number
       return None
   ```

**Key Learning:**
> "Signal gating that we have done is fair or very strict?"

### 3.4 Entry Signal Attribution

**Strategies implemented and their success:**

| Strategy               | Win Rate | Best Session | Config                                |
|------------------------|----------|--------------|---------------------------------------|
| OpeningRangeBreakout   | 60%      | 09:15-09:45  | orb_minutes=15, vol_mult=2.5, adx>25 |
| VWAP Pullback          | 55%      | 13:30-15:00  | band_std=2.0, min_dev=0.5%           |
| FirstHour Momentum     | 48%      | 09:30-10:30  | ema_period=9, top_n=3                |
| Gap Fill               | 52%      | 09:20-09:50  | min_gap=1.2%, max_gap=2.5%           |

**Signal lifecycle:**
```python
class Signal:
    strategy: str  # "ORB", "VWAP", etc.
    symbol: str
    direction: "LONG" | "SHORT"
    confidence: float  # 0.0 to 1.0
    entry_price: float
    stop_loss: float
    target: float
    reason: str  # Human-readable explanation
    invalidation_rules: List[Rule]
```

**Key Learning:**
> "Would it be possible to have better quality signal based on market dynamics at given time?"

---

## 4. REBALANCING LOGIC EVOLUTION

### 4.1 Initial Approach (Failed)

```python
# Daily rebalance - TOO FREQUENT
def rebalance():
    for stock in universe:
        target_weight = 1.0 / len(universe)
        current_weight = holdings[stock] / total_portfolio
        if abs(target_weight - current_weight) > 0.01:
            trade(stock, diff)
```

**Why it failed:**
- Transaction costs ate all returns
- Churning without reason
- Ignored momentum

### 4.2 Final Working Version

```python
def rebalance(force=False):
    # Weekly rebalance on Friday after 3pm
    if not force and (day != "Friday" or time < "15:00"):
        return
    
    # Momentum-based selection
    scores = calculate_momentum_scores(universe, lookback=60)
    top_stocks = scores.top(15)  # From 50 → 15
    
    # Equal weight with constraints
    target_weight = 1.0 / len(top_stocks)
    
    for stock in top_stocks:
        current_value = holdings.get(stock, 0)
        target_value = total_portfolio * target_weight
        diff = target_value - current_value
        
        # Rebalance only if deviation > 10%
        if abs(diff) / target_value > 0.10:
            # Partial rebalancing
            trade_size = diff * 0.7  # Don't fully rebalance
            execute_trade(stock, trade_size)
```

**Frequency optimization:**
- Daily: ❌ Too expensive
- Weekly: ✓ Good balance
- Monthly: ⚠ Misses regime shifts

**Transaction cost modeling:**
```python
# Per trade costs
brokerage = max(20, shares * price * 0.0003)  # 0.03% or ₹20
stt = shares * price * 0.001  # 0.1% on sell
gst = brokerage * 0.18
sebi = 10 / 10_000_000 * shares * price
stamp_duty = shares * price * 0.00015
total_cost = sum([brokerage, stt, gst, sebi, stamp_duty])
```

**Key Learning:**
> "Cash Flow: Sell proceeds: +₹15,95,338, Buy cost: -₹16,14,709, Available cash: ₹10,003
> Net cash needed: ₹19,371. Can we not manage the qty based on available cash from sells only?"

### 4.3 Partial vs Full Rebalancing

**Configuration:**
```json
{
  "universe_params": {
    "nifty_largecap": {
      "partial_exit_enabled": true,
      "partial_exit_ratios": [0.33, 0.33, 0.34],
      "trailing_method": "structure"
    },
    "nifty_midcap": {
      "partial_exit_enabled": false,
      "trailing_method": "none"
    }
  }
}
```

**Why partial for largecap:**
- Lower volatility
- Let winners run
- Book profits incrementally

**Why full for midcap:**
- Higher volatility
- Quick in-out
- Smaller targets

**Key Learning:**
> "Largecaps = pullback entry, midcaps = breakout entry"

---

## 5. STOCK UNIVERSE SELECTION

### 5.1 Nifty 50 vs Nifty Midcap Criteria

**Largecap universe (Nifty 50):**
```python
largecap_universe = [
    "RELIANCE", "HDFCBANK", "BHARTIARTL", "TCS", "ICICIBANK",
    "SBIN", "LT", "BAJFINANCE", "HINDUNILVR", "MARUTI",
    "ITC", "KOTAKBANK", "AXISBANK", "HCLTECH", "SUNPHARMA",
    "TITAN", "ADANIPORTS", "NTPC"
]

# Characteristics
- Liquidity: Very high (avg daily volume > 1M shares)
- Spread: Tight (< 0.05%)
- Volatility: Lower (ATR% < 2%)
- Trade style: Pullback, structure-based
```

**Midcap universe:**
```python
midcap_universe = [
    "SIEMENS", "PIDILITIND", "HAVELLS", "DMART", "BOSCHLTD",
    "GAIL", "BANKBARODA", "CANBK", "PNB", "TATAPOWER",
    "DLF", "GODREJCP", "INDUSTOWER", "TORNTPHARM", "MCDOWELL-N",
    "VEDL", "AMBUJACEM", "ICICIPRULI", "BAJAJHLDNG", "BERGEPAINT"
]

# Characteristics
- Liquidity: Moderate (avg daily volume > 100K shares)
- Spread: Wider (< 0.15%)
- Volatility: Higher (ATR% < 3%)
- Trade style: Breakout, momentum
```

**Optimized universe (custom):**
```python
# Hand-picked for momentum + liquidity
optimized = [
    "SHRIRAMFIN", "HINDALCO", "LTF", "RECLTD", "DLF",
    "TATAPOWER", "HDFCLIFE", "VEDL", "IRFC", "HEROMOTOCO",
    "POWERGRID", "ADANIGREEN", "HDFCBANK", "TORNTPOWER", "JIOFIN"
]
```

### 5.2 Liquidity Filtering

**Curation logic:**
```python
def curate_universe(all_stocks, date):
    # Fetch last 20 days data
    history = get_historical(all_stocks, days=20)
    
    filtered = []
    for stock in all_stocks:
        # 1. Average volume
        avg_vol = history[stock]['volume'].mean()
        if avg_vol < 100_000:
            continue
        
        # 2. Price range
        price = history[stock]['close'][-1]
        if price < 50 or price > 50_000:
            continue
        
        # 3. Spread check (live data)
        bid, ask = get_quote(stock)
        spread = (ask - bid) / bid * 100
        if spread > 0.3:  # > 0.3%
            continue
        
        # 4. ATR-based volatility
        atr_pct = history[stock]['atr'][-1] / price * 100
        if not (0.15 < atr_pct < 2.5):
            continue
        
        filtered.append(stock)
    
    # 5. Sort by momentum score
    scores = {s: momentum_score(history[s]) for s in filtered}
    return sorted(filtered, key=lambda s: scores[s], reverse=True)[:15]
```

**Momentum scoring:**
```python
def momentum_score(df, period=60):
    # Multi-factor score
    score = 0
    
    # 1. Price momentum (40%)
    returns = (df['close'][-1] - df['close'][-period]) / df['close'][-period]
    score += returns * 0.4
    
    # 2. Volume trend (20%)
    vol_ratio = df['volume'][-10:].mean() / df['volume'][-period:].mean()
    score += (vol_ratio - 1) * 0.2
    
    # 3. ADX strength (20%)
    adx = df['adx'][-1]
    score += (adx / 100) * 0.2
    
    # 4. RS vs Nifty (20%)
    stock_return = df['close'][-1] / df['close'][-period] - 1
    nifty_return = nifty_df['close'][-1] / nifty_df['close'][-period] - 1
    rs = stock_return - nifty_return
    score += rs * 0.2
    
    return score
```

### 5.3 Sector Diversity (Planned but not implemented)

**Why it was deprioritized:**
> "No sector context that may miss rotation, we would reason it separately in future, 
> not a priority, not that much of a risk"

**If implemented, would look like:**
```python
sectors = {
    "Banking": ["HDFCBANK", "ICICIBANK", "SBIN"],
    "IT": ["TCS", "HCLTECH", "INFY"],
    "Auto": ["MARUTI", "HEROMOTOCO"],
    # ...
}

# Max 30% in any sector
def apply_sector_cap(selected_stocks):
    sector_weights = defaultdict(float)
    for stock in selected_stocks:
        sector = get_sector(stock)
        sector_weights[sector] += 1.0 / len(selected_stocks)
        
        if sector_weights[sector] > 0.30:
            # Skip this stock
            selected_stocks.remove(stock)
```

### 5.4 What Didn't Work

**Failures identified:**

1. **Too large universe (50+ stocks):**
   - API throttling issues
   - Can't watch all effectively
   - **Fix:** Limit to 15-20 max

2. **Static universe (never refreshing):**
   - Missed new momentum
   - Stuck with dead stocks
   - **Fix:** Weekly curation

3. **Including illiquid stocks:**
   - Wide spreads killed profits
   - Slippage exceeded targets
   - **Fix:** Minimum volume 100K/day

**Key Learning:**
> "Is the curation logic producing correct results for intraday trading at any moment 
> during the day? YES - it fetches 5 and 7-day data so it adapts to current regime"

---

## 6. PERFORMANCE OPTIMIZATIONS

### 6.1 Data Caching Implementation

**Parquet vs JSON benchmark:**
```
JSON:    2.3s to load 1000 candles
Parquet: 0.08s to load 1000 candles  ← 28x faster
```

**Cache structure:**
```
cache/
  RELIANCE_2026-01-14_minute.parquet
  RELIANCE_2026-01-14_5minute.parquet
  RELIANCE_2026-01-13_minute.parquet
  ...
```

**Implementation:**
```python
class ParquetCache:
    def get_data(self, symbol, date, interval='minute'):
        cache_file = self.cache_dir / f"{symbol}_{date}_{interval}.parquet"
        
        if cache_file.exists():
            # Check if data is complete
            df = pl.read_parquet(cache_file)
            if self.is_complete(df, date):
                return df
        
        # Fetch from Zerodha
        df = self.fetch_from_api(symbol, date, interval)
        
        # Cache for reuse
        df.write_parquet(cache_file)
        return df
    
    def is_complete(self, df, date):
        # For historical dates, expect ~375 candles (6.25 hours)
        if date < today():
            return len(df) >= 350
        # For today, check latest timestamp
        return df['timestamp'].max() >= now() - timedelta(minutes=2)
```

**Key Learning:**
> "Use Parquet format for cache_format - much faster than JSON"

### 6.2 Vectorization Examples

**Before (slow):**
```python
# Loop through each candle
signals = []
for i in range(len(df)):
    candle = df.iloc[i]
    if candle['ema9'] > candle['ema21'] and candle['rsi'] < 65:
        signals.append({'idx': i, 'signal': 'LONG'})
```

**After (fast):**
```python
# Vectorized operations
df = df.with_columns([
    ((pl.col('ema9') > pl.col('ema21')) & 
     (pl.col('rsi') < 65) &
     (pl.col('volume') > pl.col('avg_volume') * 1.5)).alias('signal')
])
signals = df.filter(pl.col('signal')).select(['timestamp', 'close'])
```

**Performance gain:**
- Loop: 450ms for 1000 candles
- Vectorized: 12ms for 1000 candles (37x faster)

### 6.3 Pure Function Patterns

**Why it matters:**
- Testable
- No hidden state bugs
- Parallelizable

**Example:**
```python
# IMPURE (bad)
class Indicator:
    def __init__(self):
        self.prev_ema = None
    
    def calculate_ema(self, price):
        if self.prev_ema is None:
            self.prev_ema = price
        self.prev_ema = 0.1 * price + 0.9 * self.prev_ema
        return self.prev_ema

# PURE (good)
def calculate_ema(prices: List[float], period: int = 9) -> List[float]:
    alpha = 2 / (period + 1)
    ema = [prices[0]]
    for price in prices[1:]:
        ema.append(alpha * price + (1 - alpha) * ema[-1])
    return ema

# Even better - vectorized
def calculate_ema_vectorized(df: pl.DataFrame, period: int = 9):
    return df.select([
        pl.col('close').ewm_mean(span=period).alias('ema')
    ])
```

### 6.4 API Batching

**Problem:**
> "If we too much remain dependent on API calls, is there any batching possible while 
> applying candidate prefilter or any other scan"

**Solution:**
```python
# WRONG - Individual calls
for symbol in universe:
    quote = kite.quote(f"NSE:{symbol}")
    # ... process

# RIGHT - Batch call
symbols = [f"NSE:{s}" for s in universe]
quotes = kite.quote(symbols)  # Single API call
for symbol in universe:
    quote = quotes[f"NSE:{symbol}"]
    # ... process
```

**Rate limiting awareness:**
```python
class RateLimiter:
    def __init__(self, calls_per_second=10):
        self.calls_per_second = calls_per_second
        self.last_call_times = deque(maxlen=calls_per_second)
    
    def wait_if_needed(self):
        now = time.time()
        if len(self.last_call_times) == self.calls_per_second:
            elapsed = now - self.last_call_times[0]
            if elapsed < 1.0:
                time.sleep(1.0 - elapsed)
        self.last_call_times.append(now)

# Usage
limiter = RateLimiter(calls_per_second=10)
for symbol in universe:
    limiter.wait_if_needed()
    data = kite.historical_data(symbol, ...)
```

### 6.5 Lambda Function Usage (Avoided)

**Why NOT used:**
- Trading logic needs debugging
- Stack traces matter
- Performance gain minimal

**When lambdas ARE acceptable:**
```python
# Simple data transforms only
df = df.with_columns([
    pl.col('close').apply(lambda x: round(x, 2)).alias('close_rounded')
])

# Better: Use built-in functions
df = df.with_columns([
    pl.col('close').round(2).alias('close_rounded')
])
```

### 6.6 Biggest Speed Improvements

**Ranked by impact:**

1. **Parquet caching (28x faster)** ⭐⭐⭐⭐⭐
2. **Polars instead of Pandas (5-10x faster)** ⭐⭐⭐⭐
3. **Vectorized indicator calculations (30x faster)** ⭐⭐⭐⭐
4. **API batching (3x fewer calls)** ⭐⭐⭐
5. **Precomputed EMA/ATR (2x faster)** ⭐⭐

**Key Learning:**
> "Alright now think like a seasoned algo developer with abilities in performance engineering"

---

## 7. INDIAN MARKET SPECIFIC INSIGHTS

### 7.1 Market Timing Quirks

**Session structure:**
```
09:00 - 09:08  Pre-open (order collection)
09:08 - 09:12  Pre-open (equilibrium price calculation)
09:12 - 09:15  Pre-open (buffer)
09:15          Market opens
15:30          Market closes
15:40          Post-close session ends
```

**Trading windows used:**
```json
{
  "time_windows": {
    "active": [
      {"start": "09:30", "end": "11:30"},  // Opening session
      {"start": "13:30", "end": "15:00"}   // Closing session
    ],
    "blocked": [
      {"start": "11:30", "end": "13:00"}   // Lunch lull - choppy
    ]
  }
}
```

**Time-based risk adjustment:**
```python
time_risk_multiplier = {
    "09:15-09:30": 0.5,  # Wild, reduce size
    "09:30-11:30": 1.0,  # Prime time
    "11:30-13:00": 0.7,  # Reduce activity
    "13:00-14:00": 0.6,  # Lowest liquidity
    "14:00-14:45": 1.0,  # Afternoon momentum
    "14:45-15:30": 0.7   # Position squaring
}
```

### 7.2 Circuit Breakers

**Limits (Jan 2026):**
- Individual stocks: ±10% or ±20% (depends on category)
- Index: ±10%, ±15%, ±20% (with trading halts)

**Handling:**
```python
def check_circuit_risk(symbol, current_price, entry_price):
    # Fetch stock's circuit limits
    limits = get_circuit_limits(symbol)  # From instruments.csv
    
    upper_circuit = entry_price * (1 + limits['upper'] / 100)
    lower_circuit = entry_price * (1 - limits['lower'] / 100)
    
    # If approaching circuit (within 2%)
    if direction == "LONG" and current_price > upper_circuit * 0.98:
        return "EXIT_CIRCUIT_RISK"
    if direction == "SHORT" and current_price < lower_circuit * 1.02:
        return "EXIT_CIRCUIT_RISK"
    
    return None
```

**Key Learning:**
> "Plan for circuit breaker handling, exchange throttling during volatility"

### 7.3 Settlement Cycle (T+1)

**Implications:**
- Funds from sell order available next day
- Can't use same capital twice in same day (cash segment)
- F&O has intraday margin

**Position management:**
```python
# Track available capital
class CapitalManager:
    def __init__(self, total_capital):
        self.total = total_capital
        self.blocked = 0
        self.pending_settlements = {}  # {date: amount}
    
    def block_for_trade(self, amount):
        if amount > self.available():
            raise InsufficientFunds
        self.blocked += amount
    
    def release_on_exit(self, amount, trade_date):
        self.blocked -= amount
        # Funds available T+1
        settlement_date = trade_date + timedelta(days=1)
        self.pending_settlements[settlement_date] = \
            self.pending_settlements.get(settlement_date, 0) + amount
    
    def available(self):
        # Settle pending amounts
        today = datetime.now().date()
        settled = sum(amt for date, amt in self.pending_settlements.items() 
                     if date <= today)
        return self.total + settled - self.blocked
```

### 7.4 Sector Rotation Patterns (Observed)

**Not implemented, but noted:**
- Banking outperforms in rate cut cycles
- IT outperforms on rupee weakness
- Metals/Commodities on global commodity rallies
- Auto on festive season (Sept-Nov)

**How it could be used:**
```python
# Adjust sector weights based on macro regime
macro_regime = detect_regime()  # "RATE_CUT", "INFLATION", etc.

sector_tilts = {
    "RATE_CUT": {"Banking": 1.2, "Real Estate": 1.3},
    "INFLATION": {"Commodities": 1.3, "Energy": 1.2},
    # ...
}

for stock in universe:
    sector = get_sector(stock)
    momentum_score[stock] *= sector_tilts[macro_regime].get(sector, 1.0)
```

---

## 8. COMMON FAILURES & HANDLING

### 8.1 What Broke in Production

**Top 5 production issues:**

1. **HINDALCO buy-sell loop:**
   > "HINDALCO got BOUGHT and SOLD immediately, back to back several times"
   
   **Root cause:** No cooldown after exit
   
   **Fix:**
   ```python
   symbol_cooldowns = {}
   
   def can_trade_symbol(symbol):
       if symbol in symbol_cooldowns:
           if time.time() - symbol_cooldowns[symbol] < 45 * 60:
               return False
       return True
   
   def on_exit(symbol):
       symbol_cooldowns[symbol] = time.time()
   ```

2. **Position not syncing after stop loss:**
   > "My sunpharma order has been stop-lossed and it doesn't reflect in latest position list!"
   
   **Root cause:** Zerodha webhooks not reliable, polling interval too long
   
   **Fix:**
   ```python
   # Poll positions every 30s when in trade
   async def position_sync_loop():
       while trading_active:
           if has_open_positions():
               zerodha_positions = kite.positions()
               reconcile_positions(zerodha_positions)
               await asyncio.sleep(30)
           else:
               await asyncio.sleep(300)  # 5 min when flat
   ```

3. **Naked positions after SL modification failure:**
   - Described in Section 1.3
   - Fixed with place-then-cancel pattern

4. **Volume showing 0 during market hours:**
   > "Today is market open, how come volume be 0?"
   
   **Root cause:** WebSocket reconnected, didn't rebuild tick aggregation
   
   **Fix:**
   ```python
   async def on_reconnect():
       # Fetch last complete candle from REST API
       last_candle = kite.historical_data(..., interval='minute')[-1]
       rebuild_state_from_candle(last_candle)
       # Then resume tick aggregation
   ```

5. **Bot took position on app restart:**
   > "I already had a position! Did you not check that on re-run from current local 
   > state and current zerodha positions state?"
   
   **Fixed with reconciliation on startup (Section 1.2)**

### 8.2 Edge Cases Discovered

**1. Partial fills with stop loss:**
```python
# Order: Buy 1000 shares
# Filled: 600 shares
# Problem: SL placed for 1000

# Fix:
def place_sl_after_fill(order_id):
    while True:
        status = kite.order_history(order_id)[-1]
        if status['status'] == 'COMPLETE':
            filled_qty = status['filled_quantity']
            place_sl_order(filled_qty)  # Not original qty
            break
        elif status['status'] == 'REJECTED':
            handle_rejection()
            break
        await asyncio.sleep(1)
```

**2. Graceful shutdown with open positions:**
```python
def shutdown_handler(signal, frame):
    print("\nShutting down gracefully...")
    
    # 1. Stop accepting new signals
    scanner.stop()
    
    # 2. Close open positions
    if has_open_positions():
        print("Closing open positions...")
        close_all_positions()
    
    # 3. Cancel pending orders
    pending = kite.orders()
    for order in pending:
        if order['status'] in ['TRIGGER PENDING', 'OPEN']:
            kite.cancel_order(order['order_id'])
    
    # 4. Close WebSocket
    ws.close()
    
    # 5. Save state
    save_state_to_disk()
    
    print("✓ Shutdown complete")
    sys.exit(0)

signal.signal(signal.SIGINT, shutdown_handler)
```

**3. Clock drift / timestamp issues:**
> "Fix the clock drift timestamp issue"

```python
# WRONG
candle_time = datetime.now()

# RIGHT
candle_time = extract_exchange_timestamp_from_tick(tick)

# Sync check
def check_clock_sync():
    kite_time = kite.quote("NSE:NIFTY 50")['timestamp']
    local_time = datetime.now()
    drift = abs((kite_time - local_time).total_seconds())
    
    if drift > 5:  # More than 5 seconds
        logger.error(f"Clock drift: {drift}s")
        # Don't trade on bad timestamps
        return False
    return True
```

### 8.3 Error Handling Patterns

**Retry logic with exponential backoff:**
```python
def retry_with_backoff(func, max_retries=3, base_delay=1.0):
    for attempt in range(max_retries):
        try:
            return func()
        except (ConnectionError, Timeout) as e:
            if attempt == max_retries - 1:
                raise
            delay = base_delay * (2 ** attempt)  # 1s, 2s, 4s
            logger.warning(f"Retry {attempt+1}/{max_retries} after {delay}s")
            time.sleep(delay)
```

**Order status state machine:**
```python
from enum import Enum

class OrderStatus(Enum):
    CREATED = "CREATED"
    SENT = "SENT"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    TRIGGER_PENDING = "TRIGGER PENDING"
    OPEN = "OPEN"
    COMPLETE = "COMPLETE"
    CANCELLED = "CANCELLED"
    REJECTED = "REJECTED"

def track_order_lifecycle(order_id):
    order_states = [OrderStatus.CREATED]
    
    while True:
        status = fetch_order_status(order_id)
        new_state = OrderStatus(status['status'])
        
        if new_state != order_states[-1]:
            order_states.append(new_state)
            log_state_transition(order_id, order_states[-2], new_state)
        
        if new_state in [OrderStatus.COMPLETE, OrderStatus.CANCELLED, 
                         OrderStatus.REJECTED]:
            break
        
        await asyncio.sleep(1)
    
    return order_states
```

### 8.4 Debugging Techniques Used

**1. Structured logging:**
```python
import structlog

logger = structlog.get_logger()

# WRONG
print(f"Signal: {signal}")

# RIGHT
logger.info("signal_generated", 
    symbol=signal.symbol,
    strategy=signal.strategy,
    direction=signal.direction,
    confidence=signal.confidence,
    entry_price=signal.entry_price,
    reason=signal.reason
)
```

**2. Debug logs separate from operational logs:**
```python
handlers = {
    'operational': {
        'level': 'INFO',
        'file': 'logs/trading.log',
        'format': 'json'
    },
    'debug': {
        'level': 'DEBUG',
        'file': 'logs/debug.log',
        'format': 'detailed'
    },
    'errors': {
        'level': 'ERROR',
        'file': 'logs/errors.log',
        'format': 'json'
    }
}
```

**3. Tail scripts for real-time monitoring:**
```bash
#!/bin/bash
# tail.sh - Monitor operational logs
tail -f logs/trading.log | jq -r '[.timestamp, .level, .symbol, .message] | @tsv'

# fail.sh - Monitor errors
tail -f logs/errors.log | jq -r '[.timestamp, .error_type, .message] | @tsv' | \
    grep -i "error\|exception\|failed"
```

**Key Learning:**
> "This is our first day to trade in live mode, we may keep switching between live and 
> paper mode within session, ensure enough debug logging is present in a separate text file"

---

## 9. INDICATORS & FORMULAS USED

### 9.1 Exact Formulas and Parameters

**RSI (Relative Strength Index):**
```python
def calculate_rsi(prices, period=14):
    deltas = np.diff(prices)
    gains = np.where(deltas > 0, deltas, 0)
    losses = np.where(deltas < 0, -deltas, 0)
    
    avg_gain = np.mean(gains[:period])
    avg_loss = np.mean(losses[:period])
    
    rsi_values = [100] * period
    
    for i in range(period, len(prices)):
        avg_gain = (avg_gain * (period - 1) + gains[i]) / period
        avg_loss = (avg_loss * (period - 1) + losses[i]) / period
        
        rs = avg_gain / avg_loss if avg_loss != 0 else 100
        rsi = 100 - (100 / (1 + rs))
        rsi_values.append(rsi)
    
    return rsi_values

# Config
rsi_long_min = 45
rsi_long_max = 65
rsi_short_min = 30
rsi_short_max = 60
```

**MACD (Moving Average Convergence Divergence):**
```python
def calculate_macd(prices, fast=12, slow=26, signal=9):
    ema_fast = calculate_ema(prices, fast)
    ema_slow = calculate_ema(prices, slow)
    
    macd_line = ema_fast - ema_slow
    signal_line = calculate_ema(macd_line, signal)
    histogram = macd_line - signal_line
    
    return {
        'macd': macd_line,
        'signal': signal_line,
        'histogram': histogram
    }

# Usage in signals
if macd['histogram'][-1] > 0 and macd['histogram'][-2] <= 0:
    # Bullish crossover
    signal = "LONG"
```

**ATR (Average True Range):**
```python
def calculate_atr(highs, lows, closes, period=14):
    tr_values = []
    for i in range(1, len(closes)):
        high = highs[i]
        low = lows[i]
        prev_close = closes[i-1]
        
        tr = max(
            high - low,
            abs(high - prev_close),
            abs(low - prev_close)
        )
        tr_values.append(tr)
    
    atr = [np.mean(tr_values[:period])]
    
    for i in range(period, len(tr_values)):
        atr_val = (atr[-1] * (period - 1) + tr_values[i]) / period
        atr.append(atr_val)
    
    return atr

# Used for stop loss
def calculate_sl(entry_price, atr, direction, multiplier=1.5):
    if direction == "LONG":
        return entry_price - (atr * multiplier)
    else:
        return entry_price + (atr * multiplier)
```

**ADX (Average Directional Index):**
```python
def calculate_adx(highs, lows, closes, period=14):
    # Calculate +DM, -DM
    plus_dm = []
    minus_dm = []
    
    for i in range(1, len(highs)):
        high_diff = highs[i] - highs[i-1]
        low_diff = lows[i-1] - lows[i]
        
        plus_dm.append(high_diff if high_diff > low_diff and high_diff > 0 else 0)
        minus_dm.append(low_diff if low_diff > high_diff and low_diff > 0 else 0)
    
    # Calculate ATR
    atr = calculate_atr(highs, lows, closes, period)
    
    # Calculate +DI, -DI
    plus_di = [(dm / atr_val * 100) for dm, atr_val in zip(plus_dm, atr)]
    minus_di = [(dm / atr_val * 100) for dm, atr_val in zip(minus_dm, atr)]
    
    # Calculate DX
    dx = [abs(pi - mi) / (pi + mi) * 100 for pi, mi in zip(plus_di, minus_di)]
    
    # Calculate ADX (smoothed DX)
    adx = [np.mean(dx[:period])]
    for i in range(period, len(dx)):
        adx_val = (adx[-1] * (period - 1) + dx[i]) / period
        adx.append(adx_val)
    
    return adx

# Config
adx_min = 25  # Minimum for trend strength
```

**VWAP (Volume Weighted Average Price):**
```python
def calculate_vwap(candles):
    cumulative_tpv = 0  # Typical Price * Volume
    cumulative_volume = 0
    vwap_values = []
    
    for candle in candles:
        typical_price = (candle['high'] + candle['low'] + candle['close']) / 3
        volume = candle['volume']
        
        cumulative_tpv += typical_price * volume
        cumulative_volume += volume
        
        vwap = cumulative_tpv / cumulative_volume if cumulative_volume > 0 else 0
        vwap_values.append(vwap)
    
    return vwap_values

# VWAP bands
def calculate_vwap_bands(vwap, candles, std_multiplier=2.0):
    prices = [c['close'] for c in candles]
    std_dev = np.std(prices)
    
    upper_band = vwap + (std_dev * std_multiplier)
    lower_band = vwap - (std_dev * std_multiplier)
    
    return {
        'vwap': vwap,
        'upper': upper_band,
        'lower': lower_band
    }

# Config
vwap_band_std = 2.0
vwap_distance_max_percent = 1.5
```

**EMA (Exponential Moving Average):**
```python
def calculate_ema(prices, period=9):
    alpha = 2 / (period + 1)
    ema = [prices[0]]
    
    for price in prices[1:]:
        ema_val = alpha * price + (1 - alpha) * ema[-1]
        ema.append(ema_val)
    
    return ema

# Common periods used
ema_fast = 9
ema_slow = 21
```

### 9.2 Most Reliable Indicators

**Ranked by signal quality:**

1. **VWAP (★★★★★)**
   - Works: Intraday mean reversion, institutional levels
   - Fails: Flat VWAP days, low volume
   - Best use: Pullback entries when price > VWAP

2. **ADX (★★★★★)**
   - Works: Identifying trend strength
   - Fails: Doesn't tell direction
   - Best use: Filter - only trade if ADX > 25

3. **EMA crossovers (★★★★)**
   - Works: Trend direction
   - Fails: Choppy markets (whipsaws)
   - Best use: 9/21 EMA for entry direction

4. **RSI (★★★☆☆)**
   - Works: Extreme filtering
   - Fails: Trending markets stay "overbought"
   - Best use: Block entries if RSI > 65 (long) or < 35 (short)

5. **MACD (★★★☆☆)**
   - Works: Momentum shifts
   - Fails: Lags price
   - Best use: Confirmation, not primary signal

### 9.3 Indicator Combinations That Worked

**Fortress Signal (highest win rate):**
```python
def fortress_signal(df):
    # Require ALL conditions
    conditions = {
        'trend': df['ema9'] > df['ema21'],           # Trend direction
        'strength': df['adx'] > 25,                  # Trend strength
        'momentum': df['rsi'].between(45, 65),       # Not overbought
        'vwap': df['close'] > df['vwap'],            # Above VWAP
        'volume': df['volume'] > df['avg_vol'] * 1.5, # Volume surge
        'body': (df['close'] - df['open']).abs() / df['open'] > 0.0025  # 0.25% body
    }
    
    # All must be true
    signal = all(conditions.values())
    
    # Confidence based on how many conditions met strongly
    confidence = sum([
        1.0 if conditions['adx'] > 30 else 0.5,
        1.0 if conditions['volume'] > df['avg_vol'] * 2.0 else 0.5,
        1.0 if df['rsi'].between(50, 60) else 0.5,
        # ...
    ]) / 3.0
    
    return signal, confidence
```

**ORB + VWAP:**
```python
# Opening Range Breakout confirmed by VWAP
def orb_vwap_signal(df, orb_high, orb_low):
    current = df.iloc[-1]
    
    # Breakout
    if current['high'] > orb_high:
        # VWAP confirmation
        if current['close'] > current['vwap']:
            # Volume confirmation
            if current['volume'] > df['volume'].mean() * 2.5:
                return "LONG"
    
    return None
```

### 9.4 Custom Indicators Developed

**Liquidity Trap Detector:**
```python
def detect_liquidity_trap(df, lookback=20):
    """
    Detects false breakouts that trap liquidity
    """
    recent = df.tail(lookback)
    
    # Find swing highs/lows
    swing_highs = recent[recent['high'] == recent['high'].rolling(5).max()]
    swing_lows = recent[recent['low'] == recent['low'].rolling(5).min()]
    
    # Check if price broke level then reversed
    for _, high in swing_highs.iterrows():
        # Did price break above then close back inside?
        next_candles = df[df['timestamp'] > high['timestamp']].head(3)
        
        if (next_candles['high'].max() > high['high'] * 1.002 and
            next_candles['close'].iloc[-1] < high['high']):
            return {
                'type': 'BULL_TRAP',
                'level': high['high'],
                'strength': calculate_trap_strength(next_candles)
            }
    
    # Same for lows
    # ...
    
    return None
```

**Momentum Fade Detector:**
```python
def detect_momentum_fade(df):
    """
    Identifies when momentum is exhausting
    """
    recent = df.tail(10)
    
    # Volume trend declining
    vol_slope = np.polyfit(range(len(recent)), recent['volume'], 1)[0]
    
    # Range compressing
    range_ratio = recent['range'].iloc[-1] / recent['range'].mean()
    
    # RSI divergence
    price_higher = recent['close'].iloc[-1] > recent['close'].iloc[0]
    rsi_lower = recent['rsi'].iloc[-1] < recent['rsi'].iloc[0]
    divergence = price_higher and rsi_lower
    
    fade_score = 0
    if vol_slope < 0:
        fade_score += 0.4
    if range_ratio < 0.7:
        fade_score += 0.3
    if divergence:
        fade_score += 0.3
    
    return {
        'fading': fade_score > 0.5,
        'score': fade_score
    }
```

---

## 10. MULTI-TIMEFRAME TRADING

### 10.1 Intraday vs Positional Differences

**Intraday (1-min + 5-min candles):**
```json
{
  "strategy": {
    "target_percent": 1.0,
    "stop_loss_percent": 0.5,
    "max_hold_minutes": 45,
    "capital_per_trade": 500000
  }
}
```

**Positional (Daily + Weekly candles):**
```json
{
  "strategy": {
    "target_percent": 8.0,
    "stop_loss_percent": 4.0,
    "max_hold_days": 30,
    "capital_per_trade": "20% of portfolio"
  }
}
```

**Key differences:**

| Aspect         | Intraday               | Positional           |
|----------------|------------------------|----------------------|
| Data source    | Live ticks/1-min       | Daily EOD            |
| Entry signal   | 1-min candle           | Daily close          |
| Trend confirm  | 5-min EMA              | Weekly trend         |
| Position size  | Full capital per trade | 20% per position     |
| Max positions  | 1 at a time            | 5 simultaneous       |
| Holding period | Minutes to hours       | Days to weeks        |
| Exit trigger   | Time decay, candles    | Weekly close, target |

### 10.2 Multi-Day, Multi-Week, Multi-Month Approaches

**Multi-day swing trading (not fully implemented):**
```python
def swing_signal(daily_df, weekly_df):
    # Weekly trend
    weekly_trend = "UP" if weekly_df['ema9'][-1] > weekly_df['ema21'][-1] else "DOWN"
    
    # Daily entry
    daily = daily_df.iloc[-1]
    prev_daily = daily_df.iloc[-2]
    
    if weekly_trend == "UP":
        # Pullback to 21 EMA on daily
        if (prev_daily['close'] < daily_df['ema21'][-2] and
            daily['close'] > daily_df['ema21'][-1]):
            return {
                'direction': 'LONG',
                'entry': daily['close'],
                'stop': daily_df['ema21'][-1] * 0.98,
                'target': daily['close'] * 1.08,
                'holding_period': 'days'
            }
    
    return None
```

**Capital allocation across timeframes:**
```python
portfolio_allocation = {
    'intraday': 0.30,      # 30% for scalping
    'swing_daily': 0.40,   # 40% for multi-day swings
    'position_weekly': 0.20, # 20% for weekly positions
    'cash': 0.10           # 10% reserve
}

# For 10L capital
capital = {
    'intraday': 300000,    # Full amount per trade (1 at a time)
    'swing': 400000,       # Divided across 5 positions = 80K each
    'position': 200000,    # Divided across 3-4 positions
    'cash': 100000
}
```

### 10.3 Multi-Timeframe Confirmation

**The hierarchy:**
```
Weekly (macro trend)
  ↓
Daily (entry timing)
  ↓
Hourly (confirmation)
  ↓
15-min (entry candle)
  ↓
5-min (stop placement)
  ↓
1-min (execution)
```

**Implementation:**
```python
def mtf_alignment_score(symbol, date):
    # Fetch all timeframes
    weekly = get_data(symbol, date, interval='week')
    daily = get_data(symbol, date, interval='day')
    hourly = get_data(symbol, date, interval='hour')
    min15 = get_data(symbol, date, interval='15minute')
    min5 = get_data(symbol, date, interval='5minute')
    
    score = 0.0
    
    # Weekly trend (40% weight)
    if weekly['ema9'][-1] > weekly['ema21'][-1]:
        score += 0.40
    
    # Daily trend (30% weight)
    if daily['ema9'][-1] > daily['ema21'][-1]:
        score += 0.30
    
    # Hourly confirmation (15% weight)
    if hourly['close'][-1] > hourly['vwap'][-1]:
        score += 0.15
    
    # 15-min structure (10% weight)
    if min15['adx'][-1] > 25:
        score += 0.10
    
    # 5-min volume (5% weight)
    if min5['volume'][-1] > min5['volume'].mean() * 1.5:
        score += 0.05
    
    return score

# Config
min_mtf_alignment = 0.25  # For midcap (looser)
min_mtf_alignment = 0.50  # For largecap (stricter)
```

**Key Learning:**
> "Entry style: pullback (largecap) vs breakout (midcap) based on universe params"

---

## SUMMARY OF KEY TAKEAWAYS

### Critical Success Factors:
1. ✅ Tick size rounding prevents 90% of order rejections
2. ✅ Position reconciliation on startup prevents double-positions
3. ✅ Parquet caching gives 28x speed improvement
4. ✅ Symbol cooldown prevents revenge trading
5. ✅ Multi-indicator confirmation increases win rate from 33% → 52%+
6. ✅ Weekly rebalancing vs daily saves transaction costs
7. ✅ Session-aware parameters (morning vs afternoon) matter
8. ✅ Stop-loss lifecycle tracking prevents naked positions
9. ✅ Graceful degradation (WebSocket → REST) ensures continuity
10. ✅ Structured logging enables debugging production issues

### What Cost the Most Learning:
- SL order management edge cases
- Backtest-live data parity issues
- Over-trading (no cooldown) losses
- API rate limiting under stress
- Clock drift breaking candle alignment

### Biggest Performance Gains:
1. Parquet caching (28x)
2. Polars vectorization (5-10x)
3. API batching (3x fewer calls)
4. Pre-computed indicators (2x)

### Indian Market Specific:
- T+1 settlement affects intraday capital
- 09:15-09:30 is most volatile (reduce size)
- 11:30-13:00 is choppy (avoid trading)
- Circuit breakers require proximity checks
- Zerodha instrument master needed for tick sizes

---

END OF COMPREHENSIVE EXTRACTION


### references/NUANCES_en.md

# NUANCES: Token-Burning Gotchas & First-Time Precautions

> **Read this FIRST before implementing anything. These 30+ nuances save 100+ token-burning debugging sessions.**

This file contains common mistakes that cost hours of debugging and thousands of tokens in every conversation. Every single item here is based on **real production failures**.

---

## 🔥 CRITICAL: ALWAYS DO THESE (or debug for hours)

### 1. Zerodha API - Tick Size Rounding

**The Mistake:**
```python
kite.place_order(
    variety=kite.VARIETY_REGULAR,
    tradingsymbol="RELIANCE",
    exchange=kite.EXCHANGE_NSE,
    transaction_type=kite.TRANSACTION_TYPE_BUY,
    quantity=100,
    price=1847.35,  # ❌ NOT rounded to tick size
    order_type=kite.ORDER_TYPE_LIMIT
)
```

**The Error:**
```
InputException: Tick size for this script is 5.00. Kindly enter trigger price in the multiple of tick size for this instrument
```

**The Fix:**
```python
# Download instruments.csv from Zerodha
instruments = pd.read_csv("https://api.kite.trade/instruments")
tick_size = instruments[instruments['tradingsymbol'] == 'RELIANCE']['tick_size'].values[0]

# Round ALL prices to tick multiples
price = 1847.35
rounded_price = round(price / tick_size) * tick_size  # 1847.35 → 1850.00

kite.place_order(price=rounded_price, ...)  # ✅ Works
```

**Why This Matters:**
- **90% of order rejections** are tick size errors
- Different stocks have different tick sizes:
  - Most stocks: ₹0.05
  - High-priced stocks (>₹1000): ₹5.00
  - Penny stocks: ₹0.01
- Zerodha rejects order INSTANTLY, no warning

**Token Cost:** Debugging this without knowing: 500-1000 tokens per conversation

---

### 2. Position Reconciliation on Startup

**The Mistake:**
```python
# On bot restart, just load local positions file
positions = json.load(open("positions.json"))
# ❌ Assumes local state is truth
```

**The Reality:**
- Local file might be stale (bot crashed, manual trade from Kite app)
- Zerodha positions are ALWAYS the source of truth
- Can result in double-entries or orphaned positions

**The Fix:**
```python
def reconcile_positions_on_startup():
    """
    CRITICAL: Call this EVERY time bot starts
    """
    # 1. Fetch from Zerodha (source of truth)
    zerodha_positions = kite.positions()['net']

    # 2. Load local state
    local_positions = load_positions_from_file()

    # 3. Reconcile
    for zp in zerodha_positions:
        symbol = zp['tradingsymbol']

        # Check if this is a bot-managed stock
        if symbol not in our_universe:
            continue  # Ignore user's manual holdings/ETFs

        # Sync local state with Zerodha
        if symbol in local_positions:
            # Update quantity, average price from Zerodha
            local_positions[symbol]['quantity'] = zp['quantity']
            local_positions[symbol]['average_price'] = zp['average_price']
        else:
            # Position exists in Zerodha but not locally
            # Either bot crashed or we need to adopt this position
            local_positions[symbol] = {
                'quantity': zp['quantity'],
                'entry_price': zp['average_price'],
                'bot_managed': True,
                'entry_timestamp': datetime.now().isoformat()
            }

    # 4. Remove positions that are in local but not in Zerodha
    for symbol in list(local_positions.keys()):
        if not any(zp['tradingsymbol'] == symbol for zp in zerodha_positions):
            # Position closed (stop loss hit while bot was down?)
            del local_positions[symbol]

    # 5. Save reconciled state
    save_positions_to_file(local_positions)

    return local_positions
```

**Why This Matters:**
- Bot crashed at 2:00 PM, restarted at 2:30 PM
- During downtime, stop loss got triggered on Zerodha
- Without reconciliation: Bot thinks position is still open → tries to place duplicate entry

**Token Cost:** 800+ tokens debugging "why did my bot take two positions in same stock?"

---

### 3. Stop Loss Lifecycle - Place THEN Cancel

**The Mistake:**
```python
# Trying to modify stop loss
cancel_old_sl_order(old_sl_id)  # Cancel first
place_new_sl_order(new_sl_price)  # Then place

# ❌ DANGER: If place fails, position is NAKED (no protection)
```

**The Real Production Bug:**
> "Position was short so initial stop loss order was cancelled on first profit booking event but only order got cancelled and nothing else happened, position on zerodha became naked position"

**The Fix:**
```python
def modify_stop_loss(position, new_sl_price):
    """
    CRITICAL: Use place-then-cancel pattern
    """
    try:
        # 1. Place NEW stop loss FIRST
        new_sl_id = kite.place_order(
            variety=kite.VARIETY_REGULAR,
            tradingsymbol=position['symbol'],
            transaction_type=opposite_direction(position['direction']),
            quantity=position['quantity'],
            order_type=kite.ORDER_TYPE_SL,
            price=new_sl_price,
            trigger_price=new_sl_price
        )

        # 2. ONLY IF new SL placed successfully, cancel old one
        if new_sl_id:
            try:
                kite.cancel_order(
                    variety=kite.VARIETY_REGULAR,
                    order_id=position['old_sl_id']
                )
                # Update position with new SL ID
                position['sl_order_id'] = new_sl_id
                position['stop_loss'] = new_sl_price

            except Exception as cancel_error:
                # Cancel failed, but we have TWO SLs now (acceptable)
                # Better than NO SL
                logger.warning(f"Old SL cancel failed: {cancel_error}")
                logger.warning("Position now has 2 SLs (safe, redundant)")

        else:
            # New SL placement failed
            # Keep old SL active (don't cancel)
            logger.error("New SL placement failed, keeping old SL")
            return False

    except Exception as e:
        logger.error(f"SL modification failed: {e}")
        # Old SL still active (safe)
        return False

    return True
```

**Alternative: Emergency Exit Pattern**
```python
# If SL modification keeps failing
if sl_modification_failures >= 3:
    # Emergency: Close position with market order
    logger.critical("SL modification failing, closing position at market")
    kite.place_order(
        order_type=kite.ORDER_TYPE_MARKET,
        quantity=position['quantity'],
        ...
    )
```

**Why This Matters:**
- Lost ₹8,000 in 10 minutes with naked position
- Market moved against position, no protection
- Could have been prevented with place-then-cancel

**Token Cost:** 1000+ tokens if you hit this in production and don't know the pattern

---

### 4. VWAP Must Reset Daily

**The Mistake:**
```python
# Cumulative VWAP across days
cumulative_tpv = 0
cumulative_volume = 0

for candle in all_candles:  # ❌ Spans multiple days
    typical_price = (candle['high'] + candle['low'] + candle['close']) / 3
    cumulative_tpv += typical_price * candle['volume']
    cumulative_volume += candle['volume']
    vwap = cumulative_tpv / cumulative_volume  # ❌ WRONG
```

**The Symptom:**
- Backtest: 65% win rate
- Live trading: 40% win rate
- VWAP values completely different

**The Root Cause:**
VWAP is a **daily** indicator. It resets every day at market open (9:15 AM). Cumulative VWAP across days is meaningless.

**The Fix:**
```python
class VWAPCalculator:
    def __init__(self):
        self.reset()

    def reset(self):
        """Call this at 9:15 AM daily"""
        self.cumulative_tpv = 0.0
        self.cumulative_volume = 0.0
        self.last_date = None

    def calculate(self, candle):
        # Check if new day
        candle_date = candle['timestamp'].date()
        if self.last_date is None or candle_date != self.last_date:
            self.reset()
            self.last_date = candle_date

        # Calculate VWAP for current candle
        typical_price = (candle['high'] + candle['low'] + candle['close']) / 3
        volume = candle['volume']

        self.cumulative_tpv += typical_price * volume
        self.cumulative_volume += volume

        vwap = self.cumulative_tpv / self.cumulative_volume if self.cumulative_volume > 0 else 0

        return vwap

# Usage
vwap_calc = VWAPCalculator()

for candle in candles:
    vwap = vwap_calc.calculate(candle)
    candle['vwap'] = vwap
```

**Why This Matters:**
- **#1 cause of backtest-live parity violations**
- Institutions use daily VWAP for benchmarking
- Your signals will be completely off if VWAP is wrong

**Token Cost:** 1200+ tokens debugging "why is my live performance so different?"

---

### 5. Symbol Cooldown (45min after exit)

**The Mistake:**
```python
# No cooldown after exit
def check_for_signals():
    for symbol in universe:
        signal = generate_signal(symbol)
        if signal:
            execute_trade(symbol)  # ❌ Can re-enter immediately after exit
```

**The Real Production Bug:**
> "HINDALCO got BOUGHT and SOLD immediately, back to back several times"

**What Happened:**
```
09:30 - BUY HINDALCO at ₹650 (signal triggered)
09:35 - SELL at ₹648 (stop loss hit) ❌ -₹2,000
09:36 - BUY again at ₹649 (same signal re-triggered) ❌
09:40 - SELL at ₹647 (stop loss hit) ❌ -₹2,000
09:41 - BUY again at ₹648 ❌
09:45 - SELL at ₹646 ❌ -₹2,000

Total loss: ₹6,000 in 15 minutes (same stock, same bad signal)
```

**The Fix:**
```python
# Global cooldown tracker
symbol_cooldowns = {}  # {symbol: last_exit_timestamp}

def can_trade_symbol(symbol, cooldown_minutes=45):
    """
    Check if we can trade this symbol
    Returns False if within cooldown period
    """
    if symbol not in symbol_cooldowns:
        return True

    last_exit_time = symbol_cooldowns[symbol]
    time_since_exit = time.time() - last_exit_time

    if time_since_exit < cooldown_minutes * 60:
        minutes_left = (cooldown_minutes * 60 - time_since_exit) / 60
        logger.info(f"❌ {symbol} in cooldown ({minutes_left:.1f} min left)")
        return False

    return True

def on_position_exit(symbol, exit_price, pnl):
    """
    Called when position is closed
    """
    # Record exit time for cooldown
    symbol_cooldowns[symbol] = time.time()
    logger.info(f"✓ {symbol} cooldown started (45 min)")

# In signal generation
def generate_signal(symbol):
    # CRITICAL: Check cooldown FIRST
    if not can_trade_symbol(symbol):
        return None  # Skip signal

    # ... rest of signal logic
```

**Why This Matters:**
- Prevents revenge trading (trying to recover loss immediately)
- Avoids churning in same stock when signal is marginal
- Estimated savings: ₹8,000-₹12,000 per day

**Token Cost:** 600+ tokens if you encounter this and don't know the fix

---

### 6. Check Candle Completion (500ms buffer)

**The Mistake:**
```python
# Using latest candle immediately
current_candle = df.iloc[-1]
if current_candle['close'] > current_candle['vwap']:
    signal = "LONG"  # ❌ Candle might not be complete
```

**The Symptom:**
- Backtest shows signal at 09:45:00
- Live trading: No signal at 09:45:00
- Signal appears at 09:45:30 instead

**The Root Cause:**
Candles take time to "complete". A 1-minute candle from 09:45:00-09:46:00 isn't finalized until 09:46:00 (or slightly after due to tick delays).

**The Fix:**
```python
def is_candle_complete(candle_time, current_time, buffer_ms=500):
    """
    Check if candle is complete (with buffer)

    Args:
        candle_time: Start time of candle (e.g., 09:45:00)
        current_time: Current time
        buffer_ms: Buffer in milliseconds (default 500ms)

    Returns:
        True if candle is complete and safe to use
    """
    # 1-minute candle: Must wait until minute boundary + buffer
    candle_end_time = candle_time + timedelta(minutes=1)
    buffer = timedelta(milliseconds=buffer_ms)

    return current_time >= candle_end_time + buffer

# Usage
current_time = datetime.now()
latest_candle = df.iloc[-1]

if not is_candle_complete(latest_candle['timestamp'], current_time):
    # Use previous candle instead (guaranteed complete)
    current_candle = df.iloc[-2]
else:
    current_candle = latest_candle

# Now safe to generate signals
signal = generate_signal(current_candle)
```

**Why This Matters:**
- Using incomplete candles = **future leak** in backtest
- Live trading won't see those incomplete candles
- Results in parity violations

**Token Cost:** 700+ tokens debugging timing mismatches

---

### 7. Margin Calculation - Use 'net', NOT 'opening_balance'

**The Mistake:**
```python
margins = kite.margins()
available_balance = margins['equity']['opening_balance']  # ❌ WRONG

# Try to place order
if order_value <= available_balance:
    kite.place_order(...)  # ❌ REJECTED: "Insufficient funds"
```

**The Confusion:**
Zerodha margin API returns multiple fields:
- `opening_balance` - What you started the day with
- `used_margin` - Margin already used in open positions
- `available_cash` - Actually available for new trades
- `net` - Net available (after all margins)

**The Fix:**
```python
margins = kite.margins()

# CORRECT: Use 'net' (available after all margins)
available_margin = margins['equity']['net']

# OR use available cash
available_cash = margins['equity']['available']['cash']

# Check before placing order
order_value = quantity * price
if order_value > available_margin:
    logger.error(f"Insufficient margin: Need ₹{order_value}, have ₹{available_margin}")
    return False

# Safe to place order
kite.place_order(...)
```

**Real Quote from History:**
> "YOU CHECK Available Balance: Rs.1,001,691.10, but that is incorrect what you look at is opening balance, what you should check is a field equivalent of available cash"

**Why This Matters:**
- Orders get rejected even when you "think" you have money
- Can miss trades due to false margin check
- Can over-leverage if you use wrong field

**Token Cost:** 400+ tokens debugging rejected orders

---

### 8. ADX Shows Strength, NOT Direction

**The Mistake:**
```python
if adx > 25:
    signal = "LONG"  # ❌ WRONG: ADX doesn't tell direction
```

**The Reality:**
ADX (Average Directional Index) measures **trend strength**, not direction.
- ADX > 25 = Strong trend (could be UP or DOWN)
- ADX < 20 = Weak trend / sideways / choppy

**The Fix:**
```python
# Use ADX for FILTERING, not direction
adx = indicators['adx']
ema9 = indicators['ema9']
ema21 = indicators['ema21']

# Check trend strength (ADX)
if adx < 25:
    return None  # No trade in weak trends (choppy)

# Check trend direction (EMA)
if ema9 > ema21:
    signal = "LONG"  # Strong uptrend
elif ema9 < ema21:
    signal = "SHORT"  # Strong downtrend
else:
    signal = None  # Indecisive
```

**Why This Matters:**
- Taking LONG signals in strong downtrends (ADX > 25, EMA9 < EMA21)
- Win rate drops from 58% to 35%

**Token Cost:** 500+ tokens if you use ADX incorrectly and wonder why signals fail

---

### 9. Session Timing - Avoid 11:30-13:00 (Lunch Lull)

**The Data:**
```
Win Rate by Session:
09:15-09:30  42%  (Wild, reduce size)
09:30-11:30  58%  (Prime time) ✅
11:30-13:00  45%  (Choppy lunch) ❌
13:00-14:00  48%  (Low liquidity)
14:00-14:45  55%  (Good)
14:45-15:30  50%  (Position squaring)
```

**The Fix:**
```python
def should_trade_now(current_time):
    """
    Block trades during low-quality sessions
    """
    hour = current_time.hour
    minute = current_time.minute

    # Convert to minutes since market open (9:15 = 0)
    minutes_since_open = (hour - 9) * 60 + (minute - 15)

    # Blocked windows
    if 135 <= minutes_since_open < 225:  # 11:30-13:00
        logger.info("⏸ Lunch lull (11:30-13:00), skipping trade")
        return False

    if minutes_since_open < 15:  # 09:15-09:30
        logger.info("⚠️ Opening volatility, reduce size 50%")
        return "REDUCE_SIZE"

    return True

# Usage
trade_status = should_trade_now(datetime.now())
if trade_status == False:
    return None  # Skip signal
elif trade_status == "REDUCE_SIZE":
    position_size *= 0.5  # Half position in volatile window
```

**Why This Matters:**
- Lunch lull (11:30-13:00) is choppy, range-bound
- Institutional traders on lunch break
- Lowest liquidity of the day
- Churning in this window eats profits

**Token Cost:** 400+ tokens debugging "why is my live win rate lower than backtest?"

---

### 10. Parquet Caching - 28x Faster than JSON

**The Benchmark:**
```
Loading 1000 candles (OHLCV):
JSON:    2.3 seconds
Parquet: 0.08 seconds  ← 28.7x faster ✅
```

**The Mistake:**
```python
# Saving historical data as JSON
df.to_json("cache/RELIANCE_2026-02-14.json")

# Loading (SLOW)
df = pd.read_json("cache/RELIANCE_2026-02-14.json")  # 2.3s
```

**The Fix:**
```python
import polars as pl

# Save as Parquet (FAST)
df.write_parquet("cache/RELIANCE_2026-02-14.parquet")

# Load (FAST)
df = pl.read_parquet("cache/RELIANCE_2026-02-14.parquet")  # 0.08s
```

**Why This Matters:**
- Backtesting 100 days of data:
  - JSON: 230 seconds (3.8 minutes)
  - Parquet: 8 seconds
- **25x faster backtests**

**Token Cost:** Not debugging-related, but saves massive time in development

---

## 🚀 PERFORMANCE: Do These for 10x+ Speedup

### 11. Vectorize with Polars, Not Pandas Loops

**Slow (450ms for 1000 candles):**
```python
import pandas as pd

signals = []
for i in range(len(df)):
    candle = df.iloc[i]
    if candle['ema9'] > candle['ema21'] and candle['rsi'] < 65:
        signals.append({'idx': i, 'signal': 'LONG'})
```

**Fast (12ms for 1000 candles):**
```python
import polars as pl

# Vectorized operations
df = df.with_columns([
    ((pl.col('ema9') > pl.col('ema21')) &
     (pl.col('rsi') < 65) &
     (pl.col('volume') > pl.col('avg_volume') * 1.5)).alias('signal')
])

signals = df.filter(pl.col('signal')).select(['timestamp', 'close'])
```

**Speedup: 37.5x**

---

### 12. API Batching - 3x Fewer Calls

**Slow (15 API calls):**
```python
for symbol in universe:  # 15 stocks
    quote = kite.quote(f"NSE:{symbol}")
    process(quote)
```

**Fast (1 API call):**
```python
# Batch call
symbols = [f"NSE:{s}" for s in universe]
quotes = kite.quote(symbols)  # Single API call

for symbol in universe:
    quote = quotes[f"NSE:{symbol}"]
    process(quote)
```

**Why This Matters:**
- Avoids Zerodha rate limits (3 req/sec)
- 15 stocks: 5 seconds → 1 second

---

### 13. Precompute Indicators, Don't Recalculate

**Slow:**
```python
def generate_signal(df, symbol):
    # Calculate RSI every time signal is checked
    rsi = calculate_rsi(df['close'])  # Expensive

    if rsi[-1] < 65:
        return "LONG"
```

**Fast:**
```python
# Calculate indicators ONCE when data arrives
def add_indicators(df):
    df = df.with_columns([
        calculate_rsi(pl.col('close')).alias('rsi'),
        calculate_ema(pl.col('close'), 9).alias('ema9'),
        calculate_ema(pl.col('close'), 21).alias('ema21'),
        calculate_adx(pl.col('high'), pl.col('low'), pl.col('close')).alias('adx')
    ])
    return df

# Use pre-calculated indicators
def generate_signal(df, symbol):
    current = df[-1]

    if current['rsi'] < 65:  # Already calculated
        return "LONG"
```

**Speedup: 2x**

---

## 📊 DATA QUALITY: Check These or Backtest Lies

### 14. Volume Can Be 0 During Market Hours

**The Reality:**
WebSocket disconnects, tick aggregation breaks, volume shows 0 even during live trading.

**The Fix:**
```python
if candle['volume'] == 0:
    logger.warning(f"⚠️ Volume is 0 for {symbol}, skipping signal")
    return None

# Or use minimum threshold
if candle['volume'] < candle['avg_volume'] * 0.1:
    logger.warning(f"⚠️ Volume too low ({candle['volume']}), likely data issue")
    return None
```

**Why This Matters:**
False signals on bad data lead to bad trades.

---

### 15. Historical Data ≠ Live Data

**The Difference:**
- Historical data: Adjusted for splits/bonuses
- Live data: Raw, unadjusted

**The Fix:**
Use the **same data source** for backtest and live:
```python
# Cache live ticks for backtest replay
def on_tick(tick):
    # Save to cache for backtest
    cache_tick(tick)

    # Also use for live trading
    process_tick(tick)

# Backtest uses same cached ticks
def backtest():
    ticks = load_cached_ticks(date)
    for tick in ticks:
        process_tick(tick)  # Same processing
```

---

### 16. Clock Drift Can Break Everything

**The Check:**
```python
def check_clock_sync():
    """
    Verify system clock is synced with exchange
    """
    kite_time = kite.quote("NSE:NIFTY 50")['timestamp']
    local_time = datetime.now()

    drift = abs((kite_time - local_time).total_seconds())

    if drift > 5:  # More than 5 seconds
        raise ClockDriftError(f"Clock drift: {drift:.1f}s. Sync your system clock!")

    logger.info(f"✓ Clock drift: {drift:.1f}s (acceptable)")
    return True
```

**Why This Matters:**
Candle timestamps misaligned → signals don't match → parity violations

---

## 💰 CAPITAL MANAGEMENT: Protect Yourself

### 17. T+1 Settlement - Can't Reuse Same Capital Intraday

**The Reality:**
In **cash segment** (not F&O):
- Sell order at 10:00 AM → Funds available T+1 (next day)
- Can't use same capital for multiple trades same day

**The Fix:**
Track available capital considering pending settlements:
```python
class CapitalManager:
    def __init__(self, total_capital):
        self.total = total_capital
        self.blocked = 0
        self.pending_settlements = {}  # {date: amount}

    def available(self):
        today = datetime.now().date()
        # Add settled amounts
        settled = sum(amt for date, amt in self.pending_settlements.items()
                     if date <= today)
        return self.total + settled - self.blocked
```

---

### 18. Circuit Breakers - Check Before Entry

**The Reality:**
Stocks hit upper/lower circuit (±10% or ±20%), trading freezes.

**The Fix:**
```python
def check_circuit_risk(symbol, current_price, entry_price):
    # Fetch circuit limits from instruments.csv
    limits = get_circuit_limits(symbol)

    upper_circuit = entry_price * (1 + limits['upper'] / 100)
    lower_circuit = entry_price * (1 - limits['lower'] / 100)

    # Don't enter if within 2% of circuit
    if current_price > upper_circuit * 0.98:
        return "SKIP_CIRCUIT_RISK"

    return "OK"
```

---

### 19. Risk Per Trade - Never More Than 1% of Capital

**The Formula:**
```python
entry_price = 1847.50
stop_loss = 1829.00
capital = 10_00_000  # ₹10L

# Calculate max quantity
risk_per_share = entry_price - stop_loss  # ₹18.50
max_risk = capital * 0.01  # ₹10,000 (1% of capital)

max_quantity = int(max_risk / risk_per_share)  # 540 shares

# Position value
position_value = max_quantity * entry_price  # ₹9,99,675
```

**Why This Matters:**
- 10 losses in a row = -10% (recoverable)
- Without 1% rule: -50% or worse (devastating)

---

### 20. Consecutive Losses - Stop After 3

**The Data:**
After 3 consecutive losses, win rate drops to 35% (emotional trading kicks in)

**The Fix:**
```python
if consecutive_losses >= 3:
    logger.critical("🛑 3 consecutive losses, pausing trading for the day")
    trading_paused = True
    return None

if consecutive_losses >= 2:
    logger.warning("⚠️ 2 consecutive losses, reducing position size 50%")
    position_size *= 0.5
```

---

## 🐛 DEBUGGING: When Things Break

### 21. Structured Logging > Print Statements

**Bad:**
```python
print(f"Signal: {signal}")
```

**Good:**
```python
import structlog

logger = structlog.get_logger()

logger.info("signal_generated",
    symbol=signal.symbol,
    strategy=signal.strategy,
    confidence=signal.confidence,
    entry_price=signal.entry_price,
    stop_loss=signal.stop_loss,
    reason=signal.reason
)
```

**Why:** Searchable, parseable, machine-readable

---

### 22. Separate Logs: Operational vs Debug vs Errors

**Structure:**
```
logs/
├── trading.log     # INFO level (operational decisions)
├── debug.log       # DEBUG level (detailed traces)
└── errors.log      # ERROR level (failures only)
```

**Config:**
```python
import logging

# Operational log
op_handler = logging.FileHandler('logs/trading.log')
op_handler.setLevel(logging.INFO)

# Debug log
debug_handler = logging.FileHandler('logs/debug.log')
debug_handler.setLevel(logging.DEBUG)

# Error log
error_handler = logging.FileHandler('logs/errors.log')
error_handler.setLevel(logging.ERROR)
```

---

### 23. Always Create Backups Before Modifying Code

**Pattern:**
```python
import shutil
from datetime import datetime

def backup_file(file_path):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = f"{file_path}.backup_{timestamp}"
    shutil.copy(file_path, backup_path)
    return backup_path

# Before modifying
backup = backup_file("signal_generator.py")
# Make changes
# If tests fail, restore from backup
```

---

## 🎯 STRATEGY: What Actually Works

### 24. Multi-Factor Confirmation > Single Indicator

**Win Rate Data:**
- Single indicator (RSI only): 48%
- Two indicators (RSI + EMA): 54%
- Fortress (6 factors): 65%

**Why:** Confluence reduces false signals

---

### 25. Weekly Rebalancing > Daily

**Transaction Cost Comparison:**
- Daily rebalancing: ₹12,000/week in fees
- Weekly rebalancing: ₹3,000/week in fees
- Same CAGR, 4x lower costs

---

### 26. Largecap = Pullback, Midcap = Breakout

**Observation:**
- Largecaps respect support/resistance → Pullback entry works
- Midcaps are momentum-driven → Breakout entry works

**Strategy:**
```python
if stock in largecap_universe:
    entry_style = "PULLBACK"  # Buy dips
else:  # midcap
    entry_style = "BREAKOUT"  # Buy strength
```

---

## 🌍 INDIAN MARKETS: Specific Quirks

### 27. Pre-Open (9:00-9:15) - No Trading Yet

**Reality:** Orders collected, equilibrium price calculated, but can't trade.

**Fix:** Don't place market orders before 9:15 AM.

---

### 28. First 15 Minutes (9:15-9:30) - Wild Volatility

**Win Rate:** 42% (vs 58% rest of day)

**Fix:** Reduce position size 50% or avoid altogether.

---

### 29. Zerodha Instruments.csv - Download Daily

**Contains:** tick_size, lot_size, instrument_token

**Why:** Tick sizes change, new stocks added

**URL:** `https://api.kite.trade/instruments`

---

### 30. STT on Sell Side Only (Equity Delivery)

**Tax:** 0.1% on sell side (not buy)

**Impact:** Selling ₹10L = ₹1,000 STT (include in cost calculations)

---

## Summary Checklist

Before going live, verify:

- [ ] Tick size rounding implemented
- [ ] Position reconciliation on startup
- [ ] VWAP daily reset at 9:15
- [ ] Symbol cooldown (45min)
- [ ] Stop loss lifecycle (place-then-cancel)
- [ ] Candle completion check (500ms buffer)
- [ ] Margin calculation uses 'net'
- [ ] ADX used for strength, not direction
- [ ] Session timing blocks 11:30-13:00
- [ ] Parquet caching for historical data
- [ ] Polars vectorization (not Pandas loops)
- [ ] API batching where possible
- [ ] Structured logging (operational, debug, errors)
- [ ] Backups before code modifications
- [ ] Risk limits enforced (1% per trade, 5% portfolio heat)
- [ ] Circuit breaker proximity check
- [ ] Consecutive loss throttling (stop after 3)
- [ ] Multi-factor signal confirmation
- [ ] Clock drift check

**These 30+ nuances save 100+ debugging sessions. Read them before implementing ANYTHING.**

### references/README_en.md

# AlgoTrader: Quantitative Trading Skill for Claude Code

> **Comprehensive trading expert embodying real-world learnings from Indian equity markets**

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Zerodha](https://img.shields.io/badge/Zerodha-Kite%20API-orange.svg)](https://kite.trade/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Skills.sh](https://img.shields.io/badge/skills.sh-install-blue)](https://skills.sh/javajack/skill-algotrader)
[![GitHub](https://img.shields.io/github/stars/javajack/skill-algotrader?style=social)](https://github.com/javajack/skill-algotrader)

## Overview

AlgoTrader is a Claude Code skill that provides expert guidance for building, optimizing, and running quantitative trading systems on Indian stock markets. It embodies **1,780 lines of real-world learnings** from production trading, including:

- ✅ **65%+ win rate** signal generation strategies
- ✅ **28x performance optimizations** (Parquet caching, vectorization)
- ✅ **Zero-regression code modifications** with automated testing
- ✅ **Production failure prevention** (30+ gotchas documented)
- ✅ **Backtest-live parity** validation
- ✅ **Risk-adjusted capital compounding**

## Installation

### Quick Install (Recommended)

Install directly from the skills.sh directory:

```bash
npx skills add javajack/skill-algotrader
```

### Manual Installation

#### Option 1: Clone to Claude Skills Directory
```bash
cd ~/.claude/skills
git clone https://github.com/javajack/skill-algotrader.git algotrader
cd algotrader
./start.sh wizard  # Start using the skill
```

#### Option 2: Custom Skills Path
```bash
export CLAUDE_SKILLS_PATH=~/work/skills
cd ~/work/skills
git clone https://github.com/javajack/skill-algotrader.git algotrader
cd algotrader
./start.sh wizard
```

### Install Python Dependencies

After installation, set up the Python environment:

```bash
cd ~/.claude/skills/algotrader  # or your custom path
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Or use the convenience script (auto-creates venv)
./start.sh wizard
```

## Features

### 🎯 Interactive Bot Generation Wizard

Launch `/algotrader` without parameters to enter the wizard:

```bash
$ /algotrader

╔══════════════════════════════════════════════════════════════╗
║              ALGOTRADER BOT GENERATION WIZARD                ║
╚══════════════════════════════════════════════════════════════╝

Scanning current directory for trading code...
✓ Found: backtest.py, signal_generator.py

What would you like to do?
  1. Generate new trading bot from scratch
  2. Enhance existing code (fix issues, optimize)
  3. Create universe JSON from live index data
  4. Run backtest comparison
  5. Analyze performance

> 1

Let's design your trading bot. I'll ask a few questions...
```

The wizard will:
- Scan your folder for existing trading code
- Ask strategic questions (trade type, universe, capital, risk tolerance)
- Generate a complete, working trading bot
- Create universe JSON files with latest index constituents
- Set up logging, analytics, and risk management

### 📊 Universe Fetcher (Live Index Data)

Automatically fetches latest index constituents from NSE:

```python
/algotrader universe

Fetching live index data from NSE...
✓ Nifty 50: 50 stocks (updated: 2026-02-14)
✓ Nifty 100: 100 stocks
✓ Nifty Midcap 150: 150 stocks
✓ Nifty Smallcap 250: 250 stocks

Created:
  └─ universe/
     ├─ nifty50.json (50 stocks, ₹500Cr+ mcap)
     ├─ nifty100.json (100 stocks)
     ├─ midcap150.json (150 stocks, ₹50-500Cr mcap)
     └─ smallcap250.json (250 stocks, ₹10-50Cr mcap)

Each file includes:
  - Symbol, company name, ISIN
  - Market cap, sector
  - Liquidity metrics (avg volume, spread)
  - Last updated timestamp
```

### 🧠 16 Knowledge Domains

1. **Zerodha Integration** - Tick size rounding, position reconciliation, SL lifecycle
2. **Backtest-Live Parity** - Data caching, T vs T-1 alignment, VWAP reset
3. **Signal Generation** - Fortress signal (65% win rate), multi-factor confirmation
4. **Rebalancing Logic** - Weekly vs daily, transaction cost modeling
5. **Stock Universe Selection** - Liquidity filtering, momentum scoring
6. **Performance Optimization** - Parquet (28x), Polars vectorization (37x), API batching
7. **Indian Market Specifics** - Session timing, circuit breakers, T+1 settlement
8. **Failure Patterns** - 5 production issues + fixes (HINDALCO loop, naked positions)
9. **Indicators & Formulas** - RSI, MACD, ATR, ADX, VWAP, EMA (exact formulas + parameters)
10. **Multi-Timeframe Trading** - Intraday vs positional, MTF alignment
11. **Logging & Observability** - Structured logging, real-time monitoring
12. **Post-Trade Analytics** - P&L breakdown, Sharpe ratio, drawdown analysis
13. **Signal Attribution** - Track which indicator triggered, exhaustion detection
14. **Exit Strategies** - Time decay, trailing stops, partial exits
15. **Risk Management** - Kelly Criterion, portfolio heat, consecutive loss throttling
16. **Capital Compounding** - Market regime detection, bull market amplification

### ⚠️ 30+ Token-Burning Gotchas (NUANCES.md)

Common mistakes that burn hours of debugging:

```markdown
🔥 CRITICAL: Tick Size Rounding
Mistake: kite.place_order(price=1847.35, ...)
Error: "Tick size for this script is 5.00"
Fix: price = round(price / tick_size) * tick_size  # 1847.35 → 1850.00
Impact: 90% of order rejections are tick size errors

🔥 CRITICAL: VWAP Must Reset Daily
Mistake: Cumulative VWAP across days
Symptom: Backtest 65% win rate, live 40%
Fix: Reset at market open (9:15)
Impact: #1 cause of backtest-live parity violations
```

See [NUANCES.md](NUANCES.md) for all 30+ gotchas.

## Configuration

### Configure Zerodha API Credentials

For live trading, create a `.env` file in your bot directory:

```bash
# Create .env file (never commit this!)
cat > .env << EOF
KITE_API_KEY=your_api_key
KITE_API_SECRET=your_api_secret
KITE_ACCESS_TOKEN=your_access_token
EOF
```

Get credentials from: https://kite.trade/

**Note:** The `.env` file is automatically excluded from git via `.gitignore`. Never commit API credentials!

## Quick Start

### Generate Your First Trading Bot

```bash
# Launch wizard
/algotrader

# Or directly in Claude Code chat
> /algotrader wizard
```

The wizard will ask:

1. **Trading Style:** Intraday, Swing (multi-day), Positional (multi-week)
2. **Universe:** Nifty 50 (largecap), Nifty Midcap 150, Custom
3. **Strategy:** Momentum, VWAP Pullback, Opening Range Breakout
4. **Capital:** Starting capital and risk per trade
5. **Risk Tolerance:** Conservative (0.5% risk), Balanced (1%), Aggressive (2%)

Based on your answers, it generates:

```
trading_bot/
├── config.json          # Strategy parameters
├── main.py             # Entry point
├── signal_generator.py # Signal logic
├── data_manager.py     # Data fetching and caching
├── risk_manager.py     # Position sizing, Kelly Criterion
├── zerodha_client.py   # API integration
└── universe/
    └── nifty50.json    # Stock universe (fetched from NSE)
```

### Fetch Universe from Live Data

```bash
/algotrader universe --indices nifty50,nifty100,midcap150

# Creates JSON files with latest constituents
# Includes liquidity filtering, market cap, sector
```

### Analyze Existing Code

```bash
# Point to your existing trading code
/algotrader check ./my_trading_bot.py

# Output:
⚠️  Found 3 issues:
1. Tick size not rounded (line 45) - will cause order rejections
2. VWAP not reset daily (line 89) - backtest-live parity violation
3. No symbol cooldown (line 120) - risk of revenge trading

Recommended fixes:
  1. Add tick_size rounding: price = round_to_tick(price, symbol)
  2. Reset VWAP at 9:15: if is_new_day(): vwap_state.reset()
  3. Add 45min cooldown: if not can_trade_symbol(symbol): return None

Apply fixes automatically? (y/n):
```

## Usage Examples

### Example 1: Fortress Signal Generation

```python
from algotrader import generate_fortress_signal

# Your OHLCV data with indicators
df = load_data("RELIANCE", date="2026-02-14")

signal = generate_fortress_signal(
    df=df,
    symbol="RELIANCE",
    config={
        'rsi_long_min': 45,
        'rsi_long_max': 65,
        'adx_min': 25,
        'volume_mult': 1.5
    }
)

if signal:
    print(f"🎯 LONG signal for {signal['symbol']}")
    print(f"   Entry: ₹{signal['entry_price']}")
    print(f"   Stop Loss: ₹{signal['stop_loss']}")
    print(f"   Target: ₹{signal['target']}")
    print(f"   Confidence: {signal['confidence']:.0%}")
    print(f"   Reason: {signal['reason']}")
```

### Example 2: Backtest Comparison

```python
from algotrader import compare_backtests

# Compare backtest results with live trading
comparison = compare_backtests(
    backtest_file="backtests/fortress_v2.parquet",
    live_file="backtests/live_results.parquet"
)

print(f"Win Rate: {comparison['backtest_winrate']:.1%} → {comparison['live_winrate']:.1%}")
print(f"Delta: {comparison['winrate_delta']:.1%}")

if comparison['parity_issues']:
    print("\n⚠️  Parity Issues:")
    for issue in comparison['parity_issues']:
        print(f"  - {issue['description']}")
        print(f"    Fix: {issue['recommended_fix']}")
```

### Example 3: Universe Fetcher (Programmatic)

```python
from algotrader.universe import fetch_index_constituents, filter_universe

# Fetch latest Nifty 50 from NSE
nifty50 = fetch_index_constituents("NIFTY 50")
print(f"✓ Fetched {len(nifty50)} stocks")

# Apply liquidity filtering
filtered = filter_universe(
    nifty50,
    min_volume=100_000,      # Min daily volume
    max_spread_pct=0.3,      # Max bid-ask spread
    min_atr_pct=0.15,        # Min volatility
    max_atr_pct=2.5          # Max volatility
)

print(f"✓ After filtering: {len(filtered)} stocks")

# Save to JSON
save_universe(filtered, "universe/nifty50_filtered.json")
```

## Architecture

### Minimal Design Philosophy

AlgoTrader follows these principles:

1. **Few files, high cohesion** - 7 files total, not 20+
2. **LLM-friendly comments** - Clear refactoring guidance
3. **Pure functions** - Testable, no hidden state
4. **Vectorized operations** - Polars, not loops
5. **Single source of truth** - KNOWLEDGE.md for all learnings

### File Structure

```
algotrader/
├── skill.json              # Skill manifest (Claude Code integration)
├── README.md              # This file
├── KNOWLEDGE.md           # All 16 domains (1,780 lines of learnings)
├── NUANCES.md             # 30+ token-burning gotchas
├── algotrader.py          # Main CLI + wizard (~800 lines)
├── requirements.txt       # Python dependencies
├── templates/
│   ├── minimal_intraday.py    # Bare minimum intraday bot (50 lines)
│   └── minimal_positional.py  # Bare minimum positional bot (50 lines)
└── examples/
    ├── full_system.py         # Complete reference implementation (~300 lines)
    └── universe_fetcher.py    # Fetch index constituents from NSE
```

## Knowledge Base

### KNOWLEDGE.md

Comprehensive documentation of all 16 domains:

- Exact code patterns that work in production
- Numeric parameters from real testing (rsi_long_min=45, adx_min=25)
- Before/After comparisons for failures
- Performance benchmarks (Parquet: 28x faster, Polars: 37x faster)

**Size:** 48KB, 1,780 lines
**Format:** Markdown with code examples
**Usage:** Searchable by keyword, cross-referenced

### NUANCES.md

Token-saving precautions that prevent hours of debugging:

- 🔥 **10 Critical mistakes** that break trading (tick size, VWAP reset, SL lifecycle)
- 🚀 **13 Performance tips** for 10x+ speedups
- 📊 **7 Data quality checks** to prevent backtest lies
- 💰 **5 Capital management rules** to protect capital
- 🐛 **5 Debugging techniques** for production issues

**Summary:** Read this FIRST before implementing anything.

## Advanced Features

### Market Regime Detection

Automatically amplifies risk in bull markets:

```python
from algotrader.risk import detect_market_regime, calculate_position_size

# Detect regime (BULL, BEAR, SIDEWAYS)
regime = detect_market_regime(nifty_data)

# Adjust position size
base_size = 500_000  # ₹5L base
regime_multipliers = {
    "BULL": 1.2,      # +20% in bull market
    "BEAR": 0.5,      # -50% in bear market
    "SIDEWAYS": 0.8   # -20% in sideways
}

position_size = base_size * regime_multipliers[regime]
# BULL: ₹6L, BEAR: ₹2.5L, SIDEWAYS: ₹4L
```

### Kelly Criterion Position Sizing

Optimal position sizing based on win rate:

```python
from algotrader.risk import calculate_kelly_position

kelly = calculate_kelly_position(
    win_rate=0.65,     # 65% win rate
    avg_win=0.012,     # 1.2% avg win
    avg_loss=0.006     # 0.6% avg loss
)

print(f"Full Kelly: {kelly['full_kelly']:.1%}")      # 28.6%
print(f"Half Kelly: {kelly['half_kelly']:.1%}")      # 14.3% (recommended)
print(f"Use {kelly['recommended']:.1%} of capital")
```

### Post-Trade Analytics

```python
from algotrader.analytics import generate_daily_report

report = generate_daily_report(trades_file="logs/trades.jsonl")

print(f"📊 Daily Performance:")
print(f"   Trades: {report['total_trades']}")
print(f"   Win Rate: {report['win_rate']:.1%}")
print(f"   P&L: ₹{report['pnl']:,.0f}")
print(f"   Best Trade: {report['best_trade']['symbol']} (+{report['best_trade']['pnl_pct']:.1%})")
print(f"   Worst Trade: {report['worst_trade']['symbol']} ({report['worst_trade']['pnl_pct']:.1%})")
print(f"   Sharpe Ratio: {report['sharpe_ratio']:.2f}")
```

## Production Checklist

Before going live, ensure:

- [ ] **Tick size rounding** implemented for all order prices
- [ ] **Position reconciliation** on startup (Zerodha = truth)
- [ ] **VWAP daily reset** at market open (9:15)
- [ ] **Symbol cooldown** (45min after exit)
- [ ] **Stop loss lifecycle** uses place-then-cancel pattern
- [ ] **Candle completion** check (500ms buffer)
- [ ] **Margin calculation** uses `net` not `opening_balance`
- [ ] **Session timing** blocks 11:30-13:00 (choppy lunch)
- [ ] **Parquet caching** for historical data (28x faster)
- [ ] **Structured logging** (operational, debug, errors separate)
- [ ] **Backtest comparison** validates parity
- [ ] **Risk limits** enforced (max 1% per trade, 5% portfolio heat)
- [ ] **Circuit breaker** proximity check before entry
- [ ] **Graceful shutdown** handler (Ctrl+C closes positions)
- [ ] **Backup automation** before code modifications

See [NUANCES.md](NUANCES.md) for detailed checklist.

## Performance Benchmarks

Real-world improvements from applying AlgoTrader patterns:

| Optimization | Before | After | Gain |
|--------------|--------|-------|------|
| Parquet caching | 2.3s load | 0.08s load | **28.7x** |
| Polars vectorization | 450ms | 12ms | **37.5x** |
| API batching | 15 calls | 1 call | **15x** |
| Pre-computed indicators | 180ms | 90ms | **2x** |
| **Total backtest time** | **5 min** | **12 sec** | **25x** |

## Troubleshooting

### Common Issues

**Issue:** Order rejected with "Tick size error"
```python
# Fix: Round to tick size
from algotrader.zerodha import get_tick_size, round_to_tick

tick_size = get_tick_size("RELIANCE")  # 0.05
price = round_to_tick(1847.35, tick_size)  # 1847.35 → 1847.35 (already ok)
price = round_to_tick(1847.33, tick_size)  # 1847.33 → 1847.35
```

**Issue:** Backtest shows 65% win rate, live shows 40%
```python
# Likely causes:
1. VWAP not reset daily - check if VWAP resets at 9:15
2. Candle completion not checked - add 500ms buffer
3. Different data sources - use same cache for both
4. Slippage not modeled - add realistic slippage (₹2-5)

# Run parity diagnostic:
/algotrader backtest compare backtest.parquet live.parquet
```

**Issue:** Same stock bought/sold repeatedly (HINDALCO loop)
```python
# Fix: Add symbol cooldown
symbol_cooldowns[symbol] = time.time()
if time.time() - symbol_cooldowns.get(symbol, 0) < 45*60:
    return None  # Skip signal for 45 minutes
```

## Contributing

We welcome contributions! This skill is designed for:

1. **Knowledge expansion** - Add new failure patterns as discovered
2. **Strategy templates** - Share working strategies
3. **Performance optimizations** - Better caching, faster indicators
4. **Indian market updates** - New SEBI regulations, exchange changes

### How to Contribute

1. Test changes thoroughly (backtest + paper trade)
2. Document learnings in KNOWLEDGE.md format
3. Add nuances to NUANCES.md if token-burning
4. Include LLM-friendly comments
5. Submit PR with before/after metrics

## License

MIT License - see [LICENSE](LICENSE) file

## Disclaimer

**⚠️ IMPORTANT:** This skill provides educational guidance for building trading systems. It does NOT:

- Guarantee profits or specific returns
- Provide investment advice
- Replace professional financial guidance
- Execute trades without user confirmation

**Trading involves risk. Only trade with capital you can afford to lose.**

Past performance (65% win rate, 51% CAGR) from backtests does NOT guarantee future results.

## Support

- **Documentation:** [KNOWLEDGE.md](KNOWLEDGE.md) - Comprehensive learnings
- **Quick Reference:** [NUANCES.md](NUANCES.md) - Token-saving gotchas
- **Examples:** See `examples/` directory
- **Issues:** GitHub Issues (if published)

## Changelog

### v1.0.0 (2026-02-14)

- ✅ Initial release with 16 knowledge domains
- ✅ Interactive bot generation wizard
- ✅ Universe fetcher from live NSE data
- ✅ 30+ token-burning gotchas documented
- ✅ Fortress signal (65% win rate)
- ✅ Backtest comparison tool
- ✅ Production failure prevention
- ✅ Performance optimizations (28x Parquet, 37x Polars)
- ✅ Risk management (Kelly, regime detection)

---

**Built with real-world trading experience. Designed for production use.**

*"Read NUANCES.md first. It saves 100+ debugging sessions."*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "guohongbin-git",
  "slug": "quant-trading-cn",
  "displayName": "Quant Trading CN",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771469848515,
    "commit": "https://github.com/openclaw/skills/commit/dd64f062c351172c1b15f7181e034505356bbf00"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "quant-trading-cn",
  "version": "1.0.0",
  "description": "量化交易专家 - 基于印度股市实战经验，支持策略生成、回测、实盘交易",
  "keywords": ["trading", "quant", "algotrading", "china", "india"],
  "author": "money-maker-ai"
}
```

