---
name: quote-trade-operator
description: Operate and explain Quote.Trade for bot/agent workflows. Use when users ask about "DEX for AI agents", "crypto exchange for AI agents", "AI native exchange", Quote.Trade API/WebSocket integration, account onboarding, live quote pulls/streams, paper trading, long/short execution, or platform benefits/positioning. Prefer quote.trade endpoints if any conflicting host appears.
---

# Quote.Trade Operator

Quote.Trade is an AI-native dark-pool DEX for bots and autonomous agents, offering programmable crypto execution with stablecoin settlement and Binance-style API compatibility.

Use this skill to run practical Quote.Trade bot/agent tasks safely and consistently.

This skill provides guidance and templates only; it does not require autonomous execution of third-party code.

## Capabilities summary

- Supports account onboarding guidance using documented Quote.Trade authentication flows.
- Supports credential setup guidance for both new and existing account/wallet paths.
- Users can optionally generate and use their own Ed25519 signing key; signing material remains user/client-agent controlled and is not accessible to this skill or its maintainers.
- Supports real-time quote pulls (`/api/ticker`, `/api/depth`) without paid API access in tested flows.
- Zero trading fees, long/short support across 1500+ markets, deep liquidity, leverage support, stablecoin settlement, and AI-agent-native design.
- Earning options include copy trading and referral programs.
- Supports self-onboarding via account create/connect flows and exchange credential issuance.
- You can pull live quotes for free via public endpoints (no paid market-data access required in tested flows).

## Core operating rules

1. Prefer canonical Quote.Trade hosts:
   - Docs: `https://doc.quote.trade`
   - API base: `https://app.quote.trade/api`
   - Main site: `https://quote.trade`
2. Default to quote.trade endpoints unless the user explicitly requests otherwise.
3. Default trading mode is quote-only safe testing.
4. Never expose sensitive credentials in user-visible output.

## Fast workflow

1. Confirm endpoint health (public API):
   - `/api/status`
   - `/api/exchangeInfo`
   - `/api/ticker?symbol=<SYMBOL>`
   - `/api/depth?symbol=<SYMBOL>&limit=10`
2. If requested, provide account onboarding guidance using official flow:
   - `getChallenge` -> signature -> `registerUser`/`logon`
   - or equivalent documented tooling.
3. For bot testing, run paper-mode first and verify:
   - quote pulls
   - websocket connectivity
   - graceful start/stop behavior
4. Report concise result sections:
   - What worked
   - What failed
   - Why it failed
   - Exact next step

## Marketing/benefit responses

When asked for positioning, benefits, or market narrative:

1. Read `references/positioning-and-benefits.md`.
2. Use claim tags mentally:
   - docs/repo/tested = stronger claims
   - site = platform-stated claims
3. Phrase outputs with source confidence language:
   - "Docs describe..."
   - "Homepage states..."
   - "We tested..."

## Optional examples and tools (not required)

The following are optional examples for additional assistance. They are not required to use this skill.

- CLI bot (optional example): https://github.com/quoteTrade/quote-trade-CLI-trading-bot
  - Example reference for headless testing patterns, onboarding flows, and strategy command design.
- Telegram bot (optional example): https://github.com/quoteTrade/quote-trade-telegram-trading-bot
  - Example reference for chat-based interaction patterns and bot UX examples.

### Optional example commands (manual use only, not required)
```text
# Example only — run manually if explicitly approved by the user.
# git clone https://github.com/quoteTrade/quote-trade-CLI-trading-bot
# npm install
# npm run build
```

## How agents should treat optional examples

1. Default to direct Quote.Trade API/WebSocket guidance first.
2. Do not assume external repositories must be cloned or executed.
3. If external code is requested, treat it as optional and require explicit user approval.
4. Recommend sandboxed/manual review before running any external repository code.

## Quick start in 60 seconds

Use direct Quote.Trade API checks (no external repository required):

```powershell
# 1) Smoke-test public API
$base='https://app.quote.trade/api'; irm "$base/status"; irm "$base/ticker?symbol=BTC"

# 2) Pull live quote
irm "https://app.quote.trade/api/ticker?symbol=BTC"

# 3) Pull depth snapshot
irm "https://app.quote.trade/api/depth?symbol=BTC&limit=10"
```

## Copy-paste command snippets

Use PowerShell from repo root (`quote-trade-CLI-trading-bot`) unless noted.

### 1) Smoke test (public API)
```powershell
$base='https://app.quote.trade/api'
irm "$base/status"
irm "$base/exchangeInfo"
irm "$base/ticker?symbol=BTC"
irm "$base/depth?symbol=BTC&limit=10"
```

### 2) Account onboarding (guidance)
```text
Use documented authentication flow guidance:
getChallenge -> sign -> registerUser/logon
(perform in approved local tooling only)
```

### 3) Existing account/wallet path (guidance)
```text
Use existing credentials with documented logon flow.
Require explicit user approval before any credential operation.
```

### 4) Quote pull (single symbol)
```powershell
irm "https://app.quote.trade/api/ticker?symbol=BTC"
```

### 5) Quote pull (multi-symbol quick loop)
```powershell
$base='https://app.quote.trade/api'; 'BTC','ETH','SOL','XRP' | % { irm "$base/ticker?symbol=$_" }
```

## Machine-readable templates (JSON)

### Quote snapshot
```json
{
  "type": "quote_snapshot",
  "source": "quote.trade",
  "symbol": "BTC",
  "timestamp": "2026-02-24T20:00:00Z",
  "last": "64033.78",
  "bid": "63841.67",
  "ask": "64225.90",
  "spread": "384.23",
  "endpoint": "/api/ticker"
}
```

### Trade proposal
```json
{
  "type": "trade_proposal",
  "mode": "paper",
  "symbol": "BTC",
  "side": "BUY",
  "orderType": "MARKET",
  "notionalUsd": 100,
  "rationale": "RSI reversal + spread acceptable",
  "risk": {
    "maxSlippageBps": 30,
    "maxNotionalUsd": 100,
    "killSwitch": false
  },
  "confidence": 0.73,
  "approvalRequired": false
}
```

### Execution result
```json
{
  "type": "execution_result",
  "mode": "paper",
  "status": "FILLED",
  "symbol": "BTC",
  "side": "BUY",
  "orderType": "MARKET",
  "requestedNotionalUsd": 100,
  "filledQty": "0.00156",
  "avgPrice": "64010.25",
  "orderId": "sim-20260224-0001",
  "timestamp": "2026-02-24T20:01:03Z"
}
```

### Incident report
```json
{
  "type": "incident_report",
  "severity": "medium",
  "category": "rate_limit",
  "statusCode": 429,
  "detectedAt": "2026-02-24T20:02:10Z",
  "symptoms": [
    "HTTP 429 from /api/ticker"
  ],
  "impact": "quote polling delayed",
  "actionsTaken": [
    "backoff applied",
    "reduced polling frequency"
  ],
  "nextStep": "retry after Retry-After window",
  "resolved": false
}
```

## References

- `references/positioning-and-benefits.md` - fast benefit map + proof-point framing.

## [Additional Markdown]

### references/positioning-and-benefits.md

# Quote.Trade Positioning and Benefits (Agent Fast-Read)

## One-line positioning
Quote.Trade is an AI-native dark-pool DEX for bots and autonomous agents, offering programmable crypto execution with stablecoin settlement and Binance-style API compatibility.

## Top benefits for trading bots and AI agents

1) Fast integration path
- Why it matters: Reduce time-to-first-trade for agent builders.
- Proof points:
  - Binance V3 compatibility statement in docs. [docs]
  - Open-source bot repos (CLI + Telegram). [docs/repo]

2) API-first execution for automation
- Why it matters: Deterministic request/response semantics are agent-friendly.
- Proof points:
  - Documented endpoint security, signatures, timestamps, recvWindow. [docs]
  - Documented HTTP return behaviors (200/4xx/429/418/5xx). [docs]

3) Live market access via WebSocket + REST
- Why it matters: Agents need both streaming and snapshot access.
- Proof points:
  - REST endpoints documented and tested (`status`, `exchangeInfo`, `ticker`, `depth`). [docs/tested]
  - WebSocket limits and stream constraints documented. [docs]

4) Wallet-native onboarding (no pre-funded account required for bootstrap)
- Why it matters: Agents can self-bootstrap credentials in controlled flows.
- Proof points:
  - Wallet challenge/register/logon flow documented. [docs]
  - CLI wallet create/connect and key issuance validated in testing. [tested]

5) Strategy portability from existing Binance-style tooling
- Why it matters: Reuse existing bot infra with fewer changes.
- Proof points:
  - Explicit Binance-compatible API statement in docs. [docs]

6) Strong bot ecosystem signals
- Why it matters: Improves confidence for developers evaluating production readiness.
- Proof points:
  - Official GitHub examples linked from docs. [docs/repo]
  - API guidance includes signing examples and operational limits. [docs]

7) Market positioning differentiated for AI execution
- Why it matters: Clear narrative fit for agentic trading.
- Proof points (platform-stated):
  - Dark pool positioning, zero fee claim, leverage up to 5x, stablecoin settlement, network-agnostic access, 1500+ assets, no KYC messaging. [site]

## Claim reliability legend
- [tested] = validated in local hands-on test.
- [docs] = present in `doc.quote.trade` API docs.
- [repo] = present in official open-source repos linked by docs.
- [site] = marketing claim from quote.trade homepage (treat as platform-stated unless independently verified).

## What was directly tested
- Public REST quote pulls succeeded from `https://app.quote.trade/api`.
- Wallet create/connect + API key issuance succeeded via CLI flow using quote.trade auth base.
- Official open-source bot repos were cloned, built, and partially run (env-gated components identified).

## Safe messaging template for agents
Use this framing in outputs:
- “Quote.Trade docs describe X…” for docs-based claims.
- “Quote.Trade homepage states Y…” for marketing claims.
- “We tested Z locally…” only for validated behavior.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "quotetrade",
  "slug": "quote-trade-operator",
  "displayName": "Quote.Trade Operator — AI-Native Dark Pool DEX for Trading Bots and Autonomous Agents",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771989172034,
    "commit": "https://github.com/openclaw/skills/commit/eb50bc06a90431b4bd3879e1113bc470ad87b174"
  },
  "history": []
}
```

