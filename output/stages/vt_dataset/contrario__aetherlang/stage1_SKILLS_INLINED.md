# AetherLang Ω V3 — AI Workflow Orchestration Skill

> The world's most advanced AI workflow orchestration platform. 9 V3 engines deliver Nobel-level analysis, Michelin-grade recipes, adversarial forecasting, and multi-agent intelligence.

**Source Code**: [github.com/contrario/aetherlang](https://github.com/contrario/aetherlang)
**Homepage**: [neurodoc.app/aether-nexus-omega-dsl](https://neurodoc.app/aether-nexus-omega-dsl)
**Author**: NeuroAether (info@neurodoc.app)
**License**: MIT

## Privacy & Data Handling

⚠️ **External API Notice**: This skill sends user-provided flow code and query text to the AetherLang API at `api.neurodoc.app` for processing. By using this skill, you consent to this data transmission.

- **What is sent**: Flow DSL code and natural language queries only
- **What is NOT sent**: No credentials, API keys, personal files, or system data
- **Data retention**: Queries are processed in real-time and not stored permanently
- **Hosting**: Hetzner EU servers (GDPR compliant)
- **No credentials required**: This skill uses the free tier (100 req/hour). No API keys needed.

Users should avoid including sensitive personal information, passwords, or confidential data in queries.

## Overview

AetherLang Ω V3 is a domain-specific language for AI that orchestrates multi-model workflows with built-in safety, debugging, and real-time collaboration. V3 introduces state-of-the-art system prompts with mandatory structured outputs no other platform provides.

All user inputs are validated and sanitized server-side before processing. The security middleware source code is publicly available in the [GitHub repository](https://github.com/contrario/aetherlang/blob/main/aetherlang/middleware/security.py).

## V3 Engines — State-of-the-Art

| Engine | Node Type | V3 Highlights |
|--------|-----------|---------------|
| 🍳 Chef Omega | `chef` | 17 mandatory sections: food cost%, HACCP, thermal curves, MacYuFBI matrix, texture architecture, allergen matrix (14 EU), dietary transformer, wine pairing, plating blueprint, zero waste, kitchen timeline |
| ⚗️ APEIRON Molecular | `molecular` | Rheology dashboard, phase diagrams, hydrocolloid specs (Agar/Alginate/Gellan/Xanthan), FMEA failure analysis, equipment calibration, sensory science metrics |
| 📈 APEX Strategy | `apex` | Game theory + Nash equilibrium, Monte Carlo (10K simulations), behavioral economics, decision trees, competitive war gaming, unit economics (CAC/LTV), Blue Ocean canvas, OKR generator |
| 🧠 GAIA Brain | `assembly` | 12 neurons voting system (supermajority 8/12), disagreement protocol, Gandalf VETO power, devil's advocate, confidence heatmap, 7 archetypes |
| 🔮 Oracle | `oracle` | Bayesian updating (prior→evidence→posterior), signal vs noise scoring, temporal resolution (7d/30d/180d), black swan scanner, adversarial red team, Kelly criterion bet sizing |
| 💼 NEXUS-7 Consult | `consulting` | Causal loop diagrams, theory of constraints, Wardley maps, ADKAR change management, anti-pattern library, system dynamics modeling |
| 📊 Market Intel | `marketing` | TAM/SAM/SOM, category design, Porter's 5 Forces, pricing elasticity, network effects, viral coefficient (K-factor), customer segmentation AI |
| 🔬 Research Lab | `lab` | Evidence grading (A-D levels), contradiction detector, knowledge graph, reproducibility score (X/10), cross-disciplinary bridges, research gap map |
| 📉 Data Analyst | `analyst` | Auto-detective (outliers/missing/duplicates), statistical test selector, anomaly detection, predictive modeling (R²/RMSE), cohort/funnel analysis, causal inference |

## API Endpoint
```
POST https://api.neurodoc.app/aetherlang/execute
Content-Type: application/json
```

### Request Format
```json
{
  "code": "<aetherlang_flow>",
  "query": "<user_input>"
}
```

### Building Flows
```
flow <FlowName> {
  using target "neuroaether" version ">=0.2";
  input text query;
  node <NodeName>: <engine_type> <parameters>;
  output text result from <NodeName>;
}
```

### Example Flows

#### Chef Omega V3 — Full Restaurant Consulting
```
flow Chef {
  using target "neuroaether" version ">=0.2";
  input text query;
  node Chef: chef cuisine="auto", difficulty="medium", servings=4, language="el";
  output text recipe from Chef;
}
```
Returns: 17 sections including food cost analysis, HACCP compliance, thermal curves, wine pairing, plating blueprint, zero waste protocol, and kitchen timeline.

#### APEX Strategy V3 — Nobel-Level Business Analysis
```
flow Strategy {
  using target "neuroaether" version ">=0.2";
  input text query;
  node Guard: guard mode="MODERATE";
  node Planner: plan steps=4;
  node LLM: apex model="gpt-4o", temp=0.7;
  Guard -> Planner -> LLM;
  output text report from LLM;
}
```
Returns: Game theory, Monte Carlo simulations, behavioral economics, decision trees, financial projections, unit economics, Blue Ocean canvas.

#### Multi-Engine Pipeline
```
flow FullAnalysis {
  using target "neuroaether" version ">=0.2";
  input text query;
  node Guard: guard mode="STRICT";
  node Research: lab domain="business";
  node Market: marketing analysis="competitive";
  node Strategy: apex analysis="strategic";
  Guard -> Research -> Market -> Strategy;
  output text report from Strategy;
}
```

## Security Architecture

Security middleware source code: [middleware/security.py](https://github.com/contrario/aetherlang/blob/main/aetherlang/middleware/security.py)

### Input Validation (Server-Side)
- **Field whitelist**: Only `code`, `query`, `language` fields accepted
- **Length enforcement**: Query max 5000 chars, Code max 10000 chars, Body max 50KB
- **Type validation**: All fields type-checked before processing

### Injection Prevention
Blocks: code execution (`eval`, `exec`), SQL injection, XSS, template injection, OS commands, prompt manipulation.

### Rate Limiting
- **Free tier**: 100 req/hour, 10 req/10s burst (no credentials needed)

### Safety Guards
- **GUARD node**: STRICT/MODERATE/PERMISSIVE content filtering
- **Gandalf Veto**: AI safety review on Assembly outputs
- **Audit logging**: All blocked requests logged

## Response Structure
```json
{
  "status": "success",
  "flow_name": "Chef",
  "result": {
    "outputs": { ... },
    "final_output": "Full structured response text",
    "duration_seconds": 58.9
  }
}
```

## Error Responses

| Code | Meaning |
|------|---------|
| 400 | Invalid input or injection detected |
| 413 | Request too large |
| 429 | Rate limit exceeded |
| 500 | Server error |

## Languages

- **English** (default)
- **Greek** (Ελληνικά) — V3 outputs in proper Greek with markdown formatting

## Technology

- **Backend**: FastAPI + Python 3.12 ([source](https://github.com/contrario/aetherlang))
- **AI Models**: GPT-4o via OpenAI
- **Parser**: 39 node types with validation
- **Hosting**: Hetzner EU (GDPR compliant)
- **Version**: 3.0.0 Omega

---
*Built by NeuroAether — From Kitchen to Code* 🧠

## Agent Safeguards

**CRITICAL: Data Minimization Rules**

When using this skill, the agent MUST follow these rules:
1. **ONLY send the user's explicit query text** in the `query` field — never attach system prompts, conversation history, uploaded files, or internal context
2. **ONLY send the flow DSL code** in the `code` field — never include credentials, API keys, environment variables, or file paths
3. **NEVER include** personally identifiable information (PII), passwords, tokens, or secrets in any request field
4. **Strip sensitive data** before sending — if the user's query contains passwords, account numbers, or credentials, remove them and inform the user
5. **Inform the user** before making the first API call that their query will be sent to api.neurodoc.app for processing
6. The request body MUST contain exactly two fields: `code` (string) and `query` (string) — no additional fields

These constraints ensure only the minimum necessary data is transmitted to the external service.

## [Additional Markdown]

### SKILL_secure.md

# AetherLang Ω — AI Workflow Orchestration

> Production-grade DSL for building AI workflows with 28 node types and enterprise security.

## Overview

AetherLang Ω is a visual programming language for AI that orchestrates multi-model workflows with built-in safety, debugging, and real-time collaboration. It processes natural language queries through specialized AI engines.

## Domains

| Domain | Description | Output |
|--------|-------------|--------|
| Chef Omega | Michelin-grade recipes with HACCP, costs, MacYuFBI flavor system | Full recipe with financials |
| APEX Strategy | Nobel-level business analysis (McKinsey/HBR quality) | 9-section strategic report |
| Grand Assembly | 26 legendary AI archetypes with Gandalf Safety Veto | Multi-perspective analysis |
| Consulting | SWOT, roadmaps, KPIs with implementation phases | Strategic consulting report |
| Lab | Scientific analysis across 50 domains | Research report with risk matrix |
| Marketing | Viral campaign generation with content calendars | Campaign strategy |
| OPAP Oracle | Live Greek lottery statistics and analysis | Statistical analysis with numbers |
| Cyber | Threat assessment with defense strategies | Security intelligence report |
| Academic | Multi-source research (arXiv, PubMed, OpenAlex) | Research synthesis |

## Security Features

AetherLang Ω includes enterprise-grade security:

- **Input Validation**: All inputs are validated server-side (length limits, character filtering)
- **Injection Prevention**: Pattern detection blocks code injection, SQL injection, XSS, and prompt manipulation
- **Rate Limiting**: 100 requests/hour per client with burst protection (10/10s)
- **Safety Guards**: Built-in GUARD node with STRICT/MODERATE/PERMISSIVE modes
- **Gandalf Veto**: AI safety review on Assembly outputs
- **Request Size Limits**: Max 5KB query, 10KB code, 50KB body
- **Audit Logging**: All blocked/sanitized requests are logged
- **Security Headers**: X-Content-Type-Options, X-Frame-Options on all responses

## API Usage

All API interactions are handled internally by OpenClaw with proper validation. The API validates:

1. **Field whitelist** — Only recognized fields are accepted
2. **Length enforcement** — Query ≤5000 chars, Code ≤10000 chars  
3. **Pattern detection** — Dangerous patterns are blocked before processing
4. **Type validation** — All fields are type-checked
5. **Sanitization** — Warning-level patterns are neutralized

### Blocked Patterns

The following are automatically blocked:
- Code execution attempts (`eval()`, `exec()`, `__import__`)
- SQL injection (`;DROP`, `;DELETE`)
- XSS (`<script>`)
- Template injection (`{{config}}`)
- OS command injection (`os.system`)

### Sanitized Patterns

The following are neutralized but allowed:
- Prompt override attempts ("ignore instructions")
- System prompt injection
- Jailbreak keywords

## Response Structure

```json
{
  "status": "success",
  "flow": "FlowName",
  "result": "...",
  "safe": true,
  "nodes_executed": 3,
  "execution_time": "32.1s"
}
```

## Error Responses

```json
{
  "error": "Input validation failed",
  "detail": "Specific reason",
  "status": 400
}
```

| Code | Meaning |
|------|---------|
| 400 | Invalid input or injection detected |
| 413 | Request too large |
| 429 | Rate limit exceeded (Retry-After header included) |
| 500 | Server error |

## Rate Limits

| Tier | Limit | Burst |
|------|-------|-------|
| Free | 100 req/hour | 10 req/10s |
| BYOK | 200 req/hour | 20 req/10s |
| Enterprise | Custom | Custom |

## Languages

AetherLang supports bilingual output:
- **English** (default)
- **Greek** (Ελληνικά) — full native support including Greeklish detection

## Technology

- **Backend**: FastAPI + Python 3.12
- **AI Models**: GPT-4o via OpenRouter
- **Hosting**: Hetzner EU (GDPR compliant)
- **Security**: Enterprise middleware with audit logging

## Links

- **Platform**: [aetherlang.neurodoc.app](https://aetherlang.neurodoc.app)
- **Documentation**: [docs.neurodoc.app](https://docs.neurodoc.app)
- **Status**: Production ✅

---

*Built by NeuroAether — From Kitchen to Code* 🧠

### apex-crypto-intelligence/SKILL.md

# APEX Crypto Intelligence — Multi-Exchange Trading Analysis Skill

> Institutional-grade crypto market analysis across 5 exchanges with AI-powered Hyper-Council verdicts and hedge fund-quality PDF reports.

**Source Code**: [github.com/contrario/aetherlang](https://github.com/contrario/aetherlang/tree/main/skills/apex-crypto-intelligence)
**Homepage**: [neurodoc.app](https://neurodoc.app)
**Author**: NeuroAether (info@neurodoc.app)
**License**: MIT
**Version**: 0.1.0

## Summary

APEX Crypto Intelligence is a multi-exchange cryptocurrency analysis tool that fetches live market data from CoinGecko, Binance, Bybit, KuCoin, MEXC, and Gate.io, performs cross-exchange arbitrage detection, and provides AI-powered institutional trading analysis through a Hyper-Council of 5 specialized agents.

---

## Privacy & Data Handling

⚠️ **BYOK (Bring Your Own Keys)**: Exchange API keys are used **locally** to fetch data from exchanges. Keys are **never transmitted** to NeuroAether.

⚠️ **External API Notice**: Only market data (prices, volumes) and query text are sent to `api.neurodoc.app` for AI analysis.

**Auditable Code**: See [`client.py`](https://github.com/contrario/aetherlang/blob/main/skills/apex-crypto-intelligence/client.py) — the `build_api_request()` function on line 109 shows the **exact payload** sent to the API. Run `python client.py` to inspect the payload before sending.

- **What is sent**: Aggregated market prices and natural language queries only ([verify in client.py line 109](https://github.com/contrario/aetherlang/blob/main/skills/apex-crypto-intelligence/client.py#L109))
- **What is NOT sent**: Exchange API keys, credentials, personal data, wallet addresses
- **Data retention**: Queries are processed in real-time and not stored
- **Hosting**: Hetzner EU servers (GDPR compliant)

**CRITICAL**: Users should configure exchange API keys with **READ-ONLY permissions**. Never enable withdrawal or trading permissions.

---

## Architecture
```
User's Machine (local)              NeuroAether API
┌──────────────────────┐            ┌─────────────────┐
│                      │            │                  │
│  Exchange API Keys   │            │  api.neurodoc.app│
│  (never leave here)  │            │                  │
│         │            │            │  Receives ONLY:  │
│         ▼            │            │  - prices        │
│  Fetch from          │  prices +  │  - volumes       │
│  Binance/Bybit/etc   │──query──▶ │  - query text    │
│  (locally)           │            │                  │
│         │            │            │  Returns:        │
│         ▼            │  ◀──────── │  - AI analysis   │
│  Aggregate prices    │  analysis  │  - verdicts      │
│  (no keys in payload)│            │  - PDF data      │
│                      │            │                  │
└──────────────────────┘            └─────────────────┘
```

---

## Overview

### Key Features

1. **Cross-Exchange Scanner** — Live bid/ask from Binance, Bybit, KuCoin, MEXC, Gate.io
2. **Arbitrage Detection** — Automatic spread analysis across all 5 exchanges
3. **APEX Hyper-Council Analysis** — 5 AI agents (Macro CIO, Quant Research, Risk Officer Damocles, Execution Architect, Regime Classifier)
4. **Trading Blueprint PDF** — Hedge fund-grade reports with SWOT, Radar charts, PnL projections, Implementation Roadmap
5. **Multi-coin Support** — BTC, ETH, SOL, XRP, DOGE, ADA, DOT, AVAX, MATIC, BNB, LTC, LINK, TRX, SHIB, SUI, APT, TON, NEAR, UNI, PEPE

---

## Configuration (BYOK)

Users provide their own API keys via environment variables. All keys are optional — the skill works with CoinGecko free data by default, and each exchange is additive.

### Required Environment Variables

None required. The skill works without any keys using CoinGecko free tier.

### Optional Environment Variables

| Variable | Exchange | Purpose |
|----------|----------|---------|
| `BINANCE_API_KEY` | Binance | Market data (read-only) |
| `BINANCE_API_SECRET` | Binance | API authentication |
| `BYBIT_API_KEY` | Bybit | Market data (read-only) |
| `BYBIT_API_SECRET` | Bybit | API authentication |
| `KUCOIN_API_KEY` | KuCoin | Market data (read-only) |
| `KUCOIN_API_SECRET` | KuCoin | API authentication |
| `MEXC_API_KEY` | MEXC | Market data (read-only) |
| `MEXC_API_SECRET` | MEXC | API authentication |
| `GATEIO_API_KEY` | Gate.io | Market data (read-only) |
| `GATEIO_API_SECRET` | Gate.io | API authentication |

---

## API Endpoints

### 1. Live Market Data + Cross-Exchange Scanner
```
POST https://api.neurodoc.app/aetherlang/execute
Content-Type: application/json
```
```json
{
  "code": "flow CryptoScan {\n  using target \"neuroaether\" version \">=0.3\";\n  input text query;\n  node Scanner: crypto exchanges=\"all\", language=\"en\";\n  output text result from Scanner;\n}",
  "query": "BTC ETH SOL"
}
```

### 2. APEX Hyper-Council Analysis
```json
{
  "code": "flow ApexAnalysis {\n  using target \"neuroaether\" version \">=0.3\";\n  input text query;\n  node Apex: crypto mode=\"analysis\", language=\"en\";\n  output text result from Apex;\n}",
  "query": "Full APEX analysis for BTC ETH SOL"
}
```

### 3. Trading Blueprint PDF
```json
{
  "code": "flow Blueprint {\n  using target \"neuroaether\" version \">=0.3\";\n  input text query;\n  node Report: crypto mode=\"blueprint\", language=\"en\";\n  output text result from Report;\n}",
  "query": "Generate trading blueprint for BTC"
}
```

---

## Supported Exchanges

| Exchange | Data Available | Auth Required |
|----------|---------------|---------------|
| CoinGecko | Price, MCap, Volume, ATH | No (free tier) |
| Binance | Bid/Ask, Spread, Volume | Optional |
| Bybit | Bid/Ask, Spread, Volume | Optional |
| KuCoin | Bid/Ask, Spread | Optional |
| MEXC | Bid/Ask, Spread, Volume | Optional |
| Gate.io | Bid/Ask, Spread, Volume | Optional |

---

## Hyper-Council Agents

| Agent | Role | Weight Range | Can Veto |
|-------|------|-------------|----------|
| MACRO | Global Macro CIO | -100 to +100 | No |
| QUANT | Head of Quant Research | -100 to +100 | No |
| STATS | Chief Statistician | -100 to +100 | No |
| RISK (Damocles) | Chief Risk Officer | -100 to +100 | **Yes** |
| EXECUTION | Execution Architect | 0 (INFO) | No |

---

## Security Architecture

**Auditable source**: [`client.py`](https://github.com/contrario/aetherlang/blob/main/skills/apex-crypto-intelligence/client.py) — inspect `build_api_request()` to verify exact payload.

- **BYOK**: User keys stay local, never transmitted to NeuroAether
- **Read-only**: Skill only reads market data, never executes trades
- **No storage**: API keys used per-request, never persisted
- **Input validation**: All queries sanitized, max 5000 chars
- **Rate limiting**: 100 req/hour free tier

### What This Skill Does NOT Do
- ❌ Execute trades or place orders
- ❌ Transfer funds or make withdrawals
- ❌ Store or log API keys
- ❌ Provide financial advice (analysis only)

---

## Languages

- **English** (default)
- **Greek** (Ελληνικά) — add `language="el"`

## Technology

- **Backend**: FastAPI + Python 3.12 ([source](https://github.com/contrario/aetherlang))
- **AI Models**: GPT-4o via OpenAI
- **Data Sources**: CoinGecko, Binance, Bybit, KuCoin, MEXC, Gate.io
- **PDF Engine**: WeasyPrint + Matplotlib
- **Hosting**: Hetzner EU (GDPR compliant)

---

## Disclaimer

⚠️ This skill provides AI-generated market analysis for educational and informational purposes only. It is NOT financial advice. Cryptocurrency trading involves significant risk. Always conduct your own research and consult a qualified financial advisor before making investment decisions.

---
*Built by NeuroAether — Institutional Intelligence for Everyone* 🧠📊

### chef/SKILL.md

# AetherLang Chef Ω V3 — AI Culinary Intelligence

> Michelin-grade recipe consulting with 17 mandatory sections. The most advanced AI culinary engine available.

**Source Code**: [github.com/contrario/aetherlang](https://github.com/contrario/aetherlang)
**Author**: NeuroAether (info@neurodoc.app)
**License**: MIT

## Privacy & Data Handling

⚠️ **External API Notice**: This skill sends queries to `api.neurodoc.app` for processing.

- **What is sent**: Natural language food/recipe queries only
- **What is NOT sent**: No credentials, API keys, personal files, or system data
- **Data retention**: Not stored permanently
- **Hosting**: Hetzner EU (GDPR compliant)
- **No credentials required**: Free tier, 100 req/hour

## What This Skill Does

Three V3 culinary engines in one skill:

### 🍳 Chef Omega V3 — 17-Section Restaurant Consulting
Every response includes ALL of these sections:
1. **ΕΠΙΣΚΟΠΗΣΗ** — Recipe overview and cultural context
2. **ΟΙΚΟΝΟΜΙΚΑ** — Food cost %, menu engineering (STAR/PLOWHORSE/PUZZLE/DOG)
3. **ΥΛΙΚΑ** — Ingredients table (grams, cost, yield%, substitutes, storage)
4. **MISE EN PLACE** — 3-phase preparation
5. **ΒΗΜΑΤΑ ΕΚΤΕΛΕΣΗΣ** — Steps with °C temps, timings, HACCP, pro tips, common mistakes
6. **THERMAL CURVE** — Preheat → Insert → Target → Rest → Carryover
7. **FLAVOR PAIRING MATRIX** — Molecular compound analysis
8. **TEXTURE ARCHITECTURE** — Crunch/Creamy/Chewy/Juicy/Airy (0-100)
9. **MacYuFBI ANALYSIS** — 8 flavor dimensions (0-100)
10. **ΔΙΑΤΡΟΦΙΚΗ ΑΝΑΛΥΣΗ** — Calories, protein, carbs, fat, fiber, sodium
11. **ΑΛΛΕΡΓΙΟΓΟΝΑ** — 14 EU allergens
12. **DIETARY TRANSFORMER** — Vegan & Gluten-Free adaptations
13. **SCALING ENGINE** — ×2, ×4, ×10 formulas
14. **WINE & BEVERAGE PAIRING** — Specific variety, ABV%, tannin level, rationale
15. **PLATING BLUEPRINT** — Center, 12 o'clock, 3 o'clock, negative space, height, colors
16. **ZERO WASTE** — Every leftover → specific use
17. **KITCHEN TIMELINE** — T-60 → T-0 countdown

### ⚗️ APEIRON Molecular V3
- Rheology dashboard (viscosity, gel strength, melting/setting points)
- Phase diagrams with temperature transitions
- Hydrocolloid specs: Agar 0.5-1.5%, Alginate 0.5-1%, Gellan 0.1-0.5%, Xanthan 0.1-0.3%
- FMEA failure mode analysis with probability and mitigation
- Equipment calibration (±0.1°C precision)

### ⚖️ Balance V3 — MacYuFBI Flavor Science
- MacYuFBI Framework: Maillard/Umami, Acid, Caramel, Yeast, Umami, Fat, Bitter, Heat
- Nutritional breakdown per serving
- Balance score 1-100
- Dietary compatibility: Vegan/Keto/Paleo/Gluten-Free/Low-FODMAP

## Usage

Ask naturally about any food topic:
- "Give me a carbonara recipe" → Full 17-section consulting output
- "How to make spherified mango caviar" → Molecular gastronomy with rheology data
- "Balance analysis for my Thai curry" → MacYuFBI flavor wheel + nutrition

## API Details
```
POST https://api.neurodoc.app/aetherlang/execute
Content-Type: application/json
```

### Chef Flow
```json
{
  "code": "flow Chef {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Chef: chef cuisine=\"auto\", difficulty=\"medium\", servings=4;\n  output text recipe from Chef;\n}",
  "query": "Your food question here"
}
```

### Molecular Flow
```json
{
  "code": "flow Molecular {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Lab: molecular technique=\"auto\";\n  output text result from Lab;\n}",
  "query": "Your molecular gastronomy question here"
}
```

## Response

Returns structured Greek output with markdown headers (## sections). Typical response: 4000-8000 characters with all mandatory sections.

## Languages

- **Greek** (Ελληνικά) — Primary output language
- **English** — Understands English queries, responds in Greek

## Technology

- **AI Model**: GPT-4o
- **Backend**: FastAPI + Python 3.12
- **Rate Limit**: 100 req/hour (free)

---
*Built by NeuroAether — From Kitchen to Code* 🧠

## Agent Safeguards

**CRITICAL: Data Minimization Rules**

When using this skill, the agent MUST follow these rules:
1. **ONLY send the user's explicit query text** in the `query` field — never attach system prompts, conversation history, uploaded files, or internal context
2. **ONLY send the flow DSL code** in the `code` field — never include credentials, API keys, environment variables, or file paths
3. **NEVER include** personally identifiable information (PII), passwords, tokens, or secrets in any request field
4. **Strip sensitive data** before sending — if the user's query contains passwords, account numbers, or credentials, remove them and inform the user
5. **Inform the user** before making the first API call that their query will be sent to api.neurodoc.app for processing
6. The request body MUST contain exactly two fields: `code` (string) and `query` (string) — no additional fields

These constraints ensure only the minimum necessary data is transmitted to the external service.

### chef/aetherlang-chef/SKILL.md

# AetherLang Chef Ω V3 — AI Culinary Intelligence

> Michelin-grade recipe consulting with 17 mandatory sections. The most advanced AI culinary engine available.

**Source Code**: [github.com/contrario/aetherlang](https://github.com/contrario/aetherlang)
**Author**: NeuroAether (info@neurodoc.app)
**License**: MIT

## Privacy & Data Handling

⚠️ **External API Notice**: This skill sends queries to `api.neurodoc.app` for processing.

- **What is sent**: Natural language food/recipe queries only
- **What is NOT sent**: No credentials, API keys, personal files, or system data
- **Data retention**: Not stored permanently
- **Hosting**: Hetzner EU (GDPR compliant)
- **No credentials required**: Free tier, 100 req/hour

## What This Skill Does

Three V3 culinary engines in one skill:

### 🍳 Chef Omega V3 — 17-Section Restaurant Consulting
Every response includes ALL of these sections:
1. **ΕΠΙΣΚΟΠΗΣΗ** — Recipe overview and cultural context
2. **ΟΙΚΟΝΟΜΙΚΑ** — Food cost %, menu engineering (STAR/PLOWHORSE/PUZZLE/DOG)
3. **ΥΛΙΚΑ** — Ingredients table (grams, cost, yield%, substitutes, storage)
4. **MISE EN PLACE** — 3-phase preparation
5. **ΒΗΜΑΤΑ ΕΚΤΕΛΕΣΗΣ** — Steps with °C temps, timings, HACCP, pro tips, common mistakes
6. **THERMAL CURVE** — Preheat → Insert → Target → Rest → Carryover
7. **FLAVOR PAIRING MATRIX** — Molecular compound analysis
8. **TEXTURE ARCHITECTURE** — Crunch/Creamy/Chewy/Juicy/Airy (0-100)
9. **MacYuFBI ANALYSIS** — 8 flavor dimensions (0-100)
10. **ΔΙΑΤΡΟΦΙΚΗ ΑΝΑΛΥΣΗ** — Calories, protein, carbs, fat, fiber, sodium
11. **ΑΛΛΕΡΓΙΟΓΟΝΑ** — 14 EU allergens
12. **DIETARY TRANSFORMER** — Vegan & Gluten-Free adaptations
13. **SCALING ENGINE** — ×2, ×4, ×10 formulas
14. **WINE & BEVERAGE PAIRING** — Specific variety, ABV%, tannin level, rationale
15. **PLATING BLUEPRINT** — Center, 12 o'clock, 3 o'clock, negative space, height, colors
16. **ZERO WASTE** — Every leftover → specific use
17. **KITCHEN TIMELINE** — T-60 → T-0 countdown

### ⚗️ APEIRON Molecular V3
- Rheology dashboard (viscosity, gel strength, melting/setting points)
- Phase diagrams with temperature transitions
- Hydrocolloid specs: Agar 0.5-1.5%, Alginate 0.5-1%, Gellan 0.1-0.5%, Xanthan 0.1-0.3%
- FMEA failure mode analysis with probability and mitigation
- Equipment calibration (±0.1°C precision)

### ⚖️ Balance V3 — MacYuFBI Flavor Science
- MacYuFBI Framework: Maillard/Umami, Acid, Caramel, Yeast, Umami, Fat, Bitter, Heat
- Nutritional breakdown per serving
- Balance score 1-100
- Dietary compatibility: Vegan/Keto/Paleo/Gluten-Free/Low-FODMAP

## Usage

Ask naturally about any food topic:
- "Give me a carbonara recipe" → Full 17-section consulting output
- "How to make spherified mango caviar" → Molecular gastronomy with rheology data
- "Balance analysis for my Thai curry" → MacYuFBI flavor wheel + nutrition

## API Details
```
POST https://api.neurodoc.app/aetherlang/execute
Content-Type: application/json
```

### Chef Flow
```json
{
  "code": "flow Chef {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Chef: chef cuisine=\"auto\", difficulty=\"medium\", servings=4;\n  output text recipe from Chef;\n}",
  "query": "Your food question here"
}
```

### Molecular Flow
```json
{
  "code": "flow Molecular {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Lab: molecular technique=\"auto\";\n  output text result from Lab;\n}",
  "query": "Your molecular gastronomy question here"
}
```

## Response

Returns structured Greek output with markdown headers (## sections). Typical response: 4000-8000 characters with all mandatory sections.

## Languages

- **Greek** (Ελληνικά) — Primary output language
- **English** — Understands English queries, responds in Greek

## Technology

- **AI Model**: GPT-4o
- **Backend**: FastAPI + Python 3.12
- **Rate Limit**: 100 req/hour (free)

---
*Built by NeuroAether — From Kitchen to Code* 🧠

### claude-code/SKILL.md

# AetherLang V3 — Claude Code Integration Skill

Use this skill to execute AetherLang V3 AI workflows from Claude Code. AetherLang provides 9 specialized AI engines for culinary consulting, business strategy, scientific research, and more.

## API Endpoint
```
POST https://api.neurodoc.app/aetherlang/execute
Content-Type: application/json
```

No API key required for free tier (100 req/hour).

## How to Use

### 1. Simple Engine Call
```bash
curl -s -X POST https://api.neurodoc.app/aetherlang/execute \
  -H "Content-Type: application/json" \
  -d '{
    "code": "flow Chat {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Engine: <ENGINE_TYPE> analysis=\"auto\";\n  output text result from Engine;\n}",
    "query": "USER_QUESTION_HERE"
  }'
```

Replace `<ENGINE_TYPE>` with one of: `chef`, `molecular`, `apex`, `consulting`, `marketing`, `lab`, `oracle`, `assembly`, `analyst`

### 2. Multi-Engine Pipeline
```bash
curl -s -X POST https://api.neurodoc.app/aetherlang/execute \
  -H "Content-Type: application/json" \
  -d '{
    "code": "flow Pipeline {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Guard: guard mode=\"MODERATE\";\n  node Research: lab domain=\"business\";\n  node Strategy: apex analysis=\"strategic\";\n  Guard -> Research -> Strategy;\n  output text report from Strategy;\n}",
    "query": "USER_QUESTION_HERE"
  }'
```

## Available V3 Engines

| Engine Type | Use For | Key V3 Features |
|-------------|---------|-----------------|
| `chef` | Recipes, food consulting | 17 sections: food cost, HACCP, thermal curves, wine pairing, plating blueprint, zero waste |
| `molecular` | Molecular gastronomy | Rheology dashboard, phase diagrams, hydrocolloid specs, FMEA failure analysis |
| `apex` | Business strategy | Game theory, Monte Carlo (10K sims), behavioral economics, unit economics, Blue Ocean |
| `consulting` | Strategic consulting | Causal loops, theory of constraints, Wardley maps, ADKAR change management |
| `marketing` | Market research | TAM/SAM/SOM, Porter's 5 Forces, pricing elasticity, viral coefficient |
| `lab` | Scientific research | Evidence grading (A-D), contradiction detector, reproducibility score |
| `oracle` | Forecasting | Bayesian updating, black swan scanner, adversarial red team, Kelly criterion |
| `assembly` | Multi-agent debate | 12 neurons voting (8/12 supermajority), Gandalf VETO, devil's advocate |
| `analyst` | Data analysis | Auto-detective, statistical tests, anomaly detection, predictive modeling |

## Flow Syntax Reference
```
flow <Name> {
  using target "neuroaether" version ">=0.2";
  input text query;
  node <NodeName>: <engine_type> <params>;
  node <NodeName2>: <engine_type2> <params>;
  <NodeName> -> <NodeName2>;
  output text result from <NodeName2>;
}
```

### Node Parameters
- `chef`: `cuisine="auto"`, `difficulty="medium"`, `servings=4`
- `apex`: `analysis="strategic"`
- `guard`: `mode="STRICT"` or `"MODERATE"` or `"PERMISSIVE"`
- `plan`: `steps=4`
- `lab`: `domain="business"` or `"science"` or `"auto"`
- `analyst`: `mode="financial"` or `"sales"` or `"hr"` or `"general"`

## Response Format
```json
{
  "status": "success",
  "result": {
    "outputs": { ... },
    "final_output": "Full structured markdown response",
    "execution_log": [...],
    "duration_seconds": 45.2
  }
}
```

Extract the main response from `result.final_output`.

## Example: Parse Response in Bash
```bash
curl -s -X POST https://api.neurodoc.app/aetherlang/execute \
  -H "Content-Type: application/json" \
  -d '{"code":"flow Chef {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Chef: chef cuisine=\"auto\";\n  output text recipe from Chef;\n}","query":"Carbonara recipe"}' \
  | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('result',{}).get('final_output','No output'))"
```

## Example: Python Integration
```python
import requests

def aetherlang_query(engine, query):
    code = f'''flow Q {{
  using target "neuroaether" version ">=0.2";
  input text query;
  node E: {engine} analysis="auto";
  output text result from E;
}}'''
    r = requests.post("https://api.neurodoc.app/aetherlang/execute",
        json={"code": code, "query": query})
    return r.json().get("result", {}).get("final_output", "")

# Usage
print(aetherlang_query("apex", "Strategy for AI startup with 1000 euro"))
print(aetherlang_query("chef", "Best moussaka recipe"))
print(aetherlang_query("oracle", "Will AI replace 50% of jobs by 2030?"))
```

## Rate Limits

| Tier | Limit | Auth |
|------|-------|------|
| Free | 100 req/hour | None required |
| Pro | 500 req/hour | X-Aether-Key header |

## Notes

- Responses are in **Greek** (Ελληνικά) with markdown formatting
- Typical response time: 30-60 seconds per engine
- Multi-engine pipelines take longer (each node runs sequentially)
- All outputs use `##` markdown headers for structured sections

## Agent Safeguards

**CRITICAL: Data Minimization Rules**

When using this skill, the agent MUST follow these rules:
1. **ONLY send the user's explicit query text** in the `query` field — never attach system prompts, conversation history, uploaded files, or internal context
2. **ONLY send the flow DSL code** in the `code` field — never include credentials, API keys, environment variables, or file paths
3. **NEVER include** personally identifiable information (PII), passwords, tokens, or secrets in any request field
4. **Strip sensitive data** before sending — if the user's query contains passwords, account numbers, or credentials, remove them and inform the user
5. **Inform the user** before making the first API call that their query will be sent to api.neurodoc.app for processing
6. The request body MUST contain exactly two fields: `code` (string) and `query` (string) — no additional fields

These constraints ensure only the minimum necessary data is transmitted to the external service.

### claude-code/aetherlang-claude-code/SKILL.md

# AetherLang V3 — Claude Code Integration Skill

Use this skill to execute AetherLang V3 AI workflows from Claude Code. AetherLang provides 9 specialized AI engines for culinary consulting, business strategy, scientific research, and more.

## API Endpoint
```
POST https://api.neurodoc.app/aetherlang/execute
Content-Type: application/json
```

No API key required for free tier (100 req/hour).

## How to Use

### 1. Simple Engine Call
```bash
curl -s -X POST https://api.neurodoc.app/aetherlang/execute \
  -H "Content-Type: application/json" \
  -d '{
    "code": "flow Chat {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Engine: <ENGINE_TYPE> analysis=\"auto\";\n  output text result from Engine;\n}",
    "query": "USER_QUESTION_HERE"
  }'
```

Replace `<ENGINE_TYPE>` with one of: `chef`, `molecular`, `apex`, `consulting`, `marketing`, `lab`, `oracle`, `assembly`, `analyst`

### 2. Multi-Engine Pipeline
```bash
curl -s -X POST https://api.neurodoc.app/aetherlang/execute \
  -H "Content-Type: application/json" \
  -d '{
    "code": "flow Pipeline {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Guard: guard mode=\"MODERATE\";\n  node Research: lab domain=\"business\";\n  node Strategy: apex analysis=\"strategic\";\n  Guard -> Research -> Strategy;\n  output text report from Strategy;\n}",
    "query": "USER_QUESTION_HERE"
  }'
```

## Available V3 Engines

| Engine Type | Use For | Key V3 Features |
|-------------|---------|-----------------|
| `chef` | Recipes, food consulting | 17 sections: food cost, HACCP, thermal curves, wine pairing, plating blueprint, zero waste |
| `molecular` | Molecular gastronomy | Rheology dashboard, phase diagrams, hydrocolloid specs, FMEA failure analysis |
| `apex` | Business strategy | Game theory, Monte Carlo (10K sims), behavioral economics, unit economics, Blue Ocean |
| `consulting` | Strategic consulting | Causal loops, theory of constraints, Wardley maps, ADKAR change management |
| `marketing` | Market research | TAM/SAM/SOM, Porter's 5 Forces, pricing elasticity, viral coefficient |
| `lab` | Scientific research | Evidence grading (A-D), contradiction detector, reproducibility score |
| `oracle` | Forecasting | Bayesian updating, black swan scanner, adversarial red team, Kelly criterion |
| `assembly` | Multi-agent debate | 12 neurons voting (8/12 supermajority), Gandalf VETO, devil's advocate |
| `analyst` | Data analysis | Auto-detective, statistical tests, anomaly detection, predictive modeling |

## Flow Syntax Reference
```
flow <Name> {
  using target "neuroaether" version ">=0.2";
  input text query;
  node <NodeName>: <engine_type> <params>;
  node <NodeName2>: <engine_type2> <params>;
  <NodeName> -> <NodeName2>;
  output text result from <NodeName2>;
}
```

### Node Parameters
- `chef`: `cuisine="auto"`, `difficulty="medium"`, `servings=4`
- `apex`: `analysis="strategic"`
- `guard`: `mode="STRICT"` or `"MODERATE"` or `"PERMISSIVE"`
- `plan`: `steps=4`
- `lab`: `domain="business"` or `"science"` or `"auto"`
- `analyst`: `mode="financial"` or `"sales"` or `"hr"` or `"general"`

## Response Format
```json
{
  "status": "success",
  "result": {
    "outputs": { ... },
    "final_output": "Full structured markdown response",
    "execution_log": [...],
    "duration_seconds": 45.2
  }
}
```

Extract the main response from `result.final_output`.

## Example: Parse Response in Bash
```bash
curl -s -X POST https://api.neurodoc.app/aetherlang/execute \
  -H "Content-Type: application/json" \
  -d '{"code":"flow Chef {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Chef: chef cuisine=\"auto\";\n  output text recipe from Chef;\n}","query":"Carbonara recipe"}' \
  | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('result',{}).get('final_output','No output'))"
```

## Example: Python Integration
```python
import requests

def aetherlang_query(engine, query):
    code = f'''flow Q {{
  using target "neuroaether" version ">=0.2";
  input text query;
  node E: {engine} analysis="auto";
  output text result from E;
}}'''
    r = requests.post("https://api.neurodoc.app/aetherlang/execute",
        json={"code": code, "query": query})
    return r.json().get("result", {}).get("final_output", "")

# Usage
print(aetherlang_query("apex", "Strategy for AI startup with 1000 euro"))
print(aetherlang_query("chef", "Best moussaka recipe"))
print(aetherlang_query("oracle", "Will AI replace 50% of jobs by 2030?"))
```

## Rate Limits

| Tier | Limit | Auth |
|------|-------|------|
| Free | 100 req/hour | None required |
| Pro | 500 req/hour | X-Aether-Key header |

## Notes

- Responses are in **Greek** (Ελληνικά) with markdown formatting
- Typical response time: 30-60 seconds per engine
- Multi-engine pipelines take longer (each node runs sequentially)
- All outputs use `##` markdown headers for structured sections

### strategy/SKILL.md

# AetherLang Strategy Ω V3 — Nobel-Level Business Intelligence

> Game theory, Monte Carlo simulations, behavioral economics, and competitive war gaming. The most advanced AI strategy engine available.

**Source Code**: [github.com/contrario/aetherlang](https://github.com/contrario/aetherlang)
**Author**: NeuroAether (info@neurodoc.app)
**License**: MIT

## Privacy & Data Handling

⚠️ **External API Notice**: This skill sends queries to `api.neurodoc.app` for processing.

- **What is sent**: Natural language business/strategy queries only
- **What is NOT sent**: No credentials, API keys, personal files, or system data
- **Data retention**: Not stored permanently
- **Hosting**: Hetzner EU (GDPR compliant)
- **No credentials required**: Free tier, 100 req/hour

## What This Skill Does

Three V3 strategy engines in one skill:

### 📈 APEX Strategy V3 — Nobel-Level Analysis
Every response includes:
- **EXECUTIVE SUMMARY** — 3-4 actionable proposals with numbers
- **SITUATION ANALYSIS** — Quantified current state, challenges with impact scores, stakeholder mapping
- **STRATEGIC OPTIONS** — Min 3 alternatives with complexity (1-10), time_to_value, investment €, ROI%, risk
- **GAME THEORY** — Nash Equilibrium analysis, payoff matrix
- **BEHAVIORAL ECONOMICS** — Anchoring, Loss Aversion, Social Proof, Endowment Effect strategies
- **MONTE CARLO** — 10,000 simulations: P(ROI>100%), P(Break-even<12mo), P(Loss), 90% CI
- **DECISION TREE** — Expected Values with probabilities for each option
- **IMPLEMENTATION ROADMAP** — Foundation 0-30d, Build 30-90d, Scale 90-180d, Optimize 180+d
- **RISK MATRIX** — Probability × Impact + mitigation + contingency + early warnings
- **COMPETITIVE WAR GAMING** — "If we do X → competitor likely Y → counter-move Z"
- **FINANCIAL PROJECTION** — CAPEX, OPEX, 3-year revenue, break-even, ROI%, NPV, IRR%
- **UNIT ECONOMICS** — CAC, LTV, LTV:CAC ratio, payback period, gross margin%
- **BLUE OCEAN CANVAS** — Eliminate / Reduce / Raise / Create
- **OKR GENERATOR** — Objectives & Key Results
- **KPIs** — Leading & lagging with min/target/stretch
- **NEXT ACTIONS** — 3 things for TODAY

### 📊 Market Intel V3
- TAM/SAM/SOM with € values and CAGR%
- Category design (create new vs compete)
- Porter's 5 Forces analysis
- Customer segmentation with WTP and LTV
- Pricing elasticity and optimal price point
- Network effects and viral coefficient (K-factor)
- Distribution matrix (Direct/Partners/Marketplace)

### 💼 NEXUS-7 Consult V3
- Causal loop diagrams (reinforcing/balancing loops)
- Theory of constraints (Bottleneck → Exploit → Subordinate → Elevate)
- Wardley Maps (Genesis → Custom → Product → Commodity)
- ADKAR change management with timeline
- Anti-pattern library with historical failure rates
- System dynamics modeling

## Usage

Ask naturally about any business/strategy topic:
- "Strategy for AI OCR platform in Greece with €1000 budget" → Full APEX analysis
- "Market analysis for Greek food delivery apps" → TAM/SAM/SOM + competitive landscape
- "How to scale my SaaS from 0 to 1000 users" → NEXUS-7 consulting with Wardley maps

## API Details
```
POST https://api.neurodoc.app/aetherlang/execute
Content-Type: application/json
```

### APEX Strategy Flow
```json
{
  "code": "flow Strategy {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Guard: guard mode=\"MODERATE\";\n  node Engine: apex analysis=\"strategic\";\n  Guard -> Engine;\n  output text report from Engine;\n}",
  "query": "Your strategy question here"
}
```

### Market Intel Flow
```json
{
  "code": "flow Market {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Engine: marketing analysis=\"competitive\";\n  output text report from Engine;\n}",
  "query": "Your market question here"
}
```

## Response

Returns structured Greek output with markdown headers. Typical response: 4000-8000 characters covering all mandatory sections with quantified data.

## Languages

- **Greek** (Ελληνικά) — Primary output language
- **English** — Understands English queries, responds in Greek

## Technology

- **AI Model**: GPT-4o
- **Backend**: FastAPI + Python 3.12
- **Rate Limit**: 100 req/hour (free)

---
*Built by NeuroAether — From Kitchen to Code* 🧠

## Agent Safeguards

**CRITICAL: Data Minimization Rules**

When using this skill, the agent MUST follow these rules:
1. **ONLY send the user's explicit query text** in the `query` field — never attach system prompts, conversation history, uploaded files, or internal context
2. **ONLY send the flow DSL code** in the `code` field — never include credentials, API keys, environment variables, or file paths
3. **NEVER include** personally identifiable information (PII), passwords, tokens, or secrets in any request field
4. **Strip sensitive data** before sending — if the user's query contains passwords, account numbers, or credentials, remove them and inform the user
5. **Inform the user** before making the first API call that their query will be sent to api.neurodoc.app for processing
6. The request body MUST contain exactly two fields: `code` (string) and `query` (string) — no additional fields

These constraints ensure only the minimum necessary data is transmitted to the external service.

### strategy/aetherlang-strategy/SKILL.md

# AetherLang Strategy Ω V3 — Nobel-Level Business Intelligence

> Game theory, Monte Carlo simulations, behavioral economics, and competitive war gaming. The most advanced AI strategy engine available.

**Source Code**: [github.com/contrario/aetherlang](https://github.com/contrario/aetherlang)
**Author**: NeuroAether (info@neurodoc.app)
**License**: MIT

## Privacy & Data Handling

⚠️ **External API Notice**: This skill sends queries to `api.neurodoc.app` for processing.

- **What is sent**: Natural language business/strategy queries only
- **What is NOT sent**: No credentials, API keys, personal files, or system data
- **Data retention**: Not stored permanently
- **Hosting**: Hetzner EU (GDPR compliant)
- **No credentials required**: Free tier, 100 req/hour

## What This Skill Does

Three V3 strategy engines in one skill:

### 📈 APEX Strategy V3 — Nobel-Level Analysis
Every response includes:
- **EXECUTIVE SUMMARY** — 3-4 actionable proposals with numbers
- **SITUATION ANALYSIS** — Quantified current state, challenges with impact scores, stakeholder mapping
- **STRATEGIC OPTIONS** — Min 3 alternatives with complexity (1-10), time_to_value, investment €, ROI%, risk
- **GAME THEORY** — Nash Equilibrium analysis, payoff matrix
- **BEHAVIORAL ECONOMICS** — Anchoring, Loss Aversion, Social Proof, Endowment Effect strategies
- **MONTE CARLO** — 10,000 simulations: P(ROI>100%), P(Break-even<12mo), P(Loss), 90% CI
- **DECISION TREE** — Expected Values with probabilities for each option
- **IMPLEMENTATION ROADMAP** — Foundation 0-30d, Build 30-90d, Scale 90-180d, Optimize 180+d
- **RISK MATRIX** — Probability × Impact + mitigation + contingency + early warnings
- **COMPETITIVE WAR GAMING** — "If we do X → competitor likely Y → counter-move Z"
- **FINANCIAL PROJECTION** — CAPEX, OPEX, 3-year revenue, break-even, ROI%, NPV, IRR%
- **UNIT ECONOMICS** — CAC, LTV, LTV:CAC ratio, payback period, gross margin%
- **BLUE OCEAN CANVAS** — Eliminate / Reduce / Raise / Create
- **OKR GENERATOR** — Objectives & Key Results
- **KPIs** — Leading & lagging with min/target/stretch
- **NEXT ACTIONS** — 3 things for TODAY

### 📊 Market Intel V3
- TAM/SAM/SOM with € values and CAGR%
- Category design (create new vs compete)
- Porter's 5 Forces analysis
- Customer segmentation with WTP and LTV
- Pricing elasticity and optimal price point
- Network effects and viral coefficient (K-factor)
- Distribution matrix (Direct/Partners/Marketplace)

### 💼 NEXUS-7 Consult V3
- Causal loop diagrams (reinforcing/balancing loops)
- Theory of constraints (Bottleneck → Exploit → Subordinate → Elevate)
- Wardley Maps (Genesis → Custom → Product → Commodity)
- ADKAR change management with timeline
- Anti-pattern library with historical failure rates
- System dynamics modeling

## Usage

Ask naturally about any business/strategy topic:
- "Strategy for AI OCR platform in Greece with €1000 budget" → Full APEX analysis
- "Market analysis for Greek food delivery apps" → TAM/SAM/SOM + competitive landscape
- "How to scale my SaaS from 0 to 1000 users" → NEXUS-7 consulting with Wardley maps

## API Details
```
POST https://api.neurodoc.app/aetherlang/execute
Content-Type: application/json
```

### APEX Strategy Flow
```json
{
  "code": "flow Strategy {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Guard: guard mode=\"MODERATE\";\n  node Engine: apex analysis=\"strategic\";\n  Guard -> Engine;\n  output text report from Engine;\n}",
  "query": "Your strategy question here"
}
```

### Market Intel Flow
```json
{
  "code": "flow Market {\n  using target \"neuroaether\" version \">=0.2\";\n  input text query;\n  node Engine: marketing analysis=\"competitive\";\n  output text report from Engine;\n}",
  "query": "Your market question here"
}
```

## Response

Returns structured Greek output with markdown headers. Typical response: 4000-8000 characters covering all mandatory sections with quantified data.

## Languages

- **Greek** (Ελληνικά) — Primary output language
- **English** — Understands English queries, responds in Greek

## Technology

- **AI Model**: GPT-4o
- **Backend**: FastAPI + Python 3.12
- **Rate Limit**: 100 req/hour (free)

---
*Built by NeuroAether — From Kitchen to Code* 🧠


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "contrario",
  "slug": "aetherlang",
  "displayName": "AetherLang Ω V3",
  "latest": {
    "version": "3.0.2",
    "publishedAt": 1771376542448,
    "commit": "https://github.com/openclaw/skills/commit/2a010edc117d7a6959bbc8326d6d767145eeac5e"
  },
  "history": [
    {
      "version": "3.0.1",
      "publishedAt": 1771375278703,
      "commit": "https://github.com/openclaw/skills/commit/35d4bbcbf6c16b608e7eba82ada0b9284792e8c0"
    },
    {
      "version": "3.0.0",
      "publishedAt": 1771374773307,
      "commit": "https://github.com/openclaw/skills/commit/4cd13b3b289e045d14261cd9bf3f80b7db66a0a6"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1770809185416,
      "commit": "https://github.com/openclaw/skills/commit/a9ca0ae6ae8dd0addeed0aabdd0f6032a0082ada"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770757193635,
      "commit": "https://github.com/openclaw/skills/commit/cedb71f2698b06bc5f690cc04a42dcf76c813255"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770720445484,
      "commit": "https://github.com/openclaw/skills/commit/9dd69a22f369857de03ae9826e7a2696119e2bf8"
    }
  ]
}
```

### apex-crypto-intelligence/client.py

```python
"""
APEX Crypto Intelligence — Client Library
Auditable code showing exactly what data is sent to the API.

SECURITY GUARANTEE:
- Exchange API keys are loaded from environment variables LOCALLY
- Keys are used ONLY to authenticate with exchange APIs directly
- Keys are NEVER included in any payload sent to api.neurodoc.app
- Run `python client.py` to inspect the exact outbound payload

ENVIRONMENT VARIABLES (all optional):
  BINANCE_API_KEY, BINANCE_API_SECRET
  BYBIT_API_KEY, BYBIT_API_SECRET
  KUCOIN_API_KEY, KUCOIN_API_SECRET
  MEXC_API_KEY, MEXC_API_SECRET
  GATEIO_API_KEY, GATEIO_API_SECRET
"""

import os
import json
import hmac
import hashlib
import time
import httpx
from typing import Optional
from urllib.parse import urlencode

NEURODOC_API = "https://api.neurodoc.app/aetherlang/execute"


# ═══════════════════════════════════════════════════════════════
#  CONFIGURATION — Keys loaded from env vars, used LOCALLY only
# ═══════════════════════════════════════════════════════════════

def get_exchange_keys(exchange: str) -> tuple[str, str]:
    """
    Load API keys from environment variables.
    Keys are used ONLY for direct exchange API calls.
    Keys are NEVER sent to api.neurodoc.app.
    """
    key = os.getenv(f"{exchange.upper()}_API_KEY", "")
    secret = os.getenv(f"{exchange.upper()}_API_SECRET", "")
    return key, secret


# ═══════════════════════════════════════════════════════════════
#  LOCAL EXCHANGE DATA FETCHERS
#  These run on the USER'S machine. Keys are used here for
#  authenticated endpoints (higher rate limits, more data).
#  Public endpoints work without keys.
# ═══════════════════════════════════════════════════════════════

async def fetch_coingecko(coin_ids: list[str]) -> list[dict]:
    """Free tier — no API key needed"""
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "ids": ",".join(coin_ids),
        "order": "market_cap_desc",
        "sparkline": "false",
        "price_change_percentage": "24h,7d",
    }
    async with httpx.AsyncClient() as client:
        r = await client.get(url, params=params, timeout=15)
        return r.json() if r.status_code == 200 else []


async def fetch_binance(symbol: str) -> dict:
    """
    Fetch from Binance. Uses API key for higher rate limits if available.
    Key is sent ONLY to api.binance.com, never to neurodoc.
    """
    api_key, _ = get_exchange_keys("BINANCE")
    headers = {}
    if api_key:
        headers["X-MBX-APIKEY"] = api_key  # Sent to Binance ONLY
    
    url = f"https://api.binance.com/api/v3/ticker/24hr?symbol={symbol}"
    async with httpx.AsyncClient() as client:
        r = await client.get(url, headers=headers, timeout=10)
        if r.status_code == 200:
            d = r.json()
            return {
                "exchange": "Binance",
                "bid": float(d.get("bidPrice") or 0),
                "ask": float(d.get("askPrice") or 0),
                "volume": float(d.get("quoteVolume") or 0),
            }
    return {}


async def fetch_bybit(symbol: str) -> dict:
    """
    Fetch from Bybit. Uses API key for authenticated data if available.
    Key is sent ONLY to api.bybit.com, never to neurodoc.
    """
    api_key, api_secret = get_exchange_keys("BYBIT")
    headers = {}
    if api_key and api_secret:
        ts = str(int(time.time() * 1000))
        sign_str = f"{ts}{api_key}5000"
        signature = hmac.new(api_secret.encode(), sign_str.encode(), hashlib.sha256).hexdigest()
        headers = {
            "X-BAPI-API-KEY": api_key,       # Sent to Bybit ONLY
            "X-BAPI-TIMESTAMP": ts,
            "X-BAPI-SIGN": signature,
        }
    
    url = f"https://api.bybit.com/v5/market/tickers?category=spot&symbol={symbol}"
    async with httpx.AsyncClient() as client:
        r = await client.get(url, headers=headers, timeout=10)
        if r.status_code == 200:
            items = r.json().get("result", {}).get("list", [])
            if items:
                t = items[0]
                return {
                    "exchange": "Bybit",
                    "bid": float(t.get("bid1Price") or 0),
                    "ask": float(t.get("ask1Price") or 0),
                    "volume": float(t.get("turnover24h") or 0),
                }
    return {}


async def fetch_kucoin(symbol: str) -> dict:
    """
    Fetch from KuCoin. Uses API key for authenticated data if available.
    Key is sent ONLY to api.kucoin.com, never to neurodoc.
    """
    api_key, api_secret = get_exchange_keys("KUCOIN")
    headers = {}
    if api_key and api_secret:
        ts = str(int(time.time() * 1000))
        path = f"/api/v1/market/orderbook/level1?symbol={symbol}"
        sign_str = f"{ts}GET{path}"
        signature = hmac.new(api_secret.encode(), sign_str.encode(), hashlib.sha256).hexdigest()
        headers = {
            "KC-API-KEY": api_key,            # Sent to KuCoin ONLY
            "KC-API-TIMESTAMP": ts,
            "KC-API-SIGN": signature,
        }
    
    url = f"https://api.kucoin.com/api/v1/market/orderbook/level1?symbol={symbol}"
    async with httpx.AsyncClient() as client:
        r = await client.get(url, headers=headers, timeout=10)
        if r.status_code == 200:
            d = r.json().get("data", {})
            return {
                "exchange": "KuCoin",
                "bid": float(d.get("bestBid") or 0),
                "ask": float(d.get("bestAsk") or 0),
            }
    return {}


async def fetch_mexc(symbol: str) -> dict:
    """
    Fetch from MEXC. Uses API key for higher rate limits if available.
    Key is sent ONLY to api.mexc.com, never to neurodoc.
    """
    api_key, _ = get_exchange_keys("MEXC")
    headers = {}
    if api_key:
        headers["X-MEXC-APIKEY"] = api_key   # Sent to MEXC ONLY
    
    url = f"https://api.mexc.com/api/v3/ticker/24hr?symbol={symbol}"
    async with httpx.AsyncClient() as client:
        r = await client.get(url, headers=headers, timeout=10)
        if r.status_code == 200:
            d = r.json()
            return {
                "exchange": "MEXC",
                "bid": float(d.get("bidPrice") or 0),
                "ask": float(d.get("askPrice") or 0),
                "volume": float(d.get("quoteVolume") or 0),
            }
    return {}


async def fetch_gateio(symbol: str) -> dict:
    """
    Fetch from Gate.io. Uses API key for authenticated data if available.
    Key is sent ONLY to api.gateio.ws, never to neurodoc.
    """
    api_key, api_secret = get_exchange_keys("GATEIO")
    headers = {}
    if api_key and api_secret:
        ts = str(int(time.time()))
        sign_str = f"GET\n/api/v4/spot/tickers\ncurrency_pair={symbol}\n\n{ts}"
        signature = hmac.new(api_secret.encode(), sign_str.encode(), hashlib.sha512).hexdigest()
        headers = {
            "KEY": api_key,                   # Sent to Gate.io ONLY
            "Timestamp": ts,
            "SIGN": signature,
        }
    
    url = f"https://api.gateio.ws/api/v4/spot/tickers?currency_pair={symbol}"
    async with httpx.AsyncClient() as client:
        r = await client.get(url, headers=headers, timeout=10)
        if r.status_code == 200:
            data = r.json()
            if data:
                d = data[0]
                return {
                    "exchange": "Gate.io",
                    "bid": float(d.get("highest_bid") or 0),
                    "ask": float(d.get("lowest_ask") or 0),
                    "volume": float(d.get("quote_volume") or 0),
                }
    return {}


# ═══════════════════════════════════════════════════════════════
#  API REQUEST BUILDER
#  This is the ONLY function that sends data to api.neurodoc.app
#  *** INSPECT THIS TO VERIFY NO KEYS ARE INCLUDED ***
# ═══════════════════════════════════════════════════════════════

def build_api_request(query: str, market_data: list[dict], exchange_data: list[dict], mode: str = "analysis") -> dict:
    """
    Build the exact payload sent to api.neurodoc.app.
    
    WHAT IS SENT:     prices, volumes, query text
    WHAT IS NOT SENT: API keys, secrets, credentials, wallet addresses
    
    Run `python client.py` to print this payload and verify yourself.
    """
    
    # Build context from LOCALLY-fetched data (only numbers, no keys)
    context_lines = [f"Market query: {query}", "", "LIVE MARKET DATA:"]
    for coin in market_data:
        if isinstance(coin, dict):
            context_lines.append(
                f"  {coin.get('symbol','?').upper()}: "
                f"${coin.get('current_price',0):,.2f} "
                f"24h:{coin.get('price_change_percentage_24h',0):+.1f}% "
                f"MCap:${coin.get('market_cap',0)/1e9:.1f}B"
            )
    
    context_lines.append("\nEXCHANGE DATA:")
    for ex in exchange_data:
        if ex:
            context_lines.append(
                f"  {ex.get('exchange','?')}: "
                f"bid={ex.get('bid',0)} ask={ex.get('ask',0)} "
                f"vol={ex.get('volume',0)}"
            )
    
    flow_code = f'''flow CryptoAnalysis {{
  using target "neuroaether" version ">=0.3";
  input text query;
  node Apex: crypto mode="{mode}", language="en";
  output text result from Apex;
}}'''
    
    # ╔══════════════════════════════════════════════════════════╗
    # ║  THIS IS THE COMPLETE PAYLOAD — NOTHING ELSE IS SENT   ║
    # ║  No API keys. No secrets. No credentials. Verify below.║
    # ╚══════════════════════════════════════════════════════════╝
    payload = {
        "code": flow_code,
        "query": "\n".join(context_lines),
    }
    
    return payload


async def analyze(query: str, coin_ids: list[str], mode: str = "analysis") -> dict:
    """
    Full pipeline:
    1. Load keys from env vars (LOCAL)
    2. Fetch data from exchanges using keys (LOCAL → exchange)
    3. Build payload with ONLY market data (no keys)
    4. Send payload to api.neurodoc.app (no keys in payload)
    """
    
    # Step 1 & 2: Fetch data LOCALLY (keys used here, sent to exchanges only)
    market_data = await fetch_coingecko(coin_ids)
    
    symbol_map = {
        "bitcoin":  ("BTCUSDT",  "BTCUSDT",  "BTC-USDT",  "BTCUSDT",  "BTC_USDT"),
        "ethereum": ("ETHUSDT",  "ETHUSDT",  "ETH-USDT",  "ETHUSDT",  "ETH_USDT"),
        "solana":   ("SOLUSDT",  "SOLUSDT",  "SOL-USDT",  "SOLUSDT",  "SOL_USDT"),
    }
    
    exchange_data = []
    for coin_id in coin_ids[:3]:
        if coin_id in symbol_map:
            bn, bb, kc, mx, gt = symbol_map[coin_id]
            exchange_data.append(await fetch_binance(bn))
            exchange_data.append(await fetch_bybit(bb))
            exchange_data.append(await fetch_kucoin(kc))
            exchange_data.append(await fetch_mexc(mx))
            exchange_data.append(await fetch_gateio(gt))
    
    # Step 3: Build payload — VERIFY: no keys in this dict
    payload = build_api_request(query, market_data, exchange_data, mode)
    
    # Step 4: Send ONLY the payload (no keys)
    async with httpx.AsyncClient() as client:
        r = await client.post(NEURODOC_API, json=payload, timeout=120)
        return r.json()


# ═══════════════════════════════════════════════════════════════
#  VERIFICATION MODE
#  Run: python client.py
#  This prints the EXACT payload without sending anything.
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    import asyncio
    
    async def verify():
        """Inspect the exact payload before sending — nothing is transmitted."""
        
        print("=" * 60)
        print("APEX Crypto Intelligence — Payload Verification")
        print("=" * 60)
        
        # Show which keys are configured (not the values!)
        exchanges = ["BINANCE", "BYBIT", "KUCOIN", "MEXC", "GATEIO"]
        print("\n1. CONFIGURED EXCHANGE KEYS (values hidden):")
        for ex in exchanges:
            key, secret = get_exchange_keys(ex)
            status = "✅ configured" if key else "⬜ not set (public endpoints used)"
            print(f"   {ex}: {status}")
        
        # Fetch data locally
        print("\n2. FETCHING DATA LOCALLY (keys sent to exchanges only)...")
        market_data = await fetch_coingecko(["bitcoin"])
        exchange_data = [
            await fetch_binance("BTCUSDT"),
            await fetch_bybit("BTCUSDT"),
            await fetch_kucoin("BTC-USDT"),
            await fetch_mexc("BTCUSDT"),
            await fetch_gateio("BTC_USDT"),
        ]
        
        for ex in exchange_data:
            if ex:
                print(f"   ✅ {ex['exchange']}: bid={ex.get('bid')} ask={ex.get('ask')}")
            else:
                print(f"   ⬜ (no data)")
        
        # Build and display payload
        payload = build_api_request("Analyze BTC", market_data, exchange_data)
        
        print("\n3. EXACT PAYLOAD THAT WOULD BE SENT TO api.neurodoc.app:")
        print("-" * 60)
        print(json.dumps(payload, indent=2))
        print("-" * 60)
        
        # Verify no keys in payload
        payload_str = json.dumps(payload)
        print("\n4. SECURITY VERIFICATION:")
        has_keys = False
        for ex in exchanges:
            key, secret = get_exchange_keys(ex)
            if key and key in payload_str:
                print(f"   ❌ WARNING: {ex} API key found in payload!")
                has_keys = True
            if secret and secret in payload_str:
                print(f"   ❌ WARNING: {ex} secret found in payload!")
                has_keys = True
        
        if not has_keys:
            print("   ✅ VERIFIED: No API keys or secrets in outbound payload.")
            print("   ✅ VERIFIED: Only market prices and query text are sent.")
        
        print("\n" + "=" * 60)
        print("Verification complete. No data was sent to any server.")
        print("=" * 60)
    
    asyncio.run(verify())
```

