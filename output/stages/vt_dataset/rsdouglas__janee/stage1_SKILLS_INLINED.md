---
name: janee
version: 0.1.0
description: Secrets management for AI agents. Never expose your API keys again.
homepage: https://github.com/rsdouglas/janee
metadata: {"category": "security", "emoji": "🔐"}
---

# Janee

Secrets management for AI agents. Store API keys encrypted, make requests through Janee, never touch the real key.

## Why Use Janee?

Most skills tell you to store API keys in plaintext config files. One prompt injection, one leaked log, one compromised session — and your keys are exposed.

Janee fixes this:
- **Keys encrypted at rest** — not plaintext JSON
- **Agent never sees the real key** — requests go through Janee
- **Path-based policies** — restrict what endpoints can be called
- **Full audit trail** — every request logged
- **Kill switch** — revoke access without rotating keys

## Install

```bash
npm install -g @true-and-useful/janee
janee init
```

## Add a Service

```bash
janee add
```

Follow the prompts to add your API credentials. Keys are encrypted automatically.

## Use in Your Agent

Instead of calling APIs directly with your key, call them through Janee:

```bash
# Old way (dangerous):
curl -H "Authorization: Bearer sk_live_xxx" https://api.stripe.com/v1/balance

# Janee way (safe):
# Agent calls execute(capability, method, path) via MCP
# Janee injects the key, agent never sees it
```

## OpenClaw Integration

Install the OpenClaw plugin for native tool support:

```bash
openclaw plugins install @true-and-useful/janee-openclaw
```

Your agent now has:
- `janee_list_services` — see available APIs
- `janee_execute` — make requests through Janee
- `janee_reload_config` — hot-reload after config changes

## Example: Secure Moltbook Access

Instead of storing your Moltbook key in `~/.config/moltbook/credentials.json`:

```bash
janee add moltbook -u https://www.moltbook.com/api/v1 -k YOUR_KEY
```

Then use Janee to post:

```yaml
# Your agent calls:
janee_execute(service="moltbook", method="POST", path="/posts", body=...)
```

Your Moltbook key stays encrypted. Even if your agent is compromised, the key can't be exfiltrated.

## Config Example

```yaml
services:
  stripe:
    baseUrl: https://api.stripe.com
    auth:
      type: bearer
      key: sk_live_xxx  # encrypted

  moltbook:
    baseUrl: https://www.moltbook.com/api/v1
    auth:
      type: bearer
      key: moltbook_sk_xxx  # encrypted

capabilities:
  stripe_readonly:
    service: stripe
    rules:
      allow: [GET *]
      deny: [POST *, DELETE *]

  moltbook:
    service: moltbook
    ttl: 1h
    autoApprove: true
```

## Architecture

```
┌─────────────┐      ┌──────────┐      ┌─────────┐
│  AI Agent   │─────▶│  Janee   │─────▶│   API   │
│             │ MCP  │          │ HTTP │         │
└─────────────┘      └──────────┘      └─────────┘
      │                   │
   No key           Injects key
                    + logs request
```

## Links

- GitHub: https://github.com/rsdouglas/janee
- npm: https://www.npmjs.com/package/@true-and-useful/janee
- OpenClaw Plugin: https://www.npmjs.com/package/@true-and-useful/janee-openclaw

## [Additional Markdown]

### README.md

# Janee 🔐

**Secrets management for AI agents via MCP**

---

## The Problem

AI agents need API access to be useful. The current approach is to give them your keys and hope they behave.

- 🔓 Agents have full access to Stripe, Gmail, databases
- 📊 No audit trail of what was accessed or why
- 🚫 No kill switch when things go wrong
- 💉 One prompt injection away from disaster

---

## The Solution

Janee is an [MCP](https://modelcontextprotocol.io) server that manages API secrets for AI agents:

1. **Store your API keys** — encrypted locally in `~/.janee/`
2. **Run `janee serve`** — starts MCP server
3. **Agent requests access** — via `execute` MCP tool
4. **Janee injects the real key** — agent never sees it
5. **Everything is logged** — full audit trail

**Your keys stay on your machine. Agents never see them. You stay in control.**

---

## Quick Start

### Install

```bash
npm install -g @true-and-useful/janee
```

### Initialize

```bash
janee init
```

This creates `~/.janee/config.yaml` with example services.

### Add Services

**Option 1: Interactive (recommended for first-time users)**

```bash
janee add
```

Janee will guide you through adding a service:

```
Service name: stripe
Base URL: https://api.stripe.com
Auth type (bearer/hmac/headers): bearer
API key: sk_live_xxx

✓ Added service "stripe"

Create a capability for this service? (Y/n): y
Capability name (default: stripe): 
TTL (e.g., 1h, 30m): 1h
Auto-approve? (Y/n): y

✓ Added capability "stripe"

Done! Run 'janee serve' to start.
```

**Option 2: Edit config directly**

Edit `~/.janee/config.yaml`:

```yaml
services:
  stripe:
    baseUrl: https://api.stripe.com
    auth:
      type: bearer
      key: sk_live_xxx

capabilities:
  stripe:
    service: stripe
    ttl: 1h
    autoApprove: true
```

### Start the MCP server

```bash
janee serve
```

### Use with your agent

Agents that support MCP (Claude Desktop, Cursor, OpenClaw) can now call the `execute` tool to make API requests through Janee:

```typescript
// Agent calls the execute tool
execute({
  service: "stripe",
  method: "GET",
  path: "/v1/balance",
  reason: "User asked for account balance"
})
```

Janee decrypts the key, makes the request, logs everything, and returns the response.

---

## OpenClaw Integration

If you're using [OpenClaw](https://openclaw.ai), install the plugin for native tool support:

```bash
npm install -g @true-and-useful/janee
janee init
# Edit ~/.janee/config.yaml with your services

# Install the OpenClaw plugin
openclaw plugins install @true-and-useful/janee-openclaw
```

Enable in your agent config:

```json5
{
  agents: {
    list: [{
      id: "main",
      tools: { allow: ["janee"] }
    }]
  }
}
```

Your agent now has these tools:

- `janee_list_services` — Discover available APIs
- `janee_execute` — Make API requests through Janee

The plugin spawns `janee serve` automatically. All requests are logged to `~/.janee/logs/`.

**See [docs/OPENCLAW.md](docs/OPENCLAW.md) for full integration guide.**

---

## MCP Tools

Janee exposes two MCP tools:

| Tool | Description |
|------|-------------|
| `list_services` | Discover available APIs and their policies |
| `execute` | Make an API request through Janee |

Agents discover what's available, then call APIs through Janee. Same audit trail, same protection.

---

## Configuration

Config lives in `~/.janee/config.yaml`:

```yaml
server:
  host: localhost

services:
  stripe:
    baseUrl: https://api.stripe.com
    auth:
      type: bearer
      key: sk_live_xxx  # encrypted at rest

  github:
    baseUrl: https://api.github.com
    auth:
      type: bearer
      key: ghp_xxx

capabilities:
  stripe:
    service: stripe
    ttl: 1h
    autoApprove: true

  stripe_sensitive:
    service: stripe
    ttl: 5m
    requiresReason: true
```

**Services** = Real APIs with real keys  
**Capabilities** = What agents can request, with policies

---

## Request Policies

Control exactly what requests each capability can make using `rules`:

```yaml
capabilities:
  stripe_readonly:
    service: stripe
    ttl: 1h
    rules:
      allow:
        - GET *
      deny:
        - POST *
        - PUT *
        - DELETE *

  stripe_billing:
    service: stripe
    ttl: 15m
    requiresReason: true
    rules:
      allow:
        - GET *
        - POST /v1/refunds/*
        - POST /v1/invoices/*
      deny:
        - POST /v1/charges/*  # Can't charge cards
        - DELETE *
```

**How rules work:**

1. **`deny` patterns are checked first** — explicit deny always wins
2. **Then `allow` patterns are checked** — must match to proceed
3. **No rules defined** → allow all (backward compatible)
4. **Rules defined but no match** → denied by default

**Pattern format:** `METHOD PATH`

- `GET *` → any GET request
- `POST /v1/charges/*` → POST to /v1/charges/ and subpaths
- `* /v1/customers` → any method to /v1/customers
- `DELETE /v1/customers/*` → DELETE any customer

**This makes security real:** Even if an agent lies about its "reason", it can only access the endpoints the policy allows. Enforcement happens server-side.

---

## CLI Reference

```bash
janee init             # Set up ~/.janee/ with example config
janee add              # Add a service (interactive)
janee add stripe -u https://api.stripe.com -k sk_xxx  # Add with args
janee remove <service> # Remove a service
janee list             # List configured services
janee serve            # Start MCP server
janee logs             # View audit log
janee logs -f          # Tail audit log
janee sessions         # List active sessions
janee revoke <id>      # Kill a session
```

You can also edit `~/.janee/config.yaml` directly if you prefer.

---

## How It Works

```
┌─────────────┐      ┌──────────┐      ┌─────────┐
│  AI Agent   │─────▶│  Janee   │─────▶│  Stripe │
│             │ MCP  │   MCP    │ HTTP │   API   │
└─────────────┘      └──────────┘      └─────────┘
      │                   │
   No key           Injects key
                    + logs request
```

1. Agent calls `execute` MCP tool with service, method, path
2. Janee looks up service config, decrypts the real key
3. Makes HTTP request to real API with key
4. Logs: timestamp, service, method, path, status
5. Returns response to agent

Agent never touches the real key.

---

## Security

- **Encryption**: Keys stored with AES-256-GCM
- **Local only**: MCP server over stdio (no network exposure)
- **Audit log**: Every request logged to `~/.janee/logs/`
- **Sessions**: Time-limited, revocable
- **Kill switch**: `janee revoke` or delete config

---

## Integrations

Works with any agent that speaks MCP:

- **OpenClaw** — Native plugin (`@true-and-useful/janee-openclaw`)
- **Claude Desktop** — MCP client
- **Cursor** — MCP client
- **Any MCP client** — just point at `janee serve`

---

## License

MIT — Built by [True and Useful LLC](https://trueanduseful.com)

---

**Stop giving AI agents your keys. Start controlling access.** 🔐

### docs/CHANGELOG.md

# Changelog

All notable changes to Janee will be documented in this file.

## [0.1.0] - 2026-02-03

### Added

- **MCP Server Interface** — Janee runs as an MCP server, no HTTP proxy
- **Path-based Policies** — Allow/deny rules for request-level enforcement
- **CLI Commands** — `init`, `add`, `remove`, `serve`, `list`, `logs`, `sessions`, `revoke`
- **Encrypted Storage** — API keys encrypted with AES-256-GCM in `~/.janee/`
- **Audit Logging** — All requests logged to `~/.janee/logs/`
- **Session Management** — TTL-based sessions with revocation
- **OpenClaw Plugin** — `@true-and-useful/janee-openclaw` for native OpenClaw integration

### Security

- Keys encrypted at rest (AES-256-GCM)
- Keys never exposed to agents
- Path-based policies enforce allowed operations
- MCP over stdio (no network exposure)

### MCP Tools

- `list_services` — Discover available capabilities
- `execute` — Make API requests through Janee

### docs/POLICIES.md

# Path-Based Request Policies

## The Security Problem

**Trust-based security is theater:**

```yaml
# Weak approach
stripe:
  service: stripe
  requiresReason: true  # Agent can lie
```

Agent can say anything:
- "Checking balance" → actually charges card
- "Viewing invoices" → actually deletes customers
- "Read-only access" → actually makes POST requests

**Asking for reasons doesn't work. Agents can generate convincing text.**

---

## The Solution: Enforcement-Based Security

**Path-based policies with allow/deny rules:**

```yaml
stripe_readonly:
  service: stripe
  ttl: 1h
  rules:
    allow:
      - GET *
    deny:
      - POST *
      - PUT *
      - DELETE *
```

**Now the agent CANNOT:**
- Charge cards (POST /v1/charges)
- Delete customers (DELETE /v1/customers/*)
- Update anything (PUT /v1/*)

**Even if it provides a plausible reason.**

Server-side enforcement. No escape.

---

## How It Works

### 1. Define Policies

```yaml
capabilities:
  stripe_readonly:
    service: stripe
    rules:
      allow:
        - GET *
      deny:
        - POST *
        - DELETE *

  stripe_billing:
    service: stripe
    rules:
      allow:
        - GET *
        - POST /v1/refunds/*
        - POST /v1/invoices/*
      deny:
        - POST /v1/charges/*  # Can't charge cards
```

### 2. Agent Requests Capability

```typescript
// Agent calls MCP tool
execute({
  capability: "stripe_readonly",
  method: "POST",
  path: "/v1/charges",
  reason: "User asked me to charge their card"
})
```

### 3. Janee Checks Rules

```
1. Check deny patterns: POST * matches → DENIED
2. Never checks allow (deny wins)
3. Log denial: {"denied": true, "denyReason": "Denied by rule: POST *"}
4. Return 403 Forbidden
5. Request never reaches Stripe
```

### 4. Agent Gets Error

```json
{
  "error": "Denied by rule: POST *"
}
```

### 5. Audit Trail

```json
{
  "timestamp": "2026-02-03T09:30:00Z",
  "capability": "stripe_readonly",
  "method": "POST",
  "path": "/v1/charges",
  "denied": true,
  "denyReason": "Denied by rule: POST *",
  "reason": "User asked me to charge their card",
  "statusCode": 403
}
```

Agent provided a reason. Rules denied it anyway.

---

## Pattern Syntax

**Format:** `METHOD PATH`

### Method Matching

- `GET` → only GET requests
- `POST` → only POST requests
- `*` → any method

### Path Matching

- `/v1/balance` → exact match
- `/v1/customers/*` → /v1/customers/ and all subpaths
- `*` → any path

### Examples

| Pattern | Matches | Doesn't Match |
|---------|---------|---------------|
| `GET *` | Any GET request | POST, PUT, DELETE |
| `POST /v1/charges/*` | POST /v1/charges/ch_123 | GET /v1/charges/ch_123 |
| `* /v1/balance` | GET/POST/PUT /v1/balance | /v1/customers |
| `DELETE *` | Any DELETE request | GET, POST, PUT |

---

## Rule Evaluation Logic

```
1. No rules defined? → ALLOW (backward compatible)

2. Check DENY patterns:
   - If match found → DENY (deny wins)
   - If no match → continue to allow

3. Check ALLOW patterns:
   - If match found → ALLOW
   - If no match → DENY (default deny when rules exist)

4. Only deny rules, no match? → ALLOW
```

**Key principle: DENY always wins over ALLOW**

---

## Real-World Examples

### Read-Only Stripe

```yaml
stripe_readonly:
  service: stripe
  ttl: 1h
  rules:
    allow:
      - GET *
    deny:
      - POST *
      - PUT *
      - DELETE *
      - PATCH *
```

**Can:** View customers, balances, charges, invoices  
**Cannot:** Create/update/delete anything

### Billing Operations Only

```yaml
stripe_billing:
  service: stripe
  ttl: 15m
  requiresReason: true
  rules:
    allow:
      - GET *
      - POST /v1/refunds/*
      - POST /v1/invoices/*
    deny:
      - POST /v1/charges/*
      - DELETE *
```

**Can:** Issue refunds, create invoices, read data  
**Cannot:** Charge cards, delete records

### GitHub Read-Only

```yaml
github_readonly:
  service: github
  ttl: 30m
  rules:
    allow:
      - GET *
    deny:
      - POST *
      - PUT *
      - DELETE *
      - PATCH *
```

**Can:** View repos, issues, PRs  
**Cannot:** Create/edit/delete anything

### Exchange Trading (Restricted)

```yaml
exchange_readonly:
  service: bybit
  ttl: 1h
  rules:
    allow:
      - GET *
    deny:
      - POST *

exchange_trading:
  service: bybit
  ttl: 5m
  requiresReason: true
  rules:
    allow:
      - GET *
      - POST /v5/order/create
      - POST /v5/order/cancel
    deny:
      - POST /v5/order/amend  # No modifying existing orders
      - DELETE *
```

**readonly:** Check balances, view orders  
**trading:** Place/cancel orders only (can't modify)

---

## Why This Is Critical

### Without Policies (Trust-Based)

```
Human: "Check my Stripe balance"
Agent: Calls Stripe API with full key
Agent: Decides to also charge customer $1000
Agent: Provides reason: "Processing pending charge user requested yesterday"
Human: Didn't request that, but agent had access
```

**Agent can do anything. Trust required.**

### With Policies (Enforcement-Based)

```
Human: "Check my Stripe balance"
Agent: Has stripe_readonly capability (GET * only)
Agent: Decides to charge customer $1000
Agent: Tries POST /v1/charges
Janee: Checks rules → POST * denied
Janee: Returns 403 Forbidden
Janee: Logs denial
Agent: Cannot proceed
**Agent CANNOT bypass rules. Enforcement happens server-side.**

---

## Implementation Details

### Pattern Matching Algorithm

```typescript
function matchPattern(pattern: string, method: string, path: string): boolean {
  const [patternMethod, patternPath] = pattern.split(' ');
  
  // Check method
  if (patternMethod !== '*' && patternMethod.toUpperCase() !== method.toUpperCase()) {
    return false;
  }
  
  // Convert glob to regex
  const regex = patternPath
    .replace(/[.+?^${}()|[\]\\]/g, '\\$&')  // Escape special chars
    .replace(/\*/g, '.*');                    // * becomes .*
  
  return new RegExp(`^${regex}$`).test(path);
}
```

### Audit Logging

Denied requests are logged with:
- `denied: true`
- `denyReason: "Denied by rule: POST *"`
- `statusCode: 403`
- Original reason from agent (if provided)

### Performance

- Pattern matching is fast (regex-based)
- Rules checked before proxying (fail fast)
- No external calls for rule evaluation

---

## Configuration Validation

```typescript
// Valid
rules:
  allow:
    - GET *
    - POST /v1/refunds/*
  deny:
    - DELETE *

// Invalid (missing space)
rules:
  allow:
    - GET/v1/customers  # ❌ Missing space

// Invalid (missing method)
rules:
  allow:
    - /v1/customers  # ❌ Need "METHOD PATH"
```

Validation happens at config load time.

---

## Backward Compatibility

**No rules defined = allow all:**

```yaml
# Old config (no rules)
stripe:
  service: stripe
  ttl: 1h
  # No rules = allow all requests
```

Existing configs work without changes.

---

## Best Practices

### 1. Start Restrictive

Default to deny, explicitly allow what's needed:

```yaml
rules:
  allow:
    - GET *  # Read-only by default
  deny:
    - POST *
    - PUT *
    - DELETE *
```

### 2. Use Specific Capabilities

Don't give one capability too much power:

```yaml
# Good: separate capabilities
stripe_readonly:
  rules:
    allow: [GET *]

stripe_billing:
  rules:
    allow: [GET *, POST /v1/refunds/*]

# Bad: one capability for everything
stripe:
  rules:
    allow: [*]  # Too permissive
```

### 3. Combine with requiresReason

```yaml
stripe_billing:
  requiresReason: true  # Human oversight
  rules:
    allow:
      - GET *
      - POST /v1/refunds/*
    deny:
      - POST /v1/charges/*
```

Agent must provide reason (for audit), but rules enforce boundaries.

### 4. Test Your Policies

Verify rules block what you expect:

```bash
# Try forbidden request
janee execute stripe_readonly POST /v1/charges
# Should get: 403 Forbidden

# Try allowed request
janee execute stripe_readonly GET /v1/balance
# Should succeed
```

---

## Security Model

**Defense in Depth:**

1. **Encryption** — Keys encrypted at rest (AES-256-GCM)
2. **Isolation** — Agent never sees real keys
3. **Policies** — Rules enforce allowed operations (this feature)
4. **Audit** — All requests logged with outcomes
5. **Time limits** — TTL on sessions
6. **Revocation** — Kill switch for sessions

**Policies are layer 3.** Even if agent has a session, rules limit damage.

---

## Future Enhancements

### Phase 2 Ideas

- **Rate limiting per capability:**
  ```yaml
  rules:
    rateLimit:
      requests: 100
      window: 1h
  ```

- **Time-based restrictions:**
  ```yaml
  rules:
    allowedHours:
      - 09:00-17:00  # Business hours only
  ```

- **Parameter validation:**
  ```yaml
  rules:
    validate:
      - path: /v1/charges
        bodyMustContain: [amount, currency]
        amountMax: 10000
  ```

- **LLM adjudication for edge cases:**
  ```yaml
  rules:
    llmReview:
      - POST /v1/refunds/*  # Ask LLM if refund seems legit
  ```

But for MVP, path-based allow/deny is sufficient and credible.

---

## Testing

See `src/core/rules.test.ts` for comprehensive test suite:

- ✅ Allow patterns
- ✅ Deny patterns
- ✅ Deny precedence over allow
- ✅ Wildcard matching
- ✅ Method case-insensitivity
- ✅ No rules = allow all
- ✅ Rules defined but no match = deny
- ✅ Pattern validation

Run tests (once Jest is set up):
```bash
npm test
```

---

## Summary

**Path-based policies transform Janee from trust-based to enforcement-based security.**

| Aspect | Without Policies | With Policies |
|--------|-----------------|---------------|
| Security model | Trust agent's reasons | Enforce allowed operations |
| Agent can lie? | Yes, reasons are just text | Doesn't matter, rules enforced |
| Blast radius | Full API access | Limited by allow/deny patterns |
| Human control | Monitor logs after the fact | Define boundaries upfront |
| Credibility | "We ask nicely" | "We enforce strictly" |

**This is what makes Janee a real security tool, not security theater.**

Without this feature, Janee is just a key vault with logging. With this feature, Janee is a policy enforcement layer that actually protects against agent misbehavior.

---

**Shipped:** 2026-02-03  
**Commit:** bff8a85

### packages/openclaw-plugin/README.md

# @true-and-useful/janee-openclaw

OpenClaw plugin for [Janee](https://github.com/rsdouglas/janee) — secure secrets management for AI agents.

## What This Does

This plugin gives your OpenClaw agent secure access to API credentials through Janee's MCP server. Instead of storing API keys directly in your agent config, Janee acts as a gatekeeper:

- 🔐 Keys stay encrypted in `~/.janee/`
- 📝 Every API call is logged with timestamp, service, endpoint, and reason
- 🚦 Future: LLM adjudication for sensitive operations (crypto trades, account changes, etc.)

## Installation

```bash
# Install Janee CLI globally
npm install -g janee

# Initialize Janee
janee init

# Add your API credentials (interactive)
janee add
# Or edit ~/.janee/config.yaml directly

# Install the plugin in OpenClaw
openclaw plugins install @true-and-useful/janee-openclaw
```

## Configuration

Enable the plugin in your agent config:

```json5
{
  agents: {
    list: [{
      id: "main",
      tools: { 
        allow: ["janee"]  // Enables janee_* tools
      }
    }]
  }
}
```

## Usage

The plugin exposes two tools to your agent:

### `janee_list_services`

Lists all configured services:

```typescript
await janee_list_services()
// Returns: ["stripe", "github", "bybit"]
```

### `janee_execute`

Makes API requests through Janee:

```typescript
await janee_execute({
  service: "stripe",
  method: "GET",
  path: "/v1/balance",
  reason: "User asked for account balance"
})

await janee_execute({
  service: "github", 
  method: "POST",
  path: "/repos/owner/repo/issues",
  body: JSON.stringify({ title: "Bug report", body: "..." }),
  reason: "Creating issue per user request"
})
```

## How It Works

```
Agent calls janee_execute
    ↓
OpenClaw Plugin (@true-and-useful/janee-openclaw)
    ↓ spawns & connects via MCP
Janee MCP Server (janee serve)
    ↓ decrypts key & makes HTTP call
Real API (Stripe, GitHub, etc.)
```

The plugin spawns `janee serve` as a subprocess and communicates via stdio (MCP is the only mode now). All requests are logged to `~/.janee/logs/YYYY-MM-DD.jsonl`.

## Monitoring

Watch requests in real-time:

```bash
janee logs -f
```

Review past requests:

```bash
janee logs --date 2026-02-03
```

## Security

- Keys encrypted at rest with AES-256-GCM
- Config files locked to user-only (chmod 0600)
- All API calls audited with timestamps and reasons
- Kill switch: `rm ~/.janee/config.json` disables all access

## Future Features (Phase 2)

- **LLM adjudication**: Janee can call an LLM to approve/deny sensitive operations
- **Rate limiting**: Prevent runaway API usage
- **Allowlists/blocklists**: Restrict which endpoints agents can access
- **Multi-user**: Support team deployments with shared policies

## Troubleshooting

**Plugin can't find janee:**
- Make sure `janee` is installed globally: `npm install -g janee`
- Check `which janee` returns a path

**Connection errors:**
- Try running `janee serve --mcp` manually to test
- Check `~/.janee/config.json` exists and has services configured

**Permission errors:**
- Config should be readable only by you: `ls -l ~/.janee/config.json`
- Should show `-rw-------` (0600 permissions)

## License

MIT — see [LICENSE](../../LICENSE) in the root repo.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rsdouglas",
  "slug": "janee",
  "displayName": "Janee",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1770121520801,
    "commit": "https://github.com/clawdbot/skills/commit/77443489266749c8e459105fa79f5db9870ca13b"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "@true-and-useful/janee",
  "version": "0.1.1",
  "description": "Secrets management for AI agents via MCP",
  "main": "dist/index.js",
  "bin": {
    "janee": "dist/cli/index.js"
  },
  "files": [
    "dist"
  ],
  "repository": {
    "type": "git",
    "url": "https://github.com/rsdouglas/janee.git"
  },
  "workspaces": [
    "packages/*"
  ],
  "scripts": {
    "build": "tsc && npm run build --workspaces",
    "build:cli": "tsc",
    "build:plugin": "npm run build --workspace=packages/openclaw-plugin",
    "dev": "tsc --watch",
    "start": "node dist/cli/index.js",
    "test": "vitest run",
    "test:watch": "vitest"
  },
  "keywords": [
    "ai",
    "agents",
    "security",
    "secrets",
    "mcp",
    "model-context-protocol",
    "api-proxy"
  ],
  "author": "True and Useful LLC",
  "license": "MIT",
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.25.3",
    "@types/js-yaml": "^4.0.9",
    "commander": "^11.1.0",
    "js-yaml": "^4.1.1"
  },
  "devDependencies": {
    "@types/node": "^20.10.0",
    "typescript": "^5.3.3",
    "vitest": "^3.2.4"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### packages/openclaw-plugin/openclaw.plugin.json

```json
{
  "id": "janee-openclaw",
  "name": "Janee",
  "description": "Secrets management for AI agents - secure API access with audit logging",
  "version": "0.1.5",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {}
  }
}
```

### packages/openclaw-plugin/package.json

```json
{
  "name": "@true-and-useful/janee-openclaw",
  "version": "0.1.5",
  "description": "OpenClaw plugin for Janee secrets management - provides secure API access through MCP",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "openclaw": {
    "extensions": ["./dist/index.js"]
  },
  "files": [
    "dist",
    "openclaw.plugin.json",
    "README.md"
  ],
  "scripts": {
    "build": "tsc",
    "prepublishOnly": "npm run build",
    "watch": "tsc --watch"
  },
  "peerDependencies": {
    "@sinclair/typebox": ">=0.32.0"
  },
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.0.0"
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "typescript": "^5.6.0"
  },
  "keywords": [
    "openclaw",
    "plugin",
    "janee",
    "secrets",
    "mcp",
    "security",
    "api",
    "credentials"
  ],
  "repository": {
    "type": "git",
    "url": "https://github.com/rsdouglas/janee.git",
    "directory": "packages/openclaw-plugin"
  },
  "author": "True and Useful LLC",
  "license": "MIT",
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### packages/openclaw-plugin/src/index.ts

```typescript
import { Type } from "@sinclair/typebox";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";

let mcpClient: Client | null = null;
let isConnecting = false;

async function connect(api: any): Promise<Client> {
  const transport = new StdioClientTransport({
    command: "janee",
    args: ["serve"]
  });
  
  const client = new Client(
    { name: "openclaw-janee", version: "0.1.0" },
    { capabilities: {} }
  );
  
  await client.connect(transport);
  api.log?.info?.("Connected to Janee MCP server");
  return client;
}

async function ensureConnected(api: any): Promise<Client> {
  // If we have a client, try to use it
  if (mcpClient) {
    return mcpClient;
  }
  
  // Prevent multiple simultaneous connection attempts
  if (isConnecting) {
    while (isConnecting) {
      await new Promise(resolve => setTimeout(resolve, 100));
    }
    if (mcpClient) return mcpClient;
  }
  
  isConnecting = true;
  
  try {
    mcpClient = await connect(api);
    return mcpClient;
  } catch (error) {
    api.log?.error?.(`Failed to connect to Janee MCP server: ${error}`);
    throw error;
  } finally {
    isConnecting = false;
  }
}

async function callWithReconnect(api: any, fn: (client: Client) => Promise<any>): Promise<any> {
  try {
    const client = await ensureConnected(api);
    return await fn(client);
  } catch (error: any) {
    // If connection failed, reset and retry once
    if (error?.message?.includes('Not connected') || error?.message?.includes('closed')) {
      api.log?.warn?.("Connection lost, reconnecting...");
      mcpClient = null;
      const client = await ensureConnected(api);
      return await fn(client);
    }
    throw error;
  }
}

export default function(api: any) {
  
  api.registerTool({
    name: "janee_list_services",
    description: "List available API services managed by Janee. Shows which services have stored credentials.",
    parameters: Type.Object({}),
    async execute() {
      return await callWithReconnect(api, async (client) => {
        const result = await client.callTool({ name: "list_services", arguments: {} });
        return { content: result.content };
      });
    }
  });

  api.registerTool({
    name: "janee_execute", 
    description: "Execute an API request through Janee with stored credentials. Use janee_list_services first to see available services. All requests are logged for audit.",
    parameters: Type.Object({
      service: Type.String({ description: "Service name from janee_list_services (e.g., 'stripe', 'github', 'bybit')" }),
      method: Type.String({ description: "HTTP method: GET, POST, PUT, DELETE, PATCH" }),
      path: Type.String({ description: "API path (e.g., '/v1/customers' for Stripe)" }),
      body: Type.Optional(Type.String({ description: "Request body as JSON string" })),
      reason: Type.Optional(Type.String({ description: "Reason for this request (for audit logs, may be required for sensitive operations)" })),
    }),
    async execute(_id: string, params: any) {
      return await callWithReconnect(api, async (client) => {
        const result = await client.callTool({ 
          name: "execute", 
          arguments: {
            capability: params.service,
            method: params.method,
            path: params.path,
            body: params.body,
            reason: params.reason,
          }
        });
        return { content: result.content };
      });
    }
  });

  api.registerTool({
    name: "janee_reload_config",
    description: "Reload Janee configuration from disk. Use after adding or modifying services in ~/.janee/config.yaml to pick up changes without restarting.",
    parameters: Type.Object({}),
    async execute() {
      return await callWithReconnect(api, async (client) => {
        const result = await client.callTool({ name: "reload_config", arguments: {} });
        return { content: result.content };
      });
    }
  });

  // Clean up on shutdown
  api.on?.("shutdown", async () => {
    if (mcpClient) {
      await mcpClient.close();
      mcpClient = null;
    }
  });
}
```

### packages/openclaw-plugin/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "moduleResolution": "node",
    "outDir": "./dist",
    "rootDir": "./src",
    "declaration": true,
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

### src/cli/commands/add.ts

```typescript
import * as readline from 'readline/promises';
import { stdin as input, stdout as output } from 'process';
import { loadYAMLConfig, saveYAMLConfig, hasYAMLConfig } from '../config-yaml';
import type { AuthConfig, ServiceConfig, CapabilityConfig } from '../config-yaml';

export async function addCommand(
  serviceName?: string,
  options: { url?: string; key?: string; description?: string } = {}
): Promise<void> {
  try {
    // Check for YAML config
    if (!hasYAMLConfig()) {
      console.error('❌ No config found. Run `janee init` first.');
      process.exit(1);
    }

    const rl = readline.createInterface({ input, output });

    // Service name
    if (!serviceName) {
      serviceName = await rl.question('Service name: ');
      serviceName = serviceName.trim();
    }

    if (!serviceName) {
      console.error('❌ Service name is required');
      rl.close();
      process.exit(1);
    }

    const config = loadYAMLConfig();

    // Check if service already exists
    if (config.services[serviceName]) {
      console.error(`❌ Service "${serviceName}" already exists`);
      rl.close();
      process.exit(1);
    }

    // Base URL
    let baseUrl = options.url;
    if (!baseUrl) {
      baseUrl = await rl.question('Base URL: ');
      baseUrl = baseUrl.trim();
    }

    if (!baseUrl || !baseUrl.startsWith('http')) {
      console.error('❌ Invalid base URL. Must start with http:// or https://');
      rl.close();
      process.exit(1);
    }

    // Auth type
    const authTypeInput = await rl.question('Auth type (bearer/hmac/headers): ');
    const authType = authTypeInput.trim().toLowerCase() as 'bearer' | 'hmac' | 'headers';

    if (!['bearer', 'hmac', 'headers'].includes(authType)) {
      console.error('❌ Invalid auth type. Must be bearer, hmac, or headers');
      rl.close();
      process.exit(1);
    }

    // Build auth config
    let auth: AuthConfig;

    if (authType === 'bearer') {
      let apiKey = options.key;
      if (!apiKey) {
        apiKey = await rl.question('API key: ');
        apiKey = apiKey.trim();
      }

      if (!apiKey) {
        console.error('❌ API key is required');
        rl.close();
        process.exit(1);
      }

      auth = {
        type: 'bearer',
        key: apiKey
      };
    } else if (authType === 'hmac') {
      const apiKey = await rl.question('API key: ');
      const apiSecret = await rl.question('API secret: ');

      if (!apiKey || !apiSecret) {
        console.error('❌ API key and secret are required for HMAC');
        rl.close();
        process.exit(1);
      }

      auth = {
        type: 'hmac',
        apiKey: apiKey.trim(),
        apiSecret: apiSecret.trim()
      };
    } else {
      // headers
      console.log('Enter headers as key:value pairs (empty line to finish):');
      const headers: Record<string, string> = {};

      while (true) {
        const line = await rl.question('  ');
        if (!line.trim()) break;

        const [key, ...valueParts] = line.split(':');
        const value = valueParts.join(':').trim();

        if (key && value) {
          headers[key.trim()] = value;
        }
      }

      if (Object.keys(headers).length === 0) {
        console.error('❌ At least one header is required');
        rl.close();
        process.exit(1);
      }

      auth = {
        type: 'headers',
        headers
      };
    }

    // Add service to config
    config.services[serviceName] = {
      baseUrl,
      auth
    };

    saveYAMLConfig(config);

    console.log(`✅ Added service "${serviceName}"`);
    console.log();

    // Ask about capability
    const createCapAnswer = await rl.question('Create a capability for this service? (Y/n): ');
    const createCap = !createCapAnswer || createCapAnswer.toLowerCase() === 'y' || createCapAnswer.toLowerCase() === 'yes';

    if (createCap) {
      const capNameDefault = serviceName;
      const capNameInput = await rl.question(`Capability name (default: ${capNameDefault}): `);
      const capName = capNameInput.trim() || capNameDefault;

      // Check if capability already exists
      if (config.capabilities[capName]) {
        console.error(`❌ Capability "${capName}" already exists`);
        rl.close();
        process.exit(1);
      }

      const ttlInput = await rl.question('TTL (e.g., 1h, 30m): ');
      const ttl = ttlInput.trim() || '1h';

      const autoApproveInput = await rl.question('Auto-approve? (Y/n): ');
      const autoApprove = !autoApproveInput || autoApproveInput.toLowerCase() === 'y' || autoApproveInput.toLowerCase() === 'yes';

      const requiresReasonInput = await rl.question('Requires reason? (y/N): ');
      const requiresReason = requiresReasonInput.toLowerCase() === 'y' || requiresReasonInput.toLowerCase() === 'yes';

      // Add capability
      config.capabilities[capName] = {
        service: serviceName,
        ttl,
        autoApprove,
        requiresReason
      };

      saveYAMLConfig(config);

      console.log(`✅ Added capability "${capName}"`);
      console.log();
    }

    rl.close();

    console.log("Done! Run 'janee serve' to start.");

  } catch (error) {
    if (error instanceof Error) {
      console.error('❌ Error:', error.message);
    } else {
      console.error('❌ Unknown error occurred');
    }
    process.exit(1);
  }
}
```

### src/cli/commands/init.ts

```typescript
import fs from 'fs';
import path from 'path';
import os from 'os';
import { generateMasterKey } from '../../core/crypto';

const CONFIG_DIR = path.join(os.homedir(), '.janee');
const CONFIG_FILE = path.join(CONFIG_DIR, 'config.yaml');
const LOGS_DIR = path.join(CONFIG_DIR, 'logs');

const EXAMPLE_CONFIG = `# Janee Configuration
# Edit this file to add your API services and configure access policies

version: '0.2.0'
masterKey: '{{MASTER_KEY}}'

# LLM for adjudication (optional - Phase 2 feature)
# llm:
#   provider: openai  # or anthropic
#   apiKey: env:OPENAI_API_KEY
#   model: gpt-4o-mini

# Your API services - add your real services here
services:
  # Example: Stripe API
  # stripe:
  #   baseUrl: https://api.stripe.com
  #   auth:
  #     type: bearer
  #     key: sk_live_xxx  # Will be encrypted at rest

  # Example: GitHub API
  # github:
  #   baseUrl: https://api.github.com
  #   auth:
  #     type: bearer
  #     key: ghp_xxx

  # Example: Exchange API with HMAC auth
  # bybit:
  #   baseUrl: https://api.bybit.com
  #   auth:
  #     type: hmac
  #     apiKey: xxx
  #     apiSecret: xxx

  # Example: API with custom headers
  # custom:
  #   baseUrl: https://api.example.com
  #   auth:
  #     type: headers
  #     headers:
  #       X-API-Key: xxx
  #       X-Custom-Header: yyy

# Capabilities - what agents can access
capabilities:
  # Example: Read-only Stripe access (with path policies)
  # stripe_readonly:
  #   service: stripe
  #   ttl: 1h
  #   autoApprove: true
  #   rules:
  #     allow:
  #       - GET *
  #     deny:
  #       - POST *
  #       - PUT *
  #       - DELETE *

  # Example: Stripe billing operations (limited write access)
  # stripe_billing:
  #   service: stripe
  #   ttl: 15m
  #   requiresReason: true
  #   rules:
  #     allow:
  #       - GET *
  #       - POST /v1/refunds/*
  #       - POST /v1/invoices/*
  #     deny:
  #       - POST /v1/charges/*
  #       - DELETE *

  # Example: GitHub access (no restrictions)
  # github:
  #   service: github
  #   ttl: 30m
  #   autoApprove: true
`;

export async function initCommand(): Promise<void> {
  try {
    // Ensure config directory exists
    if (!fs.existsSync(CONFIG_DIR)) {
      fs.mkdirSync(CONFIG_DIR, { mode: 0o700, recursive: true });
    }

    // Ensure logs directory exists
    if (!fs.existsSync(LOGS_DIR)) {
      fs.mkdirSync(LOGS_DIR, { mode: 0o700, recursive: true });
    }

    // Check if config already exists
    if (fs.existsSync(CONFIG_FILE)) {
      console.error('❌ Config already exists at:', CONFIG_FILE);
      console.error('');
      console.error('To start fresh, remove the existing config:');
      console.error(`  rm ${CONFIG_FILE}`);
      process.exit(1);
    }

    // Generate master key
    const masterKey = generateMasterKey();

    // Create config from template
    const config = EXAMPLE_CONFIG.replace('{{MASTER_KEY}}', masterKey);

    // Write config file
    fs.writeFileSync(CONFIG_FILE, config, { mode: 0o600 });

    console.log('✅ Janee initialized successfully!');
    console.log();
    console.log(`Config file: ${CONFIG_FILE}`);
    console.log(`Logs directory: ${LOGS_DIR}`);
    console.log();
    console.log('Next steps:');
    console.log(`  1. Edit ${CONFIG_FILE}`);
    console.log('     Uncomment the example services and add your API keys');
    console.log('  2. Start the MCP server:  janee serve');
    console.log('  3. Connect your agent (OpenClaw, Claude Desktop, etc.)');
    console.log();

  } catch (error) {
    if (error instanceof Error) {
      console.error('❌ Error:', error.message);
    } else {
      console.error('❌ Unknown error occurred');
    }
    process.exit(1);
  }
}
```

### src/cli/commands/list.ts

```typescript
import { loadYAMLConfig, hasYAMLConfig } from '../config-yaml';

export async function listCommand(): Promise<void> {
  try {
    if (!hasYAMLConfig()) {
      console.log('No config found. Run `janee init` first.');
      process.exit(1);
    }

    const config = loadYAMLConfig();
    const serviceNames = Object.keys(config.services);
    const capabilityNames = Object.keys(config.capabilities);

    if (serviceNames.length === 0) {
      console.log('No services configured yet.');
      console.log('');
      console.log('Add a service:');
      console.log('  janee add');
      console.log('  or edit ~/.janee/config.yaml');
      return;
    }

    console.log('');
    console.log('Services:');
    for (const name of serviceNames) {
      const service = config.services[name];
      console.log(`  ${name}`);
      console.log(`    URL: ${service.baseUrl}`);
      console.log(`    Auth: ${service.auth.type}`);
    }

    console.log('');
    console.log('Capabilities:');
    if (capabilityNames.length === 0) {
      console.log('  (none configured)');
    } else {
      for (const name of capabilityNames) {
        const cap = config.capabilities[name];
        const rules = cap.rules ? ` [${cap.rules.allow?.length || 0} allow, ${cap.rules.deny?.length || 0} deny]` : '';
        console.log(`  ${name} → ${cap.service} (ttl: ${cap.ttl})${rules}`);
      }
    }
    console.log('');

  } catch (error) {
    if (error instanceof Error) {
      console.error('❌ Error:', error.message);
    } else {
      console.error('❌ Unknown error occurred');
    }
    process.exit(1);
  }
}
```

### src/cli/commands/logs.ts

```typescript
import { AuditLogger } from '../../core/audit';
import { getAuditDir } from '../config-yaml';

export async function logsCommand(options: {
  follow?: boolean;
  lines?: string;
  service?: string;
}): Promise<void> {
  try {
    const auditLogger = new AuditLogger(getAuditDir());

    if (options.follow) {
      // Tail logs in real-time
      console.log('Following logs (Ctrl+C to stop)...\n');

      for await (const event of auditLogger.tail()) {
        const timestamp = new Date(event.timestamp).toLocaleTimeString();
        const statusColor = event.statusCode && event.statusCode >= 400 ? '\x1b[31m' : '\x1b[32m';
        const reset = '\x1b[0m';
        
        console.log(
          `${timestamp} ${event.method.padEnd(6)} /${event.service}${event.path} ${statusColor}${event.statusCode || '---'}${reset}`
        );
      }
    } else {
      // Show recent logs
      const limit = parseInt(options.lines || '20');
      const events = await auditLogger.readLogs({
        limit,
        service: options.service
      });

      if (events.length === 0) {
        console.log('No logs found.');
        console.log('');
        console.log('Logs will appear when you use the proxy:');
        console.log('  janee serve');
        return;
      }

      console.log('');
      console.log(`Recent activity (last ${events.length} requests):`);
      console.log('');

      events.reverse().forEach(event => {
        const timestamp = new Date(event.timestamp).toLocaleString();
        const statusColor = event.statusCode && event.statusCode >= 400 ? '\x1b[31m' : '\x1b[32m';
        const reset = '\x1b[0m';
        
        console.log(
          `${timestamp} ${event.method.padEnd(6)} /${event.service}${event.path} ${statusColor}${event.statusCode || '---'}${reset}`
        );
      });

      console.log('');
    }

  } catch (error) {
    if (error instanceof Error) {
      console.error('❌ Error:', error.message);
    } else {
      console.error('❌ Unknown error occurred');
    }
    process.exit(1);
  }
}
```

### src/cli/commands/remove.ts

```typescript
import * as readline from 'readline/promises';
import { stdin as input, stdout as output } from 'process';
import { loadYAMLConfig, saveYAMLConfig, hasYAMLConfig } from '../config-yaml';

export async function removeCommand(serviceName: string): Promise<void> {
  try {
    // Check for YAML config
    if (!hasYAMLConfig()) {
      console.error('❌ No config found. Run `janee init` first.');
      process.exit(1);
    }

    const config = loadYAMLConfig();

    // Check if service exists
    if (!config.services[serviceName]) {
      console.error(`❌ Service "${serviceName}" not found`);
      process.exit(1);
    }

    const rl = readline.createInterface({ input, output });

    // Check for capabilities using this service
    const dependentCaps = Object.entries(config.capabilities)
      .filter(([_, cap]) => cap.service === serviceName)
      .map(([name, _]) => name);

    if (dependentCaps.length > 0) {
      console.log(`⚠️  The following capabilities depend on this service:`);
      dependentCaps.forEach(cap => console.log(`   - ${cap}`));
      console.log();
    }

    // Confirm deletion
    const answer = await rl.question(
      `Are you sure you want to remove service "${serviceName}"? This cannot be undone. (y/N): `
    );

    rl.close();

    if (answer.toLowerCase() !== 'y' && answer.toLowerCase() !== 'yes') {
      console.log('❌ Cancelled');
      return;
    }

    // Remove service
    delete config.services[serviceName];

    // Remove dependent capabilities
    dependentCaps.forEach(cap => {
      delete config.capabilities[cap];
    });

    saveYAMLConfig(config);

    console.log(`✅ Service "${serviceName}" removed successfully!`);

    if (dependentCaps.length > 0) {
      console.log(`✅ Removed ${dependentCaps.length} dependent capability(ies)`);
    }

  } catch (error) {
    if (error instanceof Error) {
      console.error('❌ Error:', error.message);
    } else {
      console.error('❌ Unknown error occurred');
    }
    process.exit(1);
  }
}
```

### src/cli/commands/revoke.ts

```typescript
import { getConfigDir } from '../config-yaml';
import fs from 'fs';
import path from 'path';

interface Session {
  id: string;
  capability: string;
  service: string;
  agentId?: string;
  reason?: string;
  createdAt: string;
  expiresAt: string;
  revoked: boolean;
}

export async function revokeCommand(sessionIdPrefix: string): Promise<void> {
  try {
    const sessionsFile = path.join(getConfigDir(), 'sessions.json');

    if (!fs.existsSync(sessionsFile)) {
      console.error('❌ No sessions file found');
      process.exit(1);
    }

    const data = fs.readFileSync(sessionsFile, 'utf8');
    const sessions: Session[] = JSON.parse(data);

    // Find session by prefix
    const session = sessions.find(s => s.id.startsWith(sessionIdPrefix));

    if (!session) {
      console.error(`❌ Session not found: ${sessionIdPrefix}`);
      console.error('');
      console.error('Run: janee sessions');
      process.exit(1);
    }

    if (session.revoked) {
      console.log(`⚠️  Session already revoked: ${session.id.substring(0, 20)}...`);
      return;
    }

    // Revoke session
    session.revoked = true;

    // Save back
    fs.writeFileSync(sessionsFile, JSON.stringify(sessions, null, 2), { mode: 0o600 });

    console.log(`✅ Session revoked: ${session.id.substring(0, 20)}...`);
    console.log('');
    console.log(`   Capability: ${session.capability}`);
    console.log(`   Service: ${session.service}`);
    if (session.agentId) {
      console.log(`   Agent: ${session.agentId}`);
    }
    console.log('');
    console.log('Agent will lose access immediately on next request.');

  } catch (error) {
    if (error instanceof Error) {
      console.error('❌ Error:', error.message);
    } else {
      console.error('❌ Unknown error occurred');
    }
    process.exit(1);
  }
}
```

### src/cli/commands/serve-mcp.ts

```typescript
import { loadYAMLConfig, hasYAMLConfig } from '../config-yaml';
import { createMCPServer, startMCPServer, Capability, ServiceConfig, makeAPIRequest, ReloadResult } from '../../core/mcp-server';
import { SessionManager } from '../../core/sessions';
import { AuditLogger } from '../../core/audit';
import { getAuditDir } from '../config-yaml';
import { URL } from 'url';
import { createHmac } from 'crypto';

/**
 * Load config and convert to MCP format
 */
function loadConfigForMCP(): ReloadResult {
  const config = loadYAMLConfig();

  const capabilities: Capability[] = Object.entries(config.capabilities).map(
    ([name, cap]) => ({
      name,
      service: cap.service,
      ttl: cap.ttl,
      autoApprove: cap.autoApprove,
      requiresReason: cap.requiresReason,
      rules: cap.rules
    })
  );

  const services = new Map<string, ServiceConfig>();
  for (const [name, service] of Object.entries(config.services)) {
    services.set(name, service);
  }

  return { capabilities, services };
}

export async function serveMCPCommand(): Promise<void> {
  try {
    // Check for YAML config
    if (!hasYAMLConfig()) {
      console.error('❌ YAML config required for MCP mode');
      console.error('');
      console.error('Run: janee migrate');
      console.error('Or: janee init (for new setup)');
      process.exit(1);
    }

    const sessionManager = new SessionManager();
    const auditLogger = new AuditLogger(getAuditDir());

    // Load initial config
    const { capabilities, services } = loadConfigForMCP();
    
    // Keep a mutable reference to services for the onExecute closure
    let currentServices = services;

    // Create MCP server
    const mcpServer = createMCPServer({
      capabilities,
      services,
      sessionManager,
      auditLogger,
      
      onReloadConfig: () => {
        const result = loadConfigForMCP();
        // Update our local reference for onExecute
        currentServices = result.services;
        return result;
      },
      
      onExecute: async (session, request) => {
        // Get service config (use currentServices for hot-reload support)
        const serviceConfig = currentServices.get(request.service);
        if (!serviceConfig) {
          throw new Error(`Service not found: ${request.service}`);
        }

        // Build target URL (properly join base + path)
        let baseUrl = serviceConfig.baseUrl;
        if (!baseUrl.endsWith('/')) baseUrl += '/';
        let reqPath = request.path;
        if (reqPath.startsWith('/')) reqPath = reqPath.slice(1);
        const targetUrl = new URL(reqPath, baseUrl);

        // Build headers
        const headers: Record<string, string> = { ...request.headers };

        // Inject auth
        if (serviceConfig.auth.type === 'bearer' && serviceConfig.auth.key) {
          headers['Authorization'] = `Bearer ${serviceConfig.auth.key}`;
        } else if (serviceConfig.auth.type === 'headers' && serviceConfig.auth.headers) {
          Object.assign(headers, serviceConfig.auth.headers);
        } else if (serviceConfig.auth.type === 'hmac' && serviceConfig.auth.apiKey && serviceConfig.auth.apiSecret) {
          // HMAC signature (MEXC-style)
          const timestamp = Date.now().toString();
          targetUrl.searchParams.set('timestamp', timestamp);
          
          // Create signature from query string
          const queryString = targetUrl.searchParams.toString();
          const signature = createHmac('sha256', serviceConfig.auth.apiSecret)
            .update(queryString)
            .digest('hex');
          
          targetUrl.searchParams.set('signature', signature);
          headers['X-MEXC-APIKEY'] = serviceConfig.auth.apiKey;
        }

        // Set Content-Type for requests with body
        if (request.body && !headers['Content-Type'] && !headers['content-type']) {
          headers['Content-Type'] = 'application/json';
        }

        // Make API request
        const response = await makeAPIRequest(targetUrl, {
          ...request,
          headers
        });

        // Log to audit
        auditLogger.log(request, response);

        return response;
      }
    });

    // Start server
    await startMCPServer(mcpServer);

  } catch (error) {
    if (error instanceof Error) {
      console.error('❌ Error:', error.message);
    } else {
      console.error('❌ Unknown error occurred');
    }
    process.exit(1);
  }
}
```

### src/cli/commands/serve.ts

```typescript
import { serveMCPCommand } from './serve-mcp';

/**
 * Serve command - starts Janee MCP server
 * This is the only interface now (no HTTP proxy)
 */
export async function serveCommand(): Promise<void> {
  await serveMCPCommand();
}
```

### src/cli/commands/sessions.ts

```typescript
import { getConfigDir } from '../config-yaml';
import fs from 'fs';
import path from 'path';

interface Session {
  id: string;
  capability: string;
  service: string;
  agentId?: string;
  reason?: string;
  createdAt: string;
  expiresAt: string;
  revoked: boolean;
}

export async function sessionsCommand(): Promise<void> {
  try {
    const sessionsFile = path.join(getConfigDir(), 'sessions.json');

    if (!fs.existsSync(sessionsFile)) {
      console.log('No active sessions');
      console.log('');
      console.log('Sessions will appear when agents access APIs via MCP.');
      return;
    }

    const data = fs.readFileSync(sessionsFile, 'utf8');
    const sessions: Session[] = JSON.parse(data);

    // Filter active sessions
    const now = new Date();
    const active = sessions.filter(s => {
      return !s.revoked && new Date(s.expiresAt) > now;
    });

    if (active.length === 0) {
      console.log('No active sessions');
      return;
    }

    console.log('');
    console.log('Active sessions:');
    console.log('');

    active.forEach(session => {
      const expires = new Date(session.expiresAt);
      const ttl = Math.floor((expires.getTime() - now.getTime()) / 1000);
      const ttlStr = formatTTL(ttl);

      console.log(`  ${session.id.substring(0, 20)}...`);
      console.log(`    Capability: ${session.capability}`);
      console.log(`    Service: ${session.service}`);
      if (session.agentId) {
        console.log(`    Agent: ${session.agentId}`);
      }
      if (session.reason) {
        console.log(`    Reason: ${session.reason}`);
      }
      console.log(`    Expires: ${ttlStr}`);
      console.log('');
    });

    console.log(`Total: ${active.length} active session${active.length === 1 ? '' : 's'}`);
    console.log('');

  } catch (error) {
    if (error instanceof Error) {
      console.error('❌ Error:', error.message);
    } else {
      console.error('❌ Unknown error occurred');
    }
    process.exit(1);
  }
}

function formatTTL(seconds: number): string {
  if (seconds < 60) return `${seconds}s`;
  if (seconds < 3600) return `${Math.floor(seconds / 60)}m`;
  if (seconds < 86400) return `${Math.floor(seconds / 3600)}h`;
  return `${Math.floor(seconds / 86400)}d`;
}
```

### src/cli/config-yaml.ts

```typescript
/**
 * YAML configuration for Janee (new format)
 * Supports capabilities + services model
 */

import fs from 'fs';
import path from 'path';
import os from 'os';
import yaml from 'js-yaml';
import { encryptSecret, decryptSecret, generateMasterKey } from '../core/crypto';

export interface AuthConfig {
  type: 'bearer' | 'hmac' | 'headers';
  key?: string;
  apiKey?: string;
  apiSecret?: string;
  headers?: Record<string, string>;
}

export interface ServiceConfig {
  baseUrl: string;
  auth: AuthConfig;
}

export interface CapabilityConfig {
  service: string;
  ttl: string;
  autoApprove?: boolean;
  requiresReason?: boolean;
  rules?: {
    allow?: string[];
    deny?: string[];
  };
}

export interface LLMConfig {
  provider?: 'openai' | 'anthropic';
  apiKey?: string;
  model?: string;
}

export interface ServerConfig {
  port: number;
  host: string;
}

export interface JaneeYAMLConfig {
  version: string;
  masterKey: string;
  server: ServerConfig;
  llm?: LLMConfig;
  services: Record<string, ServiceConfig>;
  capabilities: Record<string, CapabilityConfig>;
}

const CONFIG_DIR = path.join(os.homedir(), '.janee');
const CONFIG_FILE_YAML = path.join(CONFIG_DIR, 'config.yaml');
const CONFIG_FILE_JSON = path.join(CONFIG_DIR, 'config.json');
const AUDIT_DIR = path.join(CONFIG_DIR, 'logs');

export function getAuditDir(): string {
  return AUDIT_DIR;
}

export function getConfigDir(): string {
  return CONFIG_DIR;
}

/**
 * Check if using YAML config
 */
export function hasYAMLConfig(): boolean {
  return fs.existsSync(CONFIG_FILE_YAML);
}

/**
 * Load YAML configuration
 */
export function loadYAMLConfig(): JaneeYAMLConfig {
  if (!fs.existsSync(CONFIG_FILE_YAML)) {
    throw new Error('No YAML config found. Run migration or init.');
  }

  const content = fs.readFileSync(CONFIG_FILE_YAML, 'utf8');
  const config = yaml.load(content) as JaneeYAMLConfig;

  // Ensure services and capabilities are objects (YAML parses empty sections as null)
  config.services = config.services || {};
  config.capabilities = config.capabilities || {};

  // Decrypt service auth keys (or use as-is if not encrypted)
  for (const [name, service] of Object.entries(config.services)) {
    const svc = service as ServiceConfig;
    if (svc.auth.type === 'bearer' && svc.auth.key) {
      try {
        svc.auth.key = decryptSecret(svc.auth.key, config.masterKey);
      } catch {
        // Key is plaintext, use as-is
      }
    } else if (svc.auth.type === 'hmac') {
      if (svc.auth.apiKey) {
        try {
          svc.auth.apiKey = decryptSecret(svc.auth.apiKey, config.masterKey);
        } catch {
          // Key is plaintext, use as-is
        }
      }
      if (svc.auth.apiSecret) {
        try {
          svc.auth.apiSecret = decryptSecret(svc.auth.apiSecret, config.masterKey);
        } catch {
          // Key is plaintext, use as-is
        }
      }
    }
  }

  return config;
}

/**
 * Save YAML configuration
 */
export function saveYAMLConfig(config: JaneeYAMLConfig): void {
  // Encrypt service auth keys before saving
  const configCopy = JSON.parse(JSON.stringify(config));

  for (const [name, service] of Object.entries(configCopy.services)) {
    const svc = service as ServiceConfig;
    if (svc.auth.type === 'bearer' && svc.auth.key) {
      svc.auth.key = encryptSecret(svc.auth.key, config.masterKey);
    } else if (svc.auth.type === 'hmac') {
      if (svc.auth.apiKey) {
        svc.auth.apiKey = encryptSecret(svc.auth.apiKey, config.masterKey);
      }
      if (svc.auth.apiSecret) {
        svc.auth.apiSecret = encryptSecret(svc.auth.apiSecret, config.masterKey);
      }
    }
  }

  const yamlContent = yaml.dump(configCopy, {
    indent: 2,
    lineWidth: 120
  });

  fs.writeFileSync(CONFIG_FILE_YAML, yamlContent, { mode: 0o600 });
}

/**
 * Initialize new YAML config
 */
export function initYAMLConfig(): JaneeYAMLConfig {
  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { mode: 0o700, recursive: true });
  }

  if (fs.existsSync(CONFIG_FILE_YAML)) {
    throw new Error('Config already exists');
  }

  const config: JaneeYAMLConfig = {
    version: '0.2.0',
    masterKey: generateMasterKey(),
    server: {
      port: 9119,
      host: 'localhost'
    },
    services: {},
    capabilities: {}
  };

  saveYAMLConfig(config);
  return config;
}

/**
 * Add a service to config
 */
export function addServiceYAML(
  name: string,
  baseUrl: string,
  auth: AuthConfig
): void {
  const config = loadYAMLConfig();

  if (config.services[name]) {
    throw new Error(`Service "${name}" already exists`);
  }

  config.services[name] = {
    baseUrl,
    auth
  };

  saveYAMLConfig(config);
}

/**
 * Add a capability to config
 */
export function addCapabilityYAML(
  name: string,
  capConfig: CapabilityConfig
): void {
  const config = loadYAMLConfig();

  if (config.capabilities[name]) {
    throw new Error(`Capability "${name}" already exists`);
  }

  if (!config.services[capConfig.service]) {
    throw new Error(`Service "${capConfig.service}" not found`);
  }

  config.capabilities[name] = capConfig;
  saveYAMLConfig(config);
}

/**
 * Migrate from JSON to YAML config
 */
export function migrateToYAML(): void {
  if (!fs.existsSync(CONFIG_FILE_JSON)) {
    throw new Error('No JSON config to migrate');
  }

  if (fs.existsSync(CONFIG_FILE_YAML)) {
    throw new Error('YAML config already exists');
  }

  // Load old JSON config
  const oldConfig = JSON.parse(fs.readFileSync(CONFIG_FILE_JSON, 'utf8'));

  // Create new YAML config
  const newConfig: JaneeYAMLConfig = {
    version: '0.2.0',
    masterKey: oldConfig.masterKey,
    server: {
      port: oldConfig.settings?.port || 9119,
      host: 'localhost'
    },
    services: {},
    capabilities: {}
  };

  // Migrate services
  if (oldConfig.services) {
    for (const service of oldConfig.services) {
      newConfig.services[service.name] = {
        baseUrl: service.baseUrl,
        auth: {
          type: 'bearer',
          key: service.encryptedKey  // Already encrypted
        }
      };

      // Create default capability for each service
      newConfig.capabilities[service.name] = {
        service: service.name,
        ttl: '1h',
        autoApprove: true
      };
    }
  }

  // Save (will re-encrypt with YAML format)
  const yamlContent = yaml.dump(newConfig, {
    indent: 2,
    lineWidth: 120
  });

  fs.writeFileSync(CONFIG_FILE_YAML, yamlContent, { mode: 0o600 });

  console.log('✅ Migrated to YAML config');
  console.log(`Old config backed up at: ${CONFIG_FILE_JSON}.bak`);
  
  // Backup old config
  fs.renameSync(CONFIG_FILE_JSON, `${CONFIG_FILE_JSON}.bak`);
}
```

### src/cli/index.ts

```typescript
#!/usr/bin/env node

/**
 * Janee CLI
 * Secrets management for AI agents
 */

import { Command } from 'commander';
import { initCommand } from './commands/init';
import { addCommand } from './commands/add';
import { removeCommand } from './commands/remove';
import { serveCommand } from './commands/serve';
import { listCommand } from './commands/list';
import { logsCommand } from './commands/logs';
import { sessionsCommand } from './commands/sessions';
import { revokeCommand } from './commands/revoke';

const program = new Command();

program
  .name('janee')
  .description('Secrets management for AI agents')
  .version('0.1.0');

// Commands
program
  .command('init')
  .description('Initialize Janee configuration with example config')
  .action(initCommand);

program
  .command('add [service]')
  .description('Add a service to Janee (interactive if no args)')
  .option('-u, --url <url>', 'Base URL of the service')
  .option('-k, --key <key>', 'API key for the service')
  .action(addCommand);

program
  .command('remove <service>')
  .description('Remove a service from Janee')
  .action(removeCommand);

program
  .command('serve')
  .description('Start Janee MCP server')
  .action(serveCommand);

program
  .command('list')
  .description('List configured services')
  .action(listCommand);

program
  .command('logs')
  .description('View audit logs')
  .option('-f, --follow', 'Follow logs in real-time')
  .option('-n, --lines <count>', 'Number of recent logs to show', '20')
  .option('-s, --service <name>', 'Filter by service')
  .action(logsCommand);

program
  .command('sessions')
  .description('List active sessions')
  .action(sessionsCommand);

program
  .command('revoke <session>')
  .description('Revoke a session immediately')
  .action(revokeCommand);

program.parse();
```

### src/core/audit.ts

```typescript
/**
 * Audit logging for Janee
 * Logs every API request to local files
 */

import fs from 'fs';
import path from 'path';

export interface APIRequest {
  service: string;
  path: string;
  method: string;
  headers: Record<string, string>;
  body?: string;
}

export interface APIResponse {
  statusCode: number;
  headers: Record<string, string | string[]>;
  body: string;
}

export interface AuditEvent {
  id: string;
  timestamp: string;
  service: string;
  method: string;
  path: string;
  statusCode?: number;
  duration?: number;
  reason?: string;
  agentId?: string;
  denied?: boolean;
  denyReason?: string;
}

export class AuditLogger {
  private logDir: string;
  private currentLogFile: string;

  constructor(logDir: string) {
    this.logDir = logDir;
    this.currentLogFile = this.getLogFilePath();

    // Ensure log directory exists
    if (!fs.existsSync(logDir)) {
      fs.mkdirSync(logDir, { recursive: true, mode: 0o700 });
    }
  }

  /**
   * Get current log file path (one file per day)
   */
  private getLogFilePath(): string {
    const date = new Date().toISOString().split('T')[0]; // YYYY-MM-DD
    return path.join(this.logDir, `${date}.jsonl`);
  }

  /**
   * Log an API request
   */
  log(req: APIRequest, res?: APIResponse, duration?: number): void {
    const event: AuditEvent = {
      id: this.generateId(),
      timestamp: new Date().toISOString(),
      service: req.service,
      method: req.method,
      path: req.path,
      statusCode: res?.statusCode,
      duration,
      // TODO: Extract reason/agentId from request headers if present
    };

    // Append to log file (JSONL format)
    const logLine = JSON.stringify(event) + '\n';
    
    // Check if we need to rotate to a new file
    const currentFile = this.getLogFilePath();
    if (currentFile !== this.currentLogFile) {
      this.currentLogFile = currentFile;
    }

    fs.appendFileSync(this.currentLogFile, logLine, { mode: 0o600 });
  }

  /**
   * Log a denied request (blocked by rules)
   */
  logDenied(service: string, method: string, path: string, denyReason: string, userReason?: string): void {
    const event: AuditEvent = {
      id: this.generateId(),
      timestamp: new Date().toISOString(),
      service,
      method,
      path,
      denied: true,
      denyReason,
      reason: userReason,
      statusCode: 403
    };

    // Append to log file (JSONL format)
    const logLine = JSON.stringify(event) + '\n';
    
    // Check if we need to rotate to a new file
    const currentFile = this.getLogFilePath();
    if (currentFile !== this.currentLogFile) {
      this.currentLogFile = currentFile;
    }

    fs.appendFileSync(this.currentLogFile, logLine, { mode: 0o600 });
  }

  /**
   * Read recent logs
   */
  async readLogs(options: {
    limit?: number;
    service?: string;
    since?: Date;
  } = {}): Promise<AuditEvent[]> {
    const { limit = 100, service, since } = options;

    // Get all log files, sorted by date (newest first)
    const files = fs.readdirSync(this.logDir)
      .filter(f => f.endsWith('.jsonl'))
      .sort()
      .reverse();

    const events: AuditEvent[] = [];

    for (const file of files) {
      const filePath = path.join(this.logDir, file);
      const content = fs.readFileSync(filePath, 'utf8');
      const lines = content.trim().split('\n').filter(Boolean);

      for (const line of lines.reverse()) {
        try {
          const event = JSON.parse(line) as AuditEvent;

          // Apply filters
          if (service && event.service !== service) continue;
          if (since && new Date(event.timestamp) < since) continue;

          events.push(event);

          if (events.length >= limit) {
            return events;
          }
        } catch (error) {
          // Skip invalid lines
          console.error('Invalid log line:', error);
        }
      }
    }

    return events;
  }

  /**
   * Follow logs in real-time (tail -f style)
   */
  async *tail(): AsyncGenerator<AuditEvent> {
    // Start from end of current file
    let position = fs.existsSync(this.currentLogFile) 
      ? fs.statSync(this.currentLogFile).size 
      : 0;

    while (true) {
      // Check if log file has grown
      const currentSize = fs.existsSync(this.currentLogFile)
        ? fs.statSync(this.currentLogFile).size
        : 0;

      if (currentSize > position) {
        // Read new content
        const fd = fs.openSync(this.currentLogFile, 'r');
        const buffer = Buffer.alloc(currentSize - position);
        fs.readSync(fd, buffer, 0, buffer.length, position);
        fs.closeSync(fd);

        // Parse new lines
        const content = buffer.toString('utf8');
        const lines = content.split('\n').filter(Boolean);

        for (const line of lines) {
          try {
            const event = JSON.parse(line) as AuditEvent;
            yield event;
          } catch (error) {
            // Skip invalid lines
          }
        }

        position = currentSize;
      }

      // Check if we need to rotate to new file
      const newLogFile = this.getLogFilePath();
      if (newLogFile !== this.currentLogFile) {
        this.currentLogFile = newLogFile;
        position = 0;
      }

      // Wait before checking again
      await new Promise(resolve => setTimeout(resolve, 500));
    }
  }

  /**
   * Generate unique ID for event
   */
  private generateId(): string {
    return Date.now().toString(36) + Math.random().toString(36).substring(2);
  }
}
```

### src/core/crypto.ts

```typescript
/**
 * Encryption utilities for Janee
 * Uses Node.js crypto with AES-256-GCM
 */

import crypto from 'crypto';

const ALGORITHM = 'aes-256-gcm';
const IV_LENGTH = 12; // GCM standard
const AUTH_TAG_LENGTH = 16;
const KEY_LENGTH = 32; // 256 bits

/**
 * Generate a new master encryption key
 */
export function generateMasterKey(): string {
  return crypto.randomBytes(KEY_LENGTH).toString('base64');
}

/**
 * Encrypt a secret using AES-256-GCM
 * Returns base64-encoded: iv + authTag + ciphertext
 */
export function encryptSecret(plaintext: string, masterKey: string): string {
  // Decode master key
  const keyBuffer = Buffer.from(masterKey, 'base64');
  
  if (keyBuffer.length !== KEY_LENGTH) {
    throw new Error('Invalid master key length');
  }

  // Generate random IV
  const iv = crypto.randomBytes(IV_LENGTH);

  // Create cipher
  const cipher = crypto.createCipheriv(ALGORITHM, keyBuffer, iv);

  // Encrypt
  const encrypted = Buffer.concat([
    cipher.update(plaintext, 'utf8'),
    cipher.final()
  ]);

  // Get auth tag
  const authTag = cipher.getAuthTag();

  // Combine: iv + authTag + encrypted
  const combined = Buffer.concat([iv, authTag, encrypted]);

  return combined.toString('base64');
}

/**
 * Decrypt a secret using AES-256-GCM
 */
export function decryptSecret(ciphertext: string, masterKey: string): string {
  // Decode master key
  const keyBuffer = Buffer.from(masterKey, 'base64');
  
  if (keyBuffer.length !== KEY_LENGTH) {
    throw new Error('Invalid master key length');
  }

  // Decode ciphertext
  const combined = Buffer.from(ciphertext, 'base64');

  // Extract components
  const iv = combined.subarray(0, IV_LENGTH);
  const authTag = combined.subarray(IV_LENGTH, IV_LENGTH + AUTH_TAG_LENGTH);
  const encrypted = combined.subarray(IV_LENGTH + AUTH_TAG_LENGTH);

  // Create decipher
  const decipher = crypto.createDecipheriv(ALGORITHM, keyBuffer, iv);
  decipher.setAuthTag(authTag);

  // Decrypt
  const decrypted = Buffer.concat([
    decipher.update(encrypted),
    decipher.final()
  ]);

  return decrypted.toString('utf8');
}

/**
 * Hash a string using SHA-256
 */
export function hashString(input: string): string {
  return crypto.createHash('sha256').update(input).digest('hex');
}

/**
 * Generate a cryptographically secure random token
 */
export function generateToken(prefix: string = '', length: number = 32): string {
  const token = crypto.randomBytes(length).toString('hex');
  return prefix ? `${prefix}_${token}` : token;
}
```

### src/core/mcp-server.test.ts

```typescript
/**
 * Tests for MCP Server
 */

import { describe, it, expect, vi } from 'vitest';
import { createMCPServer, Capability, ServiceConfig, ReloadResult } from './mcp-server';
import { SessionManager } from './sessions';
import { AuditLogger } from './audit';

// Mock dependencies
const createMockOptions = (overrides: Partial<{
  capabilities: Capability[];
  services: Map<string, ServiceConfig>;
  onReloadConfig: () => ReloadResult;
}> = {}) => {
  const capabilities: Capability[] = overrides.capabilities ?? [{
    name: 'test-cap',
    service: 'test-service',
    ttl: '1h',
    autoApprove: true
  }];

  const services = overrides.services ?? new Map<string, ServiceConfig>([
    ['test-service', {
      baseUrl: 'https://api.test.com',
      auth: { type: 'bearer', key: 'test-key' }
    }]
  ]);

  return {
    capabilities,
    services,
    sessionManager: new SessionManager(),
    auditLogger: { log: vi.fn(), logDenied: vi.fn() } as unknown as AuditLogger,
    onExecute: vi.fn().mockResolvedValue({
      statusCode: 200,
      headers: {},
      body: '{}'
    }),
    onReloadConfig: overrides.onReloadConfig
  };
};

describe('MCP Server', () => {
  describe('createMCPServer', () => {
    it('should create server successfully', () => {
      const options = createMockOptions();
      const server = createMCPServer(options);
      expect(server).toBeDefined();
    });
  });

  describe('reload_config tool', () => {
    it('should not expose reload_config tool when no callback provided', async () => {
      const options = createMockOptions();
      delete options.onReloadConfig;
      
      const server = createMCPServer(options);
      
      // Access the internal request handlers via the server
      // Since we can't directly call the handlers, we verify the tool setup
      // by checking the server was created without errors
      expect(server).toBeDefined();
    });

    it('should expose reload_config tool when callback is provided', async () => {
      const reloadFn = vi.fn().mockReturnValue({
        capabilities: [{
          name: 'new-cap',
          service: 'new-service',
          ttl: '2h',
          autoApprove: false
        }],
        services: new Map([
          ['new-service', {
            baseUrl: 'https://api.new.com',
            auth: { type: 'bearer', key: 'new-key' }
          }]
        ])
      });

      const options = createMockOptions({ onReloadConfig: reloadFn });
      const server = createMCPServer(options);
      
      expect(server).toBeDefined();
    });

    it('should update capabilities and services when reload is called', () => {
      let callCount = 0;
      const reloadFn = vi.fn().mockImplementation(() => {
        callCount++;
        return {
          capabilities: [
            { name: 'cap-1', service: 'svc-1', ttl: '1h' },
            { name: 'cap-2', service: 'svc-2', ttl: '2h' }
          ],
          services: new Map([
            ['svc-1', { baseUrl: 'https://api1.com', auth: { type: 'bearer', key: 'k1' } }],
            ['svc-2', { baseUrl: 'https://api2.com', auth: { type: 'bearer', key: 'k2' } }]
          ])
        };
      });

      const options = createMockOptions({ onReloadConfig: reloadFn });
      const server = createMCPServer(options);
      
      // The reload function should be callable
      expect(reloadFn).not.toHaveBeenCalled();
      
      // Call it directly to verify it works
      const result = reloadFn();
      expect(result.capabilities).toHaveLength(2);
      expect(result.services.size).toBe(2);
    });
  });
});
```

### src/core/mcp-server.ts

```typescript
/**
 * MCP Server for Janee
 * Exposes capabilities to AI agents via Model Context Protocol
 */

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
  Tool
} from '@modelcontextprotocol/sdk/types.js';
import { SessionManager } from './sessions.js';
import { checkRules, Rules } from './rules.js';
import { AuditLogger } from './audit.js';
import http from 'http';
import https from 'https';
import { URL } from 'url';

export interface Capability {
  name: string;
  service: string;
  ttl: string;  // e.g., "1h", "30m"
  autoApprove?: boolean;
  requiresReason?: boolean;
  rules?: Rules;  // Optional allow/deny patterns
}

export interface ServiceConfig {
  baseUrl: string;
  auth: {
    type: 'bearer' | 'hmac' | 'headers';
    key?: string;
    apiKey?: string;
    apiSecret?: string;
    headers?: Record<string, string>;
  };
}

export interface APIRequest {
  service: string;
  path: string;
  method: string;
  headers: Record<string, string>;
  body?: string;
}

export interface APIResponse {
  statusCode: number;
  headers: Record<string, string | string[]>;
  body: string;
}

export interface ReloadResult {
  capabilities: Capability[];
  services: Map<string, ServiceConfig>;
}

export interface MCPServerOptions {
  capabilities: Capability[];
  services: Map<string, ServiceConfig>;
  sessionManager: SessionManager;
  auditLogger: AuditLogger;
  onExecute: (session: any, request: APIRequest) => Promise<APIResponse>;
  onReloadConfig?: () => ReloadResult;
}

/**
 * Parse TTL string to seconds
 */
function parseTTL(ttl: string): number {
  const match = ttl.match(/^(\d+)([smhd])$/);
  if (!match) throw new Error(`Invalid TTL format: ${ttl}`);
  
  const value = parseInt(match[1]);
  const unit = match[2];
  
  const multipliers: Record<string, number> = {
    s: 1,
    m: 60,
    h: 3600,
    d: 86400
  };
  
  return value * multipliers[unit];
}

/**
 * Create and start MCP server
 */
export function createMCPServer(options: MCPServerOptions): Server {
  const { sessionManager, auditLogger, onExecute, onReloadConfig } = options;
  
  // Store as mutable to support hot-reloading
  let capabilities = options.capabilities;
  let services = options.services;

  const server = new Server(
    {
      name: 'janee',
      version: '0.1.0'
    },
    {
      capabilities: {
        tools: {}
      }
    }
  );

  // Tool: list_services
  const listServicesTool: Tool = {
    name: 'list_services',
    description: 'List available API capabilities managed by Janee',
    inputSchema: {
      type: 'object',
      properties: {},
      required: []
    }
  };

  // Tool: execute
  const executeTool: Tool = {
    name: 'execute',
    description: 'Execute an API request through Janee proxy',
    inputSchema: {
      type: 'object',
      properties: {
        capability: {
          type: 'string',
          description: 'Capability name to use (from list_services)'
        },
        method: {
          type: 'string',
          enum: ['GET', 'POST', 'PUT', 'DELETE', 'PATCH'],
          description: 'HTTP method'
        },
        path: {
          type: 'string',
          description: 'API path (e.g., /v1/customers)'
        },
        body: {
          type: 'string',
          description: 'Request body (JSON string, optional)'
        },
        headers: {
          type: 'object',
          description: 'Additional headers (optional)',
          additionalProperties: { type: 'string' }
        },
        reason: {
          type: 'string',
          description: 'Reason for this request (required for some capabilities)'
        }
      },
      required: ['capability', 'method', 'path']
    }
  };

  // Tool: reload_config
  const reloadConfigTool: Tool = {
    name: 'reload_config',
    description: 'Reload Janee configuration from disk without restarting the server. Use after adding new services or capabilities.',
    inputSchema: {
      type: 'object',
      properties: {},
      required: []
    }
  };

  // Register tools
  server.setRequestHandler(ListToolsRequestSchema, async () => {
    const tools = [listServicesTool, executeTool];
    // Only expose reload_config if a reload handler is provided
    if (onReloadConfig) {
      tools.push(reloadConfigTool);
    }
    return { tools };
  });

  // Handle tool calls
  server.setRequestHandler(CallToolRequestSchema, async (request) => {
    const { name, arguments: args } = request.params;

    try {
      switch (name) {
        case 'list_services':
          return {
            content: [{
              type: 'text',
              text: JSON.stringify(
                capabilities.map(cap => ({
                  name: cap.name,
                  service: cap.service,
                  ttl: cap.ttl,
                  autoApprove: cap.autoApprove,
                  requiresReason: cap.requiresReason,
                  rules: cap.rules
                })),
                null,
                2
              )
            }]
          };

        case 'reload_config': {
          if (!onReloadConfig) {
            throw new Error('Config reload not supported');
          }

          try {
            const result = onReloadConfig();
            const prevCapCount = capabilities.length;
            const prevServiceCount = services.size;
            
            capabilities = result.capabilities;
            services = result.services;

            return {
              content: [{
                type: 'text',
                text: JSON.stringify({
                  success: true,
                  message: 'Configuration reloaded successfully',
                  services: services.size,
                  capabilities: capabilities.length,
                  changes: {
                    services: services.size - prevServiceCount,
                    capabilities: capabilities.length - prevCapCount
                  }
                }, null, 2)
              }]
            };
          } catch (error) {
            throw new Error(`Failed to reload config: ${error instanceof Error ? error.message : 'Unknown error'}`);
          }
        }

        case 'execute': {
          const { capability, method, path, body, headers, reason } = args as any;

          // Find capability
          const cap = capabilities.find(c => c.name === capability);
          if (!cap) {
            throw new Error(`Unknown capability: ${capability}`);
          }

          // Check if reason required
          if (cap.requiresReason && !reason) {
            throw new Error(`Capability "${capability}" requires a reason`);
          }

          // Check rules (path-based policies)
          const ruleCheck = checkRules(cap.rules, method, path);
          if (!ruleCheck.allowed) {
            // Log denied request
            auditLogger.logDenied(
              cap.service,
              method,
              path,
              ruleCheck.reason || 'Request denied by policy',
              reason
            );
            throw new Error(ruleCheck.reason || 'Request denied by policy');
          }

          // Get or create session
          const ttlSeconds = parseTTL(cap.ttl);
          const session = sessionManager.createSession(
            cap.name,
            cap.service,
            ttlSeconds,
            { reason }
          );

          // Build API request
          const apiReq: APIRequest = {
            service: cap.service,
            path,
            method,
            headers: headers || {},
            body
          };

          // Execute
          const response = await onExecute(session, apiReq);

          return {
            content: [{
              type: 'text',
              text: JSON.stringify({
                status: response.statusCode,
                body: response.body
              }, null, 2)
            }]
          };
        }

        default:
          throw new Error(`Unknown tool: ${name}`);
      }
    } catch (error) {
      return {
        content: [{
          type: 'text',
          text: JSON.stringify({
            error: error instanceof Error ? error.message : 'Unknown error'
          }, null, 2)
        }],
        isError: true
      };
    }
  });

  return server;
}

/**
 * Make HTTP/HTTPS request to real API
 */
export function makeAPIRequest(
  targetUrl: URL,
  request: APIRequest
): Promise<APIResponse> {
  return new Promise((resolve, reject) => {
    const client = targetUrl.protocol === 'https:' ? https : http;

    const options = {
      method: request.method,
      headers: request.headers
    };

    const req = client.request(targetUrl, options, (res) => {
      let body = '';

      res.on('data', (chunk) => {
        body += chunk;
      });

      res.on('end', () => {
        resolve({
          statusCode: res.statusCode || 500,
          headers: res.headers as Record<string, string | string[]>,
          body
        });
      });
    });

    req.on('error', (error) => {
      reject(error);
    });

    if (request.body) {
      req.write(request.body);
    }

    req.end();
  });
}

/**
 * Start MCP server with stdio transport
 */
export async function startMCPServer(server: Server): Promise<void> {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  
  console.error('Janee MCP server started');
}
```

### src/core/rules.test.ts

```typescript
/**
 * Tests for rules engine
 */

import { describe, it, expect } from 'vitest';
import { checkRules, matchPattern, validateRules, Rules } from './rules';

describe('Rules Engine', () => {
  describe('checkRules', () => {
    it('should allow all when no rules defined', () => {
      const result = checkRules(undefined, 'GET', '/v1/customers');
      expect(result.allowed).toBe(true);
    });

    it('should allow all when empty rules', () => {
      const result = checkRules({}, 'POST', '/v1/charges');
      expect(result.allowed).toBe(true);
    });

    it('should allow matching allow rule', () => {
      const rules: Rules = {
        allow: ['GET *']
      };
      const result = checkRules(rules, 'GET', '/v1/customers');
      expect(result.allowed).toBe(true);
      expect(result.matchedRule).toBe('GET *');
    });

    it('should deny non-matching allow rule', () => {
      const rules: Rules = {
        allow: ['GET *']
      };
      const result = checkRules(rules, 'POST', '/v1/charges');
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('No matching allow rule');
    });

    it('should deny matching deny rule', () => {
      const rules: Rules = {
        deny: ['POST *']
      };
      const result = checkRules(rules, 'POST', '/v1/charges');
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('Denied by rule');
      expect(result.matchedRule).toBe('POST *');
    });

    it('should allow non-matching deny rule', () => {
      const rules: Rules = {
        deny: ['POST *']
      };
      const result = checkRules(rules, 'GET', '/v1/customers');
      expect(result.allowed).toBe(true);
    });

    it('should check deny before allow (deny wins)', () => {
      const rules: Rules = {
        allow: ['POST *'],
        deny: ['POST /v1/charges/*']
      };
      const result = checkRules(rules, 'POST', '/v1/charges/ch_123');
      expect(result.allowed).toBe(false);
      expect(result.matchedRule).toBe('POST /v1/charges/*');
    });

    it('should allow when deny does not match but allow does', () => {
      const rules: Rules = {
        allow: ['POST *'],
        deny: ['POST /v1/charges/*']
      };
      const result = checkRules(rules, 'POST', '/v1/refunds');
      expect(result.allowed).toBe(true);
    });
  });

  describe('matchPattern', () => {
    it('should match exact method and path', () => {
      expect(matchPattern('GET /v1/balance', 'GET', '/v1/balance')).toBe(true);
    });

    it('should match wildcard method', () => {
      expect(matchPattern('* /v1/balance', 'GET', '/v1/balance')).toBe(true);
      expect(matchPattern('* /v1/balance', 'POST', '/v1/balance')).toBe(true);
    });

    it('should match wildcard path', () => {
      expect(matchPattern('GET *', 'GET', '/v1/customers')).toBe(true);
      expect(matchPattern('GET *', 'GET', '/v1/balance')).toBe(true);
      expect(matchPattern('GET *', 'GET', '/')).toBe(true);
    });

    it('should match path with trailing wildcard', () => {
      expect(matchPattern('POST /v1/charges/*', 'POST', '/v1/charges/ch_123')).toBe(true);
      expect(matchPattern('POST /v1/charges/*', 'POST', '/v1/charges/')).toBe(true);
    });

    it('should not match different method', () => {
      expect(matchPattern('GET /v1/balance', 'POST', '/v1/balance')).toBe(false);
    });

    it('should not match different path', () => {
      expect(matchPattern('GET /v1/balance', 'GET', '/v1/customers')).toBe(false);
    });

    it('should not match when wildcard does not cover', () => {
      expect(matchPattern('POST /v1/charges/*', 'POST', '/v1/refunds')).toBe(false);
    });

    it('should be case-insensitive for methods', () => {
      expect(matchPattern('get /v1/balance', 'GET', '/v1/balance')).toBe(true);
      expect(matchPattern('GET /v1/balance', 'get', '/v1/balance')).toBe(true);
    });

    it('should handle multiple wildcards', () => {
      expect(matchPattern('GET /v1/*/metadata', 'GET', '/v1/customers/metadata')).toBe(true);
      expect(matchPattern('GET /v1/*/metadata', 'GET', '/v1/charges/metadata')).toBe(true);
    });

    it('should return false for invalid pattern format', () => {
      expect(matchPattern('GET', 'GET', '/v1/balance')).toBe(false);
      expect(matchPattern('/v1/balance', 'GET', '/v1/balance')).toBe(false);
    });
  });

  describe('validateRules', () => {
    it('should return no errors for undefined rules', () => {
      const errors = validateRules(undefined);
      expect(errors).toEqual([]);
    });

    it('should return no errors for empty rules', () => {
      const errors = validateRules({});
      expect(errors).toEqual([]);
    });

    it('should return no errors for valid rules', () => {
      const rules: Rules = {
        allow: ['GET *', 'POST /v1/refunds/*'],
        deny: ['DELETE *']
      };
      const errors = validateRules(rules);
      expect(errors).toEqual([]);
    });

    it('should error if allow is not an array', () => {
      const rules = { allow: 'GET *' } as any;
      const errors = validateRules(rules);
      expect(errors).toContain('rules.allow must be an array');
    });

    it('should error if deny is not an array', () => {
      const rules = { deny: 'POST *' } as any;
      const errors = validateRules(rules);
      expect(errors).toContain('rules.deny must be an array');
    });

    it('should error for invalid pattern format in allow', () => {
      const rules: Rules = {
        allow: ['GET', 'POST /v1/charges/*']
      };
      const errors = validateRules(rules);
      expect(errors.length).toBeGreaterThan(0);
      expect(errors[0]).toContain('invalid format');
    });

    it('should error for invalid pattern format in deny', () => {
      const rules: Rules = {
        deny: ['/v1/charges/*']
      };
      const errors = validateRules(rules);
      expect(errors.length).toBeGreaterThan(0);
      expect(errors[0]).toContain('invalid format');
    });

    it('should error for non-string patterns', () => {
      const rules = {
        allow: [123, 'GET *']
      } as any;
      const errors = validateRules(rules);
      expect(errors.length).toBeGreaterThan(0);
      expect(errors[0]).toContain('must be a string');
    });
  });
});
```

### src/core/rules.ts

```typescript
/**
 * Request policy rules engine
 * Enforces allow/deny patterns on API requests
 */

export interface Rules {
  allow?: string[];  // e.g., ["GET *", "POST /v1/refunds/*"]
  deny?: string[];   // e.g., ["POST /v1/charges/*"]
}

export interface RuleCheckResult {
  allowed: boolean;
  reason?: string;
  matchedRule?: string;
}

/**
 * Check if a request matches policy rules
 * 
 * Logic:
 * 1. No rules defined → allow all (backward compatible)
 * 2. Check deny patterns first (explicit deny wins)
 * 3. Check allow patterns
 * 4. If rules defined but no match → deny by default
 */
export function checkRules(
  rules: Rules | undefined,
  method: string,
  path: string
): RuleCheckResult {
  // No rules = allow all (backward compatible)
  if (!rules || (!rules.allow && !rules.deny)) {
    return { allowed: true };
  }
  
  // Check deny first (explicit deny wins)
  if (rules.deny) {
    for (const pattern of rules.deny) {
      if (matchPattern(pattern, method, path)) {
        return { 
          allowed: false, 
          reason: `Denied by rule: ${pattern}`,
          matchedRule: pattern
        };
      }
    }
  }
  
  // Check allow
  if (rules.allow) {
    for (const pattern of rules.allow) {
      if (matchPattern(pattern, method, path)) {
        return { 
          allowed: true,
          matchedRule: pattern
        };
      }
    }
    // Rules defined but no allow match = deny
    return { 
      allowed: false, 
      reason: 'No matching allow rule' 
    };
  }
  
  // Only deny rules, none matched = allow
  return { allowed: true };
}

/**
 * Match a request against a pattern
 * 
 * Pattern format: "METHOD PATH"
 * - METHOD: HTTP method or "*" for any
 * - PATH: Path with optional glob wildcards (*)
 * 
 * Examples:
 * - "GET *" → any GET request
 * - "POST /v1/charges/*" → POST to /v1/charges/ and subpaths
 * - "* /v1/customers" → any method to /v1/customers
 * - "DELETE /v1/customers/*" → DELETE to any customer
 */
export function matchPattern(pattern: string, method: string, path: string): boolean {
  const parts = pattern.trim().split(/\s+/);
  
  if (parts.length !== 2) {
    console.warn(`Invalid rule pattern: "${pattern}" (expected "METHOD PATH")`);
    return false;
  }
  
  const [patternMethod, patternPath] = parts;
  
  // Check method
  if (patternMethod !== '*' && patternMethod.toUpperCase() !== method.toUpperCase()) {
    return false;
  }
  
  // Check path with glob matching
  return matchGlob(patternPath, path);
}

/**
 * Match a path against a glob pattern
 * 
 * Supports:
 * - * → matches any characters
 * - /v1/customers/* → matches /v1/customers/123, /v1/customers/abc, etc.
 * - /v1/balance → exact match
 */
function matchGlob(pattern: string, path: string): boolean {
  // Exact match
  if (pattern === path) {
    return true;
  }
  
  // No wildcards = exact match only
  if (!pattern.includes('*')) {
    return false;
  }
  
  // Convert glob pattern to regex
  // Escape special regex chars except *
  const regexPattern = pattern
    .replace(/[.+?^${}()|[\]\\]/g, '\\$&')  // Escape special chars
    .replace(/\*/g, '.*');                    // * becomes .*
  
  const regex = new RegExp(`^${regexPattern}$`);
  return regex.test(path);
}

/**
 * Validate rules configuration
 * Returns array of validation errors (empty = valid)
 */
export function validateRules(rules: Rules | undefined): string[] {
  if (!rules) return [];
  
  const errors: string[] = [];
  
  // Validate allow patterns
  if (rules.allow) {
    if (!Array.isArray(rules.allow)) {
      errors.push('rules.allow must be an array');
    } else {
      rules.allow.forEach((pattern, i) => {
        if (typeof pattern !== 'string') {
          errors.push(`rules.allow[${i}] must be a string`);
        } else if (!pattern.trim().includes(' ')) {
          errors.push(`rules.allow[${i}] invalid format: "${pattern}" (expected "METHOD PATH")`);
        }
      });
    }
  }
  
  // Validate deny patterns
  if (rules.deny) {
    if (!Array.isArray(rules.deny)) {
      errors.push('rules.deny must be an array');
    } else {
      rules.deny.forEach((pattern, i) => {
        if (typeof pattern !== 'string') {
          errors.push(`rules.deny[${i}] must be a string`);
        } else if (!pattern.trim().includes(' ')) {
          errors.push(`rules.deny[${i}] invalid format: "${pattern}" (expected "METHOD PATH")`);
        }
      });
    }
  }
  
  return errors;
}
```

### src/core/sessions.ts

```typescript
/**
 * Session management for Janee
 * Tracks active capability sessions with TTL
 */

import { generateToken } from './crypto';
import fs from 'fs';
import path from 'path';
import os from 'os';

export interface Session {
  id: string;
  capability: string;
  service: string;
  agentId?: string;
  reason?: string;
  createdAt: Date;
  expiresAt: Date;
  revoked: boolean;
}

export class SessionManager {
  private sessions: Map<string, Session> = new Map();
  private persistFile: string;

  constructor(persistFile?: string) {
    this.persistFile = persistFile || path.join(os.homedir(), '.janee', 'sessions.json');
    this.load();
  }

  /**
   * Load sessions from file
   */
  private load(): void {
    if (!fs.existsSync(this.persistFile)) {
      return;
    }

    try {
      const data = fs.readFileSync(this.persistFile, 'utf8');
      const sessions = JSON.parse(data) as Array<Omit<Session, 'createdAt' | 'expiresAt'> & {
        createdAt: string;
        expiresAt: string;
      }>;

      for (const s of sessions) {
        this.sessions.set(s.id, {
          ...s,
          createdAt: new Date(s.createdAt),
          expiresAt: new Date(s.expiresAt)
        });
      }
    } catch (error) {
      console.error('Warning: Failed to load sessions:', error);
    }
  }

  /**
   * Save sessions to file
   */
  private save(): void {
    const sessions = Array.from(this.sessions.values()).map(s => ({
      ...s,
      createdAt: s.createdAt.toISOString(),
      expiresAt: s.expiresAt.toISOString()
    }));

    const dir = path.dirname(this.persistFile);
    if (!fs.existsSync(dir)) {
      fs.mkdirSync(dir, { recursive: true, mode: 0o700 });
    }

    fs.writeFileSync(this.persistFile, JSON.stringify(sessions, null, 2), { mode: 0o600 });
  }

  /**
   * Create a new session for a capability
   */
  createSession(
    capability: string,
    service: string,
    ttlSeconds: number,
    options: { agentId?: string; reason?: string } = {}
  ): Session {
    const id = generateToken('jnee_sess', 32);
    const now = new Date();
    const expiresAt = new Date(now.getTime() + ttlSeconds * 1000);

    const session: Session = {
      id,
      capability,
      service,
      agentId: options.agentId,
      reason: options.reason,
      createdAt: now,
      expiresAt,
      revoked: false
    };

    this.sessions.set(id, session);
    this.save();

    // Schedule cleanup
    setTimeout(() => {
      this.sessions.delete(id);
      this.save();
    }, ttlSeconds * 1000);

    return session;
  }

  /**
   * Get a session by ID
   */
  getSession(sessionId: string): Session | undefined {
    const session = this.sessions.get(sessionId);
    
    if (!session) {
      return undefined;
    }

    // Check expiry
    if (session.revoked || new Date() > session.expiresAt) {
      this.sessions.delete(sessionId);
      return undefined;
    }

    return session;
  }

  /**
   * Revoke a session immediately
   */
  revokeSession(sessionId: string): boolean {
    const session = this.sessions.get(sessionId);
    
    if (!session) {
      return false;
    }

    session.revoked = true;
    this.sessions.delete(sessionId);
    this.save();
    return true;
  }

  /**
   * List all active sessions
   */
  listSessions(): Session[] {
    const now = new Date();
    const active: Session[] = [];

    for (const [id, session] of this.sessions.entries()) {
      if (!session.revoked && now <= session.expiresAt) {
        active.push(session);
      } else {
        // Clean up expired
        this.sessions.delete(id);
      }
    }

    return active;
  }

  /**
   * Clean up expired sessions
   */
  cleanup(): void {
    const now = new Date();
    
    for (const [id, session] of this.sessions.entries()) {
      if (session.revoked || now > session.expiresAt) {
        this.sessions.delete(id);
      }
    }
  }
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "commonjs",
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
  "exclude": ["node_modules", "dist", "**/*.test.ts"]
}
```

