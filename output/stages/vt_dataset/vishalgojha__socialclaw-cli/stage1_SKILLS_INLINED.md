---
name: socialclaw-cli
description: Run SocialClaw as an agentic control plane for Meta operations through the installed social CLI. Use when the user asks for multi-step execution, approvals, ops automation, or command generation across auth, query, post, Instagram, WhatsApp, Marketing API, agent mode, and gateway/studio workflows. Translate natural-language intents into explicit, risk-gated social commands with confirmation-aware execution.
metadata:
  openclaw:
    homepage: "https://github.com/vishalgojha/social-CLI"
    requires:
      bins:
        - social
    install:
      - id: social-cli-node
        kind: node
        package: "@vishalgojha/social-cli"
        bins:
          - social
        label: Install Social CLI (npm)
---

# SocialClaw CLI

Use this skill to operate SocialClaw as an agentic control plane and produce safe `social` command flows.
Assume `social` is preinstalled, verify availability first, then route to the right domain workflow.

## Core Workflow

1. Validate environment before first command in a session.
2. Parse intent into one primary domain.
3. Start with read-only checks when state is unknown.
4. Propose exact command(s) before execution.
5. Apply risk gating and request confirmation for write actions.
6. Execute minimal command sequence.
7. Recover failures with targeted diagnostics and retry.

### Validate Environment

- Run `social --version`.
- Run `social doctor`.
- If missing or outdated:
  - Verify package source before installing:
    - `https://www.npmjs.com/package/@vishalgojha/social-cli`
    - `https://github.com/vishalgojha/social-CLI`
  - Install or upgrade with `npm install -g @vishalgojha/social-cli`.
  - Re-run `social --version` and `social doctor`.

## Domain Routing

Load only the reference file for the selected domain plus `references/safety-and-risk.md`.

- `auth`, `query`, `post`, `instagram`: `references/workflows-core.md`
- `marketing`, `whatsapp`: `references/workflows-marketing-whatsapp.md`
- `ops`, `agent`, `gateway`, `studio`: `references/workflows-ops-agent-gateway.md`
- command lookup and fallback groups: `references/command-map.md`
- errors and recovery: `references/troubleshooting.md`

## Execution Policy

- Prefer deterministic CLI commands over narration.
- Keep commands profile-aware when the user specifies a client/workspace.
- Never print full tokens or secrets in output.
- Treat unknown write impact as high-risk until proven otherwise.
- Run `social doctor` first when configuration confidence is low.

## Risk Policy

Use `references/safety-and-risk.md` for classification and confirmation wording.

- Read-only actions can execute immediately.
- Low and high write actions require explicit user confirmation.
- High-risk actions must include a spend or delivery warning and a rollback command when available.

## Output Contract

When responding with actions:

1. Show a short plan line.
2. Show executable command block(s).
3. State assumptions (profile, account ID, page ID, region, time window).
4. Request confirmation if the action is not read-only.

## [Additional Markdown]

### references/command-map.md

# Command Map

Use this map to route intent to the most specific `social` command group.

## Primary Domain Mapping

| Intent category | Use this group | Typical first command |
| --- | --- | --- |
| Login, token, app scopes, auth health | `auth` | `social auth status` |
| Read profile/pages/media/feed data | `query` | `social query me --fields id,name` |
| Publish/schedule Facebook page content | `post` | `social post pages --set-default` |
| Instagram account/media/insights/comments | `instagram` | `social instagram accounts list` |
| WhatsApp messages/templates/phone checks | `whatsapp` | `social whatsapp phone-numbers list` |
| Ads account/campaign/ad set/insights/budget | `marketing` | `social marketing status` |
| Workspace operations and approvals | `ops` | `social ops alerts list --open` |
| Plan-first agent workflows | `agent` | `social agent --plan-only "<task>"` |
| Local web control plane | `gateway` or `studio` | `social gateway --open` |

## Secondary Groups (Reference-Only in v1)

Use these when the user asks explicitly:

- `accounts`: multi-profile management
- `batch`: job files (`json`/`csv`)
- `hub`: package registry commands
- `limits`: rate-limit checks
- `utils`: version/config helpers
- `integrations`: guided onboarding (for example WABA connect)
- `policy`: region policy and preflight
- `tui`: interactive terminal dashboard
- `chat`: conversational mode alias

## Routing Rules

1. Prefer the narrowest command group that fully addresses the request.
2. If one request spans multiple domains, split into ordered steps.
3. Start mixed requests with a read-only diagnostic:
   - `social doctor`
   - `social auth status`
4. Keep workspace/profile explicit when present:
   - `social --profile <profile> ...`
   - `social ops ... --workspace <workspace>`

## Suggested Slot Extraction

Extract these parameters from user intent before generating commands:

- `profile` or `workspace`
- API surface (`facebook`, `instagram`, `whatsapp`, `marketing`)
- resource IDs (`page-id`, `ad-account`, `campaign-id`, `phone-number-id`)
- time range (`last_7d`, custom ISO time windows)
- output mode (`--table`, `--json`, `--export`)

### references/safety-and-risk.md

# Safety and Risk Model

Classify every action before executing commands.

## Risk Classes

### `read-only`

No state change expected.

Examples:

- `social doctor`
- `social auth status`
- `social query ...`
- `social marketing insights ...`

Execution policy: execute directly.

### `write-low`

State changes are limited and reversible.

Examples:

- profile default updates
- schedule setup updates
- integration metadata updates

Execution policy: request one explicit confirmation.

### `write-high`

Action can create spend, send messages, publish public content, or trigger production automations.

Examples:

- marketing writes affecting live spend
- outbound customer messaging
- production content publishing
- approval actions that trigger execution

Execution policy:

1. State impact in plain language.
2. Show exact command.
3. Request explicit confirmation.
4. Provide rollback or mitigation command when available.

## Confirmation Templates

### Low-Risk Write

`This command changes workspace state. Confirm to continue.`

### High-Risk Write

`This command can affect live spend, customer messaging, or production content. Confirm to continue.`

## Secret Handling

- Never print full tokens.
- Mask secrets in diagnostics and examples.
- Prefer prompting for secure input over inline plaintext tokens.

### references/troubleshooting.md

# Troubleshooting

Use this sequence for failure recovery.

## Baseline Diagnostics

```bash
social --version
social doctor
social auth status
```

If command routing is uncertain:

```bash
social --help
social <group> --help
```

## Common Issues

### `social` command not found

- Install or upgrade:

```bash
npm install -g @vishalgojha/social-cli
```

- On Windows PowerShell, try `social.cmd --help`.

### Authentication errors or missing scopes

```bash
social auth login --api facebook
social auth debug-token
social auth status
```

### Marketing permission error `(#200)`

Likely missing `ads_read` or `ads_management` access, or missing advanced access/app review.
Re-auth with required scopes and verify app configuration.

### Throttling or transient marketing failures

Retry with narrower fields/time window, then re-run after short backoff.
Prefer insights presets and async-friendly command patterns.

### Gateway access issues

- Verify bind host/port.
- Verify local-only default access and API key options.
- Re-run:

```bash
social gateway --host 127.0.0.1 --port 1310 --debug
```

## Safe Retry Pattern

1. Run diagnostics (`doctor`, `auth status`).
2. Run a minimal read-only command in same domain.
3. Re-run target command with explicit IDs and scoped profile/workspace.

### references/workflows-core.md

# Core Workflows

Use these playbooks for `auth`, `query`, `post`, and `instagram`.

## Auth Workflow

1. Run status check.
2. If unauthenticated, run login for required API.
3. Re-check status and scopes.

```bash
social auth status
social auth login --api facebook
social auth status
```

Use app credential setup only when required by advanced checks:

```bash
social auth app
social auth debug-token
```

## Query Workflow (Read-Only)

Prefer read-only commands for discovery and baseline state.

```bash
social query me --fields id,name
social query pages --table
social query instagram-media --limit 10
```

Use custom endpoint query when the user provides a path:

```bash
social query custom /me/photos --fields id,name,created_time
```

## Post Workflow (Facebook Page)

1. Validate auth and default page.
2. Set default page if missing.
3. Draft post command with content and optional link.
4. Request confirmation before execution.

```bash
social post pages --set-default
```

If scheduling or publishing is requested, include exact date-time and timezone assumptions in plain text, then require explicit confirmation before proposing write commands.

## Instagram Workflow

Start with account and media discovery, then move to writes.

```bash
social instagram accounts list
social instagram media list --limit 10
social instagram insights --ig-media-id <MEDIA_ID> --metric reach,impressions --period day
```

For write-like operations (publish/comment actions), classify as write and require explicit confirmation before command execution.

## Profile-Aware Execution

When user names a client or profile, keep every command scoped:

```bash
social --profile clientA auth status
social --profile clientA query pages --table
```

### references/workflows-marketing-whatsapp.md

# Marketing and WhatsApp Workflows

These domains include sensitive write operations. Always load `safety-and-risk.md` first.

## Marketing API Workflow

### Discovery (Read-Only First)

```bash
social marketing status
social marketing accounts --table
social marketing campaigns --status ACTIVE --table
```

### Insights (Read-Only, Low Operational Risk)

Prefer async-ready insights patterns:

```bash
social marketing insights --preset last_7d --level campaign --fields spend,impressions,clicks --table
social marketing insights --preset last_7d --level campaign --fields spend,impressions,clicks --export ./report.csv
```

### Write Actions (High Risk)

Require explicit confirmation with potential spend impact warning:

Use targeted write commands only after user confirmation and validated IDs.
Do not execute write commands from partial intent.

Before create or budget updates:

1. Confirm target account and currency context.
2. Confirm intended daily budget value.
3. Suggest sandbox/test account first.

## WhatsApp Workflow

### Connectivity and Health

```bash
social integrations status waba --profile clientA
social whatsapp phone-numbers list
```

### Message Send Flow (Write)

1. Validate destination and template/body.
2. Confirm send intent.
3. Execute send command.

Treat outbound messaging as high-risk when message affects customers or includes promotional content.

## Recommended Confirmation Text

Use this style before any high-impact action:

`This action can change live spend or send customer-facing messages. Confirm to continue.`

### references/workflows-ops-agent-gateway.md

# Ops, Agent, and Gateway Workflows

Use these playbooks for operations control-plane flows and local UI/gateway operations.

## Ops Workflow

### Workspace Readiness

```bash
social ops user show --workspace clientA
social ops roles show --workspace clientA --user bob
social ops alerts list --workspace clientA --open
```

### Morning Run and Follow-Through

```bash
social ops morning-run --all-workspaces --spend 320
social ops approvals list --workspace clientA --open
```

Treat approvals as write operations because they can trigger real downstream actions.

## Agent Workflow

Prefer plan-first execution when intent is broad or multi-step:

```bash
social agent --plan-only "check auth and list pages for clientA"
social agent --scope clientA "check auth and list pages"
```

If cloud model provider setup is requested, mention fallback planning behavior and ask the user to configure provider credentials through social-cli setup flows. Do not request raw secrets unless the user explicitly opts in.

## Gateway and Studio Workflow

Use local gateway for web UI driven operations:

```bash
social gateway --open
social studio
```

When security requirements are stated, include API-key and CORS options:

```bash
social gateway --host 127.0.0.1 --port 1310 --require-api-key
```

## Multi-Profile / Team Context

Keep commands profile/workspace explicit in team settings:

```bash
social --profile clientA query me
social ops activity list --workspace clientA --limit 50
social ops invite create --workspace clientA --role operator --expires-in 72
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vishalgojha",
  "slug": "socialclaw-cli",
  "displayName": "SocialClaw CLI",
  "latest": {
    "version": "0.1.4",
    "publishedAt": 1771775868661,
    "commit": "https://github.com/openclaw/skills/commit/d62ef81c741a82e1898f2ca082c479bacb10c86e"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1771772141895,
      "commit": "https://github.com/openclaw/skills/commit/a2a2160bab24b3e6bdbaf5d3136b391c8a097692"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1771770274277,
      "commit": "https://github.com/openclaw/skills/commit/ec3d4e26380fc04830623bd240ae4cb3a39cdcdc"
    }
  ]
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "SocialClaw CLI"
  short_description: "Agentic control plane for safe Meta workflows via social CLI."
  default_prompt: "Use socialclaw-cli to plan multi-step Meta operations, map intent to social commands, and gate risky actions with explicit confirmations."
```

### scripts/check_social_cli.sh

```shell
#!/usr/bin/env sh
set -eu

MIN_VERSION="${1:-0.2.13}"

if ! command -v social >/dev/null 2>&1; then
  echo "ERROR: social CLI not found in PATH. Install with: npm install -g @vishalgojha/social-cli" >&2
  exit 2
fi

VERSION_OUTPUT="$(social --version 2>/dev/null || true)"
if [ -z "$VERSION_OUTPUT" ]; then
  echo "ERROR: social CLI was found but version check failed." >&2
  exit 3
fi

DETECTED="$(printf '%s' "$VERSION_OUTPUT" | sed -E 's/[^0-9]*([0-9]+\.[0-9]+\.[0-9]+).*/\1/')"
if ! printf '%s' "$DETECTED" | grep -Eq '^[0-9]+\.[0-9]+\.[0-9]+$'; then
  echo "social CLI detected (raw version: $VERSION_OUTPUT)"
  exit 0
fi

version_ge() {
  awk -v a="$1" -v b="$2" '
    BEGIN {
      na = split(a, aa, ".")
      nb = split(b, bb, ".")
      for (i = 1; i <= 3; i++) {
        va = (i <= na ? aa[i] + 0 : 0)
        vb = (i <= nb ? bb[i] + 0 : 0)
        if (va > vb) exit 0
        if (va < vb) exit 1
      }
      exit 0
    }
  '
}

if ! version_ge "$DETECTED" "$MIN_VERSION"; then
  echo "ERROR: social CLI version $DETECTED is older than required $MIN_VERSION. Upgrade with: npm install -g @vishalgojha/social-cli" >&2
  exit 4
fi

echo "social CLI ready (version $DETECTED)."
```

