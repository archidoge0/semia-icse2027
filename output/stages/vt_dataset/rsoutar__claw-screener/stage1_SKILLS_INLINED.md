---
name: claw-screener
description: Stock screener combining Williams %R oversold signals with Warren Buffett-style fundamental analysis. Supports US (S&P 500) and Thai (SET) markets.
homepage: https://github.com/rsoutar/claw-screener
metadata:
  clawdbot:
    emoji: "📊"
    requires:
      env: []
      files:
        - ~/.claw-screener-watchlist.json
---

# Claw-Screener

A stock screener that combines technical analysis (Williams %R oversold signals) with Warren Buffett-style fundamental analysis using SEC data. Supports US (S&P 500) and Thai (SET) markets.

## When to Use This Skill

Use this skill when you need to:
- Find oversold stocks with strong fundamentals
- Screen for quality stocks using Buffett's 10 formulas
- Screen for long-term compounders using Carlson filters (ROIC, growth, buybacks)
- Analyze individual stocks for investment decisions
- Get daily stock screening results in text, JSON, or Telegram format

## Tools

This skill provides the following capabilities:

### 1. Combined Screening
Finds stocks that are both technically oversold (Williams %R < -80) and fundamentally strong (Buffett score >= threshold).

**Command:**
```
bun run src/screening.ts [options]
```

**Options:**
| Flag | Description | Default |
|------|-------------|---------|
| `--market` | Market: `us` or `bk` | `us` |
| `--min-score` | Minimum Buffett score (0-10) | `5` |
| `--top-n` | Number of results to show | `10` |
| `--format` | Output: `text`, `json`, `telegram` | `text` |

**Examples:**
```
bun run src/screening.ts
bun run src/screening.ts --market us --min-score 7 --top-n 5
bun run src/screening.ts --market bk
bun run src/screening.ts --format json
bun run src/screening.ts --format telegram
```

### 2. Technical Only Scan
Fast oversold scan using Williams %R indicator only. No SEC data required. Works for both US and Thai markets.

**Command:**
```
bun run src/technicalOnly.ts [options]
```

**Options:**
| Flag | Description | Default |
|------|-------------|---------|
| `--market` | Market: `us` or `bk` | `us` |
| `--threshold` | Williams %R threshold | `-80` |
| `--top-n` | Number of results to show | `20` |
| `--format` | Output: `text`, `json`, `telegram` | `text` |

**Examples:**
```
bun run src/technicalOnly.ts
bun run src/technicalOnly.ts --threshold -70 --top-n 50
bun run src/technicalOnly.ts --market bk
```

### 3. Analyze Stock
Deep analysis of a single stock using Buffett's 10 formulas.

**Command:**
```
bun run src/analyze.ts <ticker> [options]
```

**Options:**
| Flag | Description | Default |
|------|-------------|---------|
| `--format` | Output: `text`, `json`, `telegram` | `text` |

**Examples:**
```
bun run src/analyze.ts AAPL
bun run src/analyze.ts MSFT --format telegram
bun run src/analyze.ts GOOGL --format json
bun run src/analyze.ts PTT.BK
```

### 4. Compounding Machine
Screens for "compounders" using Carlson-style filters:
- Revenue and net income YoY trend strength
- ROIC threshold (default >15%)
- Share count reduction over 3 years (buyback signal)
- Operating margin threshold (default >20%)
- Includes current yield vs 5-year average and a simple 10-year DCF context

**Command:**
```
bun run src/compoundingMachine.ts [options]
```

**Options:**
| Flag | Description | Default |
|------|-------------|---------|
| `--market` | Market universe: `us` or `bk` | `us` |
| `--tickers` | Comma-separated tickers (overrides market universe) | - |
| `--max-tickers` | Limit universe size | all |
| `--top-n` | Number of passing stocks to show | `25` |
| `--concurrency` | Parallel fetch workers | `4` |
| `--format` | Output: `text` or `json` | `text` |
| `--db-path` | SQLite cache path | `sec_cache.db` |
| `--ttl-days` | Cache TTL in days | `7` |
| `--min-roic` | ROIC threshold (%) | `15` |
| `--min-op-margin` | Operating margin threshold (%) | `20` |
| `--min-buyback` | Required 3Y share reduction (%) | `2` |
| `--show-rejected` | Include failed tickers with reasons in output | off |

**Examples:**
```
bun run src/compoundingMachine.ts
bun run src/compoundingMachine.ts --tickers AAPL,MSFT,NVDA --top-n 10
bun run src/compoundingMachine.ts --format json --max-tickers 100
bun run src/compoundingMachine.ts --tickers PLTR --show-rejected
```

**Runtime / Caching Notes:**
- First uncached run on full US universe can take ~20-30+ minutes.
- This is expected: each ticker requires multiple Yahoo fundamentals/quote requests and retry backoff for rate-limit resilience.
- Subsequent runs are much faster due to SQLite caching (`sec_cache.db`, TTL default 7 days).
- For quick checks, run smaller scans first (for example `--max-tickers 50` or specific `--tickers`).

**Agent Guidance for User Messaging:**
- If user runs full-universe Compounding Machine scan, explicitly warn that initial run may take ~20-30 minutes.
- Suggest quick-test alternatives while waiting:
  - `bun run src/compoundingMachine.ts --max-tickers 50`
  - `bun run src/compoundingMachine.ts --tickers AAPL,MSFT,NVDA`

### 5. Watchlist Management
Track stocks you're interested in and get alerts when they become oversold or overbought.

**Command:**
```
bun run src/watchList.ts <command> [options]
```

**Commands:**

| Command | Description |
|---------|-------------|
| `add <ticker>` | Add a stock to your watchlist |
| `remove <ticker>` | Remove a stock from your watchlist |
| `list` | Show all watched stocks |

**Options:**
| Flag | Description | Default |
|------|-------------|---------|
| `--market us\|th` | Market: `us` (US) or `th` (Thai) | `us` |
| `--notes '...'` | Optional notes for the stock | - |
| `--alert-threshold` | Williams %R threshold for alerts | - |

**Examples:**
```
bun run src/watchList.ts add AAPL
bun run src/watchList.ts add AAPL --market us --notes 'Big tech'
bun run src/watchList.ts add PTT.BK --market th
bun run src/watchList.ts remove AAPL
bun run src/watchList.ts list
bun run src/watchList.ts list --market us
```

**NPM Scripts:**
```
npm run watchlist:add <ticker> [options]
npm run watchlist:remove <ticker>
npm run watchlist:list
```

**Storage:** Watchlist is saved to `~/.claw-screener-watchlist.json`

## Buffett's 10 Formulas

The fundamental analysis evaluates stocks against Warren Buffett's criteria:

| # | Formula | Target | Description |
|---|---------|--------|-------------|
| 1 | Cash Test | > Total Debt | Cash covers all debt |
| 2 | Debt-to-Equity | < 0.5 | Low leverage |
| 3 | Return on Equity | > 15% | Efficient use of capital |
| 4 | Current Ratio | > 1.5 | Short-term liquidity |
| 5 | Operating Margin | > 12% | Operational efficiency |
| 6 | Asset Turnover | > 0.5 | Asset efficiency |
| 7 | Interest Coverage | > 3x | Ability to pay interest |
| 8 | Earnings Stability | Positive | Consistent profitability |
| 9 | Free Cash Flow | > 0 | Cash generation |
| 10 | Capital Allocation | > 15% ROE | Management effectiveness |

**Scoring:** Each passing formula earns 1 point. Maximum score: 10/10.

## Technical Indicator

**Williams %R (Williams Percent Range)**

- Range: -100 to 0
- Oversold: < -80 (potential buy signal)
- Overbought: > -20 (potential sell signal)

## Combined Score Formula

Combined score = (Technical Score × 0.3) + (Fundamental Score × 0.7)

- Technical Score: (Williams %R + 100) / 100
- Fundamental Score: (Buffett Score / 10) × 100

## Data Sources

- **US Stocks**: SEC EDGAR for fundamentals, Yahoo Finance for prices
- **Thai Stocks**: Yahoo Finance only (no SEC data available)

## Installation

```bash
bun install
```

## NPM Scripts

```bash
npm run dev              # Run screening (alias for bun run src/screening.ts)
npm run screening        # Run combined screening
npm run technical        # Run technical-only scan
npm run analyze          # Analyze a stock (requires ticker argument)
npm run compounder       # Run Compounding Machine screener
npm run watchlist:add    # Add stock to watchlist
npm run watchlist:remove # Remove stock from watchlist
npm run watchlist:list   # List watched stocks
```

## Output Format Examples

### Text (Default)
```
📊 Combined Quality Screening (US (S&P 500))
Technical: Oversold signals (Williams %R < -80)
Fundamental: Warren Buffett's 10 formulas on SEC data
Minimum Buffett Score: 5/10

Results:
  Total Scanned: 503
  Oversold Found: 42
  Quality Stocks: 8 (Buffett ≥5/10)

Top 10 Opportunities:

1. AAPL   — Combined: 85.2% | Buffett: 8/10 | WR: -82.3
2. MSFT   — Combined: 79.1% | Buffett: 7/10 | WR: -85.1
```

### Telegram
```
📊 Combined Quality Screening (US (S&P 500))
Scanned: 503 stocks
Oversold: 42
Quality (Buffett ≥5/10): 8

🌟 Top 10 Quality Opportunities:

1. **AAPL** — Combined: 85% | Buffett: 8/10 | WR: -82.3
2. **MSFT** — Combined: 79% | Buffett: 7/10 | WR: -85.1
```

## [Additional Markdown]

### README.md

# Claw-Screener

Stock screener combining technical analysis (Williams %R oversold signals) with Warren Buffett-style fundamental analysis using SEC data. Supports US (S&P 500) and Thai (SET) markets.

## Installation

```bash
bun install
```

## Scripts

### 1. Combined Screening (`screening.ts`)

Runs both technical and fundamental analysis to find quality oversold stocks.

```bash
bun run src/screening.ts [options]
```

**Options:**
| Flag | Description | Default |
|------|-------------|---------|
| `--market` | Market: `us` or `bk` | `us` |
| `--min-score` | Minimum Buffett score (0-10) | `5` |
| `--top-n` | Number of results to show | `10` |
| `--format` | Output: `text`, `json`, `telegram` | `text` |

**Examples:**

```bash
# US market, default settings
bun run src/screening.ts

# US market, stricter fundamental requirements
bun run src/screening.ts --market us --min-score 7 --top-n 5

# Thai market (technical only, no SEC data)
bun run src/screening.ts --market bk

# JSON output for automation
bun run src/screening.ts --format json

# Telegram format for messaging apps
bun run src/screening.ts --format telegram
```

### 2. Technical Only (`technicalOnly.ts`)

Fast oversold scan using Williams %R indicator only. No SEC data required.

```bash
bun run src/technicalOnly.ts [options]
```

**Options:**
| Flag | Description | Default |
|------|-------------|---------|
| `--market` | Market: `us` or `bk` | `us` |
| `--threshold` | Williams %R threshold (e.g., -80) | `-80` |
| `--top-n` | Number of results to show | `20` |
| `--format` | Output: `text`, `json`, `telegram` | `text` |

**Examples:**

```bash
# Default scan
bun run src/technicalOnly.ts

# More oversold stocks
bun run src/technicalOnly.ts --threshold -70 --top-n 50

# Thai market
bun run src/technicalOnly.ts --market bk
```

### 3. Analyze Stock (`analyze.ts`)

Deep analysis of a single stock using Buffett's 10 formulas.

```bash
bun run src/analyze.ts <ticker> [options]
```

**Options:**
| Flag | Description | Default |
|------|-------------|---------|
| `--format` | Output: `text`, `json`, `telegram` | `text` |

**Examples:**

```bash
# Analyze a US stock
bun run src/analyze.ts AAPL

# Analyze with Telegram format
bun run src/analyze.ts MSFT --format telegram

# JSON for programmatic use
bun run src/analyze.ts GOOGL --format json

# Analyze a Thai stock (uses Yahoo Finance)
bun run src/analyze.ts PTT.BK
```

### 4. Compounding Machine (`compoundingMachine.ts`)

Screens for high-quality compounders using Carlson filters:

- Revenue and net income YoY growth trend
- ROIC > 15%
- Shares outstanding shrinking over 3 years (buybacks)
- Operating margin > 20%
- Includes yield-vs-5y and simple 10-year DCF valuation context

```bash
bun run src/compoundingMachine.ts [options]
```

**Options:**
| Flag | Description | Default |
|------|-------------|---------|
| `--market` | Market universe: `us` or `bk` | `us` |
| `--tickers` | Comma-separated tickers (overrides market universe) | - |
| `--max-tickers` | Limit number of tickers scanned | all |
| `--top-n` | Number of passing stocks to print | `25` |
| `--concurrency` | Parallel fetch workers | `4` |
| `--format` | Output: `text` or `json` | `text` |
| `--db-path` | SQLite cache path | `sec_cache.db` |
| `--ttl-days` | Cache TTL in days | `7` |
| `--min-roic` | ROIC threshold (%) | `15` |
| `--min-op-margin` | Operating margin threshold (%) | `20` |
| `--min-buyback` | Required 3Y share reduction (%) | `2` |
| `--show-rejected` | Include failed tickers with reasons in output | off |

**Examples:**

```bash
# Run against S&P 500 universe
bun run src/compoundingMachine.ts

# Quick sample run
bun run src/compoundingMachine.ts --tickers AAPL,MSFT,NVDA --top-n 10

# JSON output for automation
bun run src/compoundingMachine.ts --format json --max-tickers 100

# Show filter-fail reasons
bun run src/compoundingMachine.ts --tickers PLTR --show-rejected
```

## Buffett's 10 Formulas

The fundamental analysis evaluates stocks against Warren Buffett's criteria:

| #   | Formula            | Target       | Description              |
| --- | ------------------ | ------------ | ------------------------ |
| 1   | Cash Test          | > Total Debt | Cash covers all debt     |
| 2   | Debt-to-Equity     | < 0.5        | Low leverage             |
| 3   | Return on Equity   | > 15%        | Efficient use of capital |
| 4   | Current Ratio      | > 1.5        | Short-term liquidity     |
| 5   | Operating Margin   | > 12%        | Operational efficiency   |
| 6   | Asset Turnover     | > 0.5        | Asset efficiency         |
| 7   | Interest Coverage  | > 3x         | Ability to pay interest  |
| 8   | Earnings Stability | Positive     | Consistent profitability |
| 9   | Free Cash Flow     | > 0          | Cash generation          |
| 10  | Capital Allocation | > 15% ROE    | Management effectiveness |

**Scoring:** Each passing formula earns 1 point. Maximum score: 10/10.

## Technical Indicator

**Williams %R (Williams Percent Range)**

- Range: -100 to 0
- Oversold: < -80 (potential buy signal)
- Overbought: > -20 (potential sell signal)

The screener finds stocks where:

- Williams %R < -80 (oversold)
- Combined with Buffett score >= min-score (for US market)

## Output Formats

### Text (Default)

```
📊 Combined Quality Screening (US (S&P 500))
Technical: Oversold signals (Williams %R < -80)
Fundamental: Warren Buffett's 10 formulas on SEC data
Minimum Buffett Score: 5/10

Results:
  Total Scanned: 503
  Oversold Found: 42
  Quality Stocks: 8 (Buffett ≥5/10)

Top 10 Opportunities:

1. AAPL   — Combined: 85.2% | Buffett: 8/10 | WR: -82.3
2. MSFT   — Combined: 79.1% | Buffett: 7/10 | WR: -85.1
...
```

### JSON

```json
{
  "totalScanned": 503,
  "oversoldCount": 42,
  "qualityCount": 8,
  "minBuffettScore": 5,
  "market": "us",
  "topStocks": [...]
}
```

### Telegram

```
📊 Combined Quality Screening (US (S&P 500))
Scanned: 503 stocks
Oversold: 42
Quality (Buffett ≥5/10): 8

🌟 Top 10 Quality Opportunities:

1. **AAPL** — Combined: 85% | Buffett: 8/10 | WR: -82.3
2. **MSFT** — Combined: 79% | Buffett: 7/10 | WR: -85.1
```

## Data Sources

- **US Stocks**: SEC EDGAR for fundamentals, Yahoo Finance for prices
- **Thai Stocks**: Yahoo Finance only (no SEC data available)

## Scoring Formula

Combined score = (Technical Score × 0.3) + (Fundamental Score × 0.7)

- Technical Score: (Williams %R + 100) / 100
- Fundamental Score: (Buffett Score / 10) × 100

## npm Scripts

```bash
npm run dev          # Run screening (alias for bun run src/screening.ts)
npm run screening    # Run combined screening
npm run technical    # Run technical-only scan
npm run analyze      # Analyze a stock (requires ticker argument)
npm run compounder   # Run Compounding Machine screener
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rsoutar",
  "slug": "claw-screener",
  "displayName": "Claw Screener",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1772039832429,
    "commit": "https://github.com/openclaw/skills/commit/34ad095d251c8a4e6326dcfcbc2f664f9363e2e1"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771333489581,
      "commit": "https://github.com/openclaw/skills/commit/d0415f6aa5ab32a027ac12c60747e6ae2cedf3b5"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771315054405,
      "commit": "https://github.com/openclaw/skills/commit/66def9e87df8fa5ac380491d7e7dd203e932939f"
    }
  ]
}
```

### package.json

```json
{
  "name": "stock-screener",
  "version": "1.0.0",
  "description": "Stock screener using technical and fundamental analysis",
  "type": "module",
  "scripts": {
    "build": "bun build:tsc",
    "build:tsc": "tsc",
    "dev": "bun run src/screening.ts",
    "screening": "bun run src/screening.ts",
    "technical": "bun run src/technicalOnly.ts",
    "analyze": "bun run src/analyze.ts",
    "compounder": "bun run src/compoundingMachine.ts",
    "watchlist:add": "bun run src/watchList.ts add",
    "watchlist:remove": "bun run src/watchList.ts remove",
    "watchlist:list": "bun run src/watchList.ts list"
  },
  "dependencies": {
    "sql.js": "^1.14.0",
    "yahoo-finance2": "^3.0.0"
  },
  "devDependencies": {
    "@types/sql.js": "^1.4.9",
    "typescript": "^5.7.3"
  }
}
```

### scripts/set.txt

```text
2S
บริษัท 2 เอส เมทัล จำกัด (มหาชน)	2S METAL PUBLIC COMPANY LIMITED	SET
3BBIF
กองทุนรวมโครงสร้างพื้นฐานบรอดแบนด์อินเทอร์เน็ต สามบีบี	3BB INTERNET INFRASTRUCTURE FUND	SET
A
บริษัท อารียา พรอพเพอร์ตี้ จำกัด (มหาชน)	AREEYA PROPERTY PUBLIC COMPANY LIMITED	SET
A5
บริษัท แอสเซท ไฟว์ กรุ๊ป จำกัด (มหาชน)	ASSET FIVE GROUP PUBLIC COMPANY LIMITED	SET
AAI
บริษัท เอเชี่ยน อะไลอันซ์ อินเตอร์เนชั่นแนล จำกัด (มหาชน)	Asian Alliance International Public Company Limited	SET
AAV
บริษัท เอเชีย เอวิเอชั่น จำกัด (มหาชน)	ASIA AVIATION PUBLIC COMPANY LIMITED	SET
ACC
บริษัท แอดวานซ์ คอนเนคชั่น คอร์ปอเรชั่น จำกัด (มหาชน)	ADVANCED CONNECTION CORPORATION PUBLIC COMPANY LIMITED	SET
ACE
บริษัท แอ๊บโซลูท คลีน เอ็นเนอร์จี้ จำกัด (มหาชน)	ABSOLUTE CLEAN ENERGY PUBLIC COMPANY LIMITED	SET
ACG
บริษัท ออโตคอร์ป โฮลดิ้ง จำกัด (มหาชน)	AUTOCORP HOLDING PUBLIC COMPANY LIMITED	SET
ADVANC
บริษัท แอดวานซ์ อินโฟร์ เซอร์วิส จำกัด (มหาชน)	ADVANCED INFO SERVICE PUBLIC COMPANY LIMITED	SET
ADVICE
บริษัท แอดไวซ์ ไอที อินฟินิท จำกัด (มหาชน)	Advice IT Infinite Public Company Limited	SET
AE
บริษัท ออลล์ เอ็นเนอร์ยี่ แอนด์ ยูทิลิตี้ จำกัด (มหาชน)	ALL ENERGY & UTILITIES PUBLIC COMPANY LIMITED	SET
AEONTS
บริษัท อิออน ธนสินทรัพย์ (ไทยแลนด์) จำกัด (มหาชน)	AEON THANA SINSAP (THAILAND) PUBLIC COMPANY LIMITED	SET
AFC
บริษัท เอเซียไฟเบอร์ จำกัด (มหาชน)	ASIA FIBER PUBLIC COMPANY LIMITED	SET
AGE
บริษัท เอเชีย กรีน เอนเนอจี จำกัด (มหาชน)	ASIA GREEN ENERGY PUBLIC COMPANY LIMITED	SET
AH
บริษัท อาปิโก ไฮเทค จำกัด (มหาชน)	AAPICO HITECH PUBLIC COMPANY LIMITED	SET
AHC
บริษัท โรงพยาบาลเอกชล จำกัด (มหาชน)	AIKCHOL HOSPITAL PUBLIC COMPANY LIMITED	SET
AI
บริษัท เอเชียน อินซูเลเตอร์ จำกัด (มหาชน)	ASIAN INSULATORS PUBLIC COMPANY LIMITED	SET
AIE
บริษัท เอไอ เอนเนอร์จี จำกัด (มหาชน)	AI ENERGY PUBLIC COMPANY LIMITED	SET
AIMCG
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่าอสังหาริมทรัพย์ เอไอเอ็ม คอมเ...
AIM COMMERCIAL GROWTH FREEHOLD AND LEASEHOLD REAL ESTAT...
SET
AIMIRT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่าอสังหาริมทรัพย์ เอไอเอ็ม อินด...
AIM INDUSTRIAL GROWTH FREEHOLD AND LEASEHOLD REAL ESTAT...
SET
AIT
บริษัท แอ็ดวานซ์อินฟอร์เมชั่นเทคโนโลยี จำกัด (มหาชน)	ADVANCED INFORMATION TECHNOLOGY PUBLIC CO.,LTD.	SET
AJ
บริษัท เอ.เจ.พลาสท์ จำกัด (มหาชน)	A.J. PLAST PUBLIC COMPANY LIMITED	SET
AJA
บริษัท เอเจ แอดวานซ์ เทคโนโลยี จำกัด (มหาชน)	AJ ADVANCE TECHNOLOGY PUBLIC COMPANY LIMITED	SET
AKR
บริษัท เอกรัฐวิศวกรรม จำกัด (มหาชน)	EKARAT ENGINEERING PUBLIC COMPANY LIMITED	SET
AKS
บริษัท เอเคเอส คอร์ปอเรชั่น จำกัด (มหาชน)	AKS CORPORATION PUBLIC COMPANY LIMITED	SET
ALLA
บริษัท ออลล่า จำกัด (มหาชน)	ALLA PUBLIC COMPANY LIMITED	SET
ALLY
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่าอสังหาริมทรัพย์ อัลไล	
ALLY FREEHOLD AND LEASEHOLD REAL ESTATE INVESTMENT TRUS...
SET
ALT
บริษัท เอแอลที เทเลคอม จำกัด (มหาชน)	ALT TELECOM PUBLIC COMPANY LIMITED	SET
ALUCON
บริษัท อลูคอน จำกัด (มหาชน)	ALUCON PUBLIC COMPANY LIMITED	SET
AMANAH
บริษัท อะมานะฮ์ ลิสซิ่ง จำกัด (มหาชน)	AMANAH LEASING PUBLIC COMPANY LIMITED	SET
AMARIN
บริษัท อมรินทร์ คอร์เปอเรชั่นส์ จำกัด (มหาชน)	AMARIN CORPORATIONS PUBLIC COMPANY LIMITED	SET
AMATA
บริษัท อมตะ คอร์ปอเรชัน จำกัด (มหาชน)	AMATA CORPORATION PUBLIC COMPANY LIMITED	SET
AMATAR
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่าอมตะซัมมิทโกรท	
AMATA SUMMIT GROWTH FREEHOLD AND LEASEHOLD REAL ESTATE ...
SET
AMATAV
บริษัท อมตะ วีเอ็น จำกัด (มหาชน)	AMATA VN PUBLIC COMPANY LIMITED	SET
AMC
บริษัท เอเซีย เมทัล จำกัด (มหาชน)	ASIA METAL PUBLIC COMPANY LIMITED	SET
AMR
บริษัท เอเอ็มอาร์ เอเซีย จำกัด (มหาชน)	AMR ASIA PUBLIC COMPANY LIMITED	SET
ANAN
บริษัท อนันดา ดีเวลลอปเม้นท์ จำกัด (มหาชน)	ANANDA DEVELOPMENT PUBLIC COMPANY LIMITED	SET
ANI
บริษัท เอเชีย เน็ตเวิร์ค อินเตอร์เนชั่นแนล จำกัด (มหาชน)	Asia Network International Public Company Limited	SET
AOT
บริษัท ท่าอากาศยานไทย จำกัด (มหาชน)	AIRPORTS OF THAILAND PUBLIC COMPANY LIMITED	SET
AP
บริษัท เอพี (ไทยแลนด์) จำกัด (มหาชน)	AP (THAILAND) PUBLIC COMPANY LIMITED	SET
APCO
บริษัท เอเชียน ไฟย์โตซูติคอลส์ จำกัด (มหาชน)	ASIAN PHYTOCEUTICALS PUBLIC COMPANY LIMITED	SET
APCS
บริษัท เอเซีย พรีซิชั่น จำกัด (มหาชน)	ASIA PRECISION PUBLIC COMPANY LIMITED	SET
APURE
บริษัท อกริเพียว โฮลดิ้งส์ จำกัด (มหาชน)	AGRIPURE HOLDINGS PUBLIC COMPANY LIMITED	SET
AQUA
บริษัท อควา คอร์เปอเรชั่น จำกัด (มหาชน)	AQUA CORPORATION PUBLIC COMPANY LIMITED	SET
AS
บริษัท แอสเฟียร์ อินโนเวชั่นส์ จำกัด (มหาชน)	ASPHERE INNOVATIONS PUBLIC COMPANY LIMITED	SET
ASAP
บริษัท ซินเนอร์เจติค ออโต้ เพอร์ฟอร์มานซ์ จำกัด (มหาชน)	SYNERGETIC AUTO PERFORMANCE PUBLIC COMPANY LIMITED	SET
ASEFA
บริษัท อาซีฟา จำกัด (มหาชน)	ASEFA PUBLIC COMPANY LIMITED	SET
ASIA
บริษัท เอเชียโฮเต็ล จำกัด (มหาชน)	ASIA HOTEL PUBLIC COMPANY LIMITED	SET
ASIAN
บริษัท เอเชี่ยนซี คอร์ปอเรชั่น จำกัด (มหาชน)	ASIAN SEA CORPORATION PUBLIC COMPANY LIMITED	SET
ASIMAR
บริษัท เอเชียน มารีน เซอร์วิสส์ จำกัด (มหาชน)	ASIAN MARINE SERVICES PUBLIC COMPANY LIMITED	SET
ASK
บริษัท เอเซียเสริมกิจลีสซิ่ง จำกัด (มหาชน)	ASIA SERMKIJ LEASING PUBLIC COMPANY LIMITED	SET
ASP
บริษัท เอเซีย พลัส กรุ๊ป โฮลดิ้งส์ จำกัด (มหาชน)	ASIA PLUS GROUP HOLDINGS PUBLIC COMPANY LIMITED	SET
ASW
บริษัท แอสเซทไวส์ จำกัด (มหาชน)	ASSETWISE PUBLIC COMPANY LIMITED	SET
ATLAS
บริษัท แอตลาส เอ็นเนอยี จำกัด (มหาชน)	Atlas Energy Public Company Limited	SET
AURA
บริษัท ออโรร่า ดีไซน์ จำกัด (มหาชน)	Aurora Design Public Company Limited	SET
AWC
บริษัท แอสเสท เวิรด์ คอร์ป จำกัด (มหาชน)	ASSET WORLD CORP PUBLIC COMPANY LIMITED	SET
AXTRART
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่า แอ็กซ์ตร้า ฟิวเจอร์ ซิตี้	
Axtra Future City Freehold and Leasehold Real Estate In...
SET
AYUD
บริษัท อลิอันซ์ อยุธยา แคปปิตอล จำกัด (มหาชน)	ALLIANZ AYUDHYA CAPITAL PUBLIC COMPANY LIMITED	SET
B
บริษัท บี จิสติกส์ จำกัด (มหาชน)	BEGISTICS PUBLIC COMPANY LIMITED	SET
B52
บริษัท บี-52 แคปปิตอล จำกัด (มหาชน)	B-52 CAPITAL PUBLIC COMPANY LIMITED	SET
BA
บริษัท การบินกรุงเทพ จำกัด (มหาชน)	BANGKOK AIRWAYS PUBLIC COMPANY LIMITED	SET
BAFS
บริษัท บริการเชื้อเพลิงการบินกรุงเทพ จำกัด (มหาชน)	BANGKOK AVIATION FUEL SERVICES PCL.	SET
BAM
บริษัทบริหารสินทรัพย์ กรุงเทพพาณิชย์ จำกัด (มหาชน)	
BANGKOK COMMERCIAL ASSET MANAGEMENT PUBLIC COMPANY LIMI...
SET
BANPU
บริษัท บ้านปู จำกัด (มหาชน)	BANPU PUBLIC COMPANY LIMITED	SET
BAREIT
ทรัสต์เพื่อการลงทุนในสิทธิการเช่าอสังหาริมทรัพย์สนามบินการบินกรุงเทพ	BA Airport Leasehold Real Estate Investment Trust	SET
BAY
ธนาคารกรุงศรีอยุธยา จำกัด (มหาชน)	BANK OF AYUDHYA PUBLIC COMPANY LIMITED	SET
BBGI
บริษัท บีบีจีไอ จำกัด (มหาชน)	BBGI PUBLIC COMPANY LIMITED	SET
BBIK
บริษัท บลูบิค กรุ๊ป จำกัด (มหาชน)	BLUEBIK GROUP PUBLIC COMPANY LIMITED	SET
BBL
ธนาคารกรุงเทพ จำกัด (มหาชน)	BANGKOK BANK PUBLIC COMPANY LIMITED	SET
BCH
บริษัท บางกอก เชน ฮอสปิทอล จำกัด (มหาชน)	BANGKOK CHAIN HOSPITAL PUBLIC COMPANY LIMITED	SET
BCP
บริษัท บางจาก คอร์ปอเรชั่น จำกัด (มหาชน)	BANGCHAK CORPORATION PUBLIC COMPANY LIMITED	SET
BCPG
บริษัท บีซีพีจี จำกัด (มหาชน)	BCPG PUBLIC COMPANY LIMITED	SET
BCT
บริษัท เบอร์ล่า คาร์บอน (ไทยแลนด์) จำกัด (มหาชน)	BIRLA CARBON (THAILAND) PUBLIC COMPANY LIMITED	SET
BDMS
บริษัท กรุงเทพดุสิตเวชการ จำกัด(มหาชน)	BANGKOK DUSIT MEDICAL SERVICES PUBLIC COMPANY LIMITED	SET
BEAUTY
บริษัท บิวตี้ คอมมูนิตี้ จำกัด (มหาชน)	BEAUTY COMMUNITY PUBLIC COMPANY LIMITED	SET
BEC
บริษัท บีอีซี เวิลด์ จำกัด (มหาชน)	BEC WORLD PUBLIC COMPANY LIMITED	SET
BEM
บริษัท ทางด่วนและรถไฟฟ้ากรุงเทพ จำกัด (มหาชน)	BANGKOK EXPRESSWAY AND METRO PUBLIC COMPANY LIMITED	SET
BEYOND
บริษัท เบาด์ แอนด์ บียอนด์ จำกัด (มหาชน)	BOUND AND BEYOND PUBLIC COMPANY LIMITED	SET
BGC
บริษัท บีจี คอนเทนเนอร์ กล๊าส จำกัด (มหาชน)	BG CONTAINER GLASS PUBLIC COMPANY LIMITED	SET
BGRIM
บริษัท บี.กริม เพาเวอร์ จำกัด (มหาชน)	B.GRIMM POWER PUBLIC COMPANY LIMITED	SET
BH
บริษัท โรงพยาบาลบำรุงราษฎร์ จำกัด (มหาชน)	BUMRUNGRAD HOSPITAL PUBLIC COMPANY LIMITED	SET
BIG
บริษัท บิ๊ก คาเมร่า คอร์ปอเรชั่น จำกัด (มหาชน)	BIG CAMERA CORPORATION PUBLIC COMPANY LIMITED	SET
BIOTEC
บริษัท ไบโอ กรีน เอ็นเนอร์ยี่ เทค จำกัด (มหาชน)	BIO GREEN ENERGY TECH PUBLIC COMPANY LIMITED	SET
BIZ
บริษัท บิสซิเนสอะไลเม้นท์ จำกัด (มหาชน)	BUSINESS ALIGNMENT PUBLIC COMPANY LIMITED	SET
BJC
บริษัท เบอร์ลี่ ยุคเกอร์ จำกัด (มหาชน)	BERLI JUCKER PUBLIC COMPANY LIMITED	SET
BJCHI
บริษัท บีเจซี เฮฟวี่ อินดัสทรี จำกัด (มหาชน)	BJC HEAVY INDUSTRIES PUBLIC COMPANY LIMITED	SET
BKD
บริษัท บางกอก เดค-คอน จำกัด (มหาชน)	BANGKOK DEC-CON PUBLIC COMPANY LIMITED	SET
BKGI
บริษัท แบงคอกจีโนมิกส์อินโนเวชั่น จำกัด (มหาชน)	Bangkok Genomics Innovation Public Company Limited	SET
BKIH
บริษัท บีเคไอ โฮลดิ้งส์ จำกัด (มหาชน)	BKI HOLDINGS PUBLIC COMPANY LIMITED	SET
BLA
บริษัท กรุงเทพประกันชีวิต จำกัด (มหาชน)	BANGKOK LIFE ASSURANCE PUBLIC COMPANY LIMITED	SET
BLAND
บริษัท บางกอกแลนด์ จำกัด (มหาชน)	BANGKOK LAND PUBLIC COMPANY LIMITED	SET
BLC
บริษัท บางกอกแล็ป แอนด์ คอสเมติค จำกัด (มหาชน)	Bangkok Lab and Cosmetic Public Company Limited	SET
BLISS
บริษัท บลิส อินเทลลิเจนซ์ จำกัด (มหาชน)	BLISS INTELLIGENCE PUBLIC COMPANY LIMITED	SET
BOFFICE
ทรัสต์เพื่อการลงทุนในสิทธิการเช่าอสังหาริมทรัพย์ภิรัชออฟฟิศ	BHIRAJ OFFICE LEASEHOLD REAL ESTATE INVESTMENT TRUST	SET
BPP
บริษัท บ้านปู เพาเวอร์ จำกัด (มหาชน)	BANPU POWER PUBLIC COMPANY LIMITED	SET
BR
บริษัท บางกอกแร้นช์ จำกัด (มหาชน)	BANGKOK RANCH PUBLIC COMPANY LIMITED	SET
BRI
บริษัท บริทาเนีย จำกัด (มหาชน)	BRITANIA PUBLIC COMPANY LIMITED	SET
BROCK
บริษัท บ้านร็อคการ์เด้น จำกัด (มหาชน)	BAAN ROCK GARDEN PUBLIC COMPANY LIMITED	SET
BRR
บริษัท น้ำตาลบุรีรัมย์ จำกัด (มหาชน)	BURIRAM SUGAR PUBLIC COMPANY LIMITED	SET
BRRGIF
กองทุนรวมโครงสร้างพื้นฐานโรงไฟฟ้ากลุ่มน้ำตาลบุรีรัมย์	BURIRAM SUGAR GROUP POWER PLANT INFRASTRUCTURE FUND	SET
BSBM
บริษัท บางสะพานบาร์มิล จำกัด (มหาชน)	BANGSAPHAN BARMILL PUBLIC COMPANY LIMITED	SET
BTG
บริษัท เบทาโกร จำกัด (มหาชน)	BETAGRO PUBLIC COMPANY LIMITED	SET
BTNC
บริษัท บูติคนิวซิตี้ จำกัด (มหาชน)	BOUTIQUE NEWCITY PUBLIC COMPANY LIMITED	SET
BTS
บริษัท บีทีเอส กรุ๊ป โฮลดิ้งส์ จำกัด (มหาชน)	BTS GROUP HOLDINGS PUBLIC COMPANY LIMITED	SET
BTSGIF
กองทุนรวมโครงสร้างพื้นฐานระบบขนส่งมวลชนทางราง บีทีเอสโกรท	BTS RAIL MASS TRANSIT GROWTH INFRASTRUCTURE FUND	SET
BUI
บริษัท บางกอกสหประกันภัย จำกัด (มหาชน)	BANGKOK UNION INSURANCE PUBLIC COMPANY LIMITED	SET
BWG
บริษัท เบตเตอร์ เวิลด์ กรีน จำกัด (มหาชน)	BETTER WORLD GREEN PUBLIC COMPANY LIMITED	SET
B-WORK
ทรัสต์เพื่อการลงทุนในสิทธิการเช่าอสังหาริมทรัพย์บัวหลวง ออฟฟิศ	BUALUANG OFFICE LEASEHOLD REAL ESTATE INVESTMENT TRUST	SET
BYD
บริษัทหลักทรัพย์ บียอนด์ จำกัด (มหาชน)	BEYOND SECURITIES PUBLIC COMPANY LIMITED	SET
CBG
บริษัท คาราบาวกรุ๊ป จำกัด (มหาชน)	CARABAO GROUP PUBLIC COMPANY LIMITED	SET
CCET
บริษัท แคล-คอมพ์ อีเล็คโทรนิคส์ (ประเทศไทย) จำกัด (มหาชน)	CAL-COMP ELECTRONICS (THAILAND) PUBLIC CO., LTD.	SET
CCP
บริษัท ผลิตภัณฑ์คอนกรีตชลบุรี จำกัด (มหาชน)	CHONBURI CONCRETE PRODUCT PUBLIC COMPANY LIMITED	SET
CEN
บริษัท แคปปิทอล เอ็นจิเนียริ่ง เน็ตเวิร์ค จำกัด (มหาชน)	CAPITAL ENGINEERING NETWORK PUBLIC COMPANY LIMITED	SET
CENTEL
บริษัท โรงแรมเซ็นทรัลพลาซา จำกัด (มหาชน)	CENTRAL PLAZA HOTEL PUBLIC COMPANY LIMITED	SET
CFRESH
บริษัท ซีเฟรชอินดัสตรี จำกัด (มหาชน)	SEAFRESH INDUSTRY PUBLIC COMPANY LIMITED	SET
CGD
บริษัท คันทรี่ กรุ๊ป ดีเวลลอปเมนท์ จำกัด (มหาชน)	COUNTRY GROUP DEVELOPMENT PUBLIC COMPANY LIMITED	SET
CGH
บริษัท คันทรี่ กรุ๊ป โฮลดิ้งส์ จำกัด (มหาชน)	COUNTRY GROUP HOLDINGS PUBLIC COMPANY LIMITED	SET
CH
บริษัท เจริญอุตสาหกรรม จำกัด (มหาชน)	Chin Huay Public Company Limited	SET
CHAO
บริษัท เจ้าสัว ฟู้ดส์ อินดัสทรี จำกัด (มหาชน)	CHAOSUA FOODS INDUSTRY PUBLIC COMPANY LIMITED	SET
CHARAN
บริษัท จรัญประกันภัย จำกัด (มหาชน)	CHARAN INSURANCE PUBLIC COMPANY LIMITED	SET
CHASE
บริษัท เชฎฐ์ เอเชีย จำกัด (มหาชน)	Chase Asia Public Company Limited	SET
CHAYO
บริษัท ชโย กรุ๊ป จำกัด (มหาชน)	CHAYO GROUP PUBLIC COMPANY LIMITED	SET
CHG
บริษัท โรงพยาบาลจุฬารัตน์ จำกัด (มหาชน)	CHULARAT HOSPITAL PUBLIC COMPANY LIMITED	SET
CHOTI
บริษัท ห้องเย็นโชติวัฒน์หาดใหญ่ จำกัด (มหาชน)	
KIANG HUAT SEA GULL TRADING FROZEN FOOD PUBLIC CO., LTD...
SET
CI
บริษัท ชาญอิสสระ ดีเวล็อปเมนท์ จำกัด (มหาชน)	CHARN ISSARA DEVELOPMENT PUBLIC COMPANY LIMITED	SET
CIMBT
ธนาคาร ซีไอเอ็มบี ไทย จำกัด (มหาชน)	CIMB THAI BANK PUBLIC COMPANY LIMITED	SET
CITY
บริษัท ซิตี้ สตีล จำกัด (มหาชน)	CITY STEEL PUBLIC COMPANY LIMITED	SET
CIVIL
บริษัท ซีวิลเอนจีเนียริง จำกัด (มหาชน)	CIVIL ENGINEERING PUBLIC COMPANY LIMITED	SET
CK
บริษัท ช.การช่าง จำกัด (มหาชน)	CH. KARNCHANG PUBLIC COMPANY LIMITED	SET
CKP
บริษัท ซีเค พาวเวอร์ จำกัด (มหาชน)	CK POWER PUBLIC COMPANY LIMITED	SET
CM
บริษัท เชียงใหม่โฟรเซ่นฟูดส์ จำกัด (มหาชน)	CHIANGMAI FROZEN FOODS PUBLIC COMPANY LIMITED	SET
CMAN
บริษัท เคมีแมน จำกัด (มหาชน)	CHEMEMAN PUBLIC COMPANY LIMITED	SET
CMC
บริษัท เจ้าพระยามหานคร จำกัด (มหาชน)	CHAOPRAYAMAHANAKORN PUBLIC COMPANY LIMITED	SET
CMR
บริษัท เชียงใหม่รามธุรกิจการแพทย์ จำกัด (มหาชน)	CHIANG MAI RAM MEDICAL BUSINESS PUBLIC COMPANY LIMITED	SET
CNT
บริษัท คริสเตียนีและนีลเส็น (ไทย) จำกัด (มหาชน)	CHRISTIANI & NIELSEN (THAI) PUBLIC COMPANY LIMITED	SET
COCOCO
บริษัท ไทย โคโคนัท จำกัด (มหาชน)	Thai Coconut Public Company Limited	SET
COM7
บริษัท คอมเซเว่น จำกัด (มหาชน)	COM7 PUBLIC COMPANY LIMITED	SET
CPALL
บริษัท ซีพี ออลล์ จำกัด (มหาชน)	CP ALL PUBLIC COMPANY LIMITED	SET
CPAXT
บริษัท ซีพี แอ็กซ์ตร้า จำกัด (มหาชน)	CP AXTRA PUBLIC COMPANY LIMITED	SET
CPF
บริษัท เจริญโภคภัณฑ์อาหาร จำกัด (มหาชน)	CHAROEN POKPHAND FOODS PUBLIC COMPANY LIMITED	SET
CPH
บริษัท คาสเซ่อร์พีคโฮลดิ้งส์ จำกัด (มหาชน)	CASTLE PEAK HOLDINGS PUBLIC COMPANY LIMITED	SET
CPI
บริษัท ชุมพรอุตสาหกรรมน้ำมันปาล์ม จำกัด (มหาชน)	CHUMPORN PALM OIL INDUSTRY PUBLIC COMPANY LIMITED	SET
CPL
บริษัท ซีพีแอล กรุ๊ป จำกัด (มหาชน)	CPL GROUP PUBLIC COMPANY LIMITED	SET
CPN
บริษัท เซ็นทรัลพัฒนา จำกัด (มหาชน)	CENTRAL PATTANA PUBLIC COMPANY LIMITED	SET
CPNCG
กองทุนรวมสิทธิการเช่าอสังหาริมทรัพย์ CPN คอมเมอร์เชียล โกรท	CPN COMMERCIAL GROWTH LEASEHOLD PROPERTY FUND	SET
CPNREIT
ทรัสต์เพื่อการลงทุนในสิทธิการเช่าอสังหาริมทรัพย์ CPN รีเทล โกรท	CPN RETAIL GROWTH LEASEHOLD REIT	SET
CPT
บริษัท ซีพีที ไดร์ แอนด์ เพาเวอร์ จำกัด (มหาชน)	CPT DRIVES AND POWER PUBLIC COMPANY LIMITED	SET
CPTREIT
ทรัสต์เพื่อการลงทุนในสิทธิการเช่าอสังหาริมทรัพย์ ซี.พี.ทาวเวอร์	C.P. Tower Leasehold Real Estate Investment Trust	SET
CPW
บริษัท คอปเปอร์ ไวร์ด จำกัด (มหาชน)	COPPERWIRED PUBLIC COMPANY LIMITED	SET
CRANE
บริษัท ชูไก จำกัด (มหาชน)	CHU KAI PUBLIC COMPANY LIMITED	SET
CRC
บริษัท เซ็นทรัล รีเทล คอร์ปอเรชั่น จำกัด (มหาชน)	CENTRAL RETAIL CORPORATION PUBLIC COMPANY LIMITED	SET
CREDIT
ธนาคารไทยเครดิต จำกัด (มหาชน)	THAI CREDIT BANK PUBLIC COMPANY LIMITED	SET
CSC
บริษัท ฝาจีบ จำกัด (มหาชน)	CROWN SEAL PUBLIC COMPANY LIMITED	SET
CSP
บริษัท ซีเอสพี สตีลเซ็นเตอร์ จำกัด (มหาชน)	CSP STEEL CENTER PUBLIC COMPANY LIMITED	SET
CSR
บริษัท เทพธานีกรีฑา จำกัด (มหาชน)	CITY SPORTS AND RECREATION PUBLIC COMPANY LIMITED	SET
CSS
บริษัท คอมมิวนิเคชั่น แอนด์ ซิสเต็มส์ โซลูชั่น จำกัด (มหาชน)	
COMMUNICATION AND SYSTEM SOLUTION PUBLIC COMPANY LIMITE...
SET
CTARAF
กองทุนรวมสิทธิการเช่าอสังหาริมทรัพย์โรงแรมและรีสอร์ทในเครือฯ	CENTARA HOTELS & RESORTS LEASEHOLD PROPERTY FUND	SET
CTW
บริษัท จรุงไทยไวร์แอนด์เคเบิ้ล จำกัด (มหาชน)	CHAROONG THAI WIRE & CABLE PUBLIC COMPANY LIMITED	SET
CV
บริษัท โคลเวอร์ เพาเวอร์ จำกัด (มหาชน)	CLOVER POWER PUBLIC COMPANY LIMITED	SET
CWT
บริษัท ชัยวัฒนา แทนเนอรี่ กรุ๊ป จำกัด (มหาชน)	CHAI WATANA TANNERY GROUP PUBLIC COMPANY LIMITED	SET
DCC
บริษัท ไดนาสตี้เซรามิค จำกัด (มหาชน)	DYNASTY CERAMIC PUBLIC COMPANY LIMITED	SET
DCON
บริษัท ดีคอนโปรดักส์ จำกัด (มหาชน)	DCON PRODUCTS PUBLIC COMPANY LIMITED	SET
DDD
บริษัท ดู เดย์ ดรีม จำกัด (มหาชน)	DO DAY DREAM PUBLIC COMPANY LIMITED	SET
DELTA
บริษัทเดลต้า อีเลคโทรนิคส์ (ประเทศไทย) จำกัด (มหาชน)	DELTA ELECTRONICS (THAILAND) PUBLIC COMPANY LIMITED	SET
DEMCO
บริษัท เด็มโก้ จำกัด (มหาชน)	DEMCO PUBLIC COMPANY LIMITED	SET
DIF
กองทุนรวมโครงสร้างพื้นฐานโทรคมนาคม ดิจิทัล	DIGITAL TELECOMMUNICATIONS INFRASTRUCTURE FUND	SET
DITTO
บริษัท ดิทโต้ (ประเทศไทย) จำกัด (มหาชน)	DITTO (THAILAND) PUBLIC COMPANY LIMITED	SET
DMT
บริษัท ทางยกระดับดอนเมือง จำกัด (มหาชน)	DON MUANG TOLLWAY PUBLIC COMPANY LIMITED	SET
DOHOME
บริษัท ดูโฮม จำกัด (มหาชน)	DOHOME PUBLIC COMPANY LIMITED	SET
DREIT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่าดุสิตธานี	
DUSIT THANI FREEHOLD AND LEASEHOLD REAL ESTATE INVESTME...
SET
DRT
บริษัท ผลิตภัณฑ์ตราเพชร จำกัด (มหาชน)	DIAMOND BUILDING PRODUCTS PUBLIC COMPANY LIMITED	SET
DTCENT
บริษัท ดี.ที.ซี. เอ็นเตอร์ไพรส์ จำกัด (มหาชน)	D.T.C. Enterprise Public Company Limited	SET
DTCI
บริษัท ดี.ที.ซี.อินดัสตรี่ส์ จำกัด (มหาชน)	D.T.C. INDUSTRIES PUBLIC COMPANY LIMITED	SET
DUSIT
บริษัท ดุสิตธานี จำกัด (มหาชน)	DUSIT THANI PUBLIC COMPANY LIMITED	SET
EA
บริษัท พลังงานบริสุทธิ์ จำกัด (มหาชน)	ENERGY ABSOLUTE PUBLIC COMPANY LIMITED	SET
EASON
บริษัท อีซึ่น แอนด์ โค จำกัด (มหาชน)	EASON & CO PUBLIC COMPANY LIMITED	SET
EAST
บริษัท ตะวันออกพาณิชย์ลีสซิ่ง จำกัด (มหาชน)	EASTERN COMMERCIAL LEASING PUBLIC COMPANY LIMITED	SET
EASTW
บริษัท จัดการและพัฒนาทรัพยากรน้ำภาคตะวันออก จำกัด (มหาชน)	EASTERN WATER RESOURCES DEVELOPMENT AND MANAGEMENT PCL.	SET
EGATIF
กองทุนรวมโครงสร้างพื้นฐาน โรงไฟฟ้าพระนครเหนือ ชุดที่ 1 การไฟฟ้าฝ่ายผลิตแห่งประเท...
NORTH BANGKOK POWER PLANT BLOCK 1 INFRASTRUCTURE FUND, ...
SET
EGCO
บริษัท ผลิตไฟฟ้า จำกัด (มหาชน)	ELECTRICITY GENERATING PUBLIC COMPANY LIMITED	SET
EKH
บริษัท เอกชัยการแพทย์ จำกัด (มหาชน)	EKACHAI MEDICAL CARE PUBLIC COMPANY LIMITED	SET
EMC
บริษัท อีเอ็มซี จำกัด (มหาชน)	EMC PUBLIC COMPANY LIMITED	SET
EP
บริษัท อีสเทอร์น พาวเวอร์ กรุ๊ป จำกัด (มหาชน)	EASTERN POWER GROUP PUBLIC COMPANY LIMITED	SET
EPG
บริษัท อีสเทิร์นโพลีเมอร์ กรุ๊ป จำกัด (มหาชน)	EASTERN POLYMER GROUP PUBLIC COMPANY LIMITED	SET
ERW
บริษัท ดิ เอราวัณ กรุ๊ป จำกัด (มหาชน)	THE ERAWAN GROUP PUBLIC COMPANY LIMITED	SET
ESTAR
บริษัท อีสเทอร์น สตาร์ เรียล เอสเตท จำกัด (มหาชน)	EASTERN STAR REAL ESTATE PUBLIC COMPANY LIMITED	SET
ETC
บริษัท เอิร์ธ เท็ค เอนไวรอนเมนท์ จำกัด (มหาชน)	EARTH TECH ENVIRONMENT PUBLIC COMPANY LIMITED	SET
ETL
บริษัท ยูโรเอเชีย โทเทิล โลจิสติกส์ จำกัด (มหาชน)	Euroasia Total Logistics Public Company Limited	SET
EVER
บริษัท เอเวอร์แลนด์ จำกัด (มหาชน)	EVERLAND PUBLIC COMPANY LIMITED	SET
F&D
บริษัท ฟู้ดแอนด์ดริ๊งส์ จำกัด (มหาชน)	FOOD AND DRINKS PUBLIC COMPANY LIMITED	SET
FANCY
บริษัท แฟนซีวู๊ด อินดัสตรีส จำกัด (มหาชน)	FANCY WOOD INDUSTRIES PUBLIC COMPANY LIMITED	SET
FE
บริษัท ฟาร์อีสท์ เฟมไลน์ ดีดีบี จำกัด (มหาชน)	FAR EAST FAME LINE DDB PUBLIC COMPANY LIMITED	SET
FM
บริษัท ฟู้ดโมเม้นท์ จำกัด (มหาชน)	FOOD MOMENTS PUBLIC COMPANY LIMITED	SET
FMT
บริษัท ไฟน์ เม็ททัล เทคโนโลยีส์ จำกัด (มหาชน)	FINE METAL TECHNOLOGIES PUBLIC COMPANY LIMITED	SET
FN
บริษัท เอฟเอ็น แฟคตอรี่ เอ๊าท์เลท จำกัด (มหาชน)	FN FACTORY OUTLET PUBLIC COMPANY LIMITED	SET
FNS
บริษัท เอฟเอ็นเอส โฮลดิ้งส์ จำกัด (มหาชน)	FNS HOLDINGS PUBLIC COMPANY LIMITED	SET
FORTH
บริษัท ฟอร์ท คอร์ปอเรชั่น จำกัด (มหาชน)	FORTH CORPORATION PUBLIC COMPANY LIMITED	SET
FPT
บริษัท เฟรเซอร์ส พร็อพเพอร์ตี้ (ประเทศไทย) จำกัด (มหาชน)	FRASERS PROPERTY (THAILAND) PUBLIC COMPANY LIMITED	SET
FSX
บริษัท ฟินันเซีย เอกซ์ จำกัด (มหาชน)	FINANSIA X PUBLIC COMPANY LIMITED	SET
FTE
บริษัท ไฟร์เทรดเอ็นจิเนียริ่ง จำกัด (มหาชน)	FIRETRADE ENGINEERING PUBLIC COMPANY LIMITED	SET
FTI
บริษัท ฟังก์ชั่น อินเตอร์เนชั่นแนล จำกัด (มหาชน)	Function International Public Company Limited	SET
FTREIT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่าอสังหาริมทรัพย์เพื่ออุตสาหกรร...
FRASERS PROPERTY THAILAND INDUSTRIAL FREEHOLD & LEASEHO...
SET
FUTURERT
ทรัสต์เพื่อการลงทุนในสิทธิการเช่าอสังหาริมทรัพย์ฟิวเจอร์ซิตี้	Future City Leasehold Real Estate Investment Trust	SET
GABLE
บริษัท จีเอเบิล จำกัด (มหาชน)	G-Able Public Company Limited	SET
GAHREIT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์ แกรนด์ โฮสพีทาลิตี้	GRANDE HOSPITALITY REAL ESTATE INVESTMENT TRUST	SET
GBX
บริษัท โกลเบล็ก โฮลดิ้ง แมนเนจเม้นท์ จำกัด (มหาชน)	GLOBLEX HOLDING MANAGEMENT PUBLIC COMPANY LIMITED	SET
GC
บริษัท โกลบอล คอนเน็คชั่นส์ จำกัด (มหาชน)	GLOBAL CONNECTIONS PUBLIC COMPANY LIMITED	SET
GEL
บริษัท เจนเนอรัล เอนจิเนียริ่ง จำกัด (มหาชน)	GENERAL ENGINEERING PUBLIC COMPANY LIMITED	SET
GENCO
บริษัทบริหารและพัฒนาเพื่อการอนุรักษ์สิ่งแวดล้อม จำกัด(มหาชน)	GENERAL ENVIRONMENTAL CONSERVATION PUBLIC CO., LTD.	SET
GFPT
บริษัท จีเอฟพีที จำกัด (มหาชน)	GFPT PUBLIC COMPANY LIMITED	SET
GGC
บริษัท โกลบอลกรีนเคมิคอล จำกัด (มหาชน)	GLOBAL GREEN CHEMICALS PUBLIC COMPANY LIMITED	SET
GJS
บริษัท จี เจ สตีล จำกัด (มหาชน)	G J STEEL PUBLIC COMPANY LIMITED	SET
GLAND
บริษัท แกรนด์ คาแนล แลนด์ จำกัด (มหาชน)	GRAND CANAL LAND PUBLIC COMPANY LIMITED	SET
GLOBAL
บริษัท สยามโกลบอลเฮ้าส์ จำกัด (มหาชน)	SIAM GLOBAL HOUSE PUBLIC COMPANY LIMITED	SET
GPI
บริษัท กรังด์ปรีซ์ อินเตอร์เนชั่นแนล จำกัด (มหาชน)	GRAND PRIX INTERNATIONAL PUBLIC COMPANY LIMITED	SET
GPSC
บริษัท โกลบอล เพาเวอร์ ซินเนอร์ยี่ จำกัด (มหาชน)	GLOBAL POWER SYNERGY PUBLIC COMPANY LIMITED	SET
GRAMMY
บริษัท จีเอ็มเอ็ม แกรมมี่ จำกัด (มหาชน)	GMM GRAMMY PUBLIC COMPANY LIMITED	SET
GRAND
บริษัท แกรนด์ แอสเสท โฮเทลส์ แอนด์ พรอพเพอร์ตี้ จำกัด(มหาชน)	GRANDE ASSET HOTELS AND PROPERTY PUBLIC COMPANY LIMITED	SET
GREEN
บริษัท กรีน รีซอร์สเซส จำกัด (มหาชน)	GREEN RESOURCES PUBLIC COMPANY LIMITED	SET
GROREIT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์ แกรนด์ รอยัล ออคิด โฮสพีทาลิตี้ ที่มีข้อตกล...
GRANDE ROYAL ORCHID HOSPITALITY REAL ESTATE INVESTMENT ...
SET
GSTEEL
บริษัท จี สตีล จำกัด (มหาชน)	G STEEL PUBLIC COMPANY LIMITED	SET
GULF
บริษัท กัลฟ์ ดีเวลลอปเมนท์ จำกัด (มหาชน)	GULF DEVELOPMENT PUBLIC COMPANY LIMITED	SET
GUNKUL
บริษัท กันกุลเอ็นจิเนียริ่ง จำกัด (มหาชน)	GUNKUL ENGINEERING PUBLIC COMPANY LIMITED	SET
GVREIT
ทรัสต์เพื่อการลงทุนในสิทธิการเช่าอสังหาริมทรัพย์โกลเด้นเวนเจอร์	GOLDEN VENTURES LEASEHOLD REAL ESTATE INVESTMENT TRUST	SET
GYT
บริษัท กู๊ดเยียร์(ประเทศไทย) จำกัด (มหาชน)	GOODYEAR (THAILAND) PUBLIC COMPANY LIMITED	SET
HANA
บริษัท ฮานา ไมโครอิเล็คโทรนิคส จำกัด (มหาชน)	HANA MICROELECTRONICS PUBLIC COMPANY LIMITED	SET
HENG
บริษัท เฮงลิสซิ่ง แอนด์ แคปปิตอล จำกัด (มหาชน)	HENG LEASING AND CAPITAL PUBLIC COMPANY LIMITED	SET
HFT
บริษัท ฮั้วฟง รับเบอร์ (ไทยแลนด์) จำกัด (มหาชน)	HWA FONG RUBBER (THAILAND) PUBLIC COMPANY LIMITED	SET
HMPRO
บริษัท โฮม โปรดักส์ เซ็นเตอร์ จำกัด (มหาชน)	HOME PRODUCT CENTER PUBLIC COMPANY LIMITED	SET
HPF
กองทุนรวมอสังหาริมทรัพย์และสิทธิการเช่าเหมราชอินดัสเตรียล	HEMARAJ INDUSTRIAL PROPERTY AND LEASEHOLD FUND	SET
HTC
บริษัท หาดทิพย์ จำกัด (มหาชน)	HAAD THIP PUBLIC COMPANY LIMITED	SET
HTECH
บริษัท แฮลเซี่ยน เทคโนโลยี่ จำกัด (มหาชน)	HALCYON TECHNOLOGY PUBLIC COMPANY LIMITED	SET
HUMAN
บริษัท ฮิวแมนิก้า จำกัด (มหาชน)	HUMANICA PUBLIC COMPANY LIMITED	SET
HYDROGEN
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่าไฮโดรเจน	
Hydrogen Freehold and Leasehold Real Estate Investment ...
SET
ICC
บริษัท ไอ.ซี.ซี. อินเตอร์เนชั่นแนล จำกัด (มหาชน)	I.C.C. INTERNATIONAL PUBLIC COMPANY LIMITED	SET
ICHI
บริษัท อิชิตัน กรุ๊ป จำกัด (มหาชน)	ICHITAN GROUP PUBLIC COMPANY LIMITED	SET
ICN
บริษัท อินฟอร์เมชั่น แอนด์ คอมมิวนิเคชั่น เน็ทเวิร์คส จำกัด (มหาชน)	
INFORMATION AND COMMUNICATION NETWORKS PUBLIC COMPANY L...
SET
IFS
บริษัท ไอเอฟเอส แคปปิตอล (ประเทศไทย) จำกัด (มหาชน)	IFS CAPITAL (THAILAND) PUBLIC COMPANY LIMITED	SET
IHL
บริษัท อินเตอร์ไฮด์ จำกัด (มหาชน)	INTERHIDES PUBLIC COMPANY LIMITED	SET
III
บริษัท ทริพเพิล ไอ โลจิสติกส์ จำกัด (มหาชน)	TRIPLE I LOGISTICS PUBLIC COMPANY LIMITED	SET
ILINK
บริษัท อินเตอร์ลิ้งค์ คอมมิวนิเคชั่น จำกัด (มหาชน)	INTERLINK COMMUNICATION PUBLIC COMPANY LIMITED	SET
ILM
บริษัท อินเด็กซ์ ลิฟวิ่งมอลล์ จำกัด (มหาชน)	INDEX LIVING MALL PUBLIC COMPANY LIMITED	SET
IMPACT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์อิมแพ็คโกรท	IMPACT GROWTH REAL ESTATE INVESTMENT TRUST	SET
INET
บริษัท อินเทอร์เน็ตประเทศไทย จำกัด (มหาชน)	INTERNET THAILAND PUBLIC COMPANY LIMITED	SET
INETREIT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่าอสังหาริมทรัพย์ไอเน็ต	
INET FREEHOLD AND LEASEHOLD REAL ESTATE INVESTMENT TRUS...
SET
INGRS
บริษัท อิงเกรส อินดัสเตรียล (ไทยแลนด์) จำกัด (มหาชน)	INGRESS INDUSTRIAL (THAILAND) PUBLIC COMPANY LIMITED	SET
INOX
บริษัท โพสโค-ไทยน๊อคซ์ จำกัด (มหาชน)	POSCO-THAINOX PUBLIC COMPANY LIMITED	SET
INSET
บริษัท อินฟราเซท จำกัด (มหาชน)	INFRASET PUBLIC COMPANY LIMITED	SET
INSURE
บริษัท อินทรประกันภัย จำกัด (มหาชน)	INDARA INSURANCE PUBLIC COMPANY LIMITED	SET
IP
บริษัท อินเตอร์ ฟาร์มา จำกัด (มหาชน)	INTER PHARMA PUBLIC COMPANY LIMITED	SET
IRC
บริษัท อีโนเว รับเบอร์ (ประเทศไทย) จำกัด (มหาชน)	INOUE RUBBER (THAILAND) PUBLIC COMPANY LIMITED	SET
IRPC
บริษัท ไออาร์พีซี จำกัด (มหาชน)	IRPC PUBLIC COMPANY LIMITED	SET
ISSARA
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์อิสสระ	ISSARA REAL ESTATE INVESTMENT TRUST	SET
IT
บริษัท ไอที ซิตี้ จำกัด (มหาชน)	IT CITY PUBLIC COMPANY LIMITED	SET
ITC
บริษัท ไอ-เทล คอร์ปอเรชั่น จำกัด (มหาชน)	i-Tail Corporation Public Company Limited	SET
ITD
บริษัท อิตาเลียนไทย ดีเวล๊อปเมนต์ จำกัด (มหาชน)	ITALIAN-THAI DEVELOPMENT PUBLIC COMPANY LIMITED	SET
ITEL
บริษัท อินเตอร์ลิ้งค์ เทเลคอม จำกัด (มหาชน)	INTERLINK TELECOM PUBLIC COMPANY LIMITED	SET
IVL
บริษัท อินโดรามา เวนเจอร์ส จำกัด (มหาชน)	INDORAMA VENTURES PUBLIC COMPANY LIMITED	SET
J
บริษัท เจเอเอส แอสเซ็ท จำกัด (มหาชน)	JAS ASSET PUBLIC COMPANY LIMITED	SET
JAS
บริษัท จัสมิน อินเตอร์เนชั่นแนล จำกัด (มหาชน)	JASMINE INTERNATIONAL PUBLIC COMPANY LIMITED	SET
JCK
บริษัท เจซีเค อินเตอร์เนชั่นแนล จำกัด (มหาชน)	JCK INTERNATIONAL PUBLIC COMPANY LIMITED	SET
JCT
บริษัท แจ๊กเจียอุตสาหกรรม (ไทย) จำกัด (มหาชน)	JACK CHIA INDUSTRIES (THAILAND) PUBLIC COMPANY LIMITED	SET
JDF
บริษัท เจดีฟู้ด จำกัด (มหาชน)	JD Food Public Company Limited	SET
JMART
บริษัท เจมาร์ท กรุ๊ป โฮลดิ้งส์ จำกัด (มหาชน)	JAYMART GROUP HOLDINGS PUBLIC COMPANY LIMITED	SET
JMT
บริษัท เจ เอ็ม ที เน็ทเวอร์ค เซอร์วิสเซ็ส จำกัด (มหาชน)	JMT NETWORK SERVICES PUBLIC COMPANY LIMITED	SET
JR
บริษัท เจ.อาร์.ดับเบิ้ลยู. ยูทิลิตี้ จำกัด (มหาชน)	J.R.W. UTILITY PUBLIC COMPANY LIMITED	SET
JTS
บริษัท จัสมิน เทคโนโลยี โซลูชั่น จำกัด (มหาชน)	JASMINE TECHNOLOGY SOLUTION PUBLIC COMPANY LIMITED	SET
KAMART
บริษัท คาร์มาร์ท จำกัด (มหาชน)	KARMARTS PUBLIC COMPANY LIMITED	SET
KBANK
ธนาคารกสิกรไทย จำกัด (มหาชน)	KASIKORNBANK PUBLIC COMPANY LIMITED	SET
KBS
บริษัท น้ำตาลครบุรี จำกัด (มหาชน)	KHONBURI SUGAR PUBLIC COMPANY LIMITED	SET
KBSPIF
กองทุนรวมโครงสร้างพื้นฐานโรงไฟฟ้า กลุ่มน้ำตาลครบุรี	KHONBURI SUGAR POWER PLANT INFRASTRUCTURE FUND	SET
KC
บริษัท เค.ซี. พร็อพเพอร์ตี้ จำกัด (มหาชน)	K.C. PROPERTY PUBLIC COMPANY LIMITED	SET
KCAR
บริษัท กรุงไทยคาร์เร้นท์ แอนด์ ลีส จำกัด (มหาชน)	KRUNGTHAI CAR RENT AND LEASE PUBLIC COMPANY LIMITED	SET
KCE
บริษัท เคซีอี อีเลคโทรนิคส์ จำกัด (มหาชน)	KCE ELECTRONICS PUBLIC COMPANY LIMITED	SET
KCG
บริษัท เคซีจี คอร์ปอเรชั่น จำกัด (มหาชน)	KCG CORPORATION PUBLIC COMPANY LIMITED	SET
KDH
บริษัท ธนบุรี เมดิเคิล เซ็นเตอร์ จำกัด (มหาชน)	THONBURI MEDICAL CENTRE PUBLIC COMPANY LIMITED	SET
KGI
บริษัทหลักทรัพย์ เคจีไอ (ประเทศไทย) จำกัด (มหาชน)	KGI SECURITIES (THAILAND) PUBLIC COMPANY LIMITED	SET
KIAT
บริษัท เกียรติธนา ขนส่ง จำกัด (มหาชน)	KIATTANA TRANSPORT PUBLIC COMPANY LIMITED	SET
KISS
บริษัท โรจูคิส อินเตอร์เนชั่นแนล จำกัด (มหาชน)	ROJUKISS INTERNATIONAL PUBLIC COMPANY LIMITED	SET
KKC
บริษัท กุลธรเคอร์บี้ จำกัด (มหาชน)	KULTHORN KIRBY PUBLIC COMPANY LIMITED	SET
KKP
ธนาคารเกียรตินาคินภัทร จำกัด (มหาชน)	KIATNAKIN PHATRA BANK PUBLIC COMPANY LIMITED	SET
KLINIQ
บริษัท เดอะคลีนิกค์ คลินิกเวชกรรม จำกัด (มหาชน)	The Klinique Medical Clinic Public Company Limited	SET
KPNREIT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์เคพีเอ็น	KPN Real Estate Investment Trust	SET
KSL
บริษัท น้ำตาลขอนแก่น จำกัด (มหาชน)	KHON KAEN SUGAR INDUSTRY PUBLIC COMPANY LIMITED	SET
KTB
ธนาคารกรุงไทย จำกัด (มหาชน)	KRUNG THAI BANK PUBLIC COMPANY LIMITED	SET
KTBSTMR
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่าอสังหาริมทรัพย์ เคทีบีเอสที ม...
KTBST MIXED FREEHOLD AND LEASEHOLD REAL ESTATE INVESTME...
SET
KTC
บริษัท บัตรกรุงไทย จำกัด (มหาชน)	KRUNGTHAI CARD PUBLIC COMPANY LIMITED	SET
KTIS
บริษัท เกษตรไทย อินเตอร์เนชั่นแนล ชูการ์ คอร์ปอเรชั่น จำกัด (มหาชน)	
KASET THAI INTERNATIONAL SUGAR CORPORATION PUBLIC COMPA...
SET
KUN
บริษัท วิลล่า คุณาลัย จำกัด (มหาชน)	VILLA KUNALAI PUBLIC COMPANY LIMITED	SET
KWC
บริษัท กรุงเทพโสภณ จำกัด (มหาชน)	KRUNGDHEP SOPHON PUBLIC COMPANY LIMITED	SET
KWI
บริษัท เคดับบลิวไอ จำกัด (มหาชน)	KWI PUBLIC COMPANY LIMITED	SET
KYE
บริษัท กันยงอีเลคทริก จำกัด (มหาชน)	KANG YONG ELECTRIC PUBLIC COMPANY LIMITED	SET
L&E
บริษัท ไลท์ติ้ง แอนด์ อีควิปเมนท์ จำกัด (มหาชน)	LIGHTING & EQUIPMENT PUBLIC COMPANY LIMITED	SET
LALIN
บริษัท ลลิล พร็อพเพอร์ตี้ จำกัด (มหาชน)	LALIN PROPERTY PUBLIC COMPANY LIMITED	SET
LANNA
บริษัท ลานนารีซอร์สเซส จำกัด (มหาชน)	THE LANNA RESOURCES PUBLIC COMPANY LIMITED	SET
LEE
บริษัท ลีพัฒนาผลิตภัณฑ์ จำกัด (มหาชน)	LEE FEED MILL PUBLIC COMPANY LIMITED	SET
LH
บริษัทแลนด์แอนด์เฮ้าส์ จำกัด (มหาชน)	LAND AND HOUSES PUBLIC COMPANY LIMITED	SET
LHFG
บริษัท แอล เอช ไฟแนนซ์เชียล กรุ๊ป จำกัด (มหาชน)	LH FINANCIAL GROUP PUBLIC COMPANY LIMITED	SET
LHHOTEL
ทรัสต์เพื่อการลงทุนในสิทธิการเช่าอสังหาริมทรัพย์ แอล เอช โฮเทล	LH HOTEL LEASEHOLD REAL ESTATE INVESTMENT TRUST	SET
LHK
บริษัท โลหะกิจ เม็ททอล จำกัด (มหาชน)	LOHAKIT METAL PUBLIC COMPANY LIMITED	SET
LHRREIT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่า แลนด์ แอนด์ เฮ้าส์ เรซิเดนซ์	
Land and Houses Residential FREEHOLD AND LEASEHOLD REAL...
SET
LHSC
ทรัสต์เพื่อการลงทุนในสิทธิการเช่าอสังหาริมทรัพย์ แอล เอช ช้อปปิ้ง เซ็นเตอร์	
LH SHOPPING CENTERS LEASEHOLD REAL ESTATE INVESTMENT TR...
SET
LOXLEY
บริษัท ล็อกซเล่ย์ จำกัด (มหาชน)	LOXLEY PUBLIC COMPANY LIMITED	SET
LPH
บริษัท โรงพยาบาล ลาดพร้าว จำกัด (มหาชน)	LADPRAO GENERAL HOSPITAL PUBLIC COMPANY LIMITED	SET
LPN
บริษัท แอล.พี.เอ็น.ดีเวลลอปเมนท์ จำกัด (มหาชน)	L.P.N. DEVELOPMENT PUBLIC COMPANY LIMITED	SET
LRH
บริษัท ลากูน่า รีสอร์ท แอนด์ โฮเท็ล จำกัด (มหาชน)	LAGUNA RESORTS & HOTELS PUBLIC COMPANY LIMITED	SET
LST
บริษัท ล่ำสูง (ประเทศไทย) จำกัด (มหาชน)	LAM SOON (THAILAND) PUBLIC COMPANY LIMITED	SET
LUXF
กองทุนรวมอสังหาริมทรัพย์ลักซ์ชัวรี่	LUXURY REAL ESTATE INVESTMENT FUND	SET
M
บริษัท เอ็มเค เรสโตรองต์ กรุ๊ป จำกัด (มหาชน)	MK RESTAURANT GROUP PUBLIC COMPANY LIMITED	SET
MADAME
บริษัท มาดาม ไบโอไซเอนซ์ จํากัด (มหาชน)	MADAME BIOSCIENCE PUBLIC COMPANY LIMITED	SET
MAJOR
บริษัท เมเจอร์ ซีนีเพล็กซ์ กรุ้ป จำกัด (มหาชน)	MAJOR CINEPLEX GROUP PUBLIC COMPANY LIMITED	SET
MALEE
บริษัท มาลีกรุ๊ป จำกัด (มหาชน)	MALEE GROUP PUBLIC COMPANY LIMITED	SET
MANRIN
บริษัท แมนดารินโฮเต็ล จำกัด (มหาชน)	THE MANDARIN HOTEL PUBLIC COMPANY LIMITED	SET
MASTEC
บริษัท แมสเทค ลิ้งค์ จำกัด (มหาชน)	Masstec Link Public Company Limited	SET
MASTER
บริษัท มาสเตอร์ สไตล์ จำกัด (มหาชน)	Master Style Public Company Limited	SET
MATCH
บริษัท แม็ทชิ่ง แม็กซิไมซ์ โซลูชั่น จำกัด (มหาชน)	MATCHING MAXIMIZE SOLUTION PUBLIC COMPANY LIMITED	SET
MATI
บริษัท มติชน จำกัด (มหาชน)	MATICHON PUBLIC COMPANY LIMITED	SET
MBK
บริษัท เอ็ม บี เค จำกัด (มหาชน)	MBK PUBLIC COMPANY LIMITED	SET
MC
บริษัท แม็คกรุ๊ป จำกัด (มหาชน)	MC GROUP PUBLIC COMPANY LIMITED	SET
M-CHAI
บริษัท โรงพยาบาลมหาชัย จำกัด (มหาชน)	MAHACHAI HOSPITAL PUBLIC COMPANY LIMITED	SET
MCOT
บริษัท อสมท จำกัด (มหาชน)	MCOT PUBLIC COMPANY LIMITED	SET
MCS
บริษัท เอ็ม.ซี.เอส.สตีล จำกัด (มหาชน)	M.C.S.STEEL PUBLIC COMPANY LIMITED	SET
MDX
บริษัท เอ็ม ดี เอ็กซ์ จำกัด (มหาชน)	M.D.X. PUBLIC COMPANY LIMITED	SET
MEDEZE
บริษัท เมดีซ กรุ๊ป จำกัด (มหาชน)	Medeze Group Public Company Limited	SET
MEGA
บริษัท เมก้า ไลฟ์ไซแอ็นซ์ จำกัด (มหาชน)	MEGA LIFESCIENCES PUBLIC COMPANY LIMITED	SET
MENA
บริษัท มีนาทรานสปอร์ต จำกัด (มหาชน)	MENA TRANSPORT PUBLIC COMPANY LIMITED	SET
METCO
บริษัทมูราโมโต้ อีเล็คตรอน (ประเทศไทย) จำกัด (มหาชน)	MURAMOTO ELECTRON (THAILAND) PUBLIC COMPANY LIMITED	SET
MFC
บริษัทหลักทรัพย์จัดการกองทุน เอ็มเอฟซี จำกัด (มหาชน)	MFC ASSET MANAGEMENT PUBLIC COMPANY LIMITED	SET
MFEC
บริษัท เอ็ม เอฟ อี ซี จำกัด (มหาชน)	MFEC PUBLIC COMPANY LIMITED	SET
MGC
บริษัท มิลเลนเนียม กรุ๊ป คอร์ปอเรชั่น (เอเชีย) จำกัด (มหาชน)	
Millennium Group Corporation (Asia) Public Company Limi...
SET
MICRO
บริษัท ไมโครลิสซิ่ง จำกัด (มหาชน)	MICRO LEASING PUBLIC COMPANY LIMITED	SET
MIDA
บริษัท ไมด้า แอสเซ็ท จำกัด (มหาชน)	MIDA ASSETS PUBLIC COMPANY LIMITED	SET
MII
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่า เอ็มเอฟซี อินดัสเตรียล อินเว...
MFC Industrial Investment Freehold and Leasehold Real E...
SET
MILL
บริษัท มิลล์คอน สตีล จำกัด (มหาชน)	MILLCON STEEL PUBLIC COMPANY LIMITED	SET
MINT
บริษัท ไมเนอร์ อินเตอร์เนชั่นแนล จำกัด (มหาชน)	MINOR INTERNATIONAL PUBLIC COMPANY LIMITED	SET
MIPF
กองทุนรวมอสังหาริมทรัพย์มิลเลียนแนร์	MILLIONAIRE PROPERTY FUND	SET
MJD
บริษัท เมเจอร์ ดีเวลลอปเม้นท์ จำกัด (มหาชน)	MAJOR DEVELOPMENT PUBLIC COMPANY LIMITED	SET
MJLF
กองทุนรวมสิทธิการเช่าอสังหาฯ เมเจอร์ ซีนีเพล็กซ์ ไลฟ์สไตส์	MAJOR CINEPLEX LIFESTYLE LEASEHOLD PROPERTY FUND	SET
MK
บริษัท มั่นคงเคหะการ จำกัด (มหาชน)	M.K. REAL ESTATE DEVELOPMENT PUBLIC COMPANY LIMITED	SET
ML
บริษัท ไมด้า ลิสซิ่ง จำกัด (มหาชน)	MIDA LEASING PUBLIC CO., LTD.	SET
MNIT
กองทุนรวมอสังหาริมทรัพย์เอ็มเอฟซี-นิชดาธานี	MFC-NICHADA THANI PROPERTY FUND	SET
MNIT2
กองทุนรวมอสังหาริมทรัพย์นิชดาธานี 2	NICHADA THANI PROPERTY FUND 2	SET
MNRF
กองทุนรวมอสังหาริมทรัพย์มัลติเนชั่นแนลเรสซิเดนซ์ฟันด์	MULTI-NATIONAL RESIDENCE FUND	SET
MODERN
บริษัท โมเดอร์นฟอร์มกรุ๊ป จำกัด (มหาชน)	MODERNFORM GROUP PUBLIC COMPANY LIMITED	SET
MONO
บริษัท โมโน เน็กซ์ จำกัด (มหาชน)	MONO NEXT PUBLIC COMPANY LIMITED	SET
MOSHI
บริษัท โมชิ โมชิ รีเทล คอร์ปอเรชั่น จำกัด (มหาชน)	Moshi Moshi Retail Corporation Public Company Limited	SET
M-PAT
กองทุนรวมอสังหาริมทรัพย์เอ็มเอฟซี ป่าตอง เฮอริเทจ	MFC PATONG HERITAGE PROPERTY FUND	SET
MRDIYT
บริษัท มิสเตอร์. ดี.ไอ.วาย. โฮลดิ้ง (ประเทศไทย) จำกัด (มหาชน)	MR. D.I.Y. HOLDING (THAILAND) PUBLIC COMPANY LIMITED	SET
MSC
บริษัท เมโทรซิสเต็มส์คอร์ปอเรชั่น จำกัด (มหาชน)	METRO SYSTEMS CORPORATION PUBLIC COMPANY LIMITED	SET
MST
บริษัทหลักทรัพย์ เมย์แบงก์ (ประเทศไทย) จำกัด (มหาชน)	MAYBANK SECURITIES (THAILAND) PUBLIC COMPANY LIMITED	SET
M-STOR
กองทุนรวมอสังหาริมทรัพย์เอ็มเอฟซี-สแตรทิจิกสโตเรจฟันด์	MFC-STRATEGIC STORAGE FUND	SET
MTC
บริษัท เมืองไทย แคปปิตอล จำกัด (มหาชน)	MUANGTHAI CAPITAL PUBLIC COMPANY LIMITED	SET
MTI
บริษัท เมืองไทยประกันภัย จำกัด (มหาชน)	MUANG THAI INSURANCE PUBLIC COMPANY LIMITED	SET
NAM
บริษัท นำวิวัฒน์ เมดิคอล คอร์ปอเรชั่น จำกัด (มหาชน)	NAMWIWAT MEDICAL CORPORATION PUBLIC COMPANY LIMITED	SET
NATION
บริษัท เนชั่น กรุ๊ป (ไทยแลนด์) จำกัด (มหาชน)	NATION GROUP (THAILAND) PUBLIC COMPANY LIMITED	SET
NC
บริษัท นิวซิตี้ (กรุงเทพฯ) จำกัด (มหาชน)	NEWCITY (BANGKOK) PUBLIC COMPANY LIMITED	SET
NCAP
บริษัท เน็คซ์ แคปปิตอล จำกัด (มหาชน)	NEXT CAPITAL PUBLIC COMPANY LIMITED	SET
NCH
บริษัท เอ็น. ซี. เฮ้าส์ซิ่ง จำกัด (มหาชน)	N. C. HOUSING PUBLIC COMPANY LIMITED	SET
NEO
บริษัท นีโอ คอร์ปอเรท จำกัด (มหาชน)	Neo Corporate Public Company Limited	SET
NEP
บริษัท เอ็นอีพี อสังหาริมทรัพย์ และอุตสาหกรรม จำกัด (มหาชน)	NEP REALTY AND INDUSTRY PUBLIC COMPANY LIMITED	SET
NER
บริษัท นอร์ทอีส รับเบอร์ จำกัด (มหาชน)	NORTH EAST RUBBER PUBLIC COMPANY LIMITED	SET
NEW
บริษัท วัฒนาการแพทย์ จำกัด (มหาชน)	WATTANA KARNPAET PUBLIC COMPANY LIMITED	SET
NEX
บริษัท เน็กซ์ พอยท์ จำกัด (มหาชน)	NEX POINT PUBLIC COMPANY LIMITED	SET
NFC
บริษัท เอ็นเอฟซี จำกัด (มหาชน)	NFC PUBLIC COMPANY LIMITED	SET
NKI
บริษัท นวกิจประกันภัย จำกัด (มหาชน)	THE NAVAKIJ INSURANCE PUBLIC COMPANY LIMITED	SET
NKT
บริษัท โรงพยาบาลนครธน จำกัด (มหาชน)	Nakornthon Hospital Public Company Limited	SET
NL
บริษัท เอ็นแอล ดีเวลลอปเมนต์ จำกัด (มหาชน)	NL Development Public Company Limited	SET
NNCL
บริษัท นวนคร จำกัด (มหาชน)	NAVANAKORN PUBLIC COMPANY LIMITED	SET
NOBLE
บริษัท โนเบิล ดีเวลลอปเมนท์ จำกัด (มหาชน)	NOBLE DEVELOPMENT PUBLIC COMPANY LIMITED	SET
NOVA
บริษัท โนวา เอมไพร์ จำกัด (มหาชน)	NOVA EMPIRE PUBLIC COMPANY LIMITED	SET
NRF
บริษัท เอ็นอาร์ อินสแตนท์ โปรดิวซ์ จำกัด (มหาชน)	NR INSTANT PRODUCE PUBLIC COMPANY LIMITED	SET
NSL
บริษัท เอ็นเอสแอล ฟู้ดส์ จำกัด (มหาชน)	NSL FOODS PUBLIC COMPANY LIMITED	SET
NTV
บริษัท โรงพยาบาลนนทเวช จำกัด (มหาชน)	NONTHAVEJ HOSPITAL PUBLIC COMPANY LIMITED	SET
NV
บริษัท โนวา ออร์แกนิค จำกัด (มหาชน)	NOVA ORGANIC PUBLIC COMPANY LIMITED	SET
NVD
บริษัท เนอวานา ดีเวลลอปเม้นท์ จำกัด (มหาชน)	NIRVANA DEVELOPMENT PUBLIC COMPANY LIMITED	SET
NWR
บริษัทเนาวรัตน์พัฒนาการ จำกัด (มหาชน)	NAWARAT PATANAKARN PUBLIC COMPANY LIMITED	SET
NYT
บริษัท นามยง เทอร์มินัล จำกัด (มหาชน)	NAMYONG TERMINAL PUBLIC COMPANY LIMITED	SET
OCC
บริษัท โอ ซี ซี จำกัด (มหาชน)	O.C.C. PUBLIC COMPANY LIMITED	SET
OGC
บริษัท โอเชียนกลาส จำกัด (มหาชน)	OCEAN GLASS PUBLIC COMPANY LIMITED	SET
OHTL
บริษัท โอเอชทีแอล จำกัด (มหาชน)	OHTL PUBLIC COMPANY LIMITED	SET
OKJ
บริษัท ปลูกผักเพราะรักแม่ จำกัด (มหาชน)	Pluk Phak Praw Rak Mae Public Company Limited	SET
ONEE
บริษัท เดอะ วัน เอ็นเตอร์ไพรส์ จำกัด (มหาชน)	THE ONE ENTERPRISE PUBLIC COMPANY LIMITED	SET
ONSENS
บริษัท ออนเซ็น รีทรีต แอนด์ สปา กรุ๊ป จำกัด (มหาชน)	Onsen Retreat and Spa Group Public Company Limited	SET
OR
บริษัท ปตท. น้ำมันและการค้าปลีก จำกัด (มหาชน)	PTT OIL AND RETAIL BUSINESS PUBLIC COMPANY LIMITED	SET
ORI
บริษัท ออริจิ้น พร็อพเพอร์ตี้ จำกัด (มหาชน)	ORIGIN PROPERTY PUBLIC COMPANY LIMITED	SET
ORN
บริษัท อรสิริน โฮลดิ้ง จํากัด (มหาชน)	ORNSIRIN HOLDING PUBLIC COMPANY LIMITED	SET
OSP
บริษัท โอสถสภา จำกัด (มหาชน)	OSOTSPA PUBLIC COMPANY LIMITED	SET
PAF
บริษัท แพนเอเซียฟุตแวร์ จำกัด (มหาชน)	PAN ASIA FOOTWEAR PUBLIC COMPANY LIMITED	SET
PAP
บริษัท แปซิฟิกไพพ์ จำกัด (มหาชน)	PACIFIC PIPE PUBLIC COMPANY LIMITED	SET
PATO
บริษัท พาโตเคมีอุตสาหกรรม จำกัด (มหาชน)	PATO CHEMICAL INDUSTRY PUBLIC COMPANY LIMITED	SET
PB
บริษัท เพรซิเดนท์ เบเกอรี่ จำกัด (มหาชน)	PRESIDENT BAKERY PUBLIC COMPANY LIMITED	SET
PCC
บริษัท พรีไซซ คอร์ปอเรชั่น จำกัด (มหาชน)	Precise Corporation Public Company Limited	SET
PCE
บริษัท เพชรศรีวิชัย เอ็นเตอร์ไพรส์ จำกัด (มหาชน)	PETCHSRIVICHAI ENTERPRISE PUBLIC COMPANY LIMITED	SET
PCSGH
บริษัท พี.ซี.เอส.แมชีน กรุ๊ปโฮลดิ้ง จำกัด (มหาชน)	P.C.S. MACHINE GROUP HOLDING PUBLIC COMPANY LIMITED	SET
PDJ
บริษัท แพรนด้า จิวเวลรี่ จำกัด (มหาชน)	PRANDA JEWELRY PUBLIC COMPANY LIMITED	SET
PEACE
บริษัท พีซแอนด์ลีฟวิ่ง จำกัด (มหาชน)	PEACE & LIVING PUBLIC COMPANY LIMITED	SET
PERM
บริษัท เพิ่มสินสตีลเวิคส์ จำกัด (มหาชน)	PERMSIN STEEL WORKS PUBLIC COMPANY LIMITED	SET
PF
บริษัท พร็อพเพอร์ตี้ เพอร์เฟค จำกัด (มหาชน)	PROPERTY PERFECT PUBLIC COMPANY LIMITED	SET
PG
บริษัท ประชาอาภรณ์ จำกัด (มหาชน)	PEOPLE'S GARMENT PUBLIC COMPANY LIMITED	SET
PHG
บริษัท แพทย์รังสิตเฮลท์แคร์กรุ๊ป จำกัด (มหาชน)	Patrangsit Healthcare Group Public Company Limited	SET
PIN
บริษัท ปิ่นทอง อินดัสเตรียล ปาร์ค จำกัด (มหาชน)	PINTHONG INDUSTRIAL PARK PUBLIC COMPANY LIMITED	SET
PJW
บริษัท ปัญจวัฒนาพลาสติก จำกัด (มหาชน)	PANJAWATTANA PLASTIC PUBLIC COMPANY LIMITED	SET
PK
บริษัท พัฒน์กล จำกัด (มหาชน)	PATKOL PUBLIC COMPANY LIMITED	SET
PL
บริษัท ภัทรลิสซิ่ง จำกัด (มหาชน)	PHATRA LEASING PUBLIC COMPANY LIMITED	SET
PLANB
บริษัท แพลน บี มีเดีย จำกัด (มหาชน)	PLAN B MEDIA PUBLIC COMPANY LIMITED	SET
PLAT
บริษัท เดอะ แพลทินัม กรุ๊ป จำกัด (มหาชน)	THE PLATINUM GROUP PUBLIC COMPANY LIMITED	SET
PLE
บริษัท เพาเวอร์ไลน์ เอ็นจิเนียริ่ง จำกัด (มหาชน)	POWER LINE ENGINEERING PUBLIC COMPANY LIMITED	SET
PLUS
บริษัท โรแยล พลัส จำกัด (มหาชน)	Royal Plus Public Company Limited	SET
PM
บริษัท พรีเมียร์ มาร์เก็ตติ้ง จำกัด (มหาชน)	PREMIER MARKETING PUBLIC COMPANY LIMITED	SET
PMTA
บริษัท พีเอ็ม โทรีเซน เอเชีย โฮลดิ้งส์ จำกัด (มหาชน)	PM THORESEN ASIA HOLDINGS PUBLIC COMPANY LIMITED	SET
POLY
บริษัท โพลีเน็ต จำกัด (มหาชน)	Polynet Public Company Limited	SET
POPF
กองทุนรวมสิทธิการเช่าอสังหาริมทรัพย์ไพร์มออฟฟิศ	PRIME OFFICE LEASEHOLD PROPERTY FUND	SET
PORT
บริษัท สหไทย เทอร์มินอล จำกัด (มหาชน)	SAHATHAI TERMINAL PUBLIC COMPANY LIMITED	SET
PPP
บริษัท พรีเมียร์ โพรดักส์ จำกัด (มหาชน)	PREMIER PRODUCTS PUBLIC COMPANY LIMITED	SET
PPPM
บริษัท พีพี ไพร์ม จำกัด (มหาชน)	PP PRIME PUBLIC COMPANY LIMITED	SET
PQS
บริษัท พรีเมียร์ควอลิตี้สตาร์ช จำกัด (มหาชน)	Premier Quality Starch Public Company Limited	SET
PR9
บริษัท โรงพยาบาลพระรามเก้า จำกัด (มหาชน)	PRARAM 9 HOSPITAL PUBLIC COMPANY LIMITED	SET
PRAKIT
บริษัท ประกิต โฮลดิ้งส์ จำกัด (มหาชน)	PRAKIT HOLDINGS PUBLIC COMPANY LIMITED	SET
PREB
บริษัท พรีบิลท์ จำกัด (มหาชน)	PRE-BUILT PUBLIC COMPANY LIMITED	SET
PRECHA
บริษัท ปรีชากรุ๊ป จำกัด (มหาชน)	PREECHA GROUP PUBLIC COMPANY LIMITED	SET
PRG
บริษัท พี อาร์ จี คอร์ปอเรชั่น จำกัด (มหาชน)	PRG CORPORATION PUBLIC COMPANY LIMITED	SET
PRIME
บริษัท ไพร์ม โรด เพาเวอร์ จำกัด (มหาชน)	PRIME ROAD POWER PUBLIC COMPANY LIMITED	SET
PRIN
บริษัท ปริญสิริ จำกัด (มหาชน)	PRINSIRI PUBLIC COMPANY LIMITED	SET
PRINC
บริษัท พริ้นซิเพิล แคปิตอล จำกัด (มหาชน)	PRINCIPAL CAPITAL PUBLIC COMPANY LIMITED	SET
PRM
บริษัท พริมา มารีน จำกัด (มหาชน)	PRIMA MARINE PUBLIC COMPANY LIMITED	SET
PROSPECT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่าอสังหาริมทรัพย์ พรอสเพค โลจิส...
PROSPECT LOGISTICS AND INDUSTRIAL FREEHOLD AND LEASEHOL...
SET
PROUD
บริษัท พราว เรียล เอสเตท จำกัด (มหาชน)	PROUD REAL ESTATE PUBLIC COMPANY LIMITED	SET
PRTR
บริษัท พีอาร์ทีอาร์ กรุ๊ป จำกัด (มหาชน)	PRTR Group Public Company Limited	SET
PSH
บริษัท พฤกษา โฮลดิ้ง จำกัด (มหาชน)	PRUKSA HOLDING PUBLIC COMPANY LIMITED	SET
PSL
บริษัท พรีเชียส ชิพปิ้ง จำกัด (มหาชน)	PRECIOUS SHIPPING PUBLIC COMPANY LIMITED	SET
PSP
บริษัท พี.เอส.พี.สเปเชียลตี้ส์ จำกัด (มหาชน)	P.S.P.Specialties Public Company Limited	SET
PT
บริษัท พรีเมียร์ เทคโนโลยี จำกัด (มหาชน)	PREMIER TECHNOLOGY PUBLIC COMPANY LIMITED	SET
PTECH
บริษัท พลัส เทค อินโนเวชั่น จำกัด (มหาชน)	PLUS TECH INNOVATION PUBLIC COMPANY LIMITED	SET
PTG
บริษัท พีทีจี เอ็นเนอยี จำกัด (มหาชน)	PTG ENERGY PUBLIC COMPANY LIMITED	SET
PTL
บริษัท โพลีเพล็กซ์ (ประเทศไทย) จำกัด (มหาชน)	POLYPLEX (THAILAND) PUBLIC COMPANY LIMITED	SET
PTT
บริษัท ปตท. จำกัด (มหาชน)	PTT PUBLIC COMPANY LIMITED	SET
PTTEP
บริษัท ปตท.สำรวจและผลิตปิโตรเลียม จำกัด (มหาชน)	PTT EXPLORATION AND PRODUCTION PUBLIC COMPANY LIMITED	SET
PTTGC
บริษัท พีทีที โกลบอล เคมิคอล จำกัด (มหาชน)	PTT GLOBAL CHEMICAL PUBLIC COMPANY LIMITED	SET
PYLON
บริษัท ไพลอน จำกัด (มหาชน)	PYLON PUBLIC COMPANY LIMITED	SET
Q-CON
บริษัท ควอลิตี้คอนสตรัคชั่นโปรดัคส์ จำกัด (มหาชน)	QUALITY CONSTRUCTION PRODUCTS PUBLIC COMPANY LIMITED	SET
QH
บริษัท ควอลิตี้เฮ้าส์ จำกัด (มหาชน)	QUALITY HOUSES PUBLIC COMPANY LIMITED	SET
QHBREIT
ทรัสต์เพื่อการลงทุนในสิทธิการเช่าอสังหาริมทรัพย์ ควอลิตี้ เฮ้าส์ บิสซิเนส คอมเพล...
Quality Houses Business Complex Leasehold Real Estate I...
SET
QHHRREIT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่า ควอลิตี้ เฮ้าส์ โฮเทล แอนด์ ...
Quality Houses Hotel and Residence Freehold and Leaseho...
SET
QHOP
กองทุนรวมสิทธิการเช่าอสังหาริมทรัพย์ควอลิตี้ ฮอสพิทอลลิตี้	QUALITY HOSPITALITY LEASEHOLD PROPERTY FUND	SET
QTC
บริษัท คิวทีซี เอนเนอร์ยี่ จำกัด (มหาชน)	QTC ENERGY PUBLIC COMPANY LIMITED	SET
RABBIT
บริษัท แรบบิท โฮลดิ้งส์ จำกัด (มหาชน)	RABBIT HOLDINGS PUBLIC COMPANY LIMITED	SET
RAM
บริษัท โรงพยาบาลรามคำแหง จำกัด (มหาชน)	RAMKHAMHAENG HOSPITAL PUBLIC COMPANY LIMITED	SET
RATCH
บริษัท ราช กรุ๊ป จำกัด (มหาชน)	RATCH GROUP PUBLIC COMPANY LIMITED	SET
RBF
บริษัท อาร์ แอนด์ บี ฟู้ด ซัพพลาย จำกัด (มหาชน)	R&B FOOD SUPPLY PUBLIC COMPANY LIMITED	SET
RCL
บริษัท อาร์ ซี แอล จำกัด (มหาชน)	REGIONAL CONTAINER LINES PUBLIC COMPANY LIMITED	SET
RICHY
บริษัท ริชี่ เพลซ 2002 จำกัด (มหาชน)	RICHY PLACE 2002 PUBLIC COMPANY LIMITED	SET
RJH
บริษัท โรงพยาบาลราชธานี จำกัด (มหาชน)	RAJTHANEE HOSPITAL PUBLIC COMPANY LIMITED	SET
RML
บริษัท ไรมอน แลนด์ จำกัด (มหาชน)	RAIMON LAND PUBLIC COMPANY LIMITED	SET
ROCK
บริษัท ร้อกเวิธ จำกัด (มหาชน)	ROCKWORTH PUBLIC COMPANY LIMITED	SET
ROCTEC
บริษัท ร็อคเทค โกลบอล จำกัด (มหาชน)	ROCTEC GLOBAL PUBLIC COMPANY LIMITED	SET
ROH
บริษัท โรงแรมรอยัล ออคิด (ประเทศไทย) จำกัด (มหาชน)	ROYAL ORCHID HOTEL (THAILAND) PUBLIC COMPANY LIMITED	SET
ROJNA
บริษัท สวนอุตสาหกรรมโรจนะ จำกัด (มหาชน)	ROJANA INDUSTRIAL PARK PUBLIC COMPANY LIMITED	SET
RPC
บริษัท อาร์พีซีจี จำกัด (มหาชน)	RPCG PUBLIC COMPANY LIMITED	SET
RPH
บริษัท โรงพยาบาลราชพฤกษ์ จำกัด (มหาชน)	RATCHAPHRUEK HOSPITAL PUBLIC COMPANY LIMITED	SET
RS
บริษัท อาร์เอส จำกัด (มหาชน)	RS PUBLIC COMPANY LIMITED	SET
RSP
บริษัท ริช สปอร์ต จำกัด (มหาชน)	RICH SPORT PUBLIC COMPANY LIMITED	SET
RT
บริษัท ไร้ท์ทันเน็ลลิ่ง จำกัด (มหาชน)	RIGHT TUNNELLING PUBLIC COMPANY LIMITED	SET
S
บริษัท สิงห์ เอสเตท จำกัด (มหาชน)	SINGHA ESTATE PUBLIC COMPANY LIMITED	SET
S&J
บ.เอส แอนด์ เจ อินเตอร์เนชั่นแนล เอนเตอร์ไพรส์ จำกัด (มหาชน)	S & J INTERNATIONAL ENTERPRISES PUBLIC COMPANY LIMITED	SET
S11
บริษัท เอส 11 กรุ๊ป จำกัด (มหาชน)	S 11 GROUP PUBLIC COMPANY LIMITED	SET
SA
บริษัท ไซมิส แอสเสท จำกัด (มหาชน)	SIAMESE ASSET PUBLIC COMPANY LIMITED	SET
SABINA
บริษัท ซาบีน่า จำกัด (มหาชน)	SABINA PUBLIC COMPANY LIMITED	SET
SAFE
บริษัท เซฟ เฟอร์ทิลิตี้ กรุ๊ป จำกัด (มหาชน)	Safe Fertility Group Public Company Limited	SET
SAK
บริษัท ศักดิ์สยามลิสซิ่ง จำกัด (มหาชน)	SAKSIAM LEASING PUBLIC COMPANY LIMITED	SET
SAM
บริษัท สามชัย สตีล อินดัสทรี จำกัด (มหาชน)	SAMCHAI STEEL INDUSTRIES PUBLIC COMPANY LIMITED	SET
SAMART
บริษัท สามารถคอร์ปอเรชั่น จำกัด (มหาชน)	SAMART CORPORATION PUBLIC COMPANY LIMITED	SET
SAMCO
บริษัท สัมมากร จำกัด (มหาชน)	SAMMAKORN PUBLIC COMPANY LIMITED	SET
SAMTEL
บริษัท สามารถเทลคอม จำกัด (มหาชน)	SAMART TELCOMS PUBLIC COMPANY LIMITED	SET
SAPPE
บริษัท เซ็ปเป้ จำกัด (มหาชน)	SAPPE PUBLIC COMPANY LIMITED	SET
SAT
บริษัท สมบูรณ์ แอ๊ดวานซ์ เทคโนโลยี จำกัด (มหาชน)	SOMBOON ADVANCE TECHNOLOGY PUBLIC COMPANY LIMITED	SET
SAUCE
บริษัท ไทยเทพรส จำกัด (มหาชน)	THAITHEPAROS PUBLIC COMPANY LIMITED	SET
SAV
บริษัท สามารถ เอวิเอชั่น โซลูชั่นส์ จำกัด (มหาชน)	Samart Aviation Solutions Public Company Limited	SET
SAWAD
บริษัท ศรีสวัสดิ์ คอร์ปอเรชั่น จำกัด (มหาชน)	SRISAWAD CORPORATION PUBLIC COMPANY LIMITED	SET
SAWANG
บริษัท สว่างเอ็กซ์ปอร์ต จำกัด (มหาชน)	SAWANG EXPORT PUBLIC COMPANY LIMITED	SET
SC
บริษัท เอสซี แอสเสท คอร์ปอเรชั่น จำกัด (มหาชน)	SC ASSET CORPORATION PUBLIC COMPANY LIMITED	SET
SCAP
บริษัท ศรีสวัสดิ์ แคปปิตอล 1969 จำกัด (มหาชน)	SRISAWAD CAPITAL 1969 PUBLIC COMPANY LIMITED	SET
SCB
บริษัท เอสซีบี เอกซ์ จำกัด (มหาชน)	SCB X PUBLIC COMPANY LIMITED	SET
SCC
บริษัท ปูนซิเมนต์ไทย จำกัด (มหาชน)	THE SIAM CEMENT PUBLIC COMPANY LIMITED	SET
SCCC
บริษัท ปูนซีเมนต์นครหลวง จำกัด (มหาชน)	SIAM CITY CEMENT PUBLIC COMPANY LIMITED	SET
SCG
บริษัท ราชพัฒนา เอ็นเนอร์ยี จำกัด (มหาชน)	RATCH PATHANA ENERGY PUBLIC COMPANY LIMITED	SET
SCGD
บริษัท เอสซีจี เดคคอร์ จำกัด (มหาชน)	SCG DECOR PUBLIC COMPANY LIMITED	SET
SCGP
บริษัท เอสซีจี แพคเกจจิ้ง จำกัด (มหาชน)	SCG PACKAGING PUBLIC COMPANY LIMITED	SET
SCI
บริษัท เอสซีไอ อีเลคตริค จำกัด (มหาชน)	SCI ELECTRIC PUBLIC COMPANY LIMITED	SET
SCM
บริษัท ซัคเซสมอร์ บีอิ้งค์ จำกัด (มหาชน)	SUCCESSMORE BEING PUBLIC COMPANY LIMITED	SET
SCN
บริษัท สแกน อินเตอร์ จำกัด (มหาชน)	SCAN INTER PUBLIC COMPANY LIMITED	SET
SCP
บริษัท ทักษิณคอนกรีต จำกัด (มหาชน)	SOUTHERN CONCRETE PILE PUBLIC COMPANY LIMITED	SET
SDC
บริษัท สามารถ ดิจิตอล จำกัด (มหาชน)	SAMART DIGITAL PUBLIC COMPANY LIMITED	SET
SE
บริษัท สยามอีสต์ โซลูชั่น จำกัด (มหาชน)	SIAMEAST SOLUTIONS PUBLIC COMPANY LIMITED	SET
SEAFCO
บริษัท ซีฟโก้ จำกัด (มหาชน)	SEAFCO PUBLIC COMPANY LIMITED	SET
SEAOIL
บริษัท ซีออยล์ จำกัด (มหาชน)	SEA OIL PUBLIC COMPANY LIMITED	SET
SE-ED
บริษัท ซีเอ็ดยูเคชั่น จำกัด (มหาชน)	SE-EDUCATION PUBLIC COMPANY LIMITED	SET
SELIC
บริษัท ซีลิค คอร์พ จำกัด (มหาชน)	SELIC CORP PUBLIC COMPANY LIMITED	SET
SENA
บริษัท เสนาดีเวลลอปเม้นท์ จำกัด (มหาชน)	SENADEVELOPMENT PUBLIC COMPANY LIMITED	SET
SFLEX
บริษัท สตาร์เฟล็กซ์ จำกัด (มหาชน)	STARFLEX PUBLIC COMPANY LIMITED	SET
SGC
บริษัท เอสจี แคปปิตอล จำกัด (มหาชน)	SG Capital Public Company Limited	SET
SGP
บริษัท สยามแก๊ส แอนด์ ปิโตรเคมีคัลส์ จำกัด (มหาชน)	SIAMGAS AND PETROCHEMICALS PUBLIC COMPANY LIMITED	SET
SHANG
บริษัท แชงกรี-ลา โฮเต็ล จำกัด (มหาชน)	SHANGRI-LA HOTEL PUBLIC COMPANY LIMITED	SET
SHR
บริษัท เอส โฮเทล แอนด์ รีสอร์ท จำกัด (มหาชน)	S HOTELS AND RESORTS PUBLIC COMPANY LIMITED	SET
SIAM
บริษัท สยามสตีลอินเตอร์เนชั่นแนล จำกัด (มหาชน)	SIAM STEEL INTERNATIONAL PUBLIC COMPANY LIMITED	SET
SINGER
บริษัท ซิงเกอร์ประเทศไทย จำกัด (มหาชน)	SINGER THAILAND PUBLIC COMPANY LIMITED	SET
SINO
บริษัท ไซโน โลจิสติกส์ คอร์ปอเรชั่น จำกัด (มหาชน)	Sino Logistics Corporation Public Company Limited	SET
SIRI
บริษัท แสนสิริ จำกัด (มหาชน)	SANSIRI PUBLIC COMPANY LIMITED	SET
SIRIPRT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์สิริภิญโญ	Siripinyo Real Estate Investment Trust	SET
SIS
บริษัท เอสไอเอส ดิสทริบิวชั่น (ประเทศไทย) จำกัด (มหาชน)	SIS DISTRIBUTION (THAILAND) PUBLIC COMPANY LIMITED	SET
SISB
บริษัท เอสไอเอสบี จำกัด (มหาชน)	SISB PUBLIC COMPANY LIMITED	SET
SITHAI
บริษัท ศรีไทยซุปเปอร์แวร์ จำกัด (มหาชน)	SRITHAI SUPERWARE PUBLIC COMPANY LIMITED	SET
SJWD
บริษัท เอสซีจี เจดับเบิ้ลยูดี โลจิสติกส์ จำกัด (มหาชน)	SCGJWD LOGISTICS PUBLIC COMPANY LIMITED	SET
SKE
บริษัท สากล เอนเนอยี จำกัด (มหาชน)	SAKOL ENERGY PUBLIC COMPANY LIMITED	SET
SKN
บริษัท ส.กิจชัย เอ็นเตอร์ไพรส์ จำกัด (มหาชน)	S.KIJCHAI ENTERPRISE PUBLIC COMPANY LIMITED	SET
SKR
บริษัท ศิครินทร์ จำกัด (มหาชน)	SIKARIN PUBLIC COMPANY LIMITED	SET
SKY
บริษัท สกาย ไอซีที จำกัด (มหาชน)	SKY ICT PUBLIC COMPANY LIMITED	SET
SLP
บริษัท สาลี่ พริ้นท์ติ้ง จำกัด (มหาชน)	SALEE PRINTING PUBLIC COMPANY LIMITED	SET
SMIT
บริษัท สหมิตรเครื่องกล จำกัด (มหาชน)	SAHAMIT MACHINERY PUBLIC COMPANY LIMITED	SET
SMO
บริษัท กลุ่มสมอทอง จำกัด (มหาชน)	SMOTHONG GROUP PUBLIC COMPANY LIMITED	SET
SMPC
บริษัท สหมิตรถังแก๊ส จำกัด (มหาชน)	SAHAMITR PRESSURE CONTAINER PUBLIC COMPANY LIMITED	SET
SMT
บริษัท สตาร์ส ไมโครอิเล็กทรอนิกส์ (ประเทศไทย) จำกัด (มหาชน)	
STARS MICROELECTRONICS (THAILAND) PUBLIC COMPANY LIMITE...
SET
SNC
บริษัท เอส เอ็น ซี ฟอร์เมอร์ จำกัด (มหาชน)	SNC FORMER PUBLIC COMPANY LIMITED	SET
SNNP
บริษัท ศรีนานาพร มาร์เก็ตติ้ง จำกัด (มหาชน)	SRINANAPORN MARKETING PUBLIC COMPANY LIMITED	SET
SNP
บริษัท เอส แอนด์ พี ซินดิเคท จำกัด (มหาชน)	S & P SYNDICATE PUBLIC COMPANY LIMITED	SET
SNPS
บริษัท สเปเชี่ยลตี้ เนเชอรัล โปรดักส์ จำกัด (มหาชน)	Specialty Natural Products Public Company Limited	SET
SO
บริษัท สยามราชธานี จำกัด (มหาชน)	SIAMRAJATHANEE PUBLIC COMPANY LIMITED	SET
SOLAR
บริษัท โซลาร์ตรอน จำกัด (มหาชน)	SOLARTRON PUBLIC COMPANY LIMITED	SET
SORKON
บริษัท ส. ขอนแก่นฟู้ดส์ จำกัด (มหาชน)	S. KHONKAEN FOODS PUBLIC COMPANY LIMITED	SET
SPA
บริษัท สยามเวลเนสกรุ๊ป จำกัด (มหาชน)	SIAM WELLNESS GROUP PUBLIC COMPANY LIMITED	SET
SPACK
บริษัท เอส. แพ็ค แอนด์ พริ้นท์ จำกัด (มหาชน)	S. PACK & PRINT PUBLIC COMPANY LIMITED	SET
SPALI
บริษัท ศุภาลัย จำกัด (มหาชน)	SUPALAI PUBLIC COMPANY LIMITED	SET
SPC
บริษัท สหพัฒนพิบูล จำกัด (มหาชน)	SAHA PATHANAPIBUL PUBLIC COMPANY LIMITED	SET
SPCG
บริษัท เอสพีซีจี จำกัด (มหาชน)	SPCG PUBLIC COMPANY LIMITED	SET
SPG
บริษัท สยามภัณฑ์กรุ๊ป จำกัด (มหาชน)	THE SIAM PAN GROUP PUBLIC COMPANY LIMITED	SET
SPI
บริษัท สหพัฒนาอินเตอร์โฮลดิ้ง จำกัด (มหาชน)	SAHA PATHANA INTER-HOLDING PUBLIC COMPANY LIMITED	SET
SPRC
บริษัท สตาร์ ปิโตรเลียม รีไฟน์นิ่ง จำกัด (มหาชน)	STAR PETROLEUM REFINING PUBLIC COMPANY LIMITED	SET
SPREME
บริษัท สุพรีม ดิสทิบิวชั่น จำกัด (มหาชน)	Supreme Distribution Public Company Limited	SET
SPRIME
ทรัสต์เพื่อการลงทุนในสิทธิการเช่าอสังหาริมทรัพย์ เอส ไพรม์ โกรท	S PRIME GROWTH LEASEHOLD REAL ESTATE INVESTMENT TRUST	SET
SQ
บริษัท สหกลอิควิปเมนท์ จำกัด (มหาชน)	SAHAKOL EQUIPMENT PUBLIC COMPANY LIMITED	SET
SRICHA
บริษัท ศรีราชาคอนสตรัคชั่น จำกัด (มหาชน)	SRIRACHA CONSTRUCTION PUBLIC COMPANY LIMITED	SET
SRIPANWA
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์โรงแรมศรีพันวา	SRI PANWA HOSPITALITY REAL ESTATE INVESTMENT TRUST	SET
SSF
บริษัท สุรพลฟู้ดส์ จำกัด (มหาชน)	SURAPON FOODS PUBLIC COMPANY LIMITED	SET
SSP
บริษัท เสริมสร้าง พาวเวอร์ คอร์ปอเรชั่น จำกัด (มหาชน)	SERMSANG POWER CORPORATION PUBLIC COMPANY LIMITED	SET
SSPF
กองทุนรวมอสังหาริมทรัพย์ศาลาแอทสาทร	SALA @ SATHORN PROPERTY FUND	SET
SSSC
บริษัท ศูนย์บริการเหล็กสยาม จำกัด (มหาชน)	SIAM STEEL SERVICE CENTER PUBLIC COMPANY LIMITED	SET
SST
บริษัท ทรัพย์ศรีไทย จำกัด (มหาชน)	SUB SRI THAI PUBLIC COMPANY LIMITED	SET
SSTRT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์ทรัพย์ศรีไทย	SUB SRI THAI REAL ESTATE INVESTMENT TRUST	SET
STA
บริษัท ศรีตรังแอโกรอินดัสทรี จำกัด (มหาชน)	SRI TRANG AGRO-INDUSTRY PUBLIC COMPANY LIMITED	SET
STANLY
บริษัท ไทยสแตนเลย์การไฟฟ้า จำกัด (มหาชน)	THAI STANLEY ELECTRIC PUBLIC COMPANY LIMITED	SET
STARM
บริษัท สตาร์ มันนี่ จำกัด (มหาชน)	STAR MONEY PUBLIC COMPANY LIMITED	SET
STECH
บริษัท สยามเทคนิคคอนกรีต จำกัด (มหาชน)	SIAM TECHNIC CONCRETE PUBLIC COMPANY LIMITED	SET
STECON
บริษัท สเตคอน กรุ๊ป จำกัด (มหาชน)	STECON GROUP PUBLIC COMPANY LIMITED	SET
STELLA
บริษัท สเตลล่า เอ็กซ์ จำกัด (มหาชน)	STELLA X PUBLIC COMPANY LIMITED	SET
STGT
บริษัท ศรีตรังโกลฟส์ (ประเทศไทย) จำกัด (มหาชน)	SRI TRANG GLOVES (THAILAND) PUBLIC COMPANY LIMITED	SET
STI
บริษัท สโตนเฮ้นจ์ อินเตอร์ จำกัด (มหาชน)	STONEHENGE INTER PUBLIC COMPANY LIMITED	SET
STPI
บริษัท เอสทีพี แอนด์ ไอ จำกัด (มหาชน)	STP&I PUBLIC COMPANY LIMITED	SET
SUC
บริษัท สหยูเนี่ยน จำกัด (มหาชน)	SAHA-UNION PUBLIC COMPANY LIMITED	SET
SUN
บริษัท ซันสวีท จำกัด (มหาชน)	SUNSWEET PUBLIC COMPANY LIMITED	SET
SUPER
บริษัท ซุปเปอร์ เอนเนอร์ยี คอร์เปอเรชั่น จำกัด (มหาชน)	SUPER ENERGY CORPORATION PUBLIC COMPANY LIMITED	SET
SUPEREIF
กองทุนรวมโครงสร้างพื้นฐานโรงไฟฟ้า ซุปเปอร์ เอนเนอร์ยี	SUPER ENERGY POWER PLANT INFRASTRUCTURE FUND	SET
SUSCO
บริษัท ซัสโก้ จำกัด (มหาชน)	SUSCO PUBLIC COMPANY LIMITED	SET
SUTHA
บริษัท สุธากัญจน์ จำกัด (มหาชน)	GOLDEN LIME PUBLIC COMPANY LIMITED	SET
SVI
บริษัท เอสวีไอ จำกัด (มหาชน)	SVI PUBLIC COMPANY LIMITED	SET
SVOA
บริษัท เอสวีโอเอ จำกัด (มหาชน)	SVOA PUBLIC COMPANY LIMITED	SET
SVT
บริษัท ซันเวนดิ้ง เทคโนโลยี จำกัด (มหาชน)	SUN VENDING TECHNOLOGY PUBLIC COMPANY LIMITED	SET
SYMC
บริษัท ซิมโฟนี่ คอมมูนิเคชั่น จำกัด (มหาชน)	SYMPHONY COMMUNICATION PUBLIC COMPANY LIMITED	SET
SYNEX
บริษัท ซินเน็ค (ประเทศไทย) จำกัด (มหาชน)	SYNNEX (THAILAND) PUBLIC COMPANY LIMITED	SET
SYNTEC
บริษัท ซินเท็ค คอนสตรัคชั่น จำกัด (มหาชน)	SYNTEC CONSTRUCTION PUBLIC COMPANY LIMITED	SET
TAE
บริษัท ไทย อะโกร เอ็นเนอร์ยี่ จำกัด (มหาชน)	THAI AGRO ENERGY PUBLIC COMPANY LIMITED	SET
TAN
บริษัท ธนจิรา รีเทล คอร์ปอเรชั่น จำกัด (มหาชน)	Tanachira Retail Corporation Public Company Limited	SET
TASCO
บริษัท ทิปโก้แอสฟัลท์ จำกัด (มหาชน)	TIPCO ASPHALT PUBLIC COMPANY LIMITED	SET
TC
บริษัท ทรอปิคอลแคนนิ่ง (ประเทศไทย) จำกัด (มหาชน)	TROPICAL CANNING (THAILAND) PUBLIC COMPANY LIMITED	SET
TCAP
บริษัท ทุนธนชาต จำกัด (มหาชน)	THANACHART CAPITAL PUBLIC COMPANY LIMITED	SET
TCC
บริษัท ไทย แคปปิตอล คอร์ปอเรชั่น จำกัด (มหาชน)	THAI CAPITAL CORPORATION PUBLIC COMPANY LIMITED	SET
TCJ
บริษัท ที.ซี.เจ.เอเซีย จำกัด (มหาชน)	T.C.J. ASIA PUBLIC COMPANY LIMITED	SET
TCMC
บริษัท ทีซีเอ็ม คอร์ปอเรชั่น จำกัด (มหาชน)	TCM CORPORATION PUBLIC COMPANY LIMITED	SET
TCOAT
บริษัท อุตสาหกรรมผ้าเคลือบพลาสติกไทย จำกัด (มหาชน)	THAI COATING INDUSTRIAL PUBLIC COMPANY LIMITED	SET
TEAM
บริษัท ทีมพรีซิชั่น จำกัด (มหาชน)	TEAM PRECISION PUBLIC COMPANY LIMITED	SET
TEAMG
บริษัท ทีม คอนซัลติ้ง เอนจิเนียริ่ง แอนด์ แมเนจเมนท์ จำกัด (มหาชน)	
TEAM CONSULTING ENGINEERING AND MANAGEMENT PUBLIC COMPA...
SET
TEGH
บริษัท ไทยอีสเทิร์น กรุ๊ป โฮลดิ้งส์ จำกัด (มหาชน)	Thai Eastern Group Holdings Public Company Limited	SET
TEKA
บริษัท ฑีฆาก่อสร้าง จำกัด (มหาชน)	TEKA CONSTRUCTION PUBLIC COMPANY LIMITED	SET
TFFIF
กองทุนรวมโครงสร้างพื้นฐานเพื่ออนาคตประเทศไทย	THAILAND FUTURE FUND	SET
TFG
บริษัท ไทยฟู้ดส์ กรุ๊ป จำกัด (มหาชน)	THAIFOODS GROUP PUBLIC COMPANY LIMITED	SET
TFI
บริษัท ไทยฟิวเจอร์อินคอร์ปอเรชั่น จำกัด (มหาชน)	THAI FUTURE INCORPORATION PUBLIC COMPANY LIMITED	SET
TFM
บริษัท ไทยยูเนี่ยน ฟีดมิลล์ จำกัด (มหาชน)	THAI UNION FEEDMILL PUBLIC COMPANY LIMITED	SET
TFMAMA
บริษัท ไทยเพรซิเดนท์ฟูดส์ จำกัด (มหาชน)	THAI PRESIDENT FOODS PUBLIC COMPANY LIMITED	SET
TGE
บริษัท ท่าฉาง กรีน เอ็นเนอร์ยี่ จำกัด (มหาชน)	THACHANG GREEN ENERGY PUBLIC COMPANY LIMITED	SET
TGH
บริษัท ไทยกรุ๊ป โฮลดิ้งส์ จำกัด (มหาชน)	THAI GROUP HOLDINGS PUBLIC COMPANY LIMITED	SET
TGPRO
บริษัท ไทย-เยอรมัน โปรดักส์ จำกัด (มหาชน)	THAI-GERMAN PRODUCTS PUBLIC COMPANY LIMITED	SET
TH
บริษัท ตงฮั้ว โฮลดิ้ง จำกัด (มหาชน)	TONG HUA HOLDING PUBLIC COMPANY LIMITED	SET
THAI
บริษัท การบินไทย จำกัด (มหาชน)	THAI AIRWAYS INTERNATIONAL PUBLIC COMPANY LIMITED	SET
THANI
บริษัท ราชธานีลิสซิ่ง จำกัด (มหาชน)	RATCHTHANI LEASING PUBLIC COMPANY LIMITED	SET
THCOM
บริษัท ไทยคม จำกัด (มหาชน)	THAICOM PUBLIC COMPANY LIMITED	SET
THE
บริษัท เดอะ สตีล จำกัด (มหาชน)	THE STEEL PUBLIC COMPANY LIMITED	SET
THG
บริษัท ธนบุรี เฮลท์แคร์ กรุ๊ป จำกัด (มหาชน)	THONBURI HEALTHCARE GROUP PUBLIC COMPANY LIMITED	SET
THIP
บริษัท ทานตะวันอุตสาหกรรม จำกัด (มหาชน)	THANTAWAN INDUSTRY PUBLIC COMPANY LIMITED	SET
THRE
บริษัท ไทยรับประกันภัยต่อ จำกัด (มหาชน)	THAI REINSURANCE PUBLIC COMPANY LIMITED	SET
THREL
บริษัท ไทยรีประกันชีวิต จำกัด (มหาชน)	THAIRE LIFE ASSURANCE PUBLIC COMPANY LIMITED	SET
TIDLOR
บริษัท ติดล้อ โฮลดิ้งส์ จำกัด (มหาชน)	TIDLOR HOLDINGS PUBLIC COMPANY LIMITED	SET
TIF1
กองทุนรวมอสังหาริมทรัพย์ไทยอินดัสเตรียล 1	THAI INDUSTRIAL FUND 1	SET
TIPCO
บริษัท ทิปโก้ฟูดส์ จำกัด (มหาชน)	TIPCO FOODS PUBLIC COMPANY LIMITED	SET
TIPH
บริษัท ทิพย กรุ๊ป โฮลดิ้งส์ จำกัด (มหาชน)	DHIPAYA GROUP HOLDINGS PUBLIC COMPANY LIMITED	SET
TISCO
บริษัท ทิสโก้ไฟแนนเชียลกรุ๊ป จำกัด (มหาชน)	TISCO FINANCIAL GROUP PUBLIC COMPANY LIMITED	SET
TITLE
บริษัท ร่มโพธิ์ พร็อพเพอร์ตี้ จำกัด (มหาชน)	RHOM BHO PROPERTY PUBLIC COMPANY LIMITED	SET
TK
บริษัท ฐิติกร จำกัด (มหาชน)	THITIKORN PUBLIC COMPANY LIMITED	SET
TKC
บริษัท เทิร์นคีย์ คอมมูนิเคชั่น เซอร์วิส จำกัด (มหาชน)	TURNKEY COMMUNICATION SERVICES PUBLIC COMPANY LIMITED	SET
TKN
บริษัท เถ้าแก่น้อย ฟู๊ดแอนด์มาร์เก็ตติ้ง จำกัด (มหาชน)	TAOKAENOI FOOD & MARKETING PUBLIC COMPANY LIMITED	SET
TKS
บริษัท ที.เค.เอส. เทคโนโลยี จำกัด (มหาชน)	T.K.S. TECHNOLOGIES PUBLIC COMPANY LIMITED	SET
TKT
บริษัท ที.กรุงไทยอุตสาหกรรม จำกัด (มหาชน)	T.KRUNGTHAI INDUSTRIES PUBLIC COMPANY LIMITED	SET
TL
บริษัท เทคลีด เอ็นพีเอ็น จำกัด (มหาชน)	TECHLEAD NPN PUBLIC COMPANY LIMITED	SET
TLHPF
กองทุนรวมอสังหาริมทรัพย์ ไทยแลนด์ โฮสพีทาลิตี้	THAILAND HOSPITALITY PROPERTY FUND	SET
TLI
บริษัท ไทยประกันชีวิต จำกัด (มหาชน)	THAI LIFE INSURANCE PUBLIC COMPANY LIMITED	SET
TMAN
บริษัท ที.แมน ฟาร์มาซูติคอล จำกัด (มหาชน)	T.Man Pharmaceutical Public Company Limited	SET
TMD
บริษัท อุตสาหกรรมถังโลหะไทย จำกัด (มหาชน)	THAI METAL DRUM MANUFACTURING PUBLIC COMPANY LIMITED	SET
TMT
บริษัท ทีเอ็มที สตีล จำกัด (มหาชน)	TMT STEEL PUBLIC COMPANY LIMITED	SET
TNITY
บริษัท ทรีนีตี้ วัฒนา จำกัด (มหาชน)	TRINITY WATTHANA PUBLIC COMPANY LIMITED	SET
TNL
บริษัท ธนูลักษณ์ จำกัด (มหาชน)	THANULUX PUBLIC COMPANY LIMITED	SET
TNPC
บริษัท ไทยนามพลาสติกส์ จำกัด (มหาชน)	THAI NAM PLASTIC PUBLIC COMPANY LIMITED	SET
TNPF
กองทุนรวมอสังหาริมทรัพย์และสิทธิการเช่าตรีนิตี้	TRINITY FREEHOLD AND LEASEHOLD PROPERTY FUND	SET
TNR
บริษัท ไทยนิปปอนรับเบอร์อินดัสตรี้ จำกัด (มหาชน)	THAI NIPPON RUBBER INDUSTRY PUBLIC COMPANY LIMITED	SET
TOA
บริษัท ทีโอเอ เพ้นท์ (ประเทศไทย) จำกัด (มหาชน)	TOA PAINT (THAILAND) PUBLIC COMPANY LIMITED	SET
TOG
บริษัท ไทยออพติคอล กรุ๊ป จำกัด (มหาชน)	THAI OPTICAL GROUP PUBLIC COMPANY LIMITED	SET
TOP
บริษัท ไทยออยล์ จำกัด (มหาชน)	THAI OIL PUBLIC COMPANY LIMITED	SET
TOPP
บริษัท ไทย โอ.พี.พี. จำกัด (มหาชน)	THAI O.P.P. PUBLIC COMPANY LIMITED	SET
TPA
บริษัท ไทยโพลีอะคริลิค จำกัด (มหาชน)	THAI POLY ACRYLIC PUBLIC COMPANY LIMITED	SET
TPAC
บริษัท พลาสติค และหีบห่อไทย จำกัด (มหาชน)	THAI PLASPAC PUBLIC COMPANY LIMITED	SET
TPBI
บริษัท ทีพีบีไอ จำกัด (มหาชน)	TPBI PUBLIC COMPANY LIMITED	SET
TPCS
บริษัท ทีพีซีเอส จำกัด (มหาชน)	TPCS PUBLIC COMPANY LIMITED	SET
TPIPL
บริษัท ทีพีไอ โพลีน จำกัด (มหาชน)	TPI POLENE PUBLIC COMPANY LIMITED	SET
TPIPP
บริษัท ทีพีไอ โพลีน เพาเวอร์ จำกัด (มหาชน)	TPI POLENE POWER PUBLIC COMPANY LIMITED	SET
TPOLY
บริษัท ไทยโพลีคอนส์ จำกัด (มหาชน)	THAI POLYCONS PUBLIC COMPANY LIMITED	SET
TPP
บริษัท ไทยบรรจุภัณฑ์และการพิมพ์ จำกัด (มหาชน)	THAI PACKAGING & PRINTING PUBLIC COMPANY LIMITED	SET
TPRIME
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่าไทยแลนด์ ไพร์ม พร็อพเพอร์ตี้	
THAILAND PRIME PROPERTY FREEHOLD AND LEASEHOLD REAL EST...
SET
TQM
บริษัท ทีคิวเอ็ม อัลฟา จำกัด (มหาชน)	TQM ALPHA PUBLIC COMPANY LIMITED	SET
TR
บริษัท ไทยเรยอน จำกัด (มหาชน)	THAI RAYON PUBLIC COMPANY LIMITED	SET
TRC
บริษัท ทีอาร์ซี คอนสตรัคชั่น จำกัด (มหาชน)	TRC CONSTRUCTION PUBLIC COMPANY LIMITED	SET
TRITN
บริษัท ไทรทัน โฮลดิ้ง จำกัด (มหาชน)	TRITON HOLDING PUBLIC COMPANY LIMITED	SET
TRU
บริษัท ไทยรุ่งยูเนียนคาร์ จำกัด (มหาชน)	THAI RUNG UNION CAR PUBLIC COMPANY LIMITED	SET
TRUBB
บริษัท ไทยรับเบอร์ลาเท็คซ์กรุ๊ป จำกัด (มหาชน)	THAI RUBBER LATEX GROUP PUBLIC COMPANY LIMITED	SET
TRUE
บริษัท ทรู คอร์ปอเรชั่น จำกัด (มหาชน)	TRUE CORPORATION PUBLIC COMPANY LIMITED	SET
TSC
บริษัท ไทยสตีลเคเบิล จำกัด (มหาชน)	THAI STEEL CABLE PUBLIC COMPANY LIMITED	SET
TSE
บริษัท ไทย โซล่าร์ เอ็นเนอร์ยี่ จำกัด (มหาชน)	THAI SOLAR ENERGY PUBLIC COMPANY LIMITED	SET
TSI
บริษัท ไทยเศรษฐกิจประกันภัย จำกัด (มหาชน)	THE THAI SETAKIJ INSURANCE PUBLIC COMPANY LIMITED	SET
TSR
บริษัท ทีเอสอาร์ ลิฟวิ่ง โซลูชั่น จำกัด (มหาชน)	TSR LIVING SOLUTION PUBLIC COMPANY LIMITED	SET
TSTE
บริษัท ทีเอสทีอี จำกัด (มหาชน)	TSTE PUBLIC COMPANY LIMITED	SET
TSTH
บริษัท ทาทา สตีล (ประเทศไทย) จำกัด (มหาชน)	TATA STEEL (THAILAND) PUBLIC COMPANY LIMITED	SET
TTA
บริษัท โทรีเซนไทย เอเยนต์ซีส์ จำกัด (มหาชน)	THORESEN THAI AGENCIES PUBLIC COMPANY LIMITED	SET
TTB
ธนาคารทหารไทยธนชาต จำกัด (มหาชน)	TMBTHANACHART BANK PUBLIC COMPANY LIMITED	SET
TTCL
บริษัท ทีทีซีแอล จำกัด (มหาชน)	TTCL PUBLIC COMPANY LIMITED	SET
TTI
บริษัท โรงงานผ้าไทย จำกัด (มหาชน)	THAI TEXTILE INDUSTRY PUBLIC COMPANY LIMITED	SET
TTLPF
กองทุนรวมสิทธิการเช่าอสังหาริมทรัพย์ตลาดไท	TALAAD THAI LEASEHOLD PROPERTY FUND	SET
TTT
บริษัท โทเร เท็กซ์ไทล์ (ประเทศไทย) จำกัด (มหาชน)	TORAY TEXTILES (THAILAND) PUBLIC COMPANY LIMITED	SET
TTW
บริษัท ทีทีดับบลิว จำกัด (มหาชน)	TTW PUBLIC COMPANY LIMITED	SET
TU
บริษัท ไทยยูเนี่ยน กรุ๊ป จำกัด (มหาชน)	THAI UNION GROUP PUBLIC COMPANY LIMITED	SET
TU-PF
กองทุนรวมสิทธิการเช่าอสังหาริมทรัพย์ ที ยู โดม เรสซิเดนท์เชียล คอมเพล็กซ์	T.U. DOME RESIDENTIAL COMPLEX LEASEHOLD PROPERTY FUND	SET
TURBO
บริษัท เงินเทอร์โบ จำกัด (มหาชน)	Ngernturbo Public Company Limited	SET
TVH
บริษัท ไทยวิวัฒน์ โฮลดิ้งส์ จำกัด (มหาชน)	THAIVIVAT HOLDINGS PUBLIC COMPANY LIMITED	SET
TVO
บริษัท น้ำมันพืชไทย จำกัด (มหาชน)	THAI VEGETABLE OIL PUBLIC COMPANY LIMITED	SET
TWP
บริษัท ไทยไวร์โพรดัคท์ จำกัด (มหาชน)	THAI WIRE PRODUCTS PUBLIC COMPANY LIMITED	SET
TWPC
บริษัท ไทยวา จำกัด (มหาชน)	THAI WAH PUBLIC COMPANY LIMITED	SET
TWZ
บริษัท ทีดับบลิวแซด คอร์ปอเรชั่น จำกัด (มหาชน)	TWZ CORPORATION PUBLIC COMPANY LIMITED	SET
TYCN
บริษัทไทยคูน เวิลด์ไวด์ กรุ๊ป (ประเทศไทย) จำกัด (มหาชน)	TYCOONS WORLDWIDE GROUP (THAILAND) PUBLIC CO.,LTD.	SET
UAC
บริษัท ยูเอซี โกลบอล จำกัด (มหาชน)	UAC GLOBAL PUBLIC COMPANY LIMITED	SET
UBE
บริษัท อุบล ไบโอ เอทานอล จำกัด (มหาชน)	UBON BIO ETHANOL PUBLIC COMPANY LIMITED	SET
UMI
บริษัท สหโมเสคอุตสาหกรรม จำกัด (มหาชน)	THE UNION MOSAIC INDUSTRY PUBLIC COMPANY LIMITED	SET
UNIQ
บริษัท ยูนิค เอ็นจิเนียริ่ง แอนด์ คอนสตรัคชั่น จำกัด (มหาชน)	
UNIQUE ENGINEERING AND CONSTRUCTION PUBLIC COMPANY LIMI...
SET
UOBKH
บริษัทหลักทรัพย์ ยูโอบี เคย์เฮียน (ประเทศไทย) จำกัด (มหาชน)	
UOB KAY HIAN SECURITIES (THAILAND) PUBLIC COMPANY LIMIT...
SET
UP
บริษัท ยูเนี่ยนพลาสติก จำกัด (มหาชน)	UNION PLASTIC PUBLIC COMPANY LIMITED	SET
UPF
บริษัท ยูเนี่ยนไพโอเนียร์ จำกัด (มหาชน)	UNION PIONEER PUBLIC COMPANY LIMITED	SET
UPOIC
บริษัท สหอุตสาหกรรมน้ำมันปาล์ม จำกัด (มหาชน)	UNITED PALM OIL INDUSTRY PUBLIC COMPANY LIMITED	SET
UTP
บริษัท ยูไนเต็ด เปเปอร์ จำกัด (มหาชน)	UNITED PAPER PUBLIC COMPANY LIMITED	SET
UV
บริษัท ยูนิเวนเจอร์ จำกัด (มหาชน)	UNIVENTURES PUBLIC COMPANY LIMITED	SET
UVAN
บริษัท ยูนิวานิชน้ำมันปาล์ม จำกัด (มหาชน)	UNIVANICH PALM OIL PUBLIC COMPANY LIMITED	SET
VARO
บริษัท วโรปกรณ์ จำกัด (มหาชน)	VAROPAKORN PUBLIC COMPANY LIMITED	SET
VGI
บริษัท วีจีไอ จำกัด (มหาชน)	VGI PUBLIC COMPANY LIMITED	SET
VIBHA
บริษัท โรงพยาบาลวิภาวดี จำกัด (มหาชน)	VIBHAVADI MEDICAL CENTER PUBLIC COMPANY LIMITED	SET
VIH
บริษัท ศรีวิชัยเวชวิวัฒน์ จำกัด (มหาชน)	SRIVICHAIVEJVIVAT PUBLIC COMPANY LIMITED	SET
VNG
บริษัท วนชัย กรุ๊ป จำกัด (มหาชน)	VANACHAI GROUP PUBLIC COMPANY LIMITED	SET
VPO
บริษัท วิจิตรภัณฑ์ปาล์มออยล์ จำกัด (มหาชน)	VICHITBHAN PALMOIL PUBLIC COMPANY LIMITED	SET
VRANDA
บริษัท วีรันดา รีสอร์ท จำกัด (มหาชน)	VERANDA RESORT PUBLIC COMPANY LIMITED	SET
WACOAL
บริษัท ไทยวาโก้ จำกัด (มหาชน)	THAI WACOAL PUBLIC COMPANY LIMITED	SET
WAVE
บริษัท เวฟ เอกซ์โพเนนเชียล จำกัด (มหาชน)	WAVE EXPONENTIAL PUBLIC COMPANY LIMITED	SET
WFX
บริษัท เวิลด์เฟล็กซ์ จำกัด (มหาชน)	WORLD FLEX PUBLIC COMPANY LIMITED	SET
WGE
บริษัท เวล เกรด เอ็นจิเนียริ่ง จำกัด (มหาชน)	WELL GRADED ENGINEERING PUBLIC COMPANY LIMITED	SET
WHA
บริษัท ดับบลิวเอชเอ คอร์ปอเรชั่น จำกัด (มหาชน)	WHA CORPORATION PUBLIC COMPANY LIMITED	SET
WHABT
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่าดับบลิวเอชเอ บิสซิเนส คอมเพล็...
WHA BUSINESS COMPLEX FREEHOLD AND LEASEHOLD REAL ESTATE...
SET
WHAIR
ทรัสต์เพื่อการลงทุนในสิทธิการเช่าอสังหาริมทรัพย์ดับบลิวเอชเอ อินดัสเตรียล	WHA INDUSTRIAL LEASEHOLD REAL ESTATE INVESTMENT TRUST	SET
WHART
ทรัสต์เพื่อการลงทุนในอสังหาริมทรัพย์และสิทธิการเช่าดับบลิวเอชเอ พรีเมี่ยม โกรท	
WHA PREMIUM GROWTH FREEHOLD AND LEASEHOLD REAL ESTATE I...
SET
WHAUP
บริษัท ดับบลิวเอชเอ ยูทิลิตี้ส์ แอนด์ พาวเวอร์ จำกัด (มหาชน)	WHA UTILITIES AND POWER PUBLIC COMPANY LIMITED	SET
WICE
บริษัท ไวส์ โลจิสติกส์ จำกัด (มหาชน)	WICE LOGISTICS PUBLIC COMPANY LIMITED	SET
WIIK
บริษัท วิค จำกัด (มหาชน)	WIIK PUBLIC COMPANY LIMITED	SET
WIN
บริษัท สวนอุตสาหกรรม วินโคสท์ จำกัด (มหาชน)	WYNCOAST INDUSTRIAL PARK PUBLIC COMPANY LIMITED	SET
WINDOW
บริษัท วินโดว์ เอเชีย จำกัด (มหาชน)	Window Asia Public Company Limited	SET
WORK
บริษัท เวิร์คพอยท์ เอ็นเทอร์เทนเมนท์ จำกัด (มหาชน)	WORKPOINT ENTERTAINMENT PUBLIC COMPANY LIMITED	SET
WP
บริษัท ดับบลิวพี เอ็นเนอร์ยี่ จำกัด (มหาชน)	WP ENERGY PUBLIC COMPANY LIMITED	SET
WPH
บริษัท โรงพยาบาลวัฒนแพทย์ ตรัง จำกัด (มหาชน)	WATTANAPAT HOSPITAL TRANG PUBLIC COMPANY LIMITED	SET
WSOL
บริษัท ดับบลิว เอส โอ แอล จำกัด (มหาชน)	WSOL PUBLIC COMPANY LIMITED	SET
XBIO
บริษัท เอ็กซ์ ไบโอไซเอนซ์ จำกัด (มหาชน)	X BIOSCIENCE PUBLIC COMPANY LIMITED	SET
XPG
บริษัท เอ็กซ์สปริง แคปปิตอล จำกัด (มหาชน)	XSPRING CAPITAL PUBLIC COMPANY LIMITED	SET
XYZ
บริษัท อาร์เอสเอ็กซ์วายแซด จำกัด (มหาชน)	RSXYZ PUBLIC COMPANY LIMITED	SET
ZAA
บริษัท ซาเล็คต้า จำกัด (มหาชน)	ZALEKTA PUBLIC COMPANY LIMITED	SET
ZEN
บริษัท เซ็น คอร์ปอเรชั่น กรุ๊ป จำกัด (มหาชน)	ZEN CORPORATION GROUP PUBLIC COMPANY LIMITED	SET
```

### src/analyze.ts

```typescript
import YahooFinance from "yahoo-finance2";
import { SECClient, extractFinancialFacts, Financials } from "./secApi.js";
import { FormulaEngine, FormulaResult } from "./formulas.js";

const yahooFinance = new YahooFinance({ suppressNotices: ["yahooSurvey"] });

export type OutputFormat = "text" | "json" | "telegram";

function isThaiTicker(ticker: string): boolean {
  return ticker.toUpperCase().endsWith(".BK");
}

interface YahooFinanceData {
  price?: {
    regularMarketPrice?: number;
    regularMarketDayHigh?: number;
    regularMarketDayLow?: number;
    regularMarketVolume?: number;
  };
  summaryDetail?: {
    marketCap?: number;
    trailingPE?: number;
    forwardPE?: number;
    dividendRate?: number;
    dividendYield?: number;
    fiftyTwoWeekLow?: number;
    fiftyTwoWeekHigh?: number;
  };
  defaultKeyStatistics?: {
    bookValue?: number;
    priceToBook?: number;
    beta?: number;
    floatShares?: number;
    sharesOutstanding?: number;
    trailingEps?: number;
    forwardEps?: number;
  };
  financialData?: {
    currentPrice?: number;
    totalCash?: number;
    totalDebt?: number;
    quickRatio?: number;
    currentRatio?: number;
    totalRevenue?: number;
    returnOnAssets?: number;
    returnOnEquity?: number;
    freeCashflow?: number;
    operatingCashflow?: number;
    grossMargins?: number;
    ebitdaMargins?: number;
    operatingMargins?: number;
    profitMargins?: number;
    recommendationKey?: string;
    numberOfAnalystOpinions?: number;
    targetHighPrice?: number;
    targetLowPrice?: number;
    targetMeanPrice?: number;
  };
}

async function getYahooFinanceData(ticker: string): Promise<YahooFinanceData | null> {
  try {
    const result = await yahooFinance.quoteSummary(ticker, {
      modules: ["price", "summaryDetail", "defaultKeyStatistics", "financialData"],
    });
    return result as YahooFinanceData;
  } catch (e) {
    console.error(`Error fetching Yahoo Finance data for ${ticker}:`, e);
    return null;
  }
}

async function getYahooFinanceFcf(ticker: string): Promise<number | null> {
  try {
    const result = await yahooFinance.quoteSummary(ticker, {
      modules: ["financialData"],
    });
    return result.financialData?.freeCashflow ?? null;
  } catch (e) {
    return null;
  }
}

function analyzeThaiStock(data: YahooFinanceData, format: OutputFormat): string {
  const sd = data.summaryDetail || {};
  const dks = data.defaultKeyStatistics || {};
  const fd = data.financialData || {};

  const isBank = sd.marketCap && sd.marketCap > 1e12 && 
    (sd.marketCap / (fd.totalDebt || 1) > 2);

  const cashDebtRatio = (fd.totalCash && fd.totalDebt && fd.totalDebt > 0)
    ? (fd.totalCash / fd.totalDebt)
    : null;

  const metrics: Record<string, string> = {
    "Market Cap": sd.marketCap ? formatMarketCap(sd.marketCap) : "N/A",
    "P/E (Trailing)": sd.trailingPE ? sd.trailingPE.toFixed(2) : "N/A",
    "P/E (Forward)": sd.forwardPE ? sd.forwardPE.toFixed(2) : "N/A",
    "Dividend Yield": sd.dividendYield ? (sd.dividendYield * 100).toFixed(2) + "%" : "N/A",
    "Beta": dks.beta ? dks.beta.toFixed(2) : "N/A",
    "Book Value": dks.bookValue ? dks.bookValue.toFixed(2) : "N/A",
    "P/B": dks.priceToBook ? dks.priceToBook.toFixed(2) : "N/A",
    "Total Cash": fd.totalCash ? formatMarketCap(fd.totalCash) : "N/A",
    "Total Debt": fd.totalDebt ? formatMarketCap(fd.totalDebt) : "N/A",
    "Cash/Debt": cashDebtRatio ? cashDebtRatio.toFixed(2) + "x" : "N/A",
    "ROE": fd.returnOnEquity ? (fd.returnOnEquity * 100).toFixed(1) + "%" : "N/A",
    "ROA": fd.returnOnAssets ? (fd.returnOnAssets * 100).toFixed(1) + "%" : "N/A",
    "Operating Margin": fd.operatingMargins ? (fd.operatingMargins * 100).toFixed(1) + "%" : "N/A",
    "Profit Margin": fd.profitMargins ? (fd.profitMargins * 100).toFixed(1) + "%" : "N/A",
    "Analyst Rating": fd.recommendationKey ? fd.recommendationKey.toUpperCase() : "N/A",
    "Target Price": fd.targetMeanPrice ? fd.targetMeanPrice.toFixed(2) : "N/A",
    "52W Low": sd.fiftyTwoWeekLow ? sd.fiftyTwoWeekLow.toFixed(2) : "N/A",
    "52W High": sd.fiftyTwoWeekHigh ? sd.fiftyTwoWeekHigh.toFixed(2) : "N/A",
  };

  if (format === "json") {
    return JSON.stringify({ ticker: data.price?.regularMarketPrice, metrics }, null, 2);
  }

  const lines = [
    `📊 ${data.price?.regularMarketPrice ? `${data.price.regularMarketPrice.toFixed(2)} ` : ""}— Yahoo Finance Analysis\n`,
  ];

  const col1 = ["Market Cap", "P/E (Trailing)", "P/E (Forward)", "Dividend Yield", "Beta", "Book Value", "P/B"];
  const col2 = ["Total Cash", "Total Debt", "Cash/Debt", "ROE", "ROA", "Operating Margin", "Profit Margin"];
  const col3 = ["Analyst Rating", "Target Price", "52W Low", "52W High"];

  lines.push("Key Metrics:\n");
  for (let i = 0; i < Math.max(col1.length, col2.length, col3.length); i++) {
    const c1 = col1[i] ? `${col1[i]}: ${metrics[col1[i] as keyof typeof metrics]}` : "";
    const c2 = col2[i] ? `${col2[i]}: ${metrics[col2[i] as keyof typeof metrics]}` : "";
    const c3 = col3[i] ? `${col3[i]}: ${metrics[col3[i] as keyof typeof metrics]}` : "";
    const line = [c1, c2, c3].filter(Boolean).join("  |  ");
    if (line) lines.push(`  ${line}`);
  }

  if (fd.recommendationKey) {
    let rating = "";
    switch (fd.recommendationKey) {
      case "strongBuy": rating = "💚 Strong Buy"; break;
      case "buy": rating = "🟢 Buy"; break;
      case "hold": rating = "🟡 Hold"; break;
      case "sell": rating = "🔴 Sell"; break;
      case "strongSell": rating = "💔 Strong Sell"; break;
      default: rating = fd.recommendationKey;
    }
    lines.push(`\nAnalyst Consensus: ${rating}`);
  }

  return lines.join("\n");
}

function formatMarketCap(value: number): string {
  if (value >= 1e12) return (value / 1e12).toFixed(2) + "T";
  if (value >= 1e9) return (value / 1e9).toFixed(2) + "B";
  if (value >= 1e6) return (value / 1e6).toFixed(2) + "M";
  return value.toString();
}

export async function analyzeStock(
  ticker: string,
  format: OutputFormat = "text"
): Promise<string> {
  console.log(`📊 Analyzing ${ticker}...`);

  if (isThaiTicker(ticker)) {
    console.log("  Using Yahoo Finance data (Thai market)");
    const yfData = await getYahooFinanceData(ticker);
    if (!yfData) {
      return `❌ Could not fetch data for ${ticker}`;
    }
    return analyzeThaiStock(yfData, format);
  }

  const secClient = new SECClient();
  const cik = await secClient.resolveTickerToCik(ticker);

  if (!cik) {
    return `❌ Could not find CIK for ticker ${ticker}`;
  }

  const companyFacts = await secClient.getCompanyFacts(cik);

  if (!companyFacts) {
    return `❌ Could not fetch SEC data for ${ticker}`;
  }

  const financials = extractFinancialFacts(companyFacts);

  if (!financials || Object.keys(financials).length === 0) {
    return `❌ Could not extract financial data for ${ticker}`;
  }

  const yfFcf = await getYahooFinanceFcf(ticker);
  if (yfFcf !== null) {
    financials["FreeCashFlow"] = {
      value: yfFcf,
      end_date: "",
      form: "",
    };
  }

  const engine = new FormulaEngine(financials);
  const results = engine.evaluateAll();
  const score = engine.getScore();

  secClient.close();

  if (format === "json") {
    return JSON.stringify(
      {
        ticker,
        score,
        results: results.map((r) => ({
          name: r.name,
          status: r.status,
          value: r.value,
          target: r.target,
          message: r.message,
        })),
      },
      null,
      2
    );
  }

  if (format === "telegram") {
    const lines = [`📊 ${ticker} — Buffett Analysis`, `Score: ${score}/10 formulas passed\n`];

    const passed = results.filter((r) => r.status === "PASS");
    const failed = results.filter((r) => r.status === "FAIL");

    if (passed.length > 0) {
      lines.push("✅ Strengths:");
      for (let i = 0; i < Math.min(5, passed.length); i++) {
        lines.push(`  • ${passed[i].name}: ${passed[i].message}`);
      }
      if (passed.length > 5) {
        lines.push(`  +${passed.length - 5} more`);
      }
    }

    if (failed.length > 0) {
      lines.push("\n❌ Concerns:");
      for (let i = 0; i < Math.min(3, failed.length); i++) {
        lines.push(`  • ${failed[i].name}: ${failed[i].message}`);
      }
      if (failed.length > 3) {
        lines.push(`  +${failed.length - 3} more`);
      }
    }

    let verdict: string;
    if (score >= 8) {
      verdict = "Exceptional quality ✨";
    } else if (score >= 6) {
      verdict = "Good quality overall 👍";
    } else if (score >= 4) {
      verdict = "Moderate quality - mixed signals ⚠️";
    } else {
      verdict = "Weak fundamentals ❌";
    }

    lines.push(`\nVerdict: ${verdict}`);

    return lines.join("\n");
  }

  const lines = [
    `📊 ${ticker} — Buffett Analysis`,
    `Score: ${score}/10 formulas passed\n`,
    "Results:",
  ];

  for (const r of results) {
    const symbol = r.status === "PASS" ? "✅" : "❌";
    lines.push(
      `  ${symbol} ${r.name}: ${r.message} (Target: ${r.target})`
    );
  }

  return lines.join("\n");
}

async function main() {
  const args = process.argv.slice(2);
  let ticker = "";
  let format: OutputFormat = "text";

  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--format" && i + 1 < args.length) {
      format = args[i + 1] as OutputFormat;
      i++;
    } else if (!ticker) {
      ticker = args[i];
    }
  }

  if (!ticker) {
    console.error("Usage: bun run src/analyze.ts <ticker> [--format text|json|telegram]");
    process.exit(1);
  }

  const result = await analyzeStock(ticker, format);
  console.log(result);
}

if (import.meta.main) {
  main().catch(console.error);
}
```

### src/compoundingMachine.ts

```typescript
import YahooFinance from "yahoo-finance2";
import initSqlJs, { Database as SqlJsDatabase } from "sql.js";
import { existsSync, readFileSync, writeFileSync } from "fs";
import { getTickers, Market } from "./tickers.js";

type OutputFormat = "text" | "json";

interface AnnualFinancialPoint {
  date: string;
  totalRevenue?: number;
  netIncome?: number;
  dilutedEPS?: number;
  basicEPS?: number;
  dilutedAverageShares?: number;
}

interface AnnualBalanceSheetPoint {
  date: string;
  stockholdersEquity?: number;
  longTermDebt?: number;
  longTermDebtAndCapitalLeaseObligation?: number;
  totalDebt?: number;
  cashAndCashEquivalents?: number;
  cashCashEquivalentsAndShortTermInvestments?: number;
}

interface AnnualCashFlowPoint {
  date: string;
  operatingCashFlow?: number;
  capitalExpenditure?: number;
  freeCashFlow?: number;
}

interface QuarterlySharesPoint {
  date: string;
  ordinarySharesNumber?: number;
  shareIssued?: number;
}

interface YieldYearPoint {
  year: number;
  yield: number;
}

interface TickerSnapshot {
  schemaVersion: number;
  ticker: string;
  annualFinancials: AnnualFinancialPoint[];
  annualBalanceSheet: AnnualBalanceSheetPoint[];
  annualCashFlow: AnnualCashFlowPoint[];
  quarterlyShares: QuarterlySharesPoint[];
  operatingMargins?: number;
  dividendYield?: number;
  sharesOutstanding?: number;
  currentPrice?: number;
  marketCap?: number;
  yearlyDividendYields: YieldYearPoint[];
}

interface GrowthStats {
  positiveCount: number;
  intervals: number;
  cagrPercent?: number;
}

interface DcfResult {
  intrinsicValuePerShare?: number;
  upsidePercent?: number;
}

interface CompounderRow {
  ticker: string;
  revenueGrowth: GrowthStats;
  netIncomeGrowth: GrowthStats;
  epsGrowth: GrowthStats;
  roicPercent?: number;
  latestFcf?: number;
  fcfGrowthPercent?: number;
  sharesChange3yPercent?: number;
  operatingMarginPercent?: number;
  currentYieldPercent?: number;
  avgYield5yPercent?: number;
  yieldVs5yAvgPercent?: number;
  dcfIntrinsicValuePerShare?: number;
  dcfUpsidePercent?: number;
  carlsonQualityScore: number;
}

interface CliOptions {
  market: Market;
  tickers?: string[];
  maxTickers?: number;
  topN: number;
  concurrency: number;
  format: OutputFormat;
  dbPath: string;
  ttlDays: number;
  minRoic: number;
  minOperatingMargin: number;
  minBuybackPercent: number;
  showRejected: boolean;
}

interface FilterEvaluation {
  pass: boolean;
  revenuePass: boolean;
  netIncomePass: boolean;
  roicPass: boolean;
  buybackPass: boolean;
  marginPass: boolean;
  revenueRequired: number;
  netIncomeRequired: number;
}

interface RawFundamentalsPoint {
  date?: Date | number | string;
  TYPE?: string;
  totalRevenue?: number;
  operatingRevenue?: number;
  netIncome?: number;
  netIncomeCommonStockholders?: number;
  dilutedEPS?: number;
  basicEPS?: number;
  dilutedAverageShares?: number;
  stockholdersEquity?: number;
  longTermDebt?: number;
  longTermDebtAndCapitalLeaseObligation?: number;
  totalDebt?: number;
  cashAndCashEquivalents?: number;
  cashCashEquivalentsAndShortTermInvestments?: number;
  operatingCashFlow?: number;
  capitalExpenditure?: number;
  freeCashFlow?: number;
  ordinarySharesNumber?: number;
  shareIssued?: number;
}

interface QuoteSummarySubset {
  financialData?: {
    operatingMargins?: number;
    currentPrice?: number;
  };
  defaultKeyStatistics?: {
    sharesOutstanding?: number;
  };
  summaryDetail?: {
    dividendYield?: number;
    marketCap?: number;
  };
  price?: {
    regularMarketPrice?: number;
  };
}

interface HistoricalPoint {
  date?: Date;
  close?: number;
  dividends?: number;
}

let sqlPromise: ReturnType<typeof initSqlJs> | null = null;

async function getSql(): Promise<ReturnType<typeof initSqlJs>> {
  if (!sqlPromise) {
    sqlPromise = initSqlJs();
  }
  return sqlPromise;
}

class CompounderDataCache {
  private db: SqlJsDatabase | null = null;
  private initialized = false;
  private initPromise: Promise<void> | null = null;
  private ttlMs: number;

  constructor(private dbPath: string, ttlDays: number) {
    this.ttlMs = ttlDays * 24 * 60 * 60 * 1000;
    this.initPromise = this.init();
  }

  private async init(): Promise<void> {
    if (this.initialized) return;
    const SQL = await getSql();

    if (existsSync(this.dbPath)) {
      const buffer = readFileSync(this.dbPath);
      this.db = new SQL.Database(buffer);
    } else {
      this.db = new SQL.Database();
    }

    this.db.run(`
      CREATE TABLE IF NOT EXISTS compounder_data (
        ticker TEXT PRIMARY KEY,
        payload_json TEXT NOT NULL,
        fetched_at TEXT NOT NULL
      )
    `);

    this.initialized = true;
  }

  private async ensureInitialized(): Promise<void> {
    if (!this.initialized && this.initPromise) {
      await this.initPromise;
    }
  }

  async get(ticker: string): Promise<TickerSnapshot | null> {
    await this.ensureInitialized();
    if (!this.db) return null;

    const stmt = this.db.prepare(
      "SELECT payload_json, fetched_at FROM compounder_data WHERE ticker = ?"
    );
    stmt.bind([ticker]);

    try {
      if (!stmt.step()) return null;
      const row = stmt.getAsObject() as { payload_json: string; fetched_at: string };
      const age = Date.now() - new Date(row.fetched_at).getTime();
      if (age > this.ttlMs) return null;
      return JSON.parse(row.payload_json) as TickerSnapshot;
    } finally {
      stmt.free();
    }
  }

  async set(ticker: string, snapshot: TickerSnapshot): Promise<void> {
    await this.ensureInitialized();
    if (!this.db) return;

    this.db.run(
      `INSERT OR REPLACE INTO compounder_data (ticker, payload_json, fetched_at)
       VALUES (?, ?, ?)`,
      [ticker, JSON.stringify(snapshot), new Date().toISOString()]
    );
    this.save();
  }

  close(): void {
    if (!this.db) return;
    this.save();
    this.db.close();
    this.db = null;
  }

  private save(): void {
    if (!this.db) return;
    const data = this.db.export();
    const buffer = Buffer.from(data);
    writeFileSync(this.dbPath, buffer);
  }
}

class StockDataFetcher {
  private yahooFinance = new YahooFinance({
    suppressNotices: ["yahooSurvey", "ripHistorical"],
    validation: { logErrors: false, logOptionsErrors: false },
    logger: {
      info: () => {},
      warn: () => {},
      error: () => {},
      debug: () => {},
      dir: () => {},
    },
  });
  private cache: CompounderDataCache;

  constructor(
    dbPath: string,
    ttlDays: number,
    private requestDelayMs: number = 250,
    private maxRetries: number = 4
  ) {
    this.cache = new CompounderDataCache(dbPath, ttlDays);
  }

  async close(): Promise<void> {
    this.cache.close();
  }

  async fetchTickerSnapshot(ticker: string): Promise<TickerSnapshot | null> {
    const cached = await this.cache.get(ticker);
    if (cached && cached.schemaVersion === 1) return cached;

    const snapshot = await this.fetchWithRetry(ticker);
    if (snapshot) {
      await this.cache.set(ticker, snapshot);
    }
    return snapshot;
  }

  private async fetchWithRetry(ticker: string): Promise<TickerSnapshot | null> {
    let attempt = 0;
    while (attempt <= this.maxRetries) {
      try {
        const data = await this.fetchFromApi(ticker);
        return data;
      } catch (error) {
        const message = error instanceof Error ? error.message : String(error);
        const isLast = attempt >= this.maxRetries;
        if (isLast) {
          console.error(`  ${ticker}: failed after retries (${message})`);
          return null;
        }
        const backoff = Math.round(
          this.requestDelayMs * Math.pow(2, attempt) + Math.random() * 250
        );
        await sleep(backoff);
      }
      attempt++;
    }
    return null;
  }

  private async fetchFromApi(ticker: string): Promise<TickerSnapshot> {
    const period1 = new Date();
    period1.setFullYear(period1.getFullYear() - 8);

    const quoteSummaryPromise = this.yahooFinance.quoteSummary(
      ticker,
      {
        modules: ["financialData", "defaultKeyStatistics", "summaryDetail", "price"],
      },
      { validateResult: false }
    ) as Promise<QuoteSummarySubset>;

    const annualFinancialsPromise = this.yahooFinance.fundamentalsTimeSeries(
      ticker,
      { period1, type: "annual", module: "financials" },
      { validateResult: false }
    ) as Promise<RawFundamentalsPoint[]>;

    const annualBalanceSheetPromise = this.yahooFinance.fundamentalsTimeSeries(
      ticker,
      { period1, type: "annual", module: "balance-sheet" },
      { validateResult: false }
    ) as Promise<RawFundamentalsPoint[]>;

    const annualCashFlowPromise = this.yahooFinance.fundamentalsTimeSeries(
      ticker,
      { period1, type: "annual", module: "cash-flow" },
      { validateResult: false }
    ) as Promise<RawFundamentalsPoint[]>;

    const quarterlyBalanceSheetPromise = this.yahooFinance.fundamentalsTimeSeries(
      ticker,
      { period1, type: "quarterly", module: "balance-sheet" },
      { validateResult: false }
    ) as Promise<RawFundamentalsPoint[]>;

    const historyPromise = this.yahooFinance.historical(ticker, {
      period1,
      period2: new Date(),
      interval: "1d",
    }) as Promise<HistoricalPoint[]>;

    await sleep(this.requestDelayMs);
    const [
      quoteSummary,
      annualFinancialsRaw,
      annualBalanceSheetRaw,
      annualCashFlowRaw,
      quarterlyBalanceSheetRaw,
      history,
    ] = await Promise.all([
      quoteSummaryPromise,
      annualFinancialsPromise,
      annualBalanceSheetPromise,
      annualCashFlowPromise,
      quarterlyBalanceSheetPromise,
      historyPromise,
    ]);

    const annualFinancials = toAnnualFinancialPoints(annualFinancialsRaw);
    const annualBalanceSheet = toAnnualBalanceSheetPoints(annualBalanceSheetRaw);
    const annualCashFlow = toAnnualCashFlowPoints(annualCashFlowRaw);
    const quarterlyShares = toQuarterlySharesPoints(quarterlyBalanceSheetRaw);
    const yearlyDividendYields = computeYearlyDividendYields(history);

    const operatingMargins = toNumber(quoteSummary.financialData?.operatingMargins);
    const dividendYield = toNumber(quoteSummary.summaryDetail?.dividendYield);
    const sharesOutstanding = toNumber(
      quoteSummary.defaultKeyStatistics?.sharesOutstanding
    );
    const currentPrice =
      toNumber(quoteSummary.price?.regularMarketPrice) ??
      toNumber(quoteSummary.financialData?.currentPrice);
    const marketCap = toNumber(quoteSummary.summaryDetail?.marketCap);

    return {
      schemaVersion: 1,
      ticker,
      annualFinancials,
      annualBalanceSheet,
      annualCashFlow,
      quarterlyShares,
      operatingMargins,
      dividendYield,
      sharesOutstanding,
      currentPrice,
      marketCap,
      yearlyDividendYields,
    };
  }
}

function normalizeDate(value: Date | number | string | undefined): string | null {
  if (!value) return null;
  if (value instanceof Date) {
    if (Number.isNaN(value.getTime())) return null;
    return value.toISOString().slice(0, 10);
  }
  if (typeof value === "number") {
    const millis = value > 1_000_000_000_000 ? value : value * 1000;
    const date = new Date(millis);
    if (Number.isNaN(date.getTime())) return null;
    return date.toISOString().slice(0, 10);
  }
  const parsed = new Date(value);
  if (Number.isNaN(parsed.getTime())) return null;
  return parsed.toISOString().slice(0, 10);
}

function toNumber(value: unknown): number | undefined {
  if (typeof value === "number" && Number.isFinite(value)) {
    return value;
  }
  return undefined;
}

function sortByDateAsc<T extends { date: string }>(rows: T[]): T[] {
  return rows.sort((a, b) => a.date.localeCompare(b.date));
}

function dedupeByDate<T extends { date: string }>(rows: T[]): T[] {
  const map = new Map<string, T>();
  for (const row of rows) {
    map.set(row.date, row);
  }
  return sortByDateAsc(Array.from(map.values()));
}

function toAnnualFinancialPoints(raw: RawFundamentalsPoint[]): AnnualFinancialPoint[] {
  const points: AnnualFinancialPoint[] = [];
  for (const row of raw) {
    const date = normalizeDate(row.date);
    if (!date) continue;

    const totalRevenue = toNumber(row.totalRevenue) ?? toNumber(row.operatingRevenue);
    const netIncome =
      toNumber(row.netIncomeCommonStockholders) ?? toNumber(row.netIncome);
    const dilutedEPS = toNumber(row.dilutedEPS);
    const basicEPS = toNumber(row.basicEPS);
    const dilutedAverageShares = toNumber(row.dilutedAverageShares);

    if (
      totalRevenue === undefined &&
      netIncome === undefined &&
      dilutedEPS === undefined &&
      basicEPS === undefined &&
      dilutedAverageShares === undefined
    ) {
      continue;
    }

    points.push({
      date,
      totalRevenue,
      netIncome,
      dilutedEPS,
      basicEPS,
      dilutedAverageShares,
    });
  }
  return dedupeByDate(points);
}

function toAnnualBalanceSheetPoints(raw: RawFundamentalsPoint[]): AnnualBalanceSheetPoint[] {
  const points: AnnualBalanceSheetPoint[] = [];
  for (const row of raw) {
    const date = normalizeDate(row.date);
    if (!date) continue;

    const stockholdersEquity = toNumber(row.stockholdersEquity);
    const longTermDebt = toNumber(row.longTermDebt);
    const longTermDebtAndCapitalLeaseObligation = toNumber(
      row.longTermDebtAndCapitalLeaseObligation
    );
    const totalDebt = toNumber(row.totalDebt);
    const cashAndCashEquivalents = toNumber(row.cashAndCashEquivalents);
    const cashCashEquivalentsAndShortTermInvestments = toNumber(
      row.cashCashEquivalentsAndShortTermInvestments
    );

    if (
      stockholdersEquity === undefined &&
      longTermDebt === undefined &&
      longTermDebtAndCapitalLeaseObligation === undefined &&
      totalDebt === undefined &&
      cashAndCashEquivalents === undefined &&
      cashCashEquivalentsAndShortTermInvestments === undefined
    ) {
      continue;
    }

    points.push({
      date,
      stockholdersEquity,
      longTermDebt,
      longTermDebtAndCapitalLeaseObligation,
      totalDebt,
      cashAndCashEquivalents,
      cashCashEquivalentsAndShortTermInvestments,
    });
  }
  return dedupeByDate(points);
}

function toAnnualCashFlowPoints(raw: RawFundamentalsPoint[]): AnnualCashFlowPoint[] {
  const points: AnnualCashFlowPoint[] = [];
  for (const row of raw) {
    const date = normalizeDate(row.date);
    if (!date) continue;

    const operatingCashFlow = toNumber(row.operatingCashFlow);
    const capitalExpenditure = toNumber(row.capitalExpenditure);
    const freeCashFlow = toNumber(row.freeCashFlow);
    if (
      operatingCashFlow === undefined &&
      capitalExpenditure === undefined &&
      freeCashFlow === undefined
    ) {
      continue;
    }

    points.push({
      date,
      operatingCashFlow,
      capitalExpenditure,
      freeCashFlow,
    });
  }
  return dedupeByDate(points);
}

function toQuarterlySharesPoints(raw: RawFundamentalsPoint[]): QuarterlySharesPoint[] {
  const points: QuarterlySharesPoint[] = [];
  for (const row of raw) {
    const date = normalizeDate(row.date);
    if (!date) continue;
    const ordinarySharesNumber = toNumber(row.ordinarySharesNumber);
    const shareIssued = toNumber(row.shareIssued);
    if (ordinarySharesNumber === undefined && shareIssued === undefined) {
      continue;
    }
    points.push({
      date,
      ordinarySharesNumber,
      shareIssued,
    });
  }
  return dedupeByDate(points);
}

function computeYearlyDividendYields(history: HistoricalPoint[]): YieldYearPoint[] {
  const byYear = new Map<number, { closeSum: number; closeCount: number; divSum: number }>();
  for (const item of history) {
    if (!(item.date instanceof Date) || Number.isNaN(item.date.getTime())) continue;
    const year = item.date.getUTCFullYear();
    const close = toNumber(item.close);
    const dividends = toNumber(item.dividends) ?? 0;
    if (!byYear.has(year)) {
      byYear.set(year, { closeSum: 0, closeCount: 0, divSum: 0 });
    }
    const row = byYear.get(year);
    if (!row) continue;
    if (close && close > 0) {
      row.closeSum += close;
      row.closeCount += 1;
    }
    row.divSum += dividends;
  }

  const result: YieldYearPoint[] = [];
  for (const [year, row] of byYear.entries()) {
    if (row.closeCount === 0) continue;
    const avgPrice = row.closeSum / row.closeCount;
    if (avgPrice <= 0) continue;
    result.push({ year, yield: row.divSum / avgPrice });
  }
  result.sort((a, b) => a.year - b.year);
  return result.slice(-5);
}

function growthStats(values: number[]): GrowthStats {
  if (values.length < 2) {
    return { positiveCount: 0, intervals: 0 };
  }

  const intervals = values.length - 1;
  let positiveCount = 0;
  for (let i = 1; i < values.length; i++) {
    if (values[i] > values[i - 1]) {
      positiveCount += 1;
    }
  }

  let cagrPercent: number | undefined;
  const first = values[0];
  const last = values[values.length - 1];
  if (first > 0 && last > 0 && intervals > 0) {
    cagrPercent = (Math.pow(last / first, 1 / intervals) - 1) * 100;
  }

  return { positiveCount, intervals, cagrPercent };
}

function computeRoicPercent(snapshot: TickerSnapshot): number | undefined {
  const latestBalance = snapshot.annualBalanceSheet[snapshot.annualBalanceSheet.length - 1];
  const latestNetIncome =
    snapshot.annualFinancials[snapshot.annualFinancials.length - 1]?.netIncome;
  if (!latestBalance || latestNetIncome === undefined) return undefined;

  const equity = latestBalance.stockholdersEquity;
  const debt =
    latestBalance.longTermDebtAndCapitalLeaseObligation ??
    latestBalance.longTermDebt ??
    latestBalance.totalDebt ??
    0;
  const cash =
    latestBalance.cashCashEquivalentsAndShortTermInvestments ??
    latestBalance.cashAndCashEquivalents ??
    0;

  if (equity === undefined) return undefined;

  const investedCapital = equity + debt - cash;
  if (!Number.isFinite(investedCapital) || investedCapital <= 0) return undefined;

  return (latestNetIncome / investedCapital) * 100;
}

function computeAnnualFcfSeries(snapshot: TickerSnapshot): number[] {
  const values: number[] = [];
  for (const row of snapshot.annualCashFlow) {
    const fcfFromField = row.freeCashFlow;
    if (fcfFromField !== undefined && Number.isFinite(fcfFromField)) {
      values.push(fcfFromField);
      continue;
    }
    if (row.operatingCashFlow === undefined || row.capitalExpenditure === undefined) {
      continue;
    }
    const capex = row.capitalExpenditure;
    const computed = capex < 0 ? row.operatingCashFlow + capex : row.operatingCashFlow - capex;
    values.push(computed);
  }
  return values;
}

function computeSharesChange3y(snapshot: TickerSnapshot): number | undefined {
  const quarterlySeries = snapshot.quarterlyShares
    .map((q) => q.ordinarySharesNumber ?? q.shareIssued)
    .filter((v): v is number => v !== undefined && Number.isFinite(v) && v > 0);

  if (quarterlySeries.length >= 13) {
    const latest = quarterlySeries[quarterlySeries.length - 1];
    const threeYearsAgo = quarterlySeries[quarterlySeries.length - 13];
    if (threeYearsAgo > 0) {
      return ((latest / threeYearsAgo) - 1) * 100;
    }
  }

  const annualShareSeries = snapshot.annualFinancials
    .map((f) => f.dilutedAverageShares)
    .filter((v): v is number => v !== undefined && Number.isFinite(v) && v > 0);

  if (annualShareSeries.length >= 4) {
    const latest = annualShareSeries[annualShareSeries.length - 1];
    const threeYearsAgo = annualShareSeries[annualShareSeries.length - 4];
    if (threeYearsAgo > 0) {
      return ((latest / threeYearsAgo) - 1) * 100;
    }
  }

  return undefined;
}

function computeOperatingMarginPercent(snapshot: TickerSnapshot): number | undefined {
  const value = snapshot.operatingMargins;
  if (value === undefined) return undefined;
  return value <= 1 ? value * 100 : value;
}

function computeYieldMetrics(snapshot: TickerSnapshot): {
  currentYieldPercent?: number;
  avgYield5yPercent?: number;
  yieldVs5yAvgPercent?: number;
} {
  const currentYieldPercent =
    snapshot.dividendYield !== undefined
      ? (snapshot.dividendYield <= 1 ? snapshot.dividendYield * 100 : snapshot.dividendYield)
      : undefined;

  const yields = snapshot.yearlyDividendYields.map((x) => x.yield).filter((x) => x >= 0);
  const avgYield = yields.length > 0 ? yields.reduce((a, b) => a + b, 0) / yields.length : undefined;
  const avgYield5yPercent = avgYield !== undefined ? avgYield * 100 : undefined;

  const yieldVs5yAvgPercent =
    currentYieldPercent !== undefined && avgYield5yPercent !== undefined
      ? currentYieldPercent - avgYield5yPercent
      : undefined;

  return {
    currentYieldPercent,
    avgYield5yPercent,
    yieldVs5yAvgPercent,
  };
}

function computeDcf(snapshot: TickerSnapshot, fcfSeries: number[]): DcfResult {
  if (fcfSeries.length < 2) return {};

  const sharesOutstanding =
    snapshot.sharesOutstanding ??
    snapshot.quarterlyShares[snapshot.quarterlyShares.length - 1]?.ordinarySharesNumber ??
    snapshot.quarterlyShares[snapshot.quarterlyShares.length - 1]?.shareIssued;
  const currentPrice = snapshot.currentPrice;
  const latestFcf = fcfSeries[fcfSeries.length - 1];

  if (
    latestFcf === undefined ||
    latestFcf <= 0 ||
    sharesOutstanding === undefined ||
    sharesOutstanding <= 0
  ) {
    return {};
  }

  const trailing = fcfSeries.slice(-3).filter((v) => v > 0);
  let growth = 0.04;
  if (trailing.length >= 2) {
    const first = trailing[0];
    const last = trailing[trailing.length - 1];
    const periods = trailing.length - 1;
    growth = Math.pow(last / first, 1 / periods) - 1;
  }
  growth = clamp(growth, -0.05, 0.20);

  const discountRate = 0.10;
  const terminalGrowth = 0.025;

  let pv = 0;
  let projectedFcf = latestFcf;
  for (let year = 1; year <= 10; year++) {
    projectedFcf *= 1 + growth;
    pv += projectedFcf / Math.pow(1 + discountRate, year);
  }

  const terminalValue =
    (projectedFcf * (1 + terminalGrowth)) / Math.max(0.0001, discountRate - terminalGrowth);
  const discountedTerminal = terminalValue / Math.pow(1 + discountRate, 10);
  const intrinsicEquityValue = pv + discountedTerminal;
  const intrinsicValuePerShare = intrinsicEquityValue / sharesOutstanding;

  if (!Number.isFinite(intrinsicValuePerShare) || intrinsicValuePerShare <= 0) {
    return {};
  }

  const upsidePercent =
    currentPrice && currentPrice > 0
      ? ((intrinsicValuePerShare / currentPrice) - 1) * 100
      : undefined;

  return { intrinsicValuePerShare, upsidePercent };
}

function clamp(value: number, min: number, max: number): number {
  return Math.max(min, Math.min(max, value));
}

function buildRow(snapshot: TickerSnapshot): CompounderRow {
  const revenueSeries = snapshot.annualFinancials
    .map((f) => f.totalRevenue)
    .filter((v): v is number => v !== undefined && Number.isFinite(v) && v > 0)
    .slice(-6);
  const netIncomeSeries = snapshot.annualFinancials
    .map((f) => f.netIncome)
    .filter((v): v is number => v !== undefined && Number.isFinite(v))
    .slice(-6);
  const epsSeries = snapshot.annualFinancials
    .map((f) => f.dilutedEPS ?? f.basicEPS)
    .filter((v): v is number => v !== undefined && Number.isFinite(v))
    .slice(-6);

  const revenueGrowth = growthStats(revenueSeries);
  const netIncomeGrowth = growthStats(netIncomeSeries);
  const epsGrowth = growthStats(epsSeries);

  const roicPercent = computeRoicPercent(snapshot);
  const fcfSeries = computeAnnualFcfSeries(snapshot);
  const latestFcf = fcfSeries[fcfSeries.length - 1];
  const fcfGrowth = growthStats(fcfSeries.slice(-4));
  const sharesChange3yPercent = computeSharesChange3y(snapshot);
  const operatingMarginPercent = computeOperatingMarginPercent(snapshot);
  const yieldMetrics = computeYieldMetrics(snapshot);
  const dcf = computeDcf(snapshot, fcfSeries);

  const carlsonQualityScore = computeCarlsonScore({
    revenueGrowth,
    netIncomeGrowth,
    epsGrowth,
    roicPercent,
    latestFcf,
    fcfGrowthPercent: fcfGrowth.cagrPercent,
    sharesChange3yPercent,
    operatingMarginPercent,
  });

  return {
    ticker: snapshot.ticker,
    revenueGrowth,
    netIncomeGrowth,
    epsGrowth,
    roicPercent,
    latestFcf,
    fcfGrowthPercent: fcfGrowth.cagrPercent,
    sharesChange3yPercent,
    operatingMarginPercent,
    currentYieldPercent: yieldMetrics.currentYieldPercent,
    avgYield5yPercent: yieldMetrics.avgYield5yPercent,
    yieldVs5yAvgPercent: yieldMetrics.yieldVs5yAvgPercent,
    dcfIntrinsicValuePerShare: dcf.intrinsicValuePerShare,
    dcfUpsidePercent: dcf.upsidePercent,
    carlsonQualityScore,
  };
}

function computeCarlsonScore(input: {
  revenueGrowth: GrowthStats;
  netIncomeGrowth: GrowthStats;
  epsGrowth: GrowthStats;
  roicPercent?: number;
  latestFcf?: number;
  fcfGrowthPercent?: number;
  sharesChange3yPercent?: number;
  operatingMarginPercent?: number;
}): number {
  let score = 0;

  score += normalizedGrowthScore(input.revenueGrowth, 20);
  score += normalizedGrowthScore(input.netIncomeGrowth, 20);
  score += normalizedGrowthScore(input.epsGrowth, 10);

  if (input.roicPercent !== undefined) {
    score += clamp((input.roicPercent - 5) / 20, 0, 1) * 20;
  }

  if (input.latestFcf !== undefined && input.latestFcf > 0) {
    score += 5;
  }
  if (input.fcfGrowthPercent !== undefined) {
    score += clamp((input.fcfGrowthPercent + 5) / 20, 0, 1) * 5;
  }

  if (input.sharesChange3yPercent !== undefined) {
    score += clamp((-input.sharesChange3yPercent) / 8, 0, 1) * 10;
  }

  if (input.operatingMarginPercent !== undefined) {
    score += clamp((input.operatingMarginPercent - 10) / 20, 0, 1) * 10;
  }

  return clamp(Math.round(score), 1, 100);
}

function normalizedGrowthScore(stats: GrowthStats, weight: number): number {
  if (stats.intervals <= 0) return 0;
  return (stats.positiveCount / stats.intervals) * weight;
}

function evaluateCarlsonFilters(
  row: CompounderRow,
  options: CliOptions
): FilterEvaluation {
  const requiredFromIntervals = (intervals: number): number =>
    Math.max(1, Math.round(intervals * 0.8));
  const revenueRequired = requiredFromIntervals(row.revenueGrowth.intervals);
  const netIncomeRequired = requiredFromIntervals(row.netIncomeGrowth.intervals);

  const revenuePass =
    row.revenueGrowth.intervals >= 3 && row.revenueGrowth.positiveCount >= revenueRequired;
  const netIncomePass =
    row.netIncomeGrowth.intervals >= 3 && row.netIncomeGrowth.positiveCount >= netIncomeRequired;
  const roicPass = row.roicPercent !== undefined && row.roicPercent > options.minRoic;
  const buybackPass =
    row.sharesChange3yPercent !== undefined &&
    row.sharesChange3yPercent <= -Math.abs(options.minBuybackPercent);
  const marginPass =
    row.operatingMarginPercent !== undefined &&
    row.operatingMarginPercent > options.minOperatingMargin;

  return {
    pass: revenuePass && netIncomePass && roicPass && buybackPass && marginPass,
    revenuePass,
    netIncomePass,
    roicPass,
    buybackPass,
    marginPass,
    revenueRequired,
    netIncomeRequired,
  };
}

async function runCompoundingMachine(options: CliOptions): Promise<string> {
  const verbose = options.format !== "json";
  const tickers =
    options.tickers && options.tickers.length > 0
      ? options.tickers
      : await getTickers(options.market);

  const selectedTickers =
    options.maxTickers !== undefined ? tickers.slice(0, options.maxTickers) : tickers;

  if (verbose) {
    console.log(`📈 Compounding Machine (${options.market.toUpperCase()})`);
    console.log(`  Universe size: ${selectedTickers.length}`);
  }

  const fetcher = new StockDataFetcher(options.dbPath, options.ttlDays);
  const rows: CompounderRow[] = [];
  const diagnostics: Array<{ row: CompounderRow; evaluation: FilterEvaluation }> = [];

  try {
    await mapWithConcurrency(selectedTickers, options.concurrency, async (ticker, index) => {
      const snapshot = await fetcher.fetchTickerSnapshot(ticker);
      if (!snapshot) {
        if (verbose && (index + 1) % 25 === 0) {
          console.log(`  Progress: ${index + 1}/${selectedTickers.length}`);
        }
        return;
      }

      const row = buildRow(snapshot);
      const evaluation = evaluateCarlsonFilters(row, options);
      if (evaluation.pass) {
        rows.push(row);
      }
      if (options.showRejected || options.tickers) {
        diagnostics.push({ row, evaluation });
      }

      if (verbose && ((index + 1) % 25 === 0 || index + 1 === selectedTickers.length)) {
        console.log(`  Progress: ${index + 1}/${selectedTickers.length}`);
      }
    });
  } finally {
    await fetcher.close();
  }

  rows.sort((a, b) => b.carlsonQualityScore - a.carlsonQualityScore);
  const topRows = rows.slice(0, options.topN);

  if (options.format === "json") {
    return JSON.stringify(
      {
        market: options.market,
        scanned: selectedTickers.length,
        qualified: rows.length,
        filters: {
          growthRule: "Revenue and Net Income: positive YoY trend (>=80% of available yearly intervals; equivalent to 4/5)",
          minRoicPercent: options.minRoic,
          minBuybackPercent: options.minBuybackPercent,
          minOperatingMarginPercent: options.minOperatingMargin,
        },
        diagnostics: diagnostics
          .filter((d) => options.showRejected || Boolean(options.tickers) || d.evaluation.pass)
          .map((d) => ({
            ticker: d.row.ticker,
            pass: d.evaluation.pass,
            checks: {
              revenue: {
                pass: d.evaluation.revenuePass,
                got: `${d.row.revenueGrowth.positiveCount}/${d.row.revenueGrowth.intervals}`,
                required: `${d.evaluation.revenueRequired}/${d.row.revenueGrowth.intervals}`,
              },
              netIncome: {
                pass: d.evaluation.netIncomePass,
                got: `${d.row.netIncomeGrowth.positiveCount}/${d.row.netIncomeGrowth.intervals}`,
                required: `${d.evaluation.netIncomeRequired}/${d.row.netIncomeGrowth.intervals}`,
              },
              roic: { pass: d.evaluation.roicPass, gotPercent: d.row.roicPercent ?? null },
              buyback3y: {
                pass: d.evaluation.buybackPass,
                gotPercent: d.row.sharesChange3yPercent ?? null,
              },
              operatingMargin: {
                pass: d.evaluation.marginPass,
                gotPercent: d.row.operatingMarginPercent ?? null,
              },
            },
          })),
        results: topRows,
      },
      null,
      2
    );
  }

  return formatTable(
    selectedTickers.length,
    rows.length,
    topRows,
    options,
    diagnostics
  );
}

function formatTable(
  scanned: number,
  qualified: number,
  rows: CompounderRow[],
  options: CliOptions,
  diagnostics: Array<{ row: CompounderRow; evaluation: FilterEvaluation }>
): string {
  const lines: string[] = [];
  lines.push("📈 Compounding Machine Screener");
  lines.push(`Scanned: ${scanned}`);
  lines.push(`Qualified: ${qualified}`);
  lines.push(
    `Filters: YoY growth >=80% of available yearly intervals (4/5 target), ROIC > ${options.minRoic}%, ` +
      `Buyback <= -${Math.abs(options.minBuybackPercent)}% (3y), Operating Margin > ${options.minOperatingMargin}%`
  );

  if (rows.length === 0) {
    lines.push("No tickers passed the Carlson filters.");
    if (options.showRejected || options.tickers) {
      lines.push("");
      lines.push("Diagnostics:");
      for (const item of diagnostics) {
        const { row, evaluation } = item;
        const failed: string[] = [];
        if (!evaluation.revenuePass) {
          failed.push(
            `Revenue YoY ${row.revenueGrowth.positiveCount}/${row.revenueGrowth.intervals}` +
              ` (need ${evaluation.revenueRequired}/${row.revenueGrowth.intervals})`
          );
        }
        if (!evaluation.netIncomePass) {
          failed.push(
            `Net Income YoY ${row.netIncomeGrowth.positiveCount}/${row.netIncomeGrowth.intervals}` +
              ` (need ${evaluation.netIncomeRequired}/${row.netIncomeGrowth.intervals})`
          );
        }
        if (!evaluation.roicPass) {
          failed.push(`ROIC ${formatPct(row.roicPercent, 1)} (need > ${options.minRoic}%)`);
        }
        if (!evaluation.buybackPass) {
          failed.push(
            `Buyback 3Y ${formatPct(row.sharesChange3yPercent, 1)} (need <= -${Math.abs(options.minBuybackPercent)}%)`
          );
        }
        if (!evaluation.marginPass) {
          failed.push(
            `Operating Margin ${formatPct(row.operatingMarginPercent, 1)} (need > ${options.minOperatingMargin}%)`
          );
        }
        lines.push(`- ${row.ticker}: ${failed.join("; ") || "No failures"}`);
      }
    }
    return lines.join("\n");
  }

  lines.push("");
  lines.push(
    [
      pad("Ticker", 8),
      pad("Score", 6),
      pad("RevYoY", 7),
      pad("NIYoY", 7),
      pad("ROIC", 8),
      pad("Buyback3Y", 10),
      pad("OpMargin", 9),
      pad("YieldΔ", 8),
      pad("DCF↑", 8),
    ].join(" | ")
  );
  lines.push("-".repeat(94));

  for (const row of rows) {
    lines.push(
      [
        pad(row.ticker, 8),
        pad(String(row.carlsonQualityScore), 6),
        pad(`${row.revenueGrowth.positiveCount}/${row.revenueGrowth.intervals}`, 7),
        pad(`${row.netIncomeGrowth.positiveCount}/${row.netIncomeGrowth.intervals}`, 7),
        pad(formatPct(row.roicPercent, 1), 8),
        pad(formatPct(row.sharesChange3yPercent, 1), 10),
        pad(formatPct(row.operatingMarginPercent, 1), 9),
        pad(formatPct(row.yieldVs5yAvgPercent, 1), 8),
        pad(formatPct(row.dcfUpsidePercent, 1), 8),
      ].join(" | ")
    );
  }

  lines.push("");
  lines.push("Notes:");
  lines.push("- YieldΔ = Current yield minus 5-year average yield.");
  lines.push("- DCF↑ = DCF implied upside/downside versus current price.");
  lines.push("- Data source: Yahoo fundamentals + quote data via yahoo-finance2.");

  return lines.join("\n");
}

function pad(value: string, width: number): string {
  return value.length >= width ? value.slice(0, width) : value.padEnd(width);
}

function formatPct(value: number | undefined, decimals: number): string {
  if (value === undefined || !Number.isFinite(value)) return "N/A";
  return `${value.toFixed(decimals)}%`;
}

function sleep(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

function installYahooNoiseFilter(): void {
  const originalLog = console.log.bind(console);
  console.log = (...args: unknown[]) => {
    const first = args[0];
    if (
      typeof first === "string" &&
      (first.startsWith("Could not determine entry type:") ||
        first.startsWith("missing periodType"))
    ) {
      return;
    }
    originalLog(...args);
  };
}

async function mapWithConcurrency<T>(
  items: T[],
  concurrency: number,
  worker: (item: T, index: number) => Promise<void>
): Promise<void> {
  let nextIndex = 0;
  const safeConcurrency = Math.max(1, concurrency);

  const runners = Array.from({ length: safeConcurrency }, async () => {
    while (nextIndex < items.length) {
      const current = nextIndex++;
      await worker(items[current], current);
    }
  });

  await Promise.all(runners);
}

function parseArgs(argv: string[]): CliOptions {
  const options: CliOptions = {
    market: "us",
    topN: 25,
    concurrency: 4,
    format: "text",
    dbPath: "sec_cache.db",
    ttlDays: 7,
    minRoic: 15,
    minOperatingMargin: 20,
    minBuybackPercent: 2,
    showRejected: false,
  };

  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    const value = argv[i + 1];
    if (!arg.startsWith("--")) continue;

    if (arg === "--market" && value) {
      if (value === "us" || value === "bk") {
        options.market = value;
      } else {
        throw new Error("Invalid --market. Use 'us' or 'bk'.");
      }
      i++;
    } else if (arg === "--tickers" && value) {
      options.tickers = value
        .split(",")
        .map((x) => x.trim().toUpperCase())
        .filter(Boolean);
      i++;
    } else if (arg === "--top-n" && value) {
      options.topN = Number(value);
      i++;
    } else if (arg === "--concurrency" && value) {
      options.concurrency = Number(value);
      i++;
    } else if (arg === "--format" && value) {
      if (value === "text" || value === "json") {
        options.format = value;
      } else {
        throw new Error("Invalid --format. Use 'text' or 'json'.");
      }
      i++;
    } else if (arg === "--db-path" && value) {
      options.dbPath = value;
      i++;
    } else if (arg === "--ttl-days" && value) {
      options.ttlDays = Number(value);
      i++;
    } else if (arg === "--max-tickers" && value) {
      options.maxTickers = Number(value);
      i++;
    } else if (arg === "--min-roic" && value) {
      options.minRoic = Number(value);
      i++;
    } else if (arg === "--min-op-margin" && value) {
      options.minOperatingMargin = Number(value);
      i++;
    } else if (arg === "--min-buyback" && value) {
      options.minBuybackPercent = Number(value);
      i++;
    } else if (arg === "--show-rejected") {
      options.showRejected = true;
    }
  }

  return options;
}

async function main(): Promise<void> {
  try {
    installYahooNoiseFilter();
    const options = parseArgs(process.argv.slice(2));
    const output = await runCompoundingMachine(options);
    console.log(output);
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    console.error(`❌ ${message}`);
    process.exit(1);
  }
}

if (import.meta.main) {
  main().catch((error) => {
    console.error(error);
    process.exit(1);
  });
}
```

### src/database.ts

```typescript
import initSqlJs, { Database as SqlJsDatabase } from "sql.js";
import { readFileSync, existsSync, writeFileSync } from "fs";
import { join } from "path";

export interface OHLC {
  Date: string;
  Open: number;
  High: number;
  Low: number;
  Close: number;
  Volume: number;
}

export interface PriceData {
  ticker: string;
  data: OHLC[];
  fetchedAt: string;
}

export interface SECData {
  [key: string]: unknown;
}

let sqlPromise: ReturnType<typeof initSqlJs> | null = null;

async function getSql(): Promise<ReturnType<typeof initSqlJs>> {
  if (!sqlPromise) {
    sqlPromise = initSqlJs();
  }
  return sqlPromise;
}

export class PriceDataManager {
  private db: SqlJsDatabase | null = null;
  private dbPath: string;
  private ttl: number;
  private initialized: boolean = false;
  private initPromise: Promise<void> | null = null;

  constructor(dbPath: string = "price_cache.db", ttlDays: number = 1) {
    this.dbPath = dbPath;
    this.ttl = ttlDays * 24 * 60 * 60 * 1000;
    this.initPromise = this.initDatabase();
  }

  private async initDatabase(): Promise<void> {
    if (this.initialized) return;
    
    const SQL = await getSql();
    
    if (existsSync(this.dbPath)) {
      const buffer = readFileSync(this.dbPath);
      this.db = new SQL.Database(buffer);
    } else {
      this.db = new SQL.Database();
    }
    
    this.db.run(`
      CREATE TABLE IF NOT EXISTS price_data (
        ticker TEXT PRIMARY KEY,
        data_json TEXT NOT NULL,
        fetched_at TEXT NOT NULL
      )
    `);
    this.initialized = true;
  }

  private async ensureInitialized(): Promise<void> {
    if (!this.initialized && this.initPromise) {
      await this.initPromise;
    }
  }

  private getCachedPrices(ticker: string): OHLC[] | null {
    if (!this.db) return null;

    const stmt = this.db.prepare(
      "SELECT data_json, fetched_at FROM price_data WHERE ticker = ?"
    );
    stmt.bind([ticker]);

    if (stmt.step()) {
      const row = stmt.getAsObject() as { data_json: string; fetched_at: string };
      stmt.free();

      const fetchedAt = new Date(row.fetched_at).getTime();
      if (Date.now() - fetchedAt > this.ttl) return null;

      return JSON.parse(row.data_json);
    }

    stmt.free();
    return null;
  }

  private storePrices(ticker: string, data: OHLC[]): void {
    if (!this.db) return;

    this.db.run(
      `INSERT OR REPLACE INTO price_data (ticker, data_json, fetched_at) VALUES (?, ?, ?)`,
      [ticker, JSON.stringify(data), new Date().toISOString()]
    );
    this.saveToFile();
  }

  private saveToFile(): void {
    if (!this.db) return;
    const data = this.db.export();
    const buffer = Buffer.from(data);
    writeFileSync(this.dbPath, buffer);
  }

  async getPrices(ticker: string): Promise<OHLC[] | null> {
    await this.ensureInitialized();
    return this.getCachedPrices(ticker);
  }

  async setPrices(ticker: string, data: OHLC[]): Promise<void> {
    await this.ensureInitialized();
    this.storePrices(ticker, data);
  }

  close(): void {
    if (this.db) {
      this.saveToFile();
      this.db.close();
      this.db = null;
    }
  }
}

export class SECDataManager {
  private db: SqlJsDatabase | null = null;
  private dbPath: string;
  private ttl: number;
  private initialized: boolean = false;
  private initPromise: Promise<void> | null = null;

  constructor(dbPath: string = "sec_cache.db", ttlDays: number = 7) {
    this.dbPath = dbPath;
    this.ttl = ttlDays * 24 * 60 * 60 * 1000;
    this.initPromise = this.initDatabase();
  }

  private async initDatabase(): Promise<void> {
    if (this.initialized) return;
    
    const SQL = await getSql();
    
    if (existsSync(this.dbPath)) {
      const buffer = readFileSync(this.dbPath);
      this.db = new SQL.Database(buffer);
    } else {
      this.db = new SQL.Database();
    }
    
    this.db.run(`
      CREATE TABLE IF NOT EXISTS sec_data (
        cik TEXT PRIMARY KEY,
        data_json TEXT NOT NULL,
        fetched_at TEXT NOT NULL
      )
    `);
    this.initialized = true;
  }

  private async ensureInitialized(): Promise<void> {
    if (!this.initialized && this.initPromise) {
      await this.initPromise;
    }
  }

  async getData(cik: string, forceRefresh: boolean = false): Promise<SECData | null> {
    await this.ensureInitialized();
    
    if (!forceRefresh) {
      return this.getCachedData(cik);
    }
    return null;
  }

  private getCachedData(cik: string): SECData | null {
    if (!this.db) return null;

    const stmt = this.db.prepare(
      "SELECT data_json, fetched_at FROM sec_data WHERE cik = ?"
    );
    stmt.bind([cik]);

    if (stmt.step()) {
      const row = stmt.getAsObject() as { data_json: string; fetched_at: string };
      stmt.free();

      const fetchedAt = new Date(row.fetched_at).getTime();
      if (Date.now() - fetchedAt > this.ttl) return null;

      return JSON.parse(row.data_json);
    }

    stmt.free();
    return null;
  }

  storeData(cik: string, data: SECData): void {
    if (!this.db) return;

    this.db.run(
      `INSERT OR REPLACE INTO sec_data (cik, data_json, fetched_at) VALUES (?, ?, ?)`,
      [cik, JSON.stringify(data), new Date().toISOString()]
    );
    this.saveToFile();
  }

  private saveToFile(): void {
    if (!this.db) return;
    const data = this.db.export();
    const buffer = Buffer.from(data);
    writeFileSync(this.dbPath, buffer);
  }

  close(): void {
    if (this.db) {
      this.saveToFile();
      this.db.close();
      this.db = null;
    }
  }
}
```

### src/formulas.ts

```typescript
import { Financials } from "./secApi.js";

export type FormulaStatus = "PASS" | "FAIL" | "N/A";

export interface FormulaResult {
  name: string;
  status: FormulaStatus;
  value: number;
  target: string;
  message: string;
}

export class FormulaEngine {
  private financials: Financials;

  constructor(financials: Financials) {
    this.financials = financials;
  }

  private getValue(key: string, defaultValue: number = 0): number {
    if (key in this.financials) {
      return this.financials[key].value;
    }
    return defaultValue;
  }

  cashTest(): FormulaResult {
    const cash = this.getValue("CashAndCashEquivalentsAtCarryingValue");
    const shortTermDebt = this.getValue("ShortTermDebt");
    const longTermDebt = this.getValue("LongTermDebt");
    const totalDebt = shortTermDebt + longTermDebt;

    if (totalDebt === 0) {
      return {
        name: "Cash Test",
        status: "PASS",
        value: cash,
        target: "> Total Debt",
        message: "No debt (N/A - effectively PASS)",
      };
    }

    const ratio = cash / totalDebt;
    const status: FormulaStatus = ratio > 1.0 ? "PASS" : "FAIL";

    return {
      name: "Cash Test",
      status,
      value: ratio,
      target: "> 1.0x",
      message: `Coverage: ${ratio.toFixed(2)}x`,
    };
  }

  debtToEquity(): FormulaResult {
    const liabilities = this.getValue("Liabilities");
    const equity = this.getValue("StockholdersEquity");

    if (equity === 0) {
      return {
        name: "Debt-to-Equity",
        status: "FAIL",
        value: 999,
        target: "< 0.5",
        message: "No equity data",
      };
    }

    const ratio = liabilities / equity;
    const status: FormulaStatus = ratio < 0.5 ? "PASS" : "FAIL";

    return {
      name: "Debt-to-Equity",
      status,
      value: ratio,
      target: "< 0.5",
      message: `Ratio: ${ratio.toFixed(2)}`,
    };
  }

  returnOnEquity(): FormulaResult {
    const netIncome = this.getValue("NetIncomeLoss");
    const equity = this.getValue("StockholdersEquity");

    if (equity === 0 || netIncome === 0) {
      return {
        name: "ROE",
        status: "FAIL",
        value: 0,
        target: "> 15%",
        message: "Insufficient data",
      };
    }

    const roe = (netIncome / equity) * 100;
    const status: FormulaStatus = roe > 15 ? "PASS" : "FAIL";

    return {
      name: "ROE",
      status,
      value: roe,
      target: "> 15%",
      message: `${roe.toFixed(1)}%`,
    };
  }

  currentRatio(): FormulaResult {
    const currentAssets = this.getValue("CurrentAssets");
    const currentLiabilities = this.getValue("CurrentLiabilities");

    if (currentLiabilities === 0) {
      return {
        name: "Current Ratio",
        status: "PASS",
        value: 999,
        target: "> 1.5",
        message: "No current liabilities (N/A - effectively PASS)",
      };
    }

    const ratio = currentAssets / currentLiabilities;
    const status: FormulaStatus = ratio > 1.5 ? "PASS" : "FAIL";

    return {
      name: "Current Ratio",
      status,
      value: ratio,
      target: "> 1.5",
      message: `Ratio: ${ratio.toFixed(2)}`,
    };
  }

  operatingMargin(): FormulaResult {
    const operatingIncome = this.getValue("OperatingIncomeLoss");
    const revenue = this.getValue("Revenues");

    if (revenue === 0) {
      return {
        name: "Operating Margin",
        status: "FAIL",
        value: 0,
        target: "> 12%",
        message: "No revenue data",
      };
    }

    const margin = (operatingIncome / revenue) * 100;
    const status: FormulaStatus = margin > 12 ? "PASS" : "FAIL";

    return {
      name: "Operating Margin",
      status,
      value: margin,
      target: "> 12%",
      message: `${margin.toFixed(1)}%`,
    };
  }

  assetTurnover(): FormulaResult {
    const revenue = this.getValue("Revenues");
    const assets = this.getValue("Assets");

    if (assets === 0) {
      return {
        name: "Asset Turnover",
        status: "FAIL",
        value: 0,
        target: "> 0.5",
        message: "No asset data",
      };
    }

    const turnover = revenue / assets;
    const status: FormulaStatus = turnover > 0.5 ? "PASS" : "FAIL";

    return {
      name: "Asset Turnover",
      status,
      value: turnover,
      target: "> 0.5",
      message: turnover.toFixed(2),
    };
  }

  interestCoverage(): FormulaResult {
    const operatingIncome = this.getValue("OperatingIncomeLoss");
    const interestExpense = this.getValue("InterestExpense");

    if (interestExpense === 0) {
      return {
        name: "Interest Coverage",
        status: "PASS",
        value: 999,
        target: "> 3x",
        message: "No interest expense (N/A - effectively PASS)",
      };
    }

    const coverage = operatingIncome / Math.abs(interestExpense);
    const status: FormulaStatus = coverage > 3 ? "PASS" : "FAIL";

    return {
      name: "Interest Coverage",
      status,
      value: coverage,
      target: "> 3x",
      message: `${coverage.toFixed(1)}x`,
    };
  }

  earningsStability(): FormulaResult {
    const netIncome = this.getValue("NetIncomeLoss");
    const status: FormulaStatus = netIncome > 0 ? "PASS" : "FAIL";

    return {
      name: "Earnings Stability",
      status,
      value: netIncome > 0 ? 1 : 0,
      target: "8+/10 years positive",
      message: "Based on latest year only (full history requires more data)",
    };
  }

  freeCashFlow(): FormulaResult {
    let fcf = this.getValue("FreeCashFlow");

    if (fcf === 0) {
      fcf = this.getValue("CashFlowFromContinuingOperatingActivities");
    }

    const status: FormulaStatus = fcf > 0 ? "PASS" : "FAIL";

    return {
      name: "Free Cash Flow",
      status,
      value: fcf,
      target: "> 0",
      message: `$${(fcf / 1_000_000).toFixed(0)}M`,
    };
  }

  capitalAllocation(): FormulaResult {
    const roeResult = this.returnOnEquity();

    return {
      name: "Capital Allocation",
      status: roeResult.status,
      value: roeResult.value,
      target: "> 15%",
      message: `ROE: ${roeResult.message}`,
    };
  }

  evaluateAll(): FormulaResult[] {
    return [
      this.cashTest(),
      this.debtToEquity(),
      this.returnOnEquity(),
      this.currentRatio(),
      this.operatingMargin(),
      this.assetTurnover(),
      this.interestCoverage(),
      this.earningsStability(),
      this.freeCashFlow(),
      this.capitalAllocation(),
    ];
  }

  getScore(): number {
    const results = this.evaluateAll();
    return results.filter((r) => r.status === "PASS").length;
  }
}

if (import.meta.main) {
  const dummyFinancials: Financials = {
    CashAndCashEquivalentsAtCarryingValue: {
      value: 50000000000,
      end_date: "2024-09-28",
      form: "10-K",
    },
    ShortTermDebt: { value: 15000000000, end_date: "2024-09-28", form: "10-K" },
    LongTermDebt: { value: 100000000000, end_date: "2024-09-28", form: "10-K" },
    Liabilities: { value: 290000000000, end_date: "2024-09-28", form: "10-K" },
    StockholdersEquity: {
      value: 62000000000,
      end_date: "2024-09-28",
      form: "10-K",
    },
    NetIncomeLoss: { value: 97000000000, end_date: "2024-09-28", form: "10-K" },
    Revenues: { value: 383000000000, end_date: "2024-09-28", form: "10-K" },
    OperatingIncomeLoss: {
      value: 114000000000,
      end_date: "2024-09-28",
      form: "10-K",
    },
    CurrentAssets: { value: 135000000000, end_date: "2024-09-28", form: "10-K" },
    CurrentLiabilities: {
      value: 153000000000,
      end_date: "2024-09-28",
      form: "10-K",
    },
    InterestExpense: { value: -2900000000, end_date: "2024-09-28", form: "10-K" },
    CashFlowFromContinuingOperatingActivities: {
      value: 110000000000,
      end_date: "2024-09-28",
      form: "10-K",
    },
  };

  const engine = new FormulaEngine(dummyFinancials);
  const results = engine.evaluateAll();

  console.log("Buffett Formula Results:");
  console.log(`Score: ${engine.getScore()}/10\n`);

  for (const result of results) {
    const symbol = result.status === "PASS" ? "✅" : "❌";
    console.log(
      `${symbol} ${result.name}: ${result.message} (Target: ${result.target})`
    );
  }
}
```

### src/priceData.ts

```typescript
import YahooFinance from "yahoo-finance2";
import { PriceDataManager, OHLC } from "./database.js";

const yahooFinance = new YahooFinance({ suppressNotices: ["ripHistorical"], validation: { logErrors: false } });

export interface PriceResult {
  ticker: string;
  success: boolean;
  data?: OHLC[];
  error?: string;
}

export class PriceDataFetcher {
  private cache: PriceDataManager;

  constructor(cacheDb: string = "price_cache.db") {
    this.cache = new PriceDataManager(cacheDb);
  }

  async fetchStockPrices(
    ticker: string,
    days: number = 90,
    forceRefresh: boolean = false
  ): Promise<PriceResult> {
    if (!forceRefresh) {
      const cached = await this.cache.getPrices(ticker);
      if (cached) {
        return { ticker, success: true, data: cached };
      }
    }

    try {
      const quote = await yahooFinance.historical(ticker, {
        period1: new Date(Date.now() - days * 24 * 60 * 60 * 1000),
        period2: new Date(),
        interval: "1d",
      });

      if (!quote || quote.length === 0) {
        return { ticker, success: false, error: "No data" };
      }

      const data: OHLC[] = quote.map((item) => ({
        Date: item.date.toISOString().split("T")[0],
        Open: item.open,
        High: item.high,
        Low: item.low,
        Close: item.close,
        Volume: item.volume,
      }));

      await this.cache.setPrices(ticker, data);

      return { ticker, success: true, data };
    } catch (e) {
      const error = e instanceof Error ? e.message : String(e);
      return { ticker, success: false, error };
    }
  }

  async batchFetchPrices(
    tickers: string[],
    days: number = 90,
    maxWorkers: number = 10
  ): Promise<Record<string, PriceResult>> {
    const results: Record<string, PriceResult> = {};
    const chunks: string[][] = [];

    for (let i = 0; i < tickers.length; i += maxWorkers) {
      chunks.push(tickers.slice(i, i + maxWorkers));
    }

    for (const chunk of chunks) {
      const promises = chunk.map((ticker) =>
        this.fetchStockPrices(ticker, days)
      );
      const batchResults = await Promise.all(promises);
      for (const result of batchResults) {
        results[result.ticker] = result;
      }
    }

    return results;
  }

  close(): void {
    this.cache.close();
  }
}
```

### src/priceDataSimple.ts

```typescript
import YahooFinance from "yahoo-finance2";
import { OHLC } from "./database.js";

const yahooFinance = new YahooFinance({ suppressNotices: ["ripHistorical"], validation: { logErrors: false } });

export interface PriceResult {
  ticker: string;
  success: boolean;
  data?: OHLC[];
  error?: string;
}

export class PriceDataFetcherSimple {
  async fetchStockPrices(ticker: string, days: number = 90): Promise<PriceResult> {
    try {
      const quote = await yahooFinance.historical(ticker, {
        period1: new Date(Date.now() - days * 24 * 60 * 60 * 1000),
        period2: new Date(),
        interval: "1d",
      });

      if (!quote || quote.length === 0) {
        return { ticker, success: false, error: "No data" };
      }

      const data: OHLC[] = quote.map((item) => ({
        Date: item.date.toISOString().split("T")[0],
        Open: item.open,
        High: item.high,
        Low: item.low,
        Close: item.close,
        Volume: item.volume,
      }));

      return { ticker, success: true, data };
    } catch (e) {
      const error = e instanceof Error ? e.message : String(e);
      return { ticker, success: false, error };
    }
  }

  async batchFetchPrices(
    tickers: string[],
    days: number = 90,
    maxWorkers: number = 10
  ): Promise<Record<string, PriceResult>> {
    const results: Record<string, PriceResult> = {};
    const chunks: string[][] = [];

    for (let i = 0; i < tickers.length; i += maxWorkers) {
      chunks.push(tickers.slice(i, i + maxWorkers));
    }

    for (const chunk of chunks) {
      const promises = chunk.map((ticker) =>
        this.fetchStockPrices(ticker, days)
      );
      const batchResults = await Promise.all(promises);
      for (const result of batchResults) {
        results[result.ticker] = result;
      }
    }

    return results;
  }
}
```

### src/screening.ts

```typescript
import { getTickers, getMarketName, Market } from "./tickers.js";
import { PriceDataFetcherSimple } from "./priceDataSimple.js";
import { calculateWilliamsR } from "./technicalIndicators.js";
import { SECClient, extractFinancialFacts } from "./secApi.js";
import { FormulaEngine } from "./formulas.js";
import { OHLC } from "./database.js";

export interface OversoldStock {
  ticker: string;
  williamsR: number;
  priceData: OHLC[];
}

export interface QualityStock {
  ticker: string;
  williamsR: number;
  buffettScore: number;
  techScore: number;
  fundamentalScore: number;
  combinedScore: number;
}

export interface ScreeningResult {
  totalScanned: number;
  oversoldCount: number;
  qualityCount: number;
  minBuffettScore: number;
  topStocks: QualityStock[];
  market: Market;
}

export type OutputFormat = "text" | "json" | "telegram";

export async function runCombinedScreening(
  market: Market = "us",
  minBuffettScore: number = 5,
  topN: number = 10,
  format: OutputFormat = "text"
): Promise<string> {
  const marketName = getMarketName(market);
  const hasFundamentals = market === "us";

  console.log(
    `📊 Running combined screening (${marketName}, min Buffett score: ${minBuffettScore})...`
  );

  const tickers = await getTickers(market);
  console.log(`  Found ${tickers.length} tickers`);

  console.log("  Phase 1: Technical screening...");
  const fetcher = new PriceDataFetcherSimple();
  const priceResults = await fetcher.batchFetchPrices(tickers, 90);

  const oversoldStocks: OversoldStock[] = [];
  for (const [ticker, result] of Object.entries(priceResults)) {
    if (!result.success || !result.data) continue;

    const williamsR = calculateWilliamsR(result.data, 21);
    const latestWr = williamsR[williamsR.length - 1];

    if (latestWr && latestWr < -80) {
      oversoldStocks.push({
        ticker,
        williamsR: latestWr,
        priceData: result.data,
      });
    }
  }

  console.log(`  Found ${oversoldStocks.length} oversold stocks`);

  let qualityStocks: QualityStock[];

  if (!hasFundamentals) {
    console.log("  Phase 2: Skipping fundamental screening (Thai market - no SEC data)");
    qualityStocks = oversoldStocks.map((stock) => ({
      ticker: stock.ticker,
      williamsR: stock.williamsR,
      buffettScore: 0,
      techScore: (stock.williamsR + 100) / 100,
      fundamentalScore: 0,
      combinedScore: (stock.williamsR + 100),
    }));
  } else {
    console.log("  Phase 2: Fundamental screening...");
    qualityStocks = [];
    const secClient = new SECClient();

    for (const stock of oversoldStocks) {
      const ticker = stock.ticker;

      const cik = await secClient.resolveTickerToCik(ticker);
      if (!cik) continue;

      const companyFacts = await secClient.getCompanyFacts(cik);
      if (!companyFacts) continue;

      const financials = extractFinancialFacts(companyFacts);
      if (!financials || Object.keys(financials).length === 0) continue;

      const engine = new FormulaEngine(financials);
      const buffettScore = engine.getScore();

      if (buffettScore >= minBuffettScore) {
        const techScore = (stock.williamsR + 100) / 100;
        const fundamentalScore = (buffettScore / 10) * 100;
        const combinedScore = techScore * 0.3 + fundamentalScore * 0.7;

        qualityStocks.push({
          ticker,
          williamsR: stock.williamsR,
          buffettScore,
          techScore,
          fundamentalScore,
          combinedScore,
        });
      }
    }

    secClient.close();
  }

  qualityStocks.sort((a, b) => b.combinedScore - a.combinedScore);

  console.log(`  Found ${qualityStocks.length} quality stocks`);

  if (format === "json") {
    return JSON.stringify(
      {
        totalScanned: tickers.length,
        oversoldCount: oversoldStocks.length,
        qualityCount: qualityStocks.length,
        minBuffettScore,
        market,
        topStocks: qualityStocks.slice(0, topN),
      },
      null,
      2
    );
  }

  if (format === "telegram") {
    const lines = [
      `📊 Combined Quality Screening (${marketName})`,
      `Scanned: ${tickers.length} stocks`,
      `Oversold: ${oversoldStocks.length}`,
      hasFundamentals
        ? `Quality (Buffett ≥${minBuffettScore}/10): ${qualityStocks.length}`
        : `Oversold (Technical only - no SEC data): ${qualityStocks.length}\n`,
    ];

    if (qualityStocks.length > 0) {
      lines.push("🌟 Top 10 Quality Opportunities:\n");

      for (let i = 0; i < Math.min(10, qualityStocks.length); i++) {
        const stock = qualityStocks[i];
        if (hasFundamentals) {
          lines.push(
            `${i + 1}. **${stock.ticker}** — Combined: ${stock.combinedScore.toFixed(0)}% ` +
              `| Buffett: ${stock.buffettScore}/10 | WR: ${stock.williamsR.toFixed(1)}`
          );
        } else {
          lines.push(
            `${i + 1}. **${stock.ticker}** — WR: ${stock.williamsR.toFixed(1)}`
          );
        }
      }
    } else {
      lines.push("❌ No quality stocks found matching criteria");
    }

    return lines.join("\n");
  }

  const lines = [
    `📊 Combined Quality Screening (${marketName})`,
    hasFundamentals
      ? "Technical: Oversold signals (Williams %R < -80)"
      : "Technical: Oversold signals (Williams %R < -80) - Thai Market",
    hasFundamentals
      ? "Fundamental: Warren Buffett's 10 formulas on SEC data"
      : "Fundamental: Not available (Thai stocks not in SEC)",
    hasFundamentals
      ? `Minimum Buffett Score: ${minBuffettScore}/10\n`
      : "\n",
    "Results:",
  ];

  lines.push(`  Total Scanned: ${tickers.length}`);
  lines.push(`  Oversold Found: ${oversoldStocks.length}`);
  lines.push(
    hasFundamentals
      ? `  Quality Stocks: ${qualityStocks.length} (Buffett ≥${minBuffettScore}/10)\n`
      : `  Oversold Stocks: ${qualityStocks.length}\n`
  );

  if (qualityStocks.length > 0) {
    lines.push(
      `Top ${Math.min(topN, qualityStocks.length)} Opportunities:\n`
    );

    for (let i = 0; i < Math.min(topN, qualityStocks.length); i++) {
      const stock = qualityStocks[i];
      if (hasFundamentals) {
        lines.push(
          `${i + 1}. ${stock.ticker.padEnd(6)} — Combined: ${stock.combinedScore.toFixed(1).padStart(5)}% ` +
            `| Buffett: ${stock.buffettScore}/10 | WR: ${stock.williamsR.toFixed(1)}`
        );
      } else {
        lines.push(
          `${i + 1}. ${stock.ticker.padEnd(10)} — Williams %R: ${stock.williamsR.toFixed(1)}`
        );
      }
    }
  } else {
    lines.push("  No quality stocks found matching criteria");
  }

  if (hasFundamentals) {
    lines.push("\nScoring: 30% technical + 70% fundamental");
  }

  return lines.join("\n");
}

async function main() {
  const args = process.argv.slice(2);
  let market: Market = "us";
  let minBuffettScore = 5;
  let topN = 10;
  let format: OutputFormat = "text";

  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--market" && i + 1 < args.length) {
      const marketArg = args[i + 1].toLowerCase();
      if (marketArg === "us" || marketArg === "bk") {
        market = marketArg;
      } else {
        console.error("Invalid market. Use 'us' or 'bk'");
        process.exit(1);
      }
      i++;
    } else if (args[i] === "--min-score" && i + 1 < args.length) {
      minBuffettScore = parseInt(args[i + 1], 10);
      i++;
    } else if (args[i] === "--top-n" && i + 1 < args.length) {
      topN = parseInt(args[i + 1], 10);
      i++;
    } else if (args[i] === "--format" && i + 1 < args.length) {
      format = args[i + 1] as OutputFormat;
      i++;
    }
  }

  const result = await runCombinedScreening(market, minBuffettScore, topN, format);
  console.log(result);
}

if (import.meta.main) {
  main().catch(console.error);
}
```

### src/secApi.ts

```typescript
import { SECDataManager, SECData } from "./database.js";

const BASE_URL = "https://data.sec.gov/api/xbrl";
const RATE_LIMIT_DELAY = 100;

const DEFAULT_HEADERS = {
  "User-Agent": "OpenClawStockScreener/1.0 (stock-screener@example.com)",
  Accept: "application/json",
  From: "stock-screener@example.com",
};

interface CompanyFactsResponse {
  facts?: {
    "us-gaap"?: Record<string, { units: Record<string, unknown[]> }>;
  };
}

interface TickerEntry {
  ticker: string;
  cik_str: number;
}

interface CompanyTickerResponse {
  [key: string]: TickerEntry;
}

export interface FinancialMetric {
  value: number;
  end_date: string;
  form: string;
}

export interface Financials {
  [key: string]: FinancialMetric;
}

export class SECClient {
  private headers: Record<string, string>;
  private cache: SECDataManager;
  private tickerCikCache: Map<string, string>;
  private lastRequestTime: number = 0;

  constructor(
    userAgent: string = "OpenClawStockScreener/1.0 (stock-screener@example.com)",
    cacheDb: string = "sec_cache.db"
  ) {
    this.headers = { ...DEFAULT_HEADERS, "User-Agent": userAgent };
    this.cache = new SECDataManager(cacheDb);
    this.tickerCikCache = new Map();
  }

  private async makeRequest(url: string): Promise<unknown> {
    const now = Date.now();
    const timeSinceLastRequest = now - this.lastRequestTime;
    if (timeSinceLastRequest < RATE_LIMIT_DELAY) {
      await new Promise((resolve) =>
        setTimeout(resolve, RATE_LIMIT_DELAY - timeSinceLastRequest)
      );
    }

    this.lastRequestTime = Date.now();

    try {
      const response = await fetch(url, { headers: this.headers });
      if (!response.ok) {
        throw new Error(`HTTP error: ${response.status}`);
      }
      return await response.json();
    } catch (e) {
      console.error(`Error fetching ${url}:`, e);
      return null;
    }
  }

  async getCompanyFacts(
    cik: string,
    forceRefresh: boolean = false
  ): Promise<CompanyFactsResponse | null> {
    if (!forceRefresh) {
      const cached = await this.cache.getData(cik);
      if (cached) {
        return cached as CompanyFactsResponse;
      }
    }

    const url = `${BASE_URL}/companyfacts/CIK${cik}.json`;
    const data = (await this.makeRequest(url)) as CompanyFactsResponse | null;

    if (data) {
      this.cache.storeData(cik, data as unknown as SECData);
    }

    return data;
  }

  async resolveTickerToCik(ticker: string): Promise<string | null> {
    const tickerUpper = ticker.toUpperCase();
    if (this.tickerCikCache.has(tickerUpper)) {
      return this.tickerCikCache.get(tickerUpper) ?? null;
    }

    const url = "https://www.sec.gov/files/company_tickers.json";
    const data = (await this.makeRequest(url)) as CompanyTickerResponse | null;

    if (!data) return null;

    for (const entry of Object.values(data)) {
      if (entry.ticker === tickerUpper) {
        const cik = String(entry.cik_str).padStart(10, "0");
        this.tickerCikCache.set(tickerUpper, cik);
        return cik;
      }
    }

    return null;
  }

  close(): void {
    this.cache.close();
  }
}

export function extractFinancialFacts(companyFacts: CompanyFactsResponse): Financials {
  const facts = companyFacts.facts?.["us-gaap"] ?? {};
  const result: Financials = {};

  const tags: Record<string, string> = {
    Assets: "Assets",
    Liabilities: "Liabilities",
    StockholdersEquity: "StockholdersEquity",
    CashAndCashEquivalentsAtCarryingValue:
      "CashAndCashEquivalentsAtCarryingValue",
    NetIncomeLoss: "NetIncomeLoss",
    Revenues: "Revenues",
    OperatingIncomeLoss: "OperatingIncomeLoss",
    CashFlowFromContinuingOperatingActivities:
      "CashFlowFromContinuingOperatingActivities",
    InterestExpense: "InterestExpense",
    CurrentAssets: "AssetsCurrent",
    CurrentLiabilities: "LiabilitiesCurrent",
    LongTermDebt: "LongTermDebt",
    ShortTermDebt: "ShortTermDebt",
  };

  for (const [label, tag] of Object.entries(tags)) {
    if (tag in facts) {
      const tagData = facts[tag];
      const units = tagData.units;
      if (units && "USD" in units) {
        const recentValue = (units["USD"] as Record<string, unknown>[])[0];
        result[label] = {
          value: recentValue["val"] as number,
          end_date: recentValue["end"] as string,
          form: (recentValue["form"] as string) ?? "10-K",
        };
      }
    }
  }

  return result;
}

if (import.meta.main) {
  const client = new SECClient();

  client
    .resolveTickerToCik("AAPL")
    .then((cik) => {
      if (cik) {
        console.log(`Apple CIK: ${cik}`);
        return client.getCompanyFacts(cik);
      }
      return null;
    })
    .then((facts) => {
      if (facts) {
        const financials = extractFinancialFacts(facts);
        console.log(`\nExtracted ${Object.keys(financials).length} metrics:`);
        for (const [key, val] of Object.entries(financials).slice(0, 5)) {
          console.log(`  ${key}: ${val}`);
        }
      }
      client.close();
    })
    .catch(console.error);
}
```

### src/sp500Tickers.ts

```typescript
const SP500_CSV_URL =
  "https://raw.githubusercontent.com/datasets/s-and-p-500-companies/main/data/constituents.csv";

export async function getSp500Tickers(): Promise<string[]> {
  const response = await fetch(SP500_CSV_URL);
  if (!response.ok) {
    throw new Error(`Failed to fetch S&P 500 data: ${response.statusText}`);
  }

  const text = await response.text();
  const lines = text.trim().split("\n");
  const headers = lines[0].split(",");
  const symbolIndex = headers.indexOf("Symbol");

  if (symbolIndex === -1) {
    throw new Error("Symbol column not found in CSV");
  }

  const tickers: string[] = [];
  for (let i = 1; i < lines.length; i++) {
    const cols = lines[i].split(",");
    if (cols[symbolIndex]) {
      tickers.push(cols[symbolIndex].trim());
    }
  }

  return tickers;
}

if (import.meta.main) {
  getSp500Tickers()
    .then((tickers) => {
      console.log(`Found ${tickers.length} S&P 500 tickers`);
      console.log(tickers.slice(0, 10), "...");
    })
    .catch(console.error);
}
```

### src/technicalIndicators.ts

```typescript
import { OHLC } from "./database.js";

export function calculateWilliamsR(data: OHLC[], period: number = 21): number[] {
  const williamsR: number[] = [];

  for (let i = 0; i < data.length; i++) {
    if (i < period - 1) {
      williamsR.push(NaN);
      continue;
    }

    let highestHigh = -Infinity;
    let lowestLow = Infinity;

    for (let j = i - period + 1; j <= i; j++) {
      if (data[j].High > highestHigh) highestHigh = data[j].High;
      if (data[j].Low < lowestLow) lowestLow = data[j].Low;
    }

    const diff = highestHigh - lowestLow;
    if (diff === 0) {
      williamsR.push(NaN);
    } else {
      const wr = ((highestHigh - data[i].Close) / diff) * -100;
      williamsR.push(wr);
    }
  }

  return williamsR;
}

export function calculateEMA(data: number[], period: number = 13): number[] {
  const ema: number[] = [];
  const multiplier = 2 / (period + 1);

  let sum = 0;
  for (let i = 0; i < period; i++) {
    sum += data[i];
  }
  const initialSMA = sum / period;

  for (let i = 0; i < data.length; i++) {
    if (i < period - 1) {
      ema.push(NaN);
    } else if (i === period - 1) {
      ema.push(initialSMA);
    } else {
      const value = (data[i] - ema[i - 1]) * multiplier + ema[i - 1];
      ema.push(value);
    }
  }

  return ema;
}

export type WilliamsRInterpretation = "oversold" | "neutral" | "overbought";

export function interpretWilliamsR(value: number): WilliamsRInterpretation {
  if (value <= -80) {
    return "oversold";
  } else if (value >= -20) {
    return "overbought";
  } else {
    return "neutral";
  }
}

if (import.meta.main) {
  const data: OHLC[] = Array.from({ length: 50 }, (_, i) => ({
    Date: new Date(Date.now() - (50 - i) * 24 * 60 * 60 * 1000)
      .toISOString()
      .split("T")[0],
    Open: 145 + Math.random() * 10,
    High: 150 + Math.random() * 10,
    Low: 140 + Math.random() * 10,
    Close: 145 + Math.random() * 10,
    Volume: Math.floor(Math.random() * 1000000),
  }));

  const wr = calculateWilliamsR(data);
  const closes = data.map((d) => d.Close);
  const ema = calculateEMA(closes);

  console.log(`Latest Williams %R: ${wr[wr.length - 1]?.toFixed(2)}`);
  console.log(`Interpretation: ${interpretWilliamsR(wr[wr.length - 1] ?? 0)}`);
}
```

### src/technicalOnly.ts

```typescript
import { getTickers, getMarketName, Market } from "./tickers.js";
import { PriceDataFetcherSimple } from "./priceDataSimple.js";
import {
  calculateWilliamsR,
  calculateEMA,
  interpretWilliamsR,
  WilliamsRInterpretation,
} from "./technicalIndicators.js";

export interface OversoldStock {
  ticker: string;
  williamsR: number;
  williamsREMA: number;
  signal: WilliamsRInterpretation;
}

export type OutputFormat = "text" | "json" | "telegram";

export async function runTechnicalScreening(
  market: Market = "us",
  threshold: number = -80,
  topN: number = 20,
  format: OutputFormat = "text"
): Promise<string> {
  const marketName = getMarketName(market);

  console.log(
    `📊 Scanning ${marketName} for oversold stocks (threshold: ${threshold})...`
  );

  const tickers = await getTickers(market);
  console.log(`  Found ${tickers.length} tickers`);

  console.log("  Fetching price data...");
  const fetcher = new PriceDataFetcherSimple();
  const priceResults = await fetcher.batchFetchPrices(tickers, 90);

  console.log("  Calculating Williams %R...");
  const oversoldStocks: OversoldStock[] = [];

  for (const [ticker, result] of Object.entries(priceResults)) {
    if (!result.success || !result.data) continue;

    const williamsR = calculateWilliamsR(result.data, 21);
    const latestWr = williamsR[williamsR.length - 1];

    if (latestWr && latestWr < threshold) {
      const wrEma = calculateEMA(williamsR.filter((v) => !isNaN(v)), 13);
      const latestEma = wrEma[wrEma.length - 1];

      oversoldStocks.push({
        ticker,
        williamsR: latestWr,
        williamsREMA: latestEma || 0,
        signal: interpretWilliamsR(latestWr),
      });
    }
  }

  oversoldStocks.sort((a, b) => a.williamsR - b.williamsR);

  if (format === "json") {
    return JSON.stringify(
      {
        totalScanned: tickers.length,
        oversoldCount: oversoldStocks.length,
        threshold,
        market,
        topStocks: oversoldStocks.slice(0, topN),
      },
      null,
      2
    );
  }

  if (format === "telegram") {
    const lines = [
      `📊 Technical Oversold Scan (${marketName})`,
      `Scanned: ${tickers.length} stocks`,
      `Found: ${oversoldStocks.length} oversold (${threshold})\n`,
    ];

    if (oversoldStocks.length > 0) {
      lines.push("🔴 Most Oversold (Top 10):\n");

      for (let i = 0; i < Math.min(10, oversoldStocks.length); i++) {
        const stock = oversoldStocks[i];
        lines.push(
          `${i + 1}. **${stock.ticker}** — Williams %R: ${stock.williamsR.toFixed(1)} 🔴`
        );
      }

      if (oversoldStocks.length > 10) {
        lines.push(`\n+ ${oversoldStocks.length - 10} more`);
      }
    } else {
      lines.push("✅ No oversold stocks found");
    }

    return lines.join("\n");
  }

  const lines = [
    `📊 Technical Oversold Scan (${marketName})`,
    `Scanned: ${tickers.length} stocks`,
    `Found: ${oversoldStocks.length} oversold (threshold: ${threshold})\n`,
  ];

  if (oversoldStocks.length > 0) {
    lines.push(
      `Top ${Math.min(topN, oversoldStocks.length)} Most Oversold:\n`
    );

    for (let i = 0; i < Math.min(topN, oversoldStocks.length); i++) {
      const stock = oversoldStocks[i];
      const tickerPad = market === "bk" ? 10 : 6;
      lines.push(
        `${i + 1}. ${stock.ticker.padEnd(tickerPad)} — Williams %R: ${stock.williamsR.toFixed(1).padStart(6)} ` +
          `(EMA: ${stock.williamsREMA.toFixed(1).padStart(6)})`
      );
    }

    if (oversoldStocks.length > topN) {
      lines.push(`\n+ ${oversoldStocks.length - topN} more oversold stocks`);
    }
  } else {
    lines.push("✅ No oversold stocks found - market looks healthy!");
  }

  return lines.join("\n");
}

async function main() {
  const args = process.argv.slice(2);
  let market: Market = "us";
  let threshold = -80;
  let topN = 20;
  let format: OutputFormat = "text";

  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--market" && i + 1 < args.length) {
      const marketArg = args[i + 1].toLowerCase();
      if (marketArg === "us" || marketArg === "bk") {
        market = marketArg;
      } else {
        console.error("Invalid market. Use 'us' or 'bk'");
        process.exit(1);
      }
      i++;
    } else if (args[i] === "--threshold" && i + 1 < args.length) {
      threshold = parseFloat(args[i + 1]);
      i++;
    } else if (args[i] === "--top-n" && i + 1 < args.length) {
      topN = parseInt(args[i + 1], 10);
      i++;
    } else if (args[i] === "--format" && i + 1 < args.length) {
      format = args[i + 1] as OutputFormat;
      i++;
    }
  }

  const result = await runTechnicalScreening(market, threshold, topN, format);
  console.log(result);
}

if (import.meta.main) {
  main().catch(console.error);
}
```

### src/thaiTickers.ts

```typescript
import { readFileSync, existsSync } from "fs";
import { join, dirname } from "path";
import { fileURLToPath } from "url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
const TICKER_FILE = join(__dirname, "..", "scripts", "set.txt");
const MAX_TICKER_LENGTH = 10;

function loadTickers(): string[] {
  const tickers: string[] = [];
  if (existsSync(TICKER_FILE)) {
    const content = readFileSync(TICKER_FILE, "utf-8");
    const lines = content.split("\n");
    for (let i = 0; i < lines.length; i += 2) {
      const line = lines[i].trim();
      if (line && line.length <= MAX_TICKER_LENGTH) {
        tickers.push(`${line}.BK`);
      }
    }
  }
  return tickers;
}

export const POPULAR_SET_TICKERS = loadTickers();

export function getThaiTickers(): string[] {
  return POPULAR_SET_TICKERS;
}

export function getTickerSymbol(ticker: string): string {
  return ticker.replace(".BK", "");
}

export function isThaiTicker(ticker: string): boolean {
  return ticker.toUpperCase().endsWith(".BK");
}

if (import.meta.main) {
  const tickers = getThaiTickers();
  console.log(`Found ${tickers.length} Thai SET tickers`);
  console.log(tickers.slice(0, 10), "...");
}
```

### src/tickers.ts

```typescript
export type Market = "us" | "bk";

export async function getTickers(market: Market): Promise<string[]> {
  if (market === "us") {
    const { getSp500Tickers } = await import("./sp500Tickers.js");
    return getSp500Tickers();
  } else {
    const { getThaiTickers } = await import("./thaiTickers.js");
    return getThaiTickers();
  }
}

export function getMarketName(market: Market): string {
  return market === "us" ? "US (S&P 500)" : "Thailand (SET)";
}

export function getMarketSuffix(market: Market): string {
  return market === "us" ? "" : ".BK";
}
```

### src/watchList.ts

```typescript
import { PriceDataFetcher } from "./priceData.js";
import { SECClient, extractFinancialFacts } from "./secApi.js";
import { FormulaEngine } from "./formulas.js";
import { calculateWilliamsR } from "./technicalIndicators.js";
import { existsSync, readFileSync, writeFileSync } from "fs";
import { join } from "path";
import os from "os";

export type Market = "us" | "th";

export interface WatchedStock {
  ticker: string;
  market: Market;
  addedAt: string;
  notes?: string;
  alertThreshold?: number; // Williams %R threshold for alerts
  lastPrice?: number;
  lastWilliamsR?: number;
  lastBuffettScore?: number;
  lastCheckedAt?: string;
}

export interface WatchListData {
  stocks: WatchedStock[];
  updatedAt: string;
}

export interface StockStatus {
  ticker: string;
  market: Market;
  williamsR: number;
  price: number;
  changePercent: number;
  status: "normal" | "oversold" | "overbought" | "alert";
  buffettScore?: number;
}

export interface WatchListStatus {
  total: number;
  stocks: StockStatus[];
  checkedAt: string;
}

export interface AlertResult {
  ticker: string;
  market: Market;
  alertType: "oversold" | "overbought" | "threshold";
  message: string;
  currentPrice: number;
  currentWilliamsR: number;
}

const WATCHLIST_FILE = join(os.homedir(), ".claw-screener-watchlist.json");

function getMarketName(market: Market): string {
  return market === "us" ? "US Market" : " Thai Market";
}

function loadWatchList(): WatchListData {
  if (existsSync(WATCHLIST_FILE)) {
    try {
      const data = JSON.parse(readFileSync(WATCHLIST_FILE, "utf-8"));
      return {
        stocks: data.stocks || [],
        updatedAt: data.updatedAt || new Date().toISOString(),
      };
    } catch {
      return { stocks: [], updatedAt: new Date().toISOString() };
    }
  }
  return { stocks: [], updatedAt: new Date().toISOString() };
}

function saveWatchList(data: WatchListData): void {
  writeFileSync(WATCHLIST_FILE, JSON.stringify(data, null, 2));
}

export class WatchListManager {
  private data: WatchListData;

  constructor() {
    this.data = loadWatchList();
  }

  add(
    ticker: string,
    market: Market = "us",
    notes?: string,
    alertThreshold?: number
  ): boolean {
    const upperTicker = ticker.toUpperCase();
    const exists = this.data.stocks.some(
      (s) => s.ticker === upperTicker && s.market === market
    );

    if (exists) {
      return false;
    }

    this.data.stocks.push({
      ticker: upperTicker,
      market,
      addedAt: new Date().toISOString(),
      notes,
      alertThreshold,
    });

    this.data.updatedAt = new Date().toISOString();
    saveWatchList(this.data);
    return true;
  }

  remove(ticker: string, market?: Market): boolean {
    const upperTicker = ticker.toUpperCase();
    const initialLength = this.data.stocks.length;

    if (market) {
      this.data.stocks = this.data.stocks.filter(
        (s) => !(s.ticker === upperTicker && s.market === market)
      );
    } else {
      this.data.stocks = this.data.stocks.filter((s) => s.ticker !== upperTicker);
    }

    if (this.data.stocks.length < initialLength) {
      this.data.updatedAt = new Date().toISOString();
      saveWatchList(this.data);
      return true;
    }

    return false;
  }

  getAll(): WatchedStock[] {
    return [...this.data.stocks];
  }

  getByMarket(market: Market): WatchedStock[] {
    return this.data.stocks.filter((s) => s.market === market);
  }

  count(): number {
    return this.data.stocks.length;
  }

  update(
    ticker: string,
    market: Market,
    updates: Partial<WatchedStock>
  ): boolean {
    const stock = this.data.stocks.find(
      (s) => s.ticker === ticker.toUpperCase() && s.market === market
    );

    if (!stock) {
      return false;
    }

    Object.assign(stock, updates);
    this.data.updatedAt = new Date().toISOString();
    saveWatchList(this.data);
    return true;
  }

  async checkAlerts(): Promise<AlertResult[]> {
    const alerts: AlertResult[] = [];
    const priceFetcher = new PriceDataFetcher();

    for (const stock of this.data.stocks) {
      try {
        const result = await priceFetcher.fetchStockPrices(stock.ticker, 30);
        if (!result.success || !result.data) {
          continue;
        }

        const prices = result.data;
        const williamsR = calculateWilliamsR(prices);
        const currentWR = williamsR[williamsR.length - 1];

        if (!isNaN(currentWR)) {
          const currentPrice = prices[prices.length - 1].Close;

          // Check for oversold/overbought
          if (currentWR < -80) {
            alerts.push({
              ticker: stock.ticker,
              market: stock.market,
              alertType: "oversold",
              message: `${stock.ticker} is oversold (Williams %R: ${currentWR.toFixed(1)}) - potential buying opportunity`,
              currentPrice,
              currentWilliamsR: currentWR,
            });
          } else if (currentWR > -20) {
            alerts.push({
              ticker: stock.ticker,
              market: stock.market,
              alertType: "overbought",
              message: `${stock.ticker} is overbought (Williams %R: ${currentWR.toFixed(1)})`,
              currentPrice,
              currentWilliamsR: currentWR,
            });
          }

          // Check custom threshold
          if (stock.alertThreshold !== undefined) {
            const isBelow = currentWR < stock.alertThreshold;
            const isAbove = currentWR > -stock.alertThreshold; // For positive thresholds
            
            if (isBelow || (stock.alertThreshold > 0 && isAbove)) {
              alerts.push({
                ticker: stock.ticker,
                market: stock.market,
                alertType: "threshold",
                message: `${stock.ticker} hit custom threshold (Williams %R: ${currentWR.toFixed(1)}, threshold: ${stock.alertThreshold})`,
                currentPrice,
                currentWilliamsR: currentWR,
              });
            }
          }
        }
      } catch (e) {
        console.error(`Error checking alerts for ${stock.ticker}:`, e);
      }
    }

    priceFetcher.close();
    return alerts;
  }

  async getStatus(
    market?: Market,
    includeFundamentals: boolean = false
  ): Promise<WatchListStatus> {
    const stocks = market ? this.getByMarket(market) : this.getAll();
    const status: WatchListStatus = {
      total: stocks.length,
      stocks: [],
      checkedAt: new Date().toISOString(),
    };

    const priceFetcher = new PriceDataFetcher();
    let secClient: SECClient | null = null;

    if (includeFundamentals) {
      secClient = new SECClient();
    }

    for (const stock of stocks) {
      try {
        const result = await priceFetcher.fetchStockPrices(stock.ticker, 30);
        if (!result.success || !result.data) {
          continue;
        }

        const prices = result.data;
        const williamsR = calculateWilliamsR(prices);
        const currentWR = williamsR[williamsR.length - 1];

        if (isNaN(currentWR)) {
          continue;
        }

        const currentPrice = prices[prices.length - 1].Close;
        const priceChange = prices.length > 1
          ? ((currentPrice - prices[prices.length - 2].Close) / prices[prices.length - 2].Close) * 100
          : 0;

        // Get Buffett score if requested
        let buffettScore: number | undefined;
        if (includeFundamentals && secClient && stock.market === "us") {
          try {
            const cik = await secClient.resolveTickerToCik(stock.ticker);
            if (cik) {
              const companyFacts = await secClient.getCompanyFacts(cik);
              if (companyFacts) {
                const engine = new FormulaEngine(extractFinancialFacts(companyFacts));
                buffettScore = engine.getScore();
              }
            }
          } catch (e) {
            console.error(`Error getting Buffett score for ${stock.ticker}:`, e);
          }
        }

        let stockStatus: StockStatus["status"] = "normal";
        if (currentWR < -80) {
          stockStatus = "oversold";
        } else if (currentWR > -20) {
          stockStatus = "overbought";
        } else if (stock.alertThreshold !== undefined && currentWR < stock.alertThreshold) {
          stockStatus = "alert";
        }

        status.stocks.push({
          ticker: stock.ticker,
          market: stock.market,
          williamsR: currentWR,
          price: currentPrice,
          changePercent: priceChange,
          status: stockStatus,
          buffettScore,
        });

        stock.lastPrice = currentPrice;
        stock.lastWilliamsR = currentWR;
        stock.lastBuffettScore = buffettScore;
        stock.lastCheckedAt = new Date().toISOString();
      } catch (e) {
        console.error(`Error checking ${stock.ticker}:`, e);
      }
    }

    priceFetcher.close();
    if (secClient) {
      secClient.close();
    }

    // Save updated stock data
    for (const s of stocks) {
      this.update(s.ticker, s.market, {
        lastPrice: s.lastPrice,
        lastWilliamsR: s.lastWilliamsR,
        lastBuffettScore: s.lastBuffettScore,
        lastCheckedAt: s.lastCheckedAt,
      });
    }

    return status;
  }
}

async function main() {
  const args = process.argv.slice(2);
  const command = args[0];

  const manager = new WatchListManager();

  if (command === "add") {
    const ticker = args[1];
    if (!ticker) {
      console.error("Usage: bun run src/watchList.ts add <ticker> [--market us|th] [--notes '...'] [--alert-threshold -80]");
      process.exit(1);
    }

    let market: Market = "us";
    let notes: string | undefined;
    let alertThreshold: number | undefined;

    for (let i = 2; i < args.length; i++) {
      if (args[i] === "--market" && i + 1 < args.length) {
        market = args[i + 1] as Market;
        i++;
      } else if (args[i] === "--notes" && i + 1 < args.length) {
        notes = args[i + 1];
        i++;
      } else if (args[i] === "--alert-threshold" && i + 1 < args.length) {
        alertThreshold = parseFloat(args[i + 1]);
        i++;
      }
    }

    const success = manager.add(ticker, market, notes, alertThreshold);
    if (success) {
      console.log(`✅ Added ${ticker} to watchlist (${market} market)`);
    } else {
      console.log(`⚠️  ${ticker} is already in watchlist`);
    }
  } else if (command === "remove") {
    const ticker = args[1];
    if (!ticker) {
      console.error("Usage: bun run src/watchList.ts remove <ticker> [--market us|th]");
      process.exit(1);
    }

    let market: Market | undefined;
    for (let i = 2; i < args.length; i++) {
      if (args[i] === "--market" && i + 1 < args.length) {
        market = args[i + 1] as Market;
        i++;
      }
    }

    const success = manager.remove(ticker, market);
    if (success) {
      console.log(`✅ Removed ${ticker} from watchlist`);
    } else {
      console.log(`⚠️  ${ticker} not found in watchlist`);
    }
  } else if (command === "list") {
    let market: Market | undefined;
    for (let i = 1; i < args.length; i++) {
      if (args[i] === "--market" && i + 1 < args.length) {
        market = args[i + 1] as Market;
        i++;
      }
    }

    const stocks = market ? manager.getByMarket(market) : manager.getAll();

    if (stocks.length === 0) {
      console.log("📭 Watchlist is empty");
      return;
    }

    console.log(`📋 Watchlist (${stocks.length} stocks):\n`);
    console.log("Ticker     | Market | Added");
    console.log("-----------|--------|-------------------");
    for (const stock of stocks) {
      const addedDate = new Date(stock.addedAt).toLocaleDateString();
      console.log(`${stock.ticker.padEnd(10)} | ${stock.market === "us" ? "US" : "TH"}    | ${addedDate}`);
    }
  } else if (command === "--help" || command === "-h" || !command) {
    console.log(`
📊 Watchlist Manager

Usage:
  bun run src/watchList.ts add <ticker> [options]
  bun run src/watchList.ts remove <ticker> [options]
  bun run src/watchList.ts list [options]

Commands:
  add <ticker>      Add a stock to watchlist
  remove <ticker>  Remove a stock from watchlist
  list             List all watched stocks

Options:
  --market us|th       Market (us or th), default: us
  --notes '...'        Optional notes for the stock
  --alert-threshold   Williams %R threshold for alerts (e.g., -80)
  --help, -h           Show this help message

Examples:
  bun run src/watchList.ts add AAPL
  bun run src/watchList.ts add AAPL --market us --notes 'Big tech'
  bun run src/watchList.ts add PTT.BK --market th
  bun run src/watchList.ts remove AAPL
  bun run src/watchList.ts list
  bun run src/watchList.ts list --market us
`);
  } else {
    console.error(`Unknown command: ${command}`);
    console.error("Use 'bun run src/watchList.ts --help' for usage information");
    process.exit(1);
  }
}

if (import.meta.main) {
  main().catch(console.error);
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

