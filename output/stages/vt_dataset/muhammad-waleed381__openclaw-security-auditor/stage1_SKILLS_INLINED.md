---
name: openclaw-security-audit
description: Audit OpenClaw configuration for security risks and generate a remediation report using the user's configured LLM.
metadata:
  openclaw:
    requires:
      bins: ["cat", "jq"]
    os: ["darwin", "linux", "windows"]
---

# OpenClaw Security Audit Skill

Local-only skill that audits `~/.openclaw/openclaw.json`, runs 15+ security
checks, and generates a detailed report using the user's existing LLM
configuration. No external APIs or keys required.

## When to Use This Skill

- The user asks for a security audit of their OpenClaw instance.
- The user wants a remediation checklist for configuration risks.
- The user is preparing an OpenClaw deployment and wants a hardening review.

## How It Works

1. Read config with standard tools (`cat`, `jq`).
2. Extract security-relevant settings (NEVER actual secrets).
3. Build a structured findings object with metadata only.
4. Pass findings to the user's LLM via OpenClaw's normal agent flow.
5. Generate a markdown report with severity ratings and fixes.

## Inputs

- target_config_path (optional): Path to OpenClaw config file.
  - default: ~/.openclaw/openclaw.json

## Outputs

- Markdown report including:
  - Overall risk score (0-100)
  - Findings categorized by severity (Critical/High/Medium/Low)
  - Each finding with description, why it matters, how to fix, example config
  - Prioritized remediation roadmap

## Security Checks (15+)

1. API keys hardcoded in config (vs environment variables)
2. Weak or missing gateway authentication tokens
3. Unsafe gateway.bind settings (0.0.0.0 without proper auth)
4. Missing channel access controls (allowFrom not set)
5. Unsafe tool policies (elevated tools without restrictions)
6. Sandbox disabled when it should be enabled
7. Missing rate limits on channels
8. Secrets potentially exposed in logs
9. Outdated OpenClaw version
10. Insecure WhatsApp configuration
11. Insecure Telegram configuration
12. Insecure Discord configuration
13. Missing audit logging for privileged actions
14. Overly permissive file system access scopes
15. Unrestricted webhook endpoints
16. Insecure default admin credentials

## Data Handling Rules

- Strip all secrets before analysis.
- Only report metadata such as present/missing/configured.
- Do not log or emit actual key values.
- Use local-only execution; no network calls.

## Example Findings Object (Redacted)

```json
{
  "config_path": "~/.openclaw/openclaw.json",
  "openclaw_version": "present",
  "gateway": {
    "bind": "0.0.0.0",
    "auth_token": "missing"
  },
  "channels": {
    "allowFrom": "missing",
    "rate_limits": "missing"
  },
  "secrets": {
    "hardcoded": "detected"
  },
  "tool_policies": {
    "elevated": "unrestricted"
  }
}
```

## Report Format

The report must include:

- Overall risk score (0-100)
- Severity buckets: Critical, High, Medium, Low
- Each finding: description, why it matters, how to fix, example config
- Prioritized remediation roadmap

## Skill Flow (Pseudo)

```text
read_config_path = input.target_config_path || ~/.openclaw/openclaw.json
raw_config = cat(read_config_path)
json = jq parse raw_config
metadata = extract_security_metadata(json)
findings = build_findings(metadata)
report = openclaw.agent.analyze(findings, format=markdown)
return report
```

## Notes

- Uses the user's existing OpenClaw LLM configuration (Opus, GPT, Gemini, and
  local models).
- No external APIs or special model access are required.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2025-02-XX

### Added

- Initial release
- 15+ security checks
- AI-powered analysis
- Risk scoring
- Detailed fix instructions
- Privacy-focused design

### CONTRIBUTING.md

# Contributing

Thank you for contributing to OpenClaw Security Auditor. We welcome bug
reports, new security checks, documentation improvements, and code
contributions.

## Reporting Bugs

Please use the GitHub issue templates so we can reproduce and fix issues quickly:

- Bug report: `/.github/ISSUE_TEMPLATE/bug_report.md`

Include:

- What you expected to happen
- What actually happened
- Steps to reproduce
- Your OpenClaw version and OS

## Suggesting New Security Checks

We love new check ideas. Use the "New security check" template and include:

- The risk you want to detect
- Why it matters
- How to detect it from `openclaw.json` metadata
- Suggested remediation guidance

## Pull Request Process

1. Fork the repo and create a branch with a descriptive name.
2. Keep changes focused and scoped.
3. Update docs and examples if behavior changes.
4. Ensure tests or checks (if any) pass.
5. Open a PR using the provided template.

## Code Style Expectations

- Keep Markdown clear and concise.
- Use consistent headings and list formatting.
- Prefer ASCII characters in documentation.
- Avoid logging or exposing secrets; use redacted examples only.

## Testing Requirements

There are no automated tests yet. Please:

- Validate Markdown formatting visually.
- Ensure examples use redacted values.
- Confirm the skill text does not require external APIs.

## Community Guidelines

- Be respectful and constructive.
- Focus on security and user safety.
- Assume good intent and help others succeed.

### README.md

# OpenClaw Security Auditor

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Stars](https://img.shields.io/github/stars/Muhammad-Waleed381/Openclaw-Security-Auditor?style=flat)](https://github.com/Muhammad-Waleed381/Openclaw-Security-Auditor)
[![Version](https://img.shields.io/badge/version-1.0.0-success.svg)](https://github.com/Muhammad-Waleed381/Openclaw-Security-Auditor/releases)

Comprehensive security auditing for your OpenClaw instance

## Features

- 🔍 15+ automated security checks
- 🤖 AI-powered analysis using YOUR existing LLM
- 📊 Risk scoring and prioritization
- 🛠️ Step-by-step fix instructions
- 🔒 Privacy-focused (secrets never exposed)
- ⚡ Zero configuration required

## Quick Start

```bash
clawhub install openclaw-security-auditor
```

Then ask your OpenClaw bot: "Run security audit"

## What It Checks

- API keys hardcoded in config vs environment variables
- Weak or missing gateway authentication tokens
- Unsafe `gateway.bind` settings (0.0.0.0 without proper auth)
- Missing channel access controls (`allowFrom` not set)
- Unsafe tool policies (elevated tools without restrictions)
- Sandbox disabled when it should be enabled
- Missing rate limits on channels
- Secrets potentially exposed in logs
- Outdated OpenClaw version
- Insecure WhatsApp configuration
- Insecure Telegram configuration
- Insecure Discord configuration
- Missing audit logging for privileged actions
- Overly permissive file system access scopes
- Unrestricted webhook endpoints
- Insecure default admin credentials

## Example Output

```markdown
# OpenClaw Security Audit Report

Overall Risk Score: 74/100

## Critical
- Missing gateway authentication token
  - Why it matters: Unauthenticated access enables full remote control.
  - How to fix: Set `gateway.authToken` and rotate any exposed tokens.
  - Example:
    gateway:
      authToken: ${OPENCLAW_GATEWAY_TOKEN}

## High
- `gateway.bind` set to 0.0.0.0 with weak auth
  - Why it matters: Public exposure without strong auth increases attack surface.
  - How to fix: Bind to localhost or enforce strong auth + allowlist.

## Remediation Roadmap

1. Enable gateway authentication and rotate tokens.
2. Restrict gateway bind address or add allowlist controls.
3. Add channel rate limits and access controls.
```

## How It Works

This skill runs entirely on YOUR OpenClaw instance using YOUR configured LLM.
No external services, no additional API keys needed.

## Installation

1. Install from ClawHub:

   ```bash
   clawhub install openclaw-security-auditor
   ```

2. Ensure your OpenClaw instance is configured with any LLM you already use.
3. Restart OpenClaw if needed so the skill loads.

## Usage

- Run a full audit:
  - "Run security audit"
- Validate after a config change:
  - "Re-run the OpenClaw security audit"
- Ask for a focused remediation plan:
  - "Summarize the top 3 fixes from the audit"

## Privacy

We never see your actual API keys or secrets. The skill only analyzes
configuration metadata and strips all secret values before analysis.

## Contributing

Contributions welcome! See `CONTRIBUTING.md`.

## License

MIT License - see `LICENSE` file.

## Author

Muhammad Waleed

### docs/INSTALLATION.md

# Installation

This guide installs the OpenClaw Security Auditor skill on your local OpenClaw instance.

## Prerequisites

- OpenClaw installed and running locally
- OpenClaw config file present at `~/.openclaw/openclaw.json`
- `cat` and `jq` available in your PATH
- Recommended OpenClaw version: 0.8.0 or newer

If you are unsure of your OpenClaw version, run:

```bash
openclaw --version
```

## Installation via ClawHub (Recommended)

```bash
clawhub install openclaw-security-auditor
```

Restart OpenClaw if the skill does not appear immediately.

## Manual Installation from GitHub

1. Clone the repository:

   ```bash
   git clone https://github.com/Muhammad-Waleed381/Openclaw-Security-Auditor
   ```

2. Copy `SKILL.md` to your OpenClaw skills directory.
3. Restart OpenClaw.

If you do not know your skills directory, consult your OpenClaw documentation
or run:

```bash
openclaw skills list
```

## Verification Steps

1. Open the OpenClaw skill list and confirm "OpenClaw Security Audit" is
   available.
2. Run the skill with a simple request:
   - "Run security audit"
3. Ensure a markdown report is generated.

## Troubleshooting

### Skill not found

- Restart OpenClaw.
- Confirm `SKILL.md` is in the correct skills directory.
- Check file permissions.

### jq not found

- Install jq:
  - macOS: `brew install jq`
  - Ubuntu/Debian: `sudo apt-get install jq`
  - Windows: install via Chocolatey or Scoop

### Config file missing

- Ensure `~/.openclaw/openclaw.json` exists.
- If your config is stored elsewhere, pass the custom path when asked.

### Report contains no findings

- Confirm your OpenClaw config is valid JSON.
- Check that OpenClaw is using the expected config file.

### docs/SECURITY-CHECKS.md

# Security Checks

This document explains each security check performed by the OpenClaw Security
Auditor, why it matters, common real-world risks, and how to fix it. Examples
use redacted values or environment variables only.

## 1. Hardcoded API Keys in Config

**Why it matters:** Secrets in config files can leak through logs, backups, or
source control.

**Scenario:** A config file is accidentally committed to a public repo. Tokens
are exposed.

**Fix:** Move secrets to environment variables.

Before:

```yaml
llm:
  apiKey: "sk-..."
```

After:

```yaml
llm:
  apiKey: ${OPENCLAW_LLM_API_KEY}
```

## 2. Weak or Missing Gateway Auth Tokens

**Why it matters:** Without strong auth, the gateway can be controlled by anyone
on the network.

**Scenario:** A user exposes the gateway to a local network without auth.

**Fix:** Set a strong token via environment variables.

Before:

```yaml
gateway:
  authToken: ""
```

After:

```yaml
gateway:
  authToken: ${OPENCLAW_GATEWAY_TOKEN}
```

## 3. Unsafe `gateway.bind` Settings

**Why it matters:** Binding to `0.0.0.0` exposes the gateway to the
network.

**Scenario:** Gateway is reachable from the internet through a router or
misconfigured firewall.

**Fix:** Bind to localhost unless remote access is required.

Before:

```yaml
gateway:
  bind: 0.0.0.0
```

After:

```yaml
gateway:
  bind: 127.0.0.1
```

## 4. Missing Channel Access Controls (`allowFrom`)

**Why it matters:** Unrestricted channels let unknown users invoke actions.

**Scenario:** A public Discord channel can trigger admin actions.

**Fix:** Add allowlists.

Before:

```yaml
channels:
  discord: {}
```

After:

```yaml
channels:
  discord:
    allowFrom:
      - "user:123456789"
```

## 5. Unsafe Tool Policies

**Why it matters:** Elevated tools without restrictions can modify files or
exfiltrate data.

**Scenario:** Prompt injection triggers a tool to read secrets outside the
project scope.

**Fix:** Require approval and restrict paths.

Before:

```yaml
tools:
  policies:
    elevated: {}
```

After:

```yaml
tools:
  policies:
    elevated:
      requireApproval: true
      allowPaths:
        - "/home/user/projects"
```

## 6. Sandbox Disabled

**Why it matters:** Sandboxing reduces the blast radius of untrusted tool calls.

**Scenario:** A tool has access to the full file system.

**Fix:** Enable sandboxing and restrict scope.

Before:

```yaml
tools:
  sandbox: false
```

After:

```yaml
tools:
  sandbox: true
```

## 7. Missing Rate Limits on Channels

**Why it matters:** No limits allow abuse, spam, or denial of service.

**Scenario:** A bot is overwhelmed by repeated requests.

**Fix:** Add rate limits.

Before:

```yaml
channels:
  telegram: {}
```

After:

```yaml
channels:
  telegram:
    rateLimits:
      perMinute: 15
```

## 8. Secrets Exposed in Logs

**Why it matters:** Logs may be shared or retained in insecure locations.

**Scenario:** Debug logs include tokens or sensitive metadata.

**Fix:** Redact sensitive fields and lower verbosity.

Before:

```yaml
logging:
  level: debug
```

After:

```yaml
logging:
  level: info
  redact:
    - "apiKey"
    - "authToken"
```

## 9. Outdated OpenClaw Version

**Why it matters:** Older versions can contain known vulnerabilities.

**Scenario:** A security patch is released but not applied.

**Fix:** Update to the latest stable version.

## 10. Insecure WhatsApp Configuration

**Why it matters:** Public or weakly authenticated integrations can be abused.

**Scenario:** A webhook endpoint is exposed without allowlists.

**Fix:** Require authentication and allowlists where supported.

## 11. Insecure Telegram Configuration

**Why it matters:** Public bot tokens or wide access increase abuse risk.

**Scenario:** Bot token is stored in plain text in the config.

**Fix:** Use environment variables and restrict allowed chats.

Before:

```yaml
channels:
  telegram:
    token: "123:abc"
```

After:

```yaml
channels:
  telegram:
    token: ${OPENCLAW_TELEGRAM_TOKEN}
    allowFrom:
      - "chat:987654321"
```

## 12. Insecure Discord Configuration

**Why it matters:** Public or unrestricted Discord bots can be abused.

**Scenario:** Bot is active in public servers without allowlists.

**Fix:** Restrict servers/channels and enable rate limits.

## 13. Missing Audit Logging for Privileged Actions

**Why it matters:** Without audit logs, incident response is harder.

**Scenario:** Elevated tool execution occurs but is not recorded.

**Fix:** Enable audit logging and set retention.

Before:

```yaml
logging:
  audit:
    enabled: false
```

After:

```yaml
logging:
  audit:
    enabled: true
    retentionDays: 30
```

## 14. Overly Permissive File System Access

**Why it matters:** Tools can access sensitive locations.

**Scenario:** A tool can read the entire home directory.

**Fix:** Restrict allowed paths to necessary directories only.

Before:

```yaml
tools:
  fileSystem:
    allowPaths:
      - "/"
```

After:

```yaml
tools:
  fileSystem:
    allowPaths:
      - "/home/user/projects"
```

## 15. Unrestricted Webhook Endpoints

**Why it matters:** Public endpoints invite probing and abuse.

**Scenario:** A webhook processes requests from any IP.

**Fix:** Add allowlists and authentication.

Before:

```yaml
webhooks:
  allowFrom: []
```

After:

```yaml
webhooks:
  allowFrom:
    - "203.0.113.5"
```

## 16. Insecure Default Admin Credentials

**Why it matters:** Defaults are widely known and exploited.

**Scenario:** Admin credentials are never changed after install.

**Fix:** Rotate credentials and store them securely.

## Best Practices for OpenClaw Security

- Store all secrets in environment variables or a local secret manager.
- Bind gateways to localhost and use allowlists when remote access is required.
- Enable sandboxing and restrict tool access.
- Configure allowlists and rate limits for all channels.
- Enable audit logging with retention.
- Keep OpenClaw updated.

### docs/USAGE.md

# Usage

This skill runs a security audit against your OpenClaw configuration and
returns a detailed markdown report.

## Basic Usage Examples

- "Run security audit"
- "Audit my OpenClaw config"
- "Re-run the security audit and summarize top risks"

If your OpenClaw config is not in the default location, specify the path:

- "Run security audit using config at /path/to/openclaw.json"

## How to Interpret the Security Report

The report includes:

- Overall risk score (0-100)
- Findings grouped by severity (Critical, High, Medium, Low)
- For each finding: description, why it matters, how to fix, and example config
- A prioritized remediation roadmap

## Understanding Risk Scores

- 0-20: Well-secured, only minor improvements recommended
- 21-40: Some gaps that should be addressed soon
- 41-60: Moderate risk, prioritize remediation
- 61-80: High risk, immediate action recommended
- 81-100: Critical risk, urgent remediation required

The score is based on the number and severity of findings. Fixing critical and
high issues typically drops the score significantly.

## Common Questions

### Does this send my data anywhere?

No. The skill runs entirely on your local OpenClaw instance and uses your
existing LLM configuration.

### Will it expose my secrets?

No. The skill strips all secrets before analysis and only reports metadata
like present/missing/configured.

### Which LLMs are supported?

Whatever your OpenClaw instance already uses (Opus, GPT, Gemini, local models,
and others).

### What if I have a custom config path?

Provide the path when you run the audit, and the skill will read that file.

## What to Do After Receiving a Report

1. Fix Critical issues first.
2. Address High severity findings next.
3. Apply Medium and Low recommendations during regular maintenance.
4. Re-run the audit to confirm improvements.
5. Schedule periodic audits after major config changes.

### examples/average-setup.md

# OpenClaw Security Audit Report

Target: ~/.openclaw/openclaw.json
Generated: 2026-02-01

Overall Risk Score: 45/100

## Summary

The configuration is functional but has several common security gaps. No
critical issues detected, but some changes should be prioritized.

## High Findings

1. Gateway bind set to 0.0.0.0 with weak authentication
   - Why it matters: Public exposure increases risk of unauthorized access if
     tokens are weak or reused.
   - How to fix:
     1. Bind to localhost if remote access is not needed.
     2. Enforce a strong token stored in environment variables.
   - Example:
     gateway:
       bind: 127.0.0.1
       authToken: ${OPENCLAW_GATEWAY_TOKEN}

2. Missing rate limits on public channels
   - Why it matters: Increased susceptibility to abuse and denial of service.
   - How to fix:
     1. Add per-minute rate limits to each channel.
     2. Use stricter limits for public channels.
   - Example:
     channels:
       telegram:
         rateLimits:
           perMinute: 15

## Medium Findings

1. Missing channel allowlists
   - Why it matters: Unrestricted sources can invoke actions across channels.
   - How to fix:
     1. Define `allowFrom` for each channel.
     2. Limit access to known user IDs.
   - Example:
     channels:
       discord:
         allowFrom:
           - "user:123456789"

2. Tool policies allow elevated tools without confirmation
   - Why it matters: Elevated tools can modify files or run commands without oversight.
   - How to fix:
     1. Require approval for elevated tools.
     2. Restrict allowed paths.
   - Example:
     tools:
       policies:
         elevated:
           requireApproval: true

3. Secrets may be exposed in logs
   - Why it matters: Logs can leak sensitive metadata or tokens.
   - How to fix:
     1. Redact sensitive fields in logs.
     2. Reduce log verbosity for production.
   - Example:
     logging:
       redact:
         - "apiKey"
         - "authToken"

## Recommended Remediation Roadmap

1. Lock down the gateway bind address and strengthen auth.
2. Add rate limits to public channels.
3. Enforce allowlists and safer tool policies.
4. Enable log redaction and review log retention.

### examples/critical-findings.md

# OpenClaw Security Audit Report

Target: ~/.openclaw/openclaw.json
Generated: 2026-02-01

Overall Risk Score: 85/100

## Summary

This configuration exposes critical attack paths. Immediate remediation is
required to prevent unauthorized access and credential abuse.

## Critical Findings

1. Gateway authentication token missing
   - Why it matters: Anyone who can reach the gateway can issue commands and
     access tool execution.
   - How to fix:
     1. Generate a strong token and store it in an environment variable.
     2. Set `gateway.authToken` to `${OPENCLAW_GATEWAY_TOKEN}`.
     3. Rotate any credentials that may have been exposed.
   - Example:
     gateway:
       authToken: ${OPENCLAW_GATEWAY_TOKEN}

2. Public gateway bind without access controls
   - Why it matters: Binding to `0.0.0.0` exposes the gateway to the network.
     Without strict auth and allowlists, it is a remote takeover risk.
   - How to fix:
     1. Bind to localhost if remote access is not required.
     2. If remote access is required, add allowlist controls and enforce strong
        auth.
   - Example:
     gateway:
       bind: 127.0.0.1

3. Hardcoded API key detected in configuration
   - Why it matters: Secrets in config files are easily leaked through logs,
     backups, or source control.
   - How to fix:
     1. Move secrets to environment variables or a local secret store.
     2. Replace in config with an env reference.
     3. Rotate the exposed key.
   - Example:
     llm:
       apiKey: ${OPENCLAW_LLM_API_KEY}

4. Sandbox disabled for tool execution
   - Why it matters: Tools can access system resources without isolation,
     increasing blast radius of prompt injection.
   - How to fix:
     1. Enable sandboxing for tool execution.
     2. Restrict file system scope for tools.
   - Example:
     tools:
       sandbox: true

## High Findings

1. Missing channel access controls
   - Why it matters: Channels without `allowFrom` allow untrusted sources to
     invoke actions.
   - How to fix:
     1. Define `allowFrom` for each channel.
     2. Restrict to known users or groups.
   - Example:
     channels:
       discord:
         allowFrom:
           - "user:123456789"

2. No channel rate limits
   - Why it matters: Unbounded requests increase risk of abuse and denial of
     service.
   - How to fix:
     1. Add per-channel rate limits.
     2. Apply stricter limits to public channels.
   - Example:
     channels:
       discord:
         rateLimits:
           perMinute: 20

3. Unsafe tool policies for elevated tools
   - Why it matters: Elevated tools running without restrictions can exfiltrate
     data or modify system state.
   - How to fix:
     1. Require confirmation for elevated tools.
     2. Restrict allowed arguments and file paths.
   - Example:
     tools:
       policies:
         elevated:
           requireApproval: true
           allowPaths:
             - "/home/user/projects"

## Recommended Remediation Roadmap

1. Enable gateway auth and restrict bind address.
2. Remove all hardcoded secrets and rotate credentials.
3. Enable sandboxing and tighten tool policies.
4. Add channel allowlists and rate limits.
5. Re-run the audit after fixes.

### examples/report-minimal.md

# Minimal Report Example

## Target

`./sample-project`

## Summary

No high-risk findings. Two low-risk configuration improvements recommended.

### examples/report-sample.md

# Sample Security Report

## Target

`./demo-app`

## Scope

- Source code
- Configuration files
- Dependency manifests

## Summary

Medium risk findings related to configuration defaults and exposed secrets.

## Findings

1. Hard-coded API token in `config/dev.yml`
   - Risk: Token exposure in source control
   - Recommendation: Move secrets to local env vars or a secure store
2. Debug mode enabled in production config
   - Risk: Information disclosure
   - Recommendation: Disable debug mode and restrict verbose logs

## Remediation Plan

1. Remove secrets from repository history.
2. Rotate exposed tokens.
3. Update production configuration and verify logs.

### examples/well-secured.md

# OpenClaw Security Audit Report

Target: ~/.openclaw/openclaw.json
Generated: 2026-02-01

Overall Risk Score: 15/100

## Summary

The configuration follows strong security practices. Only minor improvements
are recommended.

## Positive Observations

- Gateway authentication is enabled and stored via environment variables.
- Gateway bind is restricted to localhost.
- Channel allowlists and rate limits are configured.
- Tool sandboxing is enabled with scoped access.

## Low Findings

1. Audit logging not enabled for all privileged actions
   - Why it matters: Reduced visibility when investigating incidents.
   - How to fix:
     1. Enable audit logging for privileged tool runs.
     2. Retain logs for a defined period.
   - Example:
     logging:
       audit:
         enabled: true
         retentionDays: 30

2. Webhook endpoints are public but authenticated
   - Why it matters: Public endpoints increase exposure even with auth. IP
     allowlists provide defense-in-depth.
   - How to fix:
     1. Add allowlists for webhook sources.
     2. Keep authentication enabled.
   - Example:
     webhooks:
       allowFrom:
         - "192.0.2.10"

## Recommended Remediation Roadmap

1. Enable audit logging for privileged actions.
2. Add allowlists to authenticated webhooks.
3. Re-run audit quarterly or after major configuration changes.

## Overall Assessment

Great job maintaining a secure OpenClaw deployment. The current setup minimizes
risk while preserving usability.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "muhammad-waleed381",
  "slug": "openclaw-security-auditor",
  "displayName": "OpenClaw Security Auditor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769936971348,
    "commit": "https://github.com/clawdbot/skills/commit/c5ac7602c2ea7feb46fa237222ff9c4d9e1c7273"
  },
  "history": []
}
```

