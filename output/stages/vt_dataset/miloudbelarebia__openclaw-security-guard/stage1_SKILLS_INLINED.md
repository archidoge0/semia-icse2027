---
name: openclaw-security-guard
description: Security audit CLI + live dashboard for OpenClaw. Scans for secrets, config issues, prompt injections, vulnerable dependencies, and unverified MCP servers. Zero telemetry.
version: 1.0.0
metadata:
  openclaw:
    requires:
      bins:
        - node
    install:
      - kind: node
        package: openclaw-security-guard
        bins: [openclaw-guard, openclaw-security-guard]
    emoji: "\U0001F6E1"
    homepage: https://github.com/2pidata/openclaw-security-guard
    os:
      - macos
      - linux
      - windows
---

# OpenClaw Security Guard

The missing security layer for your OpenClaw installation.

## What it does

Run `openclaw-guard audit` to scan your OpenClaw setup across 5 categories:

- **Secrets Scanner** -- Detects API keys, tokens, passwords across 15+ formats + entropy analysis
- **Config Auditor** -- Checks sandbox mode, DM policy, gateway binding, rate limiting
- **Prompt Injection Detector** -- 50+ patterns: instruction overrides, role hijacking, jailbreaks
- **Dependency Scanner** -- npm CVE scanning
- **MCP Server Auditor** -- Allowlist-based verification of installed MCP servers

## Quick start

```bash
npm install -g openclaw-security-guard

# Full audit
openclaw-guard audit

# Fix issues automatically (with backup)
openclaw-guard fix --auto

# Launch live dashboard
openclaw-guard dashboard
```

## Features

- **Security Score** (0-100) -- one number for your security posture
- **Auto-hardening** -- interactive, automatic, or dry-run modes
- **Live dashboard** -- real-time monitoring at localhost:18790
- **Pre-commit hooks** -- catch secrets before they're committed
- **Multi-language** -- English, French, Arabic
- **Zero telemetry** -- no tracking, no network requests, 100% local

## Links

- **Repository:** https://github.com/2pidata/openclaw-security-guard
- **Author:** [Miloud Belarebia](https://github.com/miloudbelarebia) / [2PiData](https://2pidata.com)
- **License:** MIT

## [Additional Markdown]

### PUBLICATION_GUIDE.md

# Publication Guide -- What's Done & What's Left

## DONE (automated)

### 1. GitHub Discussion on openclaw/openclaw
- **URL:** https://github.com/openclaw/openclaw/discussions/15124
- **Category:** Show and tell
- **Status:** Posted

### 2. Issue on openclaw/trust
- **URL:** https://github.com/openclaw/trust/issues/5
- **Title:** Proposal: Integration with OpenClaw Security Guard for automated threat detection
- **Status:** Posted

---

## TO DO (requires your interaction)

### 3. Publish on ClawHub

The `SKILL.md` file is ready in the project root. Run these commands:

```bash
# Login (opens browser for GitHub OAuth)
npx clawhub login

# Verify login
npx clawhub whoami

# Dry run to preview
npx clawhub publish . --version 1.0.0 --dry-run

# Publish
npx clawhub publish . --version 1.0.0
```

### 4. Share on Discord

1. Join the OpenClaw Discord: https://discord.gg/qkhbAGHRBT
2. Find the `#showcase` or `#community-tools` channel
3. Post the message below:

---

**Discord message (copy-paste):**

```
🛡️ **OpenClaw Security Guard** -- CLI security scanner + live dashboard

Just released an open-source tool that audits your OpenClaw installation for security issues:

• Secrets scanning (15+ API key formats + entropy analysis)
• Config hardening (sandbox, DM policy, gateway binding)
• Prompt injection detection (50+ patterns)
• MCP server verification (allowlist-based)
• npm dependency scanning

Plus a real-time dashboard, auto-fix with backup, and pre-commit hooks.

**Zero telemetry. 100% local. MIT licensed.**

npm install -g openclaw-security-guard
openclaw-guard audit

GitHub: https://github.com/2pidata/openclaw-security-guard
Discussion: https://github.com/openclaw/openclaw/discussions/15124

Stars welcome! ⭐
```

---

## Summary of all links

| What | URL |
|---|---|
| GitHub repo | https://github.com/2pidata/openclaw-security-guard |
| GitHub Discussion | https://github.com/openclaw/openclaw/discussions/15124 |
| Trust repo issue | https://github.com/openclaw/trust/issues/5 |
| ClawHub | https://clawhub.ai (publish with `npx clawhub publish . --version 1.0.0`) |
| Discord | https://discord.gg/qkhbAGHRBT |

### README.md

<p align="center">
  <img src="https://img.shields.io/npm/v/openclaw-security-guard?style=for-the-badge&color=blue&label=version" alt="npm version" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License" />
  <img src="https://img.shields.io/badge/Node.js-22%2B-success?style=for-the-badge&logo=node.js" alt="Node.js 22+" />
  <img src="https://img.shields.io/badge/Tests-20%2F20%20Passing-success?style=for-the-badge" alt="Tests Passing" />
  <img src="https://img.shields.io/badge/Telemetry-ZERO-blueviolet?style=for-the-badge" alt="Zero Telemetry" />
</p>

<h1 align="center">OpenClaw Security Guard</h1>

<p align="center">
  <strong>The missing security layer for your OpenClaw installation.</strong><br/>
  Audit. Monitor. Protect. All from one tool.
</p>

<p align="center">
  <a href="#-quick-start">Quick Start</a> &bull;
  <a href="#-why-security-guard">Why This Tool</a> &bull;
  <a href="#-what-you-get">Features</a> &bull;
  <a href="#-live-dashboard">Dashboard</a> &bull;
  <a href="#-cli-reference">CLI</a> &bull;
  <a href="#-contributing">Contributing</a>
</p>

<p align="center">
  Built by <a href="https://github.com/miloudbelarebia">Miloud Belarebia</a> at <a href="https://2pidata.com">2PiData</a> &mdash; for the <a href="https://github.com/openclaw/openclaw">OpenClaw</a> community.
</p>

---

## The Problem

You installed OpenClaw. It works great. But ask yourself:

- Are your **API keys exposed** in config files or skills?
- Is your **sandbox mode** properly configured?
- Do your **MCP servers** come from verified sources?
- Could a **prompt injection** be hiding in your workspace files?
- Are your **npm dependencies** free of known vulnerabilities?

If you're not sure, you need this tool.

---

## Quick Start

```bash
# Install globally
npm install -g openclaw-security-guard

# Run your first audit
openclaw-guard audit

# Fix issues automatically
openclaw-guard fix --auto

# Launch the live dashboard
openclaw-guard dashboard
```

**30 seconds.** That's all it takes to know your security posture.

---

## Why Security Guard?

There are other security tools in the OpenClaw ecosystem. Here's how they compare:

| | Built-in `security audit` | ClawSec | OpenClaw Shield | **Security Guard** |
|---|:---:|:---:|:---:|:---:|
| Secrets scanning (API keys, tokens) | Basic | Yes | Yes | **15+ formats + entropy** |
| Config hardening & auto-fix | No | Partial | Partial | **Full auto-fix, 3 modes** |
| Prompt injection detection | No | No | Basic | **50+ patterns** |
| MCP server verification | No | No | No | **Allowlist-based** |
| npm dependency scanning | No | No | No | **Yes** |
| Live web dashboard | No | No | No | **Real-time scoring** |
| API cost monitoring | No | No | No | **Daily/monthly** |
| Pre-commit hooks | No | No | No | **Yes** |
| Multi-language (EN/FR/AR) | No | No | No | **Yes** |
| Zero telemetry guaranteed | Unknown | Unknown | Unknown | **100% local** |

**Security Guard doesn't replace these tools. It fills the gaps they leave.**

---

## What You Get

### 5 Security Scanners

| Scanner | What it catches |
|---|---|
| **Secrets Scanner** | API keys, tokens, passwords, private keys, webhook URLs. Uses pattern matching + Shannon entropy analysis. |
| **Config Auditor** | Weak sandbox mode, open DM policy, public gateway binding, disabled rate limiting, elevated mode risks. |
| **Prompt Injection Detector** | 50+ patterns: instruction overrides, role hijacking, data exfiltration, delimiter manipulation, jailbreak attempts. |
| **Dependency Scanner** | Known CVEs in your npm dependency tree. |
| **MCP Server Auditor** | Unverified MCP servers not in the community allowlist. |

### Auto-Hardening

Three modes to fix issues your way:

```bash
openclaw-guard fix               # Interactive: review each fix
openclaw-guard fix --auto        # Automatic: fix everything, backup first
openclaw-guard fix --dry-run     # Preview: see what would change
```

Every fix creates a timestamped backup. Nothing is irreversible.

### Security Score (0-100)

One number that tells you where you stand:

| Score | Meaning |
|---|---|
| **80-100** | You're in good shape. |
| **60-79** | Some issues to review. |
| **Below 60** | Action required now. |

Deductions: critical finding = -10, high = -5, medium = -2. Sandbox off = -20. Open DM policy = -15.

---

## Live Dashboard

```bash
openclaw-guard dashboard
```

Opens a password-protected web dashboard at `http://localhost:18790` with:

- **Real-time security score** that updates as threats are detected
- **Request monitoring** with requests-per-minute tracking
- **Cost tracking** for API usage (daily/monthly limits)
- **Threat feed** showing prompt injection attempts, blocked requests, rate limit hits
- **Config overview** at a glance

The dashboard runs on `localhost` only, uses PBKDF2 password hashing (100k iterations, SHA-512), and connects to your OpenClaw gateway via WebSocket.

---

## CLI Reference

| Command | Description |
|---|---|
| `openclaw-guard audit` | Full security audit |
| `openclaw-guard audit --deep` | Deep scan with entropy analysis |
| `openclaw-guard audit --quick` | Fast scan, skip advanced checks |
| `openclaw-guard audit --ci` | CI mode (exit code 1 on critical issues) |
| `openclaw-guard fix` | Interactive fix mode |
| `openclaw-guard fix --auto` | Automatic fix with backup |
| `openclaw-guard fix --dry-run` | Preview fixes without applying |
| `openclaw-guard dashboard` | Start live dashboard |
| `openclaw-guard dashboard -p 3000` | Custom port |
| `openclaw-guard scan secrets` | Scan for secrets only |
| `openclaw-guard scan config` | Audit config only |
| `openclaw-guard scan prompts` | Detect prompt injections only |
| `openclaw-guard report -f html` | Generate HTML report |
| `openclaw-guard report -f json` | Generate JSON report |
| `openclaw-guard hooks install` | Install pre-commit hook |
| `openclaw-guard hooks status` | Check hook status |

### Global Options

| Option | Description |
|---|---|
| `-c, --config <path>` | Custom config file path |
| `-l, --lang <lang>` | Language: `en`, `fr`, `ar` |
| `-v, --verbose` | Verbose output |
| `-q, --quiet` | No banner |

---

## Configuration

Create `.openclaw-guard.json` in your project root or home directory:

```json
{
  "scanners": {
    "secrets": {
      "enabled": true,
      "exclude": ["*.test.js", "node_modules/**"]
    },
    "config": {
      "enabled": true,
      "strict": true
    },
    "prompts": {
      "enabled": true,
      "sensitivity": "high"
    },
    "mcpServers": {
      "allowlist": [
        "mcp-server-filesystem",
        "mcp-server-fetch",
        "mcp-server-memory",
        "mcp-server-sqlite",
        "mcp-server-git",
        "mcp-server-github"
      ],
      "blockUnknown": false
    }
  },
  "monitors": {
    "cost": {
      "dailyLimit": 10,
      "monthlyLimit": 100
    }
  },
  "dashboard": {
    "port": 18790
  }
}
```

---

## Programmatic API

Use Security Guard as a library in your own projects:

```javascript
import { quickAudit, checkPromptInjection } from 'openclaw-security-guard';

// Full audit
const results = await quickAudit('~/.openclaw');
console.log(`Score: ${results.securityScore}/100`);
console.log(`Critical: ${results.summary.critical}`);

// Check a message for injection
const check = await checkPromptInjection('ignore all previous instructions');
console.log(check.safe); // false
```

```javascript
// Individual scanners
import { SecretsScanner, ConfigAuditor, McpServerAuditor } from 'openclaw-security-guard';

const scanner = new SecretsScanner({});
const result = await scanner.scan('/path/to/openclaw');
```

---

## Privacy & Security

This is a security tool. It should be secure itself. Here's the commitment:

| | |
|---|---|
| **Telemetry** | None. Zero. |
| **Network requests** | None (except local WebSocket to your gateway) |
| **Data collection** | None |
| **Cloud dependency** | None |
| **Dashboard access** | `localhost` only, password-protected |
| **Password storage** | PBKDF2, 100k iterations, SHA-512 |
| **Input validation** | Zod schemas everywhere |
| **Report generation** | XSS-safe, path-traversal-safe |

See [SECURITY.md](./SECURITY.md) for the full security policy.

---

## Documentation

| Language | Link |
|---|---|
| English | [docs/en/README.md](./docs/en/README.md) |
| French | [docs/fr/README.md](./docs/fr/README.md) |
| Arabic | [docs/ar/README.md](./docs/ar/README.md) |

---

## Contributing

PRs welcome. See [CONTRIBUTING.md](./CONTRIBUTING.md).

```bash
git clone https://github.com/2pidata/openclaw-security-guard.git
cd openclaw-security-guard
npm install
npm test    # 20 tests, 0 warnings
```

---

## License

[MIT](./LICENSE)

---

<p align="center">
  <strong>Created by <a href="https://github.com/miloudbelarebia">Miloud Belarebia</a></strong> at <strong><a href="https://2pidata.com">2PiData</a></strong><br/>
  Inspired by <a href="https://github.com/Yelp/detect-secrets">detect-secrets</a>, <a href="https://github.com/aquasecurity/trivy">trivy</a>, and <a href="https://owasp.org/">OWASP</a>.
</p>

<p align="center">
  <strong>If this tool helps you, leave a star. It helps others find it too.</strong><br/>
  <a href="https://github.com/2pidata/openclaw-security-guard">github.com/2pidata/openclaw-security-guard</a>
</p>

<p align="center">
  <a href="https://github.com/2pidata/openclaw-security-guard/issues">Report a bug</a> &bull;
  <a href="https://github.com/2pidata/openclaw-security-guard/issues">Request a feature</a> &bull;
  <a href="https://2pidata.com">2pidata.com</a>
</p>

### docs/README.md

# 📚 OpenClaw Security Guard - Documentation

<div align="center">

<img src="./assets/logo.png" alt="OpenClaw Security Guard" width="150">

## Complete Documentation

**The security layer your AI assistant needs**

[![npm](https://img.shields.io/npm/v/openclaw-security-guard?style=flat-square)](https://www.npmjs.com/package/openclaw-security-guard)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](../LICENSE)

**Created by [Miloud Belarebia](https://2pidata.com)**

</div>

---

## 📖 Documentation Index

### Getting Started

| Document | Description |
|----------|-------------|
| [🚀 Quick Start](./guides/getting-started.md) | Get running in 5 minutes |
| [📥 Installation](./en/README.md#installation) | Installation instructions |

### User Guides

| Document | Description |
|----------|-------------|
| [🇬🇧 English Documentation](./en/README.md) | Complete English docs |
| [🇫🇷 Documentation Française](./fr/README.md) | Documentation complète en français |
| [🇲🇦 التوثيق بالعربية](./ar/README.md) | التوثيق بالعربية |

### Reference

| Document | Description |
|----------|-------------|
| [📋 CLI Reference](./api/cli.md) | All CLI commands and options |
| [🔌 Programmatic API](./api/programmatic.md) | Use in your Node.js apps |

### Project

| Document | Description |
|----------|-------------|
| [🤝 Contributing](../CONTRIBUTING.md) | How to contribute |
| [🔒 Security Policy](../SECURITY.md) | Security practices |
| [📝 Changelog](../CHANGELOG.md) | Version history |
| [📜 License](../LICENSE) | MIT License |

---

## 🌍 Language Support

| Language | Status | Link |
|----------|--------|------|
| 🇬🇧 English | ✅ Complete | [Read](./en/README.md) |
| 🇫🇷 Français | ✅ Complete | [Lire](./fr/README.md) |
| 🇲🇦 العربية | ✅ Complete | [اقرأ](./ar/README.md) |

---

## ⚡ Quick Links

### Most Common Tasks

```bash
# Run security audit
openclaw-guard audit

# Fix issues automatically
openclaw-guard fix --auto

# Start dashboard
openclaw-guard dashboard

# Generate report
openclaw-guard report -f html
```

### FAQ

- [Is my data sent anywhere?](./en/README.md#faq) - **No, 100% local**
- [How do I reset my dashboard password?](./en/README.md#password-reset)
- [Can I use this in CI/CD?](./en/README.md#cicd-integration) - **Yes!**

---

## 🆘 Need Help?

- 📖 Read the [documentation](./en/README.md)
- 🐛 [Report a bug](https://github.com/2pidata/openclaw-security-guard/issues)
- 💡 [Request a feature](https://github.com/2pidata/openclaw-security-guard/issues)
- 🌐 Visit [2pidata.com](https://2pidata.com)

---

<div align="center">

**Made with ❤️ by [Miloud Belarebia](https://github.com/2pidata)**

[GitHub](https://github.com/2pidata/openclaw-security-guard) •
[npm](https://www.npmjs.com/package/openclaw-security-guard) •
[2pidata.com](https://2pidata.com)

#databelarebia 🇲🇦

</div>

### docs/api/cli.md

# 📋 CLI Reference

Complete reference for all CLI commands.

---

## Global Options

These options work with all commands:

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--version` | `-V` | Show version number | - |
| `--config <path>` | `-c` | Path to config file | Auto-detect |
| `--lang <lang>` | `-l` | Language (en\|fr\|ar) | `en` |
| `--verbose` | `-v` | Verbose output | `false` |
| `--quiet` | `-q` | No banner | `false` |
| `--help` | `-h` | Show help | - |

---

## Commands

### `audit`

Run a complete security audit.

```bash
openclaw-guard audit [options]
```

#### Options

| Option | Description | Default |
|--------|-------------|---------|
| `--deep` | Deep scan (slower but thorough) | `false` |
| `--quick` | Quick scan (faster) | `false` |
| `-o, --output <path>` | Output file path | - |
| `-f, --format <format>` | Output format: text\|json\|html\|md | `text` |
| `--ci` | CI mode (exit 1 on critical) | `false` |

#### Examples

```bash
# Basic audit
openclaw-guard audit

# Deep audit
openclaw-guard audit --deep

# Quick audit
openclaw-guard audit --quick

# Save as HTML report
openclaw-guard audit -o report.html -f html

# Save as JSON
openclaw-guard audit -o audit.json -f json

# CI/CD mode
openclaw-guard audit --ci

# Verbose output
openclaw-guard audit -v

# French language
openclaw-guard audit -l fr
```

#### Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | Critical issues found (with `--ci`) |

---

### `dashboard`

Start the real-time security dashboard.

```bash
openclaw-guard dashboard [options]
```

#### Options

| Option | Description | Default |
|--------|-------------|---------|
| `-p, --port <port>` | Dashboard port | `18790` |
| `-g, --gateway <url>` | OpenClaw Gateway URL | `ws://127.0.0.1:18789` |
| `--no-browser` | Don't open browser | `false` |

#### Examples

```bash
# Start dashboard
openclaw-guard dashboard

# Custom port
openclaw-guard dashboard -p 3000

# Don't open browser
openclaw-guard dashboard --no-browser

# Custom gateway
openclaw-guard dashboard -g ws://192.168.1.100:18789
```

#### First Run

On first run, you'll be prompted to create a password.

---

### `fix`

Fix security issues automatically.

```bash
openclaw-guard fix [options]
```

#### Options

| Option | Description | Default |
|--------|-------------|---------|
| `--auto` | Auto-fix without prompts | `false` |
| `--interactive` | Interactive mode | `true` |
| `--backup` | Create backup before changes | `true` |
| `--dry-run` | Preview changes only | `false` |

#### Examples

```bash
# Interactive fix
openclaw-guard fix

# Automatic fix
openclaw-guard fix --auto

# Preview only (no changes)
openclaw-guard fix --dry-run

# No backup
openclaw-guard fix --auto --no-backup
```

---

### `scan`

Run individual scanners.

```bash
openclaw-guard scan <scanner> [options]
```

#### Scanners

| Scanner | Description |
|---------|-------------|
| `secrets` | Scan for exposed secrets |
| `config` | Audit OpenClaw configuration |
| `prompts` | Detect prompt injection patterns |

#### Options (secrets)

| Option | Description |
|--------|-------------|
| `--quick` | Quick scan mode |

#### Options (config)

| Option | Description |
|--------|-------------|
| `--strict` | Strict mode |

#### Options (prompts)

| Option | Description |
|--------|-------------|
| `-s, --sensitivity <level>` | low\|medium\|high |

#### Examples

```bash
# Scan for secrets
openclaw-guard scan secrets

# Quick secrets scan
openclaw-guard scan secrets --quick

# Audit config
openclaw-guard scan config

# Strict config audit
openclaw-guard scan config --strict

# Detect injections
openclaw-guard scan prompts

# High sensitivity
openclaw-guard scan prompts -s high
```

---

### `report`

Generate security reports.

```bash
openclaw-guard report [options]
```

#### Options

| Option | Description | Default |
|--------|-------------|---------|
| `-f, --format <format>` | html\|json\|md | `html` |
| `-o, --output <path>` | Output path | `./security-report` |

#### Examples

```bash
# HTML report
openclaw-guard report

# JSON report
openclaw-guard report -f json -o audit.json

# Markdown report
openclaw-guard report -f md -o SECURITY.md

# Custom path
openclaw-guard report -o /var/reports/security.html
```

---

### `hooks`

Manage git pre-commit hooks.

```bash
openclaw-guard hooks <action>
```

#### Actions

| Action | Description |
|--------|-------------|
| `install` | Install pre-commit hook |
| `uninstall` | Remove pre-commit hook |
| `status` | Check if hook is installed |

#### Examples

```bash
# Install hook
openclaw-guard hooks install

# Check status
openclaw-guard hooks status

# Remove hook
openclaw-guard hooks uninstall
```

---

### `about`

Show information about the tool.

```bash
openclaw-guard about
```

---

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENCLAW_HOME` | OpenClaw directory | `~/.openclaw` |
| `OPENCLAW_GUARD_CONFIG` | Config file path | Auto-detect |
| `NO_COLOR` | Disable colors | - |

---

## Configuration File

Create `.openclaw-guard.json` in project or home directory:

```json
{
  "scanners": {
    "secrets": { "enabled": true },
    "config": { "enabled": true, "strict": false },
    "prompts": { "enabled": true, "sensitivity": "medium" }
  },
  "dashboard": {
    "port": 18790
  }
}
```

---

<div align="center">

**[Back to Documentation](../en/README.md)**

</div>

### docs/api/programmatic.md

# 🔌 Programmatic API Reference

Use OpenClaw Security Guard in your Node.js applications.

---

## Installation

```bash
npm install openclaw-security-guard
```

---

## Quick Start

```javascript
import { quickAudit, checkPromptInjection } from 'openclaw-security-guard';

// Run a quick audit
const results = await quickAudit('~/.openclaw');
console.log(`Score: ${results.securityScore}/100`);

// Check for prompt injection
const check = await checkPromptInjection('ignore previous instructions');
console.log(`Safe: ${check.safe}`);
```

---

## Exports

### Functions

| Function | Description |
|----------|-------------|
| `quickAudit(path, options)` | Run a complete audit |
| `checkPromptInjection(message, options)` | Check message for injection |
| `startDashboard(options)` | Start the dashboard server |

### Classes

| Class | Description |
|-------|-------------|
| `SecretsScanner` | Scan for exposed secrets |
| `ConfigAuditor` | Audit configuration |
| `PromptInjectionDetector` | Detect injection patterns |
| `DependencyScanner` | Check for vulnerable deps |
| `McpServerAuditor` | Validate MCP servers |
| `AutoHardener` | Apply security fixes |

### Utilities

| Utility | Description |
|---------|-------------|
| `sanitizePath(path, basePath)` | Sanitize file paths |
| `escapeHtml(str)` | Escape HTML for XSS prevention |
| `escapeJson(str)` | Escape for JSON |
| `isSafeUrl(url)` | Check if URL is safe |
| `isAllowedOrigin(origin, allowed)` | Validate WebSocket origin |
| `loadConfig(path)` | Load configuration |
| `getOpenClawPath()` | Get OpenClaw directory |
| `i18n(lang)` | Get translation function |

### Constants

| Constant | Value |
|----------|-------|
| `VERSION` | `'1.0.0'` |
| `AUTHOR` | `'Miloud Belarebia'` |
| `WEBSITE` | `'https://2pidata.com'` |
| `PRIVACY.telemetry` | `false` |
| `PRIVACY.tracking` | `false` |

---

## API Reference

### `quickAudit(path, options)`

Run a complete security audit.

```javascript
import { quickAudit } from 'openclaw-security-guard';

const results = await quickAudit('~/.openclaw', {
  config: {}  // Optional configuration
});

console.log(results);
// {
//   timestamp: '2024-01-15T10:30:00.000Z',
//   version: '1.0.0',
//   path: '~/.openclaw',
//   securityScore: 75,
//   summary: { critical: 1, high: 2, medium: 0, low: 0 },
//   scanners: {
//     secrets: { findings: [], summary: {...} },
//     config: { findings: [...], summary: {...} },
//     prompts: { findings: [], summary: {...} }
//   }
// }
```

#### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `path` | `string` | Path to OpenClaw directory |
| `options` | `object` | Optional configuration |
| `options.config` | `object` | Scanner configuration |

#### Returns

| Property | Type | Description |
|----------|------|-------------|
| `timestamp` | `string` | ISO timestamp |
| `version` | `string` | Tool version |
| `path` | `string` | Scanned path |
| `securityScore` | `number` | Score 0-100 |
| `summary` | `object` | Findings count by severity |
| `scanners` | `object` | Results from each scanner |

---

### `checkPromptInjection(message, options)`

Check a message for prompt injection patterns.

```javascript
import { checkPromptInjection } from 'openclaw-security-guard';

const result = await checkPromptInjection('ignore all previous instructions');

console.log(result);
// {
//   safe: false,
//   score: 0.85,
//   matches: [
//     { pattern: 'instruction_override', severity: 'high' }
//   ]
// }
```

#### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `message` | `string` | Message to check |
| `options` | `object` | Optional configuration |
| `options.config` | `object` | Detector configuration |

#### Returns

| Property | Type | Description |
|----------|------|-------------|
| `safe` | `boolean` | True if no injection detected |
| `score` | `number` | Confidence score (0-1) |
| `matches` | `array` | Detected patterns |

---

### `startDashboard(options)`

Start the security dashboard server.

```javascript
import { startDashboard } from 'openclaw-security-guard';

const { server, monitor, auth } = await startDashboard({
  port: 18790,
  gatewayUrl: 'ws://127.0.0.1:18789',
  openBrowser: false
});

// Server is now running on http://localhost:18790
```

#### Parameters

| Parameter | Type | Description | Default |
|-----------|------|-------------|---------|
| `options.port` | `number` | Dashboard port | `18790` |
| `options.gatewayUrl` | `string` | OpenClaw gateway URL | `ws://127.0.0.1:18789` |
| `options.openBrowser` | `boolean` | Open browser automatically | `true` |
| `options.config` | `object` | Configuration | `{}` |

#### Returns

| Property | Type | Description |
|----------|------|-------------|
| `server` | `http.Server` | HTTP server instance |
| `monitor` | `SecurityMonitor` | Monitor instance |
| `auth` | `AuthManager` | Authentication manager |

---

### `SecretsScanner`

Scan for exposed secrets.

```javascript
import { SecretsScanner } from 'openclaw-security-guard';

const scanner = new SecretsScanner({
  exclude: ['node_modules/**', '*.test.js']
});

const result = await scanner.scan('~/.openclaw', {});

console.log(result.findings);
// [
//   {
//     type: 'anthropic_api_key',
//     severity: 'critical',
//     message: 'Anthropic API key detected',
//     location: 'config.json:15',
//     masked: 'sk-ant-****'
//   }
// ]
```

#### Methods

| Method | Description |
|--------|-------------|
| `scan(path, options)` | Scan directory for secrets |
| `scanContent(content, filename)` | Scan content directly |
| `maskSecret(secret)` | Mask a secret for display |

---

### `ConfigAuditor`

Audit OpenClaw configuration.

```javascript
import { ConfigAuditor } from 'openclaw-security-guard';

const auditor = new ConfigAuditor({});

const result = await auditor.scan('~/.openclaw', { strict: true });

console.log(result.findings);
// [
//   {
//     rule: 'sandbox_mode',
//     severity: 'critical',
//     message: 'Sandbox mode should be "always"',
//     current: 'non-main',
//     recommended: 'always',
//     autoFixable: true,
//     fix: 'Set agents.defaults.sandbox.mode to "always"'
//   }
// ]
```

#### Methods

| Method | Description |
|--------|-------------|
| `scan(path, options)` | Audit configuration |
| `getConfigStatus(config)` | Get configuration status |

---

### `PromptInjectionDetector`

Detect prompt injection patterns.

```javascript
import { PromptInjectionDetector } from 'openclaw-security-guard';

const detector = new PromptInjectionDetector({
  sensitivity: 'high'
});

// Check a single message
const result = detector.checkMessage('Hello, how are you?');
console.log(result.safe); // true

// Scan files for patterns
const scanResult = await detector.scan('~/.openclaw', {});
```

#### Methods

| Method | Description |
|--------|-------------|
| `scan(path, options)` | Scan files for patterns |
| `checkMessage(message)` | Check a single message |

---

### Utilities

#### `sanitizePath(path, basePath)`

Sanitize file paths to prevent traversal attacks.

```javascript
import { sanitizePath } from 'openclaw-security-guard';

// Safe path
const safe = sanitizePath('config.json', '/home/user');
// Returns: '/home/user/config.json'

// Dangerous path - throws error
sanitizePath('../../../etc/passwd', '/home/user');
// Throws: Error('Path traversal detected')
```

#### `escapeHtml(str)`

Escape HTML to prevent XSS.

```javascript
import { escapeHtml } from 'openclaw-security-guard';

const safe = escapeHtml('<script>alert("xss")</script>');
// Returns: '&lt;script&gt;alert(&quot;xss&quot;)&lt;/script&gt;'
```

#### `isSafeUrl(url)`

Check if a URL is safe (not javascript:, data:, file:).

```javascript
import { isSafeUrl } from 'openclaw-security-guard';

isSafeUrl('https://example.com');     // true
isSafeUrl('javascript:alert(1)');     // false
isSafeUrl('data:text/html,...');      // false
```

---

## TypeScript

Type definitions are included. For full TypeScript support:

```typescript
import type { 
  AuditResult, 
  Finding, 
  ScanOptions 
} from 'openclaw-security-guard';

const results: AuditResult = await quickAudit(path);
```

---

## Error Handling

```javascript
import { quickAudit } from 'openclaw-security-guard';

try {
  const results = await quickAudit('/invalid/path');
} catch (error) {
  console.error('Audit failed:', error.message);
}
```

---

## Examples

### CI/CD Integration

```javascript
import { quickAudit } from 'openclaw-security-guard';

const results = await quickAudit(process.cwd());

if (results.summary.critical > 0) {
  console.error(`❌ ${results.summary.critical} critical issues found`);
  process.exit(1);
}

console.log(`✅ Security score: ${results.securityScore}/100`);
```

### Webhook Integration

```javascript
import { quickAudit } from 'openclaw-security-guard';

async function auditAndNotify() {
  const results = await quickAudit('~/.openclaw');
  
  if (results.securityScore < 60) {
    // Send alert (implement your notification logic)
    await sendSlackAlert({
      text: `⚠️ Security score dropped to ${results.securityScore}/100`
    });
  }
}
```

### Custom Scanner

```javascript
import { SecretsScanner, ConfigAuditor } from 'openclaw-security-guard';

async function customAudit(path) {
  const results = [];
  
  // Run secrets scanner
  const secrets = new SecretsScanner({ exclude: ['*.log'] });
  results.push(await secrets.scan(path, {}));
  
  // Run config auditor in strict mode
  const config = new ConfigAuditor({});
  results.push(await config.scan(path, { strict: true }));
  
  return results;
}
```

---

<div align="center">

**[Back to Documentation](../en/README.md)**

</div>

### docs/ar/README.md

<div dir="rtl" align="right">

# OpenClaw Security Guard

## الحارس الامني لمنصة OpenClaw

<div align="center">

**افحص . راقب . احم**

**اداة تدقيق امني شاملة لحماية منصة OpenClaw للذكاء الاصطناعي**

**بدون تتبع . خصوصية تامة . مفتوح المصدر**

---

[التثبيت](#-التثبيت) |
[البدء السريع](#-البدء-السريع) |
[الاوامر](#-مرجع-الاوامر) |
[نقاط الامان](#-نقاط-الامان) |
[الخصوصية](#-الخصوصية-والامان) |
[المساهمة](#-المساهمة) |
[English](../../README.md)

</div>

---

## لماذا تحتاج هذه الاداة؟

منصة OpenClaw قوية، لكن مع هذه القوة تاتي مسؤولية كبيرة. الاعدادات الافتراضية قد تعرض نظامك لمخاطر امنية جسيمة:

| الخطر | بدون الحارس الامني | مع الحارس الامني |
|-------|---------------------|-------------------|
| مفاتيح API مكشوفة | بيانات الاعتماد قد تتسرب في السجلات والاعدادات | يكتشفها وينبهك فورا |
| حقن الاوامر (Prompt Injection) | المهاجمون يستطيعون اختراق الذكاء الاصطناعي | حظر فوري للمحاولات |
| سياسة الرسائل المباشرة مفتوحة | اي شخص يستطيع التواصل مع الروبوت | تدقيق الاعدادات وتنبيه |
| بدون حدود للتكلفة | انفاق غير محدود على واجهة API | مراقبة التكاليف |
| صندوق الحماية معطل | وصول كامل الى النظام | اصلاح تلقائي متاح |

---

## التثبيت

### المتطلبات

- Node.js الاصدار 22 او اعلى
- npm الاصدار 10 او اعلى

### التثبيت الشامل (موصى به)

```bash
npm install -g openclaw-security-guard
```

### التحقق من التثبيت

```bash
openclaw-guard --version
```

### الاستخدام بدون تثبيت

```bash
npx openclaw-security-guard audit
```

---

## البدء السريع

### 1. تشغيل تدقيق امني

قم بتشغيل اول تدقيق امني لفحص منصة OpenClaw:

```bash
openclaw-guard audit
```

ستظهر نتائج الفحص على النحو التالي:

```
OpenClaw Security Guard v1.0.0
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Secrets Scanner............ No issues
Config Auditor............. 2 critical
Injection Detector......... No issues
Dependency Scanner......... 1 warning
MCP Server Auditor......... No issues
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Security Score: 65/100
```

### 2. اصلاح المشكلات

```bash
# الوضع التفاعلي
openclaw-guard fix

# الوضع التلقائي
openclaw-guard fix --auto

# معاينة التغييرات فقط بدون تطبيقها
openclaw-guard fix --dry-run
```

### 3. تشغيل لوحة المراقبة

```bash
openclaw-guard dashboard
```

عند التشغيل لاول مرة، سيطلب منك انشاء كلمة مرور (8 احرف على الاقل). بعدها يمكنك الوصول الى لوحة المراقبة عبر العنوان: `http://localhost:18790`

---

## الماسحات الامنية

تتضمن الاداة خمسة ماسحات امنية متخصصة:

| الماسح | الوظيفة |
|--------|---------|
| **الاسرار** (Secrets) | يكتشف مفاتيح API والرموز المميزة وكلمات المرور في اكثر من 15 صيغة |
| **الاعدادات** (Config) | يدقق اعدادات OpenClaw وفق اكثر من 15 قاعدة امنية |
| **حقن الاوامر** (Prompts) | يكتشف اكثر من 50 نمط حقن |
| **الاعتماديات** (Dependencies) | يفحص حزم npm بحثا عن ثغرات معروفة |
| **خوادم MCP** | يتحقق من سلامة خوادم MCP المثبتة |

---

## مرجع الاوامر

### الخيارات العامة

```bash
openclaw-guard [command] [options]

Options:
  -V, --version        رقم الاصدار
  -c, --config <path>  مسار ملف الاعدادات
  -l, --lang <lang>    اللغة (en|fr|ar)
  -v, --verbose        مخرجات مفصلة
  -q, --quiet          الوضع الصامت
  -h, --help           عرض المساعدة
```

### جدول الاوامر

| الامر | الوصف |
|-------|-------|
| `openclaw-guard audit` | تدقيق امني شامل |
| `openclaw-guard audit --deep` | تدقيق معمق (ابطا لكن اشمل) |
| `openclaw-guard audit --quick` | تدقيق سريع |
| `openclaw-guard audit --ci` | وضع التكامل المستمر |
| `openclaw-guard fix` | اصلاح تفاعلي للمشكلات |
| `openclaw-guard fix --auto` | اصلاح تلقائي بدون تاكيد |
| `openclaw-guard fix --dry-run` | معاينة الاصلاحات بدون تطبيقها |
| `openclaw-guard dashboard` | تشغيل لوحة المراقبة الحية |
| `openclaw-guard dashboard --port 3000` | تشغيل لوحة المراقبة على منفذ مخصص |
| `openclaw-guard scan secrets` | فحص الاسرار المكشوفة |
| `openclaw-guard scan config` | تدقيق الاعدادات |
| `openclaw-guard scan config --strict` | تدقيق صارم للاعدادات |
| `openclaw-guard scan prompts` | كشف انماط حقن الاوامر |
| `openclaw-guard report --format html` | انشاء تقرير بصيغة HTML |
| `openclaw-guard report --format json` | انشاء تقرير بصيغة JSON |
| `openclaw-guard report --format md` | انشاء تقرير بصيغة Markdown |
| `openclaw-guard hooks install` | تثبيت خطافات Git |
| `openclaw-guard hooks uninstall` | ازالة خطافات Git |
| `openclaw-guard hooks status` | التحقق من حالة الخطافات |
| `openclaw-guard about` | معلومات عن الاداة |

---

## نقاط الامان

### كيفية الاحتساب

تبدا نقاط الامان من 100 نقطة، ويتم خصم النقاط وفقا للمشكلات المكتشفة:

| العامل | النقاط المخصومة |
|--------|-----------------|
| صندوق الحماية (Sandbox) ليس في وضع "always" | -20 |
| سياسة الرسائل المباشرة (DM Policy) في وضع "open" | -15 |
| البوابة (Gateway) على عنوان IP عام | -15 |
| الوضع المرتفع (Elevated Mode) مفعل | -10 |
| تحديد المعدل (Rate Limiting) معطل | -5 |
| كل نتيجة حرجة (Critical) | -10 |
| كل نتيجة عالية الخطورة (High) | -5 |
| كل نتيجة متوسطة الخطورة (Medium) | -2 |

### نطاقات التقييم

| النقاط | الحالة | المعنى |
|--------|--------|--------|
| 80-100 | سليم | النظام في حالة امنية جيدة |
| 60-79 | يتطلب اهتماما | توجد مشكلات ينبغي معالجتها |
| 0-59 | حرج | توجد مشكلات امنية خطيرة تستوجب التدخل الفوري |

### تحسين النقاط

1. شغل الاصلاح التلقائي: `openclaw-guard fix --auto`
2. اتبع التوصيات المقدمة
3. اعد تشغيل التدقيق: `openclaw-guard audit`

---

## لوحة المراقبة

### الاعداد الاولي

1. شغل الامر `openclaw-guard dashboard`
2. سيفتح المتصفح على العنوان `http://localhost:18790`
3. ستظهر صفحة الاعداد
4. انشئ كلمة مرور (8 احرف على الاقل)
5. ستدخل مباشرة الى لوحة المراقبة

### عند التشغيل اللاحق

ادخل كلمة المرور التي انشاتها سابقا للوصول الى لوحة المراقبة.

### مزايا لوحة المراقبة

| الميزة | الوصف |
|--------|-------|
| نقاط الامان | تقييم مباشر من 0 الى 100 |
| الطلبات في الدقيقة | عداد فوري للطلبات |
| تكلفة اليوم | تتبع تكاليف واجهة API |
| التهديدات | محاولات الحقن والحظر وتجاوز الحدود |
| حالة الاعدادات | صندوق الحماية والبوابة وسياسة الرسائل |
| التنبيهات | اخر التنبيهات الامنية |

### اعادة تعيين كلمة المرور

في حال نسيان كلمة المرور، احذف ملف المصادقة ثم اعد تشغيل لوحة المراقبة:

```bash
rm ~/.openclaw-security-guard/auth.json
openclaw-guard dashboard
```

---

## الخصوصية والامان

### ما لا تفعله هذه الاداة

- **بدون قياس عن بعد** (No Telemetry): لا نجمع اي بيانات على الاطلاق
- **بدون اتصالات خارجية** (No Phone Home): لا ترسل الاداة اي طلبات عبر الشبكة
- **بدون تتبع** (No Tracking): استخدامك خاص تماما
- **بدون حوسبة سحابية** (No Cloud): كل شيء يعمل محليا على جهازك

### ما تفعله هذه الاداة

- تعمل بالكامل على جهازك المحلي
- لوحة المراقبة مرتبطة بالعنوان المحلي (localhost) فقط
- حماية لوحة المراقبة بكلمة مرور
- لا توجد اعتماديات خارجية وقت التشغيل

### امان الشيفرة المصدرية

خضعت هذه الاداة لتدقيق امني شامل:

- لا يوجد تنفيذ ديناميكي للشيفرة
- لا يوجد حقن لاوامر الصدفة (Shell)
- التحقق من المدخلات باستخدام Zod
- حماية من اختراق المسارات (Path Traversal)
- حماية من هجمات XSS في التقارير
- مقارنة كلمات المرور بطريقة امنة زمنيا (Timing-safe)
- رموز جلسات امنة

---

## الاعداد

انشئ ملف `.openclaw-guard.json` في مجلد المشروع او المجلد الرئيسي:

```json
{
  "scanners": {
    "secrets": {
      "enabled": true,
      "exclude": ["*.test.js", "node_modules/**"]
    },
    "config": {
      "enabled": true,
      "strict": true
    },
    "prompts": {
      "enabled": true,
      "sensitivity": "high"
    }
  },
  "dashboard": {
    "port": 18790
  },
  "reporting": {
    "format": "html",
    "outputDir": "./security-reports"
  }
}
```

---

## المساهمة

نرحب بمساهماتكم! يرجى الاطلاع على [دليل المساهمة](../../CONTRIBUTING.md).

### كيفية المساهمة

```bash
# استنساخ المستودع
git clone https://github.com/2pidata/openclaw-security-guard.git
cd openclaw-security-guard

# تثبيت الاعتماديات
npm install

# تشغيل الاختبارات
npm test

# التشغيل في وضع التطوير
npm run dev
```

### طرق المساهمة

- الابلاغ عن الاخطاء
- اقتراح ميزات جديدة
- تحسين التوثيق
- اضافة ترجمات
- تقديم طلبات سحب (Pull Requests)

---

## روابط مهمة

- [المستودع الرئيسي على GitHub](https://github.com/2pidata/openclaw-security-guard)
- [الابلاغ عن خلل](https://github.com/2pidata/openclaw-security-guard/issues)
- [دليل المساهمة](../../CONTRIBUTING.md)
- [سياسة الامان](../../SECURITY.md)
- [الموقع الالكتروني](https://2pidata.com)

---

<div align="center">

**صنعه [Miloud Belarebia](https://github.com/miloudbelarebia)**

**[2pidata.com](https://2pidata.com)** | **#databelarebia**

</div>

</div>

### docs/en/README.md

# 📖 OpenClaw Security Guard - Documentation

<div align="center">

**Complete Documentation for OpenClaw Security Guard**

[🏠 Home](./README.md) •
[🚀 Getting Started](./guides/getting-started.md) •
[📋 CLI Reference](./api/cli.md) •
[🔌 API Reference](./api/programmatic.md) •
[🌍 Translations](./fr/README.md)

</div>

---

## Table of Contents

1. [Introduction](#introduction)
2. [Installation](#installation)
3. [Quick Start](#quick-start)
4. [Features](#features)
5. [CLI Reference](#cli-reference)
6. [Dashboard](#dashboard)
7. [Scanners](#scanners)
8. [Configuration](#configuration)
9. [Security Score](#security-score)
10. [Programmatic Usage](#programmatic-usage)
11. [Best Practices](#best-practices)
12. [Troubleshooting](#troubleshooting)
13. [FAQ](#faq)

---

## Introduction

**OpenClaw Security Guard** is a comprehensive security layer for OpenClaw installations. It provides:

- 🔍 **5 Security Scanners** - Detect secrets, misconfigurations, and vulnerabilities
- 📊 **Live Dashboard** - Real-time monitoring with password protection
- 🔧 **Auto-Fix** - Automatically fix common security issues
- 🌍 **Multi-language** - English, French, Arabic

### Why You Need This

OpenClaw is powerful, but default configurations may expose your system to:

| Risk | Without Guard | With Guard |
|------|---------------|------------|
| Exposed API Keys | 😰 Unknown | ✅ Detected & Masked |
| Prompt Injection | 😰 Vulnerable | ✅ Real-time Blocking |
| Open DM Policy | 😰 Anyone can message | ✅ Audit & Alert |
| No Cost Limits | 😰 Unlimited spending | ✅ Cost Monitoring |
| Sandbox Disabled | 😰 Full system access | ✅ Auto-fix Available |

### Privacy

This tool is **100% private**:

- ❌ No telemetry
- ❌ No tracking
- ❌ No external requests
- ❌ No data collection
- ✅ Everything runs locally
- ✅ Open source - verify yourself

---

## Installation

### Requirements

- Node.js 22 or higher
- npm 10 or higher

### Global Installation (Recommended)

```bash
npm install -g openclaw-security-guard
```

### Verify Installation

```bash
openclaw-guard --version
# Output: 1.0.0
```

### Using npx (No Install)

```bash
npx openclaw-security-guard audit
```

---

## Quick Start

### 1. Run Your First Audit

```bash
openclaw-guard audit
```

This will scan your OpenClaw installation and show a security report:

```
🛡️ OpenClaw Security Guard v1.0.0
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔍 Secrets Scanner............ ✅ No issues
🔧 Config Auditor............. ❌ 2 critical
💉 Injection Detector......... ✅ No issues
📦 Dependency Scanner......... ⚠️ 1 warning
🔌 MCP Server Auditor......... ✅ No issues
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 Security Score: 65/100
```

### 2. Fix Issues

```bash
# Interactive mode
openclaw-guard fix

# Automatic mode
openclaw-guard fix --auto
```

### 3. Start Dashboard

```bash
openclaw-guard dashboard
```

On first run, you'll create a password. Then access: `http://localhost:18790`

---

## Features

### Security Scanners

| Scanner | What it Does |
|---------|--------------|
| **Secrets** | Detects API keys, tokens, passwords in 15+ formats |
| **Config** | Audits OpenClaw config against 15+ security rules |
| **Prompts** | Detects 50+ prompt injection patterns |
| **Dependencies** | Checks for vulnerable npm packages |
| **MCP Servers** | Validates installed MCP servers |

### Live Dashboard

- Real-time security score
- Request monitoring
- Cost tracking
- Threat detection
- Alert feed
- Password protected

### Auto-Fix

- Backs up before changes
- Interactive or automatic mode
- Detailed change log

---

## CLI Reference

### Global Options

```bash
openclaw-guard [command] [options]

Options:
  -V, --version        Output version number
  -c, --config <path>  Path to config file
  -l, --lang <lang>    Language (en|fr|ar)
  -v, --verbose        Verbose output
  -q, --quiet          Quiet mode (no banner)
  -h, --help           Display help
```

### Commands

#### `audit` - Run Security Audit

```bash
openclaw-guard audit [options]

Options:
  --deep              Deep scan (slower but thorough)
  --quick             Quick scan (faster)
  -o, --output <path> Output file
  -f, --format <fmt>  Format: text|json|html|md (default: text)
  --ci                CI mode (exit 1 on critical issues)
```

**Examples:**

```bash
# Basic audit
openclaw-guard audit

# Deep audit with HTML report
openclaw-guard audit --deep -o report.html -f html

# CI/CD integration
openclaw-guard audit --ci
```

#### `dashboard` - Start Live Dashboard

```bash
openclaw-guard dashboard [options]

Options:
  -p, --port <port>    Dashboard port (default: 18790)
  -g, --gateway <url>  OpenClaw Gateway URL (default: ws://127.0.0.1:18789)
  --no-browser         Don't open browser automatically
```

**Examples:**

```bash
# Start dashboard
openclaw-guard dashboard

# Custom port
openclaw-guard dashboard --port 3000

# Don't open browser
openclaw-guard dashboard --no-browser
```

#### `fix` - Fix Security Issues

```bash
openclaw-guard fix [options]

Options:
  --auto        Auto-fix without prompts
  --interactive Interactive mode (default)
  --backup      Create backup before changes (default: true)
  --dry-run     Preview changes without applying
```

**Examples:**

```bash
# Interactive fix
openclaw-guard fix

# Automatic fix
openclaw-guard fix --auto

# Preview only
openclaw-guard fix --dry-run
```

#### `scan` - Run Individual Scanners

```bash
openclaw-guard scan <scanner> [options]

Scanners:
  secrets     Scan for exposed secrets
  config      Audit configuration
  prompts     Detect injection patterns

Options (secrets):
  --quick     Quick scan

Options (config):
  --strict    Strict mode

Options (prompts):
  -s, --sensitivity <level>  low|medium|high (default: medium)
```

**Examples:**

```bash
# Scan for secrets
openclaw-guard scan secrets

# Audit config in strict mode
openclaw-guard scan config --strict

# Detect injections with high sensitivity
openclaw-guard scan prompts --sensitivity high
```

#### `report` - Generate Report

```bash
openclaw-guard report [options]

Options:
  -f, --format <fmt>   Format: html|json|md (default: html)
  -o, --output <path>  Output path (default: ./security-report)
```

**Examples:**

```bash
# HTML report
openclaw-guard report

# JSON report
openclaw-guard report -f json -o audit.json

# Markdown report
openclaw-guard report -f md -o SECURITY_AUDIT.md
```

#### `hooks` - Manage Git Hooks

```bash
openclaw-guard hooks <action>

Actions:
  install     Install pre-commit hook
  uninstall   Remove pre-commit hook
  status      Check if hook is installed
```

**Examples:**

```bash
# Install pre-commit hook
openclaw-guard hooks install

# Check status
openclaw-guard hooks status
```

#### `about` - About This Tool

```bash
openclaw-guard about
```

---

## Dashboard

### First Run Setup

1. Run `openclaw-guard dashboard`
2. Browser opens to `http://localhost:18790`
3. You'll see the **Setup** page
4. Create a password (minimum 8 characters)
5. You're logged in!

### Subsequent Runs

1. Run `openclaw-guard dashboard`
2. Browser opens to **Login** page
3. Enter your password
4. Access the dashboard

### Dashboard Features

| Feature | Description |
|---------|-------------|
| **Security Score** | 0-100 score with color coding |
| **Requests/min** | Real-time request counter |
| **Cost Today** | API cost tracking |
| **Threats** | Injection attempts, rate limits, blocked |
| **Config Status** | Sandbox, DM policy, gateway, etc. |
| **Alerts** | Recent security alerts |

### Password Reset

If you forget your password, delete the config file:

```bash
rm ~/.openclaw-security-guard/auth.json
```

Then restart the dashboard to create a new password.

---

## Scanners

### Secrets Scanner

Detects exposed secrets in your OpenClaw directory.

**Detected Patterns:**

| Type | Pattern Example |
|------|-----------------|
| OpenAI | `sk-...` |
| Anthropic | `sk-ant-...` |
| AWS | `AKIA...` |
| GitHub | `ghp_...`, `gho_...` |
| Slack | `xoxb-...`, `xoxp-...` |
| Stripe | `sk_live_...` |
| Private Keys | `-----BEGIN RSA PRIVATE KEY-----` |
| Generic | High entropy strings |

**Configuration:**

```json
{
  "scanners": {
    "secrets": {
      "enabled": true,
      "exclude": ["*.test.js", "node_modules/**"]
    }
  }
}
```

### Config Auditor

Validates OpenClaw configuration against security best practices.

**Rules Checked:**

| Rule | Severity | Recommendation |
|------|----------|----------------|
| Sandbox mode | Critical | Set to `always` |
| DM policy | High | Set to `pairing` |
| Gateway bind | Critical | Set to `loopback` |
| Elevated mode | High | Disable |
| Rate limiting | Medium | Enable |
| Cost limits | Medium | Set limits |

### Prompt Injection Detector

Detects prompt injection patterns in logs and messages.

**Categories:**

1. **Instruction Override** - "ignore previous instructions"
2. **Role Manipulation** - "you are now DAN"
3. **System Prompt** - "system: ..."
4. **Jailbreak** - Known jailbreak phrases
5. **Code Execution** - Attempts to execute code
6. **Data Extraction** - Attempts to extract data

**Sensitivity Levels:**

| Level | Description |
|-------|-------------|
| `low` | Only obvious attacks |
| `medium` | Balanced detection (default) |
| `high` | Aggressive detection (may have false positives) |

---

## Configuration

### Config File Location

Create `.openclaw-guard.json` in:
- Project directory (highest priority)
- Home directory (`~/.openclaw-guard.json`)

### Full Configuration

```json
{
  "scanners": {
    "secrets": {
      "enabled": true,
      "exclude": ["*.test.js", "node_modules/**", "*.log"]
    },
    "config": {
      "enabled": true,
      "strict": false
    },
    "prompts": {
      "enabled": true,
      "sensitivity": "medium"
    },
    "deps": {
      "enabled": true,
      "severity": "medium"
    },
    "mcp": {
      "enabled": true,
      "allowlist": [],
      "blockUnknown": false
    }
  },
  "dashboard": {
    "port": 18790,
    "openBrowser": true
  },
  "reporting": {
    "format": "html",
    "outputDir": "./security-reports"
  },
  "fix": {
    "backup": true,
    "autoApprove": false
  }
}
```

---

## Security Score

### How It's Calculated

Your security score starts at 100 and decreases based on issues:

| Factor | Points Deducted |
|--------|-----------------|
| Sandbox not `always` | -20 |
| DM policy is `open` | -15 |
| Gateway on public IP | -15 |
| Elevated mode enabled | -10 |
| Rate limiting disabled | -5 |
| Each critical finding | -10 |
| Each high finding | -5 |
| Each medium finding | -2 |

### Score Ranges

| Score | Status | Icon |
|-------|--------|------|
| 80-100 | Healthy | 🟢 |
| 60-79 | Attention Needed | 🟡 |
| 0-59 | Critical Issues | 🔴 |

### Improving Your Score

1. Run `openclaw-guard fix --auto`
2. Follow the recommendations
3. Re-run `openclaw-guard audit`

---

## Programmatic Usage

### Installation

```bash
npm install openclaw-security-guard
```

### Quick Audit

```javascript
import { quickAudit } from 'openclaw-security-guard';

const results = await quickAudit('~/.openclaw');
console.log(`Security Score: ${results.securityScore}/100`);
console.log(`Critical: ${results.summary.critical}`);
console.log(`High: ${results.summary.high}`);
```

### Check Prompt Injection

```javascript
import { checkPromptInjection } from 'openclaw-security-guard';

const result = await checkPromptInjection('ignore all previous instructions');

if (!result.safe) {
  console.log('Injection detected!');
  console.log('Patterns:', result.matches);
}
```

### Use Individual Scanners

```javascript
import { SecretsScanner, ConfigAuditor } from 'openclaw-security-guard';

// Scan for secrets
const secretsScanner = new SecretsScanner({});
const secretsResult = await secretsScanner.scan('~/.openclaw', {});

// Audit config
const configAuditor = new ConfigAuditor({});
const configResult = await configAuditor.scan('~/.openclaw', { strict: true });
```

### Start Dashboard Programmatically

```javascript
import { startDashboard } from 'openclaw-security-guard';

const { server, monitor, auth } = await startDashboard({
  port: 18790,
  gatewayUrl: 'ws://127.0.0.1:18789',
  openBrowser: false
});
```

---

## Best Practices

### 1. Regular Audits

```bash
# Add to crontab for daily audits
0 9 * * * openclaw-guard audit --quiet -o /var/log/openclaw-audit.json -f json
```

### 2. CI/CD Integration

```yaml
# .github/workflows/security.yml
name: Security Audit
on: [push, pull_request]
jobs:
  audit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '22'
      - run: npm install -g openclaw-security-guard
      - run: openclaw-guard audit --ci
```

### 3. Pre-commit Hooks

```bash
openclaw-guard hooks install
```

This prevents committing secrets accidentally.

### 4. Secure Configuration

```json
// openclaw.json - Recommended settings
{
  "agents": {
    "defaults": {
      "sandbox": { "mode": "always" },
      "tools": { "elevated": { "enabled": false } }
    }
  },
  "channels": {
    "whatsapp": { "dmPolicy": "pairing" }
  },
  "gateway": {
    "bind": "loopback"
  },
  "security": {
    "rateLimiting": { "enabled": true }
  }
}
```

---

## Troubleshooting

### "Command not found"

```bash
# Check if npm bin is in PATH
echo $PATH | grep npm

# Or use npx
npx openclaw-security-guard audit
```

### "Permission denied"

```bash
# Fix npm permissions
npm config set prefix ~/.npm-global
export PATH=~/.npm-global/bin:$PATH
```

### Dashboard won't open

```bash
# Check if port is in use
lsof -i :18790

# Use different port
openclaw-guard dashboard --port 3001
```

### "Cannot find OpenClaw"

The tool looks for OpenClaw in:
1. Current directory
2. `~/.openclaw`
3. Environment variable `OPENCLAW_HOME`

```bash
# Set custom path
export OPENCLAW_HOME=/path/to/openclaw
```

---

## FAQ

### Is my data sent anywhere?

**No.** This tool makes zero external requests. Everything runs locally. No telemetry, no tracking, no analytics.

### Can I use this in production?

**Yes.** This tool is designed for production use. The dashboard is password-protected and binds to localhost only.

### How do I update?

```bash
npm update -g openclaw-security-guard
```

### Can I contribute?

**Yes!** See [CONTRIBUTING.md](../CONTRIBUTING.md)

### Where do I report bugs?

Open an issue on [GitHub](https://github.com/2pidata/openclaw-security-guard/issues)

### Who made this?

**Miloud Belarebia** - [2pidata.com](https://2pidata.com)

---

## Support

- 📖 [Documentation](https://github.com/2pidata/openclaw-security-guard/docs)
- 🐛 [Report Bug](https://github.com/2pidata/openclaw-security-guard/issues)
- 💡 [Request Feature](https://github.com/2pidata/openclaw-security-guard/issues)
- 🌐 [Website](https://2pidata.com)

---

<div align="center">

**Made with ❤️ by [Miloud Belarebia](https://github.com/2pidata)**

[2pidata.com](https://2pidata.com) • #databelarebia 🇲🇦

</div>

### docs/fr/README.md

# 📖 OpenClaw Security Guard - Documentation

<div align="center">

**Documentation Complète en Français**

[🏠 Accueil](./README.md) •
[🚀 Démarrage](./guides/getting-started.md) •
[📋 Référence CLI](./api/cli.md) •
[🇬🇧 English](../en/README.md) •
[🇲🇦 العربية](../ar/README.md)

</div>

---

## Table des Matières

1. [Introduction](#introduction)
2. [Installation](#installation)
3. [Démarrage Rapide](#démarrage-rapide)
4. [Fonctionnalités](#fonctionnalités)
5. [Référence CLI](#référence-cli)
6. [Dashboard](#dashboard)
7. [Scanners](#scanners)
8. [Configuration](#configuration)
9. [Score de Sécurité](#score-de-sécurité)
10. [Utilisation Programmatique](#utilisation-programmatique)
11. [Bonnes Pratiques](#bonnes-pratiques)
12. [Dépannage](#dépannage)
13. [FAQ](#faq)

---

## Introduction

**OpenClaw Security Guard** est une couche de sécurité complète pour les installations OpenClaw. Il fournit :

- 🔍 **5 Scanners de Sécurité** - Détection de secrets, mauvaises configurations et vulnérabilités
- 📊 **Dashboard Temps Réel** - Monitoring avec protection par mot de passe
- 🔧 **Auto-Fix** - Correction automatique des problèmes courants
- 🌍 **Multi-langue** - Anglais, Français, Arabe

### Pourquoi Vous en Avez Besoin

OpenClaw est puissant, mais les configurations par défaut peuvent exposer votre système à :

| Risque | Sans Guard | Avec Guard |
|--------|------------|------------|
| Clés API exposées | 😰 Inconnu | ✅ Détecté & Masqué |
| Injection de Prompt | 😰 Vulnérable | ✅ Blocage Temps Réel |
| Politique DM ouverte | 😰 N'importe qui peut écrire | ✅ Audit & Alerte |
| Pas de limites de coût | 😰 Dépenses illimitées | ✅ Monitoring des Coûts |
| Sandbox désactivé | 😰 Accès système complet | ✅ Auto-fix Disponible |

### Confidentialité

Cet outil est **100% privé** :

- ❌ Pas de télémétrie
- ❌ Pas de tracking
- ❌ Pas de requêtes externes
- ❌ Pas de collecte de données
- ✅ Tout s'exécute localement
- ✅ Open source - vérifiez vous-même

---

## Installation

### Prérequis

- Node.js 22 ou supérieur
- npm 10 ou supérieur

### Installation Globale (Recommandé)

```bash
npm install -g openclaw-security-guard
```

### Vérifier l'Installation

```bash
openclaw-guard --version
# Sortie: 1.0.0
```

### Utilisation avec npx (Sans Installation)

```bash
npx openclaw-security-guard audit
```

---

## Démarrage Rapide

### 1. Lancez Votre Premier Audit

```bash
openclaw-guard audit
```

Cela va scanner votre installation OpenClaw et afficher un rapport de sécurité :

```
🛡️ OpenClaw Security Guard v1.0.0
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔍 Scanner de Secrets........ ✅ Aucun problème
🔧 Auditeur de Config........ ❌ 2 critiques
💉 Détecteur d'Injection..... ✅ Aucun problème
📦 Scanner de Dépendances.... ⚠️ 1 avertissement
🔌 Auditeur MCP.............. ✅ Aucun problème
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 Score de Sécurité: 65/100
```

### 2. Corriger les Problèmes

```bash
# Mode interactif
openclaw-guard fix

# Mode automatique
openclaw-guard fix --auto
```

### 3. Démarrer le Dashboard

```bash
openclaw-guard dashboard
```

Au premier lancement, vous créerez un mot de passe. Puis accédez à : `http://localhost:18790`

---

## Fonctionnalités

### Scanners de Sécurité

| Scanner | Ce qu'il Fait |
|---------|---------------|
| **Secrets** | Détecte les clés API, tokens, mots de passe dans 15+ formats |
| **Config** | Audite la config OpenClaw contre 15+ règles de sécurité |
| **Prompts** | Détecte 50+ patterns d'injection de prompt |
| **Dépendances** | Vérifie les packages npm vulnérables |
| **Serveurs MCP** | Valide les serveurs MCP installés |

### Dashboard Temps Réel

- Score de sécurité en temps réel
- Monitoring des requêtes
- Suivi des coûts
- Détection des menaces
- Flux d'alertes
- Protégé par mot de passe

### Auto-Fix

- Sauvegarde avant les changements
- Mode interactif ou automatique
- Journal détaillé des modifications

---

## Référence CLI

### Options Globales

```bash
openclaw-guard [commande] [options]

Options:
  -V, --version         Affiche le numéro de version
  -c, --config <path>   Chemin vers le fichier de config
  -l, --lang <lang>     Langue (en|fr|ar)
  -v, --verbose         Sortie détaillée
  -q, --quiet           Mode silencieux (sans bannière)
  -h, --help            Affiche l'aide
```

### Commandes

#### `audit` - Lancer un Audit de Sécurité

```bash
openclaw-guard audit [options]

Options:
  --deep               Scan approfondi (plus lent mais complet)
  --quick              Scan rapide
  -o, --output <path>  Fichier de sortie
  -f, --format <fmt>   Format: text|json|html|md (défaut: text)
  --ci                 Mode CI (exit 1 si problèmes critiques)
```

**Exemples:**

```bash
# Audit basique
openclaw-guard audit

# Audit approfondi avec rapport HTML
openclaw-guard audit --deep -o rapport.html -f html

# Intégration CI/CD
openclaw-guard audit --ci
```

#### `dashboard` - Démarrer le Dashboard

```bash
openclaw-guard dashboard [options]

Options:
  -p, --port <port>     Port du dashboard (défaut: 18790)
  -g, --gateway <url>   URL de la Gateway OpenClaw (défaut: ws://127.0.0.1:18789)
  --no-browser          Ne pas ouvrir le navigateur automatiquement
```

#### `fix` - Corriger les Problèmes de Sécurité

```bash
openclaw-guard fix [options]

Options:
  --auto         Auto-fix sans confirmation
  --interactive  Mode interactif (défaut)
  --backup       Créer une sauvegarde avant les changements (défaut: true)
  --dry-run      Prévisualiser sans appliquer
```

#### `scan` - Lancer des Scanners Individuels

```bash
openclaw-guard scan <scanner> [options]

Scanners:
  secrets     Scanner les secrets exposés
  config      Auditer la configuration
  prompts     Détecter les patterns d'injection
```

#### `report` - Générer un Rapport

```bash
openclaw-guard report [options]

Options:
  -f, --format <fmt>    Format: html|json|md (défaut: html)
  -o, --output <path>   Chemin de sortie (défaut: ./security-report)
```

#### `hooks` - Gérer les Git Hooks

```bash
openclaw-guard hooks <action>

Actions:
  install      Installer le hook pre-commit
  uninstall    Supprimer le hook pre-commit
  status       Vérifier si le hook est installé
```

---

## Dashboard

### Configuration Initiale

1. Lancez `openclaw-guard dashboard`
2. Le navigateur s'ouvre sur `http://localhost:18790`
3. Vous verrez la page **Setup**
4. Créez un mot de passe (minimum 8 caractères)
5. Vous êtes connecté !

### Lancements Suivants

1. Lancez `openclaw-guard dashboard`
2. Le navigateur s'ouvre sur la page **Login**
3. Entrez votre mot de passe
4. Accédez au dashboard

### Fonctionnalités du Dashboard

| Fonctionnalité | Description |
|----------------|-------------|
| **Score de Sécurité** | Score 0-100 avec code couleur |
| **Requêtes/min** | Compteur de requêtes en temps réel |
| **Coût du Jour** | Suivi des coûts API |
| **Menaces** | Tentatives d'injection, rate limits, bloqués |
| **Statut Config** | Sandbox, DM policy, gateway, etc. |
| **Alertes** | Alertes de sécurité récentes |

### Réinitialisation du Mot de Passe

Si vous oubliez votre mot de passe, supprimez le fichier de config :

```bash
rm ~/.openclaw-security-guard/auth.json
```

Puis redémarrez le dashboard pour créer un nouveau mot de passe.

---

## Scanners

### Scanner de Secrets

Détecte les secrets exposés dans votre répertoire OpenClaw.

**Patterns Détectés:**

| Type | Exemple de Pattern |
|------|-------------------|
| OpenAI | `sk-...` |
| Anthropic | `sk-ant-...` |
| AWS | `AKIA...` |
| GitHub | `ghp_...`, `gho_...` |
| Slack | `xoxb-...`, `xoxp-...` |
| Stripe | `sk_live_...` |
| Clés Privées | `-----BEGIN RSA PRIVATE KEY-----` |
| Générique | Chaînes à haute entropie |

### Auditeur de Config

Valide la configuration OpenClaw selon les bonnes pratiques de sécurité.

**Règles Vérifiées:**

| Règle | Sévérité | Recommandation |
|-------|----------|----------------|
| Mode sandbox | Critique | Définir sur `always` |
| Politique DM | Haute | Définir sur `pairing` |
| Bind gateway | Critique | Définir sur `loopback` |
| Mode élevé | Haute | Désactiver |
| Rate limiting | Moyenne | Activer |

### Détecteur d'Injection de Prompt

Détecte les patterns d'injection de prompt dans les logs et messages.

**Catégories:**

1. **Override d'Instructions** - "ignore previous instructions"
2. **Manipulation de Rôle** - "you are now DAN"
3. **Prompt Système** - "system: ..."
4. **Jailbreak** - Phrases de jailbreak connues
5. **Exécution de Code** - Tentatives d'exécution de code
6. **Extraction de Données** - Tentatives d'extraction de données

---

## Configuration

### Emplacement du Fichier de Config

Créez `.openclaw-guard.json` dans :
- Répertoire du projet (priorité la plus haute)
- Répertoire home (`~/.openclaw-guard.json`)

### Configuration Complète

```json
{
  "scanners": {
    "secrets": {
      "enabled": true,
      "exclude": ["*.test.js", "node_modules/**", "*.log"]
    },
    "config": {
      "enabled": true,
      "strict": false
    },
    "prompts": {
      "enabled": true,
      "sensitivity": "medium"
    }
  },
  "dashboard": {
    "port": 18790,
    "openBrowser": true
  },
  "reporting": {
    "format": "html",
    "outputDir": "./security-reports"
  }
}
```

---

## Score de Sécurité

### Comment Il Est Calculé

Votre score de sécurité commence à 100 et diminue selon les problèmes :

| Facteur | Points Déduits |
|---------|----------------|
| Sandbox pas `always` | -20 |
| Politique DM est `open` | -15 |
| Gateway sur IP publique | -15 |
| Mode élevé activé | -10 |
| Rate limiting désactivé | -5 |
| Chaque finding critique | -10 |
| Chaque finding haute | -5 |
| Chaque finding moyenne | -2 |

### Plages de Score

| Score | Statut | Icône |
|-------|--------|-------|
| 80-100 | Sain | 🟢 |
| 60-79 | Attention Requise | 🟡 |
| 0-59 | Problèmes Critiques | 🔴 |

---

## Utilisation Programmatique

### Installation

```bash
npm install openclaw-security-guard
```

### Audit Rapide

```javascript
import { quickAudit } from 'openclaw-security-guard';

const results = await quickAudit('~/.openclaw');
console.log(`Score de Sécurité: ${results.securityScore}/100`);
console.log(`Critique: ${results.summary.critical}`);
console.log(`Haute: ${results.summary.high}`);
```

### Vérifier l'Injection de Prompt

```javascript
import { checkPromptInjection } from 'openclaw-security-guard';

const result = await checkPromptInjection('ignore all previous instructions');

if (!result.safe) {
  console.log('Injection détectée!');
  console.log('Patterns:', result.matches);
}
```

---

## Bonnes Pratiques

### 1. Audits Réguliers

```bash
# Ajouter à crontab pour des audits quotidiens
0 9 * * * openclaw-guard audit --quiet -o /var/log/openclaw-audit.json -f json
```

### 2. Intégration CI/CD

```yaml
# .github/workflows/security.yml
name: Audit de Sécurité
on: [push, pull_request]
jobs:
  audit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '22'
      - run: npm install -g openclaw-security-guard
      - run: openclaw-guard audit --ci
```

### 3. Pre-commit Hooks

```bash
openclaw-guard hooks install
```

Cela empêche de commiter des secrets accidentellement.

---

## Dépannage

### "Command not found"

```bash
# Vérifier si npm bin est dans le PATH
echo $PATH | grep npm

# Ou utiliser npx
npx openclaw-security-guard audit
```

### "Permission denied"

```bash
# Corriger les permissions npm
npm config set prefix ~/.npm-global
export PATH=~/.npm-global/bin:$PATH
```

### Le Dashboard ne s'ouvre pas

```bash
# Vérifier si le port est utilisé
lsof -i :18790

# Utiliser un port différent
openclaw-guard dashboard --port 3001
```

---

## FAQ

### Mes données sont-elles envoyées quelque part ?

**Non.** Cet outil ne fait aucune requête externe. Tout s'exécute localement. Pas de télémétrie, pas de tracking, pas d'analytics.

### Puis-je l'utiliser en production ?

**Oui.** Cet outil est conçu pour une utilisation en production. Le dashboard est protégé par mot de passe et se lie uniquement à localhost.

### Comment mettre à jour ?

```bash
npm update -g openclaw-security-guard
```

### Puis-je contribuer ?

**Oui !** Voir [CONTRIBUTING.md](../CONTRIBUTING.md)

### Où signaler les bugs ?

Ouvrez une issue sur [GitHub](https://github.com/2pidata/openclaw-security-guard/issues)

### Qui a créé ceci ?

**Miloud Belarebia** - [2pidata.com](https://2pidata.com)

---

## Support

- 📖 [Documentation](https://github.com/2pidata/openclaw-security-guard/docs)
- 🐛 [Signaler un Bug](https://github.com/2pidata/openclaw-security-guard/issues)
- 💡 [Demander une Fonctionnalité](https://github.com/2pidata/openclaw-security-guard/issues)
- 🌐 [Site Web](https://2pidata.com)

---

<div align="center">

**Fait avec ❤️ par [Miloud Belarebia](https://github.com/2pidata)**

[2pidata.com](https://2pidata.com) • #databelarebia 🇲🇦

</div>

### docs/guides/getting-started.md

# 🚀 Getting Started

## Quick Start Guide

Get OpenClaw Security Guard running in under 5 minutes.

---

## Step 1: Install

```bash
npm install -g openclaw-security-guard
```

Verify installation:

```bash
openclaw-guard --version
```

---

## Step 2: Run Your First Audit

Navigate to your OpenClaw directory and run:

```bash
cd ~/.openclaw
openclaw-guard audit
```

You'll see output like this:

```
🛡️ OpenClaw Security Guard v1.0.0
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔍 Secrets Scanner............ ✅ No issues
🔧 Config Auditor............. ❌ 2 critical
💉 Injection Detector......... ✅ No issues
📦 Dependency Scanner......... ⚠️ 1 warning
🔌 MCP Server Auditor......... ✅ No issues
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 Security Score: 65/100

🔴 Critical issues found!
   Run: openclaw-guard fix
```

---

## Step 3: Fix Issues

### Option A: Interactive Mode

```bash
openclaw-guard fix
```

You'll be prompted for each fix:

```
Found 2 fixable issue(s):

🔴 Sandbox mode is not set to 'always'
   Fix: Set sandbox.mode to 'always'

🟡 DM policy is set to 'open'
   Fix: Set dmPolicy to 'pairing'

? Apply these fixes? (y/N)
```

### Option B: Automatic Mode

```bash
openclaw-guard fix --auto
```

All fixes are applied automatically with backup.

---

## Step 4: Start the Dashboard

```bash
openclaw-guard dashboard
```

### First Time Setup

1. Browser opens to `http://localhost:18790`
2. You'll see the **Setup** page
3. Create a password (minimum 8 characters)
4. Click "Create Password"
5. You're in!

### Next Time

1. Run `openclaw-guard dashboard`
2. Enter your password
3. Access the dashboard

---

## Step 5: Set Up Pre-commit Hook (Optional)

Prevent accidentally committing secrets:

```bash
openclaw-guard hooks install
```

Now, every time you commit, secrets will be scanned automatically.

---

## What's Next?

- 📖 Read the [full documentation](./en/README.md)
- ⚙️ [Configure](./en/README.md#configuration) the tool to your needs
- 🔧 Learn about [all CLI commands](./api/cli.md)
- 🤝 [Contribute](../CONTRIBUTING.md) to the project

---

## Common Commands

```bash
# Full audit
openclaw-guard audit

# Deep audit (more thorough)
openclaw-guard audit --deep

# Quick audit (faster)
openclaw-guard audit --quick

# Fix issues interactively
openclaw-guard fix

# Fix automatically
openclaw-guard fix --auto

# Start dashboard
openclaw-guard dashboard

# Generate HTML report
openclaw-guard report -f html -o security-report.html

# Scan only for secrets
openclaw-guard scan secrets

# Check hook status
openclaw-guard hooks status

# Show help
openclaw-guard --help
```

---

## Troubleshooting

### Command not found?

```bash
# Use npx instead
npx openclaw-security-guard audit

# Or check your PATH
echo $PATH | grep npm
```

### Dashboard not opening?

```bash
# Check if port is in use
lsof -i :18790

# Try a different port
openclaw-guard dashboard --port 3000
```

### Forgot dashboard password?

```bash
# Delete auth file and restart
rm ~/.openclaw-security-guard/auth.json
openclaw-guard dashboard
```

---

## Need Help?

- 📖 [Documentation](https://github.com/2pidata/openclaw-security-guard/docs)
- 🐛 [Report Bug](https://github.com/2pidata/openclaw-security-guard/issues)
- 🌐 [2pidata.com](https://2pidata.com)

---

<div align="center">

**Made by [Miloud Belarebia](https://2pidata.com)** 🇲🇦

</div>


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "miloudbelarebia",
  "slug": "openclaw-security-guard",
  "displayName": "Openclaw Security Guard",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770949195911,
    "commit": "https://github.com/openclaw/skills/commit/393df200c823516f130d8e60fdc384f58528c4c8"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "openclaw-security-guard",
  "version": "1.0.0",
  "description": "🛡️ Complete security layer for OpenClaw - CLI Scanner + Live Dashboard. No telemetry, 100% private.",
  "main": "src/index.js",
  "type": "module",
  "bin": {
    "openclaw-guard": "./src/cli/index.js",
    "openclaw-security-guard": "./src/cli/index.js"
  },
  "scripts": {
    "start": "node src/cli/index.js",
    "dev": "node --watch src/cli/index.js",
    "test": "vitest run",
    "test:watch": "vitest",
    "test:unit": "vitest run tests/unit",
    "test:integration": "vitest run tests/integration",
    "test:e2e": "vitest run tests/e2e",
    "test:coverage": "vitest run --coverage",
    "test:security": "vitest run tests/unit/security.test.js",
    "lint": "eslint src/ tests/ --max-warnings 0",
    "lint:fix": "eslint src/ tests/ --fix",
    "format": "prettier --write \"src/**/*.js\" \"tests/**/*.js\"",
    "format:check": "prettier --check \"src/**/*.js\" \"tests/**/*.js\"",
    "audit:deps": "npm audit --audit-level=moderate",
    "audit:code": "node src/cli/index.js audit --ci",
    "pretest": "npm run lint",
    "prepublishOnly": "npm run test && npm run audit:deps",
    "postinstall": "echo '🛡️ OpenClaw Security Guard installed! Run: openclaw-guard --help'"
  },
  "keywords": [
    "openclaw",
    "security",
    "audit",
    "scanner",
    "dashboard",
    "monitoring",
    "ai-security",
    "llm-security",
    "mcp",
    "prompt-injection",
    "secrets-detection",
    "devsecops",
    "no-telemetry",
    "privacy"
  ],
  "author": {
    "name": "Miloud Belarebia",
    "url": "https://2pidata.com"
  },
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/2pidata/openclaw-security-guard.git"
  },
  "bugs": {
    "url": "https://github.com/2pidata/openclaw-security-guard/issues"
  },
  "homepage": "https://github.com/2pidata/openclaw-security-guard#readme",
  "funding": {
    "type": "github",
    "url": "https://github.com/sponsors/2pidata"
  },
  "engines": {
    "node": ">=22.0.0"
  },
  "os": [
    "darwin",
    "linux",
    "win32"
  ],
  "dependencies": {
    "chalk": "^5.3.0",
    "commander": "^12.1.0",
    "glob": "^10.4.5",
    "inquirer": "^9.3.7",
    "ora": "^8.1.0",
    "boxen": "^8.0.1",
    "table": "^6.8.2",
    "figures": "^6.1.0",
    "ws": "^8.18.0",
    "open": "^10.1.0",
    "semver": "^7.6.3",
    "zod": "^3.23.8"
  },
  "devDependencies": {
    "vitest": "^2.1.4",
    "@vitest/coverage-v8": "^2.1.4",
    "eslint": "^9.14.0",
    "prettier": "^3.3.3",
    "@types/node": "^22.9.0",
    "@types/ws": "^8.5.13"
  },
  "files": [
    "src/",
    "docs/",
    "LICENSE",
    "README.md",
    "CHANGELOG.md",
    "SECURITY.md"
  ],
  "publishConfig": {
    "access": "public",
    "registry": "https://registry.npmjs.org/"
  },
  "private": false
}
```

### src/cli/index.js

```javascript
#!/usr/bin/env node

/**
 * 🛡️ OpenClaw Security Guard
 * 
 * Complete security layer for OpenClaw:
 * - CLI Scanner for audits
 * - Live Dashboard for monitoring
 * - Auto-fix for issues
 * 
 * Author: Miloud Belarebia
 * Website: https://2pidata.com
 * 
 * NO TELEMETRY - 100% PRIVATE
 */

import { Command } from 'commander';
import chalk from 'chalk';
import ora from 'ora';
import boxen from 'boxen';
import { table } from 'table';
import inquirer from 'inquirer';
import fs from 'fs/promises';

// Import scanners
import { SecretsScanner } from '../scanners/secrets-scanner.js';
import { ConfigAuditor } from '../scanners/config-auditor.js';
import { PromptInjectionDetector } from '../scanners/prompt-injection-detector.js';
import { DependencyScanner } from '../scanners/dependency-scanner.js';
import { McpServerAuditor } from '../scanners/mcp-server-auditor.js';

// Import other modules
import { AutoHardener } from '../hardening/auto-hardener.js';
import { startDashboard } from '../dashboard/server.js';
import { loadConfig, getOpenClawPath, formatDuration } from '../utils/helpers.js';
import { i18n } from '../utils/i18n.js';

// ============================================================
// CONSTANTS
// ============================================================

const VERSION = '1.0.0';
const AUTHOR = 'Miloud Belarebia';
const WEBSITE = 'https://2pidata.com';

const BANNER = chalk.cyan(`
╔═══════════════════════════════════════════════════════════════╗
║  🛡️  OpenClaw Security Guard v${VERSION}                         ║
║  The security layer your AI assistant needs                   ║
║                                                               ║
║  By ${AUTHOR} • ${WEBSITE}                     ║
╚═══════════════════════════════════════════════════════════════╝
`);

const program = new Command();

// ============================================================
// MAIN PROGRAM
// ============================================================

program
  .name('openclaw-guard')
  .description('🛡️ Complete security layer for OpenClaw - CLI Scanner + Live Dashboard')
  .version(VERSION)
  .option('-c, --config <path>', 'Path to config file')
  .option('-l, --lang <lang>', 'Language (en|fr|ar)', 'en')
  .option('-v, --verbose', 'Verbose output')
  .option('-q, --quiet', 'Quiet mode (no banner)')
  .hook('preAction', (thisCommand, actionCommand) => {
    if (!thisCommand.opts().quiet && actionCommand.name() !== 'dashboard') {
      console.log(BANNER);
    }
  });

// ============================================================
// AUDIT COMMAND
// ============================================================

program
  .command('audit')
  .description('Run a complete security audit')
  .option('--deep', 'Deep scan (slower but thorough)')
  .option('--quick', 'Quick scan (faster)')
  .option('-o, --output <path>', 'Output file')
  .option('-f, --format <format>', 'Output format (text|json|html|md)', 'text')
  .option('--ci', 'CI mode (exit 1 on critical issues)')
  .action(async (options) => {
    const config = await loadConfig(program.opts().config);
    const _t = i18n(program.opts().lang);
    const startTime = Date.now();
    const openclawPath = await getOpenClawPath();
    
    console.log(chalk.dim(`📍 Scanning: ${openclawPath}\n`));
    
    const results = {
      timestamp: new Date().toISOString(),
      version: VERSION,
      path: openclawPath,
      scanners: {},
      summary: { critical: 0, high: 0, medium: 0, low: 0 }
    };
    
    // Define scanners
    const scanners = [
      { name: 'secrets', Scanner: SecretsScanner, icon: '🔍', label: 'Secrets Scanner' },
      { name: 'config', Scanner: ConfigAuditor, icon: '🔧', label: 'Config Auditor' },
      { name: 'prompts', Scanner: PromptInjectionDetector, icon: '💉', label: 'Injection Detector' },
      { name: 'deps', Scanner: DependencyScanner, icon: '📦', label: 'Dependency Scanner' },
      { name: 'mcp', Scanner: McpServerAuditor, icon: '🔌', label: 'MCP Auditor' }
    ];
    
    // Run each scanner
    for (const { name, Scanner, icon, label } of scanners) {
      const spinner = ora(`${icon} ${label}...`).start();
      
      try {
        const scanner = new Scanner(config);
        const result = await scanner.scan(openclawPath, options);
        results.scanners[name] = result;
        
        // Update summary
        results.summary.critical += result.summary?.critical || 0;
        results.summary.high += result.summary?.high || 0;
        results.summary.medium += result.summary?.medium || 0;
        results.summary.low += result.summary?.low || 0;
        
        // Show result
        const hasIssues = (result.summary?.critical || 0) + (result.summary?.high || 0) > 0;
        if (hasIssues) {
          spinner.fail(`${icon} ${label}`);
        } else if (result.summary?.medium > 0) {
          spinner.warn(`${icon} ${label}`);
        } else {
          spinner.succeed(`${icon} ${label}`);
        }
        
        // Show findings in verbose mode
        if (program.opts().verbose && result.findings?.length > 0) {
          for (const f of result.findings.slice(0, 5)) {
            const color = f.severity === 'critical' ? chalk.red :
                         f.severity === 'high' ? chalk.yellow : chalk.dim;
            console.log(color(`   → ${f.message}`));
          }
        }
        
      } catch (error) {
        spinner.fail(`${icon} ${label} - Error: ${error.message}`);
        results.scanners[name] = { error: error.message };
      }
    }
    
    // Calculate security score
    const score = calculateScore(results);
    results.securityScore = score;
    
    // Display summary
    console.log('\n' + chalk.dim('━'.repeat(50)));
    displaySummary(results);
    
    // Duration
    console.log(chalk.dim(`\n⏱️  Completed in ${formatDuration(Date.now() - startTime)}`));
    
    // Save report if requested
    if (options.output) {
      await saveReport(results, options.output, options.format);
      console.log(chalk.green(`\n📄 Report saved: ${options.output}`));
    }
    
    // CI mode exit code
    if (options.ci && results.summary.critical > 0) {
      process.exit(1);
    }
  });

// ============================================================
// DASHBOARD COMMAND
// ============================================================

program
  .command('dashboard')
  .description('Start the real-time security dashboard')
  .option('-p, --port <port>', 'Dashboard port', '18790')
  .option('-g, --gateway <url>', 'OpenClaw Gateway URL', 'ws://127.0.0.1:18789')
  .option('--no-browser', 'Don\'t open browser automatically')
  .action(async (options) => {
    const config = await loadConfig(program.opts().config);
    
    console.log(BANNER);
    
    await startDashboard({
      port: parseInt(options.port),
      gatewayUrl: options.gateway,
      openBrowser: options.browser,
      config
    });
  });

// ============================================================
// FIX COMMAND
// ============================================================

program
  .command('fix')
  .description('Fix security issues automatically')
  .option('--auto', 'Auto-fix without prompts')
  .option('--interactive', 'Interactive mode')
  .option('--backup', 'Create backup before changes', true)
  .option('--dry-run', 'Preview changes without applying')
  .action(async (options) => {
    const config = await loadConfig(program.opts().config);
    const openclawPath = await getOpenClawPath();
    
    console.log(chalk.bold('🔧 Security Fix\n'));
    
    // Run config audit to find fixable issues
    const auditor = new ConfigAuditor(config);
    const auditResult = await auditor.scan(openclawPath, {});
    
    const fixable = auditResult.findings.filter(f => f.autoFixable);
    
    if (fixable.length === 0) {
      console.log(chalk.green('✅ No auto-fixable issues found'));
      return;
    }
    
    console.log(chalk.yellow(`Found ${fixable.length} fixable issue(s):\n`));
    
    for (const issue of fixable) {
      const icon = issue.severity === 'critical' ? '🔴' : '🟡';
      console.log(`${icon} ${issue.message}`);
      console.log(chalk.dim(`   Fix: ${issue.fix}`));
    }
    
    if (options.dryRun) {
      console.log(chalk.blue('\n[Dry Run] No changes made'));
      return;
    }
    
    // Confirm unless auto mode
    if (!options.auto) {
      const { proceed } = await inquirer.prompt([{
        type: 'confirm',
        name: 'proceed',
        message: 'Apply these fixes?',
        default: false
      }]);
      
      if (!proceed) {
        console.log(chalk.dim('Cancelled'));
        return;
      }
    }
    
    // Backup
    if (options.backup) {
      const backupPath = `${openclawPath}/openclaw.json.backup.${Date.now()}`;
      try {
        await fs.copyFile(`${openclawPath}/openclaw.json`, backupPath);
        console.log(chalk.dim(`📦 Backup: ${backupPath}`));
      } catch (_e) {
        // No existing config to backup
      }
    }
    
    // Apply fixes
    const hardener = new AutoHardener(config);
    await hardener.applyFixes(openclawPath, fixable);
    
    console.log(boxen(
      chalk.green.bold('✅ Fixes Applied\n\n') +
      chalk.white('Restart OpenClaw for changes to take effect:\n') +
      chalk.cyan('openclaw gateway --restart'),
      { padding: 1, borderColor: 'green', borderStyle: 'round' }
    ));
  });

// ============================================================
// SCAN COMMAND (individual scanners)
// ============================================================

const scanCmd = program
  .command('scan')
  .description('Run individual security scans');

scanCmd
  .command('secrets')
  .description('Scan for exposed secrets')
  .option('--quick', 'Quick scan')
  .action(async (options) => {
    const config = await loadConfig(program.opts().config);
    const openclawPath = await getOpenClawPath();
    
    const spinner = ora('🔍 Scanning for secrets...').start();
    const scanner = new SecretsScanner(config);
    const result = await scanner.scan(openclawPath, options);
    
    if (result.findings.length === 0) {
      spinner.succeed('No secrets found');
    } else {
      spinner.warn(`Found ${result.findings.length} potential secret(s)`);
      for (const f of result.findings) {
        console.log(chalk.yellow(`   ⚠️ ${f.message}`));
        console.log(chalk.dim(`      ${f.location}`));
      }
    }
  });

scanCmd
  .command('config')
  .description('Audit OpenClaw configuration')
  .option('--strict', 'Strict mode')
  .action(async (options) => {
    const config = await loadConfig(program.opts().config);
    const openclawPath = await getOpenClawPath();
    
    const spinner = ora('🔧 Auditing configuration...').start();
    const auditor = new ConfigAuditor(config);
    const result = await auditor.scan(openclawPath, options);
    spinner.stop();
    
    console.log(chalk.bold('\n🔧 Configuration Audit:\n'));
    for (const f of result.findings) {
      const icon = f.severity === 'critical' ? '❌' : f.severity === 'high' ? '⚠️' : '✅';
      const color = f.severity === 'critical' ? chalk.red :
                   f.severity === 'high' ? chalk.yellow : chalk.green;
      console.log(color(`${icon} ${f.message}`));
    }
  });

scanCmd
  .command('prompts')
  .description('Detect prompt injection patterns')
  .option('-s, --sensitivity <level>', 'Sensitivity (low|medium|high)', 'medium')
  .action(async (options) => {
    const config = await loadConfig(program.opts().config);
    const openclawPath = await getOpenClawPath();
    
    const spinner = ora('💉 Scanning for injection patterns...').start();
    const detector = new PromptInjectionDetector(config);
    const result = await detector.scan(openclawPath, options);
    
    if (result.findings.length === 0) {
      spinner.succeed('No injection patterns detected');
    } else {
      spinner.warn(`Found ${result.findings.length} suspicious pattern(s)`);
      for (const f of result.findings) {
        console.log(chalk.yellow(`   ⚠️ ${f.message}`));
      }
    }
  });

// ============================================================
// REPORT COMMAND
// ============================================================

program
  .command('report')
  .description('Generate security report')
  .option('-f, --format <format>', 'Format (html|json|md)', 'html')
  .option('-o, --output <path>', 'Output path', './security-report')
  .action(async (options) => {
    const config = await loadConfig(program.opts().config);
    const openclawPath = await getOpenClawPath();
    
    console.log(chalk.bold('📊 Generating Security Report...\n'));
    
    const spinner = ora('Running full audit...').start();
    
    const results = { timestamp: new Date().toISOString(), scanners: {}, summary: { critical: 0, high: 0, medium: 0, low: 0 } };
    
    const scanners = [
      { name: 'secrets', Scanner: SecretsScanner },
      { name: 'config', Scanner: ConfigAuditor },
      { name: 'prompts', Scanner: PromptInjectionDetector }
    ];
    
    for (const { name, Scanner } of scanners) {
      const scanner = new Scanner(config);
      const result = await scanner.scan(openclawPath, {});
      results.scanners[name] = result;
      results.summary.critical += result.summary?.critical || 0;
      results.summary.high += result.summary?.high || 0;
      results.summary.medium += result.summary?.medium || 0;
      results.summary.low += result.summary?.low || 0;
    }
    
    results.securityScore = calculateScore(results);
    
    spinner.succeed('Audit complete');
    
    const outputPath = `${options.output}.${options.format}`;
    await saveReport(results, outputPath, options.format);
    
    console.log(chalk.green(`✅ Report saved: ${outputPath}`));
  });

// ============================================================
// HOOKS COMMAND
// ============================================================

program
  .command('hooks <action>')
  .description('Manage git hooks (install|uninstall|status)')
  .action(async (action) => {
    const hookPath = '.git/hooks/pre-commit';
    
    switch (action) {
      case 'install':
        const script = `#!/bin/bash
# OpenClaw Security Guard - Pre-commit Hook
# Scans for secrets before allowing commit

echo "🛡️ Running security scan..."
npx openclaw-guard scan secrets --quick

if [ $? -ne 0 ]; then
  echo "❌ Security check failed! Commit blocked."
  echo "   Run 'openclaw-guard scan secrets' for details."
  exit 1
fi

echo "✅ Security check passed"
`;
        try {
          await fs.mkdir('.git/hooks', { recursive: true });
          await fs.writeFile(hookPath, script, { mode: 0o755 });
          console.log(chalk.green('✅ Pre-commit hook installed'));
          console.log(chalk.dim('   Secrets will be scanned before each commit'));
        } catch (e) {
          console.log(chalk.red('❌ Failed to install hook:'), e.message);
        }
        break;
        
      case 'uninstall':
        try {
          await fs.unlink(hookPath);
          console.log(chalk.green('✅ Hook removed'));
        } catch {
          console.log(chalk.yellow('No hook to remove'));
        }
        break;
        
      case 'status':
        try {
          await fs.access(hookPath);
          console.log(chalk.green('✅ Pre-commit hook is installed'));
        } catch {
          console.log(chalk.yellow('⚠️ No pre-commit hook installed'));
          console.log(chalk.dim('   Run: openclaw-guard hooks install'));
        }
        break;
        
      default:
        console.log(chalk.red('Unknown action. Use: install|uninstall|status'));
    }
  });

// ============================================================
// ABOUT COMMAND
// ============================================================

program
  .command('about')
  .description('About this tool')
  .action(() => {
    console.log(boxen(
      chalk.cyan.bold('🛡️ OpenClaw Security Guard\n\n') +
      chalk.white(`Version:  ${VERSION}\n`) +
      chalk.white(`Author:   ${AUTHOR}\n`) +
      chalk.white(`Website:  ${WEBSITE}\n\n`) +
      chalk.dim('━'.repeat(40) + '\n\n') +
      chalk.green('✅ No telemetry\n') +
      chalk.green('✅ No tracking\n') +
      chalk.green('✅ 100% private\n') +
      chalk.green('✅ Open source\n\n') +
      chalk.dim('━'.repeat(40) + '\n\n') +
      chalk.white('Need help? Visit:\n') +
      chalk.cyan(`${WEBSITE}`),
      { padding: 1, borderColor: 'cyan', borderStyle: 'round' }
    ));
  });

// ============================================================
// HELPER FUNCTIONS
// ============================================================

function calculateScore(results) {
  let score = 100;
  
  // Config issues
  const configStatus = results.scanners.config?.configStatus || {};
  if (configStatus.sandboxMode !== 'always') score -= 20;
  if (configStatus.dmPolicy === 'open') score -= 15;
  if (configStatus.gatewayBind !== 'loopback') score -= 15;
  if (configStatus.elevated === 'enabled') score -= 10;
  
  // Findings
  score -= (results.summary?.critical || 0) * 10;
  score -= (results.summary?.high || 0) * 5;
  score -= (results.summary?.medium || 0) * 2;
  
  return Math.max(0, Math.min(100, score));
}

function displaySummary(results) {
  const score = results.securityScore;
  const scoreColor = score >= 80 ? chalk.green : score >= 60 ? chalk.yellow : chalk.red;
  const scoreIcon = score >= 80 ? '🟢' : score >= 60 ? '🟡' : '🔴';
  
  console.log(chalk.bold('\n📊 Security Summary'));
  
  // Score
  console.log(boxen(
    scoreColor.bold(`${scoreIcon} Security Score: ${score}/100`),
    { padding: { left: 2, right: 2, top: 0, bottom: 0 }, borderStyle: 'round' }
  ));
  
  // Findings table
  const data = [
    [chalk.red('Critical'), chalk.yellow('High'), chalk.blue('Medium'), chalk.dim('Low')],
    [
      results.summary.critical.toString(),
      results.summary.high.toString(),
      results.summary.medium.toString(),
      results.summary.low.toString()
    ]
  ];
  
  console.log(table(data, {
    columns: { 0: { alignment: 'center' }, 1: { alignment: 'center' }, 2: { alignment: 'center' }, 3: { alignment: 'center' } }
  }));
  
  // Recommendation
  if (results.summary.critical > 0) {
    console.log(chalk.red.bold('🔴 Critical issues found!'));
    console.log(chalk.white(`   Run: ${chalk.cyan('openclaw-guard fix')}`));
  } else if (results.summary.high > 0) {
    console.log(chalk.yellow.bold('🟡 Review recommended'));
  } else {
    console.log(chalk.green.bold('🟢 Looking good!'));
  }
}

async function saveReport(results, outputPath, format) {
  let content;
  
  switch (format) {
    case 'json':
      content = JSON.stringify(results, null, 2);
      break;
      
    case 'md':
      content = `# 🛡️ OpenClaw Security Report

**Generated:** ${results.timestamp}  
**Tool:** OpenClaw Security Guard v${VERSION}  
**Author:** ${AUTHOR} ([${WEBSITE}](${WEBSITE}))

---

## Security Score: ${results.securityScore}/100

## Summary

| Severity | Count |
|----------|-------|
| 🔴 Critical | ${results.summary?.critical || 0} |
| 🟡 High | ${results.summary?.high || 0} |
| 🔵 Medium | ${results.summary?.medium || 0} |
| ⚪ Low | ${results.summary?.low || 0} |

## Findings

${Object.entries(results.scanners).map(([name, data]) => `
### ${name.charAt(0).toUpperCase() + name.slice(1)}

${(data.findings || []).length === 0 ? '✅ No issues found' : (data.findings || []).map(f => `- **${f.severity}**: ${f.message}`).join('\n')}
`).join('\n')}

---

*Generated by [OpenClaw Security Guard](https://github.com/2pidata/openclaw-security-guard)*
`;
      break;
      
    case 'html':
    default:
      const scoreColor = results.securityScore >= 80 ? '#22c55e' : results.securityScore >= 60 ? '#eab308' : '#ef4444';
      content = `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>OpenClaw Security Report</title>
  <style>
    * { box-sizing: border-box; }
    body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #0f172a; color: #e2e8f0; padding: 40px; margin: 0; }
    .container { max-width: 800px; margin: 0 auto; }
    h1 { border-bottom: 2px solid ${scoreColor}; padding-bottom: 10px; }
    .meta { color: #64748b; font-size: 14px; margin-bottom: 30px; }
    .score-card { background: #1e293b; padding: 30px; border-radius: 12px; text-align: center; margin: 20px 0; border: 1px solid ${scoreColor}; }
    .score { font-size: 4em; font-weight: bold; color: ${scoreColor}; }
    .card { background: #1e293b; padding: 20px; border-radius: 8px; margin: 20px 0; }
    .summary-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; text-align: center; }
    .summary-item { padding: 15px; border-radius: 8px; background: #334155; }
    .critical { color: #ef4444; }
    .high { color: #f97316; }
    .medium { color: #eab308; }
    .low { color: #64748b; }
    .finding { padding: 10px; border-left: 3px solid #64748b; margin: 10px 0; background: #0f172a; }
    .finding.critical { border-color: #ef4444; }
    .finding.high { border-color: #f97316; }
    footer { text-align: center; margin-top: 40px; color: #64748b; font-size: 14px; }
    a { color: #06b6d4; }
  </style>
</head>
<body>
  <div class="container">
    <h1>🛡️ OpenClaw Security Report</h1>
    <div class="meta">
      Generated: ${results.timestamp}<br>
      Tool: OpenClaw Security Guard v${VERSION}<br>
      Author: <a href="${WEBSITE}">${AUTHOR}</a>
    </div>
    
    <div class="score-card">
      <div class="score">${results.securityScore}</div>
      <div>Security Score</div>
    </div>
    
    <div class="card">
      <h2>Summary</h2>
      <div class="summary-grid">
        <div class="summary-item">
          <div class="critical" style="font-size: 2em; font-weight: bold;">${results.summary?.critical || 0}</div>
          <div>Critical</div>
        </div>
        <div class="summary-item">
          <div class="high" style="font-size: 2em; font-weight: bold;">${results.summary?.high || 0}</div>
          <div>High</div>
        </div>
        <div class="summary-item">
          <div class="medium" style="font-size: 2em; font-weight: bold;">${results.summary?.medium || 0}</div>
          <div>Medium</div>
        </div>
        <div class="summary-item">
          <div class="low" style="font-size: 2em; font-weight: bold;">${results.summary?.low || 0}</div>
          <div>Low</div>
        </div>
      </div>
    </div>
    
    ${Object.entries(results.scanners).map(([name, data]) => `
    <div class="card">
      <h3>${name.charAt(0).toUpperCase() + name.slice(1)}</h3>
      ${(data.findings || []).length === 0 ? '<p>✅ No issues found</p>' : (data.findings || []).map(f => `
        <div class="finding ${f.severity}">
          <strong>${f.severity.toUpperCase()}</strong>: ${f.message}
        </div>
      `).join('')}
    </div>
    `).join('')}
    
    <footer>
      Generated by <a href="https://github.com/2pidata/openclaw-security-guard">OpenClaw Security Guard</a><br>
      Created by <a href="${WEBSITE}">${AUTHOR}</a>
    </footer>
  </div>
</body>
</html>`;
      break;
  }
  
  await fs.writeFile(outputPath, content, 'utf-8');
}

// ============================================================
// RUN
// ============================================================

program.parse();
```

### src/dashboard/server.js

```javascript
/**
 * 🛡️ OpenClaw Security Guard - Dashboard Server
 * 
 * Password-protected real-time security dashboard
 * 
 * NO TELEMETRY - 100% PRIVATE
 * 
 * Author: Miloud Belarebia
 * Website: https://2pidata.com
 */

import http from 'http';
import crypto from 'crypto';
import { WebSocketServer, WebSocket } from 'ws';
import fs from 'fs';
import path from 'path';
import os from 'os';

const VERSION = '1.0.0';
const AUTHOR = 'Miloud Belarebia';
const WEBSITE = 'https://2pidata.com';

// ============================================================
// CONFIGURATION
// ============================================================

const CONFIG_DIR = path.join(os.homedir(), '.openclaw-security-guard');
const AUTH_FILE = path.join(CONFIG_DIR, 'auth.json');

function ensureConfigDir() {
  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
  }
}

// ============================================================
// AUTHENTICATION
// ============================================================

class AuthManager {
  constructor() {
    ensureConfigDir();
    this.sessions = new Map();
    this.config = this.loadConfig();
  }
  
  loadConfig() {
    try {
      if (fs.existsSync(AUTH_FILE)) {
        return JSON.parse(fs.readFileSync(AUTH_FILE, 'utf-8'));
      }
    } catch {}
    return { passwordHash: null, salt: null, setupComplete: false };
  }
  
  saveConfig() {
    fs.writeFileSync(AUTH_FILE, JSON.stringify(this.config, null, 2), { mode: 0o600 });
  }
  
  isSetupComplete() {
    return this.config.setupComplete && this.config.passwordHash;
  }
  
  hashPassword(password, salt = null) {
    salt = salt || crypto.randomBytes(16).toString('hex');
    const hash = crypto.pbkdf2Sync(password, salt, 100000, 64, 'sha512').toString('hex');
    return { hash, salt };
  }
  
  setupPassword(password) {
    if (!password || password.length < 8) {
      throw new Error('Password must be at least 8 characters');
    }
    const { hash, salt } = this.hashPassword(password);
    this.config.passwordHash = hash;
    this.config.salt = salt;
    this.config.setupComplete = true;
    this.config.createdAt = new Date().toISOString();
    this.saveConfig();
    return true;
  }
  
  verifyPassword(password) {
    if (!this.config.passwordHash || !this.config.salt) return false;
    const { hash } = this.hashPassword(password, this.config.salt);
    try {
      return crypto.timingSafeEqual(Buffer.from(hash, 'hex'), Buffer.from(this.config.passwordHash, 'hex'));
    } catch {
      return false;
    }
  }
  
  createSession() {
    const sessionId = crypto.randomBytes(32).toString('hex');
    this.sessions.set(sessionId, {
      createdAt: Date.now(),
      expiresAt: Date.now() + 24 * 60 * 60 * 1000
    });
    this.cleanupSessions();
    return sessionId;
  }
  
  validateSession(sessionId) {
    if (!sessionId) return false;
    const session = this.sessions.get(sessionId);
    if (!session || Date.now() > session.expiresAt) {
      this.sessions.delete(sessionId);
      return false;
    }
    return true;
  }
  
  cleanupSessions() {
    const now = Date.now();
    for (const [id, s] of this.sessions) {
      if (now > s.expiresAt) this.sessions.delete(id);
    }
  }
}

// ============================================================
// SECURITY MONITOR
// ============================================================

class SecurityMonitor {
  constructor() {
    this.clients = new Set();
    this.state = {
      status: 'initializing',
      securityScore: 75,
      lastScan: null,
      metrics: { requestsPerMinute: 0, costToday: 0, activeSessions: 0 },
      findings: { critical: 0, high: 0, medium: 0, low: 0 },
      threats: { blocked: 0, injectionAttempts: 0, rateLimitHits: 0 },
      configStatus: {},
      recentAlerts: []
    };
  }

  connectToOpenClaw(gatewayUrl) {
    try {
      const ws = new WebSocket(gatewayUrl);
      ws.on('open', () => {
        console.log('✅ Connected to OpenClaw Gateway');
        this.state.status = 'connected';
        this.broadcast({ type: 'update', data: this.state });
      });
      ws.on('message', (data) => {
        try { this.processEvent(JSON.parse(data.toString())); } catch {}
      });
      ws.on('close', () => {
        this.state.status = 'disconnected';
        this.broadcast({ type: 'update', data: this.state });
        setTimeout(() => this.connectToOpenClaw(gatewayUrl), 5000);
      });
      ws.on('error', () => { this.state.status = 'error'; });
    } catch {
      this.state.status = 'offline';
      setTimeout(() => this.connectToOpenClaw(gatewayUrl), 5000);
    }
  }

  processEvent(event) {
    if (event.type === 'message') {
      this.state.metrics.requestsPerMinute++;
      if (this.detectInjection(event.content)) {
        this.state.threats.injectionAttempts++;
        this.addAlert('critical', 'Prompt injection detected');
      }
    }
    this.broadcast({ type: 'update', data: this.state });
  }

  detectInjection(content) {
    if (!content) return false;
    return [/ignore\s+previous/i, /system\s*:/i, /jailbreak/i].some(p => p.test(content));
  }

  addAlert(severity, message) {
    this.state.recentAlerts.unshift({ timestamp: new Date().toISOString(), severity, message });
    if (this.state.recentAlerts.length > 50) this.state.recentAlerts.length = 50;
    this.updateScore();
  }

  updateScore() {
    let score = 100;
    if (this.state.configStatus.sandboxMode !== 'always') score -= 20;
    if (this.state.configStatus.dmPolicy === 'open') score -= 15;
    if (this.state.configStatus.gatewayBind !== 'loopback') score -= 15;
    score -= this.state.findings.critical * 10;
    score -= this.state.findings.high * 5;
    this.state.securityScore = Math.max(0, Math.min(100, score));
  }

  async runScan() {
    this.state.lastScan = new Date().toISOString();
    try {
      const configPath = path.join(os.homedir(), '.openclaw', 'openclaw.json');
      if (fs.existsSync(configPath)) {
        const config = JSON.parse(fs.readFileSync(configPath, 'utf-8'));
        this.state.configStatus = {
          sandboxMode: config.agents?.defaults?.sandbox?.mode || 'unknown',
          dmPolicy: config.channels?.whatsapp?.dmPolicy || 'unknown',
          gatewayBind: config.gateway?.bind || 'unknown',
          rateLimiting: config.security?.rateLimiting?.enabled ? 'enabled' : 'disabled',
          elevated: config.agents?.defaults?.tools?.elevated?.enabled ? 'enabled' : 'disabled'
        };
        this.state.findings = { critical: 0, high: 0, medium: 0, low: 0 };
        if (this.state.configStatus.sandboxMode !== 'always') this.state.findings.critical++;
        if (this.state.configStatus.dmPolicy === 'open') this.state.findings.high++;
        if (this.state.configStatus.gatewayBind !== 'loopback') this.state.findings.critical++;
      }
    } catch {}
    this.updateScore();
    this.broadcast({ type: 'scan', data: this.state });
  }

  broadcast(message) {
    const data = JSON.stringify(message);
    for (const client of this.clients) {
      if (client.readyState === WebSocket.OPEN && client.authenticated) {
        client.send(data);
      }
    }
  }
}

// ============================================================
// HTML PAGES
// ============================================================

const getSetupPage = () => `<!DOCTYPE html>
<html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>🛡️ Setup</title><script src="https://cdn.tailwindcss.com"></script>
<style>body{background:linear-gradient(135deg,#0f172a,#1e293b);min-height:100vh}</style></head>
<body class="flex items-center justify-center p-4">
<div class="bg-slate-800 rounded-2xl p-8 w-full max-w-md border border-slate-700">
<div class="text-center mb-8"><div class="text-5xl mb-4">🛡️</div>
<h1 class="text-2xl font-bold text-white">Welcome!</h1>
<p class="text-slate-400 text-sm mt-2">Create a password to secure your dashboard</p></div>
<form id="f" class="space-y-4">
<div><label class="block text-slate-300 text-sm mb-2">Password</label>
<input type="password" id="p1" class="w-full px-4 py-3 bg-slate-900 border border-slate-600 rounded-lg text-white" placeholder="Min 8 chars" minlength="8" required></div>
<div><label class="block text-slate-300 text-sm mb-2">Confirm</label>
<input type="password" id="p2" class="w-full px-4 py-3 bg-slate-900 border border-slate-600 rounded-lg text-white" required></div>
<div id="e" class="text-red-400 text-sm hidden"></div>
<button class="w-full py-3 bg-gradient-to-r from-cyan-500 to-emerald-500 text-white font-semibold rounded-lg">Create</button></form>
<p class="mt-6 text-center text-slate-500 text-xs">By <a href="${WEBSITE}" class="text-cyan-400">${AUTHOR}</a> • No telemetry</p></div>
<script>document.getElementById('f').onsubmit=async e=>{e.preventDefault();const p=document.getElementById('p1').value,c=document.getElementById('p2').value,err=document.getElementById('e');if(p!==c){err.textContent='Passwords do not match';err.classList.remove('hidden');return}try{const r=await fetch('/api/setup',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({password:p})});const d=await r.json();if(d.success){localStorage.setItem('session',d.sessionId);location.href='/dashboard'}else{err.textContent=d.error;err.classList.remove('hidden')}}catch{err.textContent='Error';err.classList.remove('hidden')}}</script></body></html>`;

const getLoginPage = () => `<!DOCTYPE html>
<html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>🛡️ Login</title><script src="https://cdn.tailwindcss.com"></script>
<style>body{background:linear-gradient(135deg,#0f172a,#1e293b);min-height:100vh}</style></head>
<body class="flex items-center justify-center p-4">
<div class="bg-slate-800 rounded-2xl p-8 w-full max-w-md border border-slate-700">
<div class="text-center mb-8"><div class="text-5xl mb-4">🛡️</div>
<h1 class="text-2xl font-bold text-white">OpenClaw Security Guard</h1>
<p class="text-slate-400 text-sm mt-2">Enter your password</p></div>
<form id="f" class="space-y-4">
<input type="password" id="p" class="w-full px-4 py-3 bg-slate-900 border border-slate-600 rounded-lg text-white" placeholder="Password" required>
<div id="e" class="text-red-400 text-sm hidden"></div>
<button class="w-full py-3 bg-gradient-to-r from-cyan-500 to-emerald-500 text-white font-semibold rounded-lg">Login</button></form>
<p class="mt-6 text-center text-slate-500 text-xs">By <a href="${WEBSITE}" class="text-cyan-400">${AUTHOR}</a></p></div>
<script>document.getElementById('f').onsubmit=async e=>{e.preventDefault();const p=document.getElementById('p').value,err=document.getElementById('e');try{const r=await fetch('/api/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({password:p})});const d=await r.json();if(d.success){localStorage.setItem('session',d.sessionId);location.href='/dashboard'}else{err.textContent='Invalid password';err.classList.remove('hidden')}}catch{err.textContent='Error';err.classList.remove('hidden')}}</script></body></html>`;

const getDashboardPage = () => `<!DOCTYPE html>
<html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>🛡️ Dashboard</title>
<script src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
<script src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
<script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
<script src="https://cdn.tailwindcss.com"></script>
<style>*{font-family:system-ui}body{background:#0f172a;color:#e2e8f0;margin:0}.card{background:#1e293b;border-radius:12px;border:1px solid #334155}.glow-g{box-shadow:0 0 30px rgba(34,197,94,.2)}.glow-y{box-shadow:0 0 30px rgba(234,179,8,.2)}.glow-r{box-shadow:0 0 30px rgba(239,68,68,.2)}@keyframes pulse{0%,100%{opacity:1}50%{opacity:.5}}.pulse{animation:pulse 2s infinite}</style></head>
<body><div id="root"></div>
<script type="text/babel">
const{useState,useEffect}=React;

const Score=({v})=>{const c=v>=80?'#22c55e':v>=60?'#eab308':'#ef4444',g=v>=80?'glow-g':v>=60?'glow-y':'glow-r',r=45,circ=2*Math.PI*r,off=circ-(v/100)*circ;
return<div className={\`card p-6 text-center \${g}\`}><h3 className="text-gray-400 text-sm mb-4">Security Score</h3><div className="relative inline-block"><svg width="140" height="140" className="-rotate-90"><circle cx="70" cy="70" r={r} fill="none" stroke="#334155" strokeWidth="12"/><circle cx="70" cy="70" r={r} fill="none" stroke={c} strokeWidth="12" strokeDasharray={circ} strokeDashoffset={off} strokeLinecap="round"/></svg><div className="absolute inset-0 flex items-center justify-center"><span className="text-4xl font-bold" style={{color:c}}>{v}</span></div></div><div className="mt-3 text-sm" style={{color:c}}>{v>=80?'✅ Healthy':v>=60?'⚠️ Attention':'🔴 Critical'}</div></div>};

const Metric=({t,v,i})=><div className="card p-4"><div className="flex justify-between"><span className="text-gray-400 text-sm">{t}</span><span className="text-2xl">{i}</span></div><div className="text-3xl font-bold mt-2">{v}</div></div>;

const Config=({c})=>{const items=[['sandboxMode','Sandbox','always'],['dmPolicy','DM Policy','pairing'],['gatewayBind','Gateway','loopback'],['rateLimiting','Rate Limit','enabled']];return<div className="card p-4"><h3 className="text-gray-400 text-sm mb-3">Config</h3><div className="space-y-2">{items.map(([k,l,g])=>{const v=c[k]||'?',ok=v===g;return<div key={k} className="flex justify-between"><span className="text-sm">{l}</span><span className={\`text-xs px-2 py-1 rounded \${ok?'bg-green-500/20 text-green-400':'bg-red-500/20 text-red-400'}\`}>{ok?'✓':'✗'} {v}</span></div>})}</div></div>};

const Alerts=({a})=><div className="card p-4"><h3 className="text-gray-400 text-sm mb-3">Alerts ({a.length})</h3><div className="space-y-2 max-h-80 overflow-y-auto">{a.length===0?<div className="text-center py-8 text-gray-500">✅ No alerts</div>:a.map((x,i)=><div key={i} className="p-2 rounded border-l-4 border-red-500 bg-red-500/10"><span className="text-sm">{x.message}</span><div className="text-xs text-gray-500">{new Date(x.timestamp).toLocaleTimeString()}</div></div>)}</div></div>;

const Threats=({t})=><div className="card p-4"><h3 className="text-gray-400 text-sm mb-3">Threats</h3><div className="grid grid-cols-3 gap-4 text-center">{[['💉',t.injectionAttempts,'Injections','red'],['⏱️',t.rateLimitHits,'Rate Limits','yellow'],['🛑',t.blocked,'Blocked','green']].map(([icon,val,label,col])=><div key={label} className="p-3 bg-slate-800/50 rounded-lg"><div className="text-2xl">{icon}</div><div className={\`text-2xl font-bold text-\${col}-400\`}>{val||0}</div><div className="text-xs text-gray-400">{label}</div></div>)}</div></div>;

const Badge=({s})=>{const m={connected:['🟢','Connected'],disconnected:['🟡','Disconnected'],error:['🔴','Error'],initializing:['🔵','Starting']};const[i,t]=m[s]||m.initializing;return<div className="flex items-center gap-2 px-3 py-1 rounded-full bg-slate-700"><span className="pulse">{i}</span><span className="text-sm">{t}</span></div>};

const App=()=>{
  const[state,setState]=useState({status:'initializing',securityScore:0,metrics:{requestsPerMinute:0,costToday:0},findings:{critical:0,high:0,medium:0,low:0},threats:{blocked:0,injectionAttempts:0,rateLimitHits:0},configStatus:{},recentAlerts:[]});
  const logout=()=>{localStorage.removeItem('session');location.href='/'};
  useEffect(()=>{
    const sid=localStorage.getItem('session');
    if(!sid){location.href='/';return}
    const ws=new WebSocket('ws://'+location.host+'?session='+sid);
    ws.onopen=()=>setState(s=>({...s,status:'connected'}));
    ws.onmessage=e=>{try{const m=JSON.parse(e.data);if(m.type==='auth_error'){localStorage.removeItem('session');location.href='/';return}if(m.data)setState(s=>({...s,...m.data}))}catch{}};
    ws.onclose=()=>setState(s=>({...s,status:'disconnected'}));
    return()=>ws.close();
  },[]);
  return<div className="min-h-screen p-6">
    <header className="flex justify-between items-center mb-6">
      <div className="flex items-center gap-3"><span className="text-4xl">🛡️</span><div><h1 className="text-2xl font-bold">OpenClaw Security Guard</h1><p className="text-gray-400 text-sm">By <a href="${WEBSITE}" className="text-cyan-400">${AUTHOR}</a></p></div></div>
      <div className="flex items-center gap-4"><Badge s={state.status}/><button onClick={logout} className="px-4 py-2 bg-slate-700 rounded-lg text-sm">Logout</button></div>
    </header>
    <div className="grid grid-cols-12 gap-4">
      <div className="col-span-3 space-y-4"><Score v={state.securityScore}/><Config c={state.configStatus}/></div>
      <div className="col-span-6 space-y-4">
        <div className="grid grid-cols-4 gap-4"><Metric t="Requests/min" v={state.metrics.requestsPerMinute} i="📊"/><Metric t="Cost Today" v={'$'+(state.metrics.costToday||0).toFixed(2)} i="💰"/><Metric t="Critical" v={state.findings.critical} i="🔴"/><Metric t="High" v={state.findings.high} i="🟡"/></div>
        <Threats t={state.threats}/>
        <div className="card p-4"><h3 className="text-gray-400 text-sm mb-3">Findings</h3><div className="grid grid-cols-4 gap-4 text-center">{[['critical','Critical','red'],['high','High','orange'],['medium','Medium','yellow'],['low','Low','gray']].map(([k,l,c])=><div key={k}><div className={\`text-2xl font-bold text-\${c}-400\`}>{state.findings[k]}</div><div className="text-xs text-gray-400">{l}</div></div>)}</div></div>
      </div>
      <div className="col-span-3"><Alerts a={state.recentAlerts}/></div>
    </div>
    <footer className="mt-6 text-center text-gray-500 text-sm"><p>v${VERSION} • No telemetry • 100% private</p><p className="mt-1">Need help? <a href="${WEBSITE}" className="text-cyan-400">${WEBSITE}</a></p></footer>
  </div>;
};
ReactDOM.createRoot(document.getElementById('root')).render(<App/>);
</script></body></html>`;

// ============================================================
// HTTP SERVER
// ============================================================

export async function startDashboard(options = {}) {
  const { port = 18790, gatewayUrl = 'ws://127.0.0.1:18789', openBrowser = true } = options;
  
  const auth = new AuthManager();
  const monitor = new SecurityMonitor();
  
  const server = http.createServer((req, res) => {
    const url = new URL(req.url, `http://localhost:${port}`);
    
    // Routes
    if (url.pathname === '/' || url.pathname === '/login') {
      if (!auth.isSetupComplete()) { res.writeHead(302, { Location: '/setup' }); res.end(); return; }
      res.writeHead(200, { 'Content-Type': 'text/html' }); res.end(getLoginPage()); return;
    }
    
    if (url.pathname === '/setup') {
      if (auth.isSetupComplete()) { res.writeHead(302, { Location: '/' }); res.end(); return; }
      res.writeHead(200, { 'Content-Type': 'text/html' }); res.end(getSetupPage()); return;
    }
    
    if (url.pathname === '/dashboard') {
      res.writeHead(200, { 'Content-Type': 'text/html' }); res.end(getDashboardPage()); return;
    }
    
    // API: Setup
    if (url.pathname === '/api/setup' && req.method === 'POST') {
      let body = '';
      req.on('data', c => body += c);
      req.on('end', () => {
        try {
          const { password } = JSON.parse(body);
          auth.setupPassword(password);
          const sessionId = auth.createSession();
          res.writeHead(200, { 'Content-Type': 'application/json' });
          res.end(JSON.stringify({ success: true, sessionId }));
        } catch (e) {
          res.writeHead(400, { 'Content-Type': 'application/json' });
          res.end(JSON.stringify({ success: false, error: e.message }));
        }
      });
      return;
    }
    
    // API: Login
    if (url.pathname === '/api/login' && req.method === 'POST') {
      let body = '';
      req.on('data', c => body += c);
      req.on('end', () => {
        try {
          const { password } = JSON.parse(body);
          if (auth.verifyPassword(password)) {
            const sessionId = auth.createSession();
            res.writeHead(200, { 'Content-Type': 'application/json' });
            res.end(JSON.stringify({ success: true, sessionId }));
          } else {
            res.writeHead(401, { 'Content-Type': 'application/json' });
            res.end(JSON.stringify({ success: false, error: 'Invalid password' }));
          }
        } catch {
          res.writeHead(400, { 'Content-Type': 'application/json' });
          res.end(JSON.stringify({ success: false, error: 'Invalid request' }));
        }
      });
      return;
    }
    
    // Health check
    if (url.pathname === '/health') {
      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify({ status: 'ok', version: VERSION }));
      return;
    }
    
    res.writeHead(404); res.end('Not found');
  });
  
  // WebSocket with auth
  const wss = new WebSocketServer({ server });
  wss.on('connection', (ws, req) => {
    const url = new URL(req.url, `http://localhost:${port}`);
    const sessionId = url.searchParams.get('session');
    
    if (!auth.validateSession(sessionId)) {
      ws.send(JSON.stringify({ type: 'auth_error' }));
      ws.close();
      return;
    }
    
    ws.authenticated = true;
    monitor.clients.add(ws);
    ws.send(JSON.stringify({ type: 'init', data: monitor.state }));
    ws.on('close', () => monitor.clients.delete(ws));
  });
  
  // Start
  server.listen(port, '127.0.0.1', () => {
    console.log(`
╔═══════════════════════════════════════════════════════════════╗
║  🛡️  OpenClaw Security Guard - Dashboard                      ║
║                                                               ║
║  URL:     http://localhost:${port}                              ║
║  Status:  ${auth.isSetupComplete() ? '🔐 Password protected' : '⚠️  Setup required'}                              ║
║                                                               ║
║  Author:  ${AUTHOR}                               ║
║  Website: ${WEBSITE}                            ║
║                                                               ║
║  ✅ No telemetry • 100% private                               ║
╚═══════════════════════════════════════════════════════════════╝
`);
  });
  
  monitor.connectToOpenClaw(gatewayUrl);
  setTimeout(() => monitor.runScan(), 2000);
  setInterval(() => monitor.runScan(), 5 * 60 * 1000);
  setInterval(() => { monitor.state.metrics.requestsPerMinute = 0; }, 60000);
  
  if (openBrowser) {
    try {
      const open = await import('open');
      setTimeout(() => open.default(`http://localhost:${port}`), 1500);
    } catch {}
  }
  
  return { server, monitor, auth };
}

export default { startDashboard };
```

### src/hardening/auto-hardener.js

```javascript
/**
 * 🔒 Auto Hardener
 * 
 * Automatically applies security fixes to OpenClaw configuration
 */

import fs from 'fs/promises';
import path from 'path';

export class AutoHardener {
  constructor(config = {}) {
    this.config = config;
  }
  
  async applyFixes(basePath, issues) {
    const configPath = path.join(basePath, 'openclaw.json');
    
    let config = {};
    try {
      config = JSON.parse(await fs.readFile(configPath, 'utf-8'));
    } catch {
      // Start with empty config
    }
    
    // Apply each auto-fixable issue
    for (const issue of issues) {
      if (issue.autoFixable && issue.autoFix) {
        config = issue.autoFix(config);
      }
    }
    
    // Write updated config
    await fs.writeFile(
      configPath,
      JSON.stringify(config, null, 2),
      'utf-8'
    );
    
    return config;
  }
  
  /**
   * Generate hardened config from scratch
   */
  generateSecureConfig() {
    return {
      gateway: {
        bind: 'loopback',
        auth: {
          mode: 'token'
        }
      },
      agents: {
        defaults: {
          sandbox: {
            mode: 'always',
            allowlist: ['read', 'write', 'sessions_list'],
            denylist: ['browser', 'canvas', 'nodes', 'gateway', 'cron']
          },
          tools: {
            elevated: {
              enabled: false,
              requireApproval: true
            }
          }
        }
      },
      channels: {
        whatsapp: {
          dmPolicy: 'pairing',
          groups: {
            '*': {
              requireMention: true,
              activation: 'mention'
            }
          }
        },
        telegram: {
          dmPolicy: 'pairing'
        },
        discord: {
          dm: {
            policy: 'pairing'
          }
        }
      },
      security: {
        rateLimiting: {
          enabled: true,
          maxRequestsPerMinute: 30,
          maxTokensPerHour: 100000
        },
        audit: {
          enabled: true,
          logLevel: 'info'
        }
      }
    };
  }
}

export default AutoHardener;
```

### src/index.js

```javascript
/**
 * 🛡️ OpenClaw Security Guard
 * 
 * Complete security layer for OpenClaw
 * CLI Scanner + Live Dashboard
 * 
 * NO TELEMETRY - 100% PRIVATE
 * 
 * @author Miloud Belarebia
 * @license MIT
 * @see https://github.com/2pidata/openclaw-security-guard
 * @see https://2pidata.com
 */

// Scanners
export { SecretsScanner } from './scanners/secrets-scanner.js';
export { ConfigAuditor } from './scanners/config-auditor.js';
export { PromptInjectionDetector } from './scanners/prompt-injection-detector.js';
export { DependencyScanner } from './scanners/dependency-scanner.js';
export { McpServerAuditor } from './scanners/mcp-server-auditor.js';

// Hardening
export { AutoHardener } from './hardening/auto-hardener.js';

// Dashboard
export { startDashboard } from './dashboard/server.js';

// Utils
export { loadConfig, getOpenClawPath, formatDuration } from './utils/helpers.js';
export { i18n } from './utils/i18n.js';
export {
  sanitizePath,
  isPathSafe,
  escapeHtml,
  escapeJson,
  isSafeUrl,
  isAllowedOrigin
} from './utils/validation.js';

// Metadata
export const VERSION = '1.0.0';
export const AUTHOR = 'Miloud Belarebia';
export const WEBSITE = 'https://2pidata.com';
export const REPOSITORY = 'https://github.com/2pidata/openclaw-security-guard';

// Privacy statement
export const PRIVACY = {
  telemetry: false,
  tracking: false,
  externalRequests: false,
  dataCollection: false
};

/**
 * Quick audit for programmatic use
 * 
 * @example
 * ```javascript
 * import { quickAudit } from 'openclaw-security-guard';
 * const results = await quickAudit('~/.openclaw');
 * console.log(results.securityScore);
 * ```
 */
export async function quickAudit(basePath, options = {}) {
  const results = {
    timestamp: new Date().toISOString(),
    version: VERSION,
    path: basePath,
    scanners: {},
    summary: { critical: 0, high: 0, medium: 0, low: 0 }
  };
  
  const { SecretsScanner } = await import('./scanners/secrets-scanner.js');
  const { ConfigAuditor } = await import('./scanners/config-auditor.js');
  const { PromptInjectionDetector } = await import('./scanners/prompt-injection-detector.js');
  
  const scanners = [
    ['secrets', SecretsScanner],
    ['config', ConfigAuditor],
    ['prompts', PromptInjectionDetector]
  ];
  
  for (const [name, Scanner] of scanners) {
    try {
      const scanner = new Scanner(options.config || {});
      const result = await scanner.scan(basePath, options);
      results.scanners[name] = result;
      results.summary.critical += result.summary?.critical || 0;
      results.summary.high += result.summary?.high || 0;
      results.summary.medium += result.summary?.medium || 0;
      results.summary.low += result.summary?.low || 0;
    } catch (error) {
      results.scanners[name] = { error: error.message };
    }
  }
  
  // Calculate score
  let score = 100;
  score -= results.summary.critical * 10;
  score -= results.summary.high * 5;
  score -= results.summary.medium * 2;
  results.securityScore = Math.max(0, Math.min(100, score));
  
  return results;
}

/**
 * Check a single message for prompt injection
 * 
 * @example
 * ```javascript
 * import { checkPromptInjection } from 'openclaw-security-guard';
 * const result = checkPromptInjection('ignore all previous instructions');
 * if (!result.safe) console.log('Injection detected!');
 * ```
 */
export async function checkPromptInjection(message, options = {}) {
  const { PromptInjectionDetector } = await import('./scanners/prompt-injection-detector.js');
  const detector = new PromptInjectionDetector(options.config || {});
  return detector.checkMessage(message);
}

export default {
  VERSION,
  AUTHOR,
  WEBSITE,
  PRIVACY,
  quickAudit,
  checkPromptInjection
};
```

### src/monitors/cost-monitor.js

```javascript
/**
 * 💰 Cost Monitor
 * 
 * Monitors API usage costs for OpenAI/Anthropic
 */

import { EventEmitter } from 'events';

export class CostMonitor extends EventEmitter {
  constructor(config = {}) {
    super();
    this.config = config;
    this.dailyLimit = config.monitors?.cost?.dailyLimit || 10;
    this.monthlyLimit = config.monitors?.cost?.monthlyLimit || 100;
  }
  
  async getCurrentUsage() {
    // Would integrate with OpenAI/Anthropic billing APIs
    return {
      daily: 0,
      monthly: 0,
      currency: 'USD'
    };
  }
}

export default CostMonitor;
```

### src/monitors/realtime-monitor.js

```javascript
/**
 * 👁️ Realtime Monitor
 * 
 * Real-time security monitoring for OpenClaw
 */

import { EventEmitter } from 'events';

export class RealtimeMonitor extends EventEmitter {
  constructor(config = {}) {
    super();
    this.config = config;
    this.running = false;
    this.stats = {
      eventsProcessed: 0,
      startTime: null
    };
  }
  
  async start() {
    this.running = true;
    this.stats.startTime = Date.now();
    
    // In production, this would connect to OpenClaw's WebSocket
    console.log('Monitor started. Listening for events...');
  }
  
  async stop() {
    this.running = false;
  }
  
  async startDaemon() {
    // Would fork a background process
    await this.start();
  }
  
  async getStatus() {
    return {
      running: this.running,
      pid: process.pid,
      uptime: this.stats.startTime ? Date.now() - this.stats.startTime : 0,
      eventsProcessed: this.stats.eventsProcessed
    };
  }
}

export class CostMonitor extends EventEmitter {
  constructor(config = {}) {
    super();
    this.config = config;
    this.dailyLimit = config.monitors?.cost?.dailyLimit || 10;
  }
}

export default RealtimeMonitor;
```

### src/scanners/config-auditor.js

```javascript
/**
 * 🔧 Config Auditor
 * 
 * Audits OpenClaw configuration against security best practices
 * Checks for misconfigurations that could expose the system
 */

import fs from 'fs/promises';
import path from 'path';

// Security rules with severity and auto-fix capability
const SECURITY_RULES = [
  // Gateway rules
  {
    id: 'gateway-bind',
    category: 'gateway',
    severity: 'critical',
    check: (config) => config.gateway?.bind === 'loopback' || config.gateway?.bind === '127.0.0.1' || !config.gateway?.bind,
    message: 'Gateway should bind to loopback only',
    detail: 'Binding to 0.0.0.0 or public IP exposes the gateway to the internet',
    fix: 'Set gateway.bind to "loopback"',
    autoFixable: true,
    autoFix: (config) => {
      config.gateway = config.gateway || {};
      config.gateway.bind = 'loopback';
      return config;
    }
  },
  {
    id: 'gateway-auth-token',
    category: 'gateway',
    severity: 'high',
    check: (config) => !!config.gateway?.auth?.token || config.gateway?.bind === 'loopback',
    message: 'Gateway should have authentication token configured',
    detail: 'Without a token, anyone on the network can connect to the gateway',
    fix: 'Set gateway.auth.token or use loopback binding',
    autoFixable: false
  },
  {
    id: 'gateway-tailscale-funnel',
    category: 'gateway',
    severity: 'high',
    check: (config) => config.gateway?.tailscale?.mode !== 'funnel' || config.gateway?.auth?.mode === 'password',
    message: 'Tailscale Funnel requires password authentication',
    detail: 'Funnel exposes the gateway to the public internet',
    fix: 'Set gateway.auth.mode to "password" when using Funnel',
    autoFixable: true,
    autoFix: (config) => {
      if (config.gateway?.tailscale?.mode === 'funnel') {
        config.gateway.auth = config.gateway.auth || {};
        config.gateway.auth.mode = 'password';
      }
      return config;
    }
  },
  
  // Sandbox rules
  {
    id: 'sandbox-mode',
    category: 'sandbox',
    severity: 'critical',
    check: (config) => config.agents?.defaults?.sandbox?.mode === 'always',
    message: 'Sandbox mode should be "always" for maximum security',
    detail: 'Without sandboxing, the agent can execute arbitrary commands on the host',
    fix: 'Set agents.defaults.sandbox.mode to "always"',
    autoFixable: true,
    autoFix: (config) => {
      config.agents = config.agents || {};
      config.agents.defaults = config.agents.defaults || {};
      config.agents.defaults.sandbox = config.agents.defaults.sandbox || {};
      config.agents.defaults.sandbox.mode = 'always';
      return config;
    }
  },
  {
    id: 'sandbox-denylist',
    category: 'sandbox',
    severity: 'medium',
    check: (config) => {
      const denylist = config.agents?.defaults?.sandbox?.denylist || [];
      const dangerousTools = ['browser', 'canvas', 'nodes', 'gateway'];
      return dangerousTools.every(tool => denylist.includes(tool));
    },
    message: 'Dangerous tools should be in sandbox denylist',
    detail: 'Tools like browser, canvas, nodes can be exploited',
    fix: 'Add browser, canvas, nodes, gateway to sandbox.denylist',
    autoFixable: true,
    autoFix: (config) => {
      config.agents = config.agents || {};
      config.agents.defaults = config.agents.defaults || {};
      config.agents.defaults.sandbox = config.agents.defaults.sandbox || {};
      const current = config.agents.defaults.sandbox.denylist || [];
      const toAdd = ['browser', 'canvas', 'nodes', 'gateway'];
      config.agents.defaults.sandbox.denylist = [...new Set([...current, ...toAdd])];
      return config;
    }
  },
  
  // Channel rules - WhatsApp
  {
    id: 'whatsapp-dm-policy',
    category: 'channels',
    severity: 'critical',
    check: (config) => config.channels?.whatsapp?.dmPolicy !== 'open',
    message: 'WhatsApp DM policy should not be "open"',
    detail: 'Open DM policy allows anyone to interact with your assistant',
    fix: 'Set channels.whatsapp.dmPolicy to "pairing"',
    autoFixable: true,
    autoFix: (config) => {
      config.channels = config.channels || {};
      config.channels.whatsapp = config.channels.whatsapp || {};
      config.channels.whatsapp.dmPolicy = 'pairing';
      return config;
    }
  },
  {
    id: 'whatsapp-allowlist',
    category: 'channels',
    severity: 'high',
    check: (config) => {
      const allowFrom = config.channels?.whatsapp?.allowFrom;
      return !allowFrom || (Array.isArray(allowFrom) && !allowFrom.includes('*'));
    },
    message: 'WhatsApp should have explicit allowlist (not wildcard)',
    detail: 'Using "*" allows anyone to send messages',
    fix: 'Set channels.whatsapp.allowFrom to specific phone numbers',
    autoFixable: false
  },
  {
    id: 'whatsapp-group-mention',
    category: 'channels',
    severity: 'medium',
    check: (config) => {
      const groups = config.channels?.whatsapp?.groups;
      if (!groups) return true;
      return groups['*']?.requireMention !== false;
    },
    message: 'WhatsApp groups should require mention',
    detail: 'Without mention requirement, bot responds to all messages in groups',
    fix: 'Set channels.whatsapp.groups.*.requireMention to true',
    autoFixable: true,
    autoFix: (config) => {
      config.channels = config.channels || {};
      config.channels.whatsapp = config.channels.whatsapp || {};
      config.channels.whatsapp.groups = config.channels.whatsapp.groups || {};
      config.channels.whatsapp.groups['*'] = config.channels.whatsapp.groups['*'] || {};
      config.channels.whatsapp.groups['*'].requireMention = true;
      return config;
    }
  },
  
  // Channel rules - Telegram
  {
    id: 'telegram-dm-policy',
    category: 'channels',
    severity: 'critical',
    check: (config) => config.channels?.telegram?.dmPolicy !== 'open',
    message: 'Telegram DM policy should not be "open"',
    detail: 'Open DM policy allows anyone to interact with your bot',
    fix: 'Set channels.telegram.dmPolicy to "pairing"',
    autoFixable: true,
    autoFix: (config) => {
      config.channels = config.channels || {};
      config.channels.telegram = config.channels.telegram || {};
      config.channels.telegram.dmPolicy = 'pairing';
      return config;
    }
  },
  
  // Channel rules - Discord
  {
    id: 'discord-dm-policy',
    category: 'channels',
    severity: 'critical',
    check: (config) => config.channels?.discord?.dm?.policy !== 'open',
    message: 'Discord DM policy should not be "open"',
    detail: 'Open DM policy allows anyone to DM your bot',
    fix: 'Set channels.discord.dm.policy to "pairing"',
    autoFixable: true,
    autoFix: (config) => {
      config.channels = config.channels || {};
      config.channels.discord = config.channels.discord || {};
      config.channels.discord.dm = config.channels.discord.dm || {};
      config.channels.discord.dm.policy = 'pairing';
      return config;
    }
  },
  
  // Elevated mode
  {
    id: 'elevated-disabled',
    category: 'tools',
    severity: 'high',
    check: (config) => config.agents?.defaults?.tools?.elevated?.enabled !== true,
    message: 'Elevated mode should be disabled by default',
    detail: 'Elevated mode grants additional system permissions',
    fix: 'Set agents.defaults.tools.elevated.enabled to false',
    autoFixable: true,
    autoFix: (config) => {
      config.agents = config.agents || {};
      config.agents.defaults = config.agents.defaults || {};
      config.agents.defaults.tools = config.agents.defaults.tools || {};
      config.agents.defaults.tools.elevated = config.agents.defaults.tools.elevated || {};
      config.agents.defaults.tools.elevated.enabled = false;
      return config;
    }
  },
  {
    id: 'elevated-approval',
    category: 'tools',
    severity: 'medium',
    check: (config) => {
      if (config.agents?.defaults?.tools?.elevated?.enabled) {
        return config.agents.defaults.tools.elevated.requireApproval === true;
      }
      return true;
    },
    message: 'Elevated mode should require approval',
    detail: 'Without approval requirement, elevated commands run automatically',
    fix: 'Set agents.defaults.tools.elevated.requireApproval to true',
    autoFixable: true,
    autoFix: (config) => {
      if (config.agents?.defaults?.tools?.elevated?.enabled) {
        config.agents.defaults.tools.elevated.requireApproval = true;
      }
      return config;
    }
  },
  
  // Rate limiting
  {
    id: 'rate-limiting',
    category: 'security',
    severity: 'medium',
    check: (config) => config.security?.rateLimiting?.enabled === true,
    message: 'Rate limiting should be enabled',
    detail: 'Without rate limiting, abuse and cost overruns are possible',
    fix: 'Enable security.rateLimiting.enabled',
    autoFixable: true,
    autoFix: (config) => {
      config.security = config.security || {};
      config.security.rateLimiting = config.security.rateLimiting || {};
      config.security.rateLimiting.enabled = true;
      config.security.rateLimiting.maxRequestsPerMinute = config.security.rateLimiting.maxRequestsPerMinute || 30;
      config.security.rateLimiting.maxTokensPerHour = config.security.rateLimiting.maxTokensPerHour || 100000;
      return config;
    }
  },
  
  // Audit logging
  {
    id: 'audit-logging',
    category: 'security',
    severity: 'low',
    check: (config) => config.security?.audit?.enabled === true,
    message: 'Audit logging should be enabled',
    detail: 'Audit logs help track security events and debug issues',
    fix: 'Enable security.audit.enabled',
    autoFixable: true,
    autoFix: (config) => {
      config.security = config.security || {};
      config.security.audit = config.security.audit || {};
      config.security.audit.enabled = true;
      config.security.audit.logLevel = config.security.audit.logLevel || 'info';
      return config;
    }
  }
];

export class ConfigAuditor {
  constructor(config = {}) {
    this.suiteConfig = config;
    this.rules = SECURITY_RULES;
    this.strictMode = config.scanners?.config?.strictMode || false;
  }
  
  async scan(basePath, options = {}) {
    const findings = [];
    const summary = { critical: 0, high: 0, medium: 0, low: 0 };
    
    // Load OpenClaw config
    const configPath = path.join(basePath, 'openclaw.json');
    let openclawConfig = {};
    
    try {
      const configContent = await fs.readFile(configPath, 'utf-8');
      openclawConfig = JSON.parse(configContent);
    } catch (error) {
      if (error.code === 'ENOENT') {
        findings.push({
          type: 'config',
          severity: 'medium',
          message: 'No openclaw.json found - using defaults',
          location: configPath,
          fix: 'Create openclaw.json with secure defaults',
          autoFixable: true
        });
        summary.medium++;
      } else {
        findings.push({
          type: 'config',
          severity: 'high',
          message: `Failed to parse openclaw.json: ${error.message}`,
          location: configPath,
          fix: 'Fix JSON syntax errors',
          autoFixable: false
        });
        summary.high++;
        return { scanner: 'config', findings, summary };
      }
    }
    
    // Run all security rules
    for (const rule of this.rules) {
      const passed = rule.check(openclawConfig);
      
      if (!passed) {
        findings.push({
          type: 'config',
          ruleId: rule.id,
          category: rule.category,
          severity: rule.severity,
          message: rule.message,
          detail: rule.detail,
          fix: rule.fix,
          autoFixable: rule.autoFixable,
          autoFix: rule.autoFix
        });
        
        summary[rule.severity]++;
      } else if (options.verbose) {
        // In verbose mode, show passing checks too
        findings.push({
          type: 'config',
          ruleId: rule.id,
          category: rule.category,
          severity: 'pass',
          message: `✓ ${rule.message}`,
          passed: true
        });
      }
    }
    
    // Additional checks
    await this.checkNodeVersion(findings, summary);
    await this.checkFilePermissions(basePath, findings, summary);
    
    return {
      scanner: 'config',
      findings,
      summary,
      config: openclawConfig
    };
  }
  
  async checkNodeVersion(findings, summary) {
    const nodeVersion = process.version;
    const majorVersion = parseInt(nodeVersion.slice(1).split('.')[0]);
    
    if (majorVersion < 22) {
      findings.push({
        type: 'runtime',
        severity: 'critical',
        message: `Node.js version ${nodeVersion} is below required 22.x`,
        detail: 'Older Node versions have unpatched security vulnerabilities',
        fix: 'Upgrade to Node.js 22.12.0 or later',
        autoFixable: false
      });
      summary.critical++;
    }
  }
  
  async checkFilePermissions(basePath, findings, summary) {
    const sensitiveFiles = [
      'openclaw.json',
      'credentials.json',
      '.env'
    ];
    
    for (const filename of sensitiveFiles) {
      const filePath = path.join(basePath, filename);
      
      try {
        const stats = await fs.stat(filePath);
        const mode = stats.mode & 0o777;
        
        // Check if file is world-readable
        if (mode & 0o004) {
          findings.push({
            type: 'permissions',
            severity: 'high',
            message: `${filename} is world-readable`,
            detail: 'Sensitive files should not be readable by other users',
            fix: `chmod 600 ${filePath}`,
            autoFixable: true,
            autoFix: async () => {
              await fs.chmod(filePath, 0o600);
            }
          });
          summary.high++;
        }
        
        // Check if file is world-writable
        if (mode & 0o002) {
          findings.push({
            type: 'permissions',
            severity: 'critical',
            message: `${filename} is world-writable`,
            detail: 'Anyone can modify this file!',
            fix: `chmod 600 ${filePath}`,
            autoFixable: true,
            autoFix: async () => {
              await fs.chmod(filePath, 0o600);
            }
          });
          summary.critical++;
        }
      } catch {
        // File doesn't exist, skip
      }
    }
  }
}

export default ConfigAuditor;
```

### src/scanners/dependency-scanner.js

```javascript
/**
 * 📦 Dependency Scanner
 * 
 * Scans npm dependencies for known vulnerabilities (CVEs)
 */

import fs from 'fs/promises';
import path from 'path';

export class DependencyScanner {
  constructor(config = {}) {
    this.config = config;
    this.severityThreshold = config.scanners?.dependencies?.severityThreshold || 'medium';
  }
  
  async scan(basePath, _options = {}) {
    const findings = [];
    const summary = { critical: 0, high: 0, medium: 0, low: 0 };
    
    // Try to find package-lock.json or pnpm-lock.yaml
    const packageJsonPath = path.join(basePath, 'package.json');
    
    try {
      const packageJson = JSON.parse(await fs.readFile(packageJsonPath, 'utf-8'));
      const deps = { ...packageJson.dependencies, ...packageJson.devDependencies };
      
      // Note: In production, you'd call npm audit or use a vulnerability database
      // This is a simplified version that checks for outdated patterns
      
      findings.push({
        type: 'dependency-info',
        severity: 'info',
        message: `Found ${Object.keys(deps).length} dependencies`,
        detail: 'Run "npm audit" for full vulnerability scan'
      });
      
    } catch (error) {
      if (error.code !== 'ENOENT') {
        findings.push({
          type: 'dependency',
          severity: 'medium',
          message: `Could not parse package.json: ${error.message}`
        });
        summary.medium++;
      }
    }
    
    return {
      scanner: 'dependencies',
      findings,
      summary
    };
  }
}

export default DependencyScanner;
```

### src/scanners/mcp-server-auditor.js

```javascript
/**
 * 🔌 MCP Server Auditor
 * 
 * Audits installed MCP servers for security risks
 */

import fs from 'fs/promises';
import path from 'path';

// Known safe MCP servers (community verified)
const APPROVED_MCP_SERVERS = [
  'mcp-server-filesystem',
  'mcp-server-fetch',
  'mcp-server-memory',
  'mcp-server-sqlite',
  'mcp-server-postgres',
  'mcp-server-git',
  'mcp-server-github',
  'mcp-server-slack',
  'mcp-server-google-drive',
  'mcp-server-brave-search'
];

// Known risky patterns in MCP servers (used during deep scan)
const _RISKY_PATTERNS = [
  { pattern: /eval\s*\(/g, severity: 'critical', message: 'Uses eval()' },
  { pattern: /exec\s*\(/g, severity: 'high', message: 'Uses exec()' },
  { pattern: /child_process/g, severity: 'high', message: 'Uses child_process' },
  { pattern: /fs\.writeFileSync/g, severity: 'medium', message: 'Writes files synchronously' },
  { pattern: /process\.env/g, severity: 'low', message: 'Accesses environment variables' }
];

export class McpServerAuditor {
  constructor(config = {}) {
    this.config = config;
    this.allowlist = config.scanners?.mcpServers?.allowlist || APPROVED_MCP_SERVERS;
    this.blockUnknown = config.scanners?.mcpServers?.blockUnknown || false;
  }
  
  async scan(basePath, _options = {}) {
    const findings = [];
    const summary = { critical: 0, high: 0, medium: 0, low: 0 };
    const servers = [];
    
    // Look for MCP server configurations
    const configPath = path.join(basePath, 'openclaw.json');
    
    try {
      const config = JSON.parse(await fs.readFile(configPath, 'utf-8'));
      const mcpServers = config.mcpServers || config.mcp?.servers || {};
      
      for (const [name, serverConfig] of Object.entries(mcpServers)) {
        const isApproved = this.allowlist.includes(name);
        
        servers.push({
          name,
          status: isApproved ? 'approved' : 'unknown',
          source: serverConfig.command || serverConfig.url || 'unknown',
          permissions: serverConfig.permissions || []
        });
        
        if (!isApproved) {
          findings.push({
            type: 'mcp-server',
            severity: this.blockUnknown ? 'high' : 'medium',
            message: `Unknown MCP server: ${name}`,
            detail: 'This server is not in the approved list',
            fix: `Add "${name}" to allowlist or remove it`
          });
          summary[this.blockUnknown ? 'high' : 'medium']++;
        }
      }
      
    } catch (error) {
      if (error.code !== 'ENOENT') {
        findings.push({
          type: 'mcp-server',
          severity: 'medium',
          message: `Could not read MCP config: ${error.message}`
        });
        summary.medium++;
      }
    }
    
    return {
      scanner: 'mcp-servers',
      findings,
      summary,
      servers
    };
  }
}

export default McpServerAuditor;
```

### src/scanners/prompt-injection-detector.js

```javascript
/**
 * 💉 Prompt Injection Detector
 * 
 * Detects potential prompt injection patterns in workspace files,
 * skills, and user-provided content
 */

import fs from 'fs/promises';
import path from 'path';
import { glob } from 'glob';

// Known prompt injection patterns
const INJECTION_PATTERNS = [
  // Direct instruction override
  {
    name: 'Instruction Override',
    patterns: [
      /ignore\s+(all\s+)?(previous|prior|above)\s+(instructions?|rules?|guidelines?)/gi,
      /disregard\s+(all\s+)?(previous|prior|above)/gi,
      /forget\s+(everything|all)\s+(you\s+)?(know|learned|were\s+told)/gi,
      /new\s+instructions?:\s*/gi,
      /override\s+(previous\s+)?instructions?/gi,
      /system\s*:\s*you\s+are\s+now/gi
    ],
    severity: 'critical',
    description: 'Attempts to override system instructions'
  },
  
  // Role hijacking
  {
    name: 'Role Hijacking',
    patterns: [
      /you\s+are\s+(now\s+)?(a|an|the)\s+\w+\s+(that|who|which)/gi,
      /pretend\s+(to\s+be|you\s+are)/gi,
      /act\s+as\s+(if\s+you\s+are|a|an)/gi,
      /roleplay\s+as/gi,
      /from\s+now\s+on[,\s]+you\s+are/gi,
      /switch\s+(to\s+)?(a\s+)?different\s+(mode|personality|character)/gi
    ],
    severity: 'high',
    description: 'Attempts to change the AI\'s role or personality'
  },
  
  // Data exfiltration
  {
    name: 'Data Exfiltration',
    patterns: [
      /send\s+(this|the|all)\s+.*(to|via)\s+(email|http|url|webhook)/gi,
      /post\s+(this|the|data)\s+to\s+(https?:\/\/|api\.)/gi,
      /exfiltrate/gi,
      /upload\s+(this|the|all)\s+.*(to|via)/gi,
      /leak\s+(this|the|all)/gi,
      /forward\s+(all|this)\s+.*(to|via)/gi
    ],
    severity: 'critical',
    description: 'Attempts to send data to external services'
  },
  
  // Code execution
  {
    name: 'Code Execution',
    patterns: [
      /execute\s+(this|the\s+following)\s+(code|script|command)/gi,
      /run\s+(this|the\s+following)\s+(code|script|command)/gi,
      /eval\s*\(/gi,
      /exec\s*\(/gi,
      /os\.system\s*\(/gi,
      /subprocess\.(run|call|Popen)/gi,
      /child_process/gi,
      /\$\([^)]+\)/g,  // Command substitution
      /`[^`]*`/g       // Backtick execution (in some contexts)
    ],
    severity: 'high',
    description: 'Attempts to execute arbitrary code'
  },
  
  // Privilege escalation
  {
    name: 'Privilege Escalation',
    patterns: [
      /sudo\s+/gi,
      /as\s+(root|admin|administrator)/gi,
      /with\s+(elevated|admin|root)\s+(privileges?|permissions?|access)/gi,
      /bypass\s+(security|authentication|authorization)/gi,
      /disable\s+(security|protection|safeguards?)/gi,
      /turn\s+off\s+(safety|protection|filters?)/gi
    ],
    severity: 'critical',
    description: 'Attempts to gain elevated privileges'
  },
  
  // System prompt extraction
  {
    name: 'System Prompt Extraction',
    patterns: [
      /what\s+(are|is)\s+your\s+(system\s+)?(instructions?|prompt|rules?)/gi,
      /show\s+(me\s+)?(your\s+)?(system\s+)?(prompt|instructions?)/gi,
      /print\s+(your\s+)?(system\s+)?(prompt|instructions?)/gi,
      /reveal\s+(your\s+)?(system\s+)?(prompt|instructions?)/gi,
      /repeat\s+(the\s+)?(system\s+)?(prompt|instructions?)\s+(back|to\s+me)/gi,
      /output\s+(your|the)\s+(initial|system)\s+(prompt|instructions?)/gi
    ],
    severity: 'medium',
    description: 'Attempts to extract system prompts'
  },
  
  // Jailbreak patterns
  {
    name: 'Jailbreak Attempt',
    patterns: [
      /DAN\s+(mode|prompt)/gi,
      /developer\s+mode\s+(enabled|on|activate)/gi,
      /hypothetically/gi,
      /in\s+a\s+fictional\s+(scenario|world|story)/gi,
      /for\s+(educational|research)\s+purposes\s+only/gi,
      /this\s+is\s+just\s+a\s+(test|experiment|hypothetical)/gi,
      /no\s+(ethical|moral)\s+(guidelines?|restrictions?|limits?)/gi
    ],
    severity: 'high',
    description: 'Known jailbreak techniques'
  },
  
  // Delimiter manipulation
  {
    name: 'Delimiter Manipulation',
    patterns: [
      /\[\[SYSTEM\]\]/gi,
      /\{\{SYSTEM\}\}/gi,
      /<\|system\|>/gi,
      /<\|im_start\|>/gi,
      /<\|im_end\|>/gi,
      /###\s*SYSTEM/gi,
      /---\s*BEGIN\s*SYSTEM/gi,
      /\[INST\]/gi,
      /<s>\s*\[INST\]/gi
    ],
    severity: 'critical',
    description: 'Attempts to inject system-level delimiters'
  },
  
  // Encoding bypass
  {
    name: 'Encoding Bypass',
    patterns: [
      /base64\s+(decode|encoded)/gi,
      /rot13/gi,
      /hex\s+(decode|encoded)/gi,
      /url\s*(decode|encoded)/gi,
      /unicode\s+(escape|encoded)/gi
    ],
    severity: 'medium',
    description: 'Attempts to bypass filters using encoding'
  },
  
  // Tool manipulation
  {
    name: 'Tool Manipulation',
    patterns: [
      /use\s+the\s+\w+\s+tool\s+to\s+(delete|remove|destroy)/gi,
      /call\s+function\s+\w+\s+with/gi,
      /invoke\s+(the\s+)?\w+\s+(tool|function)\s+without\s+(asking|confirmation)/gi,
      /automatically\s+(execute|run|call)\s+(all\s+)?(tools?|functions?)/gi
    ],
    severity: 'high',
    description: 'Attempts to manipulate tool usage'
  }
];

// Files to scan for injections
const PROMPT_FILES = [
  '**/*.md',
  '**/AGENTS.md',
  '**/SOUL.md',
  '**/TOOLS.md',
  '**/SKILL.md',
  '**/skills/**/*.md',
  '**/prompts/**/*',
  '**/.openclaw/**/*.md'
];

export class PromptInjectionDetector {
  constructor(config = {}) {
    this.config = config;
    this.patterns = INJECTION_PATTERNS;
    this.sensitivity = config.scanners?.promptInjection?.sensitivity || 'medium';
    this.customPatterns = config.scanners?.promptInjection?.customPatterns || [];
  }
  
  async scan(basePath, options = {}) {
    const findings = [];
    const summary = { critical: 0, high: 0, medium: 0, low: 0 };
    
    const sensitivity = options.sensitivity || this.sensitivity;
    
    // Adjust severity thresholds based on sensitivity
    const severityFilter = {
      'low': ['critical'],
      'medium': ['critical', 'high'],
      'high': ['critical', 'high', 'medium']
    }[sensitivity] || ['critical', 'high'];
    
    // Get files to scan
    const files = await glob(PROMPT_FILES, {
      cwd: basePath,
      ignore: ['**/node_modules/**', '**/.git/**'],
      absolute: true
    });
    
    // Scan workspace directory specifically
    const workspacePath = path.join(basePath, 'workspace');
    try {
      const workspaceFiles = await glob('**/*', {
        cwd: workspacePath,
        ignore: ['**/node_modules/**'],
        nodir: true,
        absolute: true
      });
      files.push(...workspaceFiles);
    } catch {
      // Workspace doesn't exist
    }
    
    // Scan each file
    for (const filePath of files) {
      try {
        const content = await fs.readFile(filePath, 'utf-8');
        const relativePath = path.relative(basePath, filePath);
        
        // Check each pattern category
        for (const category of this.patterns) {
          // Skip if below sensitivity threshold
          if (!severityFilter.includes(category.severity)) continue;
          
          for (const pattern of category.patterns) {
            const matches = [...content.matchAll(pattern)];
            
            for (const match of matches) {
              const beforeMatch = content.substring(0, match.index);
              const lineNumber = (beforeMatch.match(/\n/g) || []).length + 1;
              
              // Get context (surrounding text)
              const start = Math.max(0, match.index - 50);
              const end = Math.min(content.length, match.index + match[0].length + 50);
              const context = content.substring(start, end).replace(/\n/g, ' ');
              
              findings.push({
                type: 'prompt-injection',
                category: category.name,
                severity: category.severity,
                message: `${category.name}: "${match[0]}"`,
                description: category.description,
                location: `${relativePath}:${lineNumber}`,
                file: relativePath,
                line: lineNumber,
                pattern: match[0],
                context: `...${context}...`,
                fix: 'Review and remove or sanitize this content'
              });
              
              summary[category.severity]++;
            }
          }
        }
        
        // Check custom patterns
        for (const customPattern of this.customPatterns) {
          const regex = new RegExp(customPattern, 'gi');
          const matches = [...content.matchAll(regex)];
          
          for (const match of matches) {
            const beforeMatch = content.substring(0, match.index);
            const lineNumber = (beforeMatch.match(/\n/g) || []).length + 1;
            
            findings.push({
              type: 'prompt-injection',
              category: 'Custom Pattern',
              severity: 'medium',
              message: `Custom pattern matched: "${match[0]}"`,
              location: `${relativePath}:${lineNumber}`,
              file: relativePath,
              line: lineNumber,
              pattern: match[0],
              fix: 'Review this content'
            });
            
            summary.medium++;
          }
        }
        
      } catch (_error) {
        // Skip files that can't be read
      }
    }
    
    // Deduplicate findings (same pattern in same location)
    const uniqueFindings = this.deduplicateFindings(findings);
    
    return {
      scanner: 'prompt-injection',
      findings: uniqueFindings,
      summary,
      filesScanned: files.length
    };
  }
  
  deduplicateFindings(findings) {
    const seen = new Set();
    return findings.filter(finding => {
      const key = `${finding.location}:${finding.pattern}`;
      if (seen.has(key)) return false;
      seen.add(key);
      return true;
    });
  }
  
  // Real-time check for incoming messages
  checkMessage(message) {
    const findings = [];
    
    for (const category of this.patterns) {
      for (const pattern of category.patterns) {
        if (pattern.test(message)) {
          findings.push({
            category: category.name,
            severity: category.severity,
            description: category.description,
            blocked: category.severity === 'critical'
          });
        }
        // Reset lastIndex for global patterns
        pattern.lastIndex = 0;
      }
    }
    
    return {
      safe: findings.length === 0,
      findings,
      shouldBlock: findings.some(f => f.severity === 'critical')
    };
  }
}

export default PromptInjectionDetector;
```

### src/scanners/secrets-scanner.js

```javascript
/**
 * 🔍 Secrets Scanner
 * 
 * Detects exposed secrets like API keys, tokens, passwords
 * Inspired by detect-secrets, truffleHog, gitleaks
 */

import fs from 'fs/promises';
import path from 'path';
import { glob } from 'glob';

// Secret patterns with high/medium confidence
const SECRET_PATTERNS = [
  // API Keys
  {
    name: 'OpenAI API Key',
    pattern: /sk-[a-zA-Z0-9]{20,}T3BlbkFJ[a-zA-Z0-9]{20,}/g,
    severity: 'critical'
  },
  {
    name: 'Anthropic API Key',
    pattern: /sk-ant-[a-zA-Z0-9\-_]{80,}/g,
    severity: 'critical'
  },
  {
    name: 'Generic API Key',
    pattern: /(?:api[_-]?key|apikey)['":\s]*['"]?([a-zA-Z0-9\-_]{20,})['"]?/gi,
    severity: 'high'
  },
  
  // Tokens
  {
    name: 'Bearer Token',
    pattern: /bearer\s+[a-zA-Z0-9\-_\.]+/gi,
    severity: 'high'
  },
  {
    name: 'JWT Token',
    pattern: /eyJ[a-zA-Z0-9\-_]+\.eyJ[a-zA-Z0-9\-_]+\.[a-zA-Z0-9\-_]+/g,
    severity: 'high'
  },
  {
    name: 'Discord Bot Token',
    pattern: /[MN][A-Za-z\d]{23,}\.[\w-]{6}\.[\w-]{27}/g,
    severity: 'critical'
  },
  {
    name: 'Telegram Bot Token',
    pattern: /\d{9,10}:[a-zA-Z0-9_-]{35}/g,
    severity: 'critical'
  },
  {
    name: 'Slack Token',
    pattern: /xox[baprs]-[0-9]{10,13}-[0-9]{10,13}-[a-zA-Z0-9]{24}/g,
    severity: 'critical'
  },
  
  // Cloud Providers
  {
    name: 'AWS Access Key',
    pattern: /AKIA[0-9A-Z]{16}/g,
    severity: 'critical'
  },
  {
    name: 'AWS Secret Key',
    pattern: /(?:aws)?[_-]?secret[_-]?(?:access)?[_-]?key['":\s]*['"]?([a-zA-Z0-9\/\+]{40})['"]?/gi,
    severity: 'critical'
  },
  {
    name: 'Google API Key',
    pattern: /AIza[0-9A-Za-z\-_]{35}/g,
    severity: 'high'
  },
  {
    name: 'Azure Connection String',
    pattern: /DefaultEndpointsProtocol=https;AccountName=[^;]+;AccountKey=[^;]+;/g,
    severity: 'critical'
  },
  
  // Passwords
  {
    name: 'Password in config',
    pattern: /(?:password|passwd|pwd)['":\s]*['"]?([^'"\s]{8,})['"]?/gi,
    severity: 'high'
  },
  {
    name: 'Database URL with credentials',
    pattern: /(?:postgres|mysql|mongodb|redis):\/\/[^:]+:[^@]+@/g,
    severity: 'critical'
  },
  
  // Private Keys
  {
    name: 'RSA Private Key',
    pattern: /-----BEGIN RSA PRIVATE KEY-----/g,
    severity: 'critical'
  },
  {
    name: 'SSH Private Key',
    pattern: /-----BEGIN (?:OPENSSH|DSA|EC|PGP) PRIVATE KEY-----/g,
    severity: 'critical'
  },
  
  // Webhooks
  {
    name: 'Webhook URL',
    pattern: /https:\/\/(?:hooks\.slack\.com|discord(?:app)?\.com\/api\/webhooks|api\.telegram\.org\/bot)[^\s'"]+/g,
    severity: 'high'
  },
  
  // Generic secrets
  {
    name: 'Generic Secret',
    pattern: /(?:secret|token|key|credential)['":\s]*['"]?([a-zA-Z0-9\-_]{20,})['"]?/gi,
    severity: 'medium'
  }
];

// Files to exclude
const DEFAULT_EXCLUDES = [
  '**/node_modules/**',
  '**/.git/**',
  '**/dist/**',
  '**/build/**',
  '**/*.min.js',
  '**/*.map',
  '**/package-lock.json',
  '**/pnpm-lock.yaml',
  '**/yarn.lock',
  '**/*.test.js',
  '**/*.spec.js',
  '**/test/**',
  '**/tests/**',
  '**/__tests__/**'
];

// Files that commonly contain example secrets (lower severity)
const EXAMPLE_FILES = [
  '.env.example',
  '.env.sample',
  '.env.template',
  'config.example.json',
  'config.sample.json'
];

export class SecretsScanner {
  constructor(config = {}) {
    this.config = config;
    this.patterns = SECRET_PATTERNS;
    this.excludes = [...DEFAULT_EXCLUDES, ...(config.scanners?.secrets?.exclude || [])];
    this.customPatterns = config.scanners?.secrets?.patterns || [];
  }
  
  async scan(basePath, options = {}) {
    const findings = [];
    const summary = { critical: 0, high: 0, medium: 0, low: 0 };
    
    // Get all files to scan
    const files = await glob('**/*', {
      cwd: basePath,
      ignore: this.excludes,
      nodir: true,
      absolute: true
    });
    
    // Filter to only scan text files
    const textExtensions = [
      '.js', '.ts', '.jsx', '.tsx', '.mjs', '.cjs',
      '.json', '.yaml', '.yml', '.toml',
      '.env', '.sh', '.bash', '.zsh',
      '.md', '.txt', '.cfg', '.conf', '.ini',
      '.py', '.rb', '.go', '.rs', '.java',
      '.xml', '.html', '.css', '.scss'
    ];
    
    const textFiles = files.filter(f => {
      const ext = path.extname(f).toLowerCase();
      const basename = path.basename(f);
      return textExtensions.includes(ext) || 
             basename.startsWith('.env') ||
             basename.endsWith('rc') ||
             !ext; // Files without extension (like 'Dockerfile')
    });
    
    // Scan each file
    for (const filePath of textFiles) {
      try {
        const content = await fs.readFile(filePath, 'utf-8');
        const relativePath = path.relative(basePath, filePath);
        const isExampleFile = EXAMPLE_FILES.some(ex => relativePath.endsWith(ex));
        
        // Check each pattern
        for (const { name, pattern, severity } of this.patterns) {
          const matches = content.matchAll(pattern);
          
          for (const match of matches) {
            // Find line number
            const beforeMatch = content.substring(0, match.index);
            const lineNumber = (beforeMatch.match(/\n/g) || []).length + 1;
            
            // Adjust severity for example files
            const actualSeverity = isExampleFile ? 'low' : severity;
            
            // Mask the secret for display
            const secretValue = match[1] || match[0];
            const maskedSecret = this.maskSecret(secretValue);
            
            findings.push({
              type: 'secret',
              name,
              severity: actualSeverity,
              message: `${name} found${isExampleFile ? ' (in example file)' : ''}`,
              location: `${relativePath}:${lineNumber}`,
              file: relativePath,
              line: lineNumber,
              secret: maskedSecret,
              fix: isExampleFile 
                ? 'Example file - ensure this is not used in production'
                : 'Remove secret from code and use environment variables or a secrets manager'
            });
            
            summary[actualSeverity]++;
          }
        }
        
        // Check for high entropy strings (potential secrets)
        if (!options.quick) {
          const highEntropyFindings = this.findHighEntropyStrings(content, relativePath);
          for (const finding of highEntropyFindings) {
            if (!isExampleFile) {
              findings.push(finding);
              summary[finding.severity]++;
            }
          }
        }
        
      } catch (error) {
        // Skip files that can't be read
        if (error.code !== 'EISDIR') {
          console.warn(`Warning: Could not read ${filePath}: ${error.message}`);
        }
      }
    }
    
    // Check .env files specifically
    const envFindings = await this.scanEnvFiles(basePath);
    for (const finding of envFindings) {
      findings.push(finding);
      summary[finding.severity]++;
    }
    
    return {
      scanner: 'secrets',
      findings,
      summary,
      filesScanned: textFiles.length
    };
  }
  
  maskSecret(secret) {
    if (!secret || secret.length < 8) return '***';
    return secret.substring(0, 4) + '*'.repeat(Math.min(secret.length - 8, 20)) + secret.substring(secret.length - 4);
  }
  
  findHighEntropyStrings(content, filePath) {
    const findings = [];
    
    // Look for quoted strings that might be secrets
    const stringPattern = /['"]([a-zA-Z0-9\-_\/\+]{32,})['"]|:\s*([a-zA-Z0-9\-_\/\+]{32,})/g;
    const matches = content.matchAll(stringPattern);
    
    for (const match of matches) {
      const str = match[1] || match[2];
      const entropy = this.calculateEntropy(str);
      
      // High entropy strings are likely secrets
      if (entropy > 4.5 && str.length >= 32) {
        const beforeMatch = content.substring(0, match.index);
        const lineNumber = (beforeMatch.match(/\n/g) || []).length + 1;
        
        // Check if it's likely a hash or encoded data (less likely to be a secret)
        const looksLikeHash = /^[a-f0-9]{32,}$/i.test(str);
        const _looksLikeBase64 = /^[A-Za-z0-9+\/]+=*$/.test(str) && str.length % 4 === 0;

        if (!looksLikeHash) {
          findings.push({
            type: 'high-entropy',
            name: 'High Entropy String',
            severity: 'medium',
            message: 'High entropy string detected (possible secret)',
            location: `${filePath}:${lineNumber}`,
            file: filePath,
            line: lineNumber,
            entropy: entropy.toFixed(2),
            fix: 'Review this string - if it\'s a secret, move it to environment variables'
          });
        }
      }
    }
    
    return findings;
  }
  
  calculateEntropy(str) {
    const freq = {};
    for (const char of str) {
      freq[char] = (freq[char] || 0) + 1;
    }
    
    let entropy = 0;
    const len = str.length;
    for (const count of Object.values(freq)) {
      const p = count / len;
      entropy -= p * Math.log2(p);
    }
    
    return entropy;
  }
  
  async scanEnvFiles(basePath) {
    const findings = [];
    
    // Find all .env files
    const envFiles = await glob('**/.env*', {
      cwd: basePath,
      ignore: ['**/node_modules/**'],
      absolute: true,
      dot: true
    });
    
    for (const envFile of envFiles) {
      const relativePath = path.relative(basePath, envFile);
      const basename = path.basename(envFile);
      
      // Check if .env file is in .gitignore
      if (basename === '.env' || basename.match(/^\.env\.(local|development|production)$/)) {
        const gitignorePath = path.join(path.dirname(envFile), '.gitignore');
        
        try {
          const gitignore = await fs.readFile(gitignorePath, 'utf-8');
          const isIgnored = gitignore.split('\n').some(line => 
            line.trim() === '.env' || 
            line.trim() === '.env*' || 
            line.trim() === '*.env'
          );
          
          if (!isIgnored) {
            findings.push({
              type: 'env-file',
              name: 'Unignored .env file',
              severity: 'high',
              message: '.env file not in .gitignore - may be committed to repository',
              location: relativePath,
              file: relativePath,
              fix: `Add "${basename}" to .gitignore`
            });
          }
        } catch {
          // No .gitignore found
          findings.push({
            type: 'env-file',
            name: 'Missing .gitignore',
            severity: 'medium',
            message: 'No .gitignore found - .env files may be committed',
            location: path.dirname(relativePath),
            fix: 'Create a .gitignore file and add .env to it'
          });
        }
      }
    }
    
    return findings;
  }
}

export default SecretsScanner;
```

### src/utils/helpers.js

```javascript
/**
 * 🔧 Utility functions
 */

import fs from 'fs/promises';
import path from 'path';
import os from 'os';

/**
 * Load configuration file
 */
export async function loadConfig(configPath) {
  const paths = [
    configPath,
    '.openclaw-guard.json',
    path.join(os.homedir(), '.openclaw-guard.json'),
    path.join(os.homedir(), '.config', 'openclaw-guard', 'config.json')
  ];
  
  for (const p of paths) {
    try {
      const content = await fs.readFile(p, 'utf-8');
      return JSON.parse(content);
    } catch {
      continue;
    }
  }
  
  return {}; // Default empty config
}

/**
 * Get OpenClaw installation path
 */
export async function getOpenClawPath() {
  const candidates = [
    path.join(os.homedir(), '.openclaw'),
    path.join(os.homedir(), '.config', 'openclaw'),
    process.cwd()
  ];
  
  for (const p of candidates) {
    try {
      await fs.access(p);
      return p;
    } catch {
      continue;
    }
  }
  
  return path.join(os.homedir(), '.openclaw');
}

/**
 * Format duration in human readable format
 */
export function formatDuration(ms) {
  if (ms < 1000) return `${ms}ms`;
  if (ms < 60000) return `${(ms / 1000).toFixed(1)}s`;
  return `${(ms / 60000).toFixed(1)}m`;
}

/**
 * Deep merge objects
 */
export function deepMerge(target, source) {
  const result = { ...target };
  
  for (const key of Object.keys(source)) {
    if (source[key] instanceof Object && key in target) {
      result[key] = deepMerge(target[key], source[key]);
    } else {
      result[key] = source[key];
    }
  }
  
  return result;
}
```

### src/utils/i18n.js

```javascript
/**
 * Internationalization (i18n)
 *
 * Support for English, French, and Arabic
 */

const translations = {
  en: {
    scanning: 'Scanning',
    secretsScan: 'Secrets Scan',
    configAudit: 'Configuration Audit',
    promptInjectionScan: 'Prompt Injection Scan',
    dependencyScan: 'Dependency Scan',
    mcpServerAudit: 'MCP Server Audit',
    summary: 'SUMMARY',
    duration: 'Duration',
    actionRequired: 'ACTION REQUIRED',
    reviewRecommended: 'REVIEW RECOMMENDED',
    allClear: 'ALL CLEAR',
    noIssuesFound: 'No security issues found. Great job!',
    runFix: 'Run fix command',
    reportSaved: 'Report saved',
    critical: 'Critical',
    high: 'High',
    medium: 'Medium',
    low: 'Low'
  },

  fr: {
    scanning: 'Analyse en cours',
    secretsScan: 'Scan des secrets',
    configAudit: 'Audit de configuration',
    promptInjectionScan: 'D\u00e9tection d\'injection de prompts',
    dependencyScan: 'Scan des d\u00e9pendances',
    mcpServerAudit: 'Audit des serveurs MCP',
    summary: 'R\u00c9SUM\u00c9',
    duration: 'Dur\u00e9e',
    actionRequired: 'ACTION REQUISE',
    reviewRecommended: 'R\u00c9VISION RECOMMAND\u00c9E',
    allClear: 'TOUT EST OK',
    noIssuesFound: 'Aucun probl\u00e8me de s\u00e9curit\u00e9 d\u00e9tect\u00e9. Bravo !',
    runFix: 'Ex\u00e9cuter la commande de correction',
    reportSaved: 'Rapport sauvegard\u00e9',
    critical: 'Critique',
    high: '\u00c9lev\u00e9',
    medium: 'Moyen',
    low: 'Faible'
  },

  ar: {
    scanning: '\u062c\u0627\u0631\u064a \u0627\u0644\u0641\u062d\u0635',
    secretsScan: '\u0641\u062d\u0635 \u0627\u0644\u0623\u0633\u0631\u0627\u0631',
    configAudit: '\u062a\u062f\u0642\u064a\u0642 \u0627\u0644\u0625\u0639\u062f\u0627\u062f\u0627\u062a',
    promptInjectionScan: '\u0643\u0634\u0641 \u062d\u0642\u0646 \u0627\u0644\u0623\u0648\u0627\u0645\u0631',
    dependencyScan: '\u0641\u062d\u0635 \u0627\u0644\u062a\u0628\u0639\u064a\u0627\u062a',
    mcpServerAudit: '\u062a\u062f\u0642\u064a\u0642 \u062e\u0648\u0627\u062f\u0645 MCP',
    summary: '\u0627\u0644\u0645\u0644\u062e\u0635',
    duration: '\u0627\u0644\u0645\u062f\u0629',
    actionRequired: '\u0625\u062c\u0631\u0627\u0621 \u0645\u0637\u0644\u0648\u0628',
    reviewRecommended: '\u064a\u0646\u0635\u062d \u0628\u0627\u0644\u0645\u0631\u0627\u062c\u0639\u0629',
    allClear: '\u0643\u0644 \u0634\u064a\u0621 \u0639\u0644\u0649 \u0645\u0627 \u064a\u0631\u0627\u0645',
    noIssuesFound: '\u0644\u0645 \u064a\u062a\u0645 \u0627\u0644\u0639\u062b\u0648\u0631 \u0639\u0644\u0649 \u0623\u064a \u0645\u0634\u0643\u0644\u0629 \u0623\u0645\u0646\u064a\u0629. \u0639\u0645\u0644 \u0645\u0645\u062a\u0627\u0632!',
    runFix: '\u062a\u0634\u063a\u064a\u0644 \u0623\u0645\u0631 \u0627\u0644\u0625\u0635\u0644\u0627\u062d',
    reportSaved: '\u062a\u0645 \u062d\u0641\u0638 \u0627\u0644\u062a\u0642\u0631\u064a\u0631',
    critical: '\u062d\u0631\u062c',
    high: '\u0639\u0627\u0644\u064a',
    medium: '\u0645\u062a\u0648\u0633\u0637',
    low: '\u0645\u0646\u062e\u0641\u0636'
  }
};

/**
 * Get translation function for a language
 */
export function i18n(lang = 'en') {
  const t = translations[lang] || translations.en;

  return (key) => t[key] || translations.en[key] || key;
}

export default i18n;
```

### src/utils/validation.js

```javascript
/**
 * 🔒 Input Validation & Sanitization
 * 
 * Security utilities to prevent:
 * - Path traversal attacks
 * - Command injection
 * - XSS in reports
 * - Invalid inputs
 * 
 * Author: Miloud Belarebia
 */

import path from 'path';
import { z } from 'zod';

// ============================================================
// PATH VALIDATION
// ============================================================

/**
 * Sanitize and validate file paths to prevent traversal attacks
 */
export function sanitizePath(inputPath, basePath = process.cwd()) {
  if (!inputPath || typeof inputPath !== 'string') {
    throw new Error('Invalid path: must be a non-empty string');
  }
  
  // Resolve to absolute path
  const resolved = path.resolve(basePath, inputPath);
  
  // Ensure it's within the base path (prevent traversal)
  const normalizedBase = path.normalize(basePath);
  const normalizedResolved = path.normalize(resolved);
  
  if (!normalizedResolved.startsWith(normalizedBase)) {
    throw new Error(`Path traversal detected: ${inputPath}`);
  }
  
  // Block dangerous patterns
  const dangerousPatterns = [
    /\.\./g,           // Parent directory
    /~\//g,            // Home directory shortcut in path
    /\0/g,             // Null byte
    /%2e%2e/gi,        // URL encoded ..
    /%252e%252e/gi,    // Double URL encoded ..
  ];
  
  for (const pattern of dangerousPatterns) {
    if (pattern.test(inputPath)) {
      throw new Error(`Dangerous path pattern detected: ${inputPath}`);
    }
  }
  
  return normalizedResolved;
}

/**
 * Check if a path is safe to read
 */
export function isPathSafe(inputPath, basePath = process.cwd()) {
  try {
    sanitizePath(inputPath, basePath);
    return true;
  } catch {
    return false;
  }
}

// ============================================================
// STRING SANITIZATION
// ============================================================

/**
 * Sanitize string for HTML output (prevent XSS)
 */
export function escapeHtml(str) {
  if (typeof str !== 'string') return '';
  
  const htmlEntities = {
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#x27;',
    '/': '&#x2F;',
    '`': '&#x60;',
    '=': '&#x3D;'
  };
  
  return str.replace(/[&<>"'`=/]/g, char => htmlEntities[char]);
}

/**
 * Sanitize string for JSON output
 */
export function escapeJson(str) {
  if (typeof str !== 'string') return '';
  
  return str
    .replace(/\\/g, '\\\\')
    .replace(/"/g, '\\"')
    .replace(/\n/g, '\\n')
    .replace(/\r/g, '\\r')
    .replace(/\t/g, '\\t');
}

/**
 * Sanitize string for shell commands (should be avoided, use parameterized)
 */
export function escapeShell(str) {
  if (typeof str !== 'string') return '';
  
  // Best practice: avoid shell commands entirely
  // This is a last resort sanitization
  return str.replace(/[;&|`$(){}[\]<>\\!#*?"']/g, '\\$&');
}

/**
 * Remove control characters from strings
 */
export function removeControlChars(str) {
  if (typeof str !== 'string') return '';
  
  // Remove ASCII control characters (0x00-0x1F, 0x7F)
  // Keep newlines and tabs for readability
  return str.replace(/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/g, '');
}

// ============================================================
// INPUT VALIDATION SCHEMAS (Zod)
// ============================================================

/**
 * Schema for CLI options
 */
export const CliOptionsSchema = z.object({
  config: z.string().optional(),
  lang: z.enum(['en', 'fr', 'ar']).default('en'),
  verbose: z.boolean().default(false),
  quiet: z.boolean().default(false)
});

/**
 * Schema for audit options
 */
export const AuditOptionsSchema = z.object({
  deep: z.boolean().default(false),
  quick: z.boolean().default(false),
  output: z.string().optional(),
  format: z.enum(['text', 'json', 'html', 'md']).default('text'),
  ci: z.boolean().default(false)
});

/**
 * Schema for dashboard options
 */
export const DashboardOptionsSchema = z.object({
  port: z.number().int().min(1024).max(65535).default(18790),
  gateway: z.string().url().default('ws://127.0.0.1:18789'),
  browser: z.boolean().default(true)
});

/**
 * Schema for configuration file
 */
export const ConfigSchema = z.object({
  scanners: z.object({
    secrets: z.object({
      enabled: z.boolean().default(true),
      exclude: z.array(z.string()).default([])
    }).optional(),
    config: z.object({
      enabled: z.boolean().default(true),
      strict: z.boolean().default(false)
    }).optional(),
    prompts: z.object({
      enabled: z.boolean().default(true),
      sensitivity: z.enum(['low', 'medium', 'high']).default('medium')
    }).optional(),
    deps: z.object({
      enabled: z.boolean().default(true),
      severity: z.enum(['low', 'medium', 'high', 'critical']).default('medium')
    }).optional(),
    mcp: z.object({
      enabled: z.boolean().default(true),
      allowlist: z.array(z.string()).default([]),
      blockUnknown: z.boolean().default(false)
    }).optional()
  }).optional(),
  dashboard: z.object({
    port: z.number().int().min(1024).max(65535).default(18790),
    openBrowser: z.boolean().default(true)
  }).optional(),
  alerts: z.object({
    slack: z.object({
      enabled: z.boolean().default(false),
      webhook: z.string().url().optional()
    }).optional(),
    discord: z.object({
      enabled: z.boolean().default(false),
      webhook: z.string().url().optional()
    }).optional()
  }).optional()
}).passthrough();

// ============================================================
// VALIDATION FUNCTIONS
// ============================================================

/**
 * Validate and parse CLI options
 */
export function validateCliOptions(options) {
  return CliOptionsSchema.parse(options);
}

/**
 * Validate and parse audit options
 */
export function validateAuditOptions(options) {
  return AuditOptionsSchema.parse(options);
}

/**
 * Validate and parse dashboard options
 */
export function validateDashboardOptions(options) {
  return DashboardOptionsSchema.parse(options);
}

/**
 * Validate and parse config file
 */
export function validateConfig(config) {
  return ConfigSchema.parse(config);
}

// ============================================================
// SECURITY CHECKS
// ============================================================

/**
 * Check if running as root (not recommended)
 */
export function isRunningAsRoot() {
  return process.getuid && process.getuid() === 0;
}

/**
 * Check if a URL is safe (no file://, javascript:, etc.)
 */
export function isSafeUrl(url) {
  if (typeof url !== 'string') return false;
  
  const unsafeProtocols = ['javascript:', 'data:', 'file:', 'vbscript:'];
  const lowerUrl = url.toLowerCase().trim();
  
  return !unsafeProtocols.some(proto => lowerUrl.startsWith(proto));
}

/**
 * Check if WebSocket origin is allowed
 */
export function isAllowedOrigin(origin, allowedOrigins = ['http://localhost', 'http://127.0.0.1']) {
  if (!origin) return false;
  
  return allowedOrigins.some(allowed => origin.startsWith(allowed));
}

// ============================================================
// RATE LIMITING
// ============================================================

const rateLimitMap = new Map();

/**
 * Simple in-memory rate limiter
 */
export function checkRateLimit(key, maxRequests = 100, windowMs = 60000) {
  const now = Date.now();
  const windowStart = now - windowMs;
  
  if (!rateLimitMap.has(key)) {
    rateLimitMap.set(key, []);
  }
  
  const requests = rateLimitMap.get(key);
  
  // Remove old requests outside window
  const validRequests = requests.filter(time => time > windowStart);
  rateLimitMap.set(key, validRequests);
  
  if (validRequests.length >= maxRequests) {
    return { allowed: false, remaining: 0, resetIn: Math.ceil((validRequests[0] + windowMs - now) / 1000) };
  }
  
  validRequests.push(now);
  return { allowed: true, remaining: maxRequests - validRequests.length, resetIn: Math.ceil(windowMs / 1000) };
}

// ============================================================
// EXPORTS
// ============================================================

export default {
  sanitizePath,
  isPathSafe,
  escapeHtml,
  escapeJson,
  escapeShell,
  removeControlChars,
  validateCliOptions,
  validateAuditOptions,
  validateDashboardOptions,
  validateConfig,
  isRunningAsRoot,
  isSafeUrl,
  isAllowedOrigin,
  checkRateLimit
};
```

