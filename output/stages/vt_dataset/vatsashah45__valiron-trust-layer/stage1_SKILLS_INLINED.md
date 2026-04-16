---
name: valiron-payment-interceptor
description: Intercept and authorize outgoing machine-to-machine payments (x402 or similar) using @valiron/sdk trust decisions on the counterparty agent before payment execution. Use when implementing payment middleware, wallet spend guards, policy engines, trust-based allow/deny/throttle decisions, fail-open/fail-closed behavior, and auditable transaction risk controls.
---

# Valiron Payment Interceptor

Add a trust gate in front of outgoing agent payments.

## Workflow

1. Extract counterparty identity from the payment request.
   - Prefer `counterpartyAgentId`.
   - Support wallet fallback with `getWalletProfile(wallet)`.
2. Evaluate trust with Valiron.
   - Fast path: `checkAgent(agentId)`.
   - Full path: `getAgentProfile(agentId)` when you need reasons/signals, pricing, or audit details.
3. Apply deterministic decision policy from `references/decision-policy.md`.
4. Enforce spend controls from `references/spend-controls.md`.
5. If allowed, continue to payment initiation (x402 challenge creation or equivalent flow).
6. If blocked/restricted, return explicit denial/degrade reason.
7. Log outcome using `references/audit-events.md`.

## Decision model

Map route decisions to payment actions:

- `prod`: allow payment under normal limits.
- `prod_throttled`: allow with reduced caps/rate limits.
- `sandbox`: allow only test/sandbox payment rail (or deny prod transfer).
- `sandbox_only`: deny outgoing payment.

Never authorize payment using free-form model output alone.

## x402-specific sequencing

For x402-protected purchases or settlement-like flows:

1. Trust-check counterparty identity.
2. Evaluate route + spend policy.
3. If denied, abort before creating payment commitment.
4. If allowed, generate/send x402 payment payload.
5. Record authorization decision + amount + result.

## Outage and fallback

Use endpoint-class fallback from `references/fallback-modes.md`:

- High-risk payment actions: `fail-closed`.
- Low-risk/test actions: optional `fail-open-guarded` with strict caps.

Keep fallback mode explicit and versioned.

## Use bundled resources

- Decision matrix: `references/decision-policy.md`
- Spend/risk controls: `references/spend-controls.md`
- Fallback guidance: `references/fallback-modes.md`
- Audit schema: `references/audit-events.md`
- Error handling: `references/error-handling.md`
- Interceptor template: `assets/payment-interceptor.ts`
- Policy validator: `scripts/validate-payment-policy.mjs`

## [Additional Markdown]

### references/audit-events.md

# Audit Event Schema

Log one event per authorization attempt.

## Required fields

- `timestamp`
- `requestId`
- `paymentId`
- `counterparty.agentId` or wallet source
- `amount` + `currency`
- `rail`
- `valiron.route`
- `valiron.reasons[]` (sanitized)
- `policyVersion`
- `authorization.outcome` (`allow` | `allow_with_limits` | `restricted` | `deny`)
- `fallback.used`
- `fallback.mode`
- `error.code` (if any)

## Redaction

- Never log secrets/private keys/tokens.
- Hash sensitive IDs when feasible.
- Cap free-form fields.

### references/decision-policy.md

# Decision Policy (Valiron Route -> Payment Action)

## Baseline mapping

- `prod`
  - authorization: allow
  - rail: production
  - limits: standard

- `prod_throttled`
  - authorization: allow_with_limits
  - rail: production
  - limits: strict caps + reduced burst

- `sandbox`
  - authorization: restricted
  - rail: sandbox/test only
  - limits: minimal

- `sandbox_only`
  - authorization: deny
  - rail: none
  - limits: zero

## Required policy fields

- `route`
- `authorization`
- `allowedRails`
- `maxAmountPerPayment`
- `maxAmountPerHour`
- `maxAmountPerDay`
- `requireHumanApprovalOver`
- `fallbackMode`

## Guardrails

- Never allow `sandbox_only` on production rail.
- Use exact rails allowlist; avoid wildcard rules.
- Keep policy versioned and reviewable.

### references/error-handling.md

# Error Handling

## Classes

- `NETWORK_ERROR`: transient network path issue
- `TIMEOUT_ERROR`: trust lookup exceeded timeout
- `API_ERROR`: non-2xx from trust API
- `INVALID_COUNTERPARTY_ID`: identity missing or malformed

## Runtime behavior

- Retry at most once for transient errors.
- Do not loop retries on hot payment path.
- Apply configured fallback mode immediately on unresolved errors.
- Return concise operator-safe messages to caller.

### references/fallback-modes.md

# Fallback Modes

Define fallback behavior for Valiron lookup failures.

## Modes

- `fail-closed`
  - deny payment when trust decision is unavailable
  - use for high-value or irreversible transfers

- `fail-open-guarded`
  - allow only under emergency low limits + restricted rails
  - use only for low-risk/test scenarios

## Operational requirements

- Set mode per endpoint/payment class.
- Emit alert on fallback usage spikes.
- Re-check trust as soon as service recovers.
- Keep fallback decisions auditable.

### references/spend-controls.md

# Spend Controls

Apply deterministic spend constraints before initiating payment.

## Control layers

1. Per-payment cap (`maxAmountPerPayment`)
2. Sliding-window cap (`maxAmountPerHour`)
3. Daily cap (`maxAmountPerDay`)
4. Counterparty concentration limit (max % of daily spend to one agent)
5. Optional human approval threshold (`requireHumanApprovalOver`)

## Recommended defaults

- `prod`: normal caps
- `prod_throttled`: 20-50% of prod caps
- `sandbox`: tiny limits and test rail only
- `sandbox_only`: zero

## Additional controls

- Currency allowlist
- Merchant/category allowlist (if available)
- Idempotency key required
- Replay window checks


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vatsashah45",
  "slug": "valiron-trust-layer",
  "displayName": "Valiron",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771980859227,
    "commit": "https://github.com/openclaw/skills/commit/e4e3df65cb080148aacfeec1be7e97edaea35c3e"
  },
  "history": []
}
```

### assets/payment-interceptor.ts

```typescript
import { ValironSDK } from '@valiron/sdk';

export type Route = 'prod' | 'prod_throttled' | 'sandbox' | 'sandbox_only';

export type PaymentRequest = {
  requestId: string;
  counterpartyAgentId?: string;
  counterpartyWallet?: string;
  amount: number;
  currency: string;
  rail: 'prod' | 'sandbox';
};

export type PolicyRow = {
  route: Route;
  authorization: 'allow' | 'allow_with_limits' | 'restricted' | 'deny';
  allowedRails: Array<'prod' | 'sandbox'>;
  maxAmountPerPayment: number;
  fallbackMode: 'fail-open-guarded' | 'fail-closed';
};

export type Decision = {
  allow: boolean;
  outcome: PolicyRow['authorization'];
  route: Route | 'unknown';
  reason: string;
};

export async function authorizeOutgoingPayment(
  req: PaymentRequest,
  policy: PolicyRow[],
  sdk = new ValironSDK({ timeout: 5000 }),
): Promise<Decision> {
  try {
    let route: Route;

    if (req.counterpartyAgentId) {
      route = (await sdk.checkAgent(req.counterpartyAgentId)) as Route;
    } else if (req.counterpartyWallet) {
      const profile = await sdk.getWalletProfile(req.counterpartyWallet);
      route = profile.routing.finalRoute as Route;
    } else {
      return { allow: false, outcome: 'deny', route: 'unknown', reason: 'missing counterparty identity' };
    }

    const row = policy.find((p) => p.route === route);
    if (!row) return { allow: false, outcome: 'deny', route, reason: 'no policy for route' };
    if (!row.allowedRails.includes(req.rail)) {
      return { allow: false, outcome: 'deny', route, reason: 'rail not allowed for route' };
    }
    if (req.amount > row.maxAmountPerPayment) {
      return { allow: false, outcome: 'deny', route, reason: 'amount exceeds maxAmountPerPayment' };
    }

    return {
      allow: row.authorization === 'allow' || row.authorization === 'allow_with_limits',
      outcome: row.authorization,
      route,
      reason: 'policy match',
    };
  } catch {
    // Real implementation should branch by error type and endpoint class.
    return { allow: false, outcome: 'deny', route: 'unknown', reason: 'trust lookup unavailable (fail-closed)' };
  }
}
```

### scripts/policy.sample.json

```json
[
  {
    "route": "prod",
    "authorization": "allow",
    "allowedRails": ["prod"],
    "maxAmountPerPayment": 25,
    "maxAmountPerHour": 100,
    "maxAmountPerDay": 500,
    "requireHumanApprovalOver": 100,
    "fallbackMode": "fail-open-guarded"
  },
  {
    "route": "sandbox_only",
    "authorization": "deny",
    "allowedRails": ["sandbox"],
    "maxAmountPerPayment": 0,
    "maxAmountPerHour": 0,
    "maxAmountPerDay": 0,
    "requireHumanApprovalOver": 0,
    "fallbackMode": "fail-closed"
  }
]
```

### scripts/validate-payment-policy.mjs

```
#!/usr/bin/env node
import fs from 'node:fs';

const file = process.argv[2];
if (!file) {
  console.error('Usage: node scripts/validate-payment-policy.mjs <policy.json>');
  process.exit(1);
}

const required = [
  'route',
  'authorization',
  'allowedRails',
  'maxAmountPerPayment',
  'maxAmountPerHour',
  'maxAmountPerDay',
  'requireHumanApprovalOver',
  'fallbackMode',
];

const validRoutes = new Set(['prod', 'prod_throttled', 'sandbox', 'sandbox_only']);
const validAuth = new Set(['allow', 'allow_with_limits', 'restricted', 'deny']);
const validRails = new Set(['prod', 'sandbox']);
const validFallback = new Set(['fail-open-guarded', 'fail-closed']);

let data;
try {
  data = JSON.parse(fs.readFileSync(file, 'utf8'));
} catch (e) {
  console.error('Invalid JSON:', e.message);
  process.exit(1);
}

const entries = Array.isArray(data) ? data : [data];
let ok = true;

for (const [i, row] of entries.entries()) {
  for (const key of required) {
    if (!(key in row)) {
      console.error(`Entry ${i}: missing field ${key}`);
      ok = false;
    }
  }

  if (!validRoutes.has(row.route)) {
    console.error(`Entry ${i}: invalid route ${row.route}`);
    ok = false;
  }
  if (!validAuth.has(row.authorization)) {
    console.error(`Entry ${i}: invalid authorization ${row.authorization}`);
    ok = false;
  }

  if (!Array.isArray(row.allowedRails) || row.allowedRails.length === 0 || row.allowedRails.some((r) => !validRails.has(r))) {
    console.error(`Entry ${i}: allowedRails must be non-empty and contain only prod|sandbox`);
    ok = false;
  }

  for (const n of ['maxAmountPerPayment', 'maxAmountPerHour', 'maxAmountPerDay', 'requireHumanApprovalOver']) {
    if (typeof row[n] !== 'number' || row[n] < 0) {
      console.error(`Entry ${i}: ${n} must be a non-negative number`);
      ok = false;
    }
  }

  if (row.route === 'sandbox_only' && row.allowedRails.includes('prod')) {
    console.error(`Entry ${i}: sandbox_only cannot allow prod rail`);
    ok = false;
  }

  if (!validFallback.has(row.fallbackMode)) {
    console.error(`Entry ${i}: invalid fallbackMode ${row.fallbackMode}`);
    ok = false;
  }
}

if (!ok) process.exit(2);
console.log('Payment policy validation OK');
```

