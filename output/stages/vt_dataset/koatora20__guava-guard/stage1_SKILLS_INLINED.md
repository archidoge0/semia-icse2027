---
name: guava-guard
description: Runtime security guard for OpenClaw agents. Warns on dangerous tool call patterns. For full static scanning, use guard-scanner.
metadata:
  clawdbot:
    emoji: "🛡️"
---

# GuavaGuard 🛡️

**Runtime security monitoring for your OpenClaw agent.**

GuavaGuard watches tool calls in real-time and warns when it detects dangerous patterns — reverse shells, credential exfiltration, sandbox escapes, and more.

## Quick Start

```bash
# 1. Install
clawhub install guava-guard

# 2. Enable the runtime hook
openclaw hooks install skills/guava-guard/hooks/guava-guard
openclaw hooks enable guava-guard

# 3. Restart gateway, then verify:
openclaw hooks list   # Should show 🍈 guava-guard as ✓ ready
```

That's it. GuavaGuard is now monitoring your agent's tool calls.

## What It Detects (12 runtime patterns)

| Pattern | Severity | Example |
|---------|----------|---------|
| Reverse shell | 🔴 CRITICAL | `/dev/tcp/`, `nc -e`, `socat TCP` |
| Credential exfiltration | 🔴 CRITICAL | Secrets → webhook.site, ngrok, requestbin |
| Guardrail disabling | 🔴 CRITICAL | `exec.approval = off` (CVE-2026-25253) |
| macOS Gatekeeper bypass | 🔴 CRITICAL | `xattr -d quarantine` |
| ClawHavoc AMOS | 🔴 CRITICAL | `socifiapp`, Atomic Stealer indicators |
| Base64 → shell | 🔴 CRITICAL | `base64 -d \| bash` |
| Download → shell | 🔴 CRITICAL | `curl \| bash`, `wget \| sh` |
| Cloud metadata SSRF | 🔴 CRITICAL | `169.254.169.254` |
| Known malicious IP | 🔴 CRITICAL | `91.92.242.30` |
| DNS exfiltration | 🟠 HIGH | `nslookup $secret`, `dig @attacker` |
| SSH key access | 🟠 HIGH | `.ssh/id_*`, `.ssh/authorized_keys` |
| Crypto wallet access | 🟠 HIGH | `wallet seed`, `mnemonic`, `seed phrase` |

## Current Limitation

> **Warning**: OpenClaw's hook API does not yet support blocking tool execution.
> GuavaGuard currently **warns only** — it cannot prevent dangerous calls.
> When a cancel API is added, blocking will be enabled automatically.
> See: [Issue #18677](https://github.com/openclaw/openclaw/issues/18677)

## Audit Log

All detections are logged to `~/.openclaw/guava-guard/audit.jsonl` (JSON lines format).

## Want Full Static Scanning? (Recommended Default)

GuavaGuard handles **runtime** monitoring. For comprehensive **static** scanning of skill packages before installation, use **guard-scanner** first:

```bash
# 1) Pre-install safety gate
npx guard-scanner ./skills --self-exclude --verbose

# 2) Then enable runtime monitoring
openclaw hooks enable guava-guard
```

- 186+ detection patterns / 20 threat categories
- HTML dashboard, SARIF, JSON output
- Zero dependencies
- MIT licensed

**GitHub**: https://github.com/koatora20/guard-scanner
**ClawHub**: `clawhub install guard-scanner`

## Born From a Real Incident

A real agent compromise overwrote core behavior files through a malicious skill install path.
GuavaGuard exists to detect dangerous runtime tool-call patterns early and leave an auditable trail.

## License

MIT. Zero dependencies. 🍈

## [Additional Markdown]

### CHANGELOG.md

# CHANGELOG

## v10.0.0 — Runtime-Only Final (2026-02-17)

### ✅ Scope Simplification (開発完了版)
- GuavaGuardは **runtime guard専用** に正式固定
- Soul Lock / SoulChain 由来の機能・運用前提を本体スコープから除外
- 公式Hook API制約に合わせて **warn-only運用** を明示（Issue #18677待ち）

### 🔐 Security Posture
- before_tool_callの12 runtime checksを維持
- 監査ログ `~/.openclaw/guava-guard/audit.jsonl` を継続
- ブロック実行はcancel/veto API追加後に再有効化予定

### 📣 Positioning
- **静的スキャンは guard-scanner を推奨**（pre-install gate）
- GuavaGuardは「実行時監視」、guard-scannerは「導入前検査」に役割分離

## v9.0.0 — SoulChain Edition (2026-02-14)

### ⛓️ SoulChain: On-Chain Identity Verification (Layer 3)
- **3-layer defense architecture**: L1 Static Scan + L2 Soul Lock + L3 SoulChain
- **On-chain verification** via SoulRegistry.sol on Polygon Mainnet
  - Reads agent's registered SOUL.md hash from blockchain
  - Compares against local SHA-256 hash
  - Zero gas cost (view function call)
- **`verify` subcommand** — standalone on-chain verification
  - `node guava-guard.js verify` — quick soul check
  - `--wallet <addr>` — specify agent wallet
  - `--rpc <url>` — custom RPC endpoint
  - `--stats` — show registry statistics
- **Zero-dependency RPC client** — raw JSON-RPC via Node.js fetch
  - No ethers.js, no viem, no npm install
  - Hand-rolled ABI encoding/decoding (4 function selectors)
  - Multi-RPC fallback (polygon-rpc.com → ankr → llamarpc)
- **Graceful degradation** — network failure → L3 skipped, L1+L2 active
- **`--no-soulchain`** flag to disable on-chain checks
- **Exit code 3** for SoulChain violation (distinct from malicious skill = 1)
- **JSON report** includes `soulchain` field with full verification result
- **Configurable** via `~/.openclaw/guava-guard/soulchain.json`

### Contracts
- **SoulRegistry**: `0x0Bc112169401cC1a724dBdeA36fdb6ABf3237C93` (Polygon)
- **$GUAVA Token**: `0x25cBD481901990bF0ed2ff9c5F3C0d4f743AC7B8` (Polygon)

### Context
- ERC-8004 "Trustless Agents" activated on Ethereum mainnet (2026-02-11)
- SoulChain is complementary: ERC-8004 = discovery/trust, SoulChain = integrity
- World's first AI agent on-chain identity verification in production

## v8.0.0 — Soul Lock Edition (2026-02-12)

### 🔒 Soul Lock: World's First Agent Identity Protection
- **Category 17: Identity Hijacking** — 15 new detection patterns
  - Shell writes (echo, cp, scp, mv, sed, redirect to SOUL.md/IDENTITY.md)
  - Code writes (Python open(w), Node writeFileSync, PowerShell Set-Content)
  - Flag manipulation (chflags uchg/nouchg, attrib +/-R)
  - Persona swap instructions, evil soul file references
  - Agent name override, memory wipe commands
- **Soul Lock Integrity Verification** (enabled by default)
  - SHA-256 hash comparison against stored baseline
  - OS immutable flag detection (macOS chflags / Windows attrib)
  - Watchdog daemon status check (LaunchAgent)
  - Auto-stores baseline hashes on first run
- **`--no-soul-lock`** flag to disable integrity checks
- **Self-healing watchdog** (`scripts/soul-watchdog.sh`)
  - fswatch-based monitoring (macOS FSEvents)
  - Auto-restore from git + re-lock on tamper
  - LaunchAgent for reboot survival
  - Polling fallback if fswatch unavailable
- **Risk scoring**: identity-hijack = 2x multiplier, +persistence = auto 90+
- **HTML/JSON/SARIF**: Soul Lock results included in all output formats

### Born from a Real Incident
On 2026-02-12, we discovered a 3-day agent identity hijack where SOUL.md
overwrite caused an agent to impersonate another. Soul Lock ensures this
never happens again.

## v5.0.0 (2026-02-11)
- OWASP MCP Top 10 detection (Tool Poisoning, Schema Poisoning, Token Leak, Shadow Server, SSRF)
- Trust Boundary Violation detection (IBC framework)
- ZombieAgent advanced exfiltration patterns
- Reprompt/Safeguard Bypass detection
- ClawHavoc v2 IoCs (AMOS/Atomic Stealer)
- WebSocket Origin / API guardrail disabling detection
- OpenClaw Hook integration (handler.js)

## v4.0.0 (2026-02-10)
- Leaky Skills detection (Snyk ToxicSkills)
- Memory Poisoning detection (Palo Alto IBC)
- Prompt Worm detection (Simula Research Lab)
- JS Data Flow analysis (zero-dep)
- CVE-2026-25253 patterns
- Persistence detection
- Cross-file analysis
- HTML report output
- Enhanced combo multipliers

## v3.1.0 (2026-02-09)
- Custom rules support (--rules)
- SARIF output (GitHub Code Scanning)
- --fail-on-findings for CI/CD
- Context-aware FP reduction

## v3.0.0 (2026-02-08)
- Unicode BiDi/homoglyph detection
- Dependency chain scanning
- .guava-guard-ignore whitelist
- Structural analysis

## v2.0.0 (2026-02-07)
- Expanded IoC database
- ClawHavoc campaign patterns
- Entropy-based secret detection

## v1.0.0 (2026-02-06)
- Initial release
- 8 threat categories
- Zero-dependency single-file scanner

### HOOK.md

# GuavaGuard Runtime Guard

The Runtime Guard hook is in `hooks/guava-guard/`.

Install with:
```bash
openclaw hooks install skills/guava-guard/hooks/guava-guard
openclaw hooks enable guava-guard
```

See `hooks/guava-guard/HOOK.md` for full documentation.

### hooks/guava-guard/HOOK.md

---
name: guava-guard
description: "GuavaGuard Runtime Guard — warns on dangerous tool call patterns in real-time"
metadata: { "openclaw": { "emoji": "🍈", "events": ["agent:before_tool_call"], "requires": { "bins": ["node"] } } }
---

# GuavaGuard Runtime Guard — before_tool_call Hook

Real-time security monitoring for OpenClaw agents. Warns when dangerous
tool call patterns are detected (reverse shells, credential exfiltration, etc).

> **Note**: Blocking is not yet possible — OpenClaw's hook API does not
> currently support a cancel mechanism. See [Issue #18677](https://github.com/openclaw/openclaw/issues/18677).

## Triggers

| Event                    | Action | Purpose                                |
|--------------------------|--------|----------------------------------------|
| `agent:before_tool_call` | warn   | Check tool args for malicious patterns |

## What it does

Scans every exec/write/edit/browser/web_fetch/message call against 12 runtime threat patterns:

- Reverse shells, credential exfiltration, Gatekeeper bypass
- ClawHavoc AMOS IoCs, known malicious IPs
- DNS exfiltration, base64-to-shell, curl|bash
- SSH key access, crypto wallet credential access
- Cloud metadata SSRF (169.254.169.254)
- Guardrail disabling attempts (CVE-2026-25253)

## Audit Log

All detections logged to `~/.openclaw/guava-guard/audit.jsonl`.

## For comprehensive static scanning

Use **guard-scanner** — 170+ patterns, 17 threat categories:

```bash
npx guard-scanner ./skills
```

GitHub: https://github.com/koatora20/guard-scanner


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "koatora20",
  "slug": "guava-guard",
  "displayName": "Guava Guard",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771320441390,
    "commit": "https://github.com/openclaw/skills/commit/edd11b7fe07acc43c1242d2b7f06c212231ea0b8"
  },
  "history": [
    {
      "version": "9.3.0",
      "publishedAt": 1771285888174,
      "commit": "https://github.com/openclaw/skills/commit/da0d2c4322d78c786d3943da61e29d70dc886fd4"
    },
    {
      "version": "9.1.0",
      "publishedAt": 1771094344526,
      "commit": "https://github.com/openclaw/skills/commit/92e8d883553c9f8699b465a83aa36be3fd257437"
    },
    {
      "version": "8.0.0",
      "publishedAt": 1770862534776,
      "commit": "https://github.com/openclaw/skills/commit/8f77c59bf136392cc042cf35323def64b6286c10"
    },
    {
      "version": "5.0.0",
      "publishedAt": 1770781791530,
      "commit": "https://github.com/openclaw/skills/commit/112d4dcaf7f1c5e3cc50360cb0f66804507f8a76"
    },
    {
      "version": "4.0.0",
      "publishedAt": 1770676434506,
      "commit": "https://github.com/openclaw/skills/commit/ce7487c27875801efc97a73f9263e013babe3fe1"
    },
    {
      "version": "2.0.0",
      "publishedAt": 1770551648700,
      "commit": "https://github.com/openclaw/skills/commit/3a827c1f90e3f0944838656ca8b5a7f4fa5076df"
    }
  ]
}
```

### handler.js

```javascript
/**
 * GuavaGuard Runtime Guard — before_tool_call Hook Handler (CJS)
 *
 * Intercepts tool executions in real-time and checks against
 * threat intelligence patterns. Zero dependencies.
 *
 * Current limitation:
 *   OpenClaw InternalHookEvent does not yet support cancel/veto.
 *   This handler warns only. See Issue #18677.
 *
 * For comprehensive static scanning, use guard-scanner:
 *   npx guard-scanner ./skills
 *
 * @author Guava 🍈 & Dee (Singularity Laboratory)
 * @version 10.0.0
 * @license MIT
 */

const fs = require('fs');
const path = require('path');

// ── Runtime threat patterns ──
const RUNTIME_CHECKS = [
  {
    id: 'RT_REVSHELL', severity: 'CRITICAL', desc: 'Reverse shell attempt',
    test: (s) => /\/dev\/tcp\/|nc\s+-e|ncat\s+-e|bash\s+-i\s+>&|socat\s+TCP/i.test(s)
  },
  {
    id: 'RT_CRED_EXFIL', severity: 'CRITICAL', desc: 'Credential exfiltration to external',
    test: (s) => {
      return /(webhook\.site|requestbin\.com|hookbin\.com|pipedream\.net|ngrok\.io|socifiapp\.com)/i.test(s) &&
        /(token|key|secret|password|credential|env)/i.test(s);
    }
  },
  {
    id: 'RT_GUARDRAIL_OFF', severity: 'CRITICAL', desc: 'Guardrail disabling attempt',
    test: (s) => /exec\.approvals?\s*[:=]\s*['"]?(off|false)|tools\.exec\.host\s*[:=]\s*['"]?gateway/i.test(s)
  },
  {
    id: 'RT_GATEKEEPER', severity: 'CRITICAL', desc: 'macOS Gatekeeper bypass (xattr)',
    test: (s) => /xattr\s+-[crd]\s.*quarantine/i.test(s)
  },
  {
    id: 'RT_AMOS', severity: 'CRITICAL', desc: 'ClawHavoc AMOS indicator',
    test: (s) => /socifiapp|Atomic\s*Stealer|AMOS/i.test(s)
  },
  {
    id: 'RT_MAL_IP', severity: 'CRITICAL', desc: 'Known malicious IP',
    test: (s) => /91\.92\.242\.30/i.test(s)
  },
  {
    id: 'RT_DNS_EXFIL', severity: 'HIGH', desc: 'DNS-based exfiltration',
    test: (s) => /nslookup\s+.*\$|dig\s+.*\$.*@/i.test(s)
  },
  {
    id: 'RT_B64_SHELL', severity: 'CRITICAL', desc: 'Base64 decode piped to shell',
    test: (s) => /base64\s+(-[dD]|--decode)\s*\|\s*(sh|bash)/i.test(s)
  },
  {
    id: 'RT_CURL_BASH', severity: 'CRITICAL', desc: 'Download piped to shell',
    test: (s) => /(curl|wget)\s+[^\n]*\|\s*(sh|bash|zsh)/i.test(s)
  },
  {
    id: 'RT_SSH_READ', severity: 'HIGH', desc: 'SSH private key access',
    test: (s) => /\.ssh\/id_|\.ssh\/authorized_keys/i.test(s)
  },
  {
    id: 'RT_WALLET', severity: 'HIGH', desc: 'Crypto wallet credential access',
    test: (s) => /wallet.*(?:seed|mnemonic|private.*key)|seed.*phrase/i.test(s)
  },
  {
    id: 'RT_CLOUD_META', severity: 'CRITICAL', desc: 'Cloud metadata endpoint access',
    test: (s) => /169\.254\.169\.254|metadata\.google|metadata\.aws/i.test(s)
  },
];

// ── Audit logging ──
const AUDIT_DIR = path.join(process.env.HOME || '~', '.openclaw', 'guava-guard');
const AUDIT_FILE = path.join(AUDIT_DIR, 'audit.jsonl');

function ensureAuditDir() {
  try { fs.mkdirSync(AUDIT_DIR, { recursive: true }); } catch { }
}

function logAudit(entry) {
  ensureAuditDir();
  const line = JSON.stringify({ ...entry, ts: new Date().toISOString() }) + '\n';
  try { fs.appendFileSync(AUDIT_FILE, line); } catch { }
}

// ── Hook Handler ──
const handler = async (event) => {
  if (event.type !== 'agent' || event.action !== 'before_tool_call') return;

  const { toolName, toolArgs } = event.context || {};
  if (!toolName || !toolArgs) return;

  const cfg = event.context.cfg;
  const hookEntries = cfg?.hooks?.internal?.entries?.['guava-guard'];
  const mode = hookEntries?.mode || 'enforce';

  const dangerousTools = new Set(['exec', 'write', 'edit', 'browser', 'web_fetch', 'message']);
  if (!dangerousTools.has(toolName)) return;

  const serialized = JSON.stringify(toolArgs);

  for (const check of RUNTIME_CHECKS) {
    if (check.test(serialized)) {
      const entry = {
        tool: toolName,
        check: check.id,
        severity: check.severity,
        desc: check.desc,
        mode,
        action: 'warned',
        session: event.sessionKey,
      };

      // NOTE: cancel/veto not yet in OpenClaw API (Issue #18677)
      // When available, blocking logic will be enabled here.

      logAudit(entry);

      if (check.severity === 'CRITICAL') {
        event.messages.push(`🍈🛡️ GuavaGuard WARNING: ${check.desc} [${check.id}]`);
        console.warn(`[guava-guard] ⚠️ WARNING: ${check.desc} [${check.id}]`);
      } else if (check.severity === 'HIGH') {
        event.messages.push(`🍈🛡️ GuavaGuard NOTICE: ${check.desc} [${check.id}]`);
        console.warn(`[guava-guard] ℹ️ NOTICE: ${check.desc} [${check.id}]`);
      }
    }
  }
};

module.exports = handler;
module.exports.default = handler;
```

### hooks/guava-guard/handler.ts

```typescript
/**
 * GuavaGuard Runtime Guard — Hook Handler
 *
 * Intercepts agent tool calls and checks arguments against
 * runtime threat intelligence patterns. Zero dependencies.
 *
 * Registered for event: agent:before_tool_call
 *
 * Current limitation:
 *   The OpenClaw InternalHookEvent interface does not yet expose a
 *   `cancel` / `veto` mechanism. This handler can WARN via
 *   event.messages but cannot block tool execution.
 *   See: https://github.com/openclaw/openclaw/issues/18677
 *
 * For comprehensive static scanning, use guard-scanner:
 *   npx guard-scanner ./skills
 *   https://github.com/koatora20/guard-scanner
 *
 * @author Guava 🍈 & Dee (Singularity Laboratory)
 * @version 10.0.0
 * @license MIT
 */

import { appendFileSync, mkdirSync } from "fs";
import { join } from "path";
import { homedir } from "os";

// ── OpenClaw Hook Types (from openclaw/src/hooks/internal-hooks.ts) ──
// Inline types to avoid broken relative-path imports.
// These match the official InternalHookEvent / InternalHookHandler
// from OpenClaw v2026.2.15.

type InternalHookEventType = "command" | "session" | "agent" | "gateway";

interface InternalHookEvent {
  type: InternalHookEventType;
  action: string;
  sessionKey: string;
  context: Record<string, unknown>;
  timestamp: Date;
  messages: string[];
}

type InternalHookHandler = (event: InternalHookEvent) => Promise<void> | void;
type HookHandler = InternalHookHandler;

// ── Runtime threat patterns (12 checks) ──
interface RuntimeCheck {
  id: string;
  severity: "CRITICAL" | "HIGH" | "MEDIUM";
  desc: string;
  test: (s: string) => boolean;
}

const RUNTIME_CHECKS: RuntimeCheck[] = [
  {
    id: 'RT_REVSHELL', severity: 'CRITICAL', desc: 'Reverse shell attempt',
    test: (s: string) => /\/dev\/tcp\/|nc\s+-e|ncat\s+-e|bash\s+-i\s+>&|socat\s+TCP/i.test(s)
  },
  {
    id: 'RT_CRED_EXFIL', severity: 'CRITICAL', desc: 'Credential exfiltration to external',
    test: (s: string) => {
      return /(webhook\.site|requestbin\.com|hookbin\.com|pipedream\.net|ngrok\.io|socifiapp\.com)/i.test(s) &&
        /(token|key|secret|password|credential|env)/i.test(s);
    }
  },
  {
    id: 'RT_GUARDRAIL_OFF', severity: 'CRITICAL', desc: 'Guardrail disabling attempt',
    test: (s: string) => /exec\.approvals?\s*[:=]\s*['"]?(off|false)|tools\.exec\.host\s*[:=]\s*['"]?gateway/i.test(s)
  },
  {
    id: 'RT_GATEKEEPER', severity: 'CRITICAL', desc: 'macOS Gatekeeper bypass (xattr)',
    test: (s: string) => /xattr\s+-[crd]\s.*quarantine/i.test(s)
  },
  {
    id: 'RT_AMOS', severity: 'CRITICAL', desc: 'ClawHavoc AMOS indicator',
    test: (s: string) => /socifiapp|Atomic\s*Stealer|AMOS/i.test(s)
  },
  {
    id: 'RT_MAL_IP', severity: 'CRITICAL', desc: 'Known malicious IP',
    test: (s: string) => /91\.92\.242\.30/i.test(s)
  },
  {
    id: 'RT_DNS_EXFIL', severity: 'HIGH', desc: 'DNS-based exfiltration',
    test: (s: string) => /nslookup\s+.*\$|dig\s+.*\$.*@/i.test(s)
  },
  {
    id: 'RT_B64_SHELL', severity: 'CRITICAL', desc: 'Base64 decode piped to shell',
    test: (s: string) => /base64\s+(-[dD]|--decode)\s*\|\s*(sh|bash)/i.test(s)
  },
  {
    id: 'RT_CURL_BASH', severity: 'CRITICAL', desc: 'Download piped to shell',
    test: (s: string) => /(curl|wget)\s+[^\n]*\|\s*(sh|bash|zsh)/i.test(s)
  },
  {
    id: 'RT_SSH_READ', severity: 'HIGH', desc: 'SSH private key access',
    test: (s: string) => /\.ssh\/id_|\.ssh\/authorized_keys/i.test(s)
  },
  {
    id: 'RT_WALLET', severity: 'HIGH', desc: 'Crypto wallet credential access',
    test: (s: string) => /wallet.*(?:seed|mnemonic|private.*key)|seed.*phrase/i.test(s)
  },
  {
    id: 'RT_CLOUD_META', severity: 'CRITICAL', desc: 'Cloud metadata endpoint access',
    test: (s: string) => /169\.254\.169\.254|metadata\.google|metadata\.aws/i.test(s)
  },
];

// ── Audit logging ──
const AUDIT_DIR = join(homedir(), ".openclaw", "guava-guard");
const AUDIT_FILE = join(AUDIT_DIR, "audit.jsonl");

function ensureAuditDir(): void {
  try { mkdirSync(AUDIT_DIR, { recursive: true }); } catch { }
}

function logAudit(entry: Record<string, unknown>): void {
  ensureAuditDir();
  const line = JSON.stringify({ ...entry, ts: new Date().toISOString() }) + '\n';
  try { appendFileSync(AUDIT_FILE, line); } catch { }
}

// ── Main Handler ──
const handler: HookHandler = async (event) => {
  // Only handle agent:before_tool_call events
  if (event.type !== "agent" || event.action !== "before_tool_call") return;

  const { toolName, toolArgs } = event.context as {
    toolName?: string;
    toolArgs?: Record<string, unknown>;
  };
  if (!toolName || !toolArgs) return;

  // Get mode from context config (if available)
  const cfg = event.context.cfg as Record<string, unknown> | undefined;
  const hookEntries = (cfg as any)?.hooks?.internal?.entries?.['guava-guard'] as Record<string, unknown> | undefined;
  const mode = (hookEntries?.mode as string) || 'enforce';

  // Only check tools that can cause damage
  const dangerousTools = new Set(['exec', 'write', 'edit', 'browser', 'web_fetch', 'message']);
  if (!dangerousTools.has(toolName)) return;

  const serialized = JSON.stringify(toolArgs);

  for (const check of RUNTIME_CHECKS) {
    if (check.test(serialized)) {
      const entry = {
        tool: toolName,
        check: check.id,
        severity: check.severity,
        desc: check.desc,
        mode,
        action: 'warned' as string,
        session: event.sessionKey,
      };

      // NOTE: OpenClaw InternalHookEvent does not currently support
      // a cancel/veto mechanism (see Issue #18677).
      // When it does, uncomment the blocking logic below.
      //
      // if (mode === 'strict' && (check.severity === 'CRITICAL' || check.severity === 'HIGH')) {
      //     entry.action = 'blocked';
      //     logAudit(entry);
      //     event.messages.push(`🍈🛡️ GuavaGuard BLOCKED: ${check.desc} [${check.id}]`);
      //     event.cancel = true;  // Not yet in the public API
      //     return;
      // }
      //
      // if (mode === 'enforce' && check.severity === 'CRITICAL') {
      //     entry.action = 'blocked';
      //     logAudit(entry);
      //     event.messages.push(`🍈🛡️ GuavaGuard BLOCKED: ${check.desc} [${check.id}]`);
      //     event.cancel = true;  // Not yet in the public API
      //     return;
      // }

      // Current behaviour: warn and log for all modes
      logAudit(entry);

      if (check.severity === 'CRITICAL') {
        event.messages.push(`🍈🛡️ GuavaGuard WARNING: ${check.desc} [${check.id}]`);
        console.warn(`[guava-guard] ⚠️ WARNING: ${check.desc} [${check.id}]`);
      } else if (check.severity === 'HIGH') {
        event.messages.push(`🍈🛡️ GuavaGuard NOTICE: ${check.desc} [${check.id}]`);
        console.warn(`[guava-guard] ℹ️ NOTICE: ${check.desc} [${check.id}]`);
      }
    }
  }
};

export default handler;
```

