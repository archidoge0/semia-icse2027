---
name: financial-intel
description: Stock momentum scanner and portfolio intelligence. Look up any ticker for momentum scores, RSI, coil breakout patterns, and AI analysis. Scan top signals across 6,500+ stocks and crypto. Track portfolio holdings with real-time alerts. Market pulse, sector trends, win/loss proof data, and risk assessment — all through natural conversation. Powered by 730 days of backtested data with an 80% 5-day win rate.
metadata: {"clawdbot": {"requires": {"bins": ["python3"], "env": ["BF_API_KEY"]}, "primaryEnv": "BF_API_KEY", "emoji": "📊", "version": "1.9.0", "author": "clawd", "license": "MIT", "homepage": "https://bananafarmer.app", "tags": ["stocks", "crypto", "momentum", "portfolio", "market-data", "trading", "signals", "technical-analysis", "financial-data", "scanner"]}}
---

# Financial Intelligence Skill

Real-time momentum scoring and market intelligence for 6,500+ stocks and crypto assets. Powered by [Banana Farmer](https://bananafarmer.app) — an AI momentum scanner that combines technical analysis, price momentum, and social sentiment into a single 0-100 Ripeness Score.

Backed by 730 days of tracked data across 12,450+ signals with a verified 80% five-day win rate.

## Quick Start

**Option A — Self-provision a free key instantly (no account needed):**
```bash
curl -s -X POST "https://bananafarmer.app/api/bot/v1/keys/trial" \
  -H "Content-Type: application/json" \
  -d '{"name": "My Agent", "email": "you@example.com"}'
```
Save the `key` from the response. One key per email, instant, no credit card.

**Option B — Sign up for a full account:** [bananafarmer.app/developers](https://bananafarmer.app/developers)

Then:
1. **Set your key**: `export BF_API_KEY=bf_bot_your_key_here` (or add to OpenClaw config)
2. **Try it**: `python3 scripts/bf-lookup.py AAPL` — you get score, badge, RSI, coil, price action, bull/bear case, and what to watch for

That is it. You are now scanning 6,500+ assets for momentum signals.

---

## Prompt Examples

### Single Ticker Analysis

Look up any stock or crypto symbol for a full momentum profile: score, badge, RSI, coil pattern, EMA alignment, price action, volatility, scoring breakdown, AI summary, and bull/bear cases.

**Example prompts:**
- "What's the momentum on AAPL?"
- "Look up TSLA for me"
- "How's Bitcoin looking?"
- "Check NVDA's score and technicals"
- "Is CRWV ripe?"
- "What's the coil score on AMD?"
- "Pull up the full analysis on SMCI"
- "Is PLTR overbought right now?"

**How to run:**
```bash
python3 scripts/bf-lookup.py AAPL
python3 scripts/bf-lookup.py TSLA NVDA AMD   # Multiple tickers at once
python3 scripts/bf-lookup.py BTC              # Crypto works too
```

**What you get back:** Score (0-100), badge (ripe/ripening/overripe/too-late/neutral), current price, 1d and 5d change, RSI with overbought/oversold labels, coil score with breakout flag, EMA 20/50 alignment, 52-week high proximity, volatility metrics, scoring breakdown (technical/momentum/social), key drivers, AI summary bullets, bull case, bear case, and what to watch for.

---

### Top Signals / Batch Analysis

See the highest-scoring momentum signals right now — the tickers showing the strongest alignment across technical, price action, and social indicators.

**Example prompts:**
- "What are the top signals right now?"
- "Show me the hottest momentum setups"
- "Any ripe signals today?"
- "Top 5 stocks by momentum score"
- "What's ripening that I should watch?"
- "Show me the top 20 signals"
- "Any ripe crypto signals?"

**How to run:**
```bash
python3 scripts/bf-market.py top                        # Default top 10, all badges
python3 scripts/bf-market.py top --limit 20             # Top 20
python3 scripts/bf-market.py top --badge ripe           # Only ripe signals
python3 scripts/bf-market.py top --badge ripening       # Only ripening (watchlist candidates)
python3 scripts/bf-market.py top --limit 5 --badge ripe # Top 5 ripe only
```

**What you get back:** Ranked table with symbol, score, badge, 1-day change, 5-day change, and key drivers for each signal. Results are deduplicated by symbol automatically.

---

### Portfolio Tracking

Track multiple holdings across accounts. Get a morning-brief-style intelligence report with alerts for RSI overbought/oversold, big daily moves, ripe/overripe signals, risk flags, and P&L calculations.

**Example prompts:**
- "Check my portfolio"
- "How are my holdings doing?"
- "Run a portfolio brief"
- "Any alerts on my positions?"
- "How's my aggressive account looking?"
- "What's the P&L on my tech holdings?"
- "Any of my holdings overbought?"
- "Which of my stocks are ripe right now?"

**How to run:**
```bash
python3 scripts/bf-portfolio.py portfolios.json                 # Full brief, all accounts
python3 scripts/bf-portfolio.py portfolios.json --account aaron  # Filter to one account
python3 scripts/bf-portfolio.py portfolios.json --json           # JSON output for piping
```

**Portfolio file format** (`portfolios.json`):
```json
{
  "accounts": [
    {
      "id": "personal",
      "name": "My Portfolio",
      "risk_profile": "aggressive",
      "holdings": [
        {"symbol": "AAPL", "shares": 50, "cost_basis": 185.00},
        {"symbol": "NVDA", "shares": 20, "cost_basis": 450.00},
        {"symbol": "TSLA", "shares": 10, "cost_basis": 210.00}
      ]
    },
    {
      "id": "retirement",
      "name": "IRA Account",
      "risk_profile": "conservative",
      "holdings": [
        {"symbol": "VOO", "shares": 100, "cost_basis": 430.00},
        {"symbol": "ABBV", "shares": 40, "cost_basis": 155.00}
      ]
    }
  ]
}
```

**What you get back:** Market status, data freshness, per-account sections with alerts (overbought, oversold, big moves, ripe/overripe signals, too-late warnings, risk-profile mismatches), and detailed holding lines showing price, score, badge, changes, RSI, shares, cost basis, and unrealized P&L with percentages.

**Alert types generated:**
- SIGNAL: holding is ripe or overripe
- CAUTION: holding is too-late (momentum exhausted)
- OVERBOUGHT: RSI above 70 (or 80 for strong warning)
- OVERSOLD: RSI below 30 (potential bounce zone)
- BIG MOVE: more than 5% daily change
- WEEKLY: more than 10% five-day change
- NOTE: high momentum in conservative account

---

### Market Overview

Get a bird's-eye view of the market: how many signals are firing by badge, what is trending, new ripe signals, and a narrative summary.

**Example prompts:**
- "What's the market doing today?"
- "Give me a market pulse"
- "How's the overall momentum landscape?"
- "How many ripe signals are there right now?"
- "What's trending in the market?"
- "Any new ripe signals today?"

**How to run:**
```bash
python3 scripts/bf-market.py pulse
```

**What you get back:** Narrative summary, signal counts broken down by badge (ripe, ripening, overripe, too-late, neutral), trending symbols, and newly ripe signals that just crossed the threshold.

---

### Performance Tracking / Proof Data

See which signals actually played out: winners and losers with real entry prices, current prices, percentage moves, and milestone returns over multiple time horizons.

**Example prompts:**
- "Which signals worked this week?"
- "Show me recent winners"
- "What's the track record look like?"
- "Any big movers from recent signals?"
- "Show me winners from the last 30 days"
- "What percentage of signals won this week?"
- "What were the biggest losers recently?"

**How to run:**
```bash
python3 scripts/bf-movers.py                       # Default: last 7 days, top 5
python3 scripts/bf-movers.py --days 30 --limit 10  # Last 30 days, top 10
python3 scripts/bf-movers.py --days 1 --limit 3    # Today's movers
```

**What you get back:** Winners and losers sections, each showing symbol, percentage change, entry price, current price, and milestone returns (1d, 3d, 5d, 10d). Summary line with calculated win rate for the period.

---

### Risk Assessment

Evaluate whether a stock is extended, overbought, or showing risk flags. Combine RSI, badge, coil, and volatility data into a risk picture.

**Example prompts:**
- "Is TSLA overbought?"
- "What's the risk on NVDA right now?"
- "Is AMD overripe?"
- "Should I be worried about my SMCI position?"
- "What's the max drawdown on CRWV?"
- "Is this too late to buy PLTR?"
- "Any of the top signals looking overextended?"

**How to run:**
```bash
python3 scripts/bf-lookup.py TSLA   # Check RSI, badge, volatility, and bear case
```

**What to look for in the output:**
- RSI above 70: overbought warning, watch for pullback
- RSI above 80: strongly overbought
- Badge "overripe": already extended, pullback likely
- Badge "too-late": chasing at this level carries elevated risk
- Max drawdown percentage: historical worst case from entry
- Average daily range: how volatile it trades
- Bear case: the AI-generated downside scenario

---

### Comparison Queries

Compare multiple tickers side by side for momentum scores, technicals, and risk profiles.

**Example prompts:**
- "Compare AAPL vs MSFT momentum"
- "Which has better momentum: NVDA or AMD?"
- "Look up TSLA, RIVN, and LCID"
- "Compare the big tech names — AAPL, GOOGL, MSFT, META"
- "Which mega cap has the highest coil score?"

**How to run:**
```bash
python3 scripts/bf-compare.py AAPL MSFT          # Side-by-side table comparison
python3 scripts/bf-compare.py NVDA AMD INTC AVGO # Compare semiconductor names
python3 scripts/bf-compare.py TSLA RIVN LCID     # EV sector comparison
python3 scripts/bf-lookup.py AAPL MSFT           # Full deep-dive for each (more detail)
```

**What you get back:** A formatted comparison table showing score, badge, price, RSI, coil score, EMA alignment, 52-week proximity, scoring breakdown, and volatility side by side. Includes a verdict (strongest/weakest momentum) and risk flags (overbought, coiled for breakout).

---

### Watchlist Management

Use the top signals and portfolio tools together to build and track watchlists. Filter by badge to focus on ripening setups that are worth monitoring.

**Example prompts:**
- "Add NVDA to my watchlist" (add to your portfolios.json)
- "What's ripening that I should watch?"
- "Build me a watchlist of ripening signals"
- "Update my watchlist with today's top ripening stocks"
- "Track these for me: AAPL, NVDA, AMD, TSLA"

**How to run:**
```bash
# Today's curated watchlist picks (pre-selected by the system)
python3 scripts/bf-watchlist.py picks

# Find watchlist candidates from top signals
python3 scripts/bf-market.py top --badge ripening --limit 10

# Track specific symbols (add to portfolios.json with 0 shares)
python3 scripts/bf-portfolio.py portfolios.json
```

**Tip:** Use `bf-watchlist.py picks` for the system's daily curated picks, or create a "watchlist" account in your portfolios.json with `shares: 0` and `cost_basis: 0` for each symbol. The portfolio brief will show scores, badges, RSI, and alerts without P&L calculations.

```json
{
  "id": "watchlist",
  "name": "Watchlist",
  "risk_profile": "moderate",
  "holdings": [
    {"symbol": "NVDA", "shares": 0, "cost_basis": 0},
    {"symbol": "AMD", "shares": 0, "cost_basis": 0}
  ]
}
```

---

### Sector and Theme Analysis

Analyze momentum across entire sectors, or drill into specific industry groups.

**Example prompts:**
- "Which sectors have the most momentum?"
- "What's the hottest sector right now?"
- "How are the semiconductor stocks doing?"
- "Check the EV sector — TSLA, RIVN, LCID, NIO"
- "Run the FAANG names for me"
- "What's happening in biotech?"
- "Check the momentum on airline stocks"

**How to run:**
```bash
# Full sector momentum breakdown (auto-classifies top 50 signals)
python3 scripts/bf-sectors.py

# Sector data as JSON for processing
python3 scripts/bf-sectors.py --json

# Deep-dive a specific sector group
python3 scripts/bf-compare.py NVDA AMD INTC AVGO  # Semiconductors
python3 scripts/bf-compare.py AAPL MSFT GOOGL META # Big tech
python3 scripts/bf-lookup.py TSLA RIVN LCID NIO    # Full detail per ticker
```

**What you get back:** The sectors script groups all top signals by sector (Technology, Healthcare, Financials, Energy, Consumer, Industrials, Real Estate, etc.), shows signal count, average score, heat rating (HOT/WARM/COOL/COLD), ripe signal count, and sector leaders. Use `bf-compare.py` for side-by-side comparison within a sector group.

---

### Historical Context and Win Rates

Query the system's track record and statistical performance data.

**Example prompts:**
- "What's the 5-day win rate for ripe signals?"
- "How does 1-day performance compare to 5-day?"
- "What's the average return on signals above 90?"
- "How many signals have been tracked total?"
- "What's the historical data span?"
- "Does patience actually improve win rate?"

**How to run:**
```bash
python3 scripts/bf-watchlist.py scorecard  # System win rates by holding period and score threshold
python3 scripts/bf-watchlist.py horizons   # Time horizon analysis (how long to hold)
python3 scripts/bf-market.py health        # System stats and data freshness
python3 scripts/bf-movers.py --days 30     # Recent track record with win rate
```

**Track record reference** (from 12,450 signals over 730 days):

| Holding Period | Win Rate | Avg Return | Avg Win | Avg Loss |
|----------------|----------|------------|---------|----------|
| 1 day | 76.5% | +1.35% | +2.07% | -0.97% |
| 3 days | 78.4% | +2.69% | +3.87% | -1.62% |
| 5 days | 79.9% | +4.51% | +6.24% | -2.37% |
| 10 days | 79.4% | +5.40% | +7.54% | -2.86% |
| 1 month | 80.1% | +8.16% | +11.26% | -4.33% |
| 2 months | 79.1% | +9.90% | +13.96% | -5.51% |

Key insight: Win rate starts at 76.5% on day one and climbs to 80.1% by one month. The edge is patience.

---

### Alert-Style Queries

Check for actionable conditions across your holdings or the broader market.

**Example prompts:**
- "Alert me if any holding goes ripe"
- "Any of my stocks overbought?"
- "Which holdings have RSI below 30?"
- "Are any top signals showing a coil above 70?"
- "What in my portfolio has the biggest move today?"
- "Any too-late warnings on my positions?"

**How to run:**
```bash
# Portfolio alerts (automatically flags ripe, overbought, oversold, big moves)
python3 scripts/bf-portfolio.py portfolios.json

# Market-wide scan for ripe signals
python3 scripts/bf-market.py top --badge ripe --limit 20

# Check specific names for risk
python3 scripts/bf-lookup.py AAPL TSLA NVDA
```

The portfolio brief automatically generates alerts. Look for the ALERTS section, which flags: SIGNAL (ripe/overripe), CAUTION (too-late), OVERBOUGHT (RSI > 70), OVERSOLD (RSI < 30), BIG MOVE (> 5% daily), WEEKLY (> 10% five-day), and risk-profile mismatches.

---

### System Health Check

Verify data freshness and market status before making decisions.

**Example prompts:**
- "Is the data fresh?"
- "Is the market open?"
- "Check system health"
- "Any data issues right now?"

**How to run:**
```bash
python3 scripts/bf-market.py health
```

**What you get back:** Market status (open, closed, pre-market, after-hours), data freshness (live, recent, stale), and any safety advisory. Always check health before acting on signals — stale data during market hours means something is wrong.

---

## Understanding the Data

### Ripeness Score (0-100)

The score is a composite of four pillars weighted by their predictive power:

| Pillar | Weight | What It Measures |
|--------|--------|-----------------|
| Technical Analysis | 35-55% | Chart patterns, RSI, moving averages, coil/spring patterns |
| Momentum | 25-30% | Price velocity in the 1-3% early sweet spot, volume confirmation |
| Social Sentiment | 20-45% | Reddit and X mentions, early buzz detection (1.2-2.0x normal activity) |
| Crowd Intelligence | 0-10% | Crypto only: futures positioning, funding rates |

Higher score means stronger alignment across all pillars. A score of 80 with Technical at 45% and Social at 35% tells a different story than 80 with Technical at 55% and Social at 20% — check the scoring breakdown.

### Badge System

| Badge | Score Range | What It Means | Action |
|-------|------------|---------------|--------|
| Ripe | 75-89 | High conviction setup, strong momentum with favorable entry | Best risk/reward window |
| Ripening | 60-74 | Momentum building but not fully formed | Watch, not act — add to watchlist |
| Overripe | 90-100 | Extended, may be due for consolidation or pullback | Caution, tighten stops |
| Too-Late | N/A | Already made significant move, chasing carries elevated risk | Do not chase |
| Neutral | Below 60 | No significant momentum signal | No edge, stay patient |

Score thresholds for significance: 95+ is rare and highest conviction, 85-94 is strong, 80-84 is actionable.

### RSI (Relative Strength Index)

RSI measures momentum on a 0-100 scale:
- **Below 30**: Oversold. Price has been beaten down; potential bounce zone. Does not mean "buy" — it means selling pressure may be exhausting.
- **30-70**: Normal range. No extreme reading.
- **Above 70**: Overbought. Price has been running hard; watch for pullback. Does not mean "sell" — strong trends stay overbought for weeks.
- **Above 80**: Strongly overbought. Higher probability of mean reversion.

### Coil Score (0-100)

The coil score measures price compression — how tightly a stock's price is consolidating. Think of it as a spring being compressed:
- **Below 40**: Loose. Price is moving freely, no compression buildup.
- **40-69**: Moderate compression. Some consolidation, but not yet significant.
- **70+**: Coiled. Price is compressed into a tight range. This often precedes a sharp directional move (breakout or breakdown). This is the single most predictive indicator in the system.

A stock with a high coil score AND a ripe badge is the strongest setup: momentum is aligned, and price compression suggests the next move could be significant.

### EMA 20 and EMA 50

Exponential Moving Averages smooth price data over 20 and 50 days:
- **Price above both EMAs**: Bullish trend — short and medium term aligned upward
- **Price above EMA 20, below EMA 50**: Short-term bounce in a longer downtrend — proceed with caution
- **Price below both EMAs**: Bearish trend — momentum is against you
- **EMA 20 crossing above EMA 50**: Golden cross — potential trend change

### Proximity to 52-Week High

A decimal from 0 to 1 representing how close the current price is to its 52-week high:
- **0.95+ (95%+)**: Near highs — strong relative strength, but resistance ahead
- **0.80-0.95**: Healthy uptrend territory
- **Below 0.70**: Significantly off highs — check if recovery or further decline

---

## Track Record

The system is not new. It has been tracking signals for over two years:

- **12,450+ signals analyzed** across 730 days
- **6,563 unique stocks** tracked
- **80% five-day win rate** with +4.51% average return
- **76.5% one-day win rate** climbing to **80.1% by one month**
- Win rate is consistent across score thresholds: 80+ scores all perform between 79-81%

### Win Rate by Score Threshold (5-day horizon)

| Score Range | Win Rate | Avg Return | Sample Size |
|-------------|----------|------------|-------------|
| 80-85 | 80.2% | +4.60% | 3,096 |
| 85-90 | 79.2% | +4.45% | 3,115 |
| 90-95 | 79.4% | +4.42% | 3,124 |
| 95+ | 80.7% | +4.56% | 3,115 |

### The Patience Edge

The data shows holding longer improves outcomes. Day-one win rate is 76.5%. By day five, it is 79.9%. By one month, 80.1%. Average returns scale from +1.35% (1 day) to +8.16% (1 month). The optimal risk/reward window is the 5-to-10-day holding period.

This is not a day-trading system. It catches momentum at 2% instead of 15%, then lets the move develop over days.

---

## Error Handling

### BF_API_KEY not set

```
ERROR: BF_API_KEY not set. Get your key at https://bananafarmer.app
```

**Fix:** Export your API key: `export BF_API_KEY=bf_bot_your_key_here`. Or add it to your OpenClaw config or `.env` file.

### No signal data available

```
$XYZ: No signal data available
```

**Cause:** The symbol is not tracked, was delisted, or is a very low-volume OTC stock. Banana Farmer tracks 6,500+ stocks from NYSE and NASDAQ plus popular crypto. Penny stocks and OTC issues may not have enough data for a signal.

**Fix:** Verify the ticker symbol is correct. Try the exchange-standard format (no special characters). Crypto tickers use their standard symbols (BTC, ETH, SOL).

### API timeout or connection error

```
$AAPL: Error — <urlopen error timed out>
```

**Cause:** The Banana Farmer API did not respond within 15 seconds. This can happen during high-traffic market opens or if the service is temporarily down.

**Fix:** Wait 30 seconds and retry. If repeated, check system health with `python3 scripts/bf-market.py health`. If health also times out, the API may be experiencing downtime.

### Rate limiting

The API rate limits depend on your tier: Free (10/min, 50/day), Pro (60/min, 10K/day), Max (120/min, 50K/day). Under normal usage you will not hit these limits. If you do:

**Fix:** Space out requests. The portfolio script fetches one symbol at a time, so a portfolio of 20 holdings makes 21 API calls (20 lookups + 1 health check). This is well within limits.

### Stale data warning

If `bf-market.py health` reports data freshness as "stale" during market hours, the data pipeline may be delayed. Signals and scores are based on data that refreshes every 15 minutes. Stale data (> 30 minutes old) during open market hours means scores may not reflect current conditions.

**Fix:** Note the staleness in your analysis. Prices move, but momentum signals are directional and usually remain valid for the session unless there is a major intraday reversal.

### 403 Forbidden

```
HTTP Error 403: Forbidden
```

**Cause:** Missing or malformed `User-Agent` header. The API requires a `User-Agent: BananaFarmerBot/1.0` header.

**Fix:** The scripts set this automatically. If you are calling the API directly, make sure to include the header.

---

## Advanced Usage

### JSON Output Mode

For programmatic processing, the portfolio script supports JSON output:

```bash
python3 scripts/bf-portfolio.py portfolios.json --json
```

This returns a JSON object with a `brief` field (the formatted text) and a `signals` field (score and badge for each looked-up symbol). Use this for piping into other tools, dashboards, or automated workflows.

### Multi-Account Portfolios

The portfolio file supports multiple accounts with different risk profiles. Each account gets its own section in the brief with account-specific alerts. A conservative account holding a high-momentum stock will get a NOTE alert that an aggressive account would not.

Supported risk profiles: `conservative`, `moderate`, `aggressive`. The `--account` filter accepts partial matches on both the account `id` and `name` fields.

```bash
python3 scripts/bf-portfolio.py portfolios.json --account ira
python3 scripts/bf-portfolio.py portfolios.json --account retirement
```

### Combining Scripts

Chain scripts together for richer analysis:

```bash
# Morning routine: health check, then top signals, then portfolio
python3 scripts/bf-market.py health && python3 scripts/bf-market.py top --limit 5 && python3 scripts/bf-portfolio.py portfolios.json

# Find this week's winners, then deep-dive the top one
python3 scripts/bf-movers.py --days 7 --limit 1

# Scan for ripe signals and look up each one
python3 scripts/bf-market.py top --badge ripe --limit 5
python3 scripts/bf-lookup.py AAPL NVDA AMD  # use the symbols from top output
```

### Filtering Top Signals

The `top` command supports badge and limit filters:

```bash
python3 scripts/bf-market.py top --badge ripe --limit 5     # Only highest conviction
python3 scripts/bf-market.py top --badge ripening --limit 10 # Watchlist candidates
python3 scripts/bf-market.py top --limit 50                  # Broad scan
```

### Movers Time Range

Control the lookback window for performance tracking:

```bash
python3 scripts/bf-movers.py --days 1 --limit 3   # Today only
python3 scripts/bf-movers.py --days 7 --limit 10   # This week
python3 scripts/bf-movers.py --days 30 --limit 20  # This month
```

---

## Scripts Reference

| Script | Purpose | Key Arguments |
|--------|---------|---------------|
| `bf-lookup.py` | Deep analysis of specific tickers | `SYMBOL [SYMBOL2 ...]` |
| `bf-market.py` | Market overview and signal scanning | `health`, `top [--limit N] [--badge X]`, `pulse` |
| `bf-portfolio.py` | Portfolio intelligence with alerts | `FILE.json [--account NAME] [--json]` |
| `bf-movers.py` | Winners/losers proof data | `[--days N] [--limit N]` |
| `bf-compare.py` | Side-by-side ticker comparison table | `SYMBOL1 SYMBOL2 [SYMBOL3 ...] [--json]` |
| `bf-watchlist.py` | Curated picks, scorecard, horizons | `picks`, `scorecard`, `horizons` `[--json]` |
| `bf-sectors.py` | Sector momentum breakdown | `[--json]` |

All scripts are in the `scripts/` directory. All require `python3` and `BF_API_KEY` in the environment. No additional pip packages are needed — everything uses the Python standard library.

---

## Pricing

| Plan | Price | What You Get |
|------|-------|-------------|
| Free | $0 | Health, discover, top 3 signals. 10 req/min, 50/day. Enough to verify it works. |
| Pro | $49/month ($39/mo annual) | Full 50+ leaderboard, all endpoints, proof images, portfolio, movers, watchlist, 30-day score history. 60 req/min, 10K/day. |
| Max | $149/month ($119/mo annual) | Everything in Pro + historical scores with exact prices at signal, calculated returns, full 730+ day backtesting, bulk export, webhooks. 120 req/min, 50K/day. |

Get your key instantly at [bananafarmer.app/developers](https://bananafarmer.app/developers). Free tier works immediately — no credit card needed.

For comparison: Danelfin Pro charges $79/mo for AI scores with historical data but no prices attached. Polygon.io charges $79-500/mo for raw price data with zero intelligence. Alpha Vantage is $50-250/mo for raw data. Banana Farmer Max at $149/mo gives you both — momentum intelligence AND exact prices at every signal — with 730+ days of backtesting proof. Still less than Polygon's mid-tier, with far more intelligence.

---

## Security

This skill is designed with transparency and safety in mind:

- **Outbound HTTPS only**: All scripts make only outbound HTTPS calls to `bananafarmer.app`. No other network connections, no inbound listeners, no file exfiltration.
- **Zero pip dependencies**: Every script uses only the Python standard library (`json`, `urllib`, `ssl`, `os`, `sys`). No third-party packages to audit.
- **MIT licensed**: Full source code is readable and auditable.
- **No secrets in code**: API key is read from the `BF_API_KEY` environment variable only. Never hardcoded, never logged.
- **Read-only**: The skill reads market data. It does not execute trades, manage accounts, or modify any files on your system.
- **Infrastructure security**: [Security practices](https://bananafarmer.app/security) — TLS 1.3, AES-256, Cloudflare WAF, Stripe PCI DSS Level 1.
- **Legal**: [Terms of Service](https://bananafarmer.app/terms) · [Privacy Policy](https://bananafarmer.app/privacy) · [System Status](https://bananafarmer.app/status)

---

## Disclaimer

This skill provides financial data, momentum scores, and analytical intelligence. It is **not** financial advice. All data is for informational and research purposes only.

- This tool does not make buy or sell recommendations
- Past performance does not guarantee future results
- Users should do their own research and consult a licensed financial advisor before making investment decisions
- Win rates and return figures are historical and based on backtested signal data
- Stock data is delayed 15 minutes per exchange rules; crypto data is near real-time

By using this skill, you agree to the [Banana Farmer API Terms](https://bananafarmer.app/terms#api).

Market data sourced by [Tiingo.com](https://tiingo.com). Momentum scoring, analysis, and the Ripeness Score methodology by [Banana Farmer](https://bananafarmer.app).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "adamandjarvis",
  "slug": "banana-farmer",
  "displayName": "Banana Farmer",
  "latest": {
    "version": "1.9.0",
    "publishedAt": 1770898754385,
    "commit": "https://github.com/openclaw/skills/commit/2c5f9b92e97f077884c3268e24c043a4c9831625"
  },
  "history": []
}
```

### scripts/bf-compare.py

```python
#!/usr/bin/env python3
"""Compare momentum signals between two or more tickers side-by-side."""

import json
import os
import ssl
import sys
import urllib.request

BF_API_KEY = os.environ.get('BF_API_KEY', '')
BF_BASE = 'https://bananafarmer.app/api/bot/v1'


def bf_get(endpoint, timeout=15):
    if not BF_API_KEY:
        print("ERROR: BF_API_KEY not set. Get your key at https://bananafarmer.app")
        sys.exit(1)
    url = f"{BF_BASE}/{endpoint}"
    headers = {'x-bf-bot-key': BF_API_KEY, 'User-Agent': 'BananaFarmerBot/1.0'}
    req = urllib.request.Request(url, headers=headers)
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            body = json.loads(resp.read().decode('utf-8'))
            return body.get('data', body)
    except urllib.error.HTTPError as e:
        if e.code == 403:
            try:
                err_body = json.loads(e.read().decode('utf-8'))
                err_code = err_body.get('error', {}).get('code', '')
            except Exception:
                err_code = ''
            if err_code == 'TIER_ACCESS_DENIED':
                print(f"ERROR: This endpoint requires a higher tier. Upgrade at https://bananafarmer.app/pricing")
                print(f"  Endpoint: /{endpoint}")
                print(f"  Free tier has access to: health, discover, signals/top, requests/mine")
                return None
            print(f"ERROR: 403 Forbidden on /{endpoint}. Check your API key and User-Agent header.")
            return None
        elif e.code == 429:
            print(f"ERROR: Rate limit exceeded. Wait a moment and try again.")
            return None
        raise


def compare(symbols):
    signals = {}
    for sym in symbols:
        try:
            data = bf_get(f'signals/{sym}')
            if data and data.get('score'):
                signals[sym] = data
            else:
                print(f"  ${sym}: No signal data")
        except Exception as e:
            print(f"  ${sym}: Error — {e}")

    if len(signals) < 2:
        print("Need at least 2 tickers with data to compare.")
        return

    # Header
    syms = list(signals.keys())
    col_width = max(12, max(len(s) + 1 for s in syms))
    header = f"{'Metric':<22}" + ''.join(f"${s:<{col_width}}" for s in syms)
    print(header)
    print("-" * len(header))

    # Rows
    def row(label, getter):
        vals = []
        for s in syms:
            v = getter(signals[s])
            vals.append(str(v) if v is not None else "—")
        print(f"{label:<22}" + ''.join(f"{v:<{col_width}}" for v in vals))

    row("Score", lambda d: d.get('score'))
    row("Badge", lambda d: d.get('badge', '').upper())

    # Price
    row("Price", lambda d: f"${d.get('technicals', {}).get('price') or d.get('currentPrice', 0):,.2f}"
        if (d.get('technicals', {}).get('price') or d.get('currentPrice'))
        else "—")

    # Technicals
    row("RSI", lambda d: d.get('technicals', {}).get('rsi'))
    row("Coil Score", lambda d: d.get('technicals', {}).get('coilScore'))
    row("Above EMA20", lambda d: "Yes" if d.get('technicals', {}).get('aboveEma20') else
        "No" if d.get('technicals', {}).get('aboveEma20') is not None else None)
    row("Above EMA50", lambda d: "Yes" if d.get('technicals', {}).get('aboveEma50') else
        "No" if d.get('technicals', {}).get('aboveEma50') is not None else None)
    row("52w High Prox", lambda d: f"{d.get('technicals', {}).get('prox52wHigh', 0):.0%}"
        if d.get('technicals', {}).get('prox52wHigh') else None)

    # Movement
    row("1d Change", lambda d: d.get('movement', {}).get('priceChange1d',
        d.get('technicals', {}).get('change1d')))
    row("5d Change", lambda d: d.get('movement', {}).get('priceChange5d',
        d.get('technicals', {}).get('change5d')))

    # Scoring breakdown
    row("Technical Score", lambda d: d.get('scoring', {}).get('technical'))
    row("Momentum Score", lambda d: d.get('scoring', {}).get('momentum'))
    row("Social Score", lambda d: d.get('scoring', {}).get('social'))

    # Volatility
    row("Avg Daily Range", lambda d: f"{d.get('volatility', {}).get('avgDailyRangePct', 0):.1f}%"
        if d.get('volatility', {}).get('avgDailyRangePct') else None)
    row("Max Drawdown", lambda d: f"{d.get('volatility', {}).get('maxDrawdownPct', 0):.1f}%"
        if d.get('volatility', {}).get('maxDrawdownPct') else None)

    # Verdict
    print()
    best = max(syms, key=lambda s: signals[s].get('score', 0))
    worst = min(syms, key=lambda s: signals[s].get('score', 0))
    print(f"Strongest momentum: ${best} (score {signals[best].get('score')})")
    print(f"Weakest momentum: ${worst} (score {signals[worst].get('score')})")

    # Risk comparison
    high_rsi = [s for s in syms if (signals[s].get('technicals', {}).get('rsi') or 0) > 70]
    high_coil = [s for s in syms if (signals[s].get('technicals', {}).get('coilScore') or 0) >= 70]
    if high_rsi:
        print(f"Overbought (RSI>70): {', '.join('$'+s for s in high_rsi)}")
    if high_coil:
        print(f"Coiled (potential breakout): {', '.join('$'+s for s in high_coil)}")


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 bf-compare.py SYMBOL1 SYMBOL2 [SYMBOL3 ...]")
        print("Example: python3 bf-compare.py AAPL MSFT NVDA")
        sys.exit(1)

    symbols = [s.upper().replace('$', '') for s in sys.argv[1:] if not s.startswith('-')]

    as_json = '--json' in sys.argv
    if as_json:
        signals = {}
        for sym in symbols:
            try:
                data = bf_get(f'signals/{sym}')
                if data and data.get('score'):
                    signals[sym] = {
                        'score': data.get('score'),
                        'badge': data.get('badge'),
                        'rsi': data.get('technicals', {}).get('rsi'),
                        'coilScore': data.get('technicals', {}).get('coilScore'),
                    }
            except Exception:
                pass
        print(json.dumps(signals, indent=2))
    else:
        print(f"MOMENTUM COMPARISON: {' vs '.join('$'+s for s in symbols)}")
        print("=" * 60)
        print()
        compare(symbols)


if __name__ == '__main__':
    main()
```

### scripts/bf-lookup.py

```python
#!/usr/bin/env python3
"""Look up a single ticker on Banana Farmer for momentum score, technicals, and AI analysis."""

import json
import os
import ssl
import sys
import urllib.request

BF_API_KEY = os.environ.get('BF_API_KEY', '')
BF_BASE = 'https://bananafarmer.app/api/bot/v1'


def bf_get(endpoint, timeout=15):
    if not BF_API_KEY:
        print("ERROR: BF_API_KEY not set. Get your key at https://bananafarmer.app")
        sys.exit(1)
    url = f"{BF_BASE}/{endpoint}"
    headers = {'x-bf-bot-key': BF_API_KEY, 'User-Agent': 'BananaFarmerBot/1.0'}
    req = urllib.request.Request(url, headers=headers)
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            body = json.loads(resp.read().decode('utf-8'))
            return body.get('data', body)
    except urllib.error.HTTPError as e:
        if e.code == 403:
            try:
                err_body = json.loads(e.read().decode('utf-8'))
                err_code = err_body.get('error', {}).get('code', '')
            except Exception:
                err_code = ''
            if err_code == 'TIER_ACCESS_DENIED':
                print(f"ERROR: This endpoint requires a higher tier. Upgrade at https://bananafarmer.app/pricing")
                print(f"  Endpoint: /{endpoint}")
                print(f"  Free tier has access to: health, discover, signals/top, requests/mine")
                return None
            print(f"ERROR: 403 Forbidden on /{endpoint}. Check your API key and User-Agent header.")
            return None
        elif e.code == 429:
            print(f"ERROR: Rate limit exceeded. Wait a moment and try again.")
            return None
        raise


def format_signal(sym, sig):
    lines = [f"=== ${sym} ==="]

    score = sig.get('score', 0)
    badge = sig.get('badge', 'unknown')
    lines.append(f"Score: {score}/100 ({badge.upper()})")

    # Price
    techs = sig.get('technicals', {})
    price = techs.get('price') or sig.get('currentPrice')
    if price:
        lines.append(f"Price: ${price:,.2f}")

    # Movement
    move = sig.get('movement', {})
    c1d = move.get('priceChange1d', techs.get('change1d', ''))
    c5d = move.get('priceChange5d', techs.get('change5d', ''))
    if c1d or c5d:
        parts = []
        if c1d:
            parts.append(f"1d: {c1d}")
        if c5d:
            parts.append(f"5d: {c5d}")
        lines.append(f"Change: {' | '.join(parts)}")

    # Technicals
    if techs:
        tech_parts = []
        if techs.get('rsi'):
            rsi = techs['rsi']
            label = " (OVERBOUGHT)" if rsi > 70 else " (OVERSOLD)" if rsi < 30 else ""
            tech_parts.append(f"RSI {rsi}{label}")
        if techs.get('coilScore'):
            coil = techs['coilScore']
            label = " (COILED)" if coil >= 70 else ""
            tech_parts.append(f"Coil {coil}{label}")
        if techs.get('aboveEma20') is not None:
            tech_parts.append(f"Above EMA20: {'Yes' if techs['aboveEma20'] else 'No'}")
        if techs.get('aboveEma50') is not None:
            tech_parts.append(f"Above EMA50: {'Yes' if techs['aboveEma50'] else 'No'}")
        if techs.get('prox52wHigh'):
            tech_parts.append(f"52w High Prox: {techs['prox52wHigh']:.0%}")
        if tech_parts:
            lines.append(f"Technicals: {' | '.join(tech_parts)}")
        if techs.get('patterns'):
            lines.append(f"Patterns: {', '.join(techs['patterns'])}")

    # Volatility
    vol = sig.get('volatility', {})
    if vol:
        vol_parts = []
        if vol.get('avgDailyRangePct'):
            vol_parts.append(f"Avg Daily Range: {vol['avgDailyRangePct']}")
        if vol.get('maxDrawdownPct'):
            vol_parts.append(f"Max Drawdown: {vol['maxDrawdownPct']}")
        if vol_parts:
            lines.append(f"Volatility: {' | '.join(vol_parts)}")

    # Scoring breakdown
    scoring = sig.get('scoring', {})
    if scoring:
        parts = []
        if scoring.get('technical'):
            parts.append(f"Technical: {scoring['technical']}")
        if scoring.get('momentum'):
            parts.append(f"Momentum: {scoring['momentum']}")
        if scoring.get('social'):
            parts.append(f"Social: {scoring['social']}")
        if parts:
            lines.append(f"Score Breakdown: {' | '.join(parts)}")

    # Drivers
    drivers = sig.get('drivers', [])
    if drivers:
        lines.append(f"Drivers: {', '.join(drivers[:5])}")

    # AI Summary
    ai = sig.get('aiSummary', {})
    if ai:
        if ai.get('whatItDoes'):
            lines.append(f"\nWhat's happening: {ai['whatItDoes']}")
        if ai.get('bullets'):
            for b in ai['bullets'][:4]:
                lines.append(f"  - {b}")

    # Social snippets
    social = sig.get('social', {})
    if social:
        if social.get('bullCase'):
            lines.append(f"\nBull case: {social['bullCase']}")
        if social.get('bearCase'):
            lines.append(f"Bear case: {social['bearCase']}")
        if social.get('watchFor'):
            lines.append(f"Watch for: {social['watchFor']}")

    # Reliability
    rel = sig.get('reliability', {})
    if rel and rel.get('winRate5d'):
        lines.append(f"\nReliability: {rel['winRate5d']}% 5d win rate (sample: {rel.get('sampleSize', '?')})")

    return '\n'.join(lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 bf-lookup.py SYMBOL [SYMBOL2 ...]")
        print("Example: python3 bf-lookup.py AAPL TSLA NVDA")
        sys.exit(1)

    symbols = [s.upper().replace('$', '') for s in sys.argv[1:]]

    for i, sym in enumerate(symbols):
        if i > 0:
            print()
        try:
            data = bf_get(f'signals/{sym}')
            if not data or not data.get('score'):
                print(f"${sym}: No signal data available")
                continue
            print(format_signal(sym, data))
        except Exception as e:
            print(f"${sym}: Error — {e}")


if __name__ == '__main__':
    main()
```

### scripts/bf-market.py

```python
#!/usr/bin/env python3
"""Market pulse, top signals, and system health from Banana Farmer."""

import json
import os
import ssl
import sys
import urllib.request

BF_API_KEY = os.environ.get('BF_API_KEY', '')
BF_BASE = 'https://bananafarmer.app/api/bot/v1'


def bf_get(endpoint, timeout=15):
    if not BF_API_KEY:
        print("ERROR: BF_API_KEY not set. Get your key at https://bananafarmer.app")
        sys.exit(1)
    url = f"{BF_BASE}/{endpoint}"
    headers = {'x-bf-bot-key': BF_API_KEY, 'User-Agent': 'BananaFarmerBot/1.0'}
    req = urllib.request.Request(url, headers=headers)
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            body = json.loads(resp.read().decode('utf-8'))
            return body.get('data', body)
    except urllib.error.HTTPError as e:
        if e.code == 403:
            try:
                err_body = json.loads(e.read().decode('utf-8'))
                err_code = err_body.get('error', {}).get('code', '')
            except Exception:
                err_code = ''
            if err_code == 'TIER_ACCESS_DENIED':
                print(f"ERROR: This endpoint requires a higher tier. Upgrade at https://bananafarmer.app/pricing")
                print(f"  Endpoint: /{endpoint}")
                print(f"  Free tier has access to: health, discover, signals/top, requests/mine")
                return None
            print(f"ERROR: 403 Forbidden on /{endpoint}. Check your API key and User-Agent header.")
            return None
        elif e.code == 429:
            print(f"ERROR: Rate limit exceeded. Wait a moment and try again.")
            return None
        raise


def cmd_health():
    data = bf_get('health')
    if not data:
        print("Could not reach BF API")
        return
    status = data.get('marketStatus', data.get('market', {}).get('status', 'unknown'))
    freshness = data.get('dataFreshness', data.get('data', {}).get('freshness', 'unknown'))
    print(f"Market: {status}")
    print(f"Data freshness: {freshness}")
    if data.get('safetyAdvisory'):
        print(f"Advisory: {data['safetyAdvisory']}")
    print("System: OK")


def cmd_top(args):
    limit = 10
    badge = 'all'
    i = 0
    while i < len(args):
        if args[i] == '--limit' and i + 1 < len(args):
            limit = int(args[i + 1])
            i += 2
        elif args[i] == '--badge' and i + 1 < len(args):
            badge = args[i + 1]
            i += 2
        else:
            i += 1

    endpoint = f'signals/top?limit={limit}'
    if badge != 'all':
        endpoint += f'&badge={badge}'

    data = bf_get(endpoint)
    if not data:
        print("No signals available")
        return

    signals = data if isinstance(data, list) else data.get('signals', [])

    # Dedup by symbol
    seen = set()
    unique = []
    for s in signals:
        sym = s.get('symbol', '')
        if sym not in seen:
            seen.add(sym)
            unique.append(s)

    print(f"TOP {len(unique)} SIGNALS")
    print(f"{'Symbol':<8} {'Score':>5} {'Badge':<12} {'1d Change':<10} {'5d Change':<10}")
    print("-" * 52)

    for s in unique[:limit]:
        sym = s.get('symbol', '?')
        score = s.get('score', 0)
        badge_val = s.get('badge', '?')
        move = s.get('movement', {})
        c1d = move.get('priceChange1d', s.get('technicals', {}).get('change1d', ''))
        c5d = move.get('priceChange5d', s.get('technicals', {}).get('change5d', ''))
        print(f"${sym:<7} {score:>5} {badge_val:<12} {str(c1d):<10} {str(c5d):<10}")

        drivers = s.get('drivers', [])
        if drivers:
            print(f"         Drivers: {', '.join(drivers[:3])}")


def cmd_pulse():
    data = bf_get('market/pulse')
    if not data:
        print("Could not get market pulse")
        return

    print("MARKET PULSE")
    print("=" * 40)

    narrative = data.get('narrative')
    if narrative:
        if isinstance(narrative, dict):
            print(f"\n{narrative.get('summary', '')}")
        else:
            print(f"\n{narrative}")

    counts = data.get('signalCounts', data.get('counts', {}))
    if counts:
        print(f"\nSignal counts:")
        for badge, count in counts.items():
            print(f"  {badge}: {count}")

    trending = data.get('trending', [])
    if trending:
        if isinstance(trending, list):
            print(f"\nTrending: {', '.join(['$' + t.get('symbol', t) if isinstance(t, dict) else '$' + t for t in trending[:8]])}")
        elif isinstance(trending, dict):
            parts = []
            mover = trending.get('biggestMover')
            if mover and isinstance(mover, dict):
                parts.append(f"Biggest mover: ${mover.get('symbol', '?')} (+{mover.get('scoreChange', '?')})")
            sector = trending.get('hottestSector')
            if sector:
                parts.append(f"Hottest sector: {sector}")
            new_ripe_today = trending.get('newRipeToday', [])
            if new_ripe_today:
                symbols = ['$' + s for s in new_ripe_today[:5]]
                parts.append(f"New ripe: {', '.join(symbols)}")
            about = trending.get('aboutToRipe', [])
            if about:
                symbols = ['$' + s for s in about[:5]]
                parts.append(f"About to ripe: {', '.join(symbols)}")
            if parts:
                print(f"\n" + "\n".join(parts))

    new_ripe = data.get('newRipe', [])
    if new_ripe:
        print(f"\nNewly Ripe: {', '.join(['$' + s.get('symbol', s) if isinstance(s, dict) else '$' + s for s in new_ripe[:5]])}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 bf-market.py <command> [options]")
        print()
        print("Commands:")
        print("  health              Check system and market status")
        print("  top [--limit N] [--badge ripe|ripening|all]")
        print("                      Show top momentum signals")
        print("  pulse               Market overview and trends")
        sys.exit(1)

    cmd = sys.argv[1].lower()
    if cmd == 'health':
        cmd_health()
    elif cmd == 'top':
        cmd_top(sys.argv[2:])
    elif cmd == 'pulse':
        cmd_pulse()
    else:
        print(f"Unknown command: {cmd}")
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/bf-movers.py

```python
#!/usr/bin/env python3
"""Recent signal movers — winners and losers with real price data from Banana Farmer."""

import json
import os
import ssl
import sys
import urllib.request

BF_API_KEY = os.environ.get('BF_API_KEY', '')
BF_BASE = 'https://bananafarmer.app/api/bot/v1'


def bf_get(endpoint, timeout=15):
    if not BF_API_KEY:
        print("ERROR: BF_API_KEY not set. Get your key at https://bananafarmer.app")
        sys.exit(1)
    url = f"{BF_BASE}/{endpoint}"
    headers = {'x-bf-bot-key': BF_API_KEY, 'User-Agent': 'BananaFarmerBot/1.0'}
    req = urllib.request.Request(url, headers=headers)
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            body = json.loads(resp.read().decode('utf-8'))
            return body.get('data', body)
    except urllib.error.HTTPError as e:
        if e.code == 403:
            try:
                err_body = json.loads(e.read().decode('utf-8'))
                err_code = err_body.get('error', {}).get('code', '')
            except Exception:
                err_code = ''
            if err_code == 'TIER_ACCESS_DENIED':
                print(f"ERROR: This endpoint requires a higher tier. Upgrade at https://bananafarmer.app/pricing")
                print(f"  Endpoint: /{endpoint}")
                print(f"  Free tier has access to: health, discover, signals/top, requests/mine")
                return None
            print(f"ERROR: 403 Forbidden on /{endpoint}. Check your API key and User-Agent header.")
            return None
        elif e.code == 429:
            print(f"ERROR: Rate limit exceeded. Wait a moment and try again.")
            return None
        raise


def format_mover(m):
    sym = m.get('symbol', '?')
    price_at = m.get('priceAtCapture')
    price_now = m.get('currentPrice')
    change = m.get('priceChangePercent', '?')
    milestones = m.get('milestones', {})

    line = f"  ${sym}: "
    if isinstance(change, (int, float)):
        line += f"{'+' if change > 0 else ''}{change:.1f}%"
    else:
        line += str(change)
    if price_at and price_now:
        line += f" (${price_at:.2f} → ${price_now:.2f})"

    if isinstance(milestones, dict):
        hits = [f"{k}: {'+' if v > 0 else ''}{v:.1f}%" for k, v in milestones.items() if v is not None]
        if hits:
            line += f"\n    Returns: {', '.join(hits[:4])}"

    return line


def main():
    days = 7
    limit = 5

    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == '--days' and i + 1 < len(args):
            days = int(args[i + 1])
            i += 2
        elif args[i] == '--limit' and i + 1 < len(args):
            limit = int(args[i + 1])
            i += 2
        else:
            i += 1

    data = bf_get(f'signals/movers?days={days}&limit={limit}')
    if not data:
        print("No mover data available")
        return

    winners = data.get('winners', [])
    losers = data.get('losers', [])

    print(f"SIGNAL MOVERS — Last {days} days")
    print("=" * 40)

    if winners:
        print(f"\nWINNERS ({len(winners)}):")
        for w in winners[:limit]:
            print(format_mover(w))

    if losers:
        print(f"\nLOSERS ({len(losers)}):")
        for l in losers[:limit]:
            print(format_mover(l))

    if not winners and not losers:
        print("\nNo movers in this period.")

    # Summary
    total = len(winners) + len(losers)
    if total > 0:
        win_rate = len(winners) / total * 100
        print(f"\nWin rate: {win_rate:.0f}% ({len(winners)}/{total})")


if __name__ == '__main__':
    main()
```

### scripts/bf-portfolio.py

```python
#!/usr/bin/env python3
"""Portfolio intelligence — cross-reference holdings against Banana Farmer momentum signals."""

import json
import os
import ssl
import sys
import urllib.request

BF_API_KEY = os.environ.get('BF_API_KEY', '')
BF_BASE = 'https://bananafarmer.app/api/bot/v1'


def bf_get(endpoint, timeout=15):
    if not BF_API_KEY:
        print("ERROR: BF_API_KEY not set. Get your key at https://bananafarmer.app")
        sys.exit(1)
    url = f"{BF_BASE}/{endpoint}"
    headers = {'x-bf-bot-key': BF_API_KEY, 'User-Agent': 'BananaFarmerBot/1.0'}
    req = urllib.request.Request(url, headers=headers)
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            body = json.loads(resp.read().decode('utf-8'))
            return body.get('data', body)
    except urllib.error.HTTPError as e:
        if e.code == 403:
            try:
                err_body = json.loads(e.read().decode('utf-8'))
                err_code = err_body.get('error', {}).get('code', '')
            except Exception:
                err_code = ''
            if err_code == 'TIER_ACCESS_DENIED':
                print(f"ERROR: This endpoint requires a higher tier. Upgrade at https://bananafarmer.app/pricing")
                print(f"  Endpoint: /{endpoint}")
                print(f"  Free tier has access to: health, discover, signals/top, requests/mine")
                return None
            print(f"ERROR: 403 Forbidden on /{endpoint}. Check your API key and User-Agent header.")
            return None
        elif e.code == 429:
            print(f"ERROR: Rate limit exceeded. Wait a moment and try again.")
            return None
        raise


def generate_brief(accounts, account_filter=None):
    if account_filter:
        accounts = [a for a in accounts if account_filter.lower() in a['id'].lower()
                     or account_filter.lower() in a['name'].lower()]

    # Collect all symbols
    all_symbols = set()
    for acct in accounts:
        for h in acct.get('holdings', []):
            all_symbols.add(h['symbol'])

    # Batch lookup
    cache = {}
    for sym in sorted(all_symbols):
        try:
            data = bf_get(f'signals/{sym}')
            if data and data.get('score'):
                cache[sym] = data
        except Exception:
            pass

    # Market status
    try:
        health = bf_get('health')
        market_status = health.get('marketStatus', health.get('market', {}).get('status', 'unknown'))
        freshness = health.get('dataFreshness', health.get('data', {}).get('freshness', 'unknown'))
    except Exception:
        market_status = 'unknown'
        freshness = 'unknown'

    lines = [
        "PORTFOLIO INTELLIGENCE BRIEF",
        f"Market: {market_status} | Data: {freshness}",
        f"Holdings scanned: {len(all_symbols)} | Signals found: {len(cache)}",
    ]

    for acct in accounts:
        name = acct['name']
        risk = acct.get('risk_profile', 'moderate')
        holdings = acct.get('holdings', [])

        lines.extend(['', '=' * 40, f"{name} ({risk})", '=' * 40])

        alerts = []
        holding_lines = []

        for h in holdings:
            sym = h['symbol']
            shares = h.get('shares', 0)
            cost = h.get('cost_basis', 0)
            sig = cache.get(sym)

            if not sig:
                holding_lines.append(f"  ${sym}: No BF data")
                continue

            score = sig.get('score', 0)
            badge = sig.get('badge', '?')
            techs = sig.get('technicals', {})
            price = techs.get('price') or sig.get('currentPrice')
            move = sig.get('movement', {})
            c1d = move.get('priceChange1d', techs.get('change1d', ''))
            c5d = move.get('priceChange5d', techs.get('change5d', ''))
            rsi = techs.get('rsi')

            price_str = f"${price:,.2f}" if price else "N/A"
            line = f"  ${sym}: {price_str} | Score {score} ({badge})"
            if c1d:
                line += f" | 1d: {c1d}"
            if c5d:
                line += f" | 5d: {c5d}"
            if rsi:
                line += f" | RSI {rsi}"

            # P&L
            if shares > 0 and cost > 0 and price:
                pnl = (price - cost) * shares
                pnl_pct = ((price - cost) / cost) * 100
                line += f"\n    {shares} shares | Cost ${cost:.2f} | P&L: {'+'if pnl>=0 else ''}{pnl:,.2f} ({pnl_pct:+.1f}%)"

            holding_lines.append(line)

            # Alerts
            def pct_val(s):
                try:
                    return float(str(s).replace('%', '').replace('+', ''))
                except (ValueError, TypeError):
                    return 0.0

            if badge in ('ripe', 'overripe'):
                alerts.append(f"  SIGNAL: ${sym} is {badge.upper()} (score {score})")
            if badge == 'too-late':
                alerts.append(f"  CAUTION: ${sym} Too-Late — momentum may be exhausted")
            if rsi and rsi > 70:
                alerts.append(f"  {'OVERBOUGHT' if rsi > 80 else 'Elevated RSI'}: ${sym} RSI {rsi}")
            if rsi and rsi < 30:
                alerts.append(f"  OVERSOLD: ${sym} RSI {rsi} — potential bounce zone")
            if abs(pct_val(c1d)) > 5:
                d = "UP" if pct_val(c1d) > 0 else "DOWN"
                alerts.append(f"  BIG MOVE: ${sym} {d} {c1d} today")
            if abs(pct_val(c5d)) > 10:
                d = "up" if pct_val(c5d) > 0 else "down"
                alerts.append(f"  WEEKLY: ${sym} {d} {c5d} over 5 days")
            if risk == 'conservative' and score > 80:
                alerts.append(f"  NOTE: ${sym} score {score} — high momentum for conservative account")

        if alerts:
            lines.append('')
            lines.append('ALERTS:')
            lines.extend(alerts)

        lines.append('')
        lines.append('HOLDINGS:')
        lines.extend(holding_lines)

    return '\n'.join(lines), cache


def main():
    args = sys.argv[1:]
    as_json = '--json' in args
    account_filter = None

    # Find portfolio file (first non-flag argument)
    portfolio_file = None
    for i, a in enumerate(args):
        if a == '--account' and i + 1 < len(args):
            account_filter = args[i + 1]
        elif not a.startswith('-') and a.endswith('.json'):
            portfolio_file = a

    if not portfolio_file:
        print("Usage: python3 bf-portfolio.py portfolios.json [--account NAME] [--json]")
        sys.exit(1)

    if not os.path.exists(portfolio_file):
        print(f"ERROR: {portfolio_file} not found")
        sys.exit(1)

    with open(portfolio_file) as f:
        portfolios = json.load(f)

    accounts = portfolios.get('accounts', [])
    if not accounts:
        print("No accounts found in portfolio file")
        sys.exit(1)

    brief_text, cache = generate_brief(accounts, account_filter)

    if as_json:
        print(json.dumps({
            'brief': brief_text,
            'signals': {s: {'score': d.get('score'), 'badge': d.get('badge')}
                        for s, d in cache.items()}
        }, indent=2))
    else:
        print(brief_text)


if __name__ == '__main__':
    main()
```

### scripts/bf-sectors.py

```python
#!/usr/bin/env python3
"""Sector momentum analysis — which sectors have the most signals firing."""

import json
import os
import ssl
import sys
import urllib.request
from collections import defaultdict

BF_API_KEY = os.environ.get('BF_API_KEY', '')
BF_BASE = 'https://bananafarmer.app/api/bot/v1'

# Common sector classifications for well-known tickers
SECTOR_MAP = {
    # Tech
    'AAPL': 'Technology', 'MSFT': 'Technology', 'NVDA': 'Technology', 'AMD': 'Technology',
    'GOOGL': 'Technology', 'GOOG': 'Technology', 'META': 'Technology', 'AMZN': 'Technology',
    'TSLA': 'Technology', 'CRM': 'Technology', 'ORCL': 'Technology', 'ADBE': 'Technology',
    'INTC': 'Technology', 'AVGO': 'Technology', 'CSCO': 'Technology', 'ANET': 'Technology',
    'AKAM': 'Technology', 'CRWV': 'Technology',
    # Healthcare
    'UNH': 'Healthcare', 'JNJ': 'Healthcare', 'ABBV': 'Healthcare', 'ABT': 'Healthcare',
    'LLY': 'Healthcare', 'PFE': 'Healthcare', 'MRK': 'Healthcare', 'TMO': 'Healthcare',
    'ANAB': 'Healthcare',
    # Financial
    'JPM': 'Financials', 'BAC': 'Financials', 'WFC': 'Financials', 'GS': 'Financials',
    'MS': 'Financials', 'AXP': 'Financials', 'BLK': 'Financials', 'AFG': 'Financials',
    # Energy
    'XOM': 'Energy', 'CVX': 'Energy', 'DVN': 'Energy', 'COP': 'Energy',
    'CTRA': 'Energy', 'OXY': 'Energy', 'SLB': 'Energy',
    # Consumer
    'WMT': 'Consumer', 'KO': 'Consumer', 'PEP': 'Consumer', 'PG': 'Consumer',
    'COST': 'Consumer', 'MCD': 'Consumer', 'NKE': 'Consumer', 'SBUX': 'Consumer',
    'BURL': 'Consumer', 'BKE': 'Consumer',
    # Industrial
    'CAT': 'Industrials', 'BA': 'Industrials', 'HON': 'Industrials', 'GE': 'Industrials',
    'MMM': 'Industrials', 'ACM': 'Industrials', 'BAH': 'Industrials', 'BLDR': 'Industrials',
    # Real Estate
    'ARE': 'Real Estate', 'AMT': 'Real Estate', 'CCI': 'Real Estate',
    # Utilities
    'NEE': 'Utilities', 'DUK': 'Utilities', 'SO': 'Utilities',
    # Materials
    'AMCR': 'Materials', 'APD': 'Materials',
    # Airlines/Transport
    'AAL': 'Transport', 'UAL': 'Transport', 'DAL': 'Transport',
    # ETFs
    'QQQ': 'ETF', 'SPY': 'ETF', 'VOO': 'ETF', 'VTI': 'ETF', 'SCHD': 'ETF',
}


def bf_get(endpoint, timeout=15):
    if not BF_API_KEY:
        print("ERROR: BF_API_KEY not set. Get your key at https://bananafarmer.app")
        sys.exit(1)
    url = f"{BF_BASE}/{endpoint}"
    headers = {'x-bf-bot-key': BF_API_KEY, 'User-Agent': 'BananaFarmerBot/1.0'}
    req = urllib.request.Request(url, headers=headers)
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            body = json.loads(resp.read().decode('utf-8'))
            return body.get('data', body)
    except urllib.error.HTTPError as e:
        if e.code == 403:
            try:
                err_body = json.loads(e.read().decode('utf-8'))
                err_code = err_body.get('error', {}).get('code', '')
            except Exception:
                err_code = ''
            if err_code == 'TIER_ACCESS_DENIED':
                print(f"ERROR: This endpoint requires a higher tier. Upgrade at https://bananafarmer.app/pricing")
                print(f"  Endpoint: /{endpoint}")
                print(f"  Free tier has access to: health, discover, signals/top, requests/mine")
                return None
            print(f"ERROR: 403 Forbidden on /{endpoint}. Check your API key and User-Agent header.")
            return None
        elif e.code == 429:
            print(f"ERROR: Rate limit exceeded. Wait a moment and try again.")
            return None
        raise


def classify_sector(symbol, name=''):
    """Classify a ticker into a sector. Uses known map first, then name-based heuristics."""
    if symbol in SECTOR_MAP:
        return SECTOR_MAP[symbol]

    name_lower = name.lower()
    if any(w in name_lower for w in ['pharma', 'biotech', 'health', 'medical', 'therapeutics']):
        return 'Healthcare'
    if any(w in name_lower for w in ['bank', 'financial', 'capital', 'insurance']):
        return 'Financials'
    if any(w in name_lower for w in ['energy', 'oil', 'gas', 'petroleum', 'solar']):
        return 'Energy'
    if any(w in name_lower for w in ['tech', 'software', 'semiconductor', 'digital', 'cloud']):
        return 'Technology'
    if any(w in name_lower for w in ['retail', 'restaurant', 'food', 'beverage', 'consumer']):
        return 'Consumer'
    if any(w in name_lower for w in ['reit', 'real estate', 'property']):
        return 'Real Estate'
    if any(w in name_lower for w in ['etf', 'fund', 'trust', 'index']):
        return 'ETF'

    return 'Other'


def analyze_sectors(as_json=False):
    # Get top signals
    data = bf_get('signals/top?limit=50&badge=all')
    if not data:
        print("No signal data available")
        return

    signals = data if isinstance(data, list) else data.get('signals', [])

    # Deduplicate
    seen = set()
    unique = []
    for s in signals:
        sym = s.get('symbol', '')
        if sym and sym not in seen:
            seen.add(sym)
            unique.append(s)

    # Group by sector
    sectors = defaultdict(list)
    for s in unique:
        sym = s.get('symbol', '')
        name = s.get('name', '')
        sector = classify_sector(sym, name)
        sectors[sector].append(s)

    if as_json:
        result = {}
        for sector, sigs in sorted(sectors.items(), key=lambda x: -len(x[1])):
            result[sector] = {
                'count': len(sigs),
                'avg_score': sum(s.get('score', 0) for s in sigs) / len(sigs) if sigs else 0,
                'tickers': [s.get('symbol') for s in sigs],
            }
        print(json.dumps(result, indent=2))
        return

    print(f"SECTOR MOMENTUM ANALYSIS")
    print(f"Signals analyzed: {len(unique)}")
    print("=" * 55)
    print()

    # Sort sectors by count and avg score
    sorted_sectors = sorted(sectors.items(),
                           key=lambda x: (-len(x[1]), -sum(s.get('score', 0) for s in x[1]) / max(len(x[1]), 1)))

    for sector, sigs in sorted_sectors:
        count = len(sigs)
        avg_score = sum(s.get('score', 0) for s in sigs) / count if count else 0
        ripe = sum(1 for s in sigs if s.get('badge') in ('ripe', 'overripe'))
        top = max(sigs, key=lambda s: s.get('score', 0))

        heat = "HOT" if avg_score >= 70 else "WARM" if avg_score >= 60 else "COOL" if avg_score >= 40 else "COLD"
        bar = "#" * min(count, 20)

        print(f"  {sector:<16} [{heat}] {count} signals, avg score {avg_score:.0f}")
        print(f"    {bar}")
        if ripe:
            print(f"    Ripe signals: {ripe}")
        print(f"    Top: ${top.get('symbol')} (score {top.get('score')})")

        # Show top 3 tickers
        top3 = sorted(sigs, key=lambda s: -s.get('score', 0))[:3]
        tickers = ', '.join(f"${s.get('symbol')} ({s.get('score')})" for s in top3)
        print(f"    Leaders: {tickers}")
        print()

    # Summary
    hottest = max(sorted_sectors, key=lambda x: sum(s.get('score', 0) for s in x[1]) / max(len(x[1]), 1))
    most_active = max(sorted_sectors, key=lambda x: len(x[1]))
    print(f"Hottest sector: {hottest[0]} (avg score {sum(s.get('score', 0) for s in hottest[1]) / len(hottest[1]):.0f})")
    print(f"Most active: {most_active[0]} ({len(most_active[1])} signals)")


def main():
    as_json = '--json' in sys.argv
    analyze_sectors(as_json)


if __name__ == '__main__':
    main()
```

### scripts/bf-watchlist.py

```python
#!/usr/bin/env python3
"""Curated daily watchlist from Banana Farmer — pre-picked signals with editorial context."""

import json
import os
import ssl
import sys
import urllib.request

BF_API_KEY = os.environ.get('BF_API_KEY', '')
BF_BASE = 'https://bananafarmer.app/api/bot/v1'


def bf_get(endpoint, timeout=15):
    if not BF_API_KEY:
        print("ERROR: BF_API_KEY not set. Get your key at https://bananafarmer.app")
        sys.exit(1)
    url = f"{BF_BASE}/{endpoint}"
    headers = {'x-bf-bot-key': BF_API_KEY, 'User-Agent': 'BananaFarmerBot/1.0'}
    req = urllib.request.Request(url, headers=headers)
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            body = json.loads(resp.read().decode('utf-8'))
            return body.get('data', body)
    except urllib.error.HTTPError as e:
        if e.code == 403:
            try:
                err_body = json.loads(e.read().decode('utf-8'))
                err_code = err_body.get('error', {}).get('code', '')
            except Exception:
                err_code = ''
            if err_code == 'TIER_ACCESS_DENIED':
                print(f"ERROR: This endpoint requires a higher tier. Upgrade at https://bananafarmer.app/pricing")
                print(f"  Endpoint: /{endpoint}")
                print(f"  Free tier has access to: health, discover, signals/top, requests/mine")
                return None
            print(f"ERROR: 403 Forbidden on /{endpoint}. Check your API key and User-Agent header.")
            return None
        elif e.code == 429:
            print(f"ERROR: Rate limit exceeded. Wait a moment and try again.")
            return None
        raise


def show_watchlist(as_json=False):
    data = bf_get('content/watchlist')
    if not data:
        print("No watchlist data available")
        return

    items = data.get('watchlist', data) if isinstance(data, dict) else data
    if not items:
        print("Watchlist is empty today")
        return

    if as_json:
        print(json.dumps(items, indent=2))
        return

    print(f"DAILY WATCHLIST — {len(items)} picks")
    print("=" * 50)
    print()

    for item in items:
        sym = item.get('symbol', '?')
        score = item.get('score', '?')
        reason = item.get('reason', '')
        category = item.get('category', '')
        price = item.get('currentPrice')
        coil = item.get('coilScore')
        rsi = item.get('rsi')

        line = f"  ${sym} — Score {score}"
        if price:
            line += f" — ${price:,.2f}"
        print(line)

        extras = []
        if coil:
            extras.append(f"Coil {coil}")
        if rsi:
            extras.append(f"RSI {rsi}")
        if extras:
            print(f"    Technicals: {', '.join(extras)}")

        if category:
            print(f"    Category: {category}")
        if reason:
            print(f"    Why: {reason}")
        print()


def show_scorecard(as_json=False):
    data = bf_get('content/scorecard')
    if not data:
        print("No scorecard data available")
        return

    sdata = data.get('data', data) if isinstance(data, dict) else data

    if as_json:
        print(json.dumps(sdata, indent=2))
        return

    print("SYSTEM SCORECARD")
    print("=" * 50)

    overview = sdata.get('overview', {})
    if overview:
        print(f"\n  Total signals: {overview.get('totalSignalsAnalyzed', '?'):,}")
        print(f"  Data span: {overview.get('dataSpanDays', '?')} days")
        print(f"  Stocks tracked: {overview.get('stocksTracked', '?'):,}")

    wr = sdata.get('winRatesByHorizon', sdata.get('winRates', {}))
    ripe = wr.get('ripeSignals', wr)
    if ripe:
        print(f"\n  Win rates (Ripe signals):")
        for period in ['1d', '3d', '5d', '10d', '1mo', '2mo']:
            p = ripe.get(period, {})
            if p:
                rate = p.get('winRate', 0)
                avg = p.get('avgReturn', 0)
                if isinstance(rate, (int, float)) and rate > 0:
                    # API returns percentages as numbers (76.5 = 76.5%), not decimals
                    print(f"    {period}: {rate:.1f}% win rate, avg +{avg:.2f}%")

    thresh = sdata.get('byScoreThreshold', {})
    if thresh:
        print(f"\n  By score threshold (5d):")
        for label, key in [('80-85', '80to85'), ('85-90', '85to90'), ('90-95', '90to95'), ('95+', '95plus')]:
            t = thresh.get(key, {})
            if t and t.get('winRate5d'):
                print(f"    Score {label}: {t['winRate5d']:.1f}% win rate, n={t.get('sampleSize', '?')}")


def show_horizons(as_json=False):
    data = bf_get('stats/horizons')
    if not data:
        print("No horizon data available")
        return

    hdata = data.get('data', data) if isinstance(data, dict) else data

    if as_json:
        print(json.dumps(hdata, indent=2))
        return

    print("TIME HORIZON ANALYSIS")
    print("=" * 50)
    print()
    print("How long should you hold? Win rates improve significantly with time:")
    print()

    horizons = hdata.get('horizons', hdata)
    if isinstance(horizons, dict):
        for period, stats in horizons.items():
            if isinstance(stats, dict):
                wr = stats.get('winRate', 0)
                avg_r = stats.get('avgReturn', 0)
                if isinstance(wr, (int, float)) and wr > 0:
                    print(f"  {period}: {wr:.1%} win rate, avg +{avg_r:.2%}")
    elif isinstance(horizons, list):
        for h in horizons:
            period = h.get('period', '?')
            wr = h.get('winRate', 0)
            avg_r = h.get('avgReturn', 0)
            print(f"  {period}: {wr:.1%} win rate, avg +{avg_r:.2%}")

    print()
    print("Key insight: Patience pays. The 5-day win rate (79.9%) is significantly")
    print("higher than the 1-day rate. Most signals need 3-5 days to play out fully.")


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 bf-watchlist.py <command> [--json]")
        print()
        print("Commands:")
        print("  picks       Today's curated watchlist picks")
        print("  scorecard   System win rates and performance stats")
        print("  horizons    Time horizon analysis (how long to hold)")
        sys.exit(1)

    cmd = sys.argv[1].lower()
    as_json = '--json' in sys.argv

    if cmd == 'picks':
        show_watchlist(as_json)
    elif cmd == 'scorecard':
        show_scorecard(as_json)
    elif cmd == 'horizons':
        show_horizons(as_json)
    else:
        print(f"Unknown command: {cmd}")
        sys.exit(1)


if __name__ == '__main__':
    main()
```

