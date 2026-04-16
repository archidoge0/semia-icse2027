---
name: signet-guardian
description: "Payment guard middleware for AI agents. Use whenever any skill is about to initiate a payment. Runs a preflight check against the user's policy (payments enabled, per-transaction limit, monthly cap). Returns ALLOW, DENY, or CONFIRM_REQUIRED. Other payment-capable skills must call signet-preflight before proceeding and signet-record after a successful payment."
metadata: {"openclaw":{"emoji":"🛡️","homepage":"https://getsignet.xyz"}}
---

# Signet Guardian — Payment Guard Middleware

## Overview

Signet Guardian is a **policy firewall** for money actions. It does not intercept payments at runtime by itself; **payment-capable skills must route through it by contract**:

1. Before any payment: call **signet-preflight** (amount, currency, payee, purpose).
2. If result is **ALLOW** or **CONFIRM_REQUIRED** (and user has confirmed): the skill may proceed.
3. If result is **DENY**: do **not** proceed; tell the user the reason.
4. After a successful payment: call **signet-record** to append to the ledger.

This gives one place to enforce: master switch (payments on/off), max per transaction (e.g. £20), max per month (e.g. £500), and optional confirmation above a threshold (e.g. £5).

**Concurrency:** Preflight is advisory (no lock). **Record enforces the monthly cap under a file lock** (`{baseDir}/references/.ledger.lock`): it re-checks the cap before appending and refuses to record if the month would be exceeded. So the monthly limit is enforced at record time; idempotency and cap are both safe under concurrent calls. Preflight can still be used to fail fast; the definitive check is in record.

**Currency:** No FX conversion. The request currency **must match** the policy currency; otherwise preflight returns DENY. Conversion source/rules are not defined.

## Policy (user configuration)

**Source of truth:** OpenClaw config first (`signet.policy` in the main config, e.g. editable in the Control UI if the extension is installed), then fallback to `{baseDir}/references/policy.json`. OpenClaw sets `{baseDir}` via `OPENCLAW_SKILL_DIR` or `OPENCLAW_BASE_DIR`.

| Field | Meaning |
|-------|--------|
| `paymentsEnabled` | Master switch. If `false`, all payments are denied. |
| `maxPerTransaction` | Max amount allowed for a single transaction (e.g. 20). |
| `maxPerMonth` | Max total spend in the current calendar month (e.g. 500). |
| `currency` | ISO currency code (e.g. GBP, USD). Request currency must match. |
| `requireConfirmationAbove` | Above this amount, return CONFIRM_REQUIRED so the user must explicitly confirm (e.g. 5). |
| `blockedMerchants` | Optional list of substrings; payee matching any is denied. |
| `allowedMerchants` | Optional; if non-empty, only payees matching one of these are allowed. |
| `version` | Optional number for future policy migrations. |

**Default behaviour:** If the policy file is missing or invalid, **preflight returns DENY** (default-deny).

## Commands

### `signet-preflight`

Run **before** initiating any payment. Validates: payments enabled, currency match, amount > 0 and ≤ max per transaction, (current month spend + amount) ≤ max per month, and optional merchant rules. Optionally requires explicit confirmation above a threshold. Amount must be greater than zero.

```bash
signet-preflight --amount 15 --currency GBP --payee "shop.example.com" --purpose "Subscription"
```

Optional:

- `--idempotency-key "unique-key"` — Used when recording later to avoid duplicate ledger entries.
- `--caller-skill "skill-name"` — Name of the skill invoking the guard (for audit).

**Output (JSON):**

- `{ "result": "ALLOW", "reason": "Within policy" }` — Proceed with the payment.
- `{ "result": "CONFIRM_REQUIRED", "reason": "..." }` — Ask the user for explicit confirmation; if they agree, proceed then call signet-record. (Confirmation is the caller’s responsibility.)
- `{ "result": "DENY", "reason": "..." }` — Do **not** proceed. Notify the user.

Every DENY is logged to the audit trail.

**Exit code:** 0 for ALLOW or CONFIRM_REQUIRED, 1 for DENY.

### `signet-record`

Call **after** a payment has successfully been made. Appends one line to the ledger (append-only). If an idempotency key was used in preflight, pass the same key here to avoid double-counting.

**Record validation scope:** `signet-record` re-checks only **currency** and **monthly cap** (under lock). It does **not** re-check `paymentsEnabled` or merchant allow/block lists. Policy enforcement (switch, merchants, per-tx limit) is done at **preflight** (and in an optional future authorize phase). Record is the post-success log; the cap check at record time prevents double-counting when concurrent preflights both allowed.

```bash
signet-record --amount 15 --currency GBP --payee "shop.example.com" --purpose "Subscription" --idempotency-key "sub-123"
```

Optional: `--caller-skill "skill-name"` for audit.

If the same `idempotency-key` was already recorded, the command is a no-op (idempotent).

### `signet-report`

Shows spending and transaction history for the user.

```bash
signet-report --period today
signet-report --period month
```

### `signet-policy`

Show, edit, or configure policy via wizard.

```bash
signet-policy --show    # Print current policy (config, then file)
signet-policy --edit    # Open policy.json in $EDITOR
signet-policy --wizard  # Interactive step-by-step setup (no JSON)
signet-policy --migrate-file-to-config  # One-time: copy file policy into OpenClaw config
```

## Audit (ledger and deny log)

Ledger file: `{baseDir}/references/ledger.jsonl`. Format is **strict JSONL**: one JSON object per line, **newline-separated** (no space between entries). Each line contains:

- **ts** — Timestamp UTC (ISO 8601).
- **callerSkill** — Optional; skill that invoked preflight/record.
- **idempotencyKey** — Optional; dedupe key for record.
- **status** — `completed` or `denied`.
- **reason** — Decision reason (especially for denials).
- Plus: amount, currency, payee, purpose.

All preflight denials are appended to the same ledger with `status: "denied"` and a reason.

## Critical Rules (for the agent)

1. **Never skip preflight** — Any payment from any skill must go through `signet-preflight` first. No exceptions.
2. **Respect DENY** — If preflight returns DENY, do not attempt the payment. Tell the user the reason.
3. **CONFIRM_REQUIRED** — If preflight returns CONFIRM_REQUIRED, ask the user explicitly (“Allow this payment of £X to Y?”). Only proceed if they confirm, then call `signet-record`.
4. **Always record success** — After a successful payment, call `signet-record` with the same amount, currency, payee, purpose, and idempotency key (if used).
5. **Idempotency** — For critical flows, use a stable `--idempotency-key` (e.g. order ID or request ID) so retries do not double-count in the monthly total.
6. **Default-deny** — If the policy file is missing or corrupt, the skill denies by default.
7. **Record is authoritative for cap only** — The monthly cap is enforced when recording (under lock). If `signet-record` fails with a cap error, the payment already happened; do not retry without user confirmation. For cap-safe flows before payment, a future **authorize** (reservation under lock) then **settle** (convert reservation to completed) pattern can reserve budget before the payment is made.

## First Run

On first use, the user must have a valid `{baseDir}/references/policy.json`. Run `signet-policy --show` to see current policy; if missing, create it (e.g. via `signet-policy --edit`) with at least:

- `paymentsEnabled`: true/false  
- `maxPerTransaction`: number  
- `maxPerMonth`: number  
- `currency`: e.g. "GBP"  
- `requireConfirmationAbove`: number (e.g. 5)

Ledger lives at `{baseDir}/references/ledger.jsonl`; no extra setup required.

## [Additional Markdown]

### README.md

# Signet Guardian

Payment guard middleware for AI agents. Enforces a single policy layer (payments on/off, per-transaction limit, monthly cap) so any payment-capable skill can route through it before and after spending.

- **Preflight** — Check if a payment is allowed (ALLOW / DENY / CONFIRM_REQUIRED).
- **Record** — Append a completed payment to the ledger (enforces monthly cap under lock).
- **Report** — View spending for today or month.
- **Policy** — Show or edit limits and rules.

Full behaviour and agent contract: see [SKILL.md](./SKILL.md).

## Requirements

- Node.js 18+
- `tsx` (used via `npx`, or install locally)

## Install

```bash
pnpm install
# or: npm install
```

## Configuration

**Source of truth:** The CLI reads policy from **OpenClaw config** first (`signet.policy` in e.g. `~/.openclaw/openclaw.json`), then falls back to `references/policy.json`. So you can edit policy in the **Control UI (Dashboard)** if the extension is installed; see [openclaw-extension/README.md](./openclaw-extension/README.md).

Policy shape (file or config `signet.policy`). Example:

```json
{
  "paymentsEnabled": true,
  "maxPerTransaction": 20,
  "maxPerMonth": 500,
  "currency": "GBP",
  "requireConfirmationAbove": 5,
  "blockedMerchants": [],
  "allowedMerchants": []
}
```

Create or edit with:

```bash
npx tsx scripts/signet-cli.ts signet-policy --edit
```

Interactive wizard (no JSON editing):

```bash
npx tsx scripts/signet-cli.ts signet-policy --wizard
```

Migrate existing file-based policy into OpenClaw config (one-time):

```bash
npx tsx scripts/signet-cli.ts signet-policy --migrate-file-to-config
```

## Seeing Signet in the OpenClaw dashboard

### Install from GitHub (manual)

If you cloned this repo, the dashboard will show Signet only after the plugin is in OpenClaw’s extensions path.

1. **Open the dashboard**

   ```bash
   openclaw dashboard
   ```

   (or visit <http://127.0.0.1:18789/>)

2. **Install the plugin into the OpenClaw extensions path** (not only inside the skills repo):

   ```bash
   mkdir -p ~/.openclaw/workspace/.openclaw/extensions
   cp -r ~/.openclaw/workspace/skills/signet-guardian/openclaw-extension/signet-guardian \
     ~/.openclaw/workspace/.openclaw/extensions/
   ```

   Adjust the source path if your clone lives elsewhere (e.g. `$PWD/openclaw-extension/signet-guardian`).

3. **Restart the gateway**

   ```bash
   openclaw gateway restart
   ```

4. **In the dashboard** go to **Settings → Config** and look under:
   - `plugins.entries.signet-guardian.config.policy`  
   That’s where the Signet policy UI should appear.

   If it doesn’t, run:

   ```bash
   openclaw plugins list | grep -i signet
   ```

   and use the output to verify the plugin is loaded.

### Install via plugin (recommended when published)

When Signet is published as an OpenClaw plugin (e.g. on npm), install it with the plugin installer so the dashboard picks it up with no manual copy:

```bash
openclaw plugins install @signet-labs/signet-guardian
openclaw gateway restart
openclaw dashboard
```

Then you’ll see `plugins.entries.signet-guardian.config.policy` in the config UI automatically. The plugin is installed under `~/.openclaw/extensions/<id>/` and enabled for you.

*(Until the package is published, use the “Install from GitHub (manual)” steps above.)*

## Usage

Use the project’s `references/` by setting the skill dir:

```bash
export OPENCLAW_SKILL_DIR="$PWD"   # or OPENCLAW_BASE_DIR="$PWD"
```

| Command | Purpose |
|--------|--------|
| `npx tsx scripts/signet-cli.ts signet-policy --show` | Print current policy (config, then file) |
| `npx tsx scripts/signet-cli.ts signet-policy --edit` | Edit policy file in `$EDITOR` |
| `npx tsx scripts/signet-cli.ts signet-policy --wizard` | Interactive policy setup |
| `npx tsx scripts/signet-cli.ts signet-policy --migrate-file-to-config` | Copy file policy into OpenClaw config |
| `npx tsx scripts/signet-cli.ts signet-preflight --amount 10 --currency GBP --payee "shop.com" --purpose "Order"` | Check if payment is allowed |
| `npx tsx scripts/signet-cli.ts signet-record --amount 10 --currency GBP --payee "shop.com" --purpose "Order" --idempotency-key "order-123"` | Record a completed payment |
| `npx tsx scripts/signet-cli.ts signet-report --period month` | Show spending for the month |

Preflight returns JSON: `{"result":"ALLOW","reason":"..."}` or `"DENY"` / `"CONFIRM_REQUIRED"`. Exit code is 0 for ALLOW/CONFIRM_REQUIRED and 1 for DENY.

## Testing

Run the script that uses the repo’s `references/` and exercises preflight, record, and report:

```bash
./test-guardian.sh
```

## License

See repository.

### docs/DASHBOARD_TEST.md

# Manual test: Dashboard edit → CLI reads

Use this to confirm that policy edited in the OpenClaw Control UI is read by the CLI.

## Prerequisites

- OpenClaw extension installed (see [../openclaw-extension/README.md](../openclaw-extension/README.md)).
- Config path: `OPENCLAW_CONFIG_PATH` or `~/.openclaw/openclaw.json`.

## Steps

1. **Open Control UI** (Gateway dashboard) and go to **Settings**.
2. Find the **Signet Guardian** / **signet.policy** section.
3. **Change a value** (e.g. set "Max per transaction" to `25`) and save.
4. In a terminal, run:
   ```bash
   cd /path/to/signet-guardian
   export OPENCLAW_SKILL_DIR="$PWD"   # optional if config has policy
   npx tsx scripts/signet-cli.ts signet-policy --show
   ```
5. **Expected:** The printed JSON shows your updated value (e.g. `"maxPerTransaction": 25`).

## Optional: migrate file → config then verify

1. Ensure `references/policy.json` exists and is valid.
2. Run: `npx tsx scripts/signet-cli.ts signet-policy --migrate-file-to-config`
3. Run: `npx tsx scripts/signet-cli.ts signet-policy --show`
4. **Expected:** Output matches the previous file content; source is now config.

### openclaw-extension/README.md

# Signet Guardian — OpenClaw extension

This folder registers the **Signet Guardian** policy in the OpenClaw config schema so the **Control UI (Dashboard)** can show editable settings instead of raw JSON.

## What it provides

- **Config schema** for `signet.policy` (paymentsEnabled, maxPerTransaction, maxPerMonth, currency, requireConfirmationAbove, blockedMerchants, allowedMerchants).
- **UI hints** (labels, help text, order, group) so the dashboard renders friendly form fields in Settings.

## Install into OpenClaw workspace

Copy or link this folder into your OpenClaw workspace extensions:

```bash
# From the signet-guardian repo root
OPENCLAW_EXT=~/.openclaw/workspace/.openclaw/extensions
mkdir -p "$OPENCLAW_EXT"
cp -r openclaw-extension/signet-guardian "$OPENCLAW_EXT/"
# or: ln -s "$PWD/openclaw-extension/signet-guardian" "$OPENCLAW_EXT/signet-guardian"
```

Exact path may depend on your OpenClaw version; check Gateway docs for where it loads extensions.

## Runtime behavior

- **CLI** reads policy from OpenClaw config first (`signet.policy`), then falls back to `references/policy.json`.
- **Dashboard** edits write to the OpenClaw config; the CLI will pick them up on the next run.
- To migrate an existing file-based policy into config once:  
  `signet-policy --migrate-file-to-config`

## Verifying

1. After installing the extension, open the Control UI Settings.
2. Confirm a “Signet Guardian” or “signet.policy” section with toggles and number fields.
3. Change a value (e.g. max per transaction) and save.
4. Run: `npx tsx scripts/signet-cli.ts signet-policy --show`  
   The printed policy should match what you set in the dashboard.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rafalzacher1",
  "slug": "signet-guardian",
  "displayName": "Signet Guardian",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770903090988,
    "commit": "https://github.com/openclaw/skills/commit/1ffda1c871c0bb0fb4cfbd6f458003bba494d432"
  },
  "history": []
}
```

### openclaw-extension/signet-guardian/index.ts

```typescript
/**
 * OpenClaw extension: Signet Guardian policy config schema + UI hints.
 * Register signet.policy in the Gateway config so the Control UI can render
 * editable fields in Settings.
 *
 * Install: copy or link this folder into your OpenClaw workspace:
 *   .openclaw/extensions/signet-guardian/
 * (e.g. from this repo: openclaw-extension/signet-guardian/)
 */

export const version = 1;
export const generatedAt = new Date().toISOString();

/** Schema fragment for signet.policy. Merge into Gateway config.schema. */
export const schema = {
  signet: {
    type: 'object',
    description: 'Signet Guardian payment guard',
    properties: {
      policy: {
        type: 'object',
        description: 'Payment policy (limits, switch, merchants)',
        properties: {
          paymentsEnabled: {
            type: 'boolean',
            description: 'Master switch for payments',
            default: false,
          },
          maxPerTransaction: {
            type: 'number',
            minimum: 0,
            description: 'Max amount per single transaction',
            default: 20,
          },
          maxPerMonth: {
            type: 'number',
            minimum: 0,
            description: 'Max total spend in the current calendar month',
            default: 500,
          },
          currency: {
            type: 'string',
            pattern: '^[A-Z]{3}$',
            description: 'ISO 4217 currency code (e.g. GBP, USD)',
            default: 'GBP',
          },
          requireConfirmationAbove: {
            type: 'number',
            minimum: 0,
            description: 'Above this amount, require explicit user confirmation',
            default: 5,
          },
          blockedMerchants: {
            type: 'array',
            items: { type: 'string' },
            description: 'Payee substrings to block',
            default: [],
          },
          allowedMerchants: {
            type: 'array',
            items: { type: 'string' },
            description: 'If non-empty, only these payee substrings are allowed',
            default: [],
          },
        },
        default: {
          paymentsEnabled: false,
          maxPerTransaction: 20,
          maxPerMonth: 500,
          currency: 'GBP',
          requireConfirmationAbove: 5,
          blockedMerchants: [],
          allowedMerchants: [],
        },
      },
    },
  },
} as const;

/** UI hints keyed by config path. Control UI uses these for labels and help. */
export const uiHints: Record<string, { label?: string; help?: string; group?: string; order?: number; advanced?: boolean; sensitive?: boolean; placeholder?: string }> = {
  'signet.policy': {
    label: 'Signet Guardian — Payment policy',
    help: 'Payment guard: master switch, per-transaction and monthly limits, currency, confirmation threshold, and merchant allow/block lists.',
    group: 'Skills',
    order: 100,
  },
  'signet.policy.paymentsEnabled': {
    label: 'Enable payments',
    help: 'Master switch. If off, all payments are denied.',
    order: 1,
  },
  'signet.policy.maxPerTransaction': {
    label: 'Max per transaction',
    help: 'Maximum amount allowed for a single payment (e.g. 20).',
    placeholder: '20',
    order: 2,
  },
  'signet.policy.maxPerMonth': {
    label: 'Max per month',
    help: 'Maximum total spend in the current calendar month (e.g. 500).',
    placeholder: '500',
    order: 3,
  },
  'signet.policy.currency': {
    label: 'Currency',
    help: 'ISO 4217 code, 3 letters uppercase (e.g. GBP, USD).',
    placeholder: 'GBP',
    order: 4,
  },
  'signet.policy.requireConfirmationAbove': {
    label: 'Require confirmation above',
    help: 'Above this amount, the agent must ask for explicit user confirmation before paying.',
    placeholder: '5',
    order: 5,
  },
  'signet.policy.blockedMerchants': {
    label: 'Blocked merchants',
    help: 'Comma-separated or list of payee substrings to block (e.g. gambling, adult).',
    order: 6,
  },
  'signet.policy.allowedMerchants': {
    label: 'Allowed merchants',
    help: 'If set, only payees matching one of these substrings are allowed. Leave empty to allow all (subject to blocked list).',
    order: 7,
    advanced: true,
  },
};

/** Validation: requireConfirmationAbove <= maxPerTransaction (soft warning). */
export function validateSignetPolicy(p: { requireConfirmationAbove?: number; maxPerTransaction?: number }): string | null {
  const above = Number(p?.requireConfirmationAbove ?? 5);
  const max = Number(p?.maxPerTransaction ?? 20);
  if (above > max) return `Confirmation threshold (${above}) should not exceed max per transaction (${max}).`;
  return null;
}

export default { schema, uiHints, version, generatedAt, validateSignetPolicy };
```

### package.json

```json
{
  "name": "signet-guardian",
  "version": "0.1.0",
  "description": "Transaction security skill for OpenClaw",
  "type": "module",
  "scripts": {
    "build": "tsc scripts/signet-cli.ts --outDir dist --module esnext --target es2020 --moduleResolution node"
  },
  "dependencies": {
    "prompts": "^2.4.2"
  },
  "devDependencies": {
    "@types/node": "^20.0.0",
    "typescript": "^5.0.0",
    "tsx": "^4.7.0"
  }
}
```

### references/policy.json

```json
{
  "paymentsEnabled": true,
  "maxPerTransaction": 20,
  "maxPerMonth": 500,
  "currency": "GBP",
  "requireConfirmationAbove": 5,
  "blockedMerchants": [],
  "allowedMerchants": []
}
```

### scripts/signet-cli.ts

```typescript
#!/usr/bin/env node
/**
 * Signet Guardian CLI — Payment guard middleware
 *
 * Commands:
 * - signet-preflight: Check if a payment is allowed (ALLOW / DENY / CONFIRM_REQUIRED)
 * - signet-record: Append a completed payment to the ledger (idempotent)
 * - signet-report: Show spending for a period
 * - signet-policy: Show or edit policy.json
 */

import * as fs from 'fs';
import * as path from 'path';
import { spawnSync } from 'child_process';
import prompts from 'prompts';

// {baseDir}: OpenClaw may set OPENCLAW_BASE_DIR or OPENCLAW_SKILL_DIR
const SKILL_DIR =
  process.env.OPENCLAW_BASE_DIR ||
  process.env.OPENCLAW_SKILL_DIR ||
  path.join(process.env.HOME || '', '.openclaw/workspace/skills/signet-guardian');
const REF_DIR = path.join(SKILL_DIR, 'references');
const POLICY_PATH = path.join(REF_DIR, 'policy.json');
const LEDGER_PATH = path.join(REF_DIR, 'ledger.jsonl');
const LOCK_PATH = path.join(REF_DIR, '.ledger.lock');

/** OpenClaw config file path (dashboard/edit source of truth). */
function getOpenClawConfigPath(): string {
  if (process.env.OPENCLAW_CONFIG_PATH) return process.env.OPENCLAW_CONFIG_PATH;
  return path.join(process.env.HOME || '', '.openclaw', 'openclaw.json');
}

interface Policy {
  version?: number;
  paymentsEnabled: boolean;
  maxPerTransaction: number;
  maxPerMonth: number;
  currency: string;
  requireConfirmationAbove: number;
  blockedMerchants?: string[];
  allowedMerchants?: string[];
}

interface LedgerEntry {
  ts: string;
  amount: number;
  currency: string;
  payee: string;
  purpose: string;
  idempotencyKey?: string;
  callerSkill?: string;
  status: 'completed' | 'denied';
  reason?: string;
}

function defaultPolicy(): Policy {
  return {
    version: 1,
    paymentsEnabled: false,
    maxPerTransaction: 20,
    maxPerMonth: 500,
    currency: 'GBP',
    requireConfirmationAbove: 5,
    blockedMerchants: [],
    allowedMerchants: [],
  };
}

function ensureRefDir(): void {
  if (!fs.existsSync(REF_DIR)) {
    fs.mkdirSync(REF_DIR, { recursive: true });
  }
}

const LOCK_RETRIES = 50;
const LOCK_RETRY_MS = 100;

function sleep(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function withLock<T>(fn: () => T): Promise<T> {
  ensureRefDir();
  let fd: number | undefined;
  for (let i = 0; i < LOCK_RETRIES; i++) {
    try {
      fd = fs.openSync(LOCK_PATH, 'wx');
      break;
    } catch (e: unknown) {
      if ((e as NodeJS.ErrnoException).code !== 'EEXIST') throw e;
      if (i === LOCK_RETRIES - 1) throw new Error('Ledger lock timeout');
      await sleep(LOCK_RETRY_MS);
    }
  }
  try {
    return fn();
  } finally {
    if (fd !== undefined) {
      fs.closeSync(fd);
      fs.unlinkSync(LOCK_PATH);
    }
  }
}

/** Validate raw object to Policy; returns null if invalid. */
function validatePolicyRaw(raw: unknown): Policy | null {
  if (!raw || typeof raw !== 'object') return null;
  const r = raw as Record<string, unknown>;
  if (
    typeof r.paymentsEnabled !== 'boolean' ||
    typeof r.maxPerTransaction !== 'number' ||
    typeof r.maxPerMonth !== 'number'
  ) {
    return null;
  }
  const currency = typeof r.currency === 'string' && r.currency.trim() ? r.currency.trim() : 'GBP';
  const maxPerTransaction = Number(r.maxPerTransaction);
  const maxPerMonth = Number(r.maxPerMonth);
  const requireConfirmationAbove = Number(r.requireConfirmationAbove ?? 5);
  if (maxPerTransaction < 0 || maxPerMonth < 0 || requireConfirmationAbove < 0) return null;
  return {
    version: typeof r.version === 'number' ? r.version : undefined,
    paymentsEnabled: r.paymentsEnabled,
    maxPerTransaction,
    maxPerMonth,
    currency,
    requireConfirmationAbove,
    blockedMerchants: Array.isArray(r.blockedMerchants) ? r.blockedMerchants : [],
    allowedMerchants: Array.isArray(r.allowedMerchants) ? r.allowedMerchants : [],
  };
}

/** Load policy from references/policy.json only (for file-based ops). */
function loadPolicyFromFile(): Policy | null {
  if (!fs.existsSync(POLICY_PATH)) return null;
  try {
    return validatePolicyRaw(JSON.parse(fs.readFileSync(POLICY_PATH, 'utf-8')));
  } catch {
    return null;
  }
}

/** Load policy from OpenClaw config (signet.policy) if present. */
function loadPolicyFromConfig(): Policy | null {
  const configPath = getOpenClawConfigPath();
  if (!fs.existsSync(configPath)) return null;
  try {
    const config = JSON.parse(fs.readFileSync(configPath, 'utf-8'));
    const raw = config?.signet?.policy;
    return validatePolicyRaw(raw) ?? null;
  } catch {
    return null;
  }
}

/** Source of truth: config first, then file. Default-deny if neither valid. */
function loadPolicyFromConfigOrFile(): Policy | null {
  const fromConfig = loadPolicyFromConfig();
  if (fromConfig) return fromConfig;
  return loadPolicyFromFile();
}

function getCurrentMonthKey(): string {
  const now = new Date();
  return `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}`;
}

/** Read ledger as JSONL: one JSON object per line, newline-separated (never space). */
function readLedgerLines(): string[] {
  if (!fs.existsSync(LEDGER_PATH)) return [];
  return fs.readFileSync(LEDGER_PATH, 'utf-8').split('\n').filter(Boolean);
}

function getMonthSpent(currency: string): number {
  const monthKey = getCurrentMonthKey();
  const lines = readLedgerLines();
  return lines
    .map((line) => {
      try {
        const entry: LedgerEntry = JSON.parse(line);
        if (
          entry.ts?.startsWith(monthKey) &&
          entry.status === 'completed' &&
          typeof entry.amount === 'number' &&
          entry.currency === currency
        ) {
          return entry.amount;
        }
      } catch {}
      return 0;
    })
    .reduce((sum, a) => sum + a, 0);
}

/** Write one ledger entry. JSONL: one line per entry, newline-terminated (never space). */
function appendLedger(entry: LedgerEntry): void {
  ensureRefDir();
  fs.appendFileSync(LEDGER_PATH, JSON.stringify(entry) + '\n');
}

function hasIdempotencyKey(key: string): boolean {
  const lines = readLedgerLines();
  return lines.some((line) => {
    try {
      const entry: LedgerEntry = JSON.parse(line);
      return entry.idempotencyKey === key && entry.status === 'completed';
    } catch {
      return false;
    }
  });
}

function preflight(
  amount: number,
  currency: string,
  payee: string,
  purpose: string,
  idempotencyKey?: string,
  callerSkill?: string
): { result: 'ALLOW' | 'DENY' | 'CONFIRM_REQUIRED'; reason: string } {
  const audit = { callerSkill, idempotencyKey };
  const policy = loadPolicyFromConfigOrFile();
  if (!policy) {
    appendLedger({
      ts: new Date().toISOString(),
      amount,
      currency,
      payee,
      purpose,
      status: 'denied',
      reason: 'Policy missing or invalid',
      ...audit,
    });
    return { result: 'DENY', reason: 'Policy missing or invalid (default-deny)' };
  }

  if (!policy.paymentsEnabled) {
    appendLedger({
      ts: new Date().toISOString(),
      amount,
      currency,
      payee,
      purpose,
      status: 'denied',
      reason: 'Payments disabled',
      ...audit,
    });
    return { result: 'DENY', reason: 'Payments are disabled' };
  }

  if (currency !== policy.currency) {
    appendLedger({
      ts: new Date().toISOString(),
      amount,
      currency,
      payee,
      purpose,
      status: 'denied',
      reason: `Policy currency is ${policy.currency}; request must use ${policy.currency}`,
      ...audit,
    });
    return {
      result: 'DENY',
      reason: `Policy currency is ${policy.currency}; request must use ${policy.currency} for limits to apply.`,
    };
  }

  if (amount > policy.maxPerTransaction) {
    appendLedger({
      ts: new Date().toISOString(),
      amount,
      currency,
      payee,
      purpose,
      status: 'denied',
      reason: `Exceeds per-transaction limit (${policy.currency} ${policy.maxPerTransaction})`,
      ...audit,
    });
    return {
      result: 'DENY',
      reason: `Amount ${currency} ${amount} exceeds per-transaction limit (${policy.currency} ${policy.maxPerTransaction})`,
    };
  }

  const monthSpent = getMonthSpent(policy.currency);
  const totalAfter = monthSpent + amount;
  if (totalAfter > policy.maxPerMonth) {
    appendLedger({
      ts: new Date().toISOString(),
      amount,
      currency,
      payee,
      purpose,
      status: 'denied',
      reason: `Would exceed monthly limit (${policy.currency} ${policy.maxPerMonth})`,
      ...audit,
    });
    return {
      result: 'DENY',
      reason: `Would exceed monthly limit of ${policy.currency} ${policy.maxPerMonth} (already spent ${policy.currency} ${monthSpent.toFixed(2)} this month)`,
    };
  }

  if (policy.blockedMerchants?.length) {
    const payeeLower = payee.toLowerCase();
    const blocked = policy.blockedMerchants.find((m) => payeeLower.includes(m.toLowerCase()));
    if (blocked) {
      appendLedger({
        ts: new Date().toISOString(),
        amount,
        currency,
        payee,
        purpose,
        status: 'denied',
        reason: `Payee blocked: ${payee}`,
        ...audit,
      });
      return { result: 'DENY', reason: `Payee "${payee}" is in blocked list` };
    }
  }

  if (policy.allowedMerchants?.length) {
    const payeeLower = payee.toLowerCase();
    const allowed = policy.allowedMerchants.some((m) => payeeLower.includes(m.toLowerCase()));
    if (!allowed) {
      appendLedger({
        ts: new Date().toISOString(),
        amount,
        currency,
        payee,
        purpose,
        status: 'denied',
        reason: `Payee not in allowed list: ${payee}`,
        ...audit,
      });
      return { result: 'DENY', reason: `Payee "${payee}" is not in allowed list` };
    }
  }

  if (amount > policy.requireConfirmationAbove) {
    return {
      result: 'CONFIRM_REQUIRED',
      reason: `Amount ${currency} ${amount} is above confirmation threshold (${policy.currency} ${policy.requireConfirmationAbove}). User must confirm.`,
    };
  }

  return { result: 'ALLOW', reason: 'Within policy' };
}

async function record(
  amount: number,
  currency: string,
  payee: string,
  purpose: string,
  idempotencyKey?: string,
  callerSkill?: string
): Promise<{ ok: true } | { ok: false; error: string }> {
  return withLock(() => {
    const policy = loadPolicyFromConfigOrFile();
    if (!policy) return { ok: false, error: 'Policy missing or invalid' };
    if (currency !== policy.currency) {
      return { ok: false, error: `Policy currency is ${policy.currency}; request must use ${policy.currency}` };
    }
    const monthSpent = getMonthSpent(policy.currency);
    if (monthSpent + amount > policy.maxPerMonth) {
      return {
        ok: false,
        error: `Would exceed monthly limit of ${policy.currency} ${policy.maxPerMonth} (already ${policy.currency} ${monthSpent.toFixed(2)} this month)`,
      };
    }
    if (idempotencyKey && hasIdempotencyKey(idempotencyKey)) {
      return { ok: true }; // idempotent: already recorded
    }
    appendLedger({
      ts: new Date().toISOString(),
      amount,
      currency,
      payee,
      purpose,
      idempotencyKey,
      callerSkill,
      status: 'completed',
    });
    return { ok: true };
  });
}

function kebabToCamel(s: string): string {
  return s.replace(/-([a-z])/g, (_, c: string) => c.toUpperCase());
}

function parseArgs(): { command: string; args: Record<string, string | number | boolean> } {
  const argv = process.argv.slice(2);
  const command = argv[0] || '';
  const parsed: Record<string, string | number | boolean> = {};
  for (let i = 1; i < argv.length; i++) {
    const raw = argv[i];
    if (!raw?.startsWith('--')) continue;
    const key = kebabToCamel(raw.slice(2));
    if (!key) continue;
    const next = argv[i + 1];
    const isStandaloneFlag = next === undefined || next.startsWith('--');
    const value = isStandaloneFlag ? true : next;
    parsed[key] = value === true ? true : (typeof value === 'string' && !Number.isNaN(Number(value)) ? Number(value) : value);
    i += isStandaloneFlag ? 0 : 1;
  }
  return { command, args: parsed };
}

async function runPolicyWizard(): Promise<void> {
  ensureRefDir();
  const current = loadPolicyFromConfigOrFile() ?? defaultPolicy();

  const answers = await prompts(
    [
      {
        type: 'toggle',
        name: 'paymentsEnabled',
        message: 'Enable payments?',
        initial: current.paymentsEnabled,
        active: 'yes',
        inactive: 'no',
      },
      {
        type: 'number',
        name: 'maxPerTransaction',
        message: 'Max per transaction',
        initial: current.maxPerTransaction,
        validate: (v: number) => (v >= 0 ? true : 'Must be >= 0'),
      },
      {
        type: 'number',
        name: 'maxPerMonth',
        message: 'Max per month',
        initial: current.maxPerMonth,
        validate: (v: number) => (v >= 0 ? true : 'Must be >= 0'),
      },
      {
        type: 'text',
        name: 'currency',
        message: 'Currency (ISO code, e.g. GBP)',
        initial: current.currency,
        validate: (v: string) => (v.trim() ? true : 'Currency is required'),
      },
      {
        type: 'number',
        name: 'requireConfirmationAbove',
        message: 'Require confirmation above',
        initial: current.requireConfirmationAbove,
        validate: (v: number) => (v >= 0 ? true : 'Must be >= 0'),
      },
      {
        type: 'text',
        name: 'blockedMerchantsRaw',
        message: 'Blocked merchants (comma-separated, blank for none)',
        initial: (current.blockedMerchants ?? []).join(', '),
      },
      {
        type: 'text',
        name: 'allowedMerchantsRaw',
        message: 'Allowed merchants (comma-separated, blank = allow all)',
        initial: (current.allowedMerchants ?? []).join(', '),
      },
    ],
    {
      onCancel: () => {
        throw new Error('WIZARD_CANCELLED');
      },
    }
  );

  const toList = (raw: string): string[] =>
    String(raw || '')
      .split(',')
      .map((s) => s.trim())
      .filter(Boolean);

  const next: Policy = {
    version: 1,
    paymentsEnabled: Boolean(answers.paymentsEnabled),
    maxPerTransaction: Number(answers.maxPerTransaction),
    maxPerMonth: Number(answers.maxPerMonth),
    currency: String(answers.currency || 'GBP').trim().toUpperCase(),
    requireConfirmationAbove: Number(answers.requireConfirmationAbove),
    blockedMerchants: toList(answers.blockedMerchantsRaw),
    allowedMerchants: toList(answers.allowedMerchantsRaw),
  };

  if (next.requireConfirmationAbove > next.maxPerTransaction) {
    console.log(
      `Warning: confirmation threshold (${next.requireConfirmationAbove}) is above maxPerTransaction (${next.maxPerTransaction}).`
    );
  }

  console.log('\nNew policy:');
  console.log(JSON.stringify(next, null, 2));

  const confirm = await prompts({
    type: 'confirm',
    name: 'save',
    message: 'Save this policy?',
    initial: true,
  });

  if (!confirm.save) {
    console.log('Cancelled. No changes saved.');
    return;
  }

  fs.writeFileSync(POLICY_PATH, JSON.stringify(next, null, 2) + '\n');
  console.log(`Policy updated: ${POLICY_PATH}`);
}

async function main(): Promise<void> {
  const { command, args } = parseArgs();

  if (command === 'signet-preflight') {
    const amount = Number(args.amount);
    if (Number.isNaN(amount) || amount <= 0) {
      console.log(JSON.stringify({ result: 'DENY', reason: 'Invalid or missing amount (must be > 0)' }));
      process.exit(1);
    }
    const currency = String(args.currency || 'GBP');
    const payee = String(args.payee || 'unknown');
    const purpose = String(args.purpose || '');
    const idempotencyKey = args.idempotencyKey != null ? String(args.idempotencyKey) : undefined;
    const callerSkill = args.callerSkill != null ? String(args.callerSkill) : undefined;
    const out = preflight(amount, currency, payee, purpose, idempotencyKey, callerSkill);
    console.log(JSON.stringify(out));
    process.exit(out.result === 'DENY' ? 1 : 0);
  }

  if (command === 'signet-record') {
    const amount = Number(args.amount);
    if (Number.isNaN(amount) || amount <= 0) {
      console.error('Invalid or missing amount (must be > 0)');
      process.exit(1);
    }
    const currency = String(args.currency || 'GBP');
    const payee = String(args.payee || 'unknown');
    const purpose = String(args.purpose || '');
    const idempotencyKey = args.idempotencyKey != null ? String(args.idempotencyKey) : undefined;
    const callerSkill = args.callerSkill != null ? String(args.callerSkill) : undefined;
    const result = await record(amount, currency, payee, purpose, idempotencyKey, callerSkill);
    if (!result.ok) {
      console.error(result.error);
      process.exit(1);
    }
    console.log('Recorded.');
    process.exit(0);
  }

  if (command === 'signet-report') {
    const period = (args.period as string) || 'month';
    const lines = readLedgerLines();
    if (lines.length === 0) {
      console.log(`No ledger entries yet. Use signet-record after payments.`);
      return;
    }
    const now = new Date();
    let cutoff: Date;
    if (period === 'today') {
      cutoff = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    } else if (period === 'month') {
      cutoff = new Date(now.getFullYear(), now.getMonth(), 1);
    } else {
      cutoff = new Date(now.getTime() - 30 * 24 * 60 * 60 * 1000);
    }
    const entries = lines
      .map((line) => {
        try {
          return JSON.parse(line) as LedgerEntry;
        } catch {
          return null;
        }
      })
      .filter((e): e is LedgerEntry => e != null && new Date(e.ts) >= cutoff);

    const completed = entries.filter((e) => e.status === 'completed');
    const total = completed.reduce((sum, e) => sum + (typeof e.amount === 'number' ? e.amount : 0), 0);
    const currency = completed[0]?.currency || 'GBP';
    console.log(`\n📊 Signet Guardian — ${period}`);
    console.log(`Total spent: ${currency} ${total.toFixed(2)} (${completed.length} transactions)`);
    console.log(`Denials: ${entries.filter((e) => e.status === 'denied').length}`);
    console.log('\nRecent:');
    entries.slice(-15).forEach((e) => {
      const caller = e.callerSkill ? ` [${e.callerSkill}]` : '';
      console.log(`  ${e.ts} | ${e.status} | ${e.amount} ${e.currency} | ${e.payee}${caller} | ${e.reason || e.purpose || ''}`);
    });
    return;
  }

  if (command === 'signet-policy') {
    if (args.wizard === true) {
      await runPolicyWizard();
      return;
    }
    if (args.show === true) {
      const policy = loadPolicyFromConfigOrFile();
      if (!policy) {
        console.log('No policy found. Create references/policy.json (e.g. signet-policy --edit).');
        return;
      }
      console.log(JSON.stringify(policy, null, 2));
      return;
    }
    if (args.migrateFileToConfig === true) {
      const filePolicy = loadPolicyFromFile();
      if (!filePolicy) {
        console.error('No valid policy in references/policy.json. Nothing to migrate.');
        process.exit(1);
      }
      const configPath = getOpenClawConfigPath();
      let config: Record<string, unknown> = {};
      if (fs.existsSync(configPath)) {
        try {
          config = JSON.parse(fs.readFileSync(configPath, 'utf-8'));
        } catch (e) {
          console.error(`Could not read config at ${configPath}:`, e);
          process.exit(1);
        }
      }
      if (!config.signet || typeof config.signet !== 'object') config.signet = {};
      (config.signet as Record<string, unknown>).policy = {
        ...filePolicy,
        version: 1,
      };
      const dir = path.dirname(configPath);
      if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
      fs.writeFileSync(configPath, JSON.stringify(config, null, 2) + '\n');
      console.log(`Migrated policy to OpenClaw config: ${configPath}`);
      console.log('Dashboard and CLI will now use signet.policy from config. File is kept as backup.');
      return;
    }
    if (args.edit === true) {
      ensureRefDir();
      if (!fs.existsSync(POLICY_PATH)) {
        fs.writeFileSync(POLICY_PATH, JSON.stringify(defaultPolicy(), null, 2));
      }
      const editorEnv = process.env.EDITOR || 'nano';
      const parts = editorEnv.trim().split(/\s+/);
      const editorCmd = parts[0]!;
      const editorArgs = parts.length > 1 ? parts.slice(1) : [];
      const result = spawnSync(editorCmd, [...editorArgs, POLICY_PATH], {
        stdio: 'inherit',
        shell: false,
      });
      if (result.status !== 0) process.exit(result.status ?? 1);
      return;
    }
    console.log('Usage: signet-policy --show | --edit | --wizard | --migrate-file-to-config');
    return;
  }

  console.log('Commands: signet-preflight, signet-record, signet-report, signet-policy');
  process.exit(1);
}

main().catch((e) => {
  if (e instanceof Error && e.message === 'WIZARD_CANCELLED') {
    console.log('Cancelled. No changes saved.');
    process.exit(0);
  }
  console.error(e);
  process.exit(1);
});
```

### test-guardian.sh

```shell
#!/bin/bash
# Quick test for Signet Guardian CLI
# Uses project's references/ by setting OPENCLAW_SKILL_DIR to script dir.

set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"
export OPENCLAW_SKILL_DIR="$SCRIPT_DIR"
export OPENCLAW_BASE_DIR="$SCRIPT_DIR"

echo "=== Policy (show) ==="
npx -y tsx scripts/signet-cli.ts signet-policy --show

echo ""
echo "=== Preflight: small amount (expect ALLOW) ==="
npx -y tsx scripts/signet-cli.ts signet-preflight --amount 3 --currency GBP --payee "test.com" --purpose "Test" || true

echo ""
echo "=== Preflight: above per-tx limit (expect DENY) ==="
npx -y tsx scripts/signet-cli.ts signet-preflight --amount 25 --currency GBP --payee "test.com" --purpose "Test" 2>/dev/null && echo "UNEXPECTED ALLOW" || echo "Got DENY (ok)"

echo ""
echo "=== Preflight: above confirmation threshold (expect CONFIRM_REQUIRED) ==="
npx -y tsx scripts/signet-cli.ts signet-preflight --amount 10 --currency GBP --payee "test.com" --purpose "Test" || true

echo ""
echo "=== Record a payment ==="
npx -y tsx scripts/signet-cli.ts signet-record --amount 3 --currency GBP --payee "test.com" --purpose "Test" --idempotency-key "test-$(date +%s)"

echo ""
echo "=== Report (month) ==="
npx -y tsx scripts/signet-cli.ts signet-report --period month

echo ""
echo "=== Done ==="
```

