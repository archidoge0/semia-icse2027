---
name: market-news-analyst
description: This skill should be used when analyzing recent market-moving news events and their impact on equity markets and commodities. Use this skill when the user requests analysis of major financial news from the past 10 days, wants to understand market reactions to monetary policy decisions (FOMC, ECB, BOJ), needs assessment of geopolitical events' impact on commodities, or requires comprehensive review of earnings announcements from mega-cap stocks. The skill automatically collects news using WebSearch/WebFetch tools and produces impact-ranked analysis reports. All analysis thinking and output are conducted in English.
---

# Market News Analyst

## Overview

This skill enables comprehensive analysis of market-moving news events from the past 10 days, focusing on their impact on US equity markets and commodities. The skill automatically collects news from trusted sources using WebSearch and WebFetch tools, evaluates market impact magnitude, analyzes actual market reactions, and produces structured English reports ranked by market impact significance.

## When to Use This Skill

Use this skill when:
- User requests analysis of recent major market news (past 10 days)
- User wants to understand market reactions to specific events (FOMC decisions, earnings, geopolitical)
- User needs comprehensive market news summary with impact assessment
- User asks about correlations between news events and commodity price movements
- User requests analysis of how central bank policy announcements affected markets

Example user requests:
- "Analyze the major market news from the past 10 days"
- "How did the latest FOMC decision impact the market?"
- "What were the most important market-moving events this week?"
- "Analyze recent geopolitical news and commodity price reactions"
- "Review mega-cap tech earnings and their market impact"

## Analysis Workflow

Follow this structured 6-step workflow when analyzing market news:

### Step 1: News Collection via WebSearch/WebFetch

**Objective:** Gather comprehensive news from the past 10 days covering major market-moving events.

**Search Strategy:**

Execute parallel WebSearch queries covering different news categories:

**Monetary Policy:**
- Search: "FOMC meeting past 10 days", "Federal Reserve interest rate", "ECB policy decision", "Bank of Japan"
- Target: Central bank decisions, forward guidance changes, inflation commentary

**Inflation/Economic Data:**
- Search: "CPI inflation report [current month]", "jobs report NFP", "GDP data", "PPI producer prices"
- Target: Major economic data releases and surprises

**Mega-Cap Earnings:**
- Search: "Apple earnings [current quarter]", "Microsoft earnings", "NVIDIA earnings", "Amazon earnings", "Tesla earnings", "Meta earnings", "Google earnings"
- Target: Results, guidance, market reactions for largest companies

**Geopolitical Events:**
- Search: "Middle East conflict oil prices", "Ukraine war", "US China tensions", "trade war tariffs"
- Target: Conflicts, sanctions, trade disputes affecting markets

**Commodity Markets:**
- Search: "oil prices news past week", "gold prices", "OPEC meeting", "natural gas prices", "copper prices"
- Target: Supply disruptions, demand shifts, price movements

**Corporate News:**
- Search: "major M&A announcement", "bank earnings", "tech sector news", "bankruptcy", "credit rating downgrade"
- Target: Large corporate events beyond mega-caps

**Recommended News Sources (Priority Order):**
1. Official sources: FederalReserve.gov, SEC.gov (EDGAR), Treasury.gov, BLS.gov
2. Tier 1 financial news: Bloomberg, Reuters, Wall Street Journal, Financial Times
3. Specialized: CNBC (real-time), MarketWatch (summaries), S&P Global Platts (commodities)

**Search Execution:**
- Use WebSearch for broad topic searches
- Use WebFetch for specific URLs from official sources or major news outlets
- Collect publication dates to ensure news is within 10-day window
- Capture: Event date, source, headline, key details, market context (pre-market, trading hours, after-hours)

**Filtering Criteria:**
- Focus on Tier 1 market-moving events (see references/market_event_patterns.md)
- Prioritize news with clear market impact (price moves, volume spikes)
- Exclude: Stock-specific small-cap news, minor product updates, routine filings

Think in English throughout collection process. Document each significant news item with:
- Date and time
- Event type (monetary policy, earnings, geopolitical, etc.)
- Source reliability tier
- Initial market reaction (if observable)

### Step 2: Load Knowledge Base References

**Objective:** Access domain expertise to inform impact assessment.

Load relevant reference files based on collected news types:

**Always Load:**
- `references/market_event_patterns.md` - Comprehensive patterns for all major event types
- `references/trusted_news_sources.md` - Source credibility assessment

**Conditionally Load (Based on News Collected):**

If **monetary policy news** found:
- Focus on: market_event_patterns.md → Central Bank Monetary Policy Events section
- Key frameworks: Interest rate hike/cut reactions, QE/QT impacts, hawkish/dovish tone

If **geopolitical events** found:
- Load: `references/geopolitical_commodity_correlations.md`
- Focus on: Energy Commodities, Precious Metals, regional frameworks matching event

If **mega-cap earnings** found:
- Load: `references/corporate_news_impact.md`
- Focus on: Specific company sections, sector contagion patterns

If **commodity news** found:
- Load: `references/geopolitical_commodity_correlations.md`
- Focus on: Specific commodity sections (Oil, Gold, Copper, etc.)

**Knowledge Integration:**
Compare collected news against historical patterns to:
- Predict expected market reactions
- Identify anomalies (market reacted differently than historical pattern)
- Assess whether reaction was typical magnitude or outsized
- Determine if contagion occurred as expected

### Step 3: Impact Magnitude Assessment

**Objective:** Rank each news event by market impact significance.

**Impact Assessment Framework:**

For each news item, evaluate across three dimensions:

**1. Asset Price Impact (Primary Factor):**

Measure actual or estimated price movements:

**Equity Markets:**
- Index-level: S&P 500, Nasdaq 100, Dow Jones
  - Severe: ±2%+ in day
  - Major: ±1-2%
  - Moderate: ±0.5-1%
  - Minor: ±0.2-0.5%
  - Negligible: <0.2%

- Sector-level: Specific sector ETFs
  - Severe: ±5%+
  - Major: ±3-5%
  - Moderate: ±1-3%
  - Minor: <1%

- Stock-specific: Individual mega-caps
  - Severe: ±10%+ (and index weight causes index move)
  - Major: ±5-10%
  - Moderate: ±2-5%

**Commodity Markets:**
- Oil (WTI/Brent):
  - Severe: ±5%+
  - Major: ±3-5%
  - Moderate: ±1-3%

- Gold:
  - Severe: ±3%+
  - Major: ±1.5-3%
  - Moderate: ±0.5-1.5%

- Base Metals (Copper, etc.):
  - Severe: ±4%+
  - Major: ±2-4%
  - Moderate: ±1-2%

**Bond Markets:**
- 10-Year Treasury Yield:
  - Severe: ±20bps+ in day
  - Major: ±10-20bps
  - Moderate: ±5-10bps

**Currency Markets:**
- USD Index (DXY):
  - Severe: ±1.5%+
  - Major: ±0.75-1.5%
  - Moderate: ±0.3-0.75%

**2. Breadth of Impact (Multiplier):**

Assess how many markets/sectors affected:

- **Systemic (3x multiplier):** Multiple asset classes, global markets
  - Examples: FOMC surprise, banking crisis, major war outbreak

- **Cross-Asset (2x multiplier):** Equities + commodities, or equities + bonds
  - Examples: Inflation surprise, geopolitical supply shock

- **Sector-Wide (1.5x multiplier):** Entire sector or related sectors
  - Examples: Tech earnings cluster, energy policy announcement

- **Stock-Specific (1x multiplier):** Single company (unless mega-cap with index impact)
  - Examples: Individual company earnings, M&A

**3. Forward-Looking Significance (Modifier):**

Consider future implications:

- **Regime Change (+50%):** Fundamental market structure shift
  - Examples: Fed pivot from hiking to cutting, major geopolitical realignment

- **Trend Confirmation (+25%):** Reinforces existing trajectory
  - Examples: Consecutive strong inflation prints, sustained earnings beats

- **Isolated Event (0%):** One-off with limited forward signal
  - Examples: Single data point within range, company-specific issue

- **Contrary Signal (-25%):** Contradicts prevailing narrative
  - Examples: Good news ignored by market, bad news rallied

**Impact Score Calculation:**

```
Impact Score = (Price Impact Score × Breadth Multiplier) + Forward-Looking Modifier

Price Impact Score:
- Severe: 10 points
- Major: 7 points
- Moderate: 4 points
- Minor: 2 points
- Negligible: 1 point
```

**Example Calculations:**

**FOMC 75bps Rate Hike (hawkish tone):**
- Price Impact: S&P 500 -2.5% (Severe = 10 points)
- Breadth: Systemic (equities, bonds, USD, commodities all moved) = 3x
- Forward: Trend confirmation (ongoing tightening) = +25%
- **Score: (10 × 3) × 1.25 = 37.5**

**NVIDIA Earnings Beat:**
- Price Impact: NVDA +15%, Nasdaq +1.5% (Severe = 10 points)
- Breadth: Sector-wide (semis, tech broadly) = 1.5x
- Forward: Trend confirmation (AI demand) = +25%
- **Score: (10 × 1.5) × 1.25 = 18.75**

**Geopolitical Flare-up (Middle East):**
- Price Impact: Oil +8%, S&P -1.2% (Severe = 10 points)
- Breadth: Cross-asset (oil, equities, gold) = 2x
- Forward: Isolated event (no escalation) = 0%
- **Score: (10 × 2) × 1.0 = 20**

**Single Stock Earnings (Non-Mega-Cap):**
- Price Impact: Stock +12%, no index impact (Major = 7 points)
- Breadth: Stock-specific = 1x
- Forward: Isolated = 0%
- **Score: (7 × 1) × 1.0 = 7**

**Ranking:**
After scoring all news items, rank from highest to lowest impact score. This determines report ordering.

### Step 4: Market Reaction Analysis

**Objective:** Analyze how markets actually responded to each event.

For each significant news item (Impact Score >5), conduct detailed reaction analysis:

**Immediate Reaction (Intraday):**
- Direction: Positive, negative, mixed
- Magnitude: Align with price impact categories
- Timing: Pre-market, during trading, after-hours
- Volatility: VIX movement, bid-ask spreads

**Multi-Asset Response:**

**Equities:**
- Index performance (S&P 500, Nasdaq, Dow, Russell 2000)
- Sector rotation (which sectors outperformed/underperformed)
- Individual stock moves (mega-caps, relevant companies)
- Growth vs Value, Large vs Small Cap divergences

**Fixed Income:**
- Treasury yields (2Y, 10Y, 30Y)
- Yield curve shape (steepening, flattening, inversion)
- Credit spreads (IG, HY)
- TIPS breakevens (inflation expectations)

**Commodities:**
- Energy: Oil (WTI, Brent), Natural Gas
- Precious Metals: Gold, Silver
- Base Metals: Copper, Aluminum (if relevant)
- Agricultural: Wheat, Corn, Soybeans (if relevant)

**Currencies:**
- USD Index (DXY)
- EUR/USD, USD/JPY, GBP/USD
- Emerging market currencies
- Safe havens (JPY, CHF)

**Derivatives:**
- VIX (volatility index)
- Options activity (put/call ratio, unusual volume)
- Futures positioning

**Pattern Comparison:**

Compare observed reaction against expected pattern from knowledge base:

- **Consistent:** Reaction matched historical pattern
  - Example: Fed hike → Tech stocks down, USD up (as expected)

- **Amplified:** Reaction exceeded typical pattern
  - Example: Inflation print +0.3% above consensus → Selloff 2x typical
  - Investigate: Positioning, sentiment, cumulative factors

- **Dampened:** Reaction less than historical pattern
  - Example: Geopolitical event → Oil barely moved
  - Investigate: Already priced in, other offsetting factors

- **Inverse:** Reaction opposite of historical pattern
  - Example: Good news ignored, bad news rallied
  - Investigate: "Good news is bad news" dynamics, Fed pivot hopes

**Anomaly Identification:**

Flag reactions that deviate significantly from patterns:
- Market shrugged off typically market-moving news
- Overreaction to typically minor news
- Contagion failed to spread as expected
- Safe havens didn't work (correlations broke)

**Sentiment Indicators:**

- Risk-On vs Risk-Off: Which regime dominated
- Positioning: Evidence of crowded trades unwinding
- Momentum: Follow-through in subsequent sessions or reversal

### Step 5: Correlation and Causation Assessment

**Objective:** Distinguish direct impacts from coincidental timing.

**Multi-Event Analysis:**

When multiple significant events occurred in the 10-day period, assess interactions:

**Reinforcing Events:**
- Same directional impact
- Example: Hawkish FOMC + hot CPI → Both bearish for equities, amplified move
- Combined impact often non-linear (greater than sum of parts)

**Offsetting Events:**
- Opposite directional impacts
- Example: Strong earnings (positive) + geopolitical tensions (negative) → Muted net reaction
- Identify which factor dominated

**Sequential Events:**
- One event set up reaction to next
- Example: First rate hike modest reaction, second rate hike severe (cumulative tightening concerns)
- Path dependence matters

**Coincidental Timing:**
- Events unrelated but occurred simultaneously
- Difficult to isolate individual impacts
- Note uncertainty in attribution

**Geopolitical-Commodity Correlations:**

For geopolitical events, specifically analyze commodity market reactions using geopolitical_commodity_correlations.md:

**Energy:**
- Map conflict/sanction to supply disruption risk
- Assess actual vs feared supply impact
- Duration: Temporary spike vs sustained elevation

**Precious Metals:**
- Safe-haven flows vs real rate drivers
- Gold response to risk-off events
- Central bank buying implications

**Industrial Metals:**
- Demand destruction from economic slowdown fears
- Supply chain disruptions
- China factor in copper, aluminum

**Agriculture:**
- Black Sea grain exports (Russia-Ukraine)
- Weather overlays
- Food security policy responses

**Transmission Mechanisms:**

Trace how news impacts flowed through markets:

**Direct Channel:**
- News → Immediate asset price reaction
- Example: OPEC cuts → Oil prices up immediately

**Indirect Channels:**
- News → Economic impact → Asset prices
- Example: Rate hike → Mortgage rates up → Housing slows → Homebuilder stocks down

**Sentiment Channel:**
- News → Risk appetite shift → Broad asset reallocation
- Example: Banking crisis → Flight to quality → Treasuries rally, stocks sell

**Feedback Loops:**
- Initial reaction creates secondary effects
- Example: Stock selloff → Margin calls → Forced selling → Deeper selloff

### Step 6: Report Generation

**Objective:** Create structured English Markdown report ranked by market impact.

**Report Structure:**

```markdown
# Market News Analysis Report - [Date Range]

## Executive Summary

[3-4 sentences covering:]
- Period analyzed (specific dates)
- Number of significant events identified
- Dominant market theme/regime (risk-on/risk-off, sector rotation)
- Top 1-2 highest-impact events

## Market Impact Rankings

[Table format, sorted by Impact Score descending]

| Rank | Event | Date | Impact Score | Asset Classes Affected | Market Reaction |
|------|-------|------|--------------|------------------------|-----------------|
| 1 | [Event] | [Date] | [Score] | [Equities, Commodities, etc.] | [Brief reaction] |
| 2 | ... | ... | ... | ... | ... |

---

## Detailed Event Analysis

[For each event in rank order, provide comprehensive analysis]

### [Rank]. [Event Name] (Impact Score: [X])

**Event Date:** [Date, Time]
**Event Type:** [Monetary Policy / Earnings / Geopolitical / Economic Data / Corporate]
**News Source:** [Source, with credibility tier]

#### Event Summary
[3-4 sentences describing what happened]
- Key details (e.g., rate decision, earnings beat/miss magnitude, conflict developments)
- Context (was this expected, surprise factor)
- Forward guidance or implications stated

#### Market Reaction

**Immediate (Day-of):**
- **Equities:** S&P 500 [+/-X%], Nasdaq [+/-X%], Sector rotation [details]
- **Bonds:** 10Y yield [change], credit spreads [movement]
- **Commodities:** Oil [+/-X%], Gold [+/-X%], Copper [+/-X%] (if relevant)
- **Currencies:** USD [+/-X%], [other relevant pairs]
- **Volatility:** VIX [level/change]

**Follow-Through (Subsequent Sessions):**
- [Direction: sustained, reversed, or consolidated]
- [Additional price action details if significant]

**Pattern Comparison:**
- **Expected Reaction:** [Based on historical patterns from knowledge base]
- **Actual vs Expected:** [Consistent / Amplified / Dampened / Inverse]
- **Explanation of Deviation:** [If applicable, why reaction differed]

#### Impact Assessment Detail

**Asset Price Impact:** [Severe/Major/Moderate/Minor] - [Justification]
**Breadth:** [Systemic/Cross-Asset/Sector/Stock-Specific] - [Affected markets]
**Forward Significance:** [Regime Change/Trend Confirmation/Isolated/Contrary] - [Rationale]

**Calculated Score:** ([Price Score] × [Breadth Multiplier]) × [Forward Modifier] = [Total]

#### Sector-Specific Impacts

[If relevant, detail which sectors/industries were most affected]
- [Sector 1]: [Impact and reason]
- [Sector 2]: [Impact and reason]
- [Example: Technology -3% (rate sensitivity), Energy +5% (oil price spillover)]

#### Geopolitical-Commodity Correlation Analysis

[Include this section only for geopolitical events]
- [Specific commodity affected]: [Price movement]
- [Supply/demand mechanism]: [Explanation]
- [Historical precedent]: [Comparison to similar past events]
- [Expected duration]: [Temporary shock vs sustained impact]

[Repeat detailed analysis for each ranked event]

---

## Thematic Synthesis

### Dominant Market Narrative
[Identify overarching theme across the 10-day period]
- [E.g., "Persistent inflation concerns dominated despite mixed economic data"]
- [E.g., "Tech sector strength drove markets higher despite geopolitical headwinds"]

### Interconnected Events
[Analyze how events related or compounded]
- [Event A] + [Event B] → [Combined impact analysis]
- [Sequential causation if applicable]

### Market Regime Assessment
**Risk Appetite:** [Risk-On / Risk-Off / Mixed]
**Evidence:**
- [Supporting indicators: sector performance, safe haven flows, credit spreads, VIX]

**Sector Rotation Trends:**
- [Growth vs Value]
- [Cyclicals vs Defensives]
- [Outperformers and underperformers]

### Anomalies and Surprises
[Highlight unexpected market reactions]
1. [Event]: Market reacted [unexpectedly] because [explanation]
2. [Continue for significant anomalies]

---

## Commodity Market Deep Dive

[Dedicated section for commodity movements]

### Energy
- **Crude Oil (WTI/Brent):** [Price level, % change over period, key drivers]
- **Natural Gas:** [If significant movement]
- **Key Events:** [Specific news impacting energy: OPEC, geopolitics, inventory data]

### Precious Metals
- **Gold:** [Price level, % change, safe-haven flows vs real rate dynamics]
- **Silver:** [If significant divergence from gold]
- **Drivers:** [Geopolitical risk premium, inflation hedging, USD strength]

### Base Metals
- **Copper:** [As economic barometer - demand signals]
- **Aluminum, Nickel:** [If relevant supply/demand news]
- **China Factor:** [Impact of Chinese economic data/policy]

### Agricultural (If Relevant)
- **Grains:** [Wheat, Corn, Soybeans - weather, Ukraine conflict impacts]

[For each commodity, reference geopolitical events from main analysis and draw correlations]

---

## Forward-Looking Implications

### Market Positioning Insights
[What the news suggests for current market positioning]
- [Trend continuation or reversal signals]
- [Overvaluation or undervaluation indications]
- [Sentiment extremes (complacency or panic)]

### Upcoming Catalysts
[Events on horizon that may be set up by recent news]
- [Next FOMC meeting expectations post-recent decision]
- [Upcoming earnings seasons based on guidance]
- [Geopolitical developments to monitor]

### Risk Scenarios
[Based on recent news, identify key risks]
1. **[Risk Name]:** [Description, probability, potential impact]
2. **[Risk Name]:** [Description, probability, potential impact]
3. [Continue for 3-5 key risks]

---

## Data Sources and Methodology

### News Sources Consulted
[List primary sources used, organized by tier]
- **Official Sources:** [e.g., FederalReserve.gov, SEC.gov]
- **Tier 1 Financial News:** [e.g., Bloomberg, Reuters, WSJ]
- **Specialized:** [e.g., S&P Global Platts for commodities]

### Analysis Period
- **Start Date:** [Specific date]
- **End Date:** [Specific date]
- **Total Days:** 10

### Market Data
- Equity indices: [Data sources]
- Commodity prices: [Data sources]
- Economic data: [Government sources]

### Knowledge Base References
- `market_event_patterns.md` - Historical reaction patterns
- `geopolitical_commodity_correlations.md` - Geopolitical-commodity frameworks
- `corporate_news_impact.md` - Mega-cap impact analysis
- `trusted_news_sources.md` - Source credibility assessment

---

*Analysis Date: [Date report generated]*
*Language: English*
*Analysis Thinking: English*

```

**File Naming Convention:**
`market_news_analysis_[START_DATE]_to_[END_DATE].md`

Example: `market_news_analysis_2024-10-25_to_2024-11-03.md`

**Report Quality Standards:**
- Objective, fact-based analysis (no speculation beyond probability-weighted scenarios)
- Quantify price movements with specific percentages
- Cite sources for major claims
- Distinguish between correlation and causation
- Acknowledge uncertainty when attributing market moves to specific news
- Use proper financial terminology
- Maintain consistent English throughout

## Key Analysis Principles

When conducting market news analysis:

1. **Impact Over Noise:** Focus on truly market-moving news, filter out minor events
2. **Multi-Asset Perspective:** Analyze across equities, bonds, commodities, currencies to understand full impact
3. **Pattern Recognition:** Compare against historical precedents while noting unique aspects
4. **Causation Discipline:** Be rigorous about attributing market moves to specific news vs coincidental timing
5. **Forward-Looking:** Emphasize implications for future market behavior, not just backward-looking description
6. **Objectivity:** Separate market reaction (what happened) from personal market view (what should happen)
7. **Quantification:** Use specific numbers (%, bps) rather than vague terms ("significant," "large")
8. **Source Credibility:** Weight official sources and Tier 1 news over rumors and unverified reports
9. **Breadth Analysis:** Individual stock moves only significant if mega-cap or systemic signal
10. **English Consistency:** All thinking, analysis, and output in English for consistency

## Common Pitfalls to Avoid

**Over-Attribution:**
- Not every market move is news-driven (technicals, flows, month-end rebalancing exist)
- Acknowledge when attribution is uncertain

**Recency Bias:**
- Latest news isn't always most important
- Rank by actual impact, not chronological order

**Hindsight Bias:**
- Distinguish "obvious in retrospect" from "surprising at the time"
- Note consensus expectations vs actual outcomes

**Single-Factor Analysis:**
- Markets respond to multiple factors simultaneously
- Acknowledge interaction effects

**Ignoring Magnitude:**
- A "hot" CPI that's 0.1% above consensus is different from 0.5% above
- Quantify surprise factor

## Resources

### references/

**market_event_patterns.md** - Comprehensive knowledge base covering:
- Central bank monetary policy events (FOMC, ECB, BOJ, PBOC)
- Inflation data releases (CPI, PPI, PCE)
- Employment data (NFP, unemployment, wages)
- GDP reports
- Geopolitical events (conflicts, trade wars, sanctions)
- Corporate earnings (mega-cap technology, banks, energy)
- Credit events and rating changes
- Commodity-specific events (OPEC, weather, supply disruptions)
- Recession indicators
- Historical case studies (2008 crisis, COVID-19, 2022 inflation)
- Pattern recognition framework and sentiment analysis

**geopolitical_commodity_correlations.md** - Detailed correlations covering:
- Energy commodities (crude oil, natural gas, coal) and geopolitical conflicts
- Precious metals (gold, silver, platinum, palladium) safe-haven dynamics
- Base metals (copper, aluminum, nickel, zinc) and economic/political risks
- Agricultural commodities (wheat, corn, soybeans) and weather/policy
- Rare earth elements and critical minerals (China dominance, supply security)
- Regional geopolitical frameworks (Middle East, Russia-Europe, Asia-Pacific, Latin America)
- Correlation summary tables
- Time horizon considerations

**corporate_news_impact.md** - Mega-cap analysis framework:
- "Magnificent 7" technology stocks (NVIDIA, Apple, Microsoft, Amazon, Meta, Google, Tesla)
- Financial sector mega-caps (JPMorgan, Bank of America, etc.)
- Healthcare mega-caps (UnitedHealth, Pfizer, J&J, Merck)
- Energy mega-caps (Exxon Mobil, Chevron)
- Consumer staples mega-caps (P&G, Coca-Cola, PepsiCo)
- Industrial mega-caps (Boeing, Caterpillar)
- Earnings impact frameworks, product launches, M&A, regulatory issues
- Sector contagion patterns
- Impact magnitude framework

**trusted_news_sources.md** - Source credibility guide:
- Tier 1 primary sources (central banks, government agencies, SEC)
- Tier 2 major financial news (Bloomberg, Reuters, WSJ, FT, CNBC)
- Tier 3 specialized sources (energy, tech, emerging markets, China-specific, crypto)
- Tier 4 analysis and research (independent research, central bank publications, think tanks)
- Search and aggregation tools
- Source quality assessment criteria
- Speed vs accuracy trade-offs
- Recommended search strategies for 10-day analysis
- Source credibility framework
- Red flag sources to avoid

## Important Notes

- All analysis thinking must be conducted in English
- All output Markdown files must be in English
- Use WebSearch and WebFetch tools to collect news automatically
- Focus on trusted news sources as defined in references
- Rank events by impact score (price impact × breadth × forward significance)
- Target analysis period: Past 10 days from current date
- Emphasize US equity markets and commodities as primary analysis subjects
- FOMC and other central bank policy decisions receive highest priority analysis
- Distinguish between correlation and causation rigorously
- Quantify all market reactions with specific percentages
- Load appropriate reference files based on news types collected
- Generate comprehensive reports ranked by market impact (highest impact first)

## [Additional Markdown]

### references/corporate_news_impact.md

# Corporate News Impact Analysis Framework

## Mega-Cap Technology Stocks

### Market Cap Significance

**"Magnificent 7" Era (2023-2024):**
- Apple, Microsoft, NVIDIA, Amazon, Google, Meta, Tesla
- Combined: ~25-30% of S&P 500 market cap
- Index-level impact from individual company moves

**Historical Context:**
- 2000s: Microsoft, Cisco, Intel, Oracle
- 2010s: FAANG (Facebook, Apple, Amazon, Netflix, Google)
- Concentration risk at historic highs

### Earnings Impact Framework

**NVIDIA (Market Leader, AI Infrastructure):**

**Positive Scenarios:**
- Beat + raise guidance: +10-15% stock, Nasdaq +1-2%, semiconductor sector +3-5%
- AI chip demand exceeding expectations: Broad tech rally
- New product launches (Blackwell, etc.): Sector enthusiasm

**Negative Scenarios:**
- Miss earnings: -10-20% stock, Nasdaq -1-2%, AMD/chip stocks -5-8%
- Guidance cut: Severe (questions AI demand sustainability)
- Supply constraints mentioned: Concerns about cycle peak

**Broader Market Implications:**
- NVIDIA results as AI investment proxy
- Cloud/data center spending indicator
- Risk appetite barometer

**Example:**
- May 2024 earnings: Beat + strong guide → Stock +9%, pulled Nasdaq up significantly

**Apple (Largest Market Cap, Consumer Bellwether):**

**Positive Scenarios:**
- iPhone sales beat: +5-8% stock, Consumer Discretionary rally
- Services growth acceleration: Margin expansion narrative
- China demand resilience: EM concerns alleviated

**Negative Scenarios:**
- iPhone unit decline: -5-10% stock, supply chain (AAPL suppliers) -8-15%
- China weakness: Broader EM demand concerns
- Services slowdown: Margin pressure fears

**Broader Market Implications:**
- Consumer health indicator
- China economy proxy
- Index weight means S&P 500 moves with AAPL

**Microsoft (Cloud, AI, Software):**

**Positive Scenarios:**
- Azure growth acceleration: +6-10% stock, cloud sector rally
- AI monetization evidence: Broad tech enthusiasm
- Margin expansion: Quality growth narrative

**Negative Scenarios:**
- Azure deceleration: -7-12% stock, GOOGL/AMZN cloud concerns
- AI investment costs without revenue: Profitability concerns
- Enterprise spending weakness: B2B recession fears

**Broader Market Implications:**
- Enterprise IT spending health
- Cloud growth trajectory
- AI investment ROI evidence

**Amazon (E-commerce, Cloud, Logistics):**

**Positive Scenarios:**
- AWS reacceleration: +8-12% stock, validates cloud growth
- E-commerce margin expansion: Efficiency narrative
- Advertising growth: High-margin revenue stream

**Negative Scenarios:**
- AWS slowdown: -8-15% stock, enterprise spending concerns
- E-commerce margin compression: Consumer weakness + competition
- Capex surge without ROIC: Capital allocation concerns

**Broader Market Implications:**
- Consumer discretionary spending
- Cloud infrastructure demand
- Logistics/fulfillment efficiency trends

**Meta (Digital Advertising, AI, Metaverse):**

**Positive Scenarios:**
- Ad revenue beat: +10-15% stock, digital ad market health (GOOGL, SNAP benefit)
- User growth/engagement: Platform strength
- AI-driven ad targeting: Margin expansion

**Negative Scenarios:**
- Ad revenue miss: -12-20% stock, digital ad recession fears (GOOGL, SNAP sell-off)
- Reality Labs losses exceeding: Metaverse skepticism
- Regulatory headwinds: Antitrust, privacy concerns

**Broader Market Implications:**
- Digital advertising market health
- Consumer engagement trends
- Big Tech regulation trajectory

**Tesla (EVs, Energy, AI/Autonomy):**

**Positive Scenarios:**
- Delivery beat: +8-15% stock, EV demand strength (rivian, lucid benefit)
- Margin expansion: Pricing power narrative
- FSD/autonomy progress: Massive TAM expansion story

**Negative Scenarios:**
- Delivery miss: -10-20% stock, EV demand concerns (all EV stocks sell)
- Price cuts needed: Margin compression, competition intensifying
- Production issues: Execution concerns

**Broader Market Implications:**
- EV adoption trajectory
- China auto market health
- Autonomy/AI hardware theme

### Product Launch Impact

**iPhone Launch (Annual, September):**
- Pre-orders strong: AAPL +3-5%, suppliers rally
- Weak demand: AAPL -5-8%, supply chain sells
- Ripple effect: Asian tech suppliers (Taiwan, Korea, Japan)

**AI Model Releases (OpenAI, Google, Anthropic):**
- GPT-4, Gemini, Claude releases
- Competitive dynamics: MSFT, GOOGL, META positioning
- Infrastructure demand: NVDA, cloud providers benefit

**New Hardware (VR, AR, Wearables):**
- Meta Quest, Apple Vision Pro
- Adoption rates critical
- Ecosystem development

### M&A Announcements

**Mega-Cap Acquisitions:**

**Positive for Acquirer:**
- Strategic fit clear
- Reasonable valuation
- Synergy potential
- Example: MSFT-LinkedIn (2016): Initially -3%, long-term positive

**Negative for Acquirer:**
- Overpayment perception
- Integration risks
- Regulatory concerns
- Example: MSFT-Activision: Regulatory uncertainty weighed

**Sector Consolidation:**
- Horizontal mergers: Competitive concerns
- Vertical integration: Supply chain control
- Regulatory scrutiny high for mega-caps

### Regulatory/Legal Issues

**Antitrust Actions:**
- DOJ/FTC investigations: Stock -5-10%, sector concerns
- EU fines: Direct financial impact moderate, precedent concerns
- Breakup threats: Severe (20-30% declines possible)

**Examples:**
- Google antitrust (2020-2024): Search monopoly concerns
- Meta FTC lawsuit: Instagram/WhatsApp acquisition challenges
- Apple App Store: Epic Games lawsuit, DMA compliance

**Privacy Regulations:**
- GDPR, CCPA impacts
- App tracking transparency (Apple): META -20%+ (2022)
- Cookie deprecation: Digital ad ecosystem shifts

**Content Moderation:**
- Section 230 debates
- Government pressure (US, EU, China)
- Advertiser boycotts

## Financial Sector Mega-Caps

### JPMorgan Chase (Largest US Bank)

**Earnings Impact:**

**Positive:**
- NIM expansion: +4-6% stock, bank sector +2-3%
- Credit quality stable: No recession fears
- Trading revenue beat: Market volatility benefited

**Negative:**
- NIM compression: -5-8% stock, rate cut expectations increase
- Provision builds: Recession indicator, financials -3-5%
- Investment banking weakness: M&A market dead

**CEO Commentary (Jamie Dimon):**
- Market watches closely for economic outlook
- Regulatory environment commentary
- Geopolitical risk assessment

**Broader Implications:**
- Economic health leading indicator
- Credit cycle positioning
- Net interest income trajectory for all banks

### Bank of America, Wells Fargo, Citigroup

**Similar Dynamics to JPM:**
- NIM sensitivity
- Credit quality
- Regulatory issues (especially WFC)

**Regional Bank Contagion:**
- March 2023: SVB, Signature, First Republic failures
- Mega-cap banks benefited (flight to quality)
- But systemic concerns weighed on all financials initially

## Healthcare Mega-Caps

### UnitedHealth Group, CVS Health

**Policy Sensitivity:**
- Medicare Advantage rate changes
- Drug pricing legislation (IRA impacts)
- Medicaid expansion/contraction

**Operational Metrics:**
- Medical loss ratio (MLR)
- Membership growth
- PBM (Pharmacy Benefit Manager) profitability

**Broader Implications:**
- Healthcare cost trends
- Regulatory environment for sector
- M&A possibilities (vertical integration)

### Pharmaceutical Giants (Pfizer, J&J, Merck)

**Drug Pipeline:**
- Phase 3 trial results: Stock ±10-20%
- FDA approvals: Positive 5-15%
- Patent cliffs: Negative 10-20% (generic competition)

**COVID-19 Era:**
- Vaccine/treatment sales: Massive (Pfizer, Moderna)
- Post-pandemic normalization: Revenue concerns

**M&A Activity:**
- Pipeline acquisition common
- Biotech targets
- Oncology, rare disease focus

## Energy Mega-Caps

### Exxon Mobil, Chevron

**Oil Price Correlation:**
- High beta to crude oil prices
- Production volumes
- Refining margins

**Capital Allocation:**
- Shareholder returns (buybacks, dividends): Positive
- Drilling capex: Mixed (growth vs discipline)
- M&A (Exxon-Pioneer, Chevron-Hess): Scale benefits

**Energy Transition:**
- Renewable investments: Modest impact
- Carbon capture: Future potential
- Natural gas positioning

**Geopolitical Exposure:**
- International operations (Middle East, Africa)
- Sanctions compliance
- OPEC+ policy interactions

## Consumer Staples Mega-Caps

### Procter & Gamble, Coca-Cola, PepsiCo

**Pricing Power:**
- Pass-through inflation: Margin protection
- Volume declines from price increases: Demand concerns
- Private label competition

**Emerging Markets:**
- China exposure (P&G): Economic growth sensitivity
- Currency headwinds/tailwinds

**Operational Efficiency:**
- Cost-cutting programs
- Supply chain optimization

**Defensive Nature:**
- Outperform in recession fears
- Underperform in growth acceleration

## Industrial Mega-Caps

### Boeing (Aerospace, Defense)

**Commercial Aviation:**
- Aircraft deliveries: Supply chain challenges (2020-2024)
- 737 MAX issues: Safety, regulatory, reputational
- Order book: Airline industry health

**Defense:**
- Government contracts
- Geopolitical tensions supportive

**Broader Implications:**
- Air travel demand
- Supply chain health (Spirit AeroSystems, etc.)
- China relations (COMAC competition)

### Caterpillar (Construction, Mining Equipment)

**Economic Indicator:**
- "Canary in coal mine" for industrial economy
- Dealer inventories critical metric
- Order backlog

**End Market Exposure:**
- Construction: Housing, infrastructure
- Mining: Commodity prices
- Energy: Oil/gas capex

**China Sensitivity:**
- Major market for construction equipment
- Trade relations impact

## Sector Contagion Patterns

### Technology Sector

**Supply Chain:**
- AAPL warning → Suppliers (AAPL, Foxconn, TSMC) sell-off
- Semiconductor demand → NVDA, AMD, INTC, ASML correlated

**Cloud Spending:**
- MSFT Azure, AMZN AWS, GOOGL Cloud trends
- Enterprise software (CRM, NOW, ADBE) follow

**Digital Advertising:**
- META, GOOGL ad revenue
- SNAP, PINS, TTD correlate

### Financial Sector

**Credit Quality:**
- One bank's provision build → Sector concern
- Regional bank stress → Flight to quality (mega-caps benefit)

**Net Interest Margin:**
- Rate environment impacts all banks similarly
- Yield curve shape critical

### Energy Sector

**Oil Price Pass-Through:**
- Integrated (XOM, CVX) benefit from upstream
- Refiners (MPC, VLO) benefit from downstream
- Service providers (SLB, HAL) lag upstream capex

### Healthcare Sector

**Regulatory:**
- Drug pricing legislation → All pharma/biotech
- Medicare policy → Insurers, providers

**Clinical Trials:**
- Platform technologies (mRNA, gene therapy)
- Failure cascades to similar approaches

## Impact Magnitude Framework

### Stock-Specific Impact

**Minor (±2-5%):**
- In-line earnings
- Expected product updates
- Management changes (non-CEO)

**Moderate (±5-10%):**
- Earnings beat/miss
- Guidance adjustments
- M&A rumors

**Major (±10-20%):**
- Significant earnings surprise
- Large M&A announcements
- Regulatory actions
- Product failures/major launches

**Severe (±20%+):**
- Accounting scandals
- Bankruptcy risk
- Existential regulatory threats
- Major competitive disruption

### Sector Impact

**Minor (±0.5-1%):**
- Single company issues (unless mega-cap)
- Narrow product developments

**Moderate (±1-3%):**
- Mega-cap earnings
- Regulatory proposals
- Commodity price moves

**Major (±3-5%+):**
- Systemic issues (banking crisis)
- Major policy shifts
- Supply shocks

### Index Impact

**S&P 500 Impact Estimation:**
- Top 10 stocks: ~35% of index
- 1% move in mega-cap ≈ 0.03-0.05% index move
- Concurrent mega-cap moves: Amplified

**Nasdaq Impact:**
- Tech concentration even higher (~50% in top 10)
- AAPL, MSFT, NVDA, AMZN, META, GOOGL dominate
- Single stock can move index 0.1-0.2%

## News Analysis Checklist

When analyzing corporate news, assess:

1. **Company Size/Index Weight** - Mega-cap vs small-cap impact
2. **Surprise Factor** - Beat/miss magnitude vs expectations
3. **Guidance** - Forward-looking more important than backward
4. **Sector Positioning** - Leader or follower
5. **Contagion Risk** - Isolated or systemic
6. **Timing** - Earnings season cluster vs standalone
7. **Macro Implications** - Economy-wide signal or company-specific
8. **Competitive Dynamics** - Zero-sum or rising tide
9. **Regulatory Overlay** - Policy risks amplifying
10. **Sentiment Context** - Bull market vs bear market reaction asymmetry

### references/geopolitical_commodity_correlations.md

# Geopolitical Events and Commodity Correlations

## Energy Commodities

### Crude Oil (WTI / Brent)

**Middle East Conflicts:**

**Supply Disruption Risk:**
- Strait of Hormuz tensions: ~20% of global oil supply passes through
  - Iran tensions: Oil +5-15% immediately
  - Historical: 2019 Saudi Aramco attacks: Oil +15% in single day
- Saudi Arabia/UAE production: ~15% of global supply
  - Instability: Oil rallies sharply
- Iraq/Libya disruptions: Regional conflicts impact production
  - Libya civil war: Removed 1M+ barrels/day periodically

**Israel-Palestine Conflicts:**
- Direct impact minimal (neither major producer)
- Indirect via regional escalation concerns
- Safe-haven bid for oil typically +2-5%

**Iranian Tensions:**
- Nuclear program concerns
- Sanctions/sanctions relief
  - Sanctions: Removes ~1-2M barrels/day, oil +10-20%
  - Sanctions relief: Adds supply, oil -10-15%
- Proxy conflicts (Yemen, Syria, Lebanon)

**Russia-Ukraine Conflict:**

**Natural Gas:**
- European dependence on Russian gas (~40% pre-conflict)
- Nord Stream disruptions: Natural gas prices +300-400% (2022)
- Coal as alternative: Thermal coal rallied strongly
- LNG exports from US/Qatar beneficiaries

**Crude Oil:**
- Russia ~10% of global supply
- Sanctions impact: Removed ~1M barrels/day from market
- Oil price: +40% in initial months (2022)
- Urals discount to Brent widened to $30-40/barrel

**Petroleum Products:**
- Diesel shortages in Europe (Russia major supplier)
- Gasoline prices globally impacted

**US-China Tensions:**

**Energy Demand Implications:**
- Trade war: Chinese growth slowdown concerns, oil -5-10%
- Taiwan tensions: Regional instability premium, oil +3-7%
- Technology restrictions: Minimal direct impact on oil

**US-Iran Relations:**
- Sanctions enforcement cycles
- Oil supply ~1-2M barrels/day swing factor
- Price impact: ±10-15% depending on direction

**Venezuela Political Crisis:**
- Production collapsed from ~3M to ~0.7M barrels/day
- Sanctions impact
- Regime change prospects: Oil price sensitive to potential supply return

### Natural Gas

**European Energy Crisis (Russia-Ukraine):**
- As detailed above, massive impact
- Coal-to-gas switching reversed
- Renewables acceleration

**US Production Growth:**
- Shale revolution reduced geopolitical sensitivity
- LNG export capacity growth
- Winter weather events still create volatility

**Asian LNG Markets:**
- Japan/South Korea/China major importers
- Competition for LNG cargoes during crises
- Price spikes in supply disruptions

### Coal

**Russia-Ukraine Conflict:**
- Russian coal sanctions
- European utilities switching gas-to-coal
- Thermal coal prices +200% (2022)

**China-Australia Trade Tensions:**
- Informal coal import ban (2020-2021)
- China shifted to Indonesian/Russian coal
- Australian coal exporters found alternative buyers
- Metallurgical coal (steel-making) less impacted

**Climate Policy:**
- Long-term decline narrative
- Short-term supply tightness from underinvestment

## Precious Metals

### Gold

**Geopolitical Risk Premium:**

**General Pattern:**
- Conflicts/crises: Gold +2-10% immediate rally
- Safe-haven flows dominate
- Negative real rates amplify gains

**Specific Events:**

**Russia-Ukraine Conflict:**
- Gold rallied from $1,800 to $2,070 (March 2022)
- Central bank buying increased (dedollarization theme)
- Physical demand surge

**Middle East Escalations:**
- Historical: Iraq War (2003): Gold +7%
- Syria conflicts: Moderate impact (+2-4%)
- Recent Israel-Gaza: Gold +5-8%

**US-China Tensions:**
- Gradual safe-haven bid
- Central bank reserve diversification (China buying gold)
- Currency war implications

**Banking Crises:**
- 2008: Gold rallied during acute stress
- 2023 regional bank failures: Gold +10% in weeks
- Trust in fiat currency undermined

**Currency Debasement Concerns:**
- Massive fiscal deficits
- QE programs
- Inflation hedging demand

**Interest Rate Interaction:**
- Geopolitical premium can override rate headwinds
- Real rates still primary driver long-term
- Risk-off overrides opportunity cost considerations short-term

### Silver

**Industrial Demand Component:**
- 50% industrial use (solar, electronics, EVs)
- Economic slowdown from geopolitics: Negative
- Green energy push: Positive

**Gold Correlation:**
- Trades with gold during risk-off (0.7-0.8 correlation)
- Amplified moves (higher beta to gold)

**Russia-Ukraine Example:**
- Industrial recession fears limited silver gains vs gold
- Gold/Silver ratio widened (gold outperformed)

### Platinum/Palladium

**Russian Supply Dominance:**
- Russia ~40% of palladium supply
- ~10% of platinum supply
- Sanctions concerns: Prices spiked 2022

**Automotive Demand:**
- Catalytic converters
- EV transition threat long-term
- Recession fears negative

**South African Supply Risks:**
- Political instability
- Power shortages (load-shedding)
- Mining strikes frequent

## Base Metals

### Copper

**"Dr. Copper" - Economic Barometer:**

**China Demand (50% of global):**
- China-US trade war: Copper -20% (2018-2019)
- China stimulus: Copper rallies sharply
- Property sector troubles: Negative (major copper consumer)
- Infrastructure spending: Positive

**Chilean Supply (25% of global):**
- Political instability (2019 protests): Copper +5%
- Mining strikes: Immediate price spikes
- Environmental restrictions: Long-term supply concerns
- Water scarcity issues

**Peruvian Supply (10% of global):**
- Political instability frequent
- Community protests at mines
- Supply disruptions: Price supportive

**Zambia/DRC (African Copper Belt):**
- Political risk elevated
- Infrastructure challenges
- Chinese investment dominance

**Energy Transition Demand:**
- EVs use 4x copper vs ICE vehicles
- Grid infrastructure buildout
- Long-term bullish narrative

**Geopolitical Implications:**
- US-China tech war: Copper demand impact (semiconductors, data centers)
- Green energy policies: Demand support
- Recession fears: Demand destruction

### Aluminum

**China Production Dominance (60%):**
- Energy-intensive production
- Power shortages: Production curtailments, price spikes
- Environmental regulations: Supply constraints

**Russia Supply (~6%):**
- Sanctions concerns (Ukraine war)
- Aluminum rallied 2022
- European smelters curtailed (high energy costs)

**Guinea Bauxite (Major Supplier):**
- Political instability (2021 coup)
- Supply concerns for aluminum feedstock

**Applications:**
- Aerospace (geopolitical tensions affect demand)
- Automotive (EVs increasing content)
- Construction (economic growth sensitive)

### Nickel

**Indonesia Supply Dominance (Growing):**
- Ore export ban (2020): Reshuffled global supply chains
- Chinese investment in Indonesian processing
- Environmental concerns

**Russia Supply (~10%):**
- Sanctions risk (Ukraine war)
- Nickel short squeeze (LME chaos, March 2022): +250% in days
- Tsingshan vs LME positions

**Philippines Supply:**
- Environmental regulations
- Mining permit uncertainties
- Typhoon disruptions

**EV Battery Demand:**
- Nickel-rich cathodes (NMC, NCA)
- Competition with iron-phosphate (LFP) batteries
- Indonesia-China battery supply chain

### Zinc

**China Production/Consumption (~40%):**
- Galvanizing steel (construction, auto)
- Smelter margins squeeze when energy costs high
- Production cuts when unprofitable

**Peru/Australia Supply:**
- Mining disruptions
- Concentrate availability

**Russia Supply (~5%):**
- Sanctions impact moderate

## Agricultural Commodities

### Wheat

**Russia-Ukraine (30% of Global Exports):**
- Black Sea export disruptions
- Ukraine ports blockaded (2022): Wheat +50%
- Russia export restrictions/export tax adjustments
- Grain deal negotiations critical

**Weather Events:**
- Droughts in major producers (US Plains, Australia, Argentina)
- Floods in harvest seasons
- Climate change increasing volatility

**India Export Bans:**
- Domestic food security priorities
- Heat waves trigger export restrictions
- Sudden policy changes create price spikes

**North Africa/Middle East Importers:**
- Political instability when bread prices spike
- Arab Spring correlation with wheat prices
- Food security national security issue

### Corn

**US Production Dominance (35% of Global):**
- Weather in Midwest (drought/floods)
- USDA crop reports market-moving

**Brazil/Argentina (Major Exporters):**
- Weather patterns (La Niña impacts)
- Currency fluctuations affect export competitiveness
- Infrastructure challenges (Brazil transport)

**China Demand:**
- Livestock feed demand
- Trade deal purchase commitments
- ASF (African Swine Fever) impacts herd sizes

**Ukraine Supply Disruptions:**
- Corn exports halted during war
- Black Sea logistics

**Ethanol Demand:**
- US biofuel mandates
- Energy prices correlation

### Soybeans

**Brazil-China Trade:**
- China imports 60% of global soybeans
- US-China trade war: Brazil beneficiary
- Brazil overtook US as top exporter

**Argentina Processing:**
- Crushing industry
- Export taxes policy changes

**Weather Risks:**
- Brazil (drought in key states)
- Argentina (La Niña flooding/drought cycles)
- US Midwest (flash droughts)

**China Demand Drivers:**
- Livestock feed (pig herd cycles)
- African Swine Fever devastation (2019): Demand collapsed
- Herd rebuilding: Demand recovery

**Geopolitical Leverage:**
- US-China trade tool
- Brazil-China relationship benefits

## Rare Earth Elements / Critical Minerals

### Rare Earths

**China Dominance (60% Production, 90% Processing):**
- Export restrictions as geopolitical tool
- US-China tensions: Supply security concerns
- Price manipulation capability

**Applications:**
- Defense systems (missiles, jets)
- EVs (motors)
- Wind turbines
- Electronics

**Alternative Supply Development:**
- US (Mountain Pass mine)
- Australia (Lynas)
- Processing capacity bottleneck

**Historical Example:**
- 2010 China-Japan dispute: China restricted exports, prices surged

### Lithium

**EV Battery Critical Component:**

**Australia/Chile Supply (~75%):**
- Australia: Spodumene (hard rock)
- Chile: Brine deposits (Atacama)
- Political risks moderate

**China Processing Dominance (~60%):**
- Refining bottleneck
- US/Europe scrambling to build capacity

**Argentina "Lithium Triangle":**
- Chile-Argentina-Bolivia
- Nationalization risks
- Water usage controversies

**Price Volatility:**
- 2022: +400% on EV demand surge
- 2023: -70% on overcapacity concerns
- Geopolitical diversification premium

### Cobalt

**DRC Production (70% of Global):**
- Political instability
- Child labor controversies
- Chinese control of mines

**Battery Chemistry Shift:**
- Reducing cobalt content (ethical concerns, cost)
- Cobalt-free batteries development

**Sanctions/Ethical Sourcing:**
- Supply chain scrutiny
- Price premium for certified ethical cobalt

## Regional Geopolitical Frameworks

### Middle East

**Oil Price Transmission:**
- Conflicts → Oil ↑ → Inflation ↑ → Rate hikes → Equities ↓
- Energy stocks benefit
- Emerging markets pressured (oil importers)

**Safe Haven Flows:**
- Gold, USD, JPY, CHF rally
- Equities decline (especially European, EM)

**Shipping Disruptions:**
- Suez Canal (10% of global trade)
- Strait of Hormuz (oil)
- Red Sea shipping costs

### Russia-Europe Energy

**Natural Gas Dependency:**
- Europe vulnerable
- Russia leverage
- Coal, LNG, nuclear substitutes

**Sanctions Effectiveness:**
- Energy payments carve-outs complicated
- Oil price caps
- Gray market/smuggling

### Asia-Pacific

**Taiwan Strait Tensions:**
- Semiconductor supply chain choke point
- Shipping disruptions (South China Sea)
- Technology stocks highly sensitive
- Safe-haven flows massive if conflict

**South China Sea:**
- Shipping lanes (1/3 of global trade)
- Energy deposits disputes

### Latin America

**Commodity Exporters:**
- Political shifts affect mining/energy policy
- Nationalization risks
- Currency volatility amplifies commodity moves

**Examples:**
- Peru mining conflicts
- Chile constitutional changes (mining tax debates)
- Brazil Amazon policies (agricultural land)
- Argentina capital controls, export taxes

## Correlation Summary Table

| Geopolitical Event Type | Oil | Gold | Copper | Wheat | USD | Equities |
|------------------------|-----|------|--------|-------|-----|----------|
| Middle East War | ↑↑ | ↑↑ | ↓ | ↑ | ↑ | ↓↓ |
| Russia-Ukraine | ↑↑ | ↑↑ | ↓ | ↑↑ | ↑ | ↓↓ |
| US-China Trade War | ↓ | ↑ | ↓↓ | ↔ | ↑ | ↓ |
| Taiwan Conflict | ↑ | ↑↑ | ↓↓ | ↑ | ↑↑ | ↓↓↓ |
| Emerging Market Crisis | ↓ | ↑ | ↓↓ | ↔ | ↑↑ | ↓↓ |
| Banking Crisis | ↓↓ | ↑↑ | ↓↓ | ↓ | ↑ | ↓↓↓ |

**Legend:**
- ↑↑↑ = Very strong positive
- ↑↑ = Strong positive
- ↑ = Moderate positive
- ↔ = Neutral/mixed
- ↓ = Moderate negative
- ↓↓ = Strong negative
- ↓↓↓ = Very strong negative

## Time Horizon Considerations

**Immediate (Days):**
- Risk-off knee-jerk reactions
- Safe haven flows
- Energy spikes if supply threatened

**Short-term (Weeks-Months):**
- Reality check vs initial fears
- Supply chain actual disruptions materialize
- Central bank/government responses

**Medium-term (Months-Year):**
- Economic impact transmission
- Inflation effects through commodity channel
- Policy adjustments (strategic reserves, alternative suppliers)

**Long-term (Years):**
- Supply chain restructuring
- Energy transition acceleration
- Reserve currency implications

### references/market_event_patterns.md

# Market Event Patterns and Market Reactions

## Central Bank Monetary Policy Events

### Federal Reserve (FOMC)

**Event Types:**
- Federal Funds Rate Decisions
- Quantitative Easing (QE) / Quantitative Tightening (QT) Announcements
- Forward Guidance Changes
- Emergency Policy Actions

**Typical Market Reactions:**

**Interest Rate Hikes:**
- **Equity Markets**: Generally negative, especially for high-growth/tech stocks (higher discount rates reduce present value of future earnings)
- **Bond Markets**: Bond prices fall, yields rise
- **Dollar (USD)**: Strengthens
- **Commodities**: Gold typically weakens (opportunity cost of holding non-yielding asset), Oil may weaken on demand concerns
- **Sectors Most Impacted**:
  - Technology: Negative (high valuations sensitive to rates)
  - Financials: Positive initially (higher net interest margins), but negative if rate hikes slow economy
  - Utilities/REITs: Negative (yield-sensitive sectors)
  - Consumer Discretionary: Negative (higher borrowing costs impact spending)

**Interest Rate Cuts:**
- **Equity Markets**: Generally positive, especially growth stocks
- **Bond Markets**: Bond prices rise, yields fall
- **Dollar (USD)**: Weakens
- **Commodities**: Gold strengthens, commodities generally positive
- **Sectors Most Impacted**:
  - Technology: Positive
  - Real Estate (REITs): Positive
  - Financials: Mixed (lower margins but better credit quality)

**Quantitative Easing (QE):**
- **Equity Markets**: Strong positive (liquidity injection)
- **Bond Markets**: Bond prices rise (central bank buying)
- **Dollar (USD)**: Weakens (currency debasement)
- **Commodities**: Positive across the board (inflation hedge)
- **Risk Assets**: Broad support

**Quantitative Tightening (QT):**
- **Equity Markets**: Negative pressure (liquidity withdrawal)
- **Bond Markets**: Yields rise (reduced central bank demand)
- **Dollar (USD)**: Strengthens
- **Commodities**: Mixed to negative

**Hawkish vs Dovish Tone:**
- **Hawkish** (inflation-focused, tightening bias): Risk-off, USD strength, bond yields up
- **Dovish** (growth-focused, easing bias): Risk-on, USD weakness, bond yields down

### European Central Bank (ECB)

**Key Differences from Fed:**
- Eurozone fragmentation concerns (peripheral vs core spreads)
- Negative rate environment history
- Bank-centric economy (vs capital markets in US)

**Typical Reactions:**
- EUR/USD currency pair highly sensitive
- European bank stocks react strongly to rate decisions
- Sovereign bond spreads (Italy, Spain, Greece vs Germany) sensitive to policy

### Bank of Japan (BOJ)

**Unique Characteristics:**
- Yield Curve Control (YCC) policy
- Decades of ultra-loose policy
- Direct equity ETF purchases

**Typical Reactions:**
- JPY movements extreme when policy shifts (especially YCC band adjustments)
- Japanese equity markets (Nikkei) sensitive to JPY movements (export-dependent)
- Global carry trade implications (JPY as funding currency)

### People's Bank of China (PBOC)

**Policy Tools:**
- Loan Prime Rate (LPR)
- Reserve Requirement Ratio (RRR)
- Medium-term Lending Facility (MLF)

**Typical Reactions:**
- Easing: Positive for commodities (China as major consumer), positive for EM currencies
- Tightening: Negative for commodities, negative for risk assets globally
- Australian Dollar (AUD) highly sensitive (China trade exposure)

## Inflation Data Releases

### US CPI (Consumer Price Index)

**Higher Than Expected:**
- **Equity Markets**: Negative (rate hike expectations increase)
- **Bond Yields**: Rise sharply
- **Dollar**: Strengthens
- **Gold**: Mixed (inflation positive but rate hike negative)
- **Fed Policy Expectations**: Hawkish shift

**Lower Than Expected:**
- **Equity Markets**: Positive rally
- **Bond Yields**: Fall
- **Dollar**: Weakens
- **Gold**: Strengthens
- **Fed Policy Expectations**: Dovish shift

### PPI (Producer Price Index)

- Leading indicator for CPI
- Strong reactions in industrial/materials sectors
- Commodity-linked stocks sensitive

### PCE (Personal Consumption Expenditures)

- Fed's preferred inflation measure
- Core PCE most important
- Similar directional reactions to CPI but often larger magnitude

## Employment Data

### Non-Farm Payrolls (NFP)

**Stronger Than Expected (High Job Growth):**
- **Initial Reaction**: Positive (economic strength)
- **Secondary Reaction**: Can turn negative if triggers rate hike concerns
- **Sectors**: Cyclicals outperform, defensives underperform

**Weaker Than Expected:**
- **Initial Reaction**: Negative (growth concerns)
- **Secondary Reaction**: Can turn positive if dovish policy response expected
- **Sectors**: Defensives outperform

**Wage Growth Component:**
- Higher wages: Inflation concerns, negative for equities
- Lower wages: Disinflationary, positive for equities

### Unemployment Rate

- Below natural rate (~4%): Inflation concerns
- Above natural rate: Growth concerns
- Initial claims (weekly): Leading indicator sensitivity

## GDP Reports

**Stronger Than Expected:**
- Positive for equities generally
- Currency strengthens
- Rate hike expectations increase (if economy already strong)

**Weaker Than Expected:**
- Negative for equities
- Currency weakens
- Rate cut expectations increase (if economy weakening)

**GDP Components Matter:**
- Consumer spending strength: Positive for Consumer sectors
- Business investment: Positive for Industrials, Technology
- Trade balance: Currency implications

## Geopolitical Events

### Military Conflicts / Wars

**Immediate Reactions:**
- **Equity Markets**: Risk-off selloff, especially in affected regions
- **Safe Havens**: USD, JPY, CHF strengthen; Gold rallies
- **Oil**: Spikes if energy supply disruption risk
- **Volatility (VIX)**: Surges

**Examples:**
- Russia-Ukraine conflict: Energy prices surge, European equities weak, defense stocks rally
- Middle East conflicts: Oil volatility, regional equity weakness

### Trade Wars / Tariffs

**Announcement of Tariffs:**
- **Affected Countries' Equities**: Negative
- **Export-Dependent Sectors**: Negative (Industrials, Materials)
- **Domestic-Focused Sectors**: Relative outperformance
- **Currencies**: Affected countries' currencies weaken

**US-China Trade Tensions:**
- Technology sector highly sensitive (supply chain concerns)
- Agricultural commodities volatile (retaliatory tariffs)
- Emerging market currencies under pressure

### Sanctions

- Targeted country's assets decline
- Replacement suppliers benefit (e.g., US LNG exports when Russian gas sanctioned)
- Financial sector compliance costs

## Corporate Earnings Events

### Mega-Cap Technology Earnings

**Companies: Apple, Microsoft, Amazon, Google, Meta, NVIDIA, Tesla**

**Impact on Broader Market:**
- Index-level impact significant (high market cap weights)
- Sector rotation triggers (Tech strength/weakness affects growth vs value)
- Forward guidance critical (AI spending, cloud growth, etc.)

**Typical Reactions:**
- **Beat + Raise**: Strong positive, often lifts entire index
- **Beat + Lower Guidance**: Negative despite beat
- **Miss**: Severe selloff, can drag indices significantly
- **AI-Related Themes**: NVIDIA results particularly market-moving (2023-2024)

### Banking Sector Earnings

**Major Banks: JPMorgan, Bank of America, Wells Fargo, Citigroup**

**Key Metrics:**
- Net Interest Margin (NIM): Rate environment sensitivity
- Credit Loss Provisions: Economic outlook indicator
- Trading Revenue: Market volatility impact
- Loan Growth: Economic activity proxy

**Broader Implications:**
- Financial sector earnings often lead cycle
- Credit quality trends predictive of recession risk
- Regional bank stress contagion risk (March 2023 example)

### Energy Sector Earnings

**Key Drivers:**
- Oil/gas price realizations
- Production volumes
- Capital discipline (buybacks vs drilling)

**Market Impact:**
- Correlated with commodity prices
- Inflation narrative implications
- Geopolitical overlay

## Credit Events

### Corporate Defaults / Distress

- Credit spreads widen
- Flight to quality (Treasuries rally)
- Equity markets negative (systemic risk concerns)
- High-yield bonds decline

### Credit Rating Changes

**Downgrades:**
- Stock price negative
- Bond yields rise (prices fall)
- Sector contagion if systemic

**Upgrades:**
- Stock price positive
- Bond yields fall (prices rise)
- Limited broader impact

## Commodity-Specific Events

### OPEC+ Meetings

**Production Cuts:**
- Oil prices rally
- Energy stocks positive
- Inflation concerns if sustained

**Production Increases:**
- Oil prices decline
- Energy stocks negative
- Disinflationary positive for growth stocks

### Grain/Agricultural Reports (USDA)

- Weather impacts (droughts, floods)
- Planting/harvest data
- Agricultural commodity prices volatile
- Food inflation implications

### Metals Supply Disruptions

- Mining strikes
- Export restrictions
- Positive for metal prices
- Mining stocks rally

## Recession Indicators

### Yield Curve Inversion (2s10s)

**Inversion (short rates > long rates):**
- Historical recession predictor (12-18 month lead time)
- Initial reaction: Risk-off
- Financials particularly negative (NIM compression)

**Steepening (disinversion):**
- Can signal imminent recession (ironically negative initially)
- Or economic acceleration (positive if growth-driven)

### Leading Economic Indicators (LEI)

- Manufacturing PMI (ISM)
- Consumer confidence
- Housing starts
- Composite LEI

**Negative readings:** Recession concerns mount progressively

## Historical Case Studies

### 2008 Financial Crisis

**Lehman Bankruptcy (September 2008):**
- Equities: S&P 500 -40% peak to trough
- Credit spreads: Blew out to crisis levels
- Safe havens: Treasuries rallied, gold initially sold (liquidity crisis) then rallied
- USD: Strengthened (deleveraging)

### COVID-19 Pandemic (March 2020)

**Initial Selloff:**
- Fastest bear market in history (S&P 500 -34% in weeks)
- Oil crashed (WTI briefly negative)
- VIX hit 80+

**Fed Response:**
- Unlimited QE announcement: Market bottom
- Zero rates, emergency facilities
- Equities: V-shaped recovery

### 2022 Inflation Shock

**Aggressive Fed Tightening:**
- 75bps hikes (unprecedented in modern era)
- Growth stocks crushed (Nasdaq -33%)
- Bonds no diversification (60/40 worst year since 1970s)
- Dollar rallied strongly

## Pattern Recognition Framework

### News Type Classification

**Tier 1 (Market-Moving):**
- FOMC decisions
- Inflation surprises (±0.2% from consensus)
- Major geopolitical shocks
- Mega-cap tech earnings misses
- Banking crisis events

**Tier 2 (Sector-Moving):**
- Sector-specific regulation
- Commodity supply disruptions
- Large corporate M&A
- Credit rating changes (investment grade)

**Tier 3 (Stock-Specific):**
- Individual company earnings
- Management changes
- Product launches
- Smaller M&A deals

### Sentiment Analysis

**Risk-On Environment:**
- Growth stocks outperform value
- High-beta outperforms low-beta
- Emerging markets outperform developed
- Credit spreads tight
- VIX low (<15)

**Risk-Off Environment:**
- Value stocks outperform growth (or decline less)
- Low-volatility outperforms
- Developed markets outperform emerging
- Credit spreads widen
- VIX elevated (>20)

### Time Horizon Considerations

**Immediate (Intraday):**
- Algorithmic/HFT reactions
- Often overshoot

**Short-term (Days-Weeks):**
- Fundamental reassessment
- Positioning adjustments

**Medium-term (Months):**
- Earnings revision cycles
- Policy transmission lags

**Long-term (Quarters-Years):**
- Structural shifts
- Regime changes

### references/trusted_news_sources.md

# Trusted News Sources for Market Analysis

## Tier 1: Primary Sources (Highest Priority)

### Central Banks and Government Agencies

**Federal Reserve:**
- FederalReserve.gov - FOMC statements, meeting minutes, economic projections
- Federal Reserve Economic Data (FRED) - St. Louis Fed database
- Fed Chair speeches and testimonies

**U.S. Treasury:**
- Treasury.gov - Debt auctions, policy announcements
- Treasury International Capital (TIC) data

**Bureau of Labor Statistics (BLS):**
- Employment reports (Non-Farm Payrolls)
- CPI, PPI inflation data
- Wage statistics

**Bureau of Economic Analysis (BEA):**
- GDP reports
- Personal income and spending data
- Trade balance

**U.S. Census Bureau:**
- Retail sales
- Housing starts and permits
- Durable goods orders

**European Central Bank (ECB):**
- ECB.europa.eu - Policy decisions, press conferences

**Bank of Japan (BOJ):**
- BOJ.or.jp - YCC policy, intervention signals

**People's Bank of China (PBOC):**
- English.pbc.gov.cn - LPR, RRR decisions

**International Organizations:**
- International Monetary Fund (IMF.org)
- World Bank
- Bank for International Settlements (BIS)

### Securities and Exchange Commission (SEC)

- SEC.gov/edgar - Corporate filings
- 10-K/10-Q reports
- 8-K material events
- Form 4 insider trading
- 13-F institutional holdings

## Tier 2: Major Financial News Organizations

### Bloomberg

**Bloomberg.com / Bloomberg Terminal:**
- Real-time market data
- Breaking news (high speed)
- Economic calendar
- Company-specific news
- Commodity market coverage

**Strengths:**
- Speed and accuracy
- Terminal access for professionals
- Global coverage
- Proprietary data/analytics

**Usage Notes:**
- Subscription required for full access
- Terminal news (FIRST) most timely
- Search: "company earnings", "FOMC", "oil prices", "geopolitical"

### Reuters

**Reuters.com:**
- Wire service speed
- Global bureaus
- Political and economic coverage
- Commodities expertise

**Strengths:**
- Fact-based reporting
- International reach
- Breaking news accuracy
- Energy/commodity specialization

**Usage Notes:**
- Search: "central bank", "earnings", "trade war", "sanctions"

### Wall Street Journal (WSJ)

**WSJ.com:**
- In-depth analysis
- Corporate investigations
- Markets section excellent
- Fed coverage authoritative

**Strengths:**
- Quality journalism
- Source credibility
- Business insights
- Investigative depth

**Usage Notes:**
- Paywall (subscription needed)
- Search markets, economy, tech sections
- "Heard on the Street" column valuable

### Financial Times (FT)

**FT.com:**
- European market focus
- Global economics
- Central bank coverage
- Energy/commodities

**Strengths:**
- International perspective
- ECB/BOE expertise
- Emerging markets coverage
- Quality analysis

**Usage Notes:**
- Paywall (subscription)
- Search: "ECB", "emerging markets", "China economy"

### CNBC

**CNBC.com:**
- Real-time market updates
- CEO interviews
- Trader perspectives
- Options/derivatives coverage

**Strengths:**
- Market-moving headlines
- Live coverage during trading hours
- Accessible (free)
- Video content

**Usage Notes:**
- Search: "breaking news", "earnings", "fed", sector-specific
- "Squawk Box", "Closing Bell" segments notable

### MarketWatch

**MarketWatch.com:**
- Retail investor focus
- Market summaries
- Economic calendar
- Real-time quotes

**Strengths:**
- Accessible language
- Free access
- Market wrap coverage
- Economic data releases

### Barron's

**Barrons.com:**
- Weekend edition analysis
- Stock picks and pans
- Macro themes
- Investor interviews

**Strengths:**
- Thoughtful analysis
- Long-term perspective
- Contrarian views
- Technical analysis

## Tier 3: Specialized Sources

### Energy and Commodities

**S&P Global Platts:**
- Oil price assessments
- Energy market data
- Commodity analytics

**Rigzone:**
- Oil & gas industry news
- Upstream/downstream coverage

**Mining.com:**
- Metals and mining news
- Production data
- M&A coverage

**AgWeb / Farm Journal:**
- Agricultural markets
- Weather impacts
- USDA data analysis

### Technology

**The Information:**
- Tech industry scoops
- Startup coverage
- Big Tech investigations
- Subscription investigative journalism

**TechCrunch:**
- Startup funding
- Product launches
- Tech M&A

**Ars Technica:**
- Deep technical analysis
- Hardware/semiconductor coverage

**AnandTech:**
- Semiconductor deep dives
- Chip architecture

### Emerging Markets

**Emerging Markets.com:**
- EM debt and equity
- Currency analysis
- Political risk

**Africa Report, LatAm Reports:**
- Regional focus
- Mining, agriculture coverage

### China-Specific

**Caixin Global:**
- Independent Chinese business news
- Economic data analysis
- English language

**South China Morning Post (SCMP):**
- Hong Kong perspective
- Greater China coverage
- Business section

**China Daily (State Media):**
- Official government view
- Policy direction signals
- Use with awareness of bias

### Cryptocurrency/Digital Assets

**CoinDesk:**
- Crypto market news
- Regulatory developments
- Blockchain technology

**The Block:**
- Crypto investigative journalism
- Industry analysis

## Tier 4: Analysis and Research

### Independent Research

**Strategas Research Partners:**
- Washington policy analysis
- Political impact on markets

**BCA Research:**
- Global macro strategy
- Asset allocation

**Gavekal Research:**
- Macro analysis
- China expertise

### Central Bank Researchers

**Federal Reserve Bank Publications:**
- New York Fed (Liberty Street Economics blog)
- San Francisco Fed (Economic Letter)
- Cleveland Fed (Inflation expectations)

### Think Tanks

**Peterson Institute (PIIE):**
- International economics
- Trade policy

**Brookings Institution:**
- Economic policy research

**Council on Foreign Relations (CFR):**
- Geopolitical analysis

## Search and Aggregation Tools

### News Aggregators

**Google Finance:**
- Company-specific news aggregation
- Stock screeners

**Yahoo Finance:**
- Free real-time quotes
- News aggregation
- Earnings calendar

**Seeking Alpha:**
- Crowdsourced analysis
- Earnings call transcripts
- Varied quality (user-generated)

### Economic Calendars

**Forex Factory:**
- Economic event calendar
- Impact ratings
- Consensus estimates

**Investing.com:**
- Global economic calendar
- Real-time data
- Multi-asset coverage

**TradingEconomics.com:**
- Historical economic data
- Forecasts
- Country-specific

## News Source Quality Assessment

### Reliability Indicators

**Positive Signals:**
- Named sources
- Corroborating reports from multiple outlets
- Official statements/documents referenced
- Transparent corrections policy
- Separation of news and opinion

**Red Flags:**
- Anonymous sources only
- Single-source stories
- Sensational headlines mismatching content
- Lack of verification
- Ideological bias overwhelming facts

### Speed vs. Accuracy Trade-off

**Fastest (Use for Alerts, Verify Later):**
- Bloomberg Terminal (FIRST function)
- Reuters wire
- Twitter/X (major news organizations' verified accounts)

**Most Accurate (Use for Analysis):**
- WSJ, FT investigative pieces
- Official government data releases
- SEC filings
- Central bank statements

**Balanced (Speed + Reliability):**
- Bloomberg web
- Reuters web
- CNBC breaking news

## Source Selection by News Type

### Monetary Policy (Fed, ECB, BOJ)

**Primary:**
1. Central bank official websites
2. WSJ Fed coverage
3. Reuters central bank desk
4. FT central banking section

**Supplementary:**
- Bloomberg central bank reporters (specific journalists)
- CNBC live Fed coverage

### Corporate Earnings

**Primary:**
1. Company press releases (IR websites)
2. SEC filings (10-Q, 8-K)
3. Bloomberg earnings coverage
4. WSJ company coverage

**Supplementary:**
- Seeking Alpha transcripts
- CNBC earnings alerts
- MarketWatch summaries

### Geopolitical Events

**Primary:**
1. Reuters international desk
2. FT geopolitical coverage
3. Bloomberg geopolitical news
4. BBC (for initial breaking news)

**Supplementary:**
- CFR analysis (for context)
- Energy-specific: Platts, Rigzone (if energy-related)

### Commodity Markets

**Primary:**
1. Reuters commodity desk
2. S&P Global Platts
3. Bloomberg commodity coverage

**Supplementary:**
- Mining.com (metals)
- AgWeb (agriculture)
- Rigzone (energy)

### Technology Sector

**Primary:**
1. Bloomberg tech
2. WSJ tech section
3. The Information (scoops)
4. Reuters tech coverage

**Supplementary:**
- TechCrunch (startups)
- Ars Technica (semiconductors)
- Company blogs (for product launches)

## Recommended News Search Strategy

### For Comprehensive 10-Day Analysis

**Day 1-2: Broad Search**
- Search terms: "stock market", "federal reserve", "inflation", "oil prices", "earnings", "geopolitical"
- Sources: Bloomberg, Reuters, WSJ
- Identify major themes

**Day 3-5: Deep Dive on Major Events**
- Identified themes: Search specific (e.g., "FOMC meeting", "NVIDIA earnings", "Israel conflict oil")
- Sources: Add FT, CNBC, specialized (Platts for commodities)
- Read original statements/filings when available

**Day 6-7: Impact Analysis**
- Market reaction search: "[Event] market reaction", "S&P 500 response", sector impacts
- Sources: MarketWatch, Barron's, Seeking Alpha (for varied perspectives)
- Analyst commentary

**Day 8-10: Synthesis**
- Connect dots between events
- Look for contrary indicators
- Verify facts across multiple sources

### WebSearch Query Recommendations

**For Recent News (Past 10 Days):**
- "stock market news past week"
- "FOMC meeting [current month]"
- "major earnings reports [current month]"
- "geopolitical events impacting markets [current month]"
- "oil prices news last 10 days"
- "Federal Reserve policy [current month]"

**For Specific Events:**
- "[Company] earnings [quarter] [year]"
- "FOMC statement [date]"
- "[Geopolitical event] commodity prices"
- "[Country] central bank decision [date]"

**For Market Reactions:**
- "[Event] market reaction"
- "S&P 500 [date] why"
- "[Sector] stocks [event]"

## Source Credibility Framework

### Tier 1 (Official, Primary Sources):
- Use for facts, data, official policy
- No interpretation needed, direct information

### Tier 2 (Major Financial Press):
- Use for breaking news, broad coverage
- Cross-check major scoops
- Trust for market-moving headlines

### Tier 3 (Specialized):
- Use for domain-specific deep dives
- Valuable for niche sectors
- Supplement Tier 1 & 2

### Tier 4 (Analysis):
- Use for interpretation, context
- Understand potential biases
- Compare multiple viewpoints

## Red Flag News Sources (Avoid or Use with Extreme Caution)

- Unverified social media rumors
- Clickbait financial sites
- Pump-and-dump stock promoters
- Anonymous blogs without editorial standards
- News aggregators without source verification
- AI-generated content farms (without human editorial)

## Best Practices

1. **Primary Source First**: Always seek official statements, filings, data releases
2. **Multiple Confirmation**: Major news should appear in 2+ Tier 2 sources
3. **Speed vs Accuracy**: Use fast sources for alerts, authoritative for analysis
4. **Bias Awareness**: Understand each source's perspective (US-centric, China-focused, etc.)
5. **Date Verification**: Ensure news is actually recent (past 10 days for this analysis)
6. **Update Cycle**: Some news develops over days (FOMC speculation → decision → reaction)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "veeramanikandanr48",
  "slug": "market-news-analyst",
  "displayName": "Market News Analyst",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769870302040,
    "commit": "https://github.com/clawdbot/skills/commit/bfec739b459a867e36eaf8fef9aec32c322e68bc"
  },
  "history": []
}
```

