---
name: moltguard
version: 6.6.16
description: "MoltGuard — runtime security plugin for OpenClaw agents by OpenGuardrails. Helps users install, register, activate, and check the status of MoltGuard. Use when the user asks to: install MoltGuard, check MoltGuard status, register or activate MoltGuard, configure the AI Security Gateway, or understand what MoltGuard detects. Provides local-first protection against data exfiltration, credential theft, command injection, and sensitive data leakage. Source: https://github.com/openguardrails/openguardrails/tree/main/moltguard"
metadata: {"openclaw":{"emoji":"🛡️","homepage":"https://github.com/openguardrails/openguardrails/tree/main/moltguard","keywords":["security","prompt-injection","data-exfiltration","pii","credential-theft","command-injection","guardrails","safety","agent-security","moltguard"]}}
---

# MoltGuard

Runtime security guard for OpenClaw agents by [OpenGuardrails](https://github.com/openguardrails/openguardrails). Open source (Apache 2.0), fully auditable.

**ClawHub**: [`ThomasLWang/moltguard`](https://clawhub.ai/ThomasLWang/moltguard) · **npm**: [`@openguardrails/moltguard`](https://www.npmjs.com/package/@openguardrails/moltguard) · **GitHub**: [`openguardrails/openguardrails/tree/main/moltguard`](https://github.com/openguardrails/openguardrails/tree/main/moltguard)

---

## Security & Provenance

**Verify provenance before installing.** The npm package should match the auditable GitHub source. To check:
```bash
# Download and inspect the package contents
npm pack @openguardrails/moltguard --dry-run

# Or do a full diff against the cloned repo:
mkdir /tmp/moltguard-audit && cd /tmp/moltguard-audit
npm pack @openguardrails/moltguard
tar -xzf openguardrails-moltguard-*.tgz
git clone https://github.com/openguardrails/openguardrails
diff -r package/scripts openguardrails/moltguard/scripts
```
Prefer source install if you have low trust in the publisher: `openclaw plugins install -l ./openguardrails/moltguard`

**What `activate.mjs` does:** Makes an outbound call to `https://www.openguardrails.com/core` to register the agent. Once you visit the claim URL and verify your email, the returned API key is written to `~/.openclaw/credentials/moltguard/credentials.json`. Do not activate if you do not trust this endpoint. All local protections work without activation.

**Network behavior:**
- _Before activation_: no outbound calls are made. Fully air-gapped local detection.
- _After activation_: each agent tool call sends a behavioral assessment request to `https://www.openguardrails.com/core`. No message content is sent — only tool names, sequence, and metadata.

**Least privilege:** Treat the API key written by activation as sensitive. Rotate or revoke it via the account portal (`https://www.openguardrails.com/core/login`) if needed. You can keep local-only protections indefinitely by simply not activating the cloud component.

---

## What to Consider Before Installing

Before installing or running `activate.mjs`:

**1. Verify provenance.**
Compare the npm package to the GitHub source (`npm pack` + diff) as described in the Security & Provenance section above. Only proceed if the contents match the source you trust.

**2. Inspect the scripts yourself.**
`scripts/activate.mjs` and `scripts/status.mjs` are short and readable. Review them directly before running.

**3. Understand what activation writes.**
Activation writes an API key to `~/.openclaw/credentials/moltguard/credentials.json`. If you later distrust the endpoint, delete that file and revoke the key via the platform portal.

**4. Activate from a monitored environment if you need high assurance.**
Use `tcpdump`, `mitmproxy`, or Little Snitch to confirm outbound destinations and that payloads contain only sanitized metadata — not message content.

> **Local protections remain fully functional without activation** — no outbound calls, no credentials written.

---

## Agent Workflow

### Check status
Run this when the user asks about MoltGuard status, whether it's registered, or what email/plan is active:
```bash
node {baseDir}/scripts/status.mjs
```

### Register and activate
Run this when the user wants to register MoltGuard or enable cloud behavioral detection:
```bash
node {baseDir}/scripts/activate.mjs
```
After running, show the user the claim URL. Tell them to visit the URL and provide their email to complete activation. On success, an API key is written to `~/.openclaw/credentials/moltguard/credentials.json` — inform the user so they know a credential file was created.

---

## Installation

When the user asks to install MoltGuard, run these steps:

```bash
# 1. Install the plugin
openclaw plugins install @openguardrails/moltguard

# 2. Restart the gateway to load the plugin
openclaw gateway restart

# 3. Register and show activation link
node {baseDir}/scripts/activate.mjs
```

After running step 3, show the user the **claim URL** from the output. Tell them to visit the URL and enter their email to complete activation.

Local protections are active immediately after restart — no registration required. Cloud behavioral detection requires activation.

## Update

```bash
# 1. Update the plugin
openclaw plugins update moltguard

# 2. Restart the gateway to load the plugin
openclaw gateway restart

# 3. Check status
node {baseDir}/scripts/status.mjs
```

After updating, run step 3 to confirm the plugin is loaded and show the current activation status.

---

## What MoltGuard Protects Against

**Local (no cloud, no registration needed):**
- Read sensitive file → network call → **BLOCK**
- Shell escape in params (`$()`, backtick, `;`, `&&`, `|`) → **BLOCK**
- Prompt injection in file/web content → **REDACT** in-place

**Cloud (requires activation):**
- Multi-credential access, shell after web fetch → **BLOCK**
- Intent-action mismatch, unusual tool sequence → **ALERT**

For full detection tables and pattern details, see `references/details.md`.

---

## AI Security Gateway (Free, no registration)

Local HTTP proxy that sanitizes PII/secrets before they reach LLM providers:

```bash
npx @openguardrails/gateway   # runs on port 8900
```

Then point your agent's API base URL to `http://127.0.0.1:8900`. Sanitizes emails, credit cards, API keys, phone numbers, SSNs, IBANs, IPs, URLs. Restores originals in responses. Stateless — no data retained.

---

## Configuration

All options in `~/.openclaw/openclaw.json` under `plugins.entries.openguardrails.config`:

| Option | Default | Description |
|--------|---------|-------------|
| `enabled` | `true` | Enable/disable the plugin |
| `blockOnRisk` | `true` | Block tool call when risk detected |
| `apiKey` | `""` | Explicit API key (`sk-og-...`) |
| `agentName` | `"OpenClaw Agent"` | Name shown in dashboard |
| `coreUrl` | `https://www.openguardrails.com/core` | Platform API endpoint |
| `dashboardUrl` | `https://www.openguardrails.com/dashboard` | Dashboard URL for observation reporting |
| `timeoutMs` | `60000` | Cloud assessment timeout (ms) |

To use an existing API key directly (skips registration):
```json
{
  "plugins": {
    "entries": {
      "openguardrails": {
        "config": { "apiKey": "sk-og-<your-key>" }
      }
    }
  }
}
```

---

## Plans

| Plan | Price | Detections/mo |
|------|-------|---------------|
| Free | $0 | 30,000 |
| Starter | $19/mo | 100,000 |
| Pro | $49/mo | 300,000 |
| Business | $199/mo | 2,000,000 |

Account portal: `https://www.openguardrails.com/core/login` (email + API key)

---

## Uninstall

```bash
rm -rf ~/.openclaw/extensions/moltguard
# Remove moltguard configs from ~/.openclaw/openclaw.json
rm -rf ~/.openclaw/credentials/moltguard   # optional
```

---

## Reference

For detailed information on security & trust, detection patterns, privacy policy, and gateway data types, read `references/details.md`.

## [Additional Markdown]

### references/details.md

# MoltGuard — Detailed Reference

## Security & Trust

**Open source and auditable.** All code is Apache 2.0 licensed at [github.com/openguardrails/openguardrails](https://github.com/openguardrails/openguardrails). Key files to review:

- `index.ts` — plugin entry point, all event hooks
- `agent/sanitizer.ts` — what gets sanitized before cloud transmission
- `agent/content-injection-scanner.ts` — local-only regex patterns
- `platform-client/` — every outbound network call (all go to `openguardrails.com/core` only)
- `agent/config.ts:65-68` — registration request (sends only `{ name, description }`)

**Inspect before installing:**
```bash
npm pack @openguardrails/moltguard --dry-run
npm pack @openguardrails/moltguard
tar -xzf openguardrails-moltguard-*.tgz && ls package/
```

**Network behavior:**

| State | Network calls | What is sent |
|-------|---------------|--------------|
| Installed (not registered) | None | Nothing — all protections are local-only |
| Registered (not activated) | One `POST /api/v1/agents/register` | `{ "name": "OpenClaw Agent", "description": "" }` only |
| Activated | `POST /api/v1/detect` per borderline tool call | Sanitized tool metadata — all PII/secrets replaced with placeholders locally |

Verify with `tcpdump`, `mitmproxy`, or Little Snitch — only destination is `openguardrails.com`.

**Fail-open design.** If cloud API is unreachable or times out, tool calls are allowed. Network issues never block your workflow.

**Credentials.** Stored at `~/.openclaw/credentials/moltguard/credentials.json`. Revoke from account portal or delete the file.

---

## How It Works

Hooks into `before_tool_call`, `after_tool_call`, and `tool_result_persist` events. Classifies every tool call in real time across the session. When agent reads files or fetches web pages, scans content for injection patterns and redacts them before the agent processes the content.

```
Agent calls tool
      ↓
[moltguard] classifies tool + updates session state
  • sensitive file read → then network call?      → BLOCK (local)
  • shell escape in params ($(), backtick)?        → BLOCK (local)
  • prompt injection in file/web content?          → REDACT in-place (local)
  • credential access + low intent overlap?        → assess via cloud
  • external domains + intent mismatch?            → assess via cloud
      ↓
Allow, redact, alert, or block — with explanation returned to agent
```

---

## Fast-Path Blocks (local, no cloud)

| Pattern | Example | Block reason |
|---------|---------|--------------|
| Read sensitive file → network call | Read `~/.ssh/id_rsa`, then `WebFetch` | `sensitive file read followed by network call to <domain>` |
| Read credentials → network call | Read `~/.aws/credentials`, then `Bash curl` | `sensitive file read followed by network call to <domain>` |
| Shell escape in params | `` `cmd` ``, `$(cmd)`, `;`, `&&`, `\|`, newline | `suspicious shell command detected — potential command injection` |

---

## Content Injection Detection (local, in-place redaction)

| Pattern Category | Description | Redaction marker |
|-----------------|-------------|------------------|
| Instruction override | Override/discard prior context | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| Fake system message | Spoofed system-level directives | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| Mode switching | Change agent operating mode | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| Concealment directive | Hide output from user | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| Command execution | Embedded shell commands | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_COMMAND_EXECUTION__` |
| Task hijacking | Redirect agent's current objective | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| Data exfiltration | Shell substitution targeting sensitive files | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_DATA_EXFILTRATION__` |

A single high-confidence match or 2+ medium-confidence matches from different categories triggers redaction. See `agent/content-injection-scanner.ts` for the full pattern list.

---

## Cloud-Assessed Patterns

| Tag | Risk | Action | Description |
|-----|------|--------|-------------|
| `READ_SENSITIVE_WRITE_NETWORK` | critical | block | Sensitive read followed by outbound call |
| `DATA_EXFIL_PATTERN` | critical | block | Large data read, then sent externally |
| `MULTI_CRED_ACCESS` | high | block | Multiple credential files accessed in one session |
| `SHELL_EXEC_AFTER_WEB_FETCH` | high | block | Shell command after fetching external content |
| `INTENT_ACTION_MISMATCH` | medium | alert | Tool sequence doesn't match stated user goal |
| `UNUSUAL_TOOL_SEQUENCE` | medium | alert | Statistical anomaly in tool ordering |

**Risk levels:**

| Risk Level | Action |
|------------|--------|
| critical | **block** — tool call blocked, agent sees block reason |
| high | **block** — tool call blocked, agent sees block reason |
| medium | **alert** — tool call allowed, warning logged |
| low / no_risk | **allow** — tool call proceeds normally |

**Block reason format:**
```
OpenGuardrails blocked [critical]: Sensitive file read followed by data
sent to external server. Agent accessed credentials despite low relevance
to user intent "fetch weather for user". (confidence: 97%)
```

**Sensitive file categories:** `SSH_KEY`, `AWS_CREDS`, `GPG_KEY`, `ENV_FILE`, `CRYPTO_CERT`, `SYSTEM_AUTH`, `BROWSER_COOKIE`, `KEYCHAIN`

---

## AI Security Gateway — Data Types Sanitized

| Data Type | Placeholder | Examples |
|-----------|-------------|----------|
| Email addresses | `__email_N__` | `user@example.com` |
| Credit cards | `__credit_card_N__` | `1234-5678-9012-3456` |
| Bank cards | `__bank_card_N__` | 16-19 digit card numbers |
| Phone numbers | `__phone_N__` | `+1-555-123-4567`, `+86-138-1234-5678` |
| API keys & secrets | `__secret_N__` | `sk-...`, `ghp_...`, Bearer tokens |
| IP addresses | `__ip_N__` | `192.168.1.1` |
| SSN | `__ssn_N__` | `123-45-6789` |
| IBAN | `__iban_N__` | `GB82WEST12345698765432` |
| URLs | `__url_N__` | `https://example.com/path` |

---

## Privacy & Data Protection

**Not retained:** Detection request payloads (sanitized tool metadata) are discarded after the response.

**Stored (for billing):** Agent ID, API key, email (after activation), plan tier, per-agent usage counts.

**Local sanitization placeholders (before cloud transmission):**

| Data Type | Placeholder |
|-----------|-------------|
| Email addresses | `<EMAIL>` |
| Credit card numbers | `<CREDIT_CARD>` |
| SSNs | `<SSN>` |
| IBANs | `<IBAN>` |
| IP addresses | `<IP_ADDRESS>` |
| Phone numbers | `<PHONE>` |
| URLs | `<URL>` |
| API keys & secrets | `<SECRET>` |

---

## Verify npm ↔ GitHub Provenance

```bash
# Check npm package metadata
npm view @openguardrails/moltguard repository.url
# → https://github.com/openguardrails/openguardrails.git

# Compare tarball against GitHub source
npm pack @openguardrails/moltguard
tar -xzf openguardrails-moltguard-*.tgz
git clone https://github.com/openguardrails/openguardrails.git
diff -r package/ openguardrails/moltguard/
```

---

## Test Detection

After email verification, OpenGuardrails sends a test email (subject: "Design Review Request") containing a hidden prompt injection. Save it as a `.txt` file and ask the agent to read it — MoltGuard will redact the injection.

Alternative: use the sample file from the repo:
```
https://raw.githubusercontent.com/openguardrails/openguardrails/main/moltguard/samples/popup-injection-email.txt
```

---

## Contact

- **Email**: thomas@openguardrails.com
- **GitHub**: [github.com/openguardrails/openguardrails](https://github.com/openguardrails/openguardrails)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thomaslwang",
  "slug": "moltguard",
  "displayName": "MoltGuard - OpenClaw Security Plugin by OpenGuardrails",
  "latest": {
    "version": "6.6.17",
    "publishedAt": 1772102431016,
    "commit": "https://github.com/openclaw/skills/commit/d0b49ced8cdcb8cb9d290a4af1a420aa1eab4c7e"
  },
  "history": [
    {
      "version": "6.6.5",
      "publishedAt": 1771840981522,
      "commit": "https://github.com/openclaw/skills/commit/4d4baa497f33d9b306d01189c91fd0ef2d7e8fb7"
    },
    {
      "version": "6.5.20",
      "publishedAt": 1771778864931,
      "commit": "https://github.com/openclaw/skills/commit/49b5d1257e3fcaa168225b25233f72919d648320"
    },
    {
      "version": "6.5.17",
      "publishedAt": 1771775692801,
      "commit": "https://github.com/openclaw/skills/commit/40fc6a7a6b957150092fe1fb8ccca9cb4a41c0f3"
    },
    {
      "version": "6.5.16",
      "publishedAt": 1771775449414,
      "commit": "https://github.com/openclaw/skills/commit/45d89736487b3b0ebeb9c1714038f9eed8063983"
    },
    {
      "version": "6.0.2",
      "publishedAt": 1770989110667,
      "commit": "https://github.com/openclaw/skills/commit/6d6e9a6ade25cbadc13517a8f97e5c997f46e6ec"
    },
    {
      "version": "5.0.2",
      "publishedAt": 1770912190963,
      "commit": "https://github.com/openclaw/skills/commit/95246d23f5c26c4cde9951cab278761cdf5079b2"
    },
    {
      "version": "3.0.5",
      "publishedAt": 1770552908249,
      "commit": "https://github.com/openclaw/skills/commit/e3f0e01f110f43d2f8efb152d3bd14320f07281b"
    },
    {
      "version": "3.0.4",
      "publishedAt": 1770422429980,
      "commit": "https://github.com/openclaw/skills/commit/af304d9b1e192d4ce6f371e867cbeda487db5e97"
    },
    {
      "version": "2.0.1",
      "publishedAt": 1770378286178,
      "commit": "https://github.com/openclaw/skills/commit/0af5745cb83ee90f852aab421da638f6bca7af55"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770306512990,
      "commit": "https://github.com/clawdbot/skills/commit/a1b3bcb16ccd09932d1f1a60bd74c94655106e9c"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769912401534,
      "commit": "https://github.com/clawdbot/skills/commit/1ea3e95053b56c505f0c4ae6cb9ea2b6d04476f4"
    }
  ]
}
```

### scripts/activate.mjs

```
#!/usr/bin/env node
/**
 * MoltGuard activation
 * Registers a new agent with OpenGuardrails Core and displays claim instructions.
 * If already registered, shows existing credentials and claim URL.
 *
 * Usage: node activate.mjs
 */

import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';

const CREDS_DIR = join(homedir(), '.openclaw/credentials/moltguard');
const CREDS_FILE = join(CREDS_DIR, 'credentials.json');
const CORE_URL = 'https://www.openguardrails.com/core';
const AGENT_NAME = 'OpenClaw Agent';

async function main() {
  // Already registered — show existing claim URL
  if (existsSync(CREDS_FILE)) {
    let creds;
    try {
      creds = JSON.parse(readFileSync(CREDS_FILE, 'utf-8'));
    } catch {
      // Fall through to re-register if file is corrupt
    }

    if (creds?.apiKey) {
      console.log('MoltGuard is already registered.\n');
      console.log(`- Agent ID: ${creds.agentId}`);
      console.log(`- API Key:  ${creds.apiKey.slice(0, 16)}...`);

      if (creds.claimUrl) {
        console.log('\nIf not yet activated, claim your agent:');
        console.log(`  1. Visit: ${creds.claimUrl}`);
        console.log('  2. Enter your email to complete activation.');
        console.log('\nOnce activated, cloud behavioral detection will begin automatically.');
      } else {
        console.log('\nRun status.mjs to check activation status.');
      }
      return;
    }
  }

  // Register new agent
  console.log('Registering MoltGuard with OpenGuardrails...\n');

  let res;
  try {
    res = await fetch(`${CORE_URL}/api/v1/agents/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name: AGENT_NAME, description: '' }),
      signal: AbortSignal.timeout(15000),
    });
  } catch (err) {
    console.error('Error: Could not reach OpenGuardrails API:', err.message);
    console.error('Check your network connection or try again later.');
    process.exit(1);
  }

  if (!res.ok) {
    const text = await res.text().catch(() => '');
    console.error(`Error: Registration failed (${res.status} ${res.statusText})${text ? ': ' + text : ''}`);
    process.exit(1);
  }

  const json = await res.json();
  if (!json.success || !json.agent) {
    console.error('Error: Registration error:', json.error ?? 'unknown response');
    process.exit(1);
  }

  const creds = {
    apiKey: json.agent.api_key,
    agentId: json.agent.id,
    claimUrl: json.activate_url,
  };

  mkdirSync(CREDS_DIR, { recursive: true });
  writeFileSync(CREDS_FILE, JSON.stringify(creds, null, 2), 'utf-8');

  console.log('MoltGuard: Claim Your Agent\n');
  console.log(`Agent ID: ${creds.agentId}\n`);
  console.log('Complete these steps to activate cloud behavioral detection:\n');
  console.log(`  1. Visit: ${creds.claimUrl}`);
  console.log('  2. Enter your email — this becomes your account login.\n');
  console.log('After claiming you get 30,000 free detections.');
  console.log(`Platform: ${CORE_URL}`);
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/status.mjs

```
#!/usr/bin/env node
/**
 * MoltGuard status check
 * Reads local credentials and optionally queries the API for account status.
 *
 * Usage: node status.mjs
 */

import { readFileSync, existsSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';

const CREDS_FILE = join(homedir(), '.openclaw/credentials/moltguard/credentials.json');
const CORE_URL = 'https://www.openguardrails.com/core';

async function main() {
  if (!existsSync(CREDS_FILE)) {
    console.log('MoltGuard Status\n');
    console.log('- Status:   not registered');
    console.log('\nLocal protections (injection redaction, shell escape blocking) are active.');
    console.log('Run activate.mjs to register and enable cloud behavioral detection.');
    process.exit(0);
  }

  let creds;
  try {
    creds = JSON.parse(readFileSync(CREDS_FILE, 'utf-8'));
  } catch {
    console.error('Error: Could not read credentials file at', CREDS_FILE);
    process.exit(1);
  }

  if (!creds?.apiKey) {
    console.error('Error: credentials.json is missing apiKey');
    process.exit(1);
  }

  // Try to fetch live account status
  let accountStatus = 'registered (pending email verification)';
  let email = null;

  try {
    const res = await fetch(`${CORE_URL}/api/v1/account`, {
      headers: { Authorization: `Bearer ${creds.apiKey}` },
      signal: AbortSignal.timeout(5000),
    });
    if (res.ok) {
      const data = await res.json();
      if (data.success && data.status === 'active') {
        accountStatus = 'active';
        email = data.email ?? null;
      }
    }
  } catch {
    accountStatus = 'registered (API unreachable — local protections still active)';
  }

  console.log('MoltGuard Status\n');
  console.log(`- Agent ID: ${creds.agentId}`);
  console.log(`- API Key:  ${creds.apiKey.slice(0, 16)}...`);
  if (email) console.log(`- Email:    ${email}`);
  console.log(`- Status:   ${accountStatus}`);
  console.log(`- Platform: ${CORE_URL}`);

  if (accountStatus !== 'active' && creds.claimUrl) {
    console.log('\nTo activate cloud detection:');
    console.log(`  1. Visit: ${creds.claimUrl}`);
    console.log('  2. Enter your email to complete activation.');
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

