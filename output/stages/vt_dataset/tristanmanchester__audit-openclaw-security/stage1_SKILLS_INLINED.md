---
name: audit-openclaw-security
description: Audit and harden OpenClaw (Gateway + agents) security. Use when the user asks to audit/secure/harden OpenClaw; when troubleshooting risky exposure (especially the Gateway web UI/control plane on port 18789); when reviewing DM/group access control (pairing/allowlists/mention-gating); tool permissions (exec/fs/browser/nodes/gateway/cron); plugins/skills supply-chain risk; secrets/transcripts/log retention; or when deploying OpenClaw on a Mac mini, personal laptop, Docker host, or cloud VM (AWS EC2/VPS).
license: MIT
compatibility: Works best in Claude Code (local shell access). In Claude.ai, instruct the user to run the included scripts/commands locally and share redacted outputs (prefer `openclaw status --all` and `openclaw security audit --json`).
metadata:
  author: "community"
  version: "2.0.0"
  upstream: "OpenClaw docs + security guidance (updated Feb 2026)"
---

# audit-openclaw-security

Teach the agent to perform a **defensive, permissioned** security audit of an OpenClaw deployment and produce an actionable report + remediation plan.

OpenClaw is a local-first personal AI assistant with a Gateway control plane, multi-channel inbox, tools (browser/fs/exec/nodes), and optional remote access patterns. The goal of this skill is to **reduce attack surface** (network + identity), **minimise agent permissions**, and **protect secrets/transcripts**.

## Scope and safety rules (non-negotiable)

1. **Only audit systems you own or have explicit permission to test.**
2. **Do not request or handle raw secrets.** Never ask for:
   - gateway tokens/passwords
   - model API keys / OAuth tokens
   - WhatsApp creds, Slack tokens, Discord tokens, etc.
3. Prefer outputs that are designed to be shareable/redacted:
   - `openclaw status --all`
   - `openclaw security audit --json` (and `--deep --json`)
4. Treat **any remote browser control / node pairing** as *admin-equivalent access* and audit accordingly.
5. Default to **audit-only**. If the user wants remediation, propose changes and get explicit approval before running any:
   - `openclaw security audit --fix`
   - config edits (`openclaw config set`, Control UI Config, `config.apply` / `config.patch`)
   - firewall edits
   - restarts

## What “good” looks like (target posture)

- Gateway binds to loopback unless there is a strong reason otherwise.
- Strong Gateway auth (token/password, rotated) is enabled.
- No public internet exposure (no open security group / port-forward / Tailscale Funnel / accidental reverse proxy bypass).
- DMs require pairing or strict allowlists; group chats require mention-gating.
- Tooling is least-privilege (deny/ask for exec; workspace-only FS; deny control-plane tools on untrusted surfaces).
- Secrets are stored with tight filesystem permissions; logs/transcripts have a retention plan.
- Plugins/skills are explicitly trusted, minimal, and protected from unauthorised modification.

## Workflow

### Step 0 — Establish context (fast)

Collect just enough context to pick the right audit path:

- Where is OpenClaw running?
  - **Mac mini** (always-on home host)
  - **Personal laptop** (macOS/Windows/Linux)
  - **Docker** (local or on a VM)
  - **Cloud host** (AWS EC2 / VPS)
- Install type?
  - native install vs Docker Compose vs source checkout
- Do we have **local shell access**?
  - **Claude Code**: can run commands directly
  - **Claude.ai**: user must run commands and paste outputs

Then pick one of these modes:

- **Mode A: Assisted self-audit (Claude.ai)** — user runs commands/scripts, shares redacted output.
- **Mode B: Automated local audit (Claude Code)** — run scripts directly and generate a report.

---

## Mode A — Assisted self-audit (no local shell access)

Ask the user to run the following on the OpenClaw host and paste results.

> If they are worried about sharing output, reassure them that `openclaw status --all` and `openclaw security audit --json` are intended to be shareable. If they still refuse, provide high-level hardening guidance without requesting outputs.

### 1) Collect OpenClaw posture (recommended minimum)

```bash
openclaw --version
openclaw status --all
openclaw doctor
openclaw security audit --json
openclaw security audit --deep --json
```

Helpful extras (for supply-chain + snapshot context):

```bash
openclaw health --json
openclaw skills list --eligible --json
openclaw plugins list --json
```

If the user is comfortable sharing a config for review, prefer **targeted** reads over full-file sharing:

```bash
openclaw config get gateway.bind
openclaw config get gateway.auth.mode
openclaw config get discovery.mdns.mode
openclaw config get session.dmScope
```

If they *must* share the full config, remind them OpenClaw config is **JSON5** (`~/.openclaw/openclaw.json`), not strict JSON, and have them use the redaction script:

```bash
python3 scripts/redact_openclaw_config.py ~/.openclaw/openclaw.json > openclaw.json5.redacted
```

### 2) Collect host/network posture (pick the right block)

**macOS (Mac mini / Mac laptop):**
```bash
whoami
sw_vers
uname -a
lsof -nP -iTCP -sTCP:LISTEN
/usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate
/usr/libexec/ApplicationFirewall/socketfilterfw --getstealthmode
fdesetup status || true
```

**Linux (EC2/VPS):**
```bash
whoami
cat /etc/os-release
uname -a
ss -ltnp
sudo ufw status verbose || true
sudo nft list ruleset || true
sudo iptables -S || true
```

**Docker deployments (local or on a VM):**
```bash
docker ps
# confirm published listeners (should be 127.0.0.1:18789, not 0.0.0.0:18789)
docker port openclaw-gateway 18789 || true
docker compose ps || true
```

---

## Mode B — Automated local audit (Claude Code)

If shell tools are available, run:

```bash
bash scripts/collect_openclaw_audit.sh --out ./openclaw-audit
python3 scripts/render_report.py --input ./openclaw-audit --output ./openclaw-security-report.md
```

Then open `openclaw-security-report.md`, refine wording, and present the report to the user.

---

## Analysis and reporting

### Step 1 — Triage findings by severity

Use OpenClaw’s audit output as the source of truth. Prioritise in this order:

1. **Anything “open” + tools enabled** (lock down DMs/groups first; then tighten tools/sandbox)
2. **Public network exposure** (LAN bind, Tailscale Funnel, reverse proxy mistakes, missing auth)
3. **Browser control / nodes exposure** (treat like operator access)
4. **File permissions** on `~/.openclaw` (config/state/credentials)
5. **Plugins/extensions + dynamic skill loading** (supply chain)
6. **Model hygiene + prompt-injection resilience** (important, but secondary to access control)

### Step 2 — Translate findings into a clear risk narrative

For each finding, capture:

- **What was observed** (quote `checkId` + summary; do not paste secrets)
- **Why it matters**
- **Impact** (data exfiltration, account takeover, unauthorised actions, persistence)
- **Concrete remediation steps**
- **Verification** (usually rerun `openclaw security audit --deep`)

### Step 3 — Recommend a secure baseline configuration (when appropriate)

Offer the baseline in `references/openclaw-baseline-config.md` as a starting point and adapt based on needs:

- single-user vs shared inbox
- required tools
- remote access method (SSH tunnel / Tailscale Serve)

### Step 4 — Platform-specific guidance

Use the platform playbooks:

- `references/platform-mac-mini.md`
- `references/platform-personal-laptop.md`
- `references/platform-aws-ec2.md`
- `references/platform-docker.md`

---

## Deliverable

Produce a Markdown security audit report using `assets/report-template.md`:

- Executive summary (1–2 paragraphs)
- Environment overview (host type, install type, exposure)
- Findings table (Critical/High/Medium/Low)
- Remediation plan (sequenced)
- Verification steps
- Residual risk + operational practices (patching, token rotation, retention)

---

## Common remediation patterns (use with care)

### Network exposure

- Prefer Gateway bound to loopback and remote access via **SSH tunnel** or **Tailscale Serve**.
- Avoid **Tailscale Funnel** for the Gateway.
- Never expose the Gateway control UI directly to the public internet.
- If you must run a reverse proxy, configure **trusted proxies** and block direct access to the Gateway port.

### Identity & access

- Use token/password auth; rotate periodically and after any suspected leakage.
- If you need a token generated in automation: `openclaw doctor --generate-gateway-token`.
- Require DM pairing or strict allowlists.
- In groups, require mention gating; avoid always-on bots in large groups.

### Control-plane tools

- The `gateway` and `cron` tool surfaces can create persistence (config changes, scheduled jobs). Deny them on any surface that handles untrusted content.

### Least privilege tools

- Keep filesystem tools workspace-only.
- Keep exec denied or “ask always” unless the user is present and approving actions.
- Treat browser control like operator access; keep it tailnet/local only.

### Secrets, transcripts, and logs

- Tight permissions on `~/.openclaw` and `~/.openclaw/openclaw.json`.
- Treat session transcripts as sensitive (`~/.openclaw/agents/<agentId>/sessions/*.jsonl`).
- Gateway logs default under `/tmp/openclaw/openclaw-YYYY-MM-DD.log` (or `logging.file`).
- Keep redaction enabled and set a retention/pruning policy.

---

## Troubleshooting

### “openclaw: command not found”

- Confirm OpenClaw CLI is installed and on PATH.
- If using Windows, prefer WSL2.
- Re-run installation via the official method for your platform; then re-run `openclaw --version`.

### “refusing to bind ... without auth”

- Expected guardrail: non-loopback binds require auth. Do not bypass.

### Audit output is empty or inconsistent

- Ensure the Gateway is running: `openclaw gateway status`
- Re-run with `--deep` for best-effort live probing.

---

## Trigger tests (for skill author)

Should trigger:

- “Can you audit my OpenClaw setup for security?”
- “My OpenClaw gateway is on port 18789 — is that safe?”
- “I deployed OpenClaw on EC2; give me a hardening checklist.”
- “Run openclaw security audit and interpret the results.”
- “I’m running OpenClaw in Docker—how do I lock it down?”

Should NOT trigger:

- General macOS security advice unrelated to OpenClaw
- Generic AWS hardening unrelated to OpenClaw
- Unrelated software audits

## [Additional Markdown]

### assets/report-template.md

# OpenClaw Security Audit Report

## Executive summary

- **Overall risk rating:** (Critical / High / Medium / Low)
- **Most urgent issues:** (1–3 bullets)
- **Big picture:** What is exposed, who can talk to the bot, what the bot can do.

## Environment

- **Host type:** (Mac mini / laptop / AWS EC2 / VPS / Docker / other)
- **OS + version:**
- **OpenClaw version:** (`openclaw --version`)
- **Install type:** (npm global / install.sh / Docker / source / other)
- **Gateway bind + access method:** (loopback + local only / tailnet / LAN / reverse proxy / other)
- **Inbound channels enabled:** (WhatsApp/Telegram/Slack/etc.)
- **Tool profile:** (messaging/minimal/custom; notable denies/allows)

## Findings

| Severity | Finding | Evidence (redacted) | Why it matters | Recommended fix | Verify |
|---|---|---|---|---|---|
| Critical |  |  |  |  |  |
| High |  |  |  |  |  |
| Medium |  |  |  |  |  |
| Low |  |  |  |  |  |

## Remediation plan

### Phase 1 — Stop the bleeding (same day)

1.
2.
3.

### Phase 2 — Harden and reduce blast radius (this week)

1.
2.
3.

### Phase 3 — Operationalise (ongoing)

- Update cadence (OS, Node, OpenClaw)
- Token rotation policy
- Backup/restore plan for `~/.openclaw` (safely)
- Log retention and redaction

## Verification checklist

- [ ] `openclaw security audit --deep` shows no Critical findings
- [ ] Gateway not reachable from untrusted networks
- [ ] DM pairing/allowlists in place
- [ ] Group mention gating enabled
- [ ] File permissions tightened for OpenClaw state and config
- [ ] Tools limited to what is required

## Residual risk notes

Even with best practices, an agent that can read messages and execute tools carries inherent risk (prompt injection, social engineering, unexpected actions). Document what you are choosing to accept and why.

### references/command-cheatsheet.md

# Command cheat sheet (audit focus)

Run these on the OpenClaw host.

## Core (recommended minimum)

```bash
openclaw --version
openclaw status --all
openclaw doctor
openclaw security audit
openclaw security audit --deep
openclaw security audit --json
openclaw security audit --deep --json
```

## Helpful context

```bash
openclaw health --json
openclaw skills list --eligible --json
openclaw plugins list --json
```

## Safe targeted config reads (avoid printing tokens/passwords)

```bash
openclaw config get gateway.bind
openclaw config get gateway.auth.mode
openclaw config get discovery.mdns.mode
openclaw config get session.dmScope
```

## Safe sharing

Prefer `openclaw status --all` and `openclaw security audit --json`. Avoid sharing raw config/credentials.

If you must share a config for review, redact it:

```bash
python3 scripts/redact_openclaw_config.py ~/.openclaw/openclaw.json > openclaw.json5.redacted
```

## Network exposure checks

macOS:
```bash
lsof -nP -iTCP -sTCP:LISTEN
```

Linux:
```bash
ss -ltnp
```

Docker:
```bash
docker port openclaw-gateway 18789
```

## After remediation

```bash
openclaw security audit --deep
openclaw doctor
```

### references/openclaw-audit-checks.md

# OpenClaw security audit: high-signal checks (quick glossary)

This is a convenience map for interpreting `openclaw security audit --json` results.

> Treat OpenClaw’s own audit output as source of truth. This file is intentionally *not exhaustive*.

| checkId | Typical severity | Why it matters | Primary fix key/path | Auto-fix? |
|---|---:|---|---|---:|
| `fs.state_dir.perms_world_writable` | Critical | Other users/processes can modify OpenClaw state (full compromise) | filesystem perms on `~/.openclaw` | Yes |
| `fs.config.perms_writable` | Critical | Others can change auth/tool policy/config | perms on `~/.openclaw/openclaw.json` | Yes |
| `fs.config.perms_world_readable` | Critical | Config can leak tokens/credentials | perms on config file | Yes |
| `gateway.bind_no_auth` | Critical | Remote bind without shared secret | `gateway.bind`, `gateway.auth.*` | No |
| `gateway.loopback_no_auth` | Critical | Reverse proxy can turn localhost into unauthenticated access | `gateway.auth.*`, proxy setup | No |
| `gateway.tools_invoke_http.dangerous_allow` | Warn/Critical | Dangerous tools exposed via HTTP API | `gateway.tools.allow` | No |
| `gateway.tailscale_funnel` | Critical | Public internet exposure | `gateway.tailscale.mode` | No |
| `gateway.control_ui.insecure_auth` | Critical | Token-only over HTTP; no device identity | `gateway.controlUi.allowInsecureAuth` | No |
| `gateway.control_ui.device_auth_disabled` | Critical | Disables device identity checks entirely | `gateway.controlUi.dangerouslyDisableDeviceAuth` | No |
| `hooks.token_too_short` | Warn | Easier brute force on hook ingress | `hooks.token` | No |
| `hooks.request_session_key_enabled` | Warn/Critical | External caller can choose session keys (persistence/collision risk) | `hooks.allowRequestSessionKey` | No |
| `hooks.request_session_key_prefixes_missing` | Warn/Critical | No bound on external sessionKey shapes | `hooks.allowedSessionKeyPrefixes` | No |
| `logging.redact_off` | Warn | Sensitive values can leak to logs/status | `logging.redactSensitive` | Yes |
| `sandbox.docker_config_mode_off` | Warn | Sandbox config exists but sandboxing is off | `agents.*.sandbox.mode` | No |
| `tools.profile_minimal_overridden` | Warn | Per-agent profile overrides bypass a minimal global profile | `agents.list[].tools.profile` | No |
| `plugins.tools_reachable_permissive_policy` | Warn | Extension tools reachable in permissive contexts | `tools.profile` + tool allow/deny | No |
| `models.small_params` | Critical/Info | Weaker models + tools increase injection risk | model choice + sandbox/tool policy | No |

## Notes for auditors

- “Auto-fix” typically means `openclaw security audit --fix` can repair *some* filesystem/logging issues. It will not safely fix exposure problems (bind/auth/proxy) without you making intent explicit.
- If you see any `gateway.*` critical finding, treat it as **urgent**.

### references/openclaw-baseline-config.md

# OpenClaw secure baseline config (starting point)

This file contains a conservative baseline derived from OpenClaw’s own security guidance.

> OpenClaw config is **JSON5** in `~/.openclaw/openclaw.json` (comments + trailing commas allowed). Regular JSON also works.

## Baseline goal

- Keep the Gateway **private** (loopback)
- Require strong **Gateway auth**
- Isolate DMs and require **pairing**
- Require explicit **mention gating** in groups
- Default tools to least privilege (deny control-plane + runtime by default)

## Minimal “secure baseline” (copy/paste)

> Paste into your OpenClaw config (usually `~/.openclaw/openclaw.json`) *after* making a backup.
> Replace the token with a long random secret.

```js
{
  gateway: {
    mode: "local",
    bind: "loopback",
    port: 18789,
    auth: { mode: "token", token: "replace-with-long-random-token" },
  },
  channels: {
    whatsapp: {
      dmPolicy: "pairing",
      groups: { "*": { requireMention: true } },
    },
  },
}
```

## Hardened baseline including tool restrictions

```js
{
  gateway: {
    mode: "local",
    bind: "loopback",
    auth: { mode: "token", token: "replace-with-long-random-token" },
  },
  session: {
    dmScope: "per-channel-peer",
  },
  tools: {
    profile: "messaging",
    // Control plane + runtime tools denied by default.
    // Re-enable per trusted agent if/when needed.
    deny: [
      "group:automation", // includes gateway + cron
      "group:runtime",    // exec/bash/process
      "group:fs",         // read/write/edit/apply_patch
      "sessions_spawn",
      "sessions_send",
    ],
    fs: { workspaceOnly: true },
    exec: { security: "deny", ask: "always" },
    elevated: { enabled: false },
  },
  channels: {
    whatsapp: { dmPolicy: "pairing", groups: { "*": { requireMention: true } } },
  },
}
```

## Optional hardening extras

- Disable discovery if you don’t need local device discovery:

```js
{
  discovery: {
    mdns: { mode: "off" },
  },
}
```

- Or keep discovery but reduce information disclosure (recommended default):

```js
{
  discovery: {
    mdns: { mode: "minimal" },
  },
}
```

- Keep log redaction enabled (and let the audit auto-fix it if it’s off):

```js
{
  logging: {
    redactSensitive: true,
  },
}
```

## Notes

- If you need remote access, prefer **SSH tunnelling** or **Tailscale Serve** rather than binding the Gateway to LAN/0.0.0.0.
- After changes, rerun: `openclaw security audit --deep`.
- Avoid sharing `~/.openclaw/openclaw.json` without redaction.

### references/platform-aws-ec2.md

# Platform playbook: AWS EC2 (or similar cloud VM)

## Threat assumptions

- Public cloud instances are frequently scanned.
- Misconfigured security groups and public IPs are common.
- A compromise may expose cloud credentials and any attached data volumes.

## Preferred deployment pattern (strongly recommended)

- Place the instance in a **private subnet** with **no public IPv4**.
- Access it via:
  - AWS Systems Manager Session Manager (preferred), or
  - a bastion host + SSH, or
  - VPN/Tailscale.
- Keep the OpenClaw Gateway bound to **loopback** on the instance.
- If remote access is needed, use a secure tunnel or Tailscale Serve; do **not** open 18789 to the world.

## Audit checks (AWS)

1. **Security group inbound rules**
   - Ensure **no inbound** to `18789/tcp` from `0.0.0.0/0` or wide CIDRs.
   - If you need admin access, restrict SSH tightly (or use SSM and disable SSH).
2. **Public IP / exposure**
   - If the instance has a public IP, treat it as higher risk and re-check inbound/outbound rules.
3. **Instance metadata**
   - Prefer IMDSv2 and consider SSRF risks (especially if the agent can fetch URLs or run arbitrary HTTP clients).
4. **IAM role**
   - Least privilege only; avoid broad permissions.
5. **Storage**
   - Encrypt EBS volumes.
6. **Logging**
   - Centralise logs (CloudWatch) if appropriate; set retention.

## OpenClaw-specific cloud guidance

- Do not reverse-proxy the Control UI to the public internet.
- Disable Bonjour discovery (no benefit in most cloud setups).
- Keep DM pairing on; never run shared inbox + broad tools.
- If running in Docker on EC2, also apply the Docker playbook (`platform-docker.md`).

## Verification

- From an external network, confirm port 18789 is not reachable.
- Rerun `openclaw security audit --deep` and confirm no Critical issues.

### references/platform-docker.md

# Platform playbook: Docker / Docker Compose

## Threat assumptions

- Docker does **not** make an exposed service safe. If you publish `18789/tcp` to `0.0.0.0`, the internet (or your LAN) can still reach it.
- Volume mounts (`~/.openclaw`, workspace) often contain the most sensitive data (credentials, transcripts, API keys).
- Container user/root choices matter: a root container + broad mounts can become a host compromise.

## Audit checks (Docker)

1. **Published ports**
   - Confirm the Gateway port is **not** published to all interfaces.
   - Good: `127.0.0.1:18789->18789/tcp` (local only)
   - Risky: `0.0.0.0:18789->18789/tcp` (LAN/internet reachable)

   Commands:
   ```bash
   docker port openclaw-gateway 18789
   docker compose ps
   ```

2. **Gateway auth and bind mode**
   - Even with localhost port publishing, keep Gateway auth enabled.
   - If you are running remote access, prefer SSH tunnel or Tailscale Serve.

3. **Volume mounts**
   - Identify what is mounted into the container:
     - `~/.openclaw` (state/credentials/config)
     - workspace directory
   - Ensure mounts are as narrow as possible and avoid mounting your entire home directory.

4. **Container identity and privileges**
   - Confirm the container runs as a non-root user where possible.
   - Avoid privileged mode, host networking, and unnecessary Linux capabilities.

5. **Updates**
   - Track the OpenClaw image/tag you run.
   - Treat Docker image rebuilds and updates as part of your operational security.

## Hardening actions (strong defaults)

### 1) Publish the Gateway to localhost only

In `docker-compose.yml`, publish the port with an explicit host IP:

```yaml
ports:
  - "127.0.0.1:18789:18789"
```

If you need LAN access, prefer a VPN/tailnet. If you must expose to LAN, firewall it to a tight allowlist.

### 2) Avoid public exposure on cloud VMs

- Cloud + Docker is the highest-risk combination if you publish the port.
- Ensure security groups/firewalls block 18789 from `0.0.0.0/0`.

### 3) Reduce secrets sprawl

- Keep provider credentials in `~/.openclaw/.env` on the host (or a secrets manager), not in the repo.
- Ensure host filesystem permissions on the mounted state dir are user-only.

### 4) Treat browser + exec as high-risk

- Deny `group:runtime` and `group:fs` tools by default for any untrusted chat surface.
- Treat browser control as operator access.

## Verification

- `docker port openclaw-gateway 18789` shows only `127.0.0.1:...` (or no published port).
- `openclaw security audit --deep` shows no Critical findings.
- External reachability tests from a different machine/network fail.

### references/platform-mac-mini.md

# Platform playbook: Mac mini (always-on host)

## Threat assumptions

- The host is on a home/office LAN; attackers may exist on the local network (guest Wi‑Fi, compromised IoT, etc.).
- macOS hosts often have rich user data (iCloud, Keychain, documents) and are high-value if the agent can access the filesystem or browser.

## Audit checks (macOS)

1. Confirm Gateway is loopback-bound unless you have a tight, intentional plan for remote access.
2. Confirm Gateway auth is enabled (token/password) and **Control UI device identity is not bypassed**.
3. Confirm mDNS/Bonjour discovery is set to minimal/off unless needed.
4. Confirm file permissions on OpenClaw state/config/credentials are user-only.
5. Confirm transcript/log retention is intentional:
   - transcripts: `~/.openclaw/agents/<agentId>/sessions/*.jsonl`
   - logs: `/tmp/openclaw/openclaw-YYYY-MM-DD.log` (or `logging.file`)

## Hardening actions

### 1) Create separation

- Run OpenClaw under a dedicated macOS user (e.g., `openclaw`) with:
  - no iCloud login
  - minimal local permissions
  - no access to personal documents by default

### 2) Disk and OS security

- Enable FileVault for full-disk encryption.
- Keep macOS updated.
- Enable the macOS application firewall and stealth mode where appropriate.

### 3) Network

- Do not port-forward the Gateway.
- If you need remote access, use:
  - SSH tunnel from your admin machine to `127.0.0.1:18789`, or
  - Tailscale Serve (prefer Serve; avoid public Funnel)

### 4) OpenClaw configuration

- Keep `gateway.bind` = `"loopback"`.
- Set `gateway.auth.mode` to token or password and rotate it.
- Avoid Control UI insecure modes:
  - keep `gateway.controlUi.allowInsecureAuth` **off**
  - keep `gateway.controlUi.dangerouslyDisableDeviceAuth` **off**
- Reduce discovery information disclosure:
  - config: `discovery.mdns.mode: "minimal"` or `"off"`
  - env (alternative): `OPENCLAW_DISABLE_BONJOUR=1`
- Lock down DMs and group behaviour:
  - DM pairing
  - group mention gating

### 5) Tools and browser control

- Use least-privilege tool profiles.
- Treat browser control as “operator access”:
  - use a dedicated browser profile
  - do not expose browser control endpoints remotely

### 6) Logging and retention

- Keep tool/log redaction on.
- Set a retention window for transcripts and logs; prune periodically.

## Verification

- `openclaw security audit --deep` returns no Critical issues.
- `lsof -iTCP -sTCP:LISTEN` shows 18789 is bound to loopback only.
- `ls -la ~/.openclaw` indicates restrictive permissions.

### references/platform-personal-laptop.md

# Platform playbook: Personal laptop (macOS/Windows/Linux)

## Why laptops are special

- Laptops roam across networks (coffee shops, conferences).
- They contain personal data and credentials.
- They are often used for browsing and development, increasing exposure.

## Preferred pattern

- **Don’t run OpenClaw 24/7 on your primary laptop** unless you have a strong reason.
- Prefer isolation:
  - Docker (with careful volume/network settings), or
  - a VM, or
  - a separate user account with no access to sensitive files.

## Audit checks

1. Is the Gateway loopback-bound?
2. Are DMs locked down (pairing/allowlist) and groups mention-gated?
3. Are tools constrained (workspace-only FS; exec ask/deny)?
4. Are transcripts/logs being retained longer than necessary?

## Hardening actions

### macOS laptops
- Same guidance as Mac mini, but emphasise:
  - avoid running on untrusted networks
  - disable LAN binds; use loopback-only
  - keep the bot off when travelling

### Windows laptops
- Prefer WSL2 for OpenClaw runtime.
- Ensure Windows Defender + full disk encryption (BitLocker) are enabled.
- Ensure WSL2 distro is updated and has minimal packages.

### Linux laptops
- Use a host firewall (ufw/nftables).
- Consider running OpenClaw in a dedicated user namespace/container.

## Verification

- Rerun `openclaw security audit --deep`.
- Confirm no inbound exposure beyond localhost/tailnet.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tristanmanchester",
  "slug": "audit-openclaw-security",
  "displayName": "Audit OpenClaw Security",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771397692555,
    "commit": "https://github.com/openclaw/skills/commit/0a05a950be2829ef49177efa41f71d8217743ad4"
  },
  "history": []
}
```

### assets/openclaw_checkid_map.json

```json
{
  "fs.state_dir.perms_world_writable": {
    "default_severity": "critical",
    "why": "Other users/processes can modify OpenClaw state (full compromise risk)",
    "primary_fix": "Filesystem permissions on ~/.openclaw",
    "auto_fix": true
  },
  "fs.config.perms_writable": {
    "default_severity": "critical",
    "why": "Others can change auth/tool policy/config",
    "primary_fix": "Filesystem permissions on ~/.openclaw/openclaw.json",
    "auto_fix": true
  },
  "fs.config.perms_world_readable": {
    "default_severity": "critical",
    "why": "Config can leak tokens/credentials",
    "primary_fix": "Filesystem permissions on ~/.openclaw/openclaw.json",
    "auto_fix": true
  },
  "gateway.bind_no_auth": {
    "default_severity": "critical",
    "why": "Remote bind without shared secret",
    "primary_fix": "gateway.bind + gateway.auth.*",
    "auto_fix": false
  },
  "gateway.loopback_no_auth": {
    "default_severity": "critical",
    "why": "Reverse-proxied loopback can become unauthenticated",
    "primary_fix": "gateway.auth.* + reverse proxy config",
    "auto_fix": false
  },
  "gateway.tools_invoke_http.dangerous_allow": {
    "default_severity": "warn",
    "why": "Dangerous tools exposed over HTTP API",
    "primary_fix": "gateway.tools.allow",
    "auto_fix": false
  },
  "gateway.tailscale_funnel": {
    "default_severity": "critical",
    "why": "Public internet exposure via Tailscale Funnel",
    "primary_fix": "gateway.tailscale.mode",
    "auto_fix": false
  },
  "gateway.control_ui.insecure_auth": {
    "default_severity": "critical",
    "why": "Control UI token-only over HTTP, no device identity",
    "primary_fix": "gateway.controlUi.allowInsecureAuth",
    "auto_fix": false
  },
  "gateway.control_ui.device_auth_disabled": {
    "default_severity": "critical",
    "why": "Control UI device identity checks disabled",
    "primary_fix": "gateway.controlUi.dangerouslyDisableDeviceAuth",
    "auto_fix": false
  },
  "hooks.token_too_short": {
    "default_severity": "warn",
    "why": "Hook token easier to brute force",
    "primary_fix": "hooks.token",
    "auto_fix": false
  },
  "hooks.request_session_key_enabled": {
    "default_severity": "warn",
    "why": "External caller can choose sessionKey",
    "primary_fix": "hooks.allowRequestSessionKey",
    "auto_fix": false
  },
  "hooks.request_session_key_prefixes_missing": {
    "default_severity": "warn",
    "why": "No bound on externally supplied sessionKey shapes",
    "primary_fix": "hooks.allowedSessionKeyPrefixes",
    "auto_fix": false
  },
  "logging.redact_off": {
    "default_severity": "warn",
    "why": "Sensitive values may leak to logs/status",
    "primary_fix": "logging.redactSensitive",
    "auto_fix": true
  },
  "sandbox.docker_config_mode_off": {
    "default_severity": "warn",
    "why": "Sandbox config exists but sandboxing is off",
    "primary_fix": "agents.*.sandbox.mode",
    "auto_fix": false
  },
  "tools.profile_minimal_overridden": {
    "default_severity": "warn",
    "why": "Per-agent overrides bypass a minimal global profile",
    "primary_fix": "agents.list[].tools.profile",
    "auto_fix": false
  },
  "plugins.tools_reachable_permissive_policy": {
    "default_severity": "warn",
    "why": "Extension tools reachable in permissive contexts",
    "primary_fix": "tools.profile + tools.allow/deny",
    "auto_fix": false
  },
  "models.small_params": {
    "default_severity": "info",
    "why": "Smaller/weaker models increase prompt-injection risk with tools",
    "primary_fix": "Model choice + sandbox/tool policy",
    "auto_fix": false
  }
}
```

### scripts/collect_openclaw_audit.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Collects defensive, mostly read-only diagnostics for an OpenClaw security audit.
# It does NOT run any --fix operations.
#
# Usage:
#   bash scripts/collect_openclaw_audit.sh --out ./openclaw-audit
#
# Safety notes:
# - Review outputs before sharing them externally. While the chosen OpenClaw commands are
#   intended to redact secrets, some files may still contain environment details or PII.
# - This script avoids copying credential files; it only runs status/audit/snapshot commands
#   plus basic host/network inspection.

OUT_DIR=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --out)
      OUT_DIR="$2"
      shift 2
      ;;
    *)
      echo "Unknown arg: $1" >&2
      exit 2
      ;;
  esac
done

if [[ -z "${OUT_DIR}" ]]; then
  echo "Missing --out <dir>" >&2
  exit 2
fi

TS="$(date -u +"%Y%m%dT%H%M%SZ")"
ROOT="${OUT_DIR%/}/openclaw-audit-${TS}"
mkdir -p "${ROOT}"

log() { echo "[collect] $*"; }

run_cmd() {
  local name="$1"; shift
  local file="${ROOT}/${name}.txt"
  log "Running: $*"
  {
    echo "$ $*"
    "$@"
  } > "${file}" 2>&1 || {
    echo "[warn] command failed (continuing): $*" >> "${file}"
    return 0
  }
}

run_cmd_maybe_sudo() {
  local name="$1"; shift
  local file="${ROOT}/${name}.txt"
  if command -v sudo >/dev/null 2>&1; then
    log "Running (sudo -n): $*"
    {
      echo "$ sudo -n $*"
      sudo -n "$@"
    } > "${file}" 2>&1 || {
      echo "[info] sudo not available without password (skipped): $*" >> "${file}"
      return 0
    }
  else
    echo "[info] sudo not installed; skipped: $*" > "${file}"
  fi
}

# Basic host info
run_cmd "host_whoami" whoami
run_cmd "host_uname" uname -a

if command -v sw_vers >/dev/null 2>&1; then
  run_cmd "host_sw_vers" sw_vers
  # macOS firewall (read-only)
  if [[ -x /usr/libexec/ApplicationFirewall/socketfilterfw ]]; then
    run_cmd "macos_firewall_state" /usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate
    run_cmd "macos_firewall_stealth" /usr/libexec/ApplicationFirewall/socketfilterfw --getstealthmode
  fi
  run_cmd "macos_filevault" fdesetup status || true
fi
if [[ -f /etc/os-release ]]; then
  run_cmd "host_os_release" cat /etc/os-release
fi

# OpenClaw info
if ! command -v openclaw >/dev/null 2>&1; then
  echo "openclaw not found on PATH" > "${ROOT}/openclaw_missing.txt"
  log "openclaw missing; collected host info only"
  exit 0
fi

run_cmd "openclaw_version" openclaw --version
run_cmd "openclaw_status_all" openclaw status --all
run_cmd "openclaw_doctor" openclaw doctor
run_cmd "openclaw_gateway_status" openclaw gateway status
run_cmd "openclaw_health_json" openclaw health --json
run_cmd "openclaw_security_audit_json" openclaw security audit --json
run_cmd "openclaw_security_audit_deep_json" openclaw security audit --deep --json

# Supply-chain visibility (no secrets)
run_cmd "openclaw_skills_eligible_json" openclaw skills list --eligible --json
run_cmd "openclaw_plugins_list_json" openclaw plugins list --json

# Network listeners (best-effort)
if command -v lsof >/dev/null 2>&1; then
  run_cmd "net_lsof_listen" lsof -nP -iTCP -sTCP:LISTEN
elif command -v ss >/dev/null 2>&1; then
  run_cmd "net_ss_listen" ss -ltnp
elif command -v netstat >/dev/null 2>&1; then
  run_cmd "net_netstat_listen" netstat -anv | head -n 2000
fi

# Linux firewall snapshot (best-effort, non-interactive)
if [[ -f /etc/os-release ]]; then
  run_cmd_maybe_sudo "linux_ufw_status" ufw status verbose
  run_cmd_maybe_sudo "linux_nft_ruleset" nft list ruleset
  run_cmd_maybe_sudo "linux_iptables_rules" iptables -S
fi

# OpenClaw state dir perms (do not copy secrets; just record metadata)
STATE_DIR="${OPENCLAW_STATE_DIR:-$HOME/.openclaw}"
if [[ -d "${STATE_DIR}" ]]; then
  run_cmd "openclaw_state_ls" ls -la "${STATE_DIR}"
  if command -v stat >/dev/null 2>&1; then
    # config path may differ; best-effort
    run_cmd "openclaw_state_stat" stat "${STATE_DIR}" "${STATE_DIR}/openclaw.json" 2>/dev/null || true
  fi
fi

log "Done. Output: ${ROOT}"
```

### scripts/redact_openclaw_config.py

```python
#!/usr/bin/env python3
"""Redact an OpenClaw config file for safe sharing.

OpenClaw config (`~/.openclaw/openclaw.json`) is JSON5 (comments + trailing commas
allowed). This script tries to parse JSON5 when possible, but it also has a
best-effort text fallback so it can still help even if JSON5 parsing isn't
available.

Redaction rules (best-effort):
- Any key containing token/password/secret/key/etc. (case-insensitive) is masked.
- Any string value that looks like a long secret is partially masked.
- Query-string secrets in URLs are masked (e.g. ?token=...).

Usage:
  python3 scripts/redact_openclaw_config.py ~/.openclaw/openclaw.json > openclaw.json5.redacted

Notes:
- The JSON output (when parsing succeeds) is regular JSON (not JSON5) to make it
  easy to share and read.
- Always review the output before sharing.
"""

from __future__ import annotations

import json
import re
import sys
from typing import Any, Callable, Optional

SENSITIVE_KEY_RE = re.compile(
    r"(token|password|secret|apikey|api_key|clientsecret|privatekey|private_key|key)\b",
    re.IGNORECASE,
)

# crude heuristic for "likely secret" strings (tokens, keys, hashes)
LIKELY_SECRET_RE = re.compile(r"^[A-Za-z0-9_\-]{24,}$")

# URL query-string secret patterns
URL_QS_SECRET_RE = re.compile(
    r"(?P<prefix>[?&](?:token|password|apikey|api_key|key)=)(?P<val>[^&\s#]+)",
    re.IGNORECASE,
)


def mask(s: str) -> str:
    if len(s) <= 8:
        return "***"
    return s[:4] + "…" + s[-4:]


def redact_obj(obj: Any) -> Any:
    if isinstance(obj, dict):
        out: dict[str, Any] = {}
        for k, v in obj.items():
            if SENSITIVE_KEY_RE.search(str(k)):
                if isinstance(v, str):
                    out[str(k)] = mask(v)
                else:
                    out[str(k)] = "***"
            else:
                out[str(k)] = redact_obj(v)
        return out
    if isinstance(obj, list):
        return [redact_obj(x) for x in obj]
    if isinstance(obj, str):
        s = obj
        if LIKELY_SECRET_RE.match(s):
            return mask(s)
        # redact common URL query-string secrets
        s = URL_QS_SECRET_RE.sub(lambda m: m.group("prefix") + mask(m.group("val")), s)
        return s
    return obj


def try_json5_parser() -> Optional[Callable[[str], Any]]:
    """Return a loads(text) function if json5 parsing is available."""
    try:
        import json5  # type: ignore

        return json5.loads  # type: ignore
    except Exception:
        return None


def text_fallback_redact(raw: str) -> str:
    """Heuristic redaction for JSON5-like text.

    This does not guarantee valid JSON/JSON5 output. It's designed for human
    review/sharing when parsing isn't possible.
    """

    # Redact URL query-string secrets first
    redacted = URL_QS_SECRET_RE.sub(lambda m: m.group("prefix") + mask(m.group("val")), raw)

    # Redact key: "value" and key: 'value' patterns
    # Example: token: "abc"  OR  password: 'abc'
    key_val_re = re.compile(
        r"(?P<key>\b\w*(?:token|password|secret|apikey|api_key|clientsecret|privatekey|private_key|key)\w*\b)"
        r"(?P<ws>\s*:\s*)"
        r"(?P<val>(?:\"[^\"]*\"|'[^']*'))",
        re.IGNORECASE,
    )

    def repl_kv(m: re.Match[str]) -> str:
        key = m.group("key")
        ws = m.group("ws")
        val = m.group("val")
        # keep quote type
        if val.startswith('"'):
            inner = val[1:-1]
            masked = mask(inner)
            return f"{key}{ws}\"{masked}\""
        if val.startswith("'"):
            inner = val[1:-1]
            masked = mask(inner)
            return f"{key}{ws}'{masked}'"
        return f"{key}{ws}***"

    redacted = key_val_re.sub(repl_kv, redacted)

    # Redact bare long secrets assigned to known keys (token: abcdef...)
    bare_re = re.compile(
        r"(?P<key>\b\w*(?:token|password|secret|apikey|api_key|clientsecret|privatekey|private_key|key)\w*\b)"
        r"(?P<ws>\s*:\s*)"
        r"(?P<val>[A-Za-z0-9_\-]{24,})",
        re.IGNORECASE,
    )
    redacted = bare_re.sub(lambda m: m.group("key") + m.group("ws") + mask(m.group("val")), redacted)

    return redacted


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: redact_openclaw_config.py <path-to-openclaw.json>", file=sys.stderr)
        sys.exit(2)

    path = sys.argv[1]
    raw = open(path, "r", encoding="utf-8", errors="replace").read()

    # Try strict JSON first
    obj: Any
    parsed: bool = False
    try:
        obj = json.loads(raw)
        parsed = True
    except Exception:
        obj = None

    if not parsed:
        json5_loads = try_json5_parser()
        if json5_loads is not None:
            try:
                obj = json5_loads(raw)
                parsed = True
            except Exception:
                parsed = False

    if parsed:
        redacted_obj = redact_obj(obj)
        json.dump(redacted_obj, sys.stdout, indent=2, ensure_ascii=False)
        sys.stdout.write("\n")
    else:
        # Best-effort textual redaction
        sys.stdout.write(text_fallback_redact(raw))
        if not raw.endswith("\n"):
            sys.stdout.write("\n")


if __name__ == "__main__":
    main()
```

### scripts/render_report.py

```python
#!/usr/bin/env python3
"""Render a Markdown report from collected OpenClaw audit artefacts.

This renderer is intentionally schema-tolerant:
- It attempts to parse `openclaw security audit --json` output (and --deep).
- It groups and sorts findings by severity.
- It enriches findings with a small built-in checkId map (if present) to suggest
  likely config keys / remediation areas.

Usage:
  # If --input points to a parent folder, we'll pick the newest openclaw-audit-* subfolder.
  python3 scripts/render_report.py --input ./openclaw-audit --output ./openclaw-security-report.md

  # Or pass a specific timestamped folder.
  python3 scripts/render_report.py --input ./openclaw-audit/openclaw-audit-<ts> --output ./openclaw-security-report.md
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SEV_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4, "unknown": 9}


def load_json_text(txt: str) -> Any:
    """Extract JSON from a CLI-captured text file that starts with '$ cmd' line."""
    idx = txt.find("{")
    if idx == -1:
        idx = txt.find("[")
    if idx == -1:
        return None
    try:
        return json.loads(txt[idx:])
    except Exception:
        return None


def load_json_file(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def newest_audit_folder(root: Path) -> Path:
    """If root contains openclaw-audit-* folders, pick the newest by name."""
    if root.is_dir():
        kids = [p for p in root.iterdir() if p.is_dir() and p.name.startswith("openclaw-audit-")]
        if kids:
            return sorted(kids, key=lambda p: p.name)[-1]
    return root


def normalise_sev(raw: str) -> str:
    s = (raw or "").strip().lower()
    if not s:
        return "unknown"

    # Some outputs may have combined severities like "warn/critical".
    if "/" in s:
        parts = [p.strip() for p in s.split("/") if p.strip()]
        if "critical" in parts:
            return "critical"
        if "high" in parts:
            return "high"
        if "warn" in parts or "warning" in parts or "medium" in parts:
            return "medium"
        if "low" in parts:
            return "low"
        if "info" in parts:
            return "info"
        return parts[0] if parts else "unknown"

    if s in ("warn", "warning"):
        return "medium"
    if s == "crit":
        return "critical"
    if s not in SEV_ORDER:
        # Preserve unknown labels but bucket them at end.
        return s
    return s


def extract_findings(obj: Any) -> List[Dict[str, Any]]:
    """Try a few likely shapes to get a list of finding dicts."""
    if obj is None:
        return []
    if isinstance(obj, dict):
        for key in ("findings", "checks", "results", "issues"):
            v = obj.get(key)
            if isinstance(v, list):
                return [x for x in v if isinstance(x, dict)]
        # Some formats may be a dict of checkId -> detail
        if obj and all(isinstance(v, dict) for v in obj.values()):
            out: List[Dict[str, Any]] = []
            for k, v in obj.items():
                vv = dict(v)
                vv.setdefault("checkId", k)
                out.append(vv)
            return out
    if isinstance(obj, list):
        return [x for x in obj if isinstance(x, dict)]
    return []


def pick_text(f: Dict[str, Any]) -> str:
    for k in ("title", "summary", "message", "description"):
        v = f.get(k)
        if isinstance(v, str) and v.strip():
            return v.strip()
    return "(no summary provided)"


def sort_key(f: Dict[str, Any]) -> Tuple[int, str]:
    sev = normalise_sev(str(f.get("severity") or f.get("level") or f.get("risk") or "unknown"))
    # Unknown severities go to the end.
    order = SEV_ORDER.get(sev, 8)
    return (order, str(f.get("checkId") or f.get("id") or ""))


def severity_counts(findings: List[Dict[str, Any]]) -> Dict[str, int]:
    c: Dict[str, int] = {}
    for f in findings:
        sev = normalise_sev(str(f.get("severity") or f.get("level") or f.get("risk") or "unknown"))
        c[sev] = c.get(sev, 0) + 1
    return c


def load_checkid_map(skill_root: Path) -> Dict[str, Any]:
    """Load optional checkId enrichment map."""
    cand = skill_root / "assets" / "openclaw_checkid_map.json"
    if cand.exists():
        obj = load_json_file(cand)
        if isinstance(obj, dict):
            return obj
    return {}


def read_last_nonempty_line(path: Path) -> str:
    if not path.exists():
        return "(unknown)"
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()]
    return lines[-1] if lines else "(unknown)"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="Folder produced by collect_openclaw_audit.sh (or its parent)")
    ap.add_argument("--output", required=True, help="Markdown report path")
    args = ap.parse_args()

    in_path = Path(args.input)
    in_dir = newest_audit_folder(in_path)
    out_path = Path(args.output)

    if not in_dir.exists() or not in_dir.is_dir():
        raise SystemExit(f"Input directory not found: {in_dir}")

    # Locate OpenClaw JSON audit output files
    audit_candidates = [
        in_dir / "openclaw_security_audit_deep_json.txt",
        in_dir / "openclaw_security_audit_json.txt",
    ]

    audit_obj: Any = None
    used_file: Optional[Path] = None
    for p in audit_candidates:
        if p.exists():
            txt = p.read_text(encoding="utf-8", errors="replace")
            audit_obj = load_json_text(txt)
            used_file = p
            if audit_obj is not None:
                break

    findings = extract_findings(audit_obj)
    findings_sorted = sorted(findings, key=sort_key)

    # Load enrichment map from the skill folder
    # Expect script location: <skill>/scripts/render_report.py
    skill_root = Path(__file__).resolve().parents[1]
    check_map = load_checkid_map(skill_root)

    version = read_last_nonempty_line(in_dir / "openclaw_version.txt")

    counts = severity_counts(findings_sorted)

    report: List[str] = []
    report.append("# OpenClaw Security Audit Report\n\n")

    report.append("## Executive summary\n\n")
    report.append(f"- **OpenClaw version:** {version}\n")
    report.append(f"- **Audit artefacts folder:** `{in_dir}`\n")
    if used_file is not None:
        report.append(f"- **Parsed audit file:** `{used_file.name}`\n")
    report.append("- **Overall risk rating:** (fill in)\n")
    report.append("- **Most urgent issues:** (fill in)\n\n")

    report.append("## Finding counts\n\n")
    if counts:
        # keep stable order
        for sev in ("critical", "high", "medium", "low", "info", "unknown"):
            if sev in counts:
                report.append(f"- **{sev}:** {counts[sev]}\n")
        report.append("\n")
    else:
        report.append("No findings were parsed. Review the raw audit output manually.\n\n")

    report.append("## Findings (from `openclaw security audit --json`)\n\n")

    if not findings_sorted:
        report.append(
            "No findings were parsed from the JSON output. Attach the raw audit files and review manually:\n\n"
        )
        report.append(f"- `{in_dir / 'openclaw_security_audit_json.txt'}`\n")
        report.append(f"- `{in_dir / 'openclaw_security_audit_deep_json.txt'}`\n\n")
    else:
        report.append(
            "| Severity | Check ID | Summary | Likely fix area | Auto-fix | Recommended fix (fill in) | Verify (fill in) |\n"
        )
        report.append("|---|---|---|---|---:|---|---|\n")

        for f in findings_sorted[:400]:
            sev = normalise_sev(str(f.get("severity") or f.get("level") or f.get("risk") or "unknown"))
            check_id = str(f.get("checkId") or f.get("id") or "").strip() or "(unknown)"
            summary = pick_text(f).replace("\n", " ").replace("|", "\\|")

            # Enrichment
            enrich = check_map.get(check_id, {}) if isinstance(check_map, dict) else {}
            likely_fix = ""
            auto_fix: Optional[bool] = None

            if isinstance(enrich, dict):
                likely_fix = str(enrich.get("primary_fix") or "")
                af = enrich.get("auto_fix")
                if isinstance(af, bool):
                    auto_fix = af

            # If the finding itself includes a fix path, prefer it
            for k in ("primaryFix", "fix", "path", "configPath"):
                v = f.get(k)
                if isinstance(v, str) and v.strip():
                    likely_fix = v.strip()
                    break
                if isinstance(v, dict):
                    # common shapes: { path: "gateway.bind", ... }
                    pv = v.get("path") if isinstance(v.get("path"), str) else None
                    if pv:
                        likely_fix = pv
                        break

            auto_fix_s = ""
            if isinstance(f.get("autoFix"), bool):
                auto_fix_s = "yes" if f.get("autoFix") else "no"
            elif auto_fix is not None:
                auto_fix_s = "yes" if auto_fix else "no"

            report.append(
                f"| {sev} | {check_id} | {summary} | {likely_fix.replace('|','\\|')} | {auto_fix_s} |  |  |\n"
            )

        report.append("\n")

    report.append("## Remediation plan\n\n")
    report.append("### Phase 1 — Critical fixes (same day)\n\n1. \n\n")
    report.append("### Phase 2 — Hardening (this week)\n\n1. \n\n")
    report.append("### Phase 3 — Operational practices (ongoing)\n\n")
    report.append("- Update cadence (OS, OpenClaw, Node/runtime where relevant)\n")
    report.append("- Token/password rotation policy\n")
    report.append("- Log/transcript retention + pruning\n\n")

    report.append("## Appendix\n\n")
    report.append("- Collected artefacts live in the input folder.\n")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("".join(report), encoding="utf-8")


if __name__ == "__main__":
    main()
```

