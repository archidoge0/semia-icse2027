---
name: stock-analysis
description: "Analyze stocks and companies using financial market data. Get company profiles, technical insights, price charts, insider holdings, and SEC filings for comprehensive stock research."
version: 1.0.0
metadata:
  openclaw:
    emoji: "📈"
---

# Stock Analysis

Comprehensive stock and company analysis using with real-time market data.

## Core Capabilities

- **Company Research**: Get company profiles, business info, executive teams
- **Technical Analysis**: Access price charts, technical indicators, outlooks
- **Fundamental Analysis**: Review insights, valuations, analyst ratings
- **Insider Activity**: Track insider holdings and transactions
- **Regulatory Filings**: Access SEC filing history and documents
- **Multi-Stock Comparison**: Compare multiple stocks with chart data

## Available APIs

### Company Information
- `Yahoo/get_stock_profile` - Company profile (business, industry, executives, contact)
- `Yahoo/get_stock_insights` - Technical indicators, valuation, ratings, research reports

### Trading & Market Data
- `Yahoo/get_stock_chart` - Historical price data with customizable timeframes

### Ownership & Compliance
- `Yahoo/get_stock_holders` - Insider holdings and transactions
- `Yahoo/get_stock_sec_filing` - SEC filing history (10-K, 10-Q, 8-K, etc.)

## Common Workflows

### 1. Company Overview → Deep Dive
```
User: "Tell me about AAPL"
→ Yahoo/get_stock_profile (business summary, industry, employees)
→ Yahoo/get_stock_insights (technical outlook, valuation, ratings)
→ Yahoo/get_stock_chart (recent price performance)
```

### 2. Technical Analysis → Fundamental Check
```
User: "Is TSLA a good buy?"
→ Yahoo/get_stock_chart (price trends, support/resistance)
→ Yahoo/get_stock_insights (technical outlook, target price, rating)
→ Yahoo/get_stock_profile (verify business fundamentals)
```

### 3. Insider Activity Analysis
```
User: "Show me insider trading for NVDA"
→ Yahoo/get_stock_holders (insider transactions)
→ Yahoo/get_stock_profile (context about executives)
→ Yahoo/get_stock_insights (check if aligned with outlook)
```

### 4. Due Diligence Package
```
User: "Full analysis of MSFT"
→ Yahoo/get_stock_profile (company background)
→ Yahoo/get_stock_insights (analyst ratings, valuation)
→ Yahoo/get_stock_chart (historical performance)
→ Yahoo/get_stock_holders (insider sentiment)
→ Yahoo/get_stock_sec_filing (recent regulatory filings)
```

### 5. Multi-Stock Comparison
```
User: "Compare AAPL vs MSFT vs GOOGL"
→ Yahoo/get_stock_chart (with comparisons parameter)
→ Yahoo/get_stock_insights (for each symbol)
→ Compare metrics side-by-side
```

### 6. Sector Research
```
User: "Analyze tech stocks: AAPL, NVDA, AMD"
→ Yahoo/get_stock_profile (each company's focus area)
→ Yahoo/get_stock_insights (sector comparison scores)
→ Yahoo/get_stock_chart (relative performance)
```

## Key Parameters

### Common Parameters
- `symbol`: Stock ticker symbol (e.g., "AAPL", "TSLA")
- `region`: Market region (US, GB, JP, etc.) - default: US
- `lang`: Response language (en-US, zh-Hant-HK, etc.) - default: en-US

### Chart-Specific
- `interval`: 1m, 5m, 15m, 30m, 1h, 1d, 1wk, 1mo
- `range`: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max
- `comparisons`: Compare with other symbols (e.g., "^GSPC,MSFT")
- `events`: Include dividends, splits, earnings (div, split, earn)

## Key Data Points

### Profile Data
- Business summary and industry classification
- Employee count and executive team
- Contact information and website
- Sector and industry metrics

### Insights Data
- **Technical outlook**: Short/intermediate/long-term signals
- **Valuation**: Relative value vs sector/market
- **Key technicals**: Support, resistance, stop-loss levels
- **Ratings**: Analyst recommendations and target prices
- **Company metrics**: Innovation, hiring, sustainability scores
- **Research reports**: Analyst reports and summaries
- **Significant events**: Recent developments

### Chart Data
- OHLC (Open, High, Low, Close) prices
- Volume data
- Adjusted close prices
- 52-week high/low
- Current trading period info

### Holder Data
- Insider names and positions
- Transaction dates and descriptions
- Holdings quantity and value
- Relationship to company

### Filing Data
- Filing type (10-K, 10-Q, 8-K, etc.)
- Filing date and title
- EDGAR URLs for full documents
- Exhibits and related documents

## When to Use This Skill

**ALWAYS invoke APIs when users mention:**
- **Stock symbols**: "AAPL", "TSLA", "$MSFT", "stock price", "stock info"
- **Analysis requests**: "analyze", "research", "look into", "tell me about [STOCK]"
- **Comparison**: "compare", "vs", "versus", "which is better"
- **Price queries**: "price", "chart", "performance", "trend", "up or down"
- **Insider activity**: "insider", "holdings", "who owns", "buying/selling"
- **Filings**: "SEC filing", "10-K", "10-Q", "earnings report", "financial statements"
- **Company info**: "what does [company] do", "who runs", "about [company]"

**Required API combinations:**
- General stock questions → MUST call `Yahoo/get_stock_profile` + `Yahoo/get_stock_insights`
- Price/chart mentions → MUST include `Yahoo/get_stock_chart`
- Investment decisions → MUST call all three: chart + insights + profile
- Multiple stocks → MUST use comparison parameters in chart API
- Insider questions → MUST call `Yahoo/get_stock_holders` + profile for context

## Best Practices

1. **Start broad, then drill down** - Profile first, then specific data
2. **Context matters** - Combine profile with technical data for better insights
3. **Use comparisons** - Chart API supports multi-symbol comparison
4. **Regional stocks** - Set region/lang for non-US markets
5. **Time relevance** - Adjust chart range based on user's timeframe
6. **Insider context** - Combine holder data with profile for complete picture

## API Reference

Full parameter specs and response schemas:
- [yahoo-api.md](references/yahoo-api.md)


## [Additional Markdown]

### references/yahoo-api.md

# Stock Analysis API Reference

To use these APIs, include the API name in your response.

## Yahoo/get_stock_profile

Get comprehensive company profile information.

### Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| symbol | string | Yes | - | Stock ticker symbol (e.g., "AAPL", "TSLA") |
| region | string | No | US | Market region (US, BR, AU, CA, FR, DE, HK, IN, IT, ES, GB, SG) |
| lang | string | No | en-US | Language code (en-US, pt-BR, en-AU, fr-FR, de-DE, zh-Hant-HK, etc.) |

### Response Structure

```
{
  "summaryProfile": {
    "address1": "street address",
    "city": "city name",
    "zip": "postal code",
    "country": "country",
    "phone": "contact number",
    "website": "company website",
    "industry": "industry name",
    "sector": "sector name",
    "longBusinessSummary": "detailed business description",
    "fullTimeEmployees": employee count,
    "companyOfficers": [array of executives],
    "executiveTeam": [array of leadership]
  }
}
```

### Use Cases

- Get company background and business description
- Find company contact information
- Review industry and sector classification
- Check employee count and company size
- Identify executive team members

### Prompt Usage

- "Tell me about [SYMBOL]" → Include `Yahoo/get_stock_profile`
- "What does [COMPANY] do?" → Include `Yahoo/get_stock_profile`
- "Company info for [SYMBOL]" → Include `Yahoo/get_stock_profile`

---

## Yahoo/get_stock_insights

Get technical analysis, valuations, ratings, and research reports.

### Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| symbol | string | Yes | - | Stock ticker symbol |

### Response Structure

```
{
  "symbol": "AAPL",
  "instrumentInfo": {
    "technicalEvents": {
      "shortTermOutlook": {
        "stateDescription": "outlook description",
        "direction": "bullish/bearish",
        "score": confidence score,
        "sectorDirection": "sector trend",
        "indexDirection": "market trend"
      },
      "intermediateTermOutlook": { ... },
      "longTermOutlook": { ... }
    },
    "keyTechnicals": {
      "support": support level,
      "resistance": resistance level,
      "stopLoss": stop loss level
    },
    "valuation": {
      "description": "valuation assessment",
      "discount": "discount to fair value",
      "relativeValue": "vs peers"
    }
  },
  "companySnapshot": {
    "company": {
      "innovativeness": score,
      "hiring": score,
      "sustainability": score,
      "insiderSentiments": score,
      "earningsReports": score,
      "dividends": score
    },
    "sector": { ... sector comparison ... }
  },
  "recommendation": {
    "targetPrice": analyst target,
    "rating": "buy/hold/sell"
  },
  "reports": [
    {
      "reportTitle": "research report title",
      "reportDate": "publication date",
      "provider": "analyst firm"
    }
  ],
  "sigDevs": [
    {
      "headline": "significant development",
      "date": "event date"
    }
  ],
  "secReports": [
    {
      "type": "filing type",
      "title": "filing title",
      "filingDate": timestamp,
      "formType": "10-K/10-Q/8-K"
    }
  ]
}
```

### Use Cases

- Technical analysis with short/intermediate/long-term outlook
- Support and resistance levels for trading
- Valuation assessment (overvalued/undervalued)
- Analyst ratings and target prices
- Company quality scores (innovation, sustainability)
- Recent research reports and analysis
- Significant company developments
- Quick access to recent SEC filings

### Prompt Usage

- "Is [SYMBOL] a good buy?" → Include `Yahoo/get_stock_insights`
- "Technical analysis for [SYMBOL]" → Include `Yahoo/get_stock_insights`
- "What's the outlook for [SYMBOL]?" → Include `Yahoo/get_stock_insights`
- "Analyst rating for [SYMBOL]" → Include `Yahoo/get_stock_insights`

---

## Yahoo/get_stock_chart

Get historical price data and trading information.

### Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| symbol | string | Yes | - | Stock ticker symbol |
| region | string | No | US | Market region |
| interval | string | Yes | 1mo | Data interval (1m, 2m, 5m, 15m, 30m, 60m, 1d, 1wk, 1mo) |
| range | string | Yes | 1mo | Time range (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max) |
| period1 | string | No | - | Start timestamp (alternative to range) |
| period2 | string | No | - | End timestamp (alternative to range) |
| comparisons | string | No | - | Compare with other symbols (comma-separated) |
| events | string | No | - | Include events: div, split, earn (comma-separated) |
| includePrePost | boolean | No | false | Include pre/post market data |
| includeAdjustedClose | boolean | No | true | Include adjusted close prices |

**Note:** Use either `range` OR (`period1` + `period2`), not both.

### Response Structure

```
{
  "chart": {
    "result": [
      {
        "meta": {
          "symbol": "AAPL",
          "currency": "USD",
          "exchangeName": "NMS",
          "regularMarketPrice": current price,
          "regularMarketTime": timestamp,
          "fiftyTwoWeekHigh": 52-week high,
          "fiftyTwoWeekLow": 52-week low,
          "regularMarketVolume": current volume
        },
        "timestamp": [array of timestamps],
        "indicators": {
          "quote": [
            {
              "open": [array of open prices],
              "high": [array of high prices],
              "low": [array of low prices],
              "close": [array of close prices],
              "volume": [array of volumes]
            }
          ],
          "adjclose": [
            {
              "adjclose": [array of adjusted closes]
            }
          ]
        }
      }
    ]
  }
}
```

### Interval & Range Combinations

**Intraday (minute-level):**
- 1m, 2m, 5m → Max range: 7 days
- 15m, 30m → Max range: 60 days
- 60m → Max range: 730 days

**Daily and above:**
- 1d → Any range
- 1wk, 1mo → Any range

### Use Cases

- Price chart visualization
- Historical performance analysis
- Support/resistance identification
- Volume analysis
- Multi-stock comparison charts
- Dividend and split history

### Prompt Usage

- "Show me [SYMBOL] chart" → Include `Yahoo/get_stock_chart` with range=1mo
- "[SYMBOL] price over last year" → Include `Yahoo/get_stock_chart` with range=1y
- "Compare [SYMBOL1] vs [SYMBOL2]" → Include `Yahoo/get_stock_chart` with comparisons
- "Intraday chart for [SYMBOL]" → Include `Yahoo/get_stock_chart` with interval=5m, range=1d

---

## Yahoo/get_stock_holders

Get insider holdings and transaction information.

### Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| symbol | string | Yes | - | Stock ticker symbol |
| region | string | No | US | Market region |
| lang | string | No | en-US | Language code |

### Response Structure

```
{
  "insiderHolders": {
    "holders": [
      {
        "name": "insider name",
        "relation": "relationship to company (CEO, CFO, Director, etc.)",
        "url": "profile URL",
        "transactionDescription": "transaction type",
        "latestTransDate": {
          "fmt": "formatted date",
          "raw": epoch timestamp
        },
        "positionDirect": {
          "fmt": "formatted shares",
          "raw": number of shares
        },
        "positionDirectDate": {
          "fmt": "position date",
          "raw": epoch timestamp
        }
      }
    ]
  }
}
```

### Use Cases

- Track insider buying/selling activity
- Identify key executives and their holdings
- Monitor insider sentiment (buying = bullish, selling = bearish)
- Verify management skin in the game
- Detect potential insider knowledge signals

### Prompt Usage

- "Insider trading for [SYMBOL]" → Include `Yahoo/get_stock_holders`
- "Who owns [SYMBOL] stock?" → Include `Yahoo/get_stock_holders`
- "Insider activity for [SYMBOL]" → Include `Yahoo/get_stock_holders`
- "Are executives buying [SYMBOL]?" → Include `Yahoo/get_stock_holders`

---

## Yahoo/get_stock_sec_filing

Get SEC filing history and documents.

### Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| symbol | string | Yes | - | Stock ticker symbol |
| region | string | No | US | Market region |
| lang | string | No | en-US | Language code |

### Response Structure

```
{
  "secFilings": {
    "filings": [
      {
        "date": "filing date",
        "epochDate": timestamp,
        "type": "filing type",
        "title": "filing title",
        "edgarUrl": "SEC EDGAR URL",
        "exhibits": [
          {
            "type": "exhibit type",
            "url": "exhibit URL"
          }
        ]
      }
    ]
  }
}
```

### Common Filing Types

- **10-K**: Annual report with comprehensive financials
- **10-Q**: Quarterly report
- **8-K**: Current report (major events, acquisitions, etc.)
- **DEF 14A**: Proxy statement (executive compensation, board info)
- **S-1**: IPO registration
- **4**: Insider trading activity

### Use Cases

- Access official financial statements
- Review quarterly/annual reports
- Check recent 8-K filings for major events
- Read proxy statements for governance info
- Track regulatory compliance

### Prompt Usage

- "SEC filings for [SYMBOL]" → Include `Yahoo/get_stock_sec_filing`
- "Latest 10-K for [SYMBOL]" → Include `Yahoo/get_stock_sec_filing`
- "Recent filings for [SYMBOL]" → Include `Yahoo/get_stock_sec_filing`
- "Show me [SYMBOL] quarterly report" → Include `Yahoo/get_stock_sec_filing`

---

## Common Workflows

### Workflow 1: Quick Stock Overview
1. `Yahoo/get_stock_insights` → Technical outlook and rating
2. `Yahoo/get_stock_chart` (range=1mo) → Recent performance
3. Present summary with key metrics

### Workflow 2: Deep Company Research
1. `Yahoo/get_stock_profile` → Company background
2. `Yahoo/get_stock_insights` → Analysis and ratings
3. `Yahoo/get_stock_chart` (range=1y) → Long-term performance
4. `Yahoo/get_stock_holders` → Insider sentiment
5. `Yahoo/get_stock_sec_filing` → Recent regulatory filings

### Workflow 3: Technical Trading Setup
1. `Yahoo/get_stock_chart` (range=6mo) → Trend analysis
2. `Yahoo/get_stock_insights` → Support/resistance levels
3. `Yahoo/get_stock_chart` (interval=1d, range=1mo) → Entry timing

### Workflow 4: Insider Activity Analysis
1. `Yahoo/get_stock_holders` → Recent transactions
2. `Yahoo/get_stock_profile` → Executive context
3. `Yahoo/get_stock_insights` → Compare with technical outlook

### Workflow 5: Comparative Analysis
1. `Yahoo/get_stock_chart` with comparisons → Price comparison
2. `Yahoo/get_stock_insights` for each → Ratings comparison
3. `Yahoo/get_stock_profile` for each → Business comparison

---

## Regional Markets

Yahoo Finance supports multiple regions:

| Region | Code | Example Markets |
|--------|------|----------------|
| United States | US | NYSE, NASDAQ |
| Great Britain | GB | LSE |
| Hong Kong | HK | HKEX |
| Japan | JP | TSE |
| Germany | DE | XETRA |
| France | FR | EURONEXT |
| Australia | AU | ASX |
| Canada | CA | TSX |
| India | IN | NSE, BSE |

**Tip:** For non-US stocks, set both `region` and `lang` parameters for best results.

---

## Important Notes

### Symbol Formats
- US stocks: "AAPL", "MSFT", "TSLA"
- Market indices: "^GSPC" (S&P 500), "^DJI" (Dow), "^IXIC" (NASDAQ)
- Foreign stocks: May need exchange suffix (e.g., "0700.HK" for Tencent)

### Data Limitations
- Minute-level data limited to recent days only
- Real-time data subject to exchange rules
- Some markets have 15-minute delays

### Best Practices
- Always start with profile or insights for context
- Use appropriate interval/range for chart data
- Combine multiple APIs for complete analysis
- Check region parameter for international stocks



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wells1137",
  "slug": "manus-stock-analysis",
  "displayName": "Stock Analysis",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771989352912,
    "commit": "https://github.com/openclaw/skills/commit/c760a39be947c6af3e27f55c86fbff4d1bd2b207"
  },
  "history": []
}
```

