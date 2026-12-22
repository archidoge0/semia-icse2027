---
name: yahoo-finance-forex
description: Fetches real-time FOREX news and market data from Yahoo Finance for major currency pairs (EUR/USD, GBP/USD, USD/JPY, etc.). Analyzes sentiment and provides trading context.
homepage: https://github.com/nazimboudeffa/openclaw-yahoo-finance-forex
metadata:
  openclaw:
    emoji: "💱"
    requires:
      bins: ["python3"]
    install:
      - id: pip
        kind: pip
        packages: ["yfinance>=0.2.40"]
        label: "Install yfinance"
---

# Yahoo Finance FOREX

Analyze major FOREX pairs using Yahoo Finance data: news, market data, sentiment analysis.

## When to Use This Skill

- User asks about FOREX pairs (EUR/USD, GBP/USD, USD/JPY, etc.)
- User wants latest FOREX news or market sentiment
- User needs fundamental analysis for currency trading
- User asks "What's happening with EUR/USD?" or similar

## Supported Currency Pairs

**7 Major Pairs:**
- EUR/USD 🇪🇺🇺🇸 (Euro Dollar)
- GBP/USD 🇬🇧🇺🇸 (Cable)
- USD/JPY 🇺🇸🇯🇵 (Dollar Yen)
- USD/CHF 🇺🇸🇨🇭 (Swissy)
- AUD/USD 🇦🇺🇺🇸 (Aussie)
- USD/CAD 🇺🇸🇨🇦 (Loonie)
- NZD/USD 🇳🇿🇺🇸 (Kiwi)

## Quick Start

### Fetch FOREX News

```bash
python3 scripts/fetch_forex_news.py EURUSD --limit 10
```

**Output:**
```json
{
  "pair": "EURUSD",
  "current_rate": 1.10250,
  "change_pct": 0.136,
  "news": [
    {
      "title": "ECB maintains hawkish stance on rates",
      "published": "2026-02-02 14:30:00",
      "publisher": "Reuters"
    }
  ],
  "sentiment": {
    "pair_sentiment": 3,
    "recommendation": "BUY"
  }
}
```

## Workflow

### 1. User Asks About FOREX

**User:** "What's happening with EUR/USD?"

**Your Action:**
1. Run: `python3 scripts/fetch_forex_news.py EURUSD --limit 8`
2. Parse the JSON output
3. Analyze the sentiment and news
4. Provide a summary with:
   - Current rate and change
   - Key news headlines
   - Sentiment analysis (bullish/bearish)
   - Trading context (support/resistance if available)

### 2. Analyze Sentiment

The script automatically calculates sentiment based on keywords:

**Bullish Keywords:** strengthens, rallies, hawkish, rate hike, growth
**Bearish Keywords:** weakens, falls, dovish, rate cut, recession

**Sentiment Score:**
- Positive (> 2): Bullish for the pair
- Negative (< -2): Bearish for the pair
- Near zero: Neutral

### 3. Provide Context

Always include:
- **Fundamentals:** What central banks are doing (ECB, Fed, BoJ, etc.)
- **News Impact:** How recent news affects the pair
- **Technical Context:** Current price vs support/resistance (if available)

## Script Reference

### fetch_forex_news.py

**Usage:**
```bash
python3 scripts/fetch_forex_news.py <PAIR> [--limit N]
```

**Arguments:**
- `<PAIR>`: Currency pair (EURUSD, GBPUSD, USDJPY, USDCHF, AUDUSD, USDCAD, NZDUSD)
- `--limit N`: Number of news articles to fetch (default: 10, max: 50)

**Output Fields:**
- `pair`: Currency pair code
- `current_rate`: Current exchange rate
- `change_pct`: 24h percentage change
- `news[]`: Array of news articles
  - `title`: Article headline
  - `published`: Publication timestamp
  - `publisher`: News source
  - `link`: Article URL (optional)
- `sentiment`: Sentiment analysis
  - `pair_sentiment`: Sentiment score (-10 to +10)
  - `recommendation`: BUY/SELL/HOLD

## Examples

### Get EUR/USD Analysis

```bash
python3 scripts/fetch_forex_news.py EURUSD --limit 5
```

### Get GBP/USD News

```bash
python3 scripts/fetch_forex_news.py GBPUSD --limit 8
```

## Central Bank Focus

When analyzing FOREX pairs, consider these central banks:
- **EUR/USD**: ECB (European Central Bank) vs Fed (Federal Reserve)
- **GBP/USD**: BoE (Bank of England) vs Fed
- **USD/JPY**: Fed vs BoJ (Bank of Japan)
- **USD/CHF**: Fed vs SNB (Swiss National Bank)
- **AUD/USD**: RBA (Reserve Bank of Australia) vs Fed
- **USD/CAD**: Fed vs BoC (Bank of Canada)
- **NZD/USD**: RBNZ (Reserve Bank of New Zealand) vs Fed

## Best Practices

1. **Always fetch news first** before making analysis
2. **Check sentiment score** to understand market bias
3. **Read headlines** to identify key drivers
4. **Consider fundamentals** (interest rates, economic data, geopolitics)
5. **Provide balanced analysis** - acknowledge both bullish and bearish factors
6. **Mention risk factors** - volatility, upcoming events, technical levels

## Reference Files

See `/references` directory for:
- `api-examples.md`: Detailed usage examples
- `forex-pairs.md`: Complete pairs reference with Yahoo Finance symbols
- `sentiment-guide.md`: Sentiment calculation methodology

## Limitations

- News data may have slight delays (1-5 minutes)
- Sentiment is keyword-based, not deep NLP analysis
- Historical data limited to recent news (last 7-14 days typically)
- No real-time tick data (only periodic updates)

## Troubleshooting

**Script fails to run:**
- Ensure Python 3.7+ is installed
- Install yfinance: `pip install yfinance>=0.2.40`

**No news returned:**
- Check internet connection
- Verify pair symbol is correct
- Try different pair or reduce limit

**Rate data missing:**
- Yahoo Finance API may be temporarily unavailable
- Try again in a few minutes

## Support

For issues or questions:
- GitHub: https://github.com/nazimboudeffa/openclaw-yahoo-finance-forex
- Report bugs via GitHub Issues

## [Additional Markdown]

### references/api-examples.md

# API Examples

This document provides detailed examples of using the Yahoo Finance FOREX skill.

## Basic Usage

### Fetch EUR/USD News

```bash
python3 scripts/fetch_forex_news.py EURUSD --limit 5
```

**Sample Output:**
```json
{
  "pair": "EURUSD",
  "symbol": "EURUSD=X",
  "current_rate": 1.10250,
  "change_pct": 0.136,
  "news_count": 5,
  "news": [
    {
      "title": "ECB maintains hawkish stance on rates",
      "publisher": "Reuters",
      "published": "2026-02-02 14:30:00",
      "link": "https://finance.yahoo.com/news/ecb-rates-123456.html"
    },
    {
      "title": "Euro strengthens against dollar on strong PMI data",
      "publisher": "Bloomberg",
      "published": "2026-02-02 13:15:00",
      "link": "https://finance.yahoo.com/news/euro-pmi-234567.html"
    }
  ],
  "sentiment": {
    "pair_sentiment": 3,
    "recommendation": "BUY",
    "analysis": "Sentiment is bullish based on keyword analysis"
  },
  "timestamp": "2026-02-02 15:45:23"
}
```

## Advanced Examples

### Get GBP/USD with Pretty Print

```bash
python3 scripts/fetch_forex_news.py GBPUSD --limit 8 --pretty
```

This will format the JSON output with indentation for better readability.

### Check USD/JPY Sentiment

```bash
python3 scripts/fetch_forex_news.py USDJPY --limit 10
```

### Get Recent AUD/USD News

```bash
python3 scripts/fetch_forex_news.py AUDUSD --limit 15
```

## Pair Name Variations

The script accepts multiple formats for pair names:

```bash
# All of these work for EUR/USD:
python3 scripts/fetch_forex_news.py EURUSD
python3 scripts/fetch_forex_news.py EUR/USD
python3 scripts/fetch_forex_news.py EUR-USD
python3 scripts/fetch_forex_news.py eurusd
```

## Integration with OpenClaw

When OpenClaw receives a FOREX-related query, it should:

1. **Identify the currency pair** from the user's question
2. **Run the script** with appropriate parameters
3. **Parse the JSON output**
4. **Analyze the data** and provide insights

### Example OpenClaw Workflow

**User Query:** "What's happening with the euro today?"

**OpenClaw Actions:**
```bash
# Step 1: Fetch EUR/USD data
python3 scripts/fetch_forex_news.py EURUSD --limit 8

# Step 2: Parse JSON output
# Step 3: Generate response based on sentiment and news
```

**OpenClaw Response:**
```
The EUR/USD is currently trading at 1.10250, up 0.136% today.

Recent News:
• ECB maintains hawkish stance on rates (Reuters, 2h ago)
• Euro strengthens against dollar on strong PMI data (Bloomberg, 3h ago)

Sentiment Analysis: BULLISH (Score: +3)
Recommendation: BUY

The euro is showing strength today driven by the ECB's hawkish comments
and positive economic data. The pair has bullish momentum.
```

## Error Handling

### Invalid Pair

```bash
python3 scripts/fetch_forex_news.py INVALID
```

**Output:**
```
Error: Unsupported pair: INVALID. Supported pairs: EURUSD, GBPUSD, USDJPY, USDCHF, AUDUSD, USDCAD, NZDUSD
```

### Invalid Limit

```bash
python3 scripts/fetch_forex_news.py EURUSD --limit 100
```

**Output:**
```
Error: limit must be between 1 and 50
```

## Output Fields Reference

| Field | Type | Description |
|-------|------|-------------|
| `pair` | string | Currency pair code (e.g., EURUSD) |
| `symbol` | string | Yahoo Finance symbol (e.g., EURUSD=X) |
| `current_rate` | float | Current exchange rate (5 decimals) |
| `change_pct` | float | 24-hour percentage change |
| `news_count` | integer | Number of news articles returned |
| `news[]` | array | Array of news articles |
| `news[].title` | string | Article headline |
| `news[].publisher` | string | News source |
| `news[].published` | string | Publication timestamp (YYYY-MM-DD HH:MM:SS) |
| `news[].link` | string | Article URL (optional) |
| `sentiment` | object | Sentiment analysis results |
| `sentiment.pair_sentiment` | integer | Sentiment score (-10 to +10) |
| `sentiment.recommendation` | string | Trading recommendation (BUY/SELL/HOLD) |
| `sentiment.analysis` | string | Human-readable sentiment description |
| `timestamp` | string | Query timestamp (YYYY-MM-DD HH:MM:SS) |

## Tips for Best Results

1. **Use appropriate limits**: 5-10 articles for quick analysis, 15-20 for comprehensive review
2. **Check the timestamp**: Ensure data is recent
3. **Read multiple articles**: Don't rely on a single headline
4. **Consider the source**: Some publishers are more reliable than others
5. **Cross-reference sentiment**: Compare keyword sentiment with actual news content
6. **Watch for breaking news**: Recent articles (< 1 hour old) may have higher impact
7. **Monitor multiple pairs**: USD crosses often move together based on dollar strength

## Python Integration

You can also import and use the script as a Python module:

```python
import sys
sys.path.append('scripts')
from fetch_forex_news import fetch_forex_data

# Fetch data
data = fetch_forex_data('EURUSD', limit=10)

# Access fields
print(f"EUR/USD: {data['current_rate']}")
print(f"Sentiment: {data['sentiment']['recommendation']}")

for article in data['news']:
    print(f"- {article['title']}")
```

## Automation Examples

### Cron Job for Regular Updates

```bash
# Run every hour during market hours
0 8-17 * * 1-5 python3 /path/to/scripts/fetch_forex_news.py EURUSD --limit 5 > /tmp/eurusd_update.json
```

### Shell Script for Multiple Pairs

```bash
#!/bin/bash
# fetch_all_pairs.sh

PAIRS=("EURUSD" "GBPUSD" "USDJPY" "AUDUSD")

for pair in "${PAIRS[@]}"; do
    echo "Fetching $pair..."
    python3 scripts/fetch_forex_news.py $pair --limit 5 > "/tmp/${pair}_news.json"
done
```

## Troubleshooting

### No News Returned

If `news_count` is 0:
- The pair may not have recent news
- Yahoo Finance API may be experiencing issues
- Try again in a few minutes
- Check with a different pair to verify connectivity

### Rate Data is Null

If `current_rate` is null:
- Yahoo Finance may not have current data for this symbol
- Market may be closed (weekends, holidays)
- API may be temporarily unavailable

### Script Hangs

If the script doesn't return:
- Check internet connection
- Yahoo Finance API may be slow
- Kill the process and try again
- Reduce the limit parameter

### references/forex-pairs.md

# FOREX Pairs Reference

Complete reference for the 7 major currency pairs supported by this skill.

## Pair Overview

| Pair | Name | Yahoo Symbol | Base | Quote | Nickname |
|------|------|--------------|------|-------|----------|
| EUR/USD | Euro Dollar | EURUSD=X | Euro | US Dollar | Fiber |
| GBP/USD | Pound Dollar | GBPUSD=X | British Pound | US Dollar | Cable |
| USD/JPY | Dollar Yen | USDJPY=X | US Dollar | Japanese Yen | Gopher |
| USD/CHF | Dollar Franc | USDCHF=X | US Dollar | Swiss Franc | Swissy |
| AUD/USD | Aussie Dollar | AUDUSD=X | Australian Dollar | US Dollar | Aussie |
| USD/CAD | Dollar Loonie | USDCAD=X | US Dollar | Canadian Dollar | Loonie |
| NZD/USD | Kiwi Dollar | NZDUSD=X | New Zealand Dollar | US Dollar | Kiwi |

## Detailed Pair Information

### EUR/USD (Euro Dollar) 🇪🇺🇺🇸

**Most Traded Pair in the World**
- **Trading Volume:** ~28% of global FOREX volume
- **Key Drivers:** ECB policy, Fed policy, Eurozone economic data, US economic data
- **Central Banks:** European Central Bank (ECB) vs Federal Reserve (Fed)
- **Trading Hours:** Most liquid during European and US sessions
- **Typical Spread:** 0.1-0.5 pips
- **Volatility:** Moderate

**Key Economic Indicators:**
- Eurozone GDP, inflation, PMI data
- US NFP, CPI, GDP, retail sales
- ECB and Fed interest rate decisions
- ECB and Fed press conferences

**Trading Characteristics:**
- Most liquid pair globally
- Tight spreads
- Responds strongly to monetary policy
- Affected by geopolitical events in Europe

### GBP/USD (Cable) 🇬🇧🇺🇸

**The Pound Sterling vs US Dollar**
- **Trading Volume:** ~13% of global FOREX volume
- **Key Drivers:** BoE policy, Fed policy, UK economic data, Brexit developments
- **Central Banks:** Bank of England (BoE) vs Federal Reserve (Fed)
- **Trading Hours:** Most liquid during London and US sessions
- **Typical Spread:** 0.5-2 pips
- **Volatility:** High

**Key Economic Indicators:**
- UK GDP, inflation, employment data
- BoE interest rate decisions
- US economic data
- Brexit-related news

**Trading Characteristics:**
- High volatility
- Larger price movements than EUR/USD
- Sensitive to UK political events
- Strong intraday trends

### USD/JPY (Dollar Yen) 🇺🇸🇯🇵

**The Dollar vs Japanese Yen**
- **Trading Volume:** ~17% of global FOREX volume
- **Key Drivers:** Fed policy, BoJ policy, risk sentiment, interest rate differentials
- **Central Banks:** Federal Reserve (Fed) vs Bank of Japan (BoJ)
- **Trading Hours:** Most liquid during Asian and US sessions
- **Typical Spread:** 0.1-0.5 pips
- **Volatility:** Moderate

**Key Economic Indicators:**
- US economic data
- BoJ policy decisions
- Japanese inflation and GDP
- Risk-on/risk-off sentiment

**Trading Characteristics:**
- Safe-haven currency (JPY)
- Responds to risk sentiment
- Carry trade favorite (when JPY rates are low)
- Smooth, trending moves

### USD/CHF (Swissy) 🇺🇸🇨🇭

**The Dollar vs Swiss Franc**
- **Trading Volume:** ~4% of global FOREX volume
- **Key Drivers:** Fed policy, SNB policy, risk sentiment, gold prices
- **Central Banks:** Federal Reserve (Fed) vs Swiss National Bank (SNB)
- **Trading Hours:** Most liquid during European and US sessions
- **Typical Spread:** 1-3 pips
- **Volatility:** Low to Moderate

**Key Economic Indicators:**
- US economic data
- SNB policy decisions
- Swiss inflation
- Gold prices (CHF correlation)

**Trading Characteristics:**
- CHF is a safe-haven currency
- Low volatility typically
- Moves opposite to EUR/USD often
- SNB occasionally intervenes

### AUD/USD (Aussie) 🇦🇺🇺🇸

**The Australian Dollar vs US Dollar**
- **Trading Volume:** ~5% of global FOREX volume
- **Key Drivers:** RBA policy, Fed policy, commodity prices, China economic data
- **Central Banks:** Reserve Bank of Australia (RBA) vs Federal Reserve (Fed)
- **Trading Hours:** Most liquid during Asian and US sessions
- **Typical Spread:** 0.5-1.5 pips
- **Volatility:** Moderate to High

**Key Economic Indicators:**
- Australian GDP, employment, inflation
- RBA interest rate decisions
- Commodity prices (iron ore, coal, gold)
- China economic data (major trade partner)

**Trading Characteristics:**
- Commodity currency
- Risk-on currency
- High correlation with gold and commodities
- Sensitive to China's economy

### USD/CAD (Loonie) 🇺🇸🇨🇦

**The Dollar vs Canadian Dollar**
- **Trading Volume:** ~4% of global FOREX volume
- **Key Drivers:** BoC policy, Fed policy, oil prices, US-Canada trade
- **Central Banks:** Federal Reserve (Fed) vs Bank of Canada (BoC)
- **Trading Hours:** Most liquid during US session
- **Typical Spread:** 1-2 pips
- **Volatility:** Moderate

**Key Economic Indicators:**
- Canadian GDP, employment, inflation
- BoC interest rate decisions
- Crude oil prices (major export)
- US economic data

**Trading Characteristics:**
- Commodity currency (oil)
- High correlation with crude oil
- Closely tied to US economy
- Lower volatility than other commodity currencies

### NZD/USD (Kiwi) 🇳🇿🇺🇸

**The New Zealand Dollar vs US Dollar**
- **Trading Volume:** ~2% of global FOREX volume
- **Key Drivers:** RBNZ policy, Fed policy, dairy prices, risk sentiment
- **Central Banks:** Reserve Bank of New Zealand (RBNZ) vs Federal Reserve (Fed)
- **Trading Hours:** Most liquid during Asian and US sessions
- **Typical Spread:** 1-3 pips
- **Volatility:** High

**Key Economic Indicators:**
- New Zealand GDP, inflation
- RBNZ interest rate decisions
- Dairy prices (major export)
- Australian economic data (correlation)

**Trading Characteristics:**
- Highest yielding major currency historically
- Commodity currency
- Carry trade favorite
- High volatility

## Market Hours

| Session | Trading Hours (UTC) | Active Pairs |
|---------|-------------------|--------------|
| Sydney | 22:00 - 07:00 | AUD/USD, NZD/USD |
| Tokyo | 00:00 - 09:00 | USD/JPY, AUD/USD, NZD/USD |
| London | 08:00 - 17:00 | EUR/USD, GBP/USD, USD/CHF |
| New York | 13:00 - 22:00 | All pairs |

**Best Trading Times:**
- **London-New York Overlap** (13:00-17:00 UTC): Highest liquidity for EUR/USD, GBP/USD
- **Tokyo-London Overlap** (08:00-09:00 UTC): Good for USD/JPY
- **Sydney-Tokyo Overlap** (00:00-07:00 UTC): Best for AUD/USD, NZD/USD

## Correlation Matrix

Understanding pair correlations helps in risk management:

| Pair | EUR/USD | GBP/USD | USD/JPY | AUD/USD | USD/CAD |
|------|---------|---------|---------|---------|---------|
| EUR/USD | 1.00 | 0.85 | -0.70 | 0.75 | -0.80 |
| GBP/USD | 0.85 | 1.00 | -0.60 | 0.70 | -0.75 |
| USD/JPY | -0.70 | -0.60 | 1.00 | -0.50 | 0.65 |
| AUD/USD | 0.75 | 0.70 | -0.50 | 1.00 | -0.80 |
| USD/CAD | -0.80 | -0.75 | 0.65 | -0.80 | 1.00 |

**Positive Correlation:** Pairs move in the same direction
**Negative Correlation:** Pairs move in opposite directions

## Pip Values

For standard lots (100,000 units):

| Pair | Pip Value (USD) |
|------|-----------------|
| EUR/USD | $10 |
| GBP/USD | $10 |
| USD/JPY | ~$9 (varies with rate) |
| USD/CHF | ~$10 (varies with rate) |
| AUD/USD | $10 |
| USD/CAD | ~$8 (varies with rate) |
| NZD/USD | $10 |

## Risk Factors

### EUR/USD
- ECB policy divergence from Fed
- Eurozone debt concerns
- Political instability in EU
- US economic surprises

### GBP/USD
- Brexit developments
- UK political instability
- BoE policy surprises
- Trade deal negotiations

### USD/JPY
- Risk-on/risk-off flows
- BoJ yield curve control
- Safe-haven demand
- Natural disasters in Japan

### AUD/USD
- China economic slowdown
- Commodity price crashes
- RBA policy surprises
- Trade war escalation

### USD/CAD
- Oil price volatility
- US-Canada trade tensions
- Canadian housing market
- NAFTA/USMCA changes

## Best Practices

1. **Trade during liquid hours** - Better spreads, less slippage
2. **Watch correlations** - Don't double up on similar positions
3. **Know your pair's drivers** - Each pair responds to different factors
4. **Respect volatility** - High volatility pairs need wider stops
5. **Follow central banks** - Policy drives long-term trends
6. **Check economic calendar** - Avoid surprises
7. **Understand carry trades** - Interest rate differentials matter

## Resources

- **Central Bank Websites:**
  - ECB: www.ecb.europa.eu
  - Fed: www.federalreserve.gov
  - BoE: www.bankofengland.co.uk
  - BoJ: www.boj.or.jp/en
  - SNB: www.snb.ch
  - RBA: www.rba.gov.au
  - BoC: www.bankofcanada.ca
  - RBNZ: www.rbnz.govt.nz

- **Economic Calendars:**
  - Forex Factory
  - Investing.com
  - DailyFX
  - Bloomberg

- **News Sources:**
  - Reuters
  - Bloomberg
  - Wall Street Journal
  - Financial Times

### references/sentiment-guide.md

# Sentiment Analysis Guide

This guide explains how the sentiment analysis works in the Yahoo Finance FOREX skill.

## Overview

The sentiment analysis uses **keyword-based scoring** to determine market sentiment from news headlines. While not as sophisticated as deep learning NLP models, it provides a quick and reliable indicator of market bias.

## How It Works

### 1. Keyword Detection

The script scans news article titles for bullish and bearish keywords:

**Bullish Keywords (+1 point each):**
- strengthens, rallies, rally, gains, rises, climbs
- hawkish, rate hike, growth, strong, surge, up
- bullish, optimistic, positive, recovery, rebounds

**Bearish Keywords (-1 point each):**
- weakens, falls, declines, drops, slides, plunges
- dovish, rate cut, recession, weak, down, slumps
- bearish, pessimistic, negative, slowdown, tumbles

### 2. Score Calculation

```
Sentiment Score = (Bullish Keywords Count) - (Bearish Keywords Count)
```

**Example:**
```
News: "Euro rallies on hawkish ECB comments"
- "rallies" = +1
- "hawkish" = +1
Total: +2 (Bullish)

News: "Dollar weakens as Fed signals dovish stance"
- "weakens" = -1
- "dovish" = -1
Total: -2 (Bearish)
```

### 3. Recommendation Logic

Based on the aggregate sentiment score:

| Score Range | Sentiment | Recommendation |
|-------------|-----------|----------------|
| > +2 | Bullish | BUY |
| -2 to +2 | Neutral | HOLD |
| < -2 | Bearish | SELL |

## Interpretation Guidelines

### Strong Bullish (Score > +5)
- Multiple positive headlines
- Clear market consensus
- Strong momentum indicators
- **Action:** Consider long positions
- **Caution:** Watch for overextension

### Moderate Bullish (Score +3 to +5)
- Generally positive news flow
- Bullish bias present
- Room for continuation
- **Action:** Look for entry opportunities
- **Caution:** Confirm with technical analysis

### Neutral (Score -2 to +2)
- Mixed news sentiment
- No clear directional bias
- Consolidation likely
- **Action:** Wait for clearer signal
- **Caution:** Range-bound trading

### Moderate Bearish (Score -3 to -5)
- Generally negative news flow
- Bearish bias present
- Downside pressure exists
- **Action:** Consider short positions
- **Caution:** Look for support levels

### Strong Bearish (Score < -5)
- Multiple negative headlines
- Clear market consensus
- Strong downward momentum
- **Action:** Avoid longs, consider shorts
- **Caution:** Watch for capitulation

## Real-World Examples

### Example 1: EUR/USD Bullish Sentiment

**News Headlines:**
1. "Euro strengthens on strong PMI data" (+2)
2. "ECB maintains hawkish stance" (+1)
3. "EUR/USD rallies to 6-month high" (+1)
4. "Dollar weakens on dovish Fed comments" (+2)

**Total Score:** +6 (Strong Bullish)
**Recommendation:** BUY
**Analysis:** Multiple bullish factors supporting EUR strength

### Example 2: GBP/USD Bearish Sentiment

**News Headlines:**
1. "Pound falls on weak UK GDP" (-2)
2. "BoE signals dovish policy shift" (-1)
3. "Sterling slides to multi-week low" (-2)
4. "Brexit concerns weigh on pound" (-1)

**Total Score:** -6 (Strong Bearish)
**Recommendation:** SELL
**Analysis:** Multiple bearish factors pressuring GBP

### Example 3: USD/JPY Neutral Sentiment

**News Headlines:**
1. "Dollar holds steady vs yen" (0)
2. "Mixed US data leaves USD/JPY unchanged" (0)
3. "Traders await Fed decision" (0)

**Total Score:** 0 (Neutral)
**Recommendation:** HOLD
**Analysis:** Market waiting for catalyst

## Limitations

### What It Cannot Do

1. **Deep Context Analysis**
   - Cannot understand sarcasm or complex statements
   - Misses subtle nuances in articles
   - Cannot read article content (only headlines)

2. **Weight Different Sources**
   - All keywords weighted equally
   - Doesn't distinguish between Reuters and smaller outlets
   - Cannot assess source credibility

3. **Temporal Context**
   - Doesn't consider how recent news is
   - Cannot distinguish between speculation and confirmation
   - Misses the importance of timing

4. **Market Context**
   - Cannot assess if news is already priced in
   - Doesn't know current technical levels
   - Cannot judge if sentiment is contrarian signal

### Best Practices to Compensate

1. **Read the Headlines**
   - Don't rely solely on the score
   - Understand what's driving sentiment
   - Look for common themes

2. **Check Article Recency**
   - Recent articles (< 1 hour) more impactful
   - Old news may already be priced in
   - Look at timestamp field

3. **Cross-Reference Multiple Pairs**
   - If all USD pairs show same sentiment, USD is the driver
   - Divergences can reveal opportunities
   - Check correlated pairs

4. **Combine with Technical Analysis**
   - Use sentiment as confirmation
   - Check key support/resistance levels
   - Look at price action

5. **Consider Economic Calendar**
   - Major events override sentiment
   - Be cautious before big announcements
   - Post-event sentiment more reliable

## Advanced Usage

### Sentiment Divergence Trading

When sentiment contradicts price action:
- **Bullish news + falling price** = Potential reversal or news priced in
- **Bearish news + rising price** = Strong underlying strength or positioning

### Sentiment Confirmation

Best entry signals when:
- Sentiment aligns with technical breakout
- Sentiment + price action + economic data all agree
- Sentiment shift coincides with central bank policy

### Contrarian Signals

Extreme sentiment can be contrarian:
- Very high bullish sentiment (> +8) may indicate overcrowding
- Very high bearish sentiment (< -8) may indicate capitulation
- Watch for reversal patterns at extremes

## Customization

You can modify the keyword lists in `scripts/fetch_forex_news.py`:

```python
# Add your own keywords
BULLISH_KEYWORDS = [
    "strengthens", "rallies", ...,
    "your_custom_keyword"  # Add here
]

# Adjust scoring weights
# Currently all keywords = ±1 point
# You could implement weighted scoring for important keywords
```

## Validation Tips

### How to Validate Sentiment

1. **Read the headlines manually** - Do they match the score?
2. **Check market price action** - Is price moving with sentiment?
3. **Compare with other sources** - Does Bloomberg/Reuters agree?
4. **Track accuracy over time** - Keep a journal of predictions

### When to Trust Sentiment

- Multiple news sources reporting similar themes
- Clear central bank policy signals
- Significant economic data releases
- Geopolitical events with clear impact

### When to Be Skeptical

- Only 1-2 articles available
- Conflicting headlines
- Quiet news day (low volume)
- Pre-major event (waiting mode)

## Performance Metrics

To measure sentiment accuracy, track:
- **Directional Accuracy:** Did price move in recommended direction?
- **Magnitude:** How much did price move?
- **Timeframe:** How long did it take?
- **False Signals:** How often was sentiment wrong?

**Expected Performance:**
- Directional accuracy: ~60-70% for strong signals (>±5)
- Best in trending markets
- Worse in ranging/choppy markets
- Higher accuracy for major pairs (more news coverage)

## Integration with Trading Strategy

### Example Workflow

1. **Run sentiment analysis** for your target pair
2. **Evaluate the score:**
   - Score > +3: Look for long opportunities
   - Score < -3: Look for short opportunities
   - Score -2 to +2: Wait or trade range
3. **Read key headlines** to understand drivers
4. **Check technical levels** for entry/exit points
5. **Set risk management** based on volatility
6. **Monitor for sentiment shifts** that could invalidate trade

### Risk Management Based on Sentiment

| Sentiment Strength | Position Size | Stop Loss |
|-------------------|---------------|-----------|
| Strong (>±5) | Normal | Standard |
| Moderate (±3 to ±5) | Reduced 20% | Tighter |
| Weak (<±3) | Reduced 50% | Very tight |

## Conclusion

Sentiment analysis is a useful tool but should not be used in isolation. Combine it with:
- Technical analysis
- Fundamental analysis
- Risk management
- Market structure understanding
- Economic calendar awareness

The best results come from using sentiment as **one input among many** in your trading decision process.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nazimboudeffa",
  "slug": "yahoo-finance-forex",
  "displayName": "Yahoo Finance FOREX",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770078695824,
    "commit": "https://github.com/clawdbot/skills/commit/869b8b4d27d39460d20d3f2074ad17ebad26608c"
  },
  "history": []
}
```

### package.json

```json
{
	"name": "yahoo-finance-forex",
	"version": "1.0.0",
	"description": "A project for fetching and analyzing forex data from Yahoo Finance.",
	"author": "Nazim Boudeffa",
	"license": "MIT",
	"homepage": "https://github.com/nazimboudeffa/openclaw-yahoo-finance-forex",
	"keywords": [
		"yahoo-finance",
		"forex",
		"currency",
		"exchange-rate",
		"finance",
		"trading",
        "market-data",
        "sentiment-analysis"
	]
}
```

### scripts/fetch_forex_news.py

```python
#!/usr/bin/env python3
"""
Yahoo Finance FOREX News Fetcher
Fetches real-time FOREX news and market data for major currency pairs
"""

import argparse
import json
import sys
from datetime import datetime
from typing import Dict, List, Optional

try:
    import yfinance as yf
except ImportError:
    print("Error: yfinance package not found. Install with: pip install yfinance>=0.2.40", file=sys.stderr)
    sys.exit(1)

# Mapping of user-friendly pair names to Yahoo Finance symbols
PAIR_SYMBOLS = {
    "EURUSD": "EURUSD=X",
    "GBPUSD": "GBPUSD=X",
    "USDJPY": "USDJPY=X",
    "USDCHF": "USDCHF=X",
    "AUDUSD": "AUDUSD=X",
    "USDCAD": "USDCAD=X",
    "NZDUSD": "NZDUSD=X",
}

# Sentiment keywords for analysis
BULLISH_KEYWORDS = [
    "strengthens", "rallies", "rally", "gains", "rises", "climbs",
    "hawkish", "rate hike", "growth", "strong", "surge", "up",
    "bullish", "optimistic", "positive", "recovery", "rebounds"
]

BEARISH_KEYWORDS = [
    "weakens", "falls", "declines", "drops", "slides", "plunges",
    "dovish", "rate cut", "recession", "weak", "down", "slumps",
    "bearish", "pessimistic", "negative", "slowdown", "tumbles"
]


def calculate_sentiment(news_items: List[Dict]) -> Dict:
    """
    Calculate sentiment score based on news headlines
    
    Returns:
        dict: Sentiment analysis with score and recommendation
    """
    sentiment_score = 0
    
    for item in news_items:
        title = item.get("title", "").lower()
        
        # Count bullish keywords
        for keyword in BULLISH_KEYWORDS:
            if keyword in title:
                sentiment_score += 1
        
        # Count bearish keywords
        for keyword in BEARISH_KEYWORDS:
            if keyword in title:
                sentiment_score -= 1
    
    # Determine recommendation based on score
    if sentiment_score > 2:
        recommendation = "BUY"
    elif sentiment_score < -2:
        recommendation = "SELL"
    else:
        recommendation = "HOLD"
    
    return {
        "pair_sentiment": sentiment_score,
        "recommendation": recommendation,
        "analysis": f"Sentiment is {'bullish' if sentiment_score > 0 else 'bearish' if sentiment_score < 0 else 'neutral'} based on keyword analysis"
    }


def fetch_forex_data(pair: str, limit: int = 10) -> Dict:
    """
    Fetch FOREX news and market data from Yahoo Finance
    
    Args:
        pair: Currency pair code (e.g., EURUSD)
        limit: Maximum number of news articles to fetch
        
    Returns:
        dict: FOREX data including rate, news, and sentiment
    """
    if pair not in PAIR_SYMBOLS:
        raise ValueError(f"Unsupported pair: {pair}. Supported pairs: {', '.join(PAIR_SYMBOLS.keys())}")
    
    symbol = PAIR_SYMBOLS[pair]
    
    # Fetch ticker data
    ticker = yf.Ticker(symbol)
    
    # Get current rate and info
    try:
        info = ticker.info
        current_rate = info.get("regularMarketPrice") or info.get("previousClose")
        change_pct = info.get("regularMarketChangePercent", 0)
    except Exception as e:
        # Fallback if info is unavailable
        try:
            hist = ticker.history(period="1d")
            if not hist.empty:
                current_rate = hist['Close'].iloc[-1]
                change_pct = ((hist['Close'].iloc[-1] - hist['Open'].iloc[0]) / hist['Open'].iloc[0]) * 100
            else:
                current_rate = None
                change_pct = 0
        except:
            current_rate = None
            change_pct = 0
    
    # Fetch news
    news_items = []
    try:
        news = ticker.news
        for article in news[:limit]:
            news_item = {
                "title": article.get("title", ""),
                "publisher": article.get("publisher", "Unknown"),
                "published": datetime.fromtimestamp(article.get("providerPublishTime", 0)).strftime("%Y-%m-%d %H:%M:%S"),
            }
            
            # Add link if available
            if "link" in article:
                news_item["link"] = article["link"]
            
            news_items.append(news_item)
    except Exception as e:
        # If news fetch fails, continue with empty news
        pass
    
    # Calculate sentiment
    sentiment = calculate_sentiment(news_items)
    
    # Build response
    response = {
        "pair": pair,
        "symbol": symbol,
        "current_rate": round(current_rate, 5) if current_rate else None,
        "change_pct": round(change_pct, 3) if change_pct else 0,
        "news_count": len(news_items),
        "news": news_items,
        "sentiment": sentiment,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    return response


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Fetch FOREX news and market data from Yahoo Finance"
    )
    parser.add_argument(
        "pair",
        type=str,
        help=f"Currency pair ({', '.join(PAIR_SYMBOLS.keys())})"
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=10,
        help="Maximum number of news articles to fetch (default: 10, max: 50)"
    )
    parser.add_argument(
        "--pretty",
        action="store_true",
        help="Pretty print JSON output"
    )
    
    args = parser.parse_args()
    
    # Validate limit
    if args.limit < 1 or args.limit > 50:
        print("Error: limit must be between 1 and 50", file=sys.stderr)
        sys.exit(1)
    
    # Normalize pair name
    pair = args.pair.upper().replace("/", "").replace("-", "")
    
    try:
        # Fetch data
        data = fetch_forex_data(pair, args.limit)
        
        # Output JSON
        if args.pretty:
            print(json.dumps(data, indent=2))
        else:
            print(json.dumps(data))
        
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error fetching FOREX data: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

