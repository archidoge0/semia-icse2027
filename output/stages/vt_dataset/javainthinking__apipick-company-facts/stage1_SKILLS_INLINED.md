---
name: apipick-company-facts
description: Retrieve public company information by stock ticker symbol or SEC CIK number using the apipick Company Facts API. Returns company name, industry, sector, exchange, market capitalization, employee count, website, and SEC filings URL. Use when the user wants to look up company information, find a company's market cap or headcount, get SEC filing links for a public company, or retrieve basic facts about any publicly traded company. Requires an apipick API key (x-api-key). Get a free key at https://www.apipick.com.
metadata:
  openclaw:
    requires:
      env:
        - APIPICK_API_KEY
    primaryEnv: APIPICK_API_KEY
---

# apipick Company Facts

Retrieve public company data via stock ticker symbol or SEC CIK number.

## Endpoint

```
GET https://www.apipick.com/api/company/facts
```

**Authentication:** `x-api-key: YOUR_API_KEY` header required.
Get a free API key at https://www.apipick.com/dashboard/api-keys

## Request Parameters

Use **either** `ticker` or `cik` (not both):

| Parameter | Description |
|-----------|-------------|
| `ticker` | Stock ticker symbol (e.g. `AAPL`, `MSFT`, `GOOGL`, `TSLA`) |
| `cik` | SEC Central Index Key number (e.g. `0000320193`) |

```bash
# By ticker
GET /api/company/facts?ticker=AAPL

# By CIK
GET /api/company/facts?cik=0000320193
```

## Response

```json
{
  "company_facts": {
    "ticker": "AAPL",
    "name": "Apple Inc.",
    "cik": "0000320193",
    "industry": "Technology",
    "sector": "Consumer Electronics",
    "exchange": "NASDAQ",
    "market_cap": 3000000000000,
    "number_of_employees": 164000,
    "website_url": "https://www.apple.com",
    "sec_filings_url": "https://www.sec.gov/edgar/browse/?CIK=320193"
  }
}
```

## Error Codes

| Code | Meaning |
|------|---------|
| 400 | Invalid or missing ticker/CIK parameter |
| 401 | Missing or invalid API key |
| 402 | Insufficient credits |

**Cost:** 1 credit per request

## Usage Pattern

1. Use `$APIPICK_API_KEY` env var as the `x-api-key` header value; if not set, ask the user for their apipick API key
2. Accept a company name, ticker, or CIK from the user
3. If the user provides a company name, infer the ticker (e.g. "Apple" → `AAPL`, "Microsoft" → `MSFT`)
4. Make the GET request with `ticker` or `cik`
5. Present results clearly; format `market_cap` as a readable figure (e.g. `$3T`, `$250B`)

See [references/api_reference.md](references/api_reference.md) for full response field descriptions.

## [Additional Markdown]

### README.md

# apipick-company-facts

A skill that retrieves public company information by stock ticker or SEC CIK number using the [apipick](https://www.apipick.com) Company Facts API — returning market cap, employee count, industry, exchange, and SEC filings.

## Compatible Platforms

This skill works with any AI coding agent that supports skill packages or can execute shell commands:

<table>
  <tr>
    <td align="center" width="160">
      <a href="https://docs.anthropic.com/en/docs/claude-code">
        <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/b/b0/Claude_AI_symbol.svg/1280px-Claude_AI_symbol.svg.png" width="48" height="48" alt="Claude Code" /><br />
        <b>Claude Code</b>
      </a>
    </td>
    <td align="center" width="160">
      <a href="https://cursor.com">
        <img src="https://cdn.simpleicons.org/cursor/F54E00" width="48" height="48" alt="Cursor" /><br />
        <b>Cursor</b>
      </a>
    </td>
    <td align="center" width="160">
      <a href="https://openai.com/codex/">
        <img src="https://cdn.simpleicons.org/openai/412991" width="48" height="48" alt="OpenAI Codex" /><br />
        <b>OpenAI Codex</b>
      </a>
    </td>
    <td align="center" width="160">
      <a href="https://manus.im">
        <img src="https://cdn.simpleicons.org/meta/0081FB" width="48" height="48" alt="Manus" /><br />
        <b>Manus</b>
      </a>
    </td>
    <td align="center" width="160">
      <a href="https://antigravity.google">
        <img src="https://brandlogos.net/wp-content/uploads/2025/12/google_antigravity-logo_brandlogos.net_qu4jc-512x472.png" width="48" height="48" alt="Google Antigravity" /><br />
        <b>Google Antigravity</b>
      </a>
    </td>
    <td align="center" width="160">
      <a href="https://openclaw.ai">
        <img src="https://pub-9d9ac8d48a724b8eb296cf20dfd3c940.r2.dev/OpenClaw/ClawBot.png" width="48" height="48" alt="OpenClaw" /><br />
        <b>OpenClaw</b>
      </a>
    </td>
  </tr>
  <tr>
    <td align="center"><sub>Anthropic's agentic<br/>CLI for Claude</sub></td>
    <td align="center"><sub>AI-powered<br/>code editor</sub></td>
    <td align="center"><sub>OpenAI's terminal<br/>coding agent</sub></td>
    <td align="center"><sub>Autonomous AI<br/>agent by Meta</sub></td>
    <td align="center"><sub>Google's agent-first<br/>IDE with Gemini</sub></td>
    <td align="center"><sub>Open-source personal<br/>AI assistant</sub></td>
  </tr>
</table>

## What it does

Given a stock ticker symbol (e.g. `AAPL`) or SEC CIK number, this skill returns:

- **Company name** — official legal name
- **Industry & sector** — business classification
- **Exchange** — trading exchange (NASDAQ, NYSE, etc.)
- **Market cap** — market capitalization in USD
- **Employees** — total headcount
- **Website** — official company URL
- **SEC filings** — link to EDGAR filings page

## Requirements

An apipick API key is required. Get 100 free credits at [apipick.com](https://www.apipick.com).

## Usage

Once installed, just ask your AI agent naturally:

- *"Look up company info for Apple"*
- *"What's the market cap of TSLA?"*
- *"How many employees does Microsoft have?"*
- *"Get SEC filings for NVIDIA"*

## API Reference

| Field | Value |
|-------|-------|
| Endpoint | `GET https://www.apipick.com/api/company/facts` |
| Auth | `x-api-key` header |
| Cost | 1 credit per request |

See [`references/api_reference.md`](references/api_reference.md) for full documentation.

## Links

- [apipick.com](https://www.apipick.com) — API platform
- [Company Facts](https://www.apipick.com/company-facts) — product page
- [Get API Key](https://www.apipick.com/dashboard/api-keys)

### references/api_reference.md

# apipick Company Facts - Full API Reference

**Base URL:** `https://www.apipick.com`
**Authentication:** All requests require `x-api-key: YOUR_API_KEY` header.
**Cost:** 1 credit per successful request.

---

## GET /api/company/facts

Retrieves public company data by stock ticker symbol or SEC CIK number.

### Query Parameters

Use **either** `ticker` or `cik`, not both.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `ticker` | string | Optional* | Stock ticker symbol (case-insensitive, e.g. `AAPL`, `MSFT`, `GOOGL`, `TSLA`) |
| `cik` | string | Optional* | SEC Central Index Key, zero-padded to 10 digits (e.g. `0000320193`) |

*At least one of `ticker` or `cik` must be provided.

**Common tickers for reference:**

| Company | Ticker | Company | Ticker |
|---------|--------|---------|--------|
| Apple | `AAPL` | Microsoft | `MSFT` |
| Google/Alphabet | `GOOGL` | Amazon | `AMZN` |
| Tesla | `TSLA` | Meta | `META` |
| NVIDIA | `NVDA` | Netflix | `NFLX` |

### Response Fields

The response wraps data in a `company_facts` object.

| Field | Type | Description |
|-------|------|-------------|
| `company_facts.ticker` | string | Stock ticker symbol |
| `company_facts.name` | string | Official legal company name |
| `company_facts.cik` | string | SEC Central Index Key |
| `company_facts.industry` | string | Industry classification |
| `company_facts.sector` | string | Business sector |
| `company_facts.exchange` | string | Trading exchange (e.g. `NASDAQ`, `NYSE`) |
| `company_facts.market_cap` | number | Market capitalization in USD |
| `company_facts.number_of_employees` | number | Total employee headcount |
| `company_facts.website_url` | string | Official company website URL |
| `company_facts.sec_filings_url` | string | Link to SEC EDGAR filings page |

**Formatting `market_cap`:** When presenting to users, convert raw numbers to readable form:
- `3000000000000` → `$3T`
- `250000000000` → `$250B`
- `5000000000` → `$5B`

### HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 400 | Missing or invalid `ticker`/`cik` parameter |
| 401 | Missing or invalid `x-api-key` |
| 402 | Insufficient account credits |

### Example

```bash
curl "https://www.apipick.com/api/company/facts?ticker=AAPL" \
  -H "x-api-key: YOUR_API_KEY"
```

```json
{
  "company_facts": {
    "ticker": "AAPL",
    "name": "Apple Inc.",
    "cik": "0000320193",
    "industry": "Technology",
    "sector": "Consumer Electronics",
    "exchange": "NASDAQ",
    "market_cap": 3000000000000,
    "number_of_employees": 164000,
    "website_url": "https://www.apple.com",
    "sec_filings_url": "https://www.sec.gov/edgar/browse/?CIK=320193"
  }
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "javainthinking",
  "slug": "apipick-company-facts",
  "displayName": "Get company fact and information by ticker or CIK",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771755909095,
    "commit": "https://github.com/openclaw/skills/commit/53df7606a7db0d98ac928fc49d95f7de56ba3597"
  },
  "history": []
}
```

