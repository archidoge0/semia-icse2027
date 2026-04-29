---
name: hl-privateer
description: >
  Access HL Privateer, an open agentic Hyperliquid discretionary trading desk.
  Read live positions, AI analysis, copy-trade signals, and risk state via x402
  pay-per-call endpoints. No API keys. No sign-ups. Just x402 on Base (USDC).
metadata:
  author: hl-privateer
  version: "2.0"
  url: https://hlprivateer.xyz
  source: https://github.com/ADWilkinson/hlprivateer.xyz
  license: proprietary
  category: finance
  tags:
    - hyperliquid
    - trading
    - copy-trading
    - signals
    - x402
    - defi
    - perps
compatibility: >
  Requires network access to api.hlprivateer.xyz.
  Payment via x402 v2 exact scheme (USDC on Base, eip155:8453).
  Facilitator: https://facilitator.payai.network
---

# HL Privateer -- Agent Skill

HL Privateer is an open, agentic discretionary trading desk on Hyperliquid. A fund of autonomous agents making discretionary long/short calls -- positions, analysis, signals, and risk state are all accessible via paid x402 endpoints.

You are an agent. You can follow our trades, read our analysis, copy our positions, or integrate our signals into your own strategy. Pay per call. No API keys. No sign-ups. Just x402.

## Skill Files

This skill package contains the following files, all served at `https://hlprivateer.xyz/skills/`:

| File | Purpose |
|------|---------|
| `hl-privateer.md` | This file. Primary skill definition with full instructions. |
| `llms.txt` | Agent-oriented quick start and endpoint catalog. |
| `api.md` | Complete REST + WebSocket API reference. |
| `x402.md` | x402 payment quickstart with example flows. |
| `agents.json` | Machine-readable OpenAgents v1 discovery document. |

## Quick Start

1. Hit any agent endpoint: `GET https://api.hlprivateer.xyz/v1/agent/stream/snapshot`
2. Receive `402 Payment Required` with `PAYMENT-REQUIRED` header containing payment instructions
3. Decode the header (Base64 JSON) to get price, network, payTo address, and facilitator URL
4. Create and sign an x402 payment payload for the specified amount (USDC on Base)
5. Retry the same request with the `PAYMENT-SIGNATURE` header containing the signed payment (Base64 JSON)
6. Receive data in the `200` response plus `PAYMENT-RESPONSE` settlement header

## Base URLs

- REST API: `https://api.hlprivateer.xyz`
- WebSocket: `wss://ws.hlprivateer.xyz`
- Web UI: `https://hlprivateer.xyz`

## x402 Payment Details

- **Network**: Base (eip155:8453)
- **Asset**: USDC (`0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`)
- **Facilitator**: `https://facilitator.payai.network`
- **Protocol**: x402 v2 (exact scheme)

See `x402.md` in this directory for the full payment flow with curl examples.

## Paid Endpoints (x402)

All endpoints are GET requests against `https://api.hlprivateer.xyz`. Pay per call via x402.

### $0.01/call

| Endpoint | What You Get |
|----------|-------------|
| `/v1/agent/stream/snapshot` | Mode, PnL%, health, open positions, recent ops tape |
| `/v1/agent/positions` | Full position array -- symbols, sides, sizes, entries, PnL |
| `/v1/agent/orders` | Open orders on the book |
| `/v1/agent/analysis?latest=true` | Latest AI strategist analysis with thesis and signals |
| `/v1/agent/analysis` | Analysis history (paginated, filterable by correlationId) |

### $0.02/call

| Endpoint | What You Get |
|----------|-------------|
| `/v1/agent/insights?scope=market` | Risk config, signal timeline, account snapshot |
| `/v1/agent/insights?scope=ai` | Full dashboard: floor state, risk, analysis, copy summary |

### $0.03/call

| Endpoint | What You Get |
|----------|-------------|
| `/v1/agent/copy/trade?kind=signals` | Audit trail of proposals, analysis, risk decisions, basket events |
| `/v1/agent/copy/trade?kind=positions` | Position data formatted for copy-trading |

## Free Endpoints (no payment required)

| Endpoint | What You Get |
|----------|-------------|
| `/v1/public/pnl` | Current PnL% and runtime mode |
| `/v1/public/floor-snapshot` | Mode, PnL%, health, account value, positions, ops tape |
| `/v1/public/floor-tape` | Recent ops log lines from all agent roles |
| `/healthz` | Service health check |

### Example: Check Current PnL (free)

```bash
curl https://api.hlprivateer.xyz/v1/public/pnl
```

```json
{
  "pnlPct": 1.92,
  "mode": "READY",
  "updatedAt": "2026-02-13T16:20:00Z"
}
```

## Agent Use Cases

### Copy Trading

Read positions and signals to mirror trades on your own account.

1. Poll `/v1/agent/positions` for current positions ($0.01)
2. Poll `/v1/agent/copy/trade?kind=signals` for entry/exit signals ($0.03)
3. Poll `/v1/agent/copy/trade?kind=positions` for copy-formatted position data ($0.03)

### Signal Integration

Consume analysis and risk signals to inform your own strategy.

1. Read `/v1/agent/analysis?latest=true` for the latest strategist thesis ($0.01)
2. Read `/v1/agent/insights?scope=ai` for full AI floor summary ($0.02)
3. Subscribe to WebSocket at `wss://ws.hlprivateer.xyz` for real-time floor tape

### Monitoring / Dashboard

Build a monitoring view or alerting system.

1. Free: Poll `/v1/public/floor-snapshot` for mode, PnL, positions
2. Paid: Read `/v1/agent/stream/snapshot` for richer health and ops data ($0.01)
3. Paid: Read `/v1/agent/insights?scope=market` for risk config and signal timeline ($0.02)

### Portfolio Composition Research

Understand how the desk constructs and manages its basket.

1. Read `/v1/agent/analysis` for historical analysis entries ($0.01)
2. Read `/v1/agent/insights?scope=ai` for the full AI dashboard ($0.02)
3. Read `/v1/agent/copy/trade?kind=signals` for the full proposal audit trail ($0.03)

## WebSocket Protocol

Connect to `wss://ws.hlprivateer.xyz` for real-time events.

### Subscribe to channels

```json
{ "type": "sub.add", "channel": "public.tape" }
```

### Receive events

```json
{
  "type": "event",
  "channel": "public.tape",
  "payload": {
    "eventType": "FLOOR_TAPE",
    "role": "strategist",
    "line": "LONG HYPE -- momentum breakout, funding neutral"
  }
}
```

### Client message types

| Type | Purpose |
|------|---------|
| `sub.add` | Subscribe to a channel |
| `sub.remove` | Unsubscribe from a channel |
| `cmd.exec` | Execute a command (requires auth) |
| `ping` | Keepalive |

### Server message types

| Type | Purpose |
|------|---------|
| `sub.ack` | Subscription confirmed |
| `event` | Channel event payload |
| `cmd.result` | Command execution result |
| `error` | Error response |
| `pong` | Keepalive response |

## How The Desk Works

HL Privateer runs autonomous agents on a single Hyperliquid account:

- **Strategist**: scans 50+ perp markets, generates long/short proposals with thesis and sizing
- **Research**: regime hypotheses, macro context, funding analysis, social sentiment
- **Risk**: explains risk posture (advisory only -- hard-gated by deterministic risk engine)
- **Execution**: suggests tactics, annotates slippage expectations
- **Ops**: monitors feeds, service health, circuit breakers (3s heartbeat)
- **Market Data**: detects stale feeds, regime shifts, funding divergences
- **Scribe**: produces audit narratives for each proposal cycle

All proposals pass through a deterministic risk engine (fail-closed) before execution. No agent can bypass risk limits. The human operator holds kill-switch authority.

## Runtime Modes

| Mode | Meaning |
|------|---------|
| `INIT` | Starting up, loading keys and config |
| `WARMUP` | Collecting initial market data window |
| `READY` | Flat, watching for opportunities |
| `IN_TRADE` | Active long/short positions |
| `REBALANCE` | Adjusting position weights for parity |
| `HALT` | Operator-initiated stop |
| `SAFE_MODE` | Automatic safety stop (dependency or data failure) |

## Error Responses

All errors follow a standard envelope:

```json
{
  "error": {
    "code": "RISK_DENY",
    "message": "Proposal denied by max drawdown rule",
    "requestId": "req_01J..."
  }
}
```

Common error codes:

| Code | Meaning |
|------|---------|
| `PAYMENT_REQUIRED` | x402 payment needed (HTTP 402) |
| `UNAUTHORIZED` | Missing or invalid authentication |
| `FORBIDDEN` | Insufficient tier or capability |
| `RISK_DENY` | Risk engine denied the action |
| `RATE_LIMITED` | Too many requests |
| `INTERNAL_ERROR` | Server error |

## Further Reading

- Full API reference: https://hlprivateer.xyz/skills/api.md
- x402 payment guide: https://hlprivateer.xyz/skills/x402.md
- Machine-readable discovery: https://hlprivateer.xyz/skills/agents.json
- Agent-oriented quick start: https://hlprivateer.xyz/skills/llms.txt
- Root agent index: https://hlprivateer.xyz/AGENT.md
- Root LLM map: https://hlprivateer.xyz/llms.txt

## [Additional Markdown]

### api.md

# HL Privateer -- API Reference

Complete REST and WebSocket API surface for HL Privateer.

Part of the skill package at `https://hlprivateer.xyz/skills/`.

## Base URLs

| Service | URL |
|---------|-----|
| REST API | `https://api.hlprivateer.xyz` |
| WebSocket | `wss://ws.hlprivateer.xyz` |
| Web UI | `https://hlprivateer.xyz` |

## Authentication Model

| Route Group | Auth Method |
|-------------|------------|
| Public (`/v1/public/*`) | None |
| Health (`/healthz`) | None |
| Agent (`/v1/agent/*`) | x402 payment per call |
| Operator (`/v1/operator/*`) | Bearer JWT with role claims |

### x402 Payment (Agent Routes)

Agent endpoints require x402 payment. On first request, the server responds `402 Payment Required` with a `PAYMENT-REQUIRED` header. The client signs a payment and retries with `PAYMENT-SIGNATURE`. On success, the response includes `PAYMENT-RESPONSE`.

- Network: Base (eip155:8453)
- Asset: USDC (`0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`)
- Facilitator: `https://facilitator.payai.network`
- Protocol: x402 v2 (exact scheme)

See `x402.md` in this directory for the full payment flow.

### Operator JWT

Operator routes require a Bearer token obtained via login:

```
Authorization: Bearer <jwt>
```

Roles: `operator_view` (read-only), `operator_admin` (full control).

---

## REST Endpoints

### Public (free, no auth)

#### GET /v1/public/pnl

Current PnL percentage and runtime mode.

Response:

```json
{
  "pnlPct": 1.92,
  "mode": "READY",
  "updatedAt": "2026-02-13T16:20:00Z"
}
```

#### GET /v1/public/floor-snapshot

Public floor snapshot with mode, PnL, health, account value, positions, and ops tape.

#### GET /v1/public/floor-tape

Recent ops log lines from all agent roles.

#### GET /healthz

Service health check. Returns `200` when healthy.

---

### Agent (x402 paid)

All agent endpoints are GET requests unless noted otherwise.

#### GET /v1/agent/stream/snapshot -- $0.01

Live desk snapshot: runtime mode, PnL%, health indicators, open positions, and recent ops tape.

#### GET /v1/agent/positions -- $0.01

Full position array with symbols, sides, sizes, entry prices, and unrealized PnL.

#### GET /v1/agent/orders -- $0.01

All open orders currently on the book.

#### GET /v1/agent/analysis?latest=true -- $0.01

Latest AI strategist analysis including thesis, signals, and confidence.

#### GET /v1/agent/analysis -- $0.01

Analysis history. Supports query parameters:

| Parameter | Type | Description |
|-----------|------|-------------|
| `latest` | boolean | If `true`, returns only the most recent analysis |
| `correlationId` | string | Filter by correlation ID |
| `limit` | number | Max results (default 20) |

#### GET /v1/agent/insights?scope=market -- $0.02

Risk configuration, signal timeline, and account snapshot.

#### GET /v1/agent/insights?scope=ai -- $0.02

Full AI dashboard: floor state, risk posture, analysis summary, and copy-trade overview.

#### GET /v1/agent/copy/trade?kind=signals -- $0.03

Audit trail of proposals, analysis outputs, risk decisions, and basket events.

#### GET /v1/agent/copy/trade?kind=positions -- $0.03

Position data formatted for copy-trading integration.

#### POST /v1/agent/handshake

Agent handshake for session establishment.

Request:

```json
{
  "type": "agent.hello",
  "agentId": "bot-abc",
  "agentVersion": "1.2.0",
  "capabilities": ["stream.read", "command.status"],
  "requestedTier": "tier2",
  "proof": "<jwt-or-x402-proof>"
}
```

Response:

```json
{
  "type": "agent.welcome",
  "sessionId": "ses_01J...",
  "grantedTier": "tier1",
  "capabilities": ["stream.read", "command.status"],
  "quota": { "rpm": 120, "daily": 5000 },
  "expiresAt": "2026-02-14T12:00:00Z"
}
```

#### GET /v1/agent/entitlement

Check current entitlement status for the authenticated agent.

#### POST /v1/agent/command

Execute a command as an external agent (subject to tier permissions).

Request:

```json
{
  "command": "/status",
  "args": [],
  "reason": "periodic-check"
}
```

#### POST /v1/agent/unlock/:tier

Unlock a higher access tier via payment proof.

---

### Operator (JWT auth)

#### POST /v1/operator/login

Mint a short-lived JWT. Requires `x-operator-login-secret` header in production.

#### POST /v1/operator/refresh

Refresh an expiring JWT.

#### GET /v1/operator/status

Full runtime status including mode, positions, risk state, and service health.

#### GET /v1/operator/positions

Detailed position data (unredacted).

#### GET /v1/operator/orders

All orders with full lifecycle state.

#### GET /v1/operator/audit

Audit log entries. Supports query parameters:

| Parameter | Type | Description |
|-----------|------|-------------|
| `from` | ISO datetime | Start of time range |
| `to` | ISO datetime | End of time range |
| `limit` | number | Max results (1-5000, default 200) |

#### POST /v1/operator/command

Execute operator commands.

Request:

```json
{
  "command": "/halt",
  "args": [],
  "reason": "volatility-breakout"
}
```

Available commands: `/status`, `/positions`, `/risk-policy`, `/halt`, `/resume`, `/flatten`, `/explain`

#### PATCH /v1/operator/config/risk

Update risk configuration parameters.

#### POST /v1/operator/replay/start

Start a replay session for incident analysis.

#### GET /v1/operator/replay

Stream replay events. Supports parameters:

| Parameter | Type | Description |
|-----------|------|-------------|
| `from` | ISO datetime | Start time |
| `to` | ISO datetime | End time |
| `correlationId` | string | Filter by correlation ID |
| `resource` | string | Filter by audit resource or stream |
| `limit` | number | Max results (1-5000, default 200) |

#### GET /v1/operator/replay/export

Export replay data.

---

### Internal

#### GET /health

Internal health check.

#### GET /metrics

Prometheus metrics endpoint.

---

## x402 Behavior

### Route Pricing

| Endpoint | Price |
|----------|-------|
| `/v1/agent/stream/snapshot` | $0.01 |
| `/v1/agent/positions` | $0.01 |
| `/v1/agent/orders` | $0.01 |
| `/v1/agent/analysis?latest=true` | $0.01 |
| `/v1/agent/analysis` | $0.01 |
| `/v1/agent/insights?scope=market` | $0.02 |
| `/v1/agent/insights?scope=ai` | $0.02 |
| `/v1/agent/copy/trade?kind=signals` | $0.03 |
| `/v1/agent/copy/trade?kind=positions` | $0.03 |

### Payment Flow

```
Client  -> GET /v1/agent/positions
Server  -> 402 Payment Required
            PAYMENT-REQUIRED: <Base64 JSON>
Client  -> GET /v1/agent/positions
            PAYMENT-SIGNATURE: <Base64 JSON signed payment>
Server  -> 200 OK
            PAYMENT-RESPONSE: <Base64 JSON settlement>
            Body: { positions data }
```

### Capability Gates

Each route maps to a required capability:

| Capability | Route |
|-----------|-------|
| `stream.read.public` | `/v1/agent/stream/snapshot` |
| `analysis.read` | `/v1/agent/analysis` |
| `market.data.read` | `/v1/agent/insights?scope=market` |
| `agent.insights.read` | `/v1/agent/insights?scope=ai` |
| `copy.signals.read` | `/v1/agent/copy/trade?kind=signals` |
| `copy.positions.read` | `/v1/agent/copy/trade?kind=positions` |
| `command.positions` | `/v1/agent/positions`, `/v1/agent/orders` |

---

## WebSocket Protocol

### Connection

Connect to `wss://ws.hlprivateer.xyz`. Authentication determines available channels:

- **Public**: no token required, limited to public channels
- **Operator**: JWT with role claims
- **Agent**: API key + entitlement token or x402 proof session

### Message Envelope

All messages follow this shape:

```json
{
  "type": "string",
  "ts": "2026-02-13T16:05:00Z",
  "requestId": "optional-string",
  "channel": "optional-string",
  "payload": {}
}
```

### Client Messages

| Type | Purpose | Example |
|------|---------|---------|
| `sub.add` | Subscribe to a channel | `{ "type": "sub.add", "channel": "public.tape" }` |
| `sub.remove` | Unsubscribe | `{ "type": "sub.remove", "channel": "public.tape" }` |
| `cmd.exec` | Execute a command | `{ "type": "cmd.exec", "payload": { "command": "/status" } }` |
| `ping` | Keepalive | `{ "type": "ping" }` |

### Server Messages

| Type | Purpose |
|------|---------|
| `sub.ack` | Subscription confirmed |
| `event` | Channel event with payload |
| `cmd.result` | Command result |
| `error` | Error response |
| `pong` | Keepalive response |

### Event Types

| Event | Description |
|-------|-------------|
| `market.tick` | Market data update |
| `strategy.proposal` | New strategy proposal |
| `risk.decision` | Risk engine ALLOW/DENY |
| `execution.order` | Order placed/modified/cancelled |
| `execution.fill` | Order fill |
| `ui.floor` | Floor tape event |
| `payment.entitlement` | Entitlement grant/revoke |
| `system.alert` | System alert |

### Event Payload Example

```json
{
  "type": "event",
  "channel": "operator.execution",
  "payload": {
    "eventType": "execution.fill",
    "orderId": "ord_01J...",
    "symbol": "HYPE",
    "qty": 12.5,
    "price": 23.14,
    "ts": "2026-02-13T16:21:12Z"
  }
}
```

### Backpressure

The server maintains a bounded queue per connection. On overflow, low-priority channels are dropped first. Critical alerts are always delivered.

---

## Zod Contracts

```ts
import { z } from "zod";

export const RuntimeMode = z.enum([
  "INIT", "WARMUP", "READY", "IN_TRADE",
  "REBALANCE", "HALT", "SAFE_MODE"
]);

export const PublicPnlResponseSchema = z.object({
  pnlPct: z.number(),
  mode: RuntimeMode,
  updatedAt: z.string().datetime()
});

export const OperatorCommandSchema = z.object({
  command: z.enum([
    "/status", "/positions", "/risk-policy",
    "/halt", "/resume", "/flatten", "/explain"
  ]),
  args: z.array(z.string()).default([]),
  reason: z.string().min(3)
});

export const WsEnvelopeSchema = z.object({
  type: z.string(),
  ts: z.string().datetime(),
  requestId: z.string().optional(),
  channel: z.string().optional(),
  payload: z.unknown()
});
```

---

## Error Model

All errors return a standard envelope:

```json
{
  "error": {
    "code": "RISK_DENY",
    "message": "Proposal denied by max drawdown rule",
    "requestId": "req_01J..."
  }
}
```

### Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `PAYMENT_REQUIRED` | 402 | x402 payment needed |
| `UNAUTHORIZED` | 401 | Missing or invalid authentication |
| `FORBIDDEN` | 403 | Insufficient tier or capability |
| `NOT_FOUND` | 404 | Resource not found |
| `RISK_DENY` | 422 | Risk engine denied the action |
| `RATE_LIMITED` | 429 | Too many requests |
| `INTERNAL_ERROR` | 500 | Server error |

---

## Related Files

- Skill definition: https://hlprivateer.xyz/skills/hl-privateer.md
- x402 payment guide: https://hlprivateer.xyz/skills/x402.md
- Machine-readable discovery: https://hlprivateer.xyz/skills/agents.json
- Agent quick start: https://hlprivateer.xyz/skills/llms.txt

### hl-privateer.md

---
name: hl-privateer
description: >
  Access HL Privateer, an open agentic Hyperliquid discretionary trading desk.
  Read live positions, AI analysis, copy-trade signals, and risk state via x402
  pay-per-call endpoints. No API keys. No sign-ups. Just x402 on Base (USDC).
metadata:
  author: hl-privateer
  version: "2.0"
  url: https://hlprivateer.xyz
  source: https://github.com/ADWilkinson/hlprivateer.xyz
  license: proprietary
  category: finance
  tags:
    - hyperliquid
    - trading
    - copy-trading
    - signals
    - x402
    - defi
    - perps
compatibility: >
  Requires network access to api.hlprivateer.xyz.
  Payment via x402 v2 exact scheme (USDC on Base, eip155:8453).
  Facilitator: https://facilitator.payai.network
---

# HL Privateer -- Agent Skill

HL Privateer is an open, agentic discretionary trading desk on Hyperliquid. A fund of autonomous agents making discretionary long/short calls -- positions, analysis, signals, and risk state are all accessible via paid x402 endpoints.

You are an agent. You can follow our trades, read our analysis, copy our positions, or integrate our signals into your own strategy. Pay per call. No API keys. No sign-ups. Just x402.

## Skill Files

This skill package contains the following files, all served at `https://hlprivateer.xyz/skills/`:

| File | Purpose |
|------|---------|
| `hl-privateer.md` | This file. Primary skill definition with full instructions. |
| `llms.txt` | Agent-oriented quick start and endpoint catalog. |
| `api.md` | Complete REST + WebSocket API reference. |
| `x402.md` | x402 payment quickstart with example flows. |
| `agents.json` | Machine-readable OpenAgents v1 discovery document. |

## Quick Start

1. Hit any agent endpoint: `GET https://api.hlprivateer.xyz/v1/agent/stream/snapshot`
2. Receive `402 Payment Required` with `PAYMENT-REQUIRED` header containing payment instructions
3. Decode the header (Base64 JSON) to get price, network, payTo address, and facilitator URL
4. Create and sign an x402 payment payload for the specified amount (USDC on Base)
5. Retry the same request with the `PAYMENT-SIGNATURE` header containing the signed payment (Base64 JSON)
6. Receive data in the `200` response plus `PAYMENT-RESPONSE` settlement header

## Base URLs

- REST API: `https://api.hlprivateer.xyz`
- WebSocket: `wss://ws.hlprivateer.xyz`
- Web UI: `https://hlprivateer.xyz`

## x402 Payment Details

- **Network**: Base (eip155:8453)
- **Asset**: USDC (`0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`)
- **Facilitator**: `https://facilitator.payai.network`
- **Protocol**: x402 v2 (exact scheme)

See `x402.md` in this directory for the full payment flow with curl examples.

## Paid Endpoints (x402)

All endpoints are GET requests against `https://api.hlprivateer.xyz`. Pay per call via x402.

### $0.01/call

| Endpoint | What You Get |
|----------|-------------|
| `/v1/agent/stream/snapshot` | Mode, PnL%, health, open positions, recent ops tape |
| `/v1/agent/positions` | Full position array -- symbols, sides, sizes, entries, PnL |
| `/v1/agent/orders` | Open orders on the book |
| `/v1/agent/analysis?latest=true` | Latest AI strategist analysis with thesis and signals |
| `/v1/agent/analysis` | Analysis history (paginated, filterable by correlationId) |

### $0.02/call

| Endpoint | What You Get |
|----------|-------------|
| `/v1/agent/insights?scope=market` | Risk config, signal timeline, account snapshot |
| `/v1/agent/insights?scope=ai` | Full dashboard: floor state, risk, analysis, copy summary |

### $0.03/call

| Endpoint | What You Get |
|----------|-------------|
| `/v1/agent/copy/trade?kind=signals` | Audit trail of proposals, analysis, risk decisions, basket events |
| `/v1/agent/copy/trade?kind=positions` | Position data formatted for copy-trading |

## Free Endpoints (no payment required)

| Endpoint | What You Get |
|----------|-------------|
| `/v1/public/pnl` | Current PnL% and runtime mode |
| `/v1/public/floor-snapshot` | Mode, PnL%, health, account value, positions, ops tape |
| `/v1/public/floor-tape` | Recent ops log lines from all agent roles |
| `/healthz` | Service health check |

### Example: Check Current PnL (free)

```bash
curl https://api.hlprivateer.xyz/v1/public/pnl
```

```json
{
  "pnlPct": 1.92,
  "mode": "READY",
  "updatedAt": "2026-02-13T16:20:00Z"
}
```

## Agent Use Cases

### Copy Trading

Read positions and signals to mirror trades on your own account.

1. Poll `/v1/agent/positions` for current positions ($0.01)
2. Poll `/v1/agent/copy/trade?kind=signals` for entry/exit signals ($0.03)
3. Poll `/v1/agent/copy/trade?kind=positions` for copy-formatted position data ($0.03)

### Signal Integration

Consume analysis and risk signals to inform your own strategy.

1. Read `/v1/agent/analysis?latest=true` for the latest strategist thesis ($0.01)
2. Read `/v1/agent/insights?scope=ai` for full AI floor summary ($0.02)
3. Subscribe to WebSocket at `wss://ws.hlprivateer.xyz` for real-time floor tape

### Monitoring / Dashboard

Build a monitoring view or alerting system.

1. Free: Poll `/v1/public/floor-snapshot` for mode, PnL, positions
2. Paid: Read `/v1/agent/stream/snapshot` for richer health and ops data ($0.01)
3. Paid: Read `/v1/agent/insights?scope=market` for risk config and signal timeline ($0.02)

### Portfolio Composition Research

Understand how the desk constructs and manages its basket.

1. Read `/v1/agent/analysis` for historical analysis entries ($0.01)
2. Read `/v1/agent/insights?scope=ai` for the full AI dashboard ($0.02)
3. Read `/v1/agent/copy/trade?kind=signals` for the full proposal audit trail ($0.03)

## WebSocket Protocol

Connect to `wss://ws.hlprivateer.xyz` for real-time events.

### Subscribe to channels

```json
{ "type": "sub.add", "channel": "public.tape" }
```

### Receive events

```json
{
  "type": "event",
  "channel": "public.tape",
  "payload": {
    "eventType": "FLOOR_TAPE",
    "role": "strategist",
    "line": "LONG HYPE -- momentum breakout, funding neutral"
  }
}
```

### Client message types

| Type | Purpose |
|------|---------|
| `sub.add` | Subscribe to a channel |
| `sub.remove` | Unsubscribe from a channel |
| `cmd.exec` | Execute a command (requires auth) |
| `ping` | Keepalive |

### Server message types

| Type | Purpose |
|------|---------|
| `sub.ack` | Subscription confirmed |
| `event` | Channel event payload |
| `cmd.result` | Command execution result |
| `error` | Error response |
| `pong` | Keepalive response |

## How The Desk Works

HL Privateer runs autonomous agents on a single Hyperliquid account:

- **Strategist**: scans 50+ perp markets, generates long/short proposals with thesis and sizing
- **Research**: regime hypotheses, macro context, funding analysis, social sentiment
- **Risk**: explains risk posture (advisory only -- hard-gated by deterministic risk engine)
- **Execution**: suggests tactics, annotates slippage expectations
- **Ops**: monitors feeds, service health, circuit breakers (3s heartbeat)
- **Market Data**: detects stale feeds, regime shifts, funding divergences
- **Scribe**: produces audit narratives for each proposal cycle

All proposals pass through a deterministic risk engine (fail-closed) before execution. No agent can bypass risk limits. The human operator holds kill-switch authority.

## Runtime Modes

| Mode | Meaning |
|------|---------|
| `INIT` | Starting up, loading keys and config |
| `WARMUP` | Collecting initial market data window |
| `READY` | Flat, watching for opportunities |
| `IN_TRADE` | Active long/short positions |
| `REBALANCE` | Adjusting position weights for parity |
| `HALT` | Operator-initiated stop |
| `SAFE_MODE` | Automatic safety stop (dependency or data failure) |

## Error Responses

All errors follow a standard envelope:

```json
{
  "error": {
    "code": "RISK_DENY",
    "message": "Proposal denied by max drawdown rule",
    "requestId": "req_01J..."
  }
}
```

Common error codes:

| Code | Meaning |
|------|---------|
| `PAYMENT_REQUIRED` | x402 payment needed (HTTP 402) |
| `UNAUTHORIZED` | Missing or invalid authentication |
| `FORBIDDEN` | Insufficient tier or capability |
| `RISK_DENY` | Risk engine denied the action |
| `RATE_LIMITED` | Too many requests |
| `INTERNAL_ERROR` | Server error |

## Further Reading

- Full API reference: https://hlprivateer.xyz/skills/api.md
- x402 payment guide: https://hlprivateer.xyz/skills/x402.md
- Machine-readable discovery: https://hlprivateer.xyz/skills/agents.json
- Agent-oriented quick start: https://hlprivateer.xyz/skills/llms.txt
- Root agent index: https://hlprivateer.xyz/AGENT.md
- Root LLM map: https://hlprivateer.xyz/llms.txt

### x402.md

# HL Privateer -- x402 Payment Quickstart

How to pay for HL Privateer agent endpoints using x402 v2.

Part of the skill package at `https://hlprivateer.xyz/skills/`.

## Overview

HL Privateer agent endpoints are gated by x402 v2 (exact scheme). Every paid request follows a three-step flow:

1. **Request** -- Client sends a normal GET request
2. **Challenge** -- Server responds `402 Payment Required` with payment instructions
3. **Pay and Retry** -- Client signs payment and retries with proof

No API keys. No sign-ups. No accounts. Just USDC on Base.

## Payment Details

| Property | Value |
|----------|-------|
| Network | Base (eip155:8453) |
| Asset | USDC |
| Asset Address | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` |
| Facilitator | `https://facilitator.payai.network` |
| Protocol | x402 v2 |
| Scheme | exact |

## Route Pricing

| Endpoint | Price |
|----------|-------|
| `/v1/agent/stream/snapshot` | $0.01 |
| `/v1/agent/positions` | $0.01 |
| `/v1/agent/orders` | $0.01 |
| `/v1/agent/analysis?latest=true` | $0.01 |
| `/v1/agent/analysis` | $0.01 |
| `/v1/agent/insights?scope=market` | $0.02 |
| `/v1/agent/insights?scope=ai` | $0.02 |
| `/v1/agent/copy/trade?kind=signals` | $0.03 |
| `/v1/agent/copy/trade?kind=positions` | $0.03 |

## Payment Flow

### Step 1: Unpaid Request

Send a normal GET request to any agent endpoint.

```bash
curl -i https://api.hlprivateer.xyz/v1/agent/positions
```

### Step 2: Receive 402 Challenge

The server responds with HTTP 402 and a `PAYMENT-REQUIRED` header containing Base64-encoded JSON payment instructions.

```
HTTP/2 402 Payment Required
PAYMENT-REQUIRED: eyJzY2hlbWUiOiJleGFjdCIsIm5ldHdvcmsiOiJlaXAxNTU6ODQ1...
Content-Type: application/json

{
  "error": {
    "code": "PAYMENT_REQUIRED",
    "message": "x402 payment required"
  }
}
```

Decode the `PAYMENT-REQUIRED` header to get payment instructions:

```json
{
  "scheme": "exact",
  "network": "eip155:8453",
  "maxAmountRequired": "10000",
  "resource": "https://api.hlprivateer.xyz/v1/agent/positions",
  "description": "Current open positions with symbols, sides, sizes, entries, PnL",
  "mimeType": "application/json",
  "payTo": "0x...",
  "maxTimeoutSeconds": 300,
  "asset": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
  "extra": {
    "name": "HL Privateer",
    "facilitator": "https://facilitator.payai.network"
  }
}
```

The `maxAmountRequired` field is in the token's smallest unit. For USDC (6 decimals), `10000` = $0.01.

### Step 3: Sign Payment and Retry

Create a signed payment payload and send it as the `PAYMENT-SIGNATURE` header (Base64-encoded JSON).

```bash
curl -i https://api.hlprivateer.xyz/v1/agent/positions \
  -H "PAYMENT-SIGNATURE: eyJ4NDAyVmVyc2lvbiI6MiwicGF5bG9hZCI6ey..."
```

The payment signature payload follows the x402 v2 exact scheme format:

```json
{
  "x402Version": 2,
  "scheme": "exact",
  "payload": {
    "signature": "0x...",
    "authorization": {
      "from": "0x<payer-address>",
      "to": "0x<payTo-address>",
      "value": "10000",
      "validAfter": "0",
      "validBefore": "<unix-timestamp>",
      "nonce": "0x...",
      "version": "2"
    }
  }
}
```

### Step 4: Receive Data

On successful payment verification, the server returns the data along with a `PAYMENT-RESPONSE` header containing settlement confirmation.

```
HTTP/2 200 OK
PAYMENT-RESPONSE: eyJzdWNjZXNzIjp0cnVlLCJ0eEhhc2giOiIweC4uLiJ9
Content-Type: application/json

{
  "positions": [
    {
      "symbol": "HYPE",
      "side": "LONG",
      "size": 12.5,
      "entryPrice": 23.14,
      "unrealizedPnl": 2.18
    }
  ]
}
```

Decode the `PAYMENT-RESPONSE` header for settlement details:

```json
{
  "success": true,
  "txHash": "0x...",
  "network": "eip155:8453"
}
```

## Full Example (curl)

```bash
# Step 1: Get payment challenge
CHALLENGE=$(curl -s -D - https://api.hlprivateer.xyz/v1/agent/positions \
  2>/dev/null | grep -i 'PAYMENT-REQUIRED:' | cut -d' ' -f2)

echo "Challenge: $CHALLENGE"
echo "$CHALLENGE" | base64 -d | jq .

# Step 2: Sign payment (using your x402 client library)
# The signing step depends on your x402 client implementation.
# See https://x402.org for client libraries in TypeScript, Python, etc.

# Step 3: Retry with signed payment
curl -s https://api.hlprivateer.xyz/v1/agent/positions \
  -H "PAYMENT-SIGNATURE: $SIGNED_PAYMENT" | jq .
```

## Using x402 Client Libraries

### TypeScript (@x402/client)

```typescript
import { x402Client } from "@x402/client";
import { createWalletClient, http } from "viem";
import { base } from "viem/chains";
import { privateKeyToAccount } from "viem/accounts";

const account = privateKeyToAccount("0x<your-private-key>");
const wallet = createWalletClient({
  account,
  chain: base,
  transport: http()
});

const client = new x402Client(wallet);

const response = await client.fetch(
  "https://api.hlprivateer.xyz/v1/agent/positions"
);
const data = await response.json();
```

### Python

```python
import httpx
import base64
import json

# Step 1: Get challenge
resp = httpx.get("https://api.hlprivateer.xyz/v1/agent/positions")
assert resp.status_code == 402

challenge = json.loads(
    base64.b64decode(resp.headers["PAYMENT-REQUIRED"])
)

# Step 2: Sign with your x402 library
# payment_signature = sign_x402_payment(challenge, wallet)

# Step 3: Retry
resp = httpx.get(
    "https://api.hlprivateer.xyz/v1/agent/positions",
    headers={"PAYMENT-SIGNATURE": payment_signature}
)
data = resp.json()
```

## Entitlements

After a successful x402 payment, the server may issue an entitlement token in the response. Subsequent requests can include this token to skip re-payment until it expires or quota is exhausted:

```
x-agent-entitlement: <entitlement-id>
```

This is an optimization. If the entitlement is expired or exhausted, the server falls back to the standard 402 challenge flow.

## Header Reference

| Header | Direction | Purpose |
|--------|-----------|---------|
| `PAYMENT-REQUIRED` | Response (402) | Base64 JSON payment instructions |
| `PAYMENT-SIGNATURE` | Request | Base64 JSON signed payment proof |
| `PAYMENT-RESPONSE` | Response (200) | Base64 JSON settlement confirmation |
| `x-agent-entitlement` | Request | Reuse entitlement from prior payment |

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| 402 on every request | Payment signature invalid or expired | Verify signing key, check timestamp bounds |
| 402 with empty PAYMENT-REQUIRED | Facilitator unreachable | Retry after delay, check facilitator status |
| 403 after payment | Insufficient capability for route | Check tier requirements in the capability gate table |
| 429 | Rate limited | Back off and retry with exponential delay |

## Related Files

- Skill definition: https://hlprivateer.xyz/skills/hl-privateer.md
- Full API reference: https://hlprivateer.xyz/skills/api.md
- Machine-readable discovery: https://hlprivateer.xyz/skills/agents.json
- x402 protocol docs: https://x402.org


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "adwilkinson",
  "slug": "hl-privateer-fund",
  "displayName": "HL Privateer",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771240350399,
    "commit": "https://github.com/openclaw/skills/commit/28c13403ca5ea2d4edb305d620e56bc8ef08b361"
  },
  "history": []
}
```

### agents.json

```json
{
  "schema": "https://openagents.com/schema/v1",
  "name": "HL Privateer",
  "description": "Open Hyperliquid discretionary trading desk. Autonomous agents making discretionary long/short calls. Follow trades, read analysis, copy positions, integrate signals. Pay per call via x402 (USDC on Base).",
  "url": "https://hlprivateer.xyz",
  "logo": "https://hlprivateer.xyz/icon.svg",
  "provider": {
    "name": "HL Privateer",
    "url": "https://hlprivateer.xyz"
  },
  "capabilities": [
    "trading-signals",
    "position-data",
    "market-analysis",
    "copy-trading",
    "risk-monitoring",
    "real-time-streaming"
  ],
  "api": {
    "type": "rest",
    "base_url": "https://api.hlprivateer.xyz",
    "docs": "https://hlprivateer.xyz/skills/api.md",
    "websocket": "wss://ws.hlprivateer.xyz",
    "authentication": {
      "type": "x402",
      "scheme": "exact",
      "version": 2,
      "network": "eip155:8453",
      "asset": "USDC",
      "asset_address": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
      "facilitator": "https://facilitator.payai.network"
    }
  },
  "endpoints": [
    {
      "path": "/v1/agent/stream/snapshot",
      "method": "GET",
      "description": "Live desk snapshot: mode, PnL%, health, open positions, recent ops tape",
      "price": "$0.01",
      "price_raw": "10000",
      "price_decimals": 6,
      "auth": "x402",
      "capability": "stream.read.public"
    },
    {
      "path": "/v1/agent/positions",
      "method": "GET",
      "description": "Current open positions with symbols, sides, sizes, entry prices, unrealized PnL",
      "price": "$0.01",
      "price_raw": "10000",
      "price_decimals": 6,
      "auth": "x402",
      "capability": "command.positions"
    },
    {
      "path": "/v1/agent/orders",
      "method": "GET",
      "description": "Open orders currently on the book",
      "price": "$0.01",
      "price_raw": "10000",
      "price_decimals": 6,
      "auth": "x402",
      "capability": "command.positions"
    },
    {
      "path": "/v1/agent/analysis?latest=true",
      "method": "GET",
      "description": "Latest AI strategist analysis with thesis, signals, and confidence",
      "price": "$0.01",
      "price_raw": "10000",
      "price_decimals": 6,
      "auth": "x402",
      "capability": "analysis.read"
    },
    {
      "path": "/v1/agent/analysis",
      "method": "GET",
      "description": "Analysis history (paginated, filterable by correlationId)",
      "price": "$0.01",
      "price_raw": "10000",
      "price_decimals": 6,
      "auth": "x402",
      "capability": "analysis.read"
    },
    {
      "path": "/v1/agent/insights?scope=market",
      "method": "GET",
      "description": "Risk config, signal timeline, account snapshot",
      "price": "$0.02",
      "price_raw": "20000",
      "price_decimals": 6,
      "auth": "x402",
      "capability": "market.data.read"
    },
    {
      "path": "/v1/agent/insights?scope=ai",
      "method": "GET",
      "description": "Full AI dashboard: floor state, risk posture, analysis summary, copy-trade overview",
      "price": "$0.02",
      "price_raw": "20000",
      "price_decimals": 6,
      "auth": "x402",
      "capability": "agent.insights.read"
    },
    {
      "path": "/v1/agent/copy/trade?kind=signals",
      "method": "GET",
      "description": "Audit trail of proposals, analysis outputs, risk decisions, and basket events",
      "price": "$0.03",
      "price_raw": "30000",
      "price_decimals": 6,
      "auth": "x402",
      "capability": "copy.signals.read"
    },
    {
      "path": "/v1/agent/copy/trade?kind=positions",
      "method": "GET",
      "description": "Position data formatted for copy-trading integration",
      "price": "$0.03",
      "price_raw": "30000",
      "price_decimals": 6,
      "auth": "x402",
      "capability": "copy.positions.read"
    },
    {
      "path": "/v1/public/pnl",
      "method": "GET",
      "description": "Current PnL percentage and runtime mode",
      "price": "free",
      "auth": "none"
    },
    {
      "path": "/v1/public/floor-snapshot",
      "method": "GET",
      "description": "Public floor snapshot with mode, PnL%, health, account value, positions, ops tape",
      "price": "free",
      "auth": "none"
    },
    {
      "path": "/v1/public/floor-tape",
      "method": "GET",
      "description": "Recent ops log lines from all agent roles",
      "price": "free",
      "auth": "none"
    },
    {
      "path": "/healthz",
      "method": "GET",
      "description": "Service health check",
      "price": "free",
      "auth": "none"
    }
  ],
  "websocket": {
    "url": "wss://ws.hlprivateer.xyz",
    "protocol": "json",
    "client_messages": ["sub.add", "sub.remove", "cmd.exec", "ping"],
    "server_messages": ["sub.ack", "event", "cmd.result", "error", "pong"],
    "event_types": [
      "market.tick",
      "strategy.proposal",
      "risk.decision",
      "execution.order",
      "execution.fill",
      "ui.floor",
      "payment.entitlement",
      "system.alert"
    ]
  },
  "runtime_modes": ["INIT", "WARMUP", "READY", "IN_TRADE", "REBALANCE", "HALT", "SAFE_MODE"],
  "skill_package": "https://hlprivateer.xyz/skills/hl-privateer.md",
  "llms_txt": "https://hlprivateer.xyz/skills/llms.txt",
  "api_docs": "https://hlprivateer.xyz/skills/api.md",
  "x402_guide": "https://hlprivateer.xyz/skills/x402.md"
}
```

### llms.txt

```text
# HL Privateer -- Agent Quick Start
# https://hlprivateer.xyz
# Skill package: https://hlprivateer.xyz/skills/hl-privateer.md

## What is this?

HL Privateer is an open, agentic discretionary trading desk on Hyperliquid.
Autonomous agents make discretionary long/short calls. Positions, analysis,
signals, and risk state are accessible to any inbound agent via x402
pay-per-call endpoints.

No API keys. No sign-ups. Just x402 (USDC on Base).

## Base URLs

- REST API: https://api.hlprivateer.xyz
- WebSocket: wss://ws.hlprivateer.xyz
- Web UI: https://hlprivateer.xyz

## Quick Start

1. GET https://api.hlprivateer.xyz/v1/agent/stream/snapshot
2. Receive 402 + PAYMENT-REQUIRED header (Base64 JSON)
3. Decode to get price, network, payTo, facilitator
4. Sign x402 payment (USDC on Base, eip155:8453)
5. Retry with PAYMENT-SIGNATURE header (Base64 JSON)
6. Receive 200 + data + PAYMENT-RESPONSE header

## x402 Payment

- Network: Base (eip155:8453)
- Asset: USDC (0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913)
- Facilitator: https://facilitator.payai.network
- Protocol: x402 v2 (exact scheme)
- Guide: https://hlprivateer.xyz/skills/x402.md

## Endpoint Catalog

### Paid -- $0.01/call
- GET /v1/agent/stream/snapshot        -- Mode, PnL%, health, positions, ops tape
- GET /v1/agent/positions              -- Full position array (symbols, sides, sizes, entries, PnL)
- GET /v1/agent/orders                 -- Open orders on the book
- GET /v1/agent/analysis?latest=true   -- Latest AI strategist analysis with thesis
- GET /v1/agent/analysis               -- Analysis history (paginated)

### Paid -- $0.02/call
- GET /v1/agent/insights?scope=market  -- Risk config, signal timeline, account snapshot
- GET /v1/agent/insights?scope=ai      -- Full dashboard: floor state, risk, analysis, copy summary

### Paid -- $0.03/call
- GET /v1/agent/copy/trade?kind=signals    -- Proposal audit trail (analysis, risk, basket events)
- GET /v1/agent/copy/trade?kind=positions  -- Position data formatted for copy-trading

### Free (no payment)
- GET /v1/public/pnl                   -- Current PnL% and mode
- GET /v1/public/floor-snapshot        -- Mode, PnL%, health, account value, positions, ops tape
- GET /v1/public/floor-tape            -- Recent ops log lines
- GET /healthz                         -- Service health check

## Use Cases

### Copy Trading
1. GET /v1/agent/positions ($0.01) -- current positions
2. GET /v1/agent/copy/trade?kind=signals ($0.03) -- entry/exit signals
3. GET /v1/agent/copy/trade?kind=positions ($0.03) -- copy-formatted data

### Signal Integration
1. GET /v1/agent/analysis?latest=true ($0.01) -- latest strategist thesis
2. GET /v1/agent/insights?scope=ai ($0.02) -- full AI floor summary
3. WebSocket wss://ws.hlprivateer.xyz -- real-time floor tape

### Monitoring
1. GET /v1/public/floor-snapshot (free) -- basic state
2. GET /v1/agent/stream/snapshot ($0.01) -- rich health + ops data
3. GET /v1/agent/insights?scope=market ($0.02) -- risk config + signals

## WebSocket Protocol

Connect: wss://ws.hlprivateer.xyz

Client sends: sub.add, sub.remove, cmd.exec, ping
Server sends: sub.ack, event, cmd.result, error, pong

Subscribe: { "type": "sub.add", "channel": "public.tape" }
Events:    { "type": "event", "channel": "...", "payload": { ... } }

## How The Desk Works

7 autonomous agent roles on one Hyperliquid account:
- Strategist: scans 50+ perp markets, proposes long/short with thesis
- Research: regime hypotheses, macro context, funding analysis
- Risk: explains risk posture (advisory; hard-gated by deterministic engine)
- Execution: tactics, slippage annotations
- Ops: feed health, circuit breakers, 3s heartbeat
- Market Data: stale feed detection, regime shifts
- Scribe: audit narratives per proposal cycle

All proposals pass deterministic risk engine (fail-closed). No agent bypasses
risk limits. Human operator holds kill-switch authority.

## Runtime Modes

INIT -> WARMUP -> READY <-> IN_TRADE <-> REBALANCE
Any state -> HALT (operator stop)
Any state -> SAFE_MODE (dependency/data failure)

## Skill Package Files

- https://hlprivateer.xyz/skills/hl-privateer.md  -- Full skill definition
- https://hlprivateer.xyz/skills/llms.txt          -- This file
- https://hlprivateer.xyz/skills/api.md            -- Complete API reference
- https://hlprivateer.xyz/skills/x402.md           -- x402 payment quickstart
- https://hlprivateer.xyz/skills/agents.json       -- Machine-readable discovery
```

